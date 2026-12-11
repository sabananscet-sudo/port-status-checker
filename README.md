# Port Status Checker

A simple Python tool that checks whether a TCP port on a host is Open or Closed.

## Features

- Checks TCP ports using Python's `socket` module
- Uses a 1-second timeout
- Supports a single port or a small port range
- Allows a maximum of 100 ports at a time
- Handles invalid port numbers
- Handles hostnames that cannot be resolved
- Displays Open or Closed status

## Requirements

- Python 3.x
- No external libraries are required

## How to Run

Open a terminal in the project folder and run:

```bash
python port_status_checker.py
```

Enter a host such as:

```text
127.0.0.1
```

Then enter a port:

```text
8000
```

You can also enter a small range:

```text
20-25
```

## Sample Output

```text
=== TCP Port Status Checker ===
Allowed hosts: 127.0.0.1 or scanme.nmap.org
Enter host: 127.0.0.1
Enter port or range: 8000
Port 8000: Open
```

After stopping the local server:

```text
Port 8000: Closed
```

## Testing with a Local Web Server

Start a local Python web server:

```bash
python -m http.server 8000
```

While the server is running, check port 8000 using the port checker. It should show:

```text
Port 8000: Open
```

Stop the web server using `Ctrl+C` and check again. It should show:

```text
Port 8000: Closed
```

## Common Ports

| Port | Common Use |
|------|------------|
| 22 | SSH (Secure Shell) |
| 80 | HTTP web traffic |
| 443 | HTTPS secure web traffic |

## Permission and Safety Note

This tool may only be used on systems you own or on systems for which you have explicit permission to perform testing.

For practice, use:

- `127.0.0.1` — your own computer
- `scanme.nmap.org` — a host provided by the Nmap Project for security testing practice

Never scan systems without authorization.

## Disclaimer

This project is intended for educational and authorized security testing only.