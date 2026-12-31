# Port Scanner

## Description
- A Python program Port Scanner that checks whether common network ports are accepting connections on a specified IP address.
- The program supports both IPv4 and IPv6, automatically selects the appropriate socket type, and displays connection results.

## Features
- Accepts both IPv4 and IPv6 addresses.
- Validates user-provided IP addresses.
- Automatically detects the IP version.
- Scans six common TCP ports:
  - 22 - SSH
  - 53 - DNS (TCP)
  - 80 - HTTP
  - 443 - HTTPS
  - 445 - SMB
  - 3389 - RDP
- Uses a 5-second connection timeout.
- Detects successful connections, connection refusals, timeouts, and network errors.
- Supports scanning devices on a local network or remotely through Tailscale.
- Allows users to perform multiple scans without restarting the program.

## Installation
Make sure Python 3 is installed on your computer.

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project folder:

```bash
cd <repository-folder>
```

No additional Python packages are required.

## How to Run
Run the program using:

```bash
python port_scanner.py
```

- Enter an IPv4 or IPv6 address when prompted. The program will attempt TCP connections to six predefined ports and display the results. After completing the scan, the user can choose to scan another IP address or exit.

## Scanning Other Devices

- The scanner does not need to be installed on the target device. It can scan another computer as long as that device is reachable over the network and the connection is permitted.
- Devices can communicate over Wi-Fi or Ethernet as long as the network configuration allows it.

### Localhost Testing
The scanner can test the computer it is running on using:

- 127.0.0.1 - IPv4 localhost.
- ::1 - IPv6 localhost.


## Challenges and What I Learned
- Learned how TCP sockets establish connections between devices.
- Practiced handling refused connections, timeouts, and other network errors using try/except.
- Implemented automatic socket selection for IPv4 and IPv6.
- Gained a better understanding of TCP/IP networking, network ports, and connectivity troubleshooting.

## Limitations
- Only scans six predefined TCP ports.
- Does not support UDP scanning.
- Does not identify running services or perform vulnerability assessments.
- Does not support hostnames, only IP addresses.
- Firewalls, routing restrictions, and network configurations can affect results.
- A successful TCP connection does not guarantee that the associated service is functioning correctly.

## Disclaimer
This project is intended for educational purposes and authorized network testing only. Only scan systems and networks you own or have explicit permission to test.

## Author
- Raymond Funes
