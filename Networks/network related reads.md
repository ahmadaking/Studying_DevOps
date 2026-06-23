# [1] network inventory ^network-inventory-block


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


# [3] The Problem: Socket State Bottlenecks

### `SYN-RECV` Pile-Up (SYN Flood / Backlog Exhaustion)

plain

```plain
┌─────────────────────────────────────────┐
│  ATTACKER / OVERLOADED CLIENT           │
│                                         │
│  Sends thousands of SYN packets         │
│  but never completes handshake          │
│         │                               │
│         ▼                               │
│  ┌─────────────┐                        │
│  │  SERVER     │                        │
│  │  :80        │                        │
│  │             │                        │
│  │  SYN Queue: │  ←── Fills up          │
│  │  [SYN][SYN] │      (SYN-RECV state) │
│  │  [SYN][SYN] │                        │
│  │  [SYN]..... │  ←── New legitimate    │
│  │  (FULL!)    │      SYNs dropped!     │
│  │             │                        │
│  │  Accept Queue:                      │
│  │  (empty - no ACKs received)          │
│  └─────────────┘                        │
│                                         │
│  Result: Legitimate users can't connect │
│  Browser spins "Connecting..."            │
└─────────────────────────────────────────┘
```

### `TIME-WAIT` Pile-Up (Port Exhaustion)

plain

```plain
┌─────────────────────────────────────────┐
│  HIGH-TRAFFIC CLIENT / PROXY            │
│                                         │
│  Opens many short connections           │
│  (HTTP/1.0, health checks, API calls)   │
│         │                               │
│         ▼                               │
│  ┌─────────────┐                        │
│  │  LOCAL PORTS│                        │
│  │  32768-60999│  ←── Ephemeral range   │
│  │             │                        │
│  │  [TW][TW]   │  ←── TIME_WAIT sockets │
│  │  [TW][TW]   │      hold ports for    │
│  │  [TW][TW]   │      2*MSL (~60s)     │
│  │  [TW]...... │                        │
│  │  (PORTS     │  ←── New connections   │
│  │   EXHAUSTED)│      can't bind!        │
│  └─────────────┘                        │
│                                         │
│  Result: connect() fails with           │
│  "Cannot assign requested address"      │
│  or massive connection delays             │
└─────────────────────────────────────────┘
```

---

## Detection Commands

### 1. Check `SYN-RECV` Count

bash

```bash
# Quick count of SYN-RECV sockets
ss -tan state syn-recv | wc -l

# See the actual SYN-RECV sockets with details
ss -tan state syn-recv

# Example output showing the problem:
State   Recv-Q   Send-Q   Local Address:Port      Peer Address:Port   Process
SYN-RCV 0        0        203.0.113.10:443         198.51.100.5:54321
SYN-RCV 0        0        203.0.113.10:443         198.51.100.6:54322
SYN-RCV 0        0        203.0.113.10:443         198.51.100.7:54323
... hundreds more ...
```

### 2. Check `TIME-WAIT` Count

bash

```bash
# Quick count
ss -tan state time-wait | wc -l

# See TIME-WAIT sockets with details
ss -tan state time-wait

# Example output:
State      Recv-Q   Send-Q   Local Address:Port           Peer Address:Port
TIME-WAIT  0        0        203.0.113.10:443             198.51.100.50:45678
TIME-WAIT  0        0        203.0.113.10:443             198.51.100.51:45679
TIME-WAIT  0        0        203.0.113.10:443             198.51.100.52:45680
... thousands more ...
```

### 3. Full Socket State Breakdown

bash

```bash
# All TCP states, sorted by count
ss -tan | awk 'NR>1 {print $1}' | sort | uniq -c | sort -rn

# Example output showing healthy vs. problematic:
   4500 TIME-WAIT     ←── PROBLEM if > 10k
    200 ESTAB
     50 LISTEN
     30 SYN-RECV      ←── PROBLEM if > backlog
      5 CLOSE-WAIT
      2 FIN-WAIT-1
```

### 4. Per-Process Socket States

bash

```bash
# Which process owns these sockets?
ss -tanp state syn-recv
ss -tanp state time-wait

# Example:
State   Recv-Q  Send-Q  Local Address:Port    Peer Address:Port   Process
SYN-RCV 0       0       *:443                 *:*                users:(("nginx",pid=1234,fd=100))
```

### 5. Check SYN Backlog Queue

bash

```bash
# Current SYN backlog size
cat /proc/sys/net/ipv4/tcp_max_syn_backlog
# Default: 512 (too small for production)

# Check if queue is actually full (requires ss from iproute2)
ss -tanl | grep -E "State|LISTEN"

# Look at Recv-Q column:
# Recv-Q = Current backlog / Send-Q = Max backlog
State   Recv-Q  Send-Q  Local Address:Port   Process
LISTEN  128     511     *:443                users:(("nginx",1234,fd=6))
#        ↑       ↑
#    Current   Max allowed
#    128/511 = 25% full (OK)
#    511/511 = 100% full (DROPPING SYNs!)
```

### 6. Check Connection Rate (Are You Actually Overloaded?)

bash

```bash
# Packets per second on port 443
watch -n 1 'ss -tan | wc -l'

# Or use netstat for historical counters
netstat -s | grep -E "(SYN|passive|active|reset)"

# Example:
    1500 SYNs to LISTEN sockets dropped    ←── DROPPED = backlog full!
    50000 passive connections opened
    20000 active connections opened
    1000 resets received
```

---

## Diagnosis: Is It SYN-RECV or TIME-WAIT?

Table

|Symptom|Likely Cause|Check|
|:--|:--|:--|
|New connections hang at "Connecting..."|`SYN-RECV` backlog full|`ss -tan state syn-recv`|
|`connect()` fails with "Cannot assign requested address"|`TIME-WAIT` port exhaustion|`ss -tan state time-wait`|
|High CPU, many connections in `SYN-RECV`|SYN flood attack|`ss -tan state syn-recv` + source IPs|
|Intermittent connection failures under load|Either or both|Both counts + kernel logs|
|`dmesg` shows "TCP: drop open request"|`SYN-RECV` overflow|`dmesg|grep -i "drop\|syn"`|

