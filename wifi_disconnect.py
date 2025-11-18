#!/usr/bin/env python3
"""
WiFi Disconnect Tool

This script disconnects the WiFi connection using nmcli.
Assumes the wireless interface is 'wlan0'. Modify if needed.
"""

import subprocess
import sys

def disconnect_wifi(interface='wlan0'):
    try:
        # Run nmcli command to disconnect the device
        result = subprocess.run(['nmcli', 'device', 'disconnect', interface],
                                capture_output=True, text=True, check=True)
        print(f"Successfully disconnected {interface}")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error disconnecting {interface}: {e}")
        print(e.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("nmcli not found. Please ensure NetworkManager is installed.")
        sys.exit(1)

if __name__ == "__main__":
    # Default interface; can be made configurable
    interface = 'wlan0'
    disconnect_wifi(interface)