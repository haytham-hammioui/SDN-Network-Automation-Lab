"""Depuis Admin > Programming, obtenir les hôtes par API REST."""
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

    resp = requests.get(base_url + "/host", headers=headers)
    print("Request status:", resp.status_code)

    if resp.status_code == 200:
        hosts = resp.json()["response"]

        for host in hosts:
            print(
                host["hostName"],
                host["hostIp"],
                host["hostMac"],
                host["connectedInterfaceName"]
            )
    else:
        print(resp.json())
else:
    print(resp.json())