---

## Fixes for `SYN-RECV` Pile-Up

### 1. Increase SYN Backlog

bash

```bash
# Temporary
echo 65536 > /proc/sys/net/ipv4/tcp_max_syn_backlog

# Permanent: /etc/sysctl.d/99-tcp-tuning.conf
net.ipv4.tcp_max_syn_backlog = 65536

# Also increase the application listen backlog
# Nginx: listen 443 ssl backlog=65535;
# PostgreSQL: max_connections + somaxconn
```

### 2. Enable SYN Cookies

bash

```bash
# When backlog fills, use SYN cookies to track connections
# without storing state. Allows legitimate clients through
# during overload.

echo 1 > /proc/sys/net/ipv4/tcp_syncookies

# Permanent
net.ipv4.tcp_syncookies = 1
```

### 3. Increase `somaxconn` (System-Wide Listen Backlog)

bash

```bash
# Maximum backlog for ALL listening sockets
echo 65535 > /proc/sys/net/core/somaxconn

# Permanent
net.core.somaxconn = 65535
```

### 4. Application-Specific: Nginx

nginx

```nginx
# /etc/nginx/nginx.conf
events {
    worker_connections 4096;
    use epoll;
    multi_accept on;
}

server {
    listen 443 ssl backlog=65535;
    #           ↑↑↑↑↑
    #           Must match or exceed somaxconn
}
```

### 5. If It's a DDoS Attack

bash

```bash
# Rate limit SYN packets with iptables
iptables -A INPUT -p tcp --syn -m limit --limit 1/second --limit-burst 3 -j ACCEPT
iptables -A INPUT -p tcp --syn -j DROP

# Or use nftables (modern)
nft add rule inet filter input tcp flags syn limit rate 100/second burst 150 packets accept

# Better: Use cloud DDoS protection (CloudFlare, AWS Shield)
# Or dedicated tool: fail2ban, crowdsec
```

---

## Fixes for `TIME-WAIT` Pile-Up

### 1. Enable `tcp_tw_reuse`

bash

```bash
# Allow reusing TIME-WAIT sockets for new outgoing connections
# SAFE: Only for client-side (outgoing) connections
# Only reuses if timestamp proves old connection is dead

echo 1 > /proc/sys/net/ipv4/tcp_tw_reuse

# Permanent
net.ipv4.tcp_tw_reuse = 1
```

### 2. Enable `tcp_tw_recycle` (DEPRECATED - DO NOT USE)

bash

```bash
# ⚠️ DANGEROUS - Removed in Linux 4.12
# Breaks NAT environments (multiple clients behind one IP)
# NEVER use in production

# Instead, use tcp_tw_reuse + proper connection pooling
```

### 3. Reduce `tcp_fin_timeout`

bash

```bash
# How long to wait in FIN-WAIT-2 before forcing close
# Default: 60 seconds

echo 30 > /proc/sys/net/ipv4/tcp_fin_timeout

# Permanent
net.ipv4.tcp_fin_timeout = 30
```

### 4. Reduce `tcp_keepalive_time`

bash

```bash
# Detect dead connections faster, clean them up
echo 600 > /proc/sys/net/ipv4/tcp_keepalive_time      # 10 minutes
echo 30 > /proc/sys/net/ipv4/tcp_keepalive_intvl      # 30 seconds
echo 3 > /proc/sys/net/ipv4/tcp_keepalive_probes      # 3 probes

# Permanent
net.ipv4.tcp_keepalive_time = 600
net.ipv4.tcp_keepalive_intvl = 30
net.ipv4.tcp_keepalive_probes = 3
```

### 5. Application-Level: Connection Pooling

Python

```python
# BAD: Creating new connection every request (creates TIME-WAIT)
import requests
for i in range(10000):
    r = requests.get('https://api.example.com/data')  # New TCP each time!

# GOOD: Reuse connections with Session (keeps TCP alive)
import requests
session = requests.Session()
for i in range(10000):
    r = session.get('https://api.example.com/data')  # Reuses TCP!

# Nginx upstream keepalive
upstream odoo_backend {
    server 127.0.0.1:8069;
    server 127.0.0.1:8070;
    keepalive 100;  # ← Reuse connections to backend!
}
```

### 6. Use Connection Multiplexing (HTTP/2, HTTP/3)

nginx

```nginx
# HTTP/2 allows multiple requests per TCP connection
# Fewer connections = fewer TIME-WAIT sockets

server {
    listen 443 ssl http2;  # ← Enable HTTP/2
    # ...
}
```

---

## Complete Production Script

bash

