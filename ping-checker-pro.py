import subprocess
import ipaddress
import socket

# Define subnet
SUBNET = "192.168.0.0/24"
# LAN Router 
ROUTER_IP = "192.168.0.1"

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

print(f"Simple Network Analyzer - Scanning subnet: {SUBNET}")

# .hosts() auto generate from .1 to .254
for ip_obj in ipaddress.IPv4Network(SUBNET).hosts():
    ip = str(ip_obj) # Convert IP object to text(string)
    # Add stdout y stderr in subprocess.DEVNULL for the native ping doesn't gave null IP's
    resultado = subprocess.run(
        ["ping", "-c", "1", "-t", "1", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if resultado.returncode == 0:
        # Inverse DNS
        try:
            # socket.gethostbyaddr asks to the network the IP name
            # Devuelve una tupla, el primer elemento [0] es el hostname
            # Give a tuple, first element [0] is the hostname
            hostname = socket.gethostbyaddr(ip)[0]
        except socket.herror:
            # If the device doesn't respond or doesn't have a configurated name, puts a generic
            hostname = "Unknown Device"
        # If it's router IP, it adds "critic" tag
        if ip == ROUTER_IP:
            hostname += " (Crítico)"

        print(f"{GREEN}[ONLINE]{RESET} {hostname:<28} | IP: {ip:<15} -> It Pings Correctly.")
        
    else:
        # We just inform from fails in devices that we know they should be
        if ip == ROUTER_IP:
            print(f"{RED}[CRITIC ALERT] Easybox Router ({ip}) IS DOWN!{RESET}")

print("Scan finished")