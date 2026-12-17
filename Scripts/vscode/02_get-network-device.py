"""Afficher l'inventaire des équipements réseau depuis VS Code."""
import requests
from getpass import getpass

api_url = "http://localhost:58000/api/v1/network-device"
ticket = getpass("Enter service ticket: ").strip()

headers = {"X-Auth-Token": ticket}

resp = requests.get(api_url, headers=headers, timeout=10)
print("Request status:", resp.status_code)
resp.raise_for_status()

networkDevices = resp.json()["response"]

for device in networkDevices:
    print(
        device["hostname"],
        device["platformId"],
        device["managementIpAddress"],
        sep="\t"
    )
