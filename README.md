# WiFi Disconnect Tool

A powerful command-line utility to disconnect from WiFi networks on Linux systems. Supports multiple disconnection methods including NetworkManager, wpa_supplicant, and direct interface control.

## Features

- 🔍 **Auto-detection**: Automatically detects your WiFi interface
- 🔧 **Multiple Methods**: Supports NetworkManager (nmcli), wpa_supplicant, and ip link
- 📋 **List Connections**: View active WiFi connections
- 🎯 **Flexible**: Disconnect specific interfaces or all WiFi
- 🐧 **Linux Compatible**: Works on most Linux distributions

## Requirements

- Python 3.x
- Linux operating system
- One of the following (automatically detected):
  - NetworkManager (`nmcli`)
  - wpa_supplicant (`wpa_cli`)
  - iproute2 (`ip` command)

## Installation

1. Clone or download this repository
2. Make the script executable:

```bash
chmod +x wifi-disconnect.py
```

3. (Optional) Create a symbolic link for easy access:

```bash
sudo ln -s $(pwd)/wifi-disconnect.py /usr/local/bin/wifi-disconnect
```

## Usage

### Basic Usage

Disconnect from WiFi (auto-detect method and interface):
```bash
python3 wifi-disconnect.py
```

Or if you created the symbolic link:
```bash
wifi-disconnect
```

### Advanced Usage

**Disconnect a specific interface:**
```bash
python3 wifi-disconnect.py -i wlan0
```

**Use a specific disconnection method:**
```bash
# Use NetworkManager
python3 wifi-disconnect.py -m nm

# Use wpa_supplicant
python3 wifi-disconnect.py -m wpa -i wlan0

# Use ip link (bring interface down)
python3 wifi-disconnect.py -m ip -i wlan0
```

**List active WiFi connections:**
```bash
python3 wifi-disconnect.py -l
```

**Verbose output:**
```bash
python3 wifi-disconnect.py -v
```

### Command-Line Options

```
-h, --help              Show help message
-i, --interface IFACE   Specify WiFi interface (e.g., wlan0)
-m, --method METHOD     Disconnection method: auto, nm, wpa, ip (default: auto)
-l, --list              List active WiFi connections
-v, --verbose           Enable verbose output
```

## Disconnection Methods

### 1. NetworkManager (nm)
Uses `nmcli` to disconnect. This is the preferred method on systems using NetworkManager (most modern Linux desktops).

```bash
python3 wifi-disconnect.py -m nm
```

### 2. wpa_supplicant (wpa)
Uses `wpa_cli` to disconnect. Useful on systems using wpa_supplicant directly.

```bash
sudo python3 wifi-disconnect.py -m wpa -i wlan0
```

### 3. IP Link (ip)
Brings the WiFi interface down using the `ip` command. This is a low-level approach.

```bash
sudo python3 wifi-disconnect.py -m ip -i wlan0
```

### 4. Auto (default)
Automatically selects the best available method based on your system configuration.

## Examples

**Example 1: Quick disconnect**
```bash
$ python3 wifi-disconnect.py
Disconnecting from WiFi...
✓ Success: Device 'wlan0' successfully disconnected.
```

**Example 2: List and disconnect**
```bash
$ python3 wifi-disconnect.py -l
Active WiFi Connections:
NAME                UUID                                  TYPE      DEVICE 
MyHomeWiFi          a1b2c3d4-e5f6-7890-abcd-ef1234567890  wifi      wlan0  

$ python3 wifi-disconnect.py -i wlan0
Disconnecting from WiFi...
✓ Success: Device 'wlan0' successfully disconnected.
```

**Example 3: Verbose mode**
```bash
$ python3 wifi-disconnect.py -v
Detected WiFi interface: wlan0
NetworkManager available: True
Using method: auto

Disconnecting from WiFi...
✓ Success: Device 'wlan0' successfully disconnected.
```

## Permissions

- **NetworkManager method**: Usually works without root privileges
- **wpa_supplicant method**: Requires root/sudo
- **IP link method**: Requires root/sudo

If you encounter permission errors, try running with `sudo`:

```bash
sudo python3 wifi-disconnect.py
```

## Troubleshooting

**Issue: "No WiFi interface detected"**
- Manually specify your interface with `-i` flag
- Check available interfaces: `ls /sys/class/net/`

**Issue: "NetworkManager not available"**
- Install NetworkManager: `sudo apt install network-manager` (Debian/Ubuntu)
- Or use alternative methods: `-m wpa` or `-m ip`

**Issue: Permission denied**
- Run with sudo: `sudo python3 wifi-disconnect.py`

**Issue: Command not found (nmcli, wpa_cli, etc.)**
- Install the required package for your distribution
- Try a different method with `-m` flag

## Supported Distributions

Tested on:
- Ubuntu / Debian
- Fedora / RHEL / CentOS
- Arch Linux
- openSUSE
- Linux Mint

Should work on any Linux distribution with Python 3 and standard networking tools.

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Author

Created with Blackbox AI
