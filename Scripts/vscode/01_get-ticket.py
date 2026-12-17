"""Demander un ticket d'authentification au contrôleur SDN depuis VS Code."""
import requests

api_url = "http://localhost:58000/api/v1/ticket"

# Identifiants de démonstration du TP Packet Tracer uniquement.
body_json = {
    "username": "cisco",
    "password": "cisco123!"
}

resp = requests.post(api_url, json=body_json, timeout=10)
print("Ticket request status:", resp.status_code)
resp.raise_for_status()

serviceTicket = resp.json()["response"]["serviceTicket"]
print("The service ticket number is:", serviceTicket)
