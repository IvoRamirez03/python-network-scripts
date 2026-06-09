import subprocess

dispositivos = {
    "192.168.0.1": "Easybox Router (Crítico)",
    "192.168.0.20": "Raspberry Pi",
    "192.168.0.137": "Shelly Plus RGBW",
    "192.168.0.156": "iPad",
    "192.168.0.10": "Unknwon Device .10",
    "192.168.0.54": "Unknown Device  .54"
}

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

print("Simple Network Analyzer")

for ip, nombre in dispositivos.items():

    resultado = subprocess.run(
        ["ping","-c","1","-t","1",ip]
    )

    if resultado.returncode == 0:
        print(f"{GREEN}[ONLINE]{RESET} {nombre:<28} | IP: {ip:<15} -> It Pings Correctly.")
    else:
        if "Critic" in nombre:
            print(f"{RED}[CRITIC ALERT] {nombre} ({ip}) IS DOWN!{RESET}")
        else:
            print(f"{RED}[OFFLINE]{RESET} {nombre:<27} | IP: {ip:<15} -> Does not respond.")

print("Scan finished")