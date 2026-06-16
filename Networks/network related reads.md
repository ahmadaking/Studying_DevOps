# [1] **network inventory**

A **network inventory** is a comprehensive catalog of all hardware, software, and resources connected to a network. It's the foundation of network management, security, and planning.

---

## What It Typically Includes

Table

|Category|Examples|
|:--|:--|
|**Devices**|Routers, switches, firewalls, access points, servers, workstations, printers, IoT devices|
|**IP Addresses**|Static, dynamic, reserved ranges, subnets|
|**Ports & Interfaces**|Open ports, VLANs, physical connections, link speeds|
|**Software & Services**|OS versions, running services, firmware, applications|
|**Users & Access**|Admin accounts, SSH keys, VPN access, privilege levels|
|**Cables & Physical**|Patch panels, rack locations, cable types, power connections|
|**Licenses & Contracts**|Support contracts, warranty dates, software licenses|
|**Security Posture**|Firewall rules, open ports, vulnerabilities, certificates|

---

## Why It Matters

Table

|Purpose|How Inventory Helps|
|:--|:--|
|**Troubleshooting**|"What changed? The inventory shows firmware was updated yesterday."|
|**Security**|"We found a rogue device — it's not in the inventory."|
|**Compliance**|Auditors need proof of what's on the network and who can access it|
|**Capacity Planning**|"We're at 80% switch port utilization — time to expand."|
|**Disaster Recovery**|"Server died — inventory shows exact model and config for replacement."|
|**Change Management**|"Before we patch, let's check what depends on this server."|

---

## Types of Network Inventory

Table

|Type|Description|Tools|
|:--|:--|:--|
|**Passive Discovery**|Listen to network traffic, ARP tables, DHCP logs|`nmap -sn`, `arp-scan`, SNMP polling|
|**Active Scanning**|Probe devices directly|`nmap`, OpenVAS, Nessus|
|**Agent-Based**|Software installed on each device reports in|Lansweeper, GLPI agent, osquery|
|**Manual Documentation**|Spreadsheets, wikis, diagrams|Excel, NetBox, Draw.io|
|**API/CMDB Integration**|Pull from cloud providers, VMware, AWS|Terraform state, cloud APIs|

---

## Common Tools

Table

|Tool|Type|Best For|
|:--|:--|:--|
|**Nmap**|Active scanner|Quick discovery, port scanning|
|**Lansweeper**|Agent + agentless|Windows-heavy environments|
|**NetBox**|Source of truth|Data center infrastructure, IPAM|
|**phpIPAM**|IP management|IP address tracking and subnetting|
|**LibreNMS / Observium**|SNMP monitoring|Auto-discovery via SNMP|
|**RackTables**|Physical inventory|Rack layouts and asset tracking|
|**GLPI**|ITSM + inventory|Ticketing + asset management|
|**nmap + scripts**|Custom discovery|Lightweight, scriptable|

---

## Simple Example: Basic Network Inventory Script

bash

```bash
#!/bin/bash
# Quick network discovery inventory

SUBNET="192.168.1.0/24"
OUTPUT="network_inventory_$(date +%Y%m%d).txt"

echo "Scanning $SUBNET..."
echo "Network Inventory - $(date)" > $OUTPUT
echo "================================" >> $OUTPUT

# Discover live hosts
nmap -sn $SUBNET | grep "Nmap scan report" | awk '{print $5}' > hosts.txt

# For each host, get details
while read HOST; do
    echo "" >> $OUTPUT
    echo "Host: $HOST" >> $OUTPUT
    echo "----------------" >> $OUTPUT
    
    # OS detection, port scan
    nmap -O -sV --top-ports 20 $HOST >> $OUTPUT 2>/dev/null
    
    # Try SNMP (if community string known)
    # snmpwalk -v2c -c public $HOST 1.3.6.1.2.1.1.1.0 >> $OUTPUT 2>/dev/null
    
done < hosts.txt

echo "Saved to $OUTPUT"
```

---

## In Your Context