```bash
#!/bin/bash
# /opt/scripts/check-socket-health.sh
# Run this when service is "slow"

echo "=== Socket Health Check ==="
echo "Timestamp: $(date)"
echo ""

# 1. Total socket count
TOTAL=$(ss -tan | wc -l)
echo "Total TCP sockets: $TOTAL"

# 2. State breakdown
echo ""
echo "--- State Breakdown ---"
ss -tan | awk 'NR>1 {print $1}' | sort | uniq -c | sort -rn

# 3. SYN-RECV check
SYN_RECV=$(ss -tan state syn-recv | wc -l)
echo ""
echo "SYN-RECV sockets: $SYN_RECV"
if [ "$SYN_RECV" -gt 100 ]; then
    echo "⚠️  WARNING: SYN-RECV high! Possible SYN flood or backlog issue."
    echo "Top sources:"
    ss -tan state syn-recv | awk '{print $5}' | cut -d: -f1 | sort | uniq -c | sort -rn | head -5
fi

# 4. TIME-WAIT check
TIME_WAIT=$(ss -tan state time-wait | wc -l)
echo ""
echo "TIME-WAIT sockets: $TIME_WAIT"
if [ "$TIME_WAIT" -gt 10000 ]; then
    echo "⚠️  WARNING: TIME-WAIT high! Possible port exhaustion."
    echo "Local ports in TIME_WAIT:"
    ss -tan state time-wait | awk '{print $4}' | sort | uniq -c | sort -rn | head -5
fi

# 5. Check if local port range is exhausted
EPHEMERAL_RANGE=$((60999 - 32768 + 1))  # ~28,000 ports
echo ""
echo "Ephemeral port range: 32768-60999 ($EPHEMERAL_RANGE ports)"
echo "TIME-WAIT consuming: ~$TIME_WAIT ports"
if [ "$TIME_WAIT" -gt $((EPHEMERAL_RANGE / 2)) ]; then
    echo "⚠️  WARNING: TIME-WAIT consuming >50% of ephemeral ports!"
fi

# 6. Check SYN backlog
echo ""
echo "--- SYN Backlog ---"
cat /proc/sys/net/ipv4/tcp_max_syn_backlog
cat /proc/sys/net/core/somaxconn

# 7. Check if SYN cookies enabled
echo ""
echo "--- SYN Cookies ---"
cat /proc/sys/net/ipv4/tcp_syncookies

# 8. Check kernel drops
echo ""
echo "--- Kernel Drops ---"
netstat -s | grep -E "(SYN|drop|listen)" | head -10

# 9. Application listen queues
echo ""
echo "--- Application Listen Queues ---"
ss -tanl | grep -E "State|LISTEN"

echo ""
echo "=== Recommendations ==="
if [ "$SYN_RECV" -gt 100 ]; then
    echo "• Increase tcp_max_syn_backlog"
    echo "• Enable tcp_syncookies"
    echo "• Check for DDoS attack"
    echo "• Increase nginx listen backlog"
fi
if [ "$TIME_WAIT" -gt 10000 ]; then
    echo "• Enable tcp_tw_reuse"
    echo "• Reduce tcp_fin_timeout"
    echo "• Implement connection pooling"
    echo "• Enable HTTP/2 for multiplexing"
    echo "• Consider using more backend IPs (not just 127.0.0.1)"
fi
```

---

## Quick Reference: Socket States

Table

|State|Meaning|When It's a Problem|
|:--|:--|:--|
|`LISTEN`|Waiting for connections|Normal|
|`SYN-SENT`|Active open, sent SYN|Normal (brief)|
|`SYN-RECV`|Received SYN, sent SYN-ACK|**Problem if many pile up**|
|`ESTABLISHED`|Connection active|Normal|
|`FIN-WAIT-1`|Sent FIN, waiting for ACK|Normal (brief)|
|`FIN-WAIT-2`|Received ACK for FIN|Normal (brief)|
|`CLOSE-WAIT`|Received FIN, waiting for app close|**Problem if many = app bug**|
|`CLOSING`|Simultaneous close|Rare|
|`LAST-ACK`|Sent FIN, waiting for final ACK|Normal (brief)|
|`TIME-WAIT`|Waiting 2*MSL after close|**Problem if thousands pile up**|
|`CLOSED`|Connection terminated|Normal|

---

## The One-Liner Summary

> **`SYN-RECV` pile-up means your server can't accept new connections fast enough — increase backlog, enable SYN cookies, or you're under attack. `TIME-WAIT` pile-up means you're burning through ephemeral ports — reuse them, pool connections, or use HTTP/2 multiplexing. Both show up in `ss -tan` and both kill performance if ignored.**


---
---


# [4] Socket Exhaustion in Containers: Why `TIME_WAIT` Is Worse

> "**In containers**, socket exhaustion (too many connections in `TIME_WAIT`) is a common production issue fixed with `net.ipv4.tcp_tw_reuse`"

---

## The Container Problem: Shared Kernel, Isolated Resources

plain

```plain
┌──────────────────────────────────────────────────────────────────────────┐
│                           HOST KERNEL                                    │
│                    (One TCP stack for ALL containers)                    │
│                                                                          │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐           │
│  │   Container A   │  │   Container B   │  │   Container C   │           │
│  │   (Odoo App)    │  │  (Nginx Proxy)  │  │  (Monitoring)   │           │
│  │                 │  │                 │  │                 │           │
│  │  Thinks it has  │  │  Thinks it has  │  │  Thinks it has  │           │
│  │  its own ports  │  │  its own ports  │  │  its own ports  │           │
│  │                 │  │                 │  │                 │           │
│  │  But actually   │  │  But actually   │  │  But actually   │           │
│  │  shares kernel  │  │  shares kernel  │  │  shares kernel  │           │
│  │  TCP table!     │  │  TCP table!     │  │  TCP table!     │           │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘           │
│                                                                          │
│  Container A creates 10,000 TIME_WAIT sockets                            │
│  Container B tries to connect — "Cannot assign requested address"        │
│  Container B blames itself, but Container A caused it!                   │
│                                                                          │
│  ═══════════════════════════════════════════════════════════════════════ │
│  The kernel doesn't care about container boundaries for TCP states       │
│  All containers compete for the SAME ephemeral port pool                 │
│  ═══════════════════════════════════════════════════════════════════════ │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## Why Containers Make `TIME_WAIT` Worse

Table

|Factor|Bare Metal / VM|Container|
|:--|:--|:--|
|**Kernel TCP stack**|One per machine|One shared across all containers|
|**Ephemeral port range**|28,000 ports (32768-60999)|Same 28,000 ports for ALL containers|
|**Namespace isolation**|N/A|Network namespace isolates interfaces, NOT TCP state table|
|**Perceived resources**|"I have the whole machine"|"I have my own machine" (illusion)|
|**Actual competition**|Only your own processes|Every container on the host|

> **The container illusion:** Each container thinks it has its own network stack. But the kernel's TCP connection tracking table (`conntrack`) and ephemeral port pool are **host-wide**.

---

## The Scenario: Microservices Talking to Each Other

plain

```plain
┌─────────────────────────────────────────────────────────────────────────┐
│                          KUBERNETES NODE                                 │
│                     (4 containers, heavy API traffic)                    │
│                                                                          │
│  ┌──────────────┐      ┌────────────────┐      ┌──────────────┐          │
│  │  Frontend    │─────►│  API Gateway   │─────►│  Odoo Backend│          │
│  │  (React)     │      │  (Nginx)       │      │  (Python)    │          │
│  │              │◄─────│                │◄─────│              │          │
│  │              │      │                │      │              │          │
│  │  Makes 1000  │      │  Proxies to    │      │  Handles     │          │
│  │  API calls/  │      │  Odoo, then    │      │  request,    │          │
│  │  second      │      │  closes        │      │  closes      │          │
│  │              │      │  connection    │      │  connection  │          │
│  └──────────────┘      └────────────────┘      └──────────────┘          │
│         │                     │                     │                   │
│         │                     │                     │                   │
│         └─────────────────────┴─────────────────────┘                   │
│                               │                                         │
│                               ▼                                         │
│                    ┌─────────────────┐                                 │
│                    │  KERNEL TCP TABLE │                                 │
│                    │                 │                                 │
│                    │  [TW][TW][TW]   │  ←── TIME_WAIT from Frontend→Gateway│
│                    │  [TW][TW][TW]   │                                 │
│                    │  [TW][TW][TW]   │  ←── TIME_WAIT from Gateway→Odoo   │
│                    │  [TW][TW][TW]   │                                 │
│                    │  [TW][TW][TW]   │  ←── TIME_WAIT from Odoo→Database │
│                    │      ...        │                                 │
│                    │  [TW][TW][TW]   │  ←── 50,000+ TIME_WAIT sockets    │
│                    │  (PORTS         │                                 │
│                    │   EXHAUSTED)    │                                 │
│                    │                 │                                 │
│                    │  New connection:  │                                 │
│                    │  "EADDRNOTAVAIL"  │  ←── bind() fails!                │
│                    │  (Cannot assign   │                                 │
│                    │   requested addr)│                                 │
│                    └─────────────────┘                                 │
│                                                                          │
│  Result: ALL containers fail to make new connections                      │
│  Frontend can't reach Gateway. Gateway can't reach Odoo.                │
│  The error appears in Container B, but Container A caused it.            │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Why It Happens: The Math

