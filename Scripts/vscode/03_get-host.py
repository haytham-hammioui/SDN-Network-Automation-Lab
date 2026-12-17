"""Afficher l'inventaire des hôtes depuis VS Code."""
import requests
from getpass import getpass

api_url = "http://localhost:58000/api/v1/host"
ticket = getpass("Enter service ticket: ").strip()

headers = {"X-Auth-Token": ticket}

resp = requests.get(api_url, headers=headers, timeout=10)
print("Request status:", resp.status_code)
resp.raise_for_status()

hosts = resp.json()["response"]

for host in hosts:
    print(
        host["hostName"],
        host["hostIp"],
        host["hostMac"],
        host["connectedInterfaceName"],
        sep="\t"
    )
