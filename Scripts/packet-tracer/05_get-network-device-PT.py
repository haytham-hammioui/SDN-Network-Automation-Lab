"""Depuis Admin > Programming, inventorier les équipements par API REST."""
import requests
import json

base_url = "http://192.168.101.254/api/v1"

# Identifiants de démonstration du TP uniquement.
body = {
    "username": "cisco",
    "password": "cisco123!"
}

headers = {"content-type": "application/json"}

# Demander un nouveau ticket dans l'environnement simulé.
resp = requests.post(
    base_url + "/ticket",
    json.dumps(body),
    headers=headers
)
print("Authentication status:", resp.status_code)

if resp.status_code in (200, 201):
    ticket = resp.json()["response"]["serviceTicket"]
    headers = {"X-Auth-Token": ticket}

    resp = requests.get(base_url + "/network-device", headers=headers)
    print("Request status:", resp.status_code)

    if resp.status_code == 200:
        networkDevices = resp.json()["response"]

        for device in networkDevices:
            print(
                device["hostname"],
                device["platformId"],
                device["managementIpAddress"]
            )
    else:
        print(resp.json())
else:
    print(resp.json())