From your server (`kaz-library-Client-prod`), your inventory might include:

Table

|Item|From Your System|
|:--|:--|
|Web server|nginx on ports 80/443|
|SSH|sshd on port 7812|
|Database|PostgreSQL on 127.0.0.1:5432|
|Backend apps|Python (Odoo?) on 8081-8084|
|OS|Ubuntu (inferred from `ufw`, `systemd`)|
|User accounts|`root`, `puppexuser`|
|GitHub runners|Self-hosted runner processes|

A proper inventory would document all of this centrally — not just discover it ad-hoc with `ss` and `lsof`.


----
---

# [2]  TCP Handshake

Before two computers can exchange data, they must **establish a connection**. The TCP handshake is that "introduction" — a 3-step process to agree they're both ready.

### The 3-Way Handshake

plain

```plain
Client                          Server
  |                                |
  | -------- SYN -------->         |  "Hi, I want to talk. My sequence number is X."
  |                                |
  | <---- SYN + ACK -----         |  "Hi back! I got your message. My sequence number is Y, and I expect your next message to be X+1."
  |                                |
  | -------- ACK -------->         |  "Got it! I expect your next message to be Y+1."
  |                                |
  [Connection Established]         [Connection Established]
```

Table

|Step|Name|Flag|Meaning|
|:--|:--|:--|:--|
|1|SYN|`[S]`|Synchronize sequence numbers (client says "I want to connect")|
|2|SYN-ACK|`[S.]`|Acknowledge SYN + send own SYN (server says "I got it, let's talk")|
|3|ACK|`[.]`|Acknowledge SYN-ACK (client says "Ready, let's go")|

---

## Why Sequence Numbers?

TCP is **reliable** — it needs to track every byte sent. Sequence numbers (`seq`) are like page numbers in a book. Both sides agree on starting numbers so they can detect missing or out-of-order packets.

---

## Seeing It Live with `tcpdump`

### Step 1: Start Capturing

On your server, run this (captures HTTP port 80, no hostname resolution for speed):

bash

```bash
sudo tcpdump -i any -nn port 80
```

### Step 2: Trigger a Connection

From another terminal or your local machine:

bash

```bash
curl http://your-server-ip/
```

### Step 3: Read the Output

You'll see something like:

plain

```plain
tcpdump: verbose output suppressed, use -v for full protocol decode
listening on any, link-type LINUX_SLL (Linux cooked v1), capture size 262144 bytes

14:32:10.123456 IP 192.168.1.100.54321 > 10.0.0.5.80: Flags [S], seq 1234567890, win 29200, options [mss 1460,sackOK,TS val 12345 ecr 0,nop,wscale 7], length 0
14:32:10.123512 IP 10.0.0.5.80 > 192.168.1.100.54321: Flags [S.], seq 987654321, ack 1234567891, win 28960, options [mss 1460,sackOK,TS val 67890 ecr 12345,nop,wscale 7], length 0
14:32:10.123789 IP 192.168.1.100.54321 > 10.0.0.5.80: Flags [.], ack 1, win 229, options [nop,nop,TS val 12346 ecr 67890], length 0
14:32:10.124012 IP 192.168.1.100.54321 > 10.0.0.5.80: Flags [P.], seq 1:78, ack 1, win 229, length 77: HTTP: GET / HTTP/1.1
```

---

## Breaking Down Each Line

### Line 1: SYN from Client

plain

```plain
14:32:10.123456 IP 192.168.1.100.54321 > 10.0.0.5.80: Flags [S], seq 1234567890, ...
```

Table

|Part|Meaning|
|:--|:--|
|`14:32:10.123456`|Exact time of packet|
|`192.168.1.100.54321`|**Client** IP and **random source port**|
|`10.0.0.5.80`|**Server** IP and **destination port** (HTTP)|
|`Flags [S]`|**SYN** — "I want to connect"|
|`seq 1234567890`|My starting sequence number is 1234567890|
|`win 29200`|My receive buffer size (how much data I can accept)|
|`options [...]`|Extra capabilities (max segment size, timestamps, window scaling)|
|`length 0`|No data payload — this is just the handshake|

