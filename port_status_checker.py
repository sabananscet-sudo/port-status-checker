import socket


def check_port(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex((host, port))

            if result == 0:
                print(f"Port {port}: Open")
            else:
                print(f"Port {port}: Closed")

    except socket.gaierror:
        print(f"Error: Could not resolve host '{host}'.")


def main():
    print("=== TCP Port Status Checker ===")
    print("Allowed hosts: 127.0.0.1 or scanme.nmap.org")

    host = input("Enter host: ").strip()
    port_input = input("Enter port or range (example: 8000 or 20-25): ").strip()

    try:
        if "-" in port_input:
            start, end = map(int, port_input.split("-"))

            if start < 1 or end > 65535 or start > end:
                print("Error: Invalid port range.")
                return

            if end - start + 1 > 100:
                print("Error: You can check at most 100 ports at a time.")
                return

            for port in range(start, end + 1):
                check_port(host, port)

        else:
            port = int(port_input)

            if port < 1 or port > 65535:
                print("Error: Port must be between 1 and 65535.")
                return

            check_port(host, port)

    except ValueError:
        print("Error: Enter a valid port number or range.")


if __name__ == "__main__":
    main()