### Ephemeral Port Calculation

plain

```plain
Host ephemeral range: 32768 - 60999 = 28,232 ports

Each TCP connection uses: (local_ip, local_port, remote_ip, remote_port)

For connections to SAME remote IP:PORT:
    Maximum concurrent = 28,232
    But TIME_WAIT holds each for 2*MSL (~60 seconds by default)

At 1000 connections/second to same backend:
    TIME_WAIT accumulation = 1000 × 60 = 60,000 sockets needed
    Available = 28,232
    Deficit = 31,768 sockets → EXHAUSTION

In containers with multiple services:
    Service A: 500 conn/sec to DB → 30,000 TIME_WAIT
    Service B: 500 conn/sec to API → 30,000 TIME_WAIT
    Total needed: 60,000
    Available: 28,232
    Result: BOTH services fail
```

---

## The Fix: `net.ipv4.tcp_tw_reuse`

### What It Does

plain

```plain
┌─────────────────────────────────────────────────────────────────────────┐
│                    WITHOUT tcp_tw_reuse                                  │
│                                                                          │
│  Connection 1:  Client:32768 ──────► Server:443                         │
│  Close → TIME_WAIT for 60 seconds                                       │
│                                                                          │
│  Connection 2:  Client:32768 ──────► Server:443  ←── BLOCKED!            │
│                 Port 32768 still in TIME_WAIT                             │
│                 Must wait 60 seconds                                     │
│                                                                          │
│  Connection 3:  Client:32769 ──────► Server:443  ←── Uses next port    │
│                 ...                                                      │
│                 Eventually all 28,000 ports in TIME_WAIT                │
│                 New connections fail                                     │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                    WITH tcp_tw_reuse = 1                                 │
│                                                                          │
│  Connection 1:  Client:32768 ──────► Server:443                         │
│  Close → TIME_WAIT for 60 seconds                                       │
│                                                                          │
│  Connection 2:  Client:32768 ──────► Server:443  ←── ALLOWED!          │
│                 Kernel checks:                                          │
│                   • Is this an OUTGOING connection? (yes)                │
│                   • Is the old TIME_WAIT from >1 second ago? (yes)       │
│                   • TCP timestamps enabled? (yes)                        │
│                   • New timestamp > old timestamp? (yes)                 │
│                 → SAFE TO REUSE!                                        │
│                                                                          │
│  Result: Same port reused, no exhaustion                                 │
│  Condition: Only for outgoing connections, not incoming (listening)        │
└─────────────────────────────────────────────────────────────────────────┘
```

### Why It's Safe

Table

|Check|Purpose|
|:--|:--|
|**Outgoing only**|Can't reuse a port that a server is still listening on|
|**Timestamp > 1 second old**|Prevents reusing very recent connections (might confuse network)|
|**TCP timestamps enabled**|Ensures sequence numbers won't collide with old connection|
|**New timestamp > old**|Guarantees the new connection is distinguishable from old|

> **The key safety:** `tcp_tw_reuse` only reuses `TIME_WAIT` for **outgoing** connections. It never reuses a port that a **listening** socket is using.

---

## How to Apply in Containers

### The Problem: Container Isolation vs. Host Kernel

plain

```plain
┌─────────────────────────────────────────────────────────────────────────┐
│  CONTAINER THINKS:                                                       │
│  "I have my own /proc/sys/net/ipv4/tcp_tw_reuse"                        │
│                                                                          │
│  REALITY:                                                                │
│  Writing to /proc/sys in container (even privileged) affects HOST        │
│  All containers share the same kernel parameters                          │
│                                                                          │
│  SOLUTIONS:                                                              │
│  1. Set at host level (affects ALL containers)                          │
│  2. Use init container with sysctl (Kubernetes)                         │
│  3. Use pod security policy / security context                          │
│  4. Use hostNetwork: true (breaks isolation, last resort)               │
└─────────────────────────────────────────────────────────────────────────┘
```

### Kubernetes: Using `sysctl` in Pod Spec

