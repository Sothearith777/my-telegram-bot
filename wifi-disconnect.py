#!/usr/bin/env python3
"""
WiFi Disconnect Tool
A command-line utility to disconnect from WiFi networks on Linux systems.
Supports NetworkManager and wpa_supplicant.
"""

import subprocess
import sys
import argparse
import os


class WiFiDisconnector:
    """Handles WiFi disconnection operations."""
    
    def __init__(self):
        self.nm_available = self._check_networkmanager()
        self.interface = self._get_wifi_interface()
    
    def _check_networkmanager(self):
        """Check if NetworkManager is available."""
        try:
            subprocess.run(['which', 'nmcli'], 
                         capture_output=True, 
                         check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def _get_wifi_interface(self):
        """Detect the WiFi interface name."""
        try:
            # Try to get wireless interfaces
            result = subprocess.run(['ls', '/sys/class/net/'],
                                  capture_output=True,
                                  text=True,
                                  check=True)
            interfaces = result.stdout.strip().split('\n')
            
            # Common WiFi interface patterns
            for iface in interfaces:
                if iface.startswith(('wlan', 'wlp', 'wifi')):
                    return iface
            
            # If no common pattern found, check for wireless capability
            for iface in interfaces:
                wireless_path = f'/sys/class/net/{iface}/wireless'
                if os.path.exists(wireless_path):
                    return iface
            
            return None
        except Exception as e:
            print(f"Warning: Could not detect WiFi interface: {e}")
            return None
    
    def disconnect_networkmanager(self, interface=None):
        """Disconnect WiFi using NetworkManager (nmcli)."""
        try:
            if interface:
                cmd = ['nmcli', 'device', 'disconnect', interface]
            else:
                # Disconnect all WiFi connections
                cmd = ['nmcli', 'radio', 'wifi', 'off']
            
            result = subprocess.run(cmd, 
                                  capture_output=True, 
                                  text=True,
                                  check=True)
            return True, result.stdout
        except subprocess.CalledProcessError as e:
            return False, e.stderr
    
    def disconnect_wpa_supplicant(self, interface):
        """Disconnect WiFi using wpa_cli."""
        if not interface:
            return False, "No WiFi interface detected"
        
        try:
            # Try to disconnect using wpa_cli
            subprocess.run(['wpa_cli', '-i', interface, 'disconnect'],
                         capture_output=True,
                         check=True)
            return True, f"Disconnected interface {interface}"
        except subprocess.CalledProcessError as e:
            return False, f"Failed to disconnect: {e.stderr.decode()}"
    
    def disconnect_ip_link(self, interface):
        """Disconnect WiFi by bringing interface down."""
        if not interface:
            return False, "No WiFi interface detected"
        
        try:
            subprocess.run(['ip', 'link', 'set', interface, 'down'],
                         capture_output=True,
                         check=True)
            return True, f"Interface {interface} brought down"
        except subprocess.CalledProcessError as e:
            return False, f"Failed to bring interface down: {e.stderr.decode()}"
    
    def list_connections(self):
        """List active WiFi connections."""
        if self.nm_available:
            try:
                result = subprocess.run(['nmcli', 'connection', 'show', '--active'],
                                      capture_output=True,
                                      text=True,
                                      check=True)
                return True, result.stdout
            except subprocess.CalledProcessError as e:
                return False, e.stderr
        else:
            return False, "NetworkManager not available"
    
    def disconnect(self, method='auto', interface=None):
        """
        Disconnect from WiFi using the specified method.
        
        Args:
            method: 'auto', 'nm', 'wpa', or 'ip'
            interface: Specific interface to disconnect (optional)
        """
        target_interface = interface or self.interface
        
        if method == 'auto':
            # Try NetworkManager first
            if self.nm_available:
                return self.disconnect_networkmanager(target_interface)
            # Fall back to wpa_supplicant
            elif target_interface:
                success, msg = self.disconnect_wpa_supplicant(target_interface)
                if success:
                    return success, msg
                # Last resort: bring interface down
                return self.disconnect_ip_link(target_interface)
            else:
                return False, "No WiFi interface detected and NetworkManager not available"
        
        elif method == 'nm':
            if not self.nm_available:
                return False, "NetworkManager not available"
            return self.disconnect_networkmanager(target_interface)
        
        elif method == 'wpa':
            return self.disconnect_wpa_supplicant(target_interface)
        
        elif method == 'ip':
            return self.disconnect_ip_link(target_interface)
        
        else:
            return False, f"Unknown method: {method}"


def main():
    parser = argparse.ArgumentParser(
        description='WiFi Disconnect Tool - Disconnect from WiFi networks',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                          # Auto-detect and disconnect
  %(prog)s -i wlan0                 # Disconnect specific interface
  %(prog)s -m nm                    # Use NetworkManager
  %(prog)s -l                       # List active connections
  %(prog)s --method wpa -i wlan0    # Use wpa_supplicant
        """
    )
    
    parser.add_argument('-i', '--interface',
                       help='WiFi interface to disconnect (e.g., wlan0)')
    
    parser.add_argument('-m', '--method',
                       choices=['auto', 'nm', 'wpa', 'ip'],
                       default='auto',
                       help='Disconnection method (default: auto)')
    
    parser.add_argument('-l', '--list',
                       action='store_true',
                       help='List active WiFi connections')
    
    parser.add_argument('-v', '--verbose',
                       action='store_true',
                       help='Verbose output')
    
    args = parser.parse_args()
    
    # Check if running as root for certain operations
    if os.geteuid() != 0 and args.method in ['wpa', 'ip']:
        print("Warning: Some operations may require root privileges.")
        print("Consider running with sudo if the operation fails.\n")
    
    disconnector = WiFiDisconnector()
    
    # List connections if requested
    if args.list:
        success, output = disconnector.list_connections()
        if success:
            print("Active WiFi Connections:")
            print(output)
        else:
            print(f"Error listing connections: {output}")
        sys.exit(0 if success else 1)
    
    # Show detected interface
    if args.verbose:
        if disconnector.interface:
            print(f"Detected WiFi interface: {disconnector.interface}")
        else:
            print("No WiFi interface auto-detected")
        print(f"NetworkManager available: {disconnector.nm_available}")
        print(f"Using method: {args.method}\n")
    
    # Perform disconnection
    print("Disconnecting from WiFi...")
    success, message = disconnector.disconnect(
        method=args.method,
        interface=args.interface
    )
    
    if success:
        print(f"✓ Success: {message}")
        sys.exit(0)
    else:
        print(f"✗ Error: {message}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