---

### Line 2: SYN-ACK from Server

plain

```plain
14:32:10.123512 IP 10.0.0.5.80 > 192.168.1.100.54321: Flags [S.], seq 987654321, ack 1234567891, ...
```

Table

|Part|Meaning|
|:--|:--|
|`Flags [S.]`|**SYN + ACK** — the dot `.` means ACK|
|`seq 987654321`|Server's starting sequence number|
|`ack 1234567891`|"I expect your next packet to start at 1234567891" (client's seq + 1)|

---

### Line 3: ACK from Client

plain

```plain
14:32:10.123789 IP 192.168.1.100.54321 > 10.0.0.5.80: Flags [.], ack 1, ...
```

Table

|Part|Meaning|
|:--|:--|
|`Flags [.]`|**ACK only** — no SYN, no data, just acknowledgment|
|`ack 1`|"I expect your next packet at 1" (server's seq + 1, relative number in this display)|

> After this, the connection is **ESTABLISHED**. Both sides agree on sequence numbers and can send data.

---

### Line 4: Actual Data (HTTP GET)

plain

```plain
14:32:10.124012 IP ... Flags [P.], seq 1:78, ... length 77: HTTP: GET / HTTP/1.1
```

Table

|Part|Meaning|
|:--|:--|
|`Flags [P.]`|**PUSH + ACK** — "I'm sending data now"|
|`seq 1:78`|This packet contains bytes 1 through 78|
|`length 77`|77 bytes of payload|
|`HTTP: GET / HTTP/1.1`|Decoded application data|

---

## The Closing Handshake (4-Way)

When done, connections close gracefully:

plain

```plain
Client                          Server
  |                                |
  | -------- FIN -------->         |  "I'm done sending."
  |                                |
  | <-------- ACK ---------        |  "Got your FIN."
  |                                |
  | <-------- FIN ---------        |  "I'm also done sending."
  |                                |
  | -------- ACK -------->         |  "Got your FIN. Goodbye."
  |                                |
  [Connection Closed]                [Connection Closed]
```

Table

|Flag|Meaning|
|:--|:--|
|`[F]`|FIN — "I'm finished sending"|
|`[F.]`|FIN + ACK|
|`[R]`|RST — "Reset/abort connection immediately" (error or refused)|

---

## Practice Commands

bash

```bash
# 1. Watch a simple HTTP handshake
sudo tcpdump -i any -nn port 80

# 2. See handshakes only (SYN packets)
sudo tcpdump -i any -nn 'tcp[tcpflags] & tcp-syn != 0'

# 3. See connection closes (FIN packets)
sudo tcpdump -i any -nn 'tcp[tcpflags] & tcp-fin != 0'

# 4. See rejected connections (RST packets)
sudo tcpdump -i any -nn 'tcp[tcpflags] & tcp-rst != 0'

# 5. Full handshake + first data, verbose
sudo tcpdump -i any -nn -v port 80

# 6. Save to file, analyze in Wireshark later
sudo tcpdump -i any -w handshake.pcap port 80
```

---

## Common Issues You'll Spot

Table

|Symptom|What tcpdump Shows|Likely Cause|
|:--|:--|:--|
|Connection refused|Client sends SYN, server replies `[R.]`|Nothing listening on port, or firewall rejects|
|Connection timeout|Client sends SYN, no response|Firewall drops, server down, network issue|
|SYN flood attack|Thousands of `[S]` from random IPs|DDoS / malicious scan|
|Half-open connections|Many `[S]` but no `[S.]` back|Server overloaded, SYN backlog full|

---

## Try It Yourself

1. Open two terminals on your server
    
2. Terminal 1: `sudo tcpdump -i any -nn port 80`
    
3. Terminal 2: `curl -v http://localhost/`
    
4. Watch the 3 lines appear in Terminal 1 — that's your handshake!