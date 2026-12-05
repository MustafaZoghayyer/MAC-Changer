#!/usr/bin/env python3
import subprocess
import argparse
import re
import sys

def get_arguments():
    parser = argparse.ArgumentParser(
        description="MAC Address Changer using the 'ip' command."
    )
    parser.add_argument("-i", "--interface", required=True,
                        help="Network interface to target (e.g. eth0, wlan0)")
    parser.add_argument("-m", "--mac", required=True,
                        help="New MAC address (e.g. 00:11:22:33:44:55)")
    return parser.parse_args()

def validate_mac(mac):
    """Validate MAC address format."""
    pattern = r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$"
    return re.match(pattern, mac) is not None

def is_root():
    """Check if the script is running with root privileges."""
    result = subprocess.run(["id", "-u"], capture_output=True, text=True)
    return result.stdout.strip() == "0"

def mac_changer(interface, new_mac):
    """Change MAC address using the 'ip' command."""
    commands = [
        ["ip", "link", "set", interface, "down"],
        ["ip", "link", "set", interface, "address", new_mac],
        ["ip", "link", "set", interface, "up"],
    ]
    for cmd in commands:
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"[-] Command failed: {' '.join(cmd)}")
            print(f"    Error: {result.stderr.strip()}")
            sys.exit(1)
    print(f"[+] Changing MAC address for {interface} to {new_mac}")

def get_current_mac(interface):
    """Get the current MAC address of the specified interface."""
    try:
        result = subprocess.run(["ip", "link", "show", interface],
                                capture_output=True, text=True, check=True)
        match = re.search(r"link/ether\s+([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}", result.stdout)
        if match:
            return match.group(0).split()[-1]
    except subprocess.CalledProcessError:
        print(f"[-] Interface {interface} does not exist or is unavailable.")
        sys.exit(1)
    return None

def main():
    options = get_arguments()

    if not is_root():
        print("[-] Please run this script with root privileges (e.g., using sudo).")
        sys.exit(1)

    if not validate_mac(options.mac):
        print("[-] Invalid MAC address format. Example: 00:11:22:33:44:55")
        sys.exit(1)

    current_mac = get_current_mac(options.interface)
    print(f"[*] Current MAC: {current_mac}")

    mac_changer(options.interface, options.mac)

    new_mac = get_current_mac(options.interface)
    if new_mac and new_mac.lower() == options.mac.lower():
        print(f"[+] MAC address was successfully changed to {new_mac}")
    else:
        print("[-] Failed to change MAC address.")

if __name__ == "__main__":
    main()
