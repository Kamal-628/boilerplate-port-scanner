import socket
import ipaddress
from common_ports import ports_and_services


def get_open_ports(target, port_range, verbose=False):
    open_ports = []

    # Check if target is a valid IP address
    try:
        ipaddress.ip_address(target)
        is_ip = True
    except ValueError:
        is_ip = False

        # Invalid IP such as 266.255.9.10
        parts = target.split(".")
        if len(parts) == 4 and all(part.isdigit() for part in parts):
            return "Error: Invalid IP address"

    # Get IP address
    try:
        if is_ip:
            ip_address = target
        else:
            ip_address = socket.gethostbyname(target)
    except socket.gaierror:
        return "Error: Invalid hostname"

    # Scan ports
    start_port = port_range[0]
    end_port = port_range[1]

    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)

        try:
            result = sock.connect_ex((ip_address, port))

            if result == 0:
                open_ports.append(port)

        except socket.error:
            pass

        finally:
            sock.close()

    # Normal mode
    if not verbose:
        return open_ports

    # Verbose mode
    if is_ip:
        try:
            hostname = socket.gethostbyaddr(ip_address)[0]
            output = f"Open ports for {hostname} ({ip_address})\n"
        except socket.herror:
            output = f"Open ports for {ip_address}\n"
    else:
        output = f"Open ports for {target} ({ip_address})\n"

    output += "PORT     SERVICE"

    for port in open_ports:
        service = ports_and_services.get(port, "")
        output += f"\n{port:<9}{service}"

    return output