yaml

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: odoo-app
  annotations:
    # Allow unsafe sysctls (cluster-admin must enable)
    security.alpha.kubernetes.io/sysctls: net.ipv4.tcp_tw_reuse=1
    # Or for safe sysctls (Kubernetes 1.11+):
    # No annotation needed for net.ipv4.tcp_tw_reuse (it's safe)
spec:
  containers:
  - name: odoo
    image: odoo:16.0
    securityContext:
      # Required for some sysctl operations
      sysctls:
      - name: net.ipv4.tcp_tw_reuse
        value: "1"
      - name: net.ipv4.tcp_fin_timeout
        value: "15"
      - name: net.ipv4.tcp_keepalive_time
        value: "300"
```

### Docker: Using `--sysctl`

bash

```bash
# Runtime (not persistent)
docker run --sysctl net.ipv4.tcp_tw_reuse=1 odoo:16.0

# Docker Compose
version: '3'
services:
  odoo:
    image: odoo:16.0
    sysctls:
      - net.ipv4.tcp_tw_reuse=1
      - net.ipv4.tcp_fin_timeout=15
      - net.ipv4.tcp_keepalive_time=300
```

### Host-Level: Permanent Setting

bash

```bash
# /etc/sysctl.d/99-container-tcp-tuning.conf
# Apply to ALL containers on this host

# Enable TIME_WAIT reuse for outgoing connections
net.ipv4.tcp_tw_reuse = 1

# Reduce TIME_WAIT duration (default 60s → 30s)
net.ipv4.tcp_fin_timeout = 30

# Reduce FIN_WAIT_2 (orphaned connections)
net.ipv4.tcp_max_orphans = 65536

# Enable TCP timestamps (required for tcp_tw_reuse safety)
net.ipv4.tcp_timestamps = 1

# Increase ephemeral port range
net.ipv4.ip_local_port_range = 1024 65535

# Keepalive to detect dead connections faster
net.ipv4.tcp_keepalive_time = 600
net.ipv4.tcp_keepalive_intvl = 30
net.ipv4.tcp_keepalive_probes = 3

# Apply
sysctl --system
```

---

## Better Fix: Connection Pooling (Application-Level)

`tcp_tw_reuse` is a band-aid. The real fix is not creating so many `TIME_WAIT` sockets.

plain

```plain
┌─────────────────────────────────────────────────────────────────────────┐
│                    WITHOUT CONNECTION POOLING                            │
│                                                                          │
│  Request 1:  New TCP ──► Backend ──► Response ──► Close ──► TIME_WAIT   │
│  Request 2:  New TCP ──► Backend ──► Response ──► Close ──► TIME_WAIT   │
│  Request 3:  New TCP ──► Backend ──► Response ──► Close ──► TIME_WAIT   │
│  ... 1000 requests/second = 60,000 TIME_WAIT in 60 seconds              │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                    WITH CONNECTION POOLING                               │
│                                                                          │
│  Pool:  [Conn1][Conn2][Conn3][Conn4][Conn5]  ←── 5 persistent connections │
│                                                                          │
│  Request 1:  Borrow Conn1 ──► Backend ──► Response ──► Return to pool   │
│  Request 2:  Borrow Conn2 ──► Backend ──► Response ──► Return to pool   │
│  Request 3:  Borrow Conn1 ──► Backend ──► Response ──► Return to pool   │
│  ...                                                                     │
│  No new TCP connections created. No TIME_WAIT generated.                │
│  Only 5 connections ever exist.                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### Nginx Upstream Keepalive

nginx

```nginx
# /etc/nginx/nginx.conf
upstream odoo_backend {
    server 127.0.0.1:8069;
    server 127.0.0.1:8070;
    
    # Keep connections alive to backend
    keepalive 100;           # Maintain 100 idle connections
    keepalive_timeout 60s;   # Close idle connections after 60s
    keepalive_requests 1000; # Reuse connection for 1000 requests
}

server {
    location / {
        proxy_pass http://odoo_backend;
        
        # Critical: HTTP/1.1 and Connection header for keepalive
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        
        # Don't close connection after each request
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Odoo / Python Requests Session

Python

```python
# BAD: New connection every request
import requests
for i in range(10000):
    r = requests.get('http://internal-api:8080/data')  # TIME_WAIT generator!

# GOOD: Reuse session (connection pooling)
session = requests.Session()
adapter = requests.adapters.HTTPAdapter(
    pool_connections=10,    # Connections to keep per host
    pool_maxsize=100,       # Max connections in pool
    max_retries=3,
)
session.mount('http://', adapter)
session.mount('https://', adapter)

for i in range(10000):
    r = session.get('http://internal-api:8080/data')  # Reuses connection!
```

### PostgreSQL Connection Pooling (PgBouncer)

ini

```ini
; pgbouncer.ini
[databases]
odoo_production = host=localhost port=5432 dbname=odoo

[pgbouncer]
listen_port = 6432
listen_addr = 127.0.0.1
auth_type = md5
auth_file = /etc/pgbouncer/userlist.txt

; Pool settings
pool_mode = transaction        ; Reuse connection per transaction
max_client_conn = 10000
default_pool_size = 25         ; Max connections to PostgreSQL
reserve_pool_size = 5
reserve_pool_timeout = 3

; Server connection reuse
server_idle_timeout = 600
server_lifetime = 3600
server_connect_timeout = 15
```

---

## Container-Specific: Using Multiple Local IPs

If you must have many outgoing connections, bypass the port limit by using multiple local IPs.

bash

```bash
# Add 100 IPs to loopback (Linux)
for i in {1..100}; do
    ip addr add 127.0.0.$i/8 dev lo
done

# Nginx upstream with multiple local IPs
upstream backend {
    server 10.0.0.1:443;
}

server {
    location / {
        proxy_bind 127.0.0.1;   # Use specific local IP
        proxy_pass https://backend;
    }
}

# Or use transparent proxy with specific bind
```

Each local IP gets its own 28,000 ephemeral ports:

- 1 IP × 28,000 ports = 28,000 connections
    
- 100 IPs × 28,000 ports = 2,800,000 connections
    

---

## Kubernetes-Specific: Service Endpoint Slices

yaml

```yaml
# Instead of one Service IP, use EndpointSlices
# to distribute across multiple backend IPs
# Each unique (local_ip, local_port, remote_ip, remote_port) tuple
# is a separate connection in the TCP table

