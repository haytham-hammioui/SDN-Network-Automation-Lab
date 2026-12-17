# SDN Network Automation Lab

I built a six-subnet network in Cisco Packet Tracer and used its software-defined networking (SDN) controller to answer two questions. Which devices are connected, and how can I apply the same settings across the network?

The controller managed **3 routers and 6 switches**. Five Python scripts query its REST API from either the host computer or a simulated PC. Comparing the two inventories revealed a duplicate host record and a change in DHCP leases.

## Network topology

```mermaid
flowchart LR
    Server["Example Server"] --- SWL1
    Controller["SDN Controller"] --- SWL1
    SWL1 --- R1
    PC4 --- SWL2 --- R2
    R1 ---|Serial| R3
    R2 ---|Serial| R3
    R3 --- SWR1
    R3 --- SWR2
    SWR1 --- SWR2
    SWR1 --- SWR3
    SWR1 --- SWR4
    SWR2 --- SWR3
    SWR2 ---|802.1Q trunk| SWR4
    SWR3 --- SWR4
    SWR3 --- LAN1["Admin and PC1 · VLAN 1"]
    SWR4 --- LAN2["PC2 and PC3 · VLAN 20"]
```

R1, R2 and R3 exchange routes using OSPFv2 in area 0. R3 provides DHCP for both client LANs. The controller starts CDP discovery at SWL1 and uses SSH to manage the devices.

| Segment | IPv4 network | Key addresses |
| --- | --- | --- |
| Server and controller | `192.168.101.0/24` | R1 `.1`, SWL1 `.2`, server `.100`, controller `.254` |
| PC4 | `192.168.102.0/24` | R2 `.1`, SWL2 `.2`, PC4 `.3` |
| R1 to R3 | `192.168.1.0/24` | R3 `.1`, R1 `.2` |
| R2 to R3 | `192.168.2.0/24` | R3 `.1`, R2 `.2` |
| LAN 1 | `10.0.1.0/24` | R3 `.1`, SWR1–SWR4 `.2` through `.5` |
| LAN 2 | `10.0.2.0/24` | R3 `.1`, PC2 and PC3 via DHCP |

## What I verified

- **Device discovery.** All nine devices appeared as Managed, including six Catalyst 3650 switches. The controller listed the five PCs and one server separately.
- **Centralized configuration.** I pushed DNS, NTP and Syslog settings through the controller. On R1, `show ntp associations` identified the selected time server. The server at `192.168.101.100` also received Syslog messages. I checked R1 individually, so the test covers only part of the deployment.
- **Path tracing.** Traffic from Admin to PC4 crossed R3 and R2. Two segments appeared as UNKNOWN, so the trace could not identify every switch port.

## Run the inventory scripts

Open `SDN_Version_LAB_1.pkt` in Cisco Packet Tracer. Wait for the network to converge and check **Provisioning → Network Device**. Use a local lab account for the controller. The scripts that request tickets need credentials matching that account.

### From the computer running Packet Tracer

Enable external access to the controller on TCP port 58000. Open `http://localhost:58000` to check connectivity. In a terminal, open the `VS_Code` folder and run these commands with Python 3.

```bash
python -m pip install requests
python 01_get-ticket.py
```

Copy the returned service ticket. Run each command below and paste the ticket when prompted. The terminal hides the pasted value.

```bash
python 02_get-network-device.py
python 03_get-host.py
```

The first inventory shows device names, models and management IPs. The second shows host names, IP addresses, MAC addresses and connected interfaces.

### From the simulated Admin PC

1. Open **Admin → Programming → New** and select **Empty – Python**.
2. Copy the contents of `Packet_Tracer/04_get-host-PT.py` into `main.py` and click **Run**.
3. Repeat with `Packet_Tracer/05_get-network-device-PT.py` to list network devices.

Each script requests its own ticket. Inside the simulation, `localhost` refers to Admin, so the scripts contact the controller at `192.168.101.254`.

## REST API reference

Use `http://localhost:58000/api/v1` in Postman or desktop Python and `http://192.168.101.254/api/v1` inside Packet Tracer.

| Method | Path | Expected response |
| --- | --- | --- |
| POST | `/ticket` | `201 Created` with a service ticket |
| GET | `/network-device` | `200 OK` with the device inventory |
| GET | `/host` | `200 OK` with the host inventory |

Send the controller username and password as JSON in the POST request. Use the returned `response.serviceTicket` as the value of the `X-Auth-Token` header on both GET requests. Keep credentials and tickets private. These HTTP endpoints are intended for an isolated simulation.

## Troubleshooting notes

**A successful DHCP request gave Admin the wrong gateway.** Admin received `10.0.2.129` on LAN 1. I checked the DHCP bindings on R3, moved LAN 2 into VLAN 20 and allowed VLANs 1 and 20 across the SWR2–SWR4 trunk. After renewing the leases, Admin and PC1 received LAN 1 addresses, while PC2 and PC3 received LAN 2 addresses.

**A rejected API request caused a Python error.** After a `403` response, the original script tried to process an error message as a list of hosts. The Packet Tracer scripts now obtain a fresh ticket and check the HTTP status before reading inventory records.

**Seven rows represented six hosts.** PC3 appeared twice with the same MAC address. Admin and PC1 also exchanged IP addresses between runs. Comparing MAC addresses across the two captures helped identify the duplicate and track each interface across lease changes.

---

[Haytham Hammioui](https://github.com/haytham-hammioui)