apiVersion: discovery.k8s.io/v1
kind: EndpointSlice
metadata:
  name: odoo-backend-1
  labels:
    kubernetes.io/service-name: odoo
addressType: IPv4
ports:
  - name: http
    protocol: TCP
    port: 8069
endpoints:
  - addresses:
      - "10.0.1.10"   # Pod 1
  - addresses:
      - "10.0.1.11"   # Pod 2
  - addresses:
      - "10.0.1.12"   # Pod 3
```

More backend IPs = more unique 4-tuples = more total connections before exhaustion.

---

## Diagnostic Commands for Containers

bash

```bash
# 1. Check TIME_WAIT from inside container (sees ALL host TIME_WAIT!)
kubectl exec -it pod-name -- ss -tan state time-wait | wc -l

# 2. Check from host node (same number!)
ssh node01 "ss -tan state time-wait | wc -l"

# 3. See which container's connections are in TIME_WAIT
# (Need conntrack or host access)
kubectl exec -it pod-name -- cat /proc/net/tcp

# 4. Check if tcp_tw_reuse is enabled (inside container)
kubectl exec -it pod-name -- sysctl net.ipv4.tcp_tw_reuse

# 5. Check actual kernel value (from host)
ssh node01 "sysctl net.ipv4.tcp_tw_reuse"

# 6. Monitor conntrack table (NAT connections)
ssh node01 "conntrack -L | wc -l"
ssh node01 "conntrack -L | grep TIME_WAIT | wc -l"

# 7. Check if conntrack is full (drops packets!)
ssh node01 "conntrack -S"
# Look for "insert_failed" - should be 0

# 8. Container-specific: Check if using host network
kubectl get pod pod-name -o yaml | grep -E "hostNetwork|hostPID"

# 9. Check iptables NAT rules (affects connection tracking)
ssh node01 "iptables -t nat -L -n -v | head -20"

# 10. Full TCP state summary per container IP
kubectl exec -it pod-name -- ss -tan | awk '{print $4}' | cut -d: -f1 | sort | uniq -c
```

---

## Summary Table

Table

|Problem|Symptom|Root Cause|Fix|
|:--|:--|:--|:--|
|`TIME_WAIT` exhaustion|`EADDRNOTAVAIL` on connect|Too many short-lived connections, shared kernel|`tcp_tw_reuse`, connection pooling|
|`SYN-RECV` pile-up|Connections hang at "Connecting"|Backlog too small, SYN flood|Increase backlog, SYN cookies|
|`CLOSE-WAIT` pile-up|Connections stuck closing|Application not closing sockets|Fix application code|
|`conntrack` full|Packet drops, intermittent failures|NAT table full (K8s kube-proxy)|Increase `nf_conntrack_max`, use IPVS mode|
|Port exhaustion per IP|Can't scale beyond ~28k connections|Single source IP|Multiple IPs, IPv6, connection pooling|

---

## The One-Liner Summary

> **Containers share the host kernel's TCP state table. One container's `TIME_WAIT` sockets block all containers from making new connections. `tcp_tw_reuse` allows safe reuse of outgoing `TIME_WAIT` ports, but connection pooling is the real fix — stop creating so many short-lived TCP connections in the first place.**

---
---


# [5] The Problem: Creating a New Connection Every Time

### Without Pooling (What Most Juniors Do)

plain

```plain
┌─────────────────────────────────────────────────────────────────────────┐
│                    YOUR CODE (No Pooling)                                │
│                                                                          │
│  def get_user_data(user_id):                                            │
│      # Step 1: Create a brand new TCP connection                        │
│      conn = socket.create_connection(("database", 5432))  ←── SYN     │
│                                                             handshake   │
│                                                             every time! │
│      # Step 2: Send query                                               │
│      conn.send(f"SELECT * FROM users WHERE id={user_id}")             │
│                                                             │
│      # Step 3: Get response                                             │
│      result = conn.recv(4096)                                           │
│                                                             │
│      # Step 4: CLOSE the connection                                     │
│      conn.close()                                          ←── FIN     │
│                                                             exchange    │
│                                                             → TIME_WAIT │
│      return result                                                      │
│                                                                          │
│  # Called 1000 times per second                                       │
│  for i in range(1000):                                                  │
│      get_user_data(i)        ←── 1000 new connections/sec              │
│                                                                          │
│  Result after 60 seconds:                                               │
│  60,000 connections in TIME_WAIT state                                  │
│  Port exhaustion → "Cannot assign requested address"                     │
└─────────────────────────────────────────────────────────────────────────┘
```

**The issue:** Every function call creates a new TCP connection, uses it once, then throws it away. The kernel must keep the closed connection in `TIME_WAIT` for 60 seconds.

---

## The Solution: Connection Pool

### What Is a Connection Pool?

> **A connection pool is a cache of reusable connections. Instead of creating a new connection for every request, you borrow an existing one, use it, and return it to the pool for the next request.**

Think of it like a **library book system**:

Table

|No Pooling|With Pooling|
|:--|:--|
|You buy a new book every time you want to read|Library has 10 copies|
|Read it once, throw it in trash|Borrow one, read, return it|
|Expensive and wasteful|Next person borrows the same copy|
||Only 10 books ever exist|

---

## Visual: Connection Pool in Action

plain

```plain
┌─────────────────────────────────────────────────────────────────────────┐
│                    WITH CONNECTION POOLING                               │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    CONNECTION POOL (Size: 5)                    │   │
│  │                                                                 │   │
│  │   ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐              │   │
│  │   │Conn1│   │Conn2│   │Conn3│   │Conn4│   │Conn5│              │   │
│  │   │READY│   │READY│   │READY│   │READY│   │READY│              │   │
│  │   └──┬──┘   └──┬──┘   └──┬──┘   └──┬──┘   └──┬──┘              │   │
│  │      │         │         │         │         │                  │   │
│  │      └─────────┴─────────┴─────────┴─────────┘                  │   │
│  │                    Pool Manager                                   │   │
│  │                   (borrows/returns)                                │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                              │                                          │
│                              ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    YOUR APPLICATION CODE                       │   │
│  │                                                                  │   │
│  │  def get_user_data(user_id):                                    │   │
│  │      conn = pool.borrow()   ←── "Give me any available conn"   │   │
│  │      # No TCP handshake! Connection already exists!            │   │
│  │                                                                  │   │
│  │      conn.send(f"SELECT * FROM users WHERE id={user_id}")      │   │
│  │      result = conn.recv(4096)                                  │   │
│  │                                                                  │   │
│  │      pool.return(conn)      ←── "I'm done, put it back"        │   │
│  │      # No close! No TIME_WAIT! Connection stays alive!         │   │
│  │                                                                  │   │
│  │      return result                                              │   │
│  │                                                                  │   │
│  │  # Called 1000 times per second                               │   │
│  │  for i in range(1000):                                          │   │
│  │      get_user_data(i)   ←── Same 5 connections reused!        │   │
│  │                                                                  │   │
│  │  Result: Only 5 TCP connections ever created                    │   │
│  │  Zero TIME_WAIT sockets generated                               │   │
│  │  No port exhaustion                                             │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## The Pool Lifecycle

plain

```plain
┌─────────────────────────────────────────────────────────────────────────┐
│                    POOL LIFECYCLE                                        │
│                                                                          │
│  STEP 1: POOL INITIALIZATION (App Startup)                               │
│  ═════════════════════════════════════════                               │
│                                                                          │
│  pool = ConnectionPool(host="db", port=5432, size=5)                   │
│       │                                                                  │
│       ├──► Create Conn1 ──► TCP Handshake ──► ESTABLISHED              │
│       ├──► Create Conn2 ──► TCP Handshake ──► ESTABLISHED              │
│       ├──► Create Conn3 ──► TCP Handshake ──► ESTABLISHED              │
│       ├──► Create Conn4 ──► TCP Handshake ──► ESTABLISHED              │
│       └──► Create Conn5 ──► TCP Handshake ──► ESTABLISHED              │
│                                                                          │
│       5 connections created ONCE, kept open forever (or timeout)       │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐     │
│  │  Pool: [Conn1][Conn2][Conn3][Conn4][Conn5]                     │     │
│  │        READY  READY  READY  READY  READY                       │     │
│  └─────────────────────────────────────────────────────────────────┘     │
│                                                                          │
│  STEP 2: REQUEST 1                                                       │
│  ═══════════════════                                                     │
│                                                                          │
│  conn = pool.borrow()  ←── Gets Conn1                                   │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐     │
│  │  Pool: [BUSY][Conn2][Conn3][Conn4][Conn5]                     │     │
│  │        Conn1  READY  READY  READY  READY                       │     │
│  │        (in use by Request 1)                                    │     │
│  └─────────────────────────────────────────────────────────────────┘     │
│                                                                          │
│  conn.send("SELECT...")  ←── Reuses existing TCP connection            │
│  result = conn.recv()                                                     │
│  pool.return(conn)  ←── Conn1 goes back to pool                         │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐     │
│  │  Pool: [Conn1][Conn2][Conn3][Conn4][Conn5]                     │     │
│  │        READY  READY  READY  READY  READY                       │     │
│  │        (Conn1 returned, ready for next request)                 │     │
│  └─────────────────────────────────────────────────────────────────┘     │
│                                                                          │
│  STEP 3: REQUEST 2 (Simultaneous with Request 1)                       │
│  ═════════════════════════════════════════════════                     │
│                                                                          │
│  Thread A: conn = pool.borrow()  ←── Gets Conn1                        │
│  Thread B: conn = pool.borrow()  ←── Gets Conn2                        │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐     │
│  │  Pool: [BUSY][BUSY][Conn3][Conn4][Conn5]                     │     │
│  │        Conn1  Conn2  READY  READY  READY                       │     │
│  │        (2 requests being handled)                               │     │
│  └─────────────────────────────────────────────────────────────────┘     │
│                                                                          │
│  Both return their connections → back to READY state                   │
│                                                                          │
│  STEP 4: REQUEST 1000                                                  │
│  ══════════════════════                                                  │
│                                                                          │
│  conn = pool.borrow()  ←── Gets ANY available connection               │
│  (Could be Conn1, Conn3, Conn5 — whichever is free)                     │
│  No new TCP connection created!                                          │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Real Code Examples

### Python: Using `requests.Session` (HTTP Connection Pool)

Python

```python
# ❌ BAD: No pooling — creates new connection every time
import requests

def fetch_data(url):
    response = requests.get(url)  # New TCP connection every call!
    return response.json()

# 1000 calls = 1000 TCP handshakes = 1000 TIME_WAIT sockets
for i in range(1000):
    fetch_data("https://api.example.com/data")


# ✅ GOOD: Session pools connections
import requests

# Session creates a pool of connections to the same host
session = requests.Session()

# Optional: Configure pool size
adapter = requests.adapters.HTTPAdapter(
    pool_connections=10,    # Pools for 10 different hosts
    pool_maxsize=100,       # Keep up to 100 connections per host
    max_retries=3,
)
session.mount('https://', adapter)

def fetch_data(url):
    response = session.get(url)  # Reuses existing connection!
    return response.json()

# 1000 calls = maybe 5-10 TCP connections total
# Connections kept alive, reused, no TIME_WAIT
for i in range(1000):
    fetch_data("https://api.example.com/data")

session.close()  # Optional: closes all pooled connections
```

### Python: PostgreSQL with `psycopg2` Connection Pool

Python

```python
# ❌ BAD: New connection every query
import psycopg2

def get_user(user_id):
    conn = psycopg2.connect(
        host="localhost",
        database="odoo",
        user="odoo",
        password="secret"
    )  # ← TCP handshake + PostgreSQL auth EVERY TIME!
    
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE id=%s", (user_id,))
    result = cur.fetchone()
    
    cur.close()
    conn.close()  # ← TCP close → TIME_WAIT
    return result


# ✅ GOOD: Connection pool
import psycopg2
from psycopg2 import pool

# Create pool ONCE at application startup
connection_pool = psycopg2.pool.ThreadedConnectionPool(
    minconn=5,      # Always keep 5 connections ready
    maxconn=20,     # Maximum 20 connections total
    host="localhost",
    database="odoo",
    user="odoo",
    password="secret"
)

def get_user(user_id):
    # Borrow from pool (no TCP handshake!)
    conn = connection_pool.getconn()
    
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE id=%s", (user_id,))
        result = cur.fetchone()
        cur.close()
        return result
    finally:
        # Return to pool (no TCP close!)
        connection_pool.putconn(conn)

# 1000 queries = same 5-20 connections reused
# Zero new TCP connections after startup
```

### Python: Redis Connection Pool

Python

```python
# ❌ BAD: New connection every operation
import redis

def get_cache(key):
    r = redis.Redis(host='localhost', port=6379)  # New connection!
    return r.get(key)


# ✅ GOOD: Pooled connections
import redis

# Pool created once
redis_pool = redis.ConnectionPool(
    host='localhost',
    port=6379,
    db=0,
    max_connections=50  # Pool size
)

# Client uses pool automatically
r = redis.Redis(connection_pool=redis_pool)

def get_cache(key):
    return r.get(key)  # Reuses connection from pool!
```

### Nginx: Upstream Connection Pool (to Backend)

nginx

```nginx
# ❌ BAD: Default Nginx closes connection after each request
# (HTTP/1.0 behavior without keepalive)

# ✅ GOOD: Keep connections alive to backend
upstream odoo_backend {
    server 127.0.0.1:8069;
    server 127.0.0.1:8070;
    
    # Connection pool to backends!
    keepalive 100;        # Keep 100 idle connections open
    keepalive_timeout 60s; # Close if idle > 60s
    keepalive_requests 1000; # Reuse for 1000 requests each
}

server {
    location / {
        proxy_pass http://odoo_backend;
        
        # Critical: Tell Nginx to keep connections alive
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        
        # Now Nginx maintains a pool of connections to Odoo
        # Instead of creating new TCP for each browser request
    }
}
```

### Java: HikariCP (Database Connection Pool)

java

```java
// ❌ BAD: New connection every query
Connection conn = DriverManager.getConnection(url, user, pass);
// use conn...
conn.close(); // Actually closes TCP!


// ✅ GOOD: HikariCP connection pool
HikariConfig config = new HikariConfig();
config.setJdbcUrl("jdbc:postgresql://localhost:5432/odoo");
config.setUsername("odoo");
config.setPassword("secret");
config.setMaximumPoolSize(10);        // Pool size
config.setMinimumIdle(5);             // Always keep 5 ready
config.setIdleTimeout(300000);        // Close idle after 5 min
config.setConnectionTimeout(20000);   // Wait max 20s for available conn
config.setMaxLifetime(1800000);       // Recycle connection after 30 min

HikariDataSource dataSource = new HikariDataSource(config);

// Borrow from pool
Connection conn = dataSource.getConnection();
// use conn...
conn.close(); // Returns to pool! TCP stays open!
```

---

## Connection Pool vs. No Pool: Side by Side

Table

|Aspect|No Pooling|With Pooling|
|:--|:--|:--|
|**TCP connections created**|One per request|Fixed small number at startup|
|**TCP handshakes**|Thousands per second|5-10 total|
|**TIME_WAIT sockets**|Thousands accumulate|Zero (connections stay open)|
|**Port exhaustion risk**|High|None|
|**Latency per request**|+TCP handshake time (~50ms)|Near zero (connection ready)|
|**CPU usage**|High (handshake crypto)|Low|
|**Memory usage**|Low per connection, but many|Higher per connection, but few|
|**Database load**|High (auth every time)|Low (auth once, reuse)|
|**Complexity**|Simple|Slightly more complex|
|**When connection fails**|Request fails|Pool handles retry, creates new|

---

## The Pool Size Question

plain

```plain
┌─────────────────────────────────────────────────────────────────────────┐
│                    HOW BIG SHOULD THE POOL BE?                         │
│                                                                          │
│  Too Small (Pool = 1):                                                  │
│  ┌─────────┐                                                            │
│  │  Conn1  │◄── Request 1                                              │
│  │  BUSY   │    Request 2 waits...                                    │
│  └─────────┘    Request 3 waits...                                    │
│                 Throughput limited!                                    │
│                                                                          │
│  Too Big (Pool = 1000):                                                 │
│  ┌─────┐┌─────┐┌─────┐...┌─────┐                                      │
│  │Conn1││Conn2││Conn3│   │Conn1000│                                   │
│  │READY││READY││READY│   │READY  │                                   │
│  └─────┘└─────┘└─────┘   └─────┘                                      │
│  Wasted memory, wasted DB connections, wasted file descriptors        │
│                                                                          │
│  Just Right (Pool = 10-50):                                           │
│  ┌─────┐┌─────┐┌─────┐┌─────┐┌─────┐                                  │
│  │BUSY ││BUSY ││BUSY ││READY││READY│                                  │
│  └─────┘└─────┘└─────┘└─────┘└─────┘                                  │
│  Most connections active, few idle, no waiting                          │
│                                                                          │
│  Rule of thumb:                                                         │
│  • CPU-bound app: Pool size ≈ CPU cores × 2                           │
│  • I/O-bound app: Pool size ≈ (Max concurrent requests)                  │
│  • Database: Check max_connections, leave headroom for admin            │
│                                                                          │
│  Formula from PostgreSQL docs:                                          │
│  connections = ((core_count * 2) + effective_spindle_count)             │
│  For SSD/cloud: core_count * 2 is usually enough                        │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## The One-Liner Summary

> **A connection pool is a collection of reusable TCP connections. Instead of creating a new connection for every request (which causes `TIME_WAIT` exhaustion), you create a small fixed number at startup and reuse them. The pool manager hands out connections to requests and takes them back when done. No new TCP handshakes, no new `TIME_WAIT` sockets, no port exhaustion.**