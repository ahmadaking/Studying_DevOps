```bash
# 1. See what sockets your machine has open
ss -tlnp

# 2. Watch a TCP connection being established in real time
curl -v https://httpbin.org/get 2>&1 | grep -E "(Trying|Connected|> <)"

# 3. See that DNS uses UDP (usually) by capturing one query
sudo tcpdump -i any -n port 53 -c 5 &
dig example.com
```


# [1] **`ss`**

| State      | Recv-Q | Send-Q | Local Address:Port | Peer Address:Port | Process                                                                                                                                            |
| ---------- | ------ | ------ | ------------------ | ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| LISTEN     | 0      | 511    | 0.0.0.0:80         | 0.0.0.0:*         | users:(("nginx",pid=2134463,fd=8),("nginx",pid=2134462,fd=8),("nginx",pid=2134461,fd=8),("nginx",pid=2134460,fd=8),("nginx",pid=974217,fd=8))      |
| LISTEN     | 0      | 24     | 127.0.0.1:8081     | 0.0.0.0:*         | users:(("python3",pid=2210180,fd=6),("python3",pid=2210178,fd=6),("python3",pid=2210176,fd=6),("python3",pid=2210135,fd=6))                        |
| LISTEN     | 0      | 128    | 127.0.0.1:8082     | 0.0.0.0:*         | users:(("python3",pid=2210182,fd=6))                                                                                                               |
| LISTEN     | 0      | 16     | 127.0.0.1:8083     | 0.0.0.0:*         | users:(("python3",pid=2183886,fd=6),("python3",pid=2183885,fd=6),("python3",pid=2183864,fd=6))                                                     |
| LISTEN     | 0      | 128    | 127.0.0.1:8084     | 0.0.0.0:*         | users:(("python3",pid=2183888,fd=6))                                                                                                               |
| LISTEN     | 0      | 4096   | 127.0.0.53%lo:53   | 0.0.0.0:*         | users:(("systemd-resolve",pid=656,fd=13))                                                                                                          |
| LISTEN     | 0      | 244    | 127.0.0.1:5432     | 0.0.0.0:*         | users:(("postgres",pid=1933313,fd=6))                                                                                                              |
| LISTEN<br> | 0<br>  | 511    | 0.0.0.0:443        | 0.0.0.0:*         | users:(("nginx",pid=2134463,fd=11),("nginx",pid=2134462,fd=11),("nginx",pid=2134461,fd=11),("nginx",pid=2134460,fd=11),("nginx",pid=974217,fd=11)) |
| LISTEN<br> | 0<br>  | 128    | 0.0.0.0:7812       | 0.0.0.0:*         | users:(("sshd",pid=1940731,fd=3))                                                                                                                  |
| LISTEN<br> | 0<br>  | 511    | [::]:80            | [::]:*            | users:(("nginx",pid=2134463,fd=9),("nginx",pid=2134462,fd=9),("nginx",pid=2134461,fd=9),("nginx",pid=2134460,fd=9),("nginx",pid=974217,fd=9))      |
| LISTEN<br> | 0<br>  | 244    | [::1]: 5432        | [::]:*            | users:(("postgres",pid=1933313,fd=5))                                                                                                              |
| LISTEN<br> | 0      | 511    | [::]:443           | [::]:*            | users:(("nginx",pid=2134463,fd=10),("nginx",pid=2134462,fd=10),("nginx",pid=2134461,fd=10),("nginx",pid=2134460,fd=10),("nginx",pid=974217,fd=10)) |
| LISTEN<br> | 0      | 128    | [::]:7812          | [::]:*            | users:(("sshd",pid=1940731,fd=4))                                                                                                                  |


## from ~# man ss

NAME                                                                                                                                                            
       ss - another utility to investigate sockets                                 

SYNOPSIS                                                                                                                                                    
       ss [options] [ FILTER ]                                                                                                                        

DESCRIPTION                                                                                                                                                   
	  ss is used to dump socket statistics. It allows showing information similar to **`netstat`**.  
	   It can display more TCP and state information than other tools.


## Command Breakdown: `ss -tlnp`

| Flag | Meaning                                                                                                                                                                                                                                                        |
| :--- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `-t` | **TCP** sockets on                                                                                                                                                                                                                                             |
| `-l` | **Listening** sockets only (servers waiting for connectio                                                                                                                                                                                                      |
| `-n` | **Numeric** output (don't resolve hostnames or service na                                                                                                                                                                                                      |
| `-p` | Show **process** info (which program owns the so                                                                                                                                                                                                               |
| -u   | Display UDP so                                                                                                                                                                                                                                                 |
| Show internal TCP information. Below fields may appear:<br>cwnd: congestion window size<br>rtt : rtt is the average round trip time, rttvar is the mean deviation of rtt, their units are millisecond<br>ts : show string "ts" if the timestamp option is set >rtt :  |

---

## Output Explained

Table

|Column|What it means|
|:--|:--|
|`State`|Socket state — all `LISTEN` here|
|`Recv-Q`|Packets in receive queue waiting to be read|
|`Send-Q`|Packets in send queue waiting to be sent|
|`Local Address:Port`|**Where** the service is listening|
|`Peer Address:Port`|**Who** can connect (`*:*` = anyone)|
|`Process`|Program name/PID (empty here, likely need root to see)|

---

## What Each Listening Port Is

Table

|Port|Bound To|Likely Service|
|:--|:--|:--|
|`80`|`0.0.0.0` (all IPv4) + `[::]` (all IPv6)|**HTTP web server** (nginx/Apache)|
|`443`|`0.0.0.0` + `[::]`|**HTTPS web server** (nginx/Apache)|
|`7812`|`0.0.0.0` + `[::]`|**SSH** (your custom admin port)|
|`53`|`127.0.0.53%lo`|**DNS resolver** (systemd-resolved)|
|`5432`|`127.0.0.1` + `[::1]`|**PostgreSQL database** (localhost only)|
|`8081-8084`|`127.0.0.1` only|**Internal apps/services** (not exposed externally)|

---

## Key Takeaways

- **`0.0.0.0`** = listens on **all interfaces**, accessible from **outside**
- **`127.0.0.1`** = listens on **localhost only**, **not accessible externally** (even if UFW allowed it)
- Ports `8081-8084` and `5432` are **internal-only** — safe, no firewall needed
- Your UFW rules (80, 443, 7812) match exactly what's exposed to the internet

- `fd` stands for **file descriptor** — a number the operating system assigns to identify an open file or socket within a process.
## What `fd=6`, `fd=9`, etc. Means Here

Each process has a table of open "files" (which includes network sockets, pipes, actual files, etc.). The number is just the **index** in that table.

Table

|`fd`|What it represents in this output|
|:--|:--|
|`fd=6`|The **listening socket** for that Python/PostgreSQL process on its respective port|
|`fd=8`|nginx worker's **HTTP (port 80)** listening socket|
|`fd=9`|nginx worker's **HTTP IPv6 (port 80)** listening socket|
|`fd=10`|nginx worker's **HTTPS IPv6 (port 443)** listening socket|
|`fd=11`|nginx worker's **HTTPS (port 443)** listening socket|
|`fd=3`|sshd's **IPv4 listening socket** (port 7812)|
|`fd=4`|sshd's **IPv6 listening socket** (port 7812)|
|`fd=5`|PostgreSQL's **IPv6 listening socket** (port 5432)|
|`fd=13`|systemd-resolve's DNS socket (port 53)|

---

## Why Different Numbers?

File descriptors are assigned **in order** as the process opens things:

- `fd=0` = stdin
    
- `fd=1` = stdout
    
- `fd=2` = stderr
    
- `fd=3`, `fd=4`, etc. = whatever the process opens next (sockets, files, pipes)
    

So if a process opens its first socket after stderr, it gets `fd=3` or `fd=4` or whatever number is next available. Different programs open things in different orders, hence different `fd` numbers.

---

## Why Multiple nginx Workers Have the **Same** fd Numbers?

All 5 nginx processes show `fd=8` for HTTP — because nginx uses **`SO_REUSEPORT`** or passes the **same listening socket** to all workers. Each worker inherited the socket at the same file descriptor index in its own process table.

---

## Simple Analogy

Think of it like a **restaurant with multiple order windows**:

- Each window has a number (`fd`)
    
- The same window number can exist at different branches (different processes)
    
- `fd=8` at one nginx worker is the HTTP window — same `fd=8` at another worker is also the HTTP window, but they're separate physical windows
    



```
root@kaz-library-Client-prod:/home/puppexuser# ls -la /proc/974217/fd/
total 0
dr-x------ 2 root root  0 Jun 15 12:10 .
dr-xr-xr-x 9 root root  0 Jun 15 12:07 ..
lrwx------ 1 root root 64 Jun 15 12:10 0 -> /dev/null
lrwx------ 1 root root 64 Jun 15 12:10 1 -> /dev/null
lrwx------ 1 root root 64 Jun 15 12:10 10 -> 'socket:[283378946]'
lrwx------ 1 root root 64 Jun 15 12:10 11 -> 'socket:[283378947]'
lrwx------ 1 root root 64 Jun 15 12:10 12 -> 'socket:[297133458]'
lrwx------ 1 root root 64 Jun 15 12:10 13 -> 'socket:[297133459]'
lrwx------ 1 root root 64 Jun 15 12:10 17 -> 'socket:[297133460]'
lrwx------ 1 root root 64 Jun 15 12:10 18 -> 'socket:[297133461]'
l-wx------ 1 root root 64 Jun 15 12:10 2 -> /var/log/nginx/error.log
lrwx------ 1 root root 64 Jun 15 12:10 23 -> 'socket:[297133462]'
lrwx------ 1 root root 64 Jun 15 12:10 24 -> 'socket:[297133463]'
lrwx------ 1 root root 64 Jun 15 12:10 29 -> 'socket:[297133464]'
l-wx------ 1 root root 64 Jun 15 12:10 3 -> /var/log/nginx/error.log
lrwx------ 1 root root 64 Jun 15 12:10 30 -> 'socket:[297133465]'
l-wx------ 1 root root 64 Jun 15 12:10 4 -> /var/log/nginx/odoo-access.log
l-wx------ 1 root root 64 Jun 15 12:10 5 -> /var/log/nginx/odoo-error.log
l-wx------ 1 root root 64 Jun 15 12:10 7 -> /var/log/nginx/access.log
lrwx------ 1 root root 64 Jun 15 12:10 8 -> 'socket:[283378944]'
lrwx------ 1 root root 64 Jun 15 12:10 9 -> 'socket:[283378945]'
```

This confirms everything. Here's what each file descriptor in your nginx master process (PID 974217) actually maps to:

---

## Standard I/O

Table

|fd|Points To|Meaning|
|:--|:--|:--|
|`0`|`/dev/null`|**stdin** — nginx doesn't read interactive input|
|`1`|`/dev/null`|**stdout** — nginx doesn't write to stdout|
|`2`|`/var/log/nginx/error.log`|**stderr** — errors go here|

---

## Log Files

Table

|fd|Points To|Meaning|
|:--|:--|:--|
|`3`|`/var/log/nginx/error.log`|Error log (duplicate handle)|
|`4`|`/var/log/nginx/odoo-access.log`|**Odoo access log**|
|`5`|`/var/log/nginx/odoo-error.log`|**Odoo error log**|
|`7`|`/var/log/nginx/access.log`|**Main access log**|

---

## Network Sockets (the interesting ones)

Table

| fd                                         | Socket ID            | Matches `ss -tlnp`                                            |
| :----------------------------------------- | :------------------- | :------------------------------------------------------------ |
| `8`                                        | `socket:[283378944]` | **HTTP IPv4** (port 80)                                       |
| `9`                                        | `socket:[283378945]` | **HTTP IPv6** (port 80)                                       |
| `10`                                       | `socket:[283378946]` | **HTTPS IPv4** (port 443)                                     |
| `11`                                       | `socket:[283378947]` | **HTTPS IPv6** (port 443)                                     |
| `12`–`13`, `17`–`18`, `23`–`24`, `29`–`30` | Various socket IDs   | **Active client connections** or upstream backend connections |

---


[Q]
whan to use ss ?
when to prefare ss over other tools?
what is important ss comands for devops ?


[A]

`ss` is the modern replacement for the old `netstat` — faster, more powerful, and directly reads from the kernel. Here's when and why to use it:

---

## When to Use `ss`

Table

| Situation                                    | Why `ss`                                                 |
| :------------------------------------------- | :------------------------------------------------------- |
| **"Is my service running and listening?"**   | `ss -tlnp` — shows listening ports with processes        |
| **"Who's connected to my server?"**          | `ss -tn` — all active TCP connections                    |
| **"Is the database reachable?"**             | `ss -tlnp \| grep 5432` — check if postgres is listening |
| **"Why can't I connect to port X?"**         | `ss -tlnp` — see if anything is actually listening there |
| **"Is nginx talking to my backend?"**        | `ss -tnp` — see established upstream connections         |
| **"Which ports are open/exposed?"**          | `ss -tlnp` — audit for security                          |
| **"Connection is stuck, what's happening?"** | `ss -tn state established` or `ss -tn state close-wait`  |

---

## `ss` vs Other Tools

Table

| Tool                  | Use `ss` Instead When...                                                        | Use Other Tool When...                                 |
| :-------------------- | :------------------------------------------------------------------------------ | :----------------------------------------------------- |
| `netstat`             | Always — `ss` is faster, same syntax, doesn't read `/proc` line-by-line         | Legacy scripts only                                    |
| `lsof -i`             | You need **connection states** (ESTABLISHED, LISTEN, etc.) or **packet queues** | You need **file + network** info together              |
| `nmap`                | Checking **local** ports quickly                                                | Scanning **remote** hosts or doing security audits     |
| `tcpdump`/`wireshark` | You just need **who's connected**, not packet content                           | You need to **see actual packet data**                 |
| `curl`/`wget`         | Testing **if a port is listening** from server side                             | Testing **from client side** or checking HTTP response |

---

## Essential `ss` Commands for DevOps

bash

```bash
# 1. LISTENING ports with processes (most common)
ss -tlnp

# 2. All TCP connections with processes
ss -tnp

# 3. Only ESTABLISHED connections (see active traffic)
ss -tn state established

# 4. Connections to a specific port
ss -tnp | grep :443

# 5. Show UDP sockets too
ss -ulnp

# 6. Show Unix domain sockets (local IPC, Docker, etc.)
ss -xlnp

# 7. Summary stats (total connections per state)
ss -s

# 8. Connections in problematic states
ss -tn state close-wait    # apps not closing properly
ss -tn state time-wait     # normal after close, but too many = port exhaustion
ss -tn state syn-recv      # potential SYN flood attack

# 9. Show connections with memory/queue details
ss -tlnp

# 10. Filter by process name
ss -tnp | grep nginx

# 11. Show timer info (how long until connection closes)
ss -tnpo

# 12. All sockets (TCP + UDP + Unix + raw)
ss -a
```

---

## Quick Decision Tree

plain

```plain
Need to check if service is running?
  → ss -tlnp | grep :PORT

Need to see active traffic/connections?
  → ss -tnp

Need to debug why connections hang?
  → ss -tn state close-wait or time-wait

Need to audit exposed ports?
  → ss -tlnp (check 0.0.0.0 vs 127.0.0.1)

Need packet-level analysis?
  → tcpdump (not ss)
```

---

## Why `ss` Is Faster Than `netstat`

- `ss` reads socket info directly from **kernel memory** via `sock_diag` subsystem
    
- `netstat` parses `/proc/net/tcp` line by line — slower with thousands of connections
    
- `ss` can filter in kernel space before returning data
    

For a busy server with 10,000+ connections, `ss` is **significantly** faster.

---
---

# [2]  `netstat`

### When to Use

- **Legacy systems** where `ss` isn't installed (rare nowadays)
    
- **Scripts** written before `ss` existed that you don't want to rewrite
    
- **Quick compatibility** — same flags work on very old Linux or some BSD systems
    

### Essential Commands for DevOps

bash

```bash
# Listening ports with PIDs (requires sudo for -p)
netstat -tlnp

# All connections
netstat -tnp

# Show routing table
netstat -rn

# Interface statistics
netstat -i

# Show all sockets (including Unix)
netstat -a

# Show statistics by protocol
netstat -s
```

### Quick Decision Tree

plain

```plain
On modern Linux? → Use ss instead
On old system or legacy script? → netstat -tlnp
Need routing info? → ip route (better) or netstat -rn
```

---


#  [3] `lsof`

### from ~# man lsof

NAME                                                                                                                                                                        lsof - list open files                                                                                                                                    

DESCRIPTION                                                                                                                                                                                                                           
- Lsof revision 4.93.2 lists on its standard output file information about files opened by processes for the following UNIX dialects:                                                                                   
            - Apple Darwin 9 and Mac OS X 10.[567]                  
            - FreeBSD 8.[234], 9.0 and 1[012].0 for AMD64-based systems   
	        - Linux 2.1.72 and above for x86-based systems                                                          
            - Solaris 9, 10 and 11
            
        (See the DISTRIBUTION section of this manual page for information on how to obtain the latest lsof revision.)                                                                                                                  

 - An open file may be a regular file, a directory, a block special file, a character special file, an executing text reference, a library, a stream or a network file (Internet socket, NFS file or UNIX domain socket.) A specific file or all the files in a file system may be selected by path.                                                                                                          
- Instead of a formatted display, lsof will produce output that can be parsed by other programs.  See the -F, option description, and the OUTPUT FOR OTHER PROGRAMS section for more information.                                

- In  addition  to  producing  a single output list, lsof will run in repeat mode.  In repeat mode it will produce output, delay, then repeat the output operation until stopped with an interrupt or quit signal.  See the      

       +|-r [t[m]] option description for more information.
---

### When to Use

- **"What process is using this file/port?"** — `lsof` is the go-to
- **File + network together** — e.g., "which process has `/var/log/app.log` open AND port 8080?"
- **Deleted files still held open** — `lsof +L1` finds log files eating disk space
- **When `ss -p` shows no process** — `lsof -i :PORT` often still finds it
- **User-specific open files** — `lsof -u username`
    

### Essential Commands for DevOps

bash

```bash
# What process uses port 8080?
lsof -i :8080

# What process uses port 8080 specifically TCP
lsof -i TCP:8080

# All network connections for a process
lsof -p PID

# Files opened by a specific user
lsof -u puppexuser

# Find deleted files still consuming space (classic disk cleanup)
lsof +L1

# What files does a command have open?
lsof -c nginx

# Show IPv4 only
lsof -i 4

# Show established connections only
lsof -i | grep ESTABLISHED
```

### Quick Decision Tree

plain

```plain
"What process owns this port?" → lsof -i :PORT
"Why is disk full after deleting logs?" → lsof +L1
"What files does this app have open?" → lsof -p PID or lsof -c NAME
Need connection states/queues? → Use ss instead
```




---
---

# [4] `nmap`


### from ~# man lsof
NAME                                                                                                                                                            
       nmap - Network exploration tool and security / port scanner

DESCRIPTION                                                                                                                                              
- Nmap (“Network Mapper”) is an open source tool for network exploration and security auditing. It was designed to **rapidly scan large networks**, although it works fine against single hosts. Nmap uses raw IP packets in novel ways **to determine:
	- what hosts are available on the network**, 
	- **what services (application name and version) those hosts are offering**, 
	- what **operating systems** (and OS versions) **they are running**, 
	- what type of **packet filters/firewalls are in use**, 
	- and dozens of other characteristics. 
	While Nmap is **commonly used for security audits**, many systems and network administrators find it useful for routine tasks such as **network inventory** ==جرد الشبكة : is a comprehensive catalog of all hardware, software, and resources connected to a network. It's the foundation of network management, security, and planning.==, managing service upgrade schedules, and monitoring host or service uptime.                                                                   

- The output from Nmap is a list of scanned targets, with supplemental information on each depending on the options used. 
	- Key among that information is the “interesting ports table”.  That table lists the port number and protocol, service name, and state. 
	- The state is either open, filtered, closed, or unfiltered.  Open means that an application on the target machine is listening for connections/packets on that port.  
	- Filtered means that a firewall, filter, or other network obstacle is blocking the port so that Nmap cannot tell whether it is open or closed.  
	- Closed ports have no application listening on them, though they could open up at  any time. 
	- Ports are classified as unfiltered when they are responsive to Nmap's probes, but Nmap cannot determine whether they are open or closed. 
	- Nmap reports the state combinations open|filtered and closed|filtered when it cannot determine which of the two states describe a port. 
	- The port table may also include software version details when version detection has been requested. 
	- When an IP protocol scan is requested (-sO), Nmap provides information on supported IP protocols rather than listening ports.                                                                                                                                                    

- In addition to the interesting ports table, Nmap can provide further information on targets, including:
	- reverse DNS names,
	- operating system guesses,
	- device types, 
	- and MAC addresses.
- A typical Nmap scan is shown in Example 1. The only Nmap arguments used in this example are -A, to enable OS and version detection, script scanning, and traceroute; -T4 for faster execution; and then the hostname.

### When to Use

- **Security auditing** — scan your own server for open ports
- **Network discovery** — find what hosts are up on a subnet
- **Service version detection** — what's actually running on port 8080?
- **Firewall testing** — did my UFW rules actually block that port?
- **Vulnerability scanning** — check for known open services
    

### Essential Commands for DevOps

bash

```bash
# Scan localhost (check your own exposed ports)
nmap localhost

# Scan specific ports
nmap -p 80,443,8080,22 localhost

# Scan port range
nmap -p 1-65535 localhost

# Service version detection (what's really running?)
nmap -sV -p 80,443 localhost

# Aggressive scan (OS detection, scripts, traceroute)
nmap -A target

# Scan a subnet for live hosts
nmap -sn 192.168.1.0/24

# Fast scan (top 100 ports only)
nmap -F target

# UDP scan (slower, often skipped)
nmap -sU -p 53,123 target

# Output to file
nmap -oN results.txt target
```

### Quick Decision Tree

plain

```plain
Checking local listening ports? → ss -tlnp (faster)
Scanning remote server/firewall rules? → nmap
Finding hosts on network? → nmap -sn 192.168.1.0/24
Need service versions? → nmap -sV
Security audit? → nmap -A
```


---
---

# [5] `tcpdump` / `Wireshark`

`tcpdump` and **Wireshark** are packet analyzers — they capture and inspect raw network traffic. `tcpdump` is command-line, Wireshark is GUI. Both read the same packet data, just present it differently.



NAME                                                                                                                                                            
       tcpdump - dump traffic on a network

DESCRIPTION                                                                                                                                              
- Tcpdump  prints  out a description of the contents of packets on a network interface that match the boolean expression; 
	- the description is preceded by a time stamp, 
	- printed, by default, as hours, minutes, seconds, and fractions of a second since midnight.
	- It can also be run with the -w flag, which causes it to save the packet data to a file for later analysis, and/or with the -r flag, which causes it to read from  a  saved  packet file rather than to read packets from a network interface.
	- It can also be run with the -V flag, which causes it to read a list of saved packet files.
	- In all cases, only packets that match expression will be processed by tcpdump.


### When to Use

- **Packet-level debugging** — see actual data going across the wire
- **"Is the request even reaching the server?"** — `tcpdump` on interface
- **Protocol analysis** — why is this TLS handshake failing?
- **Performance issues** — retransmissions, packet loss, latency
- **Security incident response** — capture traffic for forensics
- **When `ss` shows connections but app doesn't work** — compare what you expect vs what's actually sent
    



### Essential Commands for DevOps

bash

```bash
# Capture on specific interface
tcpdump -i eth0

# Capture specific port
tcpdump -i any port 80

# Capture specific host
tcpdump host 192.168.1.100

# Capture and save to file (for Wireshark analysis)
tcpdump -i any -w capture.pcap port 443

# Read from pcap file
tcpdump -r capture.pcap

# Show HTTP headers only (quick debug)
tcpdump -i any -A -s 0 'tcp port 80 and (((ip[2:2] - ((ip[0]&0xf)<<2)) - ((tcp[12]&0xf0)>>2)) != 0)'

# Capture DNS queries
tcpdump -i any port 53

# Limit packet count
tcpdump -c 100 -i any port 443

# Show packet contents in ASCII
tcpdump -A -i any port 80

# Filter by source IP
tcpdump src 10.0.0.1 and port 443
```

**Wireshark** (GUI) — use when:

- Analyzing `.pcap` files visually
    
- Following TCP streams
    
- Deep protocol inspection (HTTP/2, TLS, etc.)
    
- Filtering with complex expressions
    

### Quick Decision Tree

plain

```plain
"Is the port open?" → ss or nmap
"Is data flowing?" → ss -tn
"WHAT data is flowing / WHY is it failing?" → tcpdump
"Need to analyze saved capture?" → Wireshark
"Performance/retransmission issues?" → tcpdump + Wireshark
```

The user is asking where in the tcpdump output you can see "WHAT data is flowing" — they want to know which part of the tcpdump output shows the actual content/data being transmitted, not just the headers/flags.

Let me explain clearly which parts of tcpdump output show the actual data payload vs just connection metadata. In `tcpdump` output, **"WHAT data is flowing"** appears in different places depending on which flags you use. Here's exactly where to look:

---

## 1. Without Special Flags — Just Headers

bash

```bash
tcpdump -i any -nn port 80
```

Output:

plain

```plain
14:32:10.124012 IP 192.168.1.100.54321 > 10.0.0.5.80: Flags [P.], seq 1:78, ack 1, win 229, length 77: HTTP: GET / HTTP/1.1
```

Table

|Part|What It Shows|
|:--|:--|
|`Flags [P.]`|Just connection state (PUSH + ACK)|
|`seq 1:78`|Byte positions|
|`length 77`|**How much** data (77 bytes)|
|`HTTP: GET / HTTP/1.1`|← **THIS is the actual data** — tcpdump auto-decoded it as HTTP|

**The `HTTP: GET / HTTP/1.1` at the end is the payload content.**

---

## 2. With `-A` Flag — ASCII Content

bash

```bash
tcpdump -i any -nn -A port 80
```

Output:

plain

```plain
14:32:10.124012 IP 192.168.1.100.54321 > 10.0.0.5.80: Flags [P.], seq 1:78, ack 1, win 229, length 77: HTTP: GET / HTTP/1.1
Host: example.com
User-Agent: curl/7.68.0
Accept: */*
```

**`-A` prints the full ASCII payload** — headers, body, everything readable.

---

## 3. With `-X` Flag — Hex + ASCII

bash

```bash
tcpdump -i any -nn -X port 80
```

Output:

plain

```plain
	0x0000:  4500 006d 1c46 4000 4006 0000 c0a8 0164  E..m.F@.@......d
	0x0010:  0a00 0005 d431 0050 0000 0001 0000 0001  .....1.P........
	0x0020:  8018 00e5 0000 0000 0101 080a 0000 0000  ................
	0x0030:  0001 0932 4745 5420 2f20 4854 5450 2f31  ...2GET./.HTTP/1
	0x0040:  2e31 0d0a 486f 7374 3a20 6578 616d 706c  .1..Host:.exampl
	0x0050:  652e 636f 6d0d 0a55 7365 722d 4167 656e  e.com..User-Agen
	0x0060:  743a 2063 7572 6c2f 372e 3638 2e30 0d0a  t:.curl/7.68.0..
```

**`-X` shows hex on the left + ASCII on the right.** The `GET / HTTP/1.1` is visible in the ASCII column.

---

## 4. With `-s0` — Full Packet (Not Truncated)

By default, `tcpdump` only captures the first **68 bytes** or **96 bytes** of a packet. Large payloads get cut off.

bash

```bash
tcpdump -i any -nn -A -s0 port 80
```

**`-s0` means "snap length 0" = capture the entire packet, no truncation.**

---

## Quick Reference: Where Is the Data?

Table

|Flag|Where Data Appears|Best For|
|:--|:--|:--|
|None|End of line: `HTTP: GET /`|Quick glance at protocol|
|`-A`|Full ASCII after headers|Reading text (HTTP, SMTP, DNS)|
|`-X`|Hex dump + ASCII column|Binary protocols, debugging|
|`-s0`|Ensures full payload captured|Large responses, file transfers|
|`-v`|More protocol details|Deep inspection|

---

## Example: Seeing a Full HTTP Request + Response

bash

```bash
sudo tcpdump -i any -nn -A -s0 port 80
```

**Request (client → server):**

plain

```plain
GET /api/users HTTP/1.1
Host: myapp.com
Authorization: Bearer eyJhbG...
Content-Type: application/json

{"name":"John"}
```

**Response (server → client):**

plain

```plain
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 45

{"id":123,"name":"John","created":"2024-01-15"}
```

**This is the "WHAT data is flowing"** — the actual API calls, JSON, headers, tokens, etc.

---

## Important Limitations

Table

|Issue|Why|
|:--|:--|
|**HTTPS (port 443)**|Data is **encrypted** — you see gibberish unless you have the private key|
|**Binary data**|Images, video, protobuf = unreadable ASCII, use `-X`|
|**Large files**|Output floods your terminal, better to `-w file.pcap`|

---

## For HTTPS — You Need the Private Key

bash

```bash
# If you have the server's private key, Wireshark can decrypt:
# Edit → Preferences → Protocols → TLS → (Pre)-Master-Secret log filename
```

Or use `SSLKEYLOGFILE` with browsers. Without this, `tcpdump` on port 443 shows encrypted noise.

---

## Summary

Table

|Question|Answer|
|:--|:--|
|"Is data flowing?"|`ss -tnp` or `tcpdump` flags like `[S]`, `[P.]`|
|**"WHAT data is flowing?"**|**`tcpdump -A` or `-X` — the ASCII/hex payload at the bottom of each packet**|
|"Full content without cuts?"|Add `-s0`|
|"Save for later analysis?"|`tcpdump -w file.pcap` then open in Wireshark|

---
---


# [6] `curl` / `wget`

### When to Use

- **Testing from the client side** — "Can I reach this URL?"
- **HTTP-specific debugging** — headers, redirects, SSL certs, response times
- **API testing** — POST, PUT, DELETE with custom headers
- **Download files** — scripts, backups, testing CDN
- **Checking redirects** — where does this URL actually go?
- **SSL/TLS debugging** — certificate expiry, cipher negotiation
    

### Essential Commands for DevOps

**curl:**
NAME                                                                                                                                                 

       curl - transfer a URL

SYNOPSIS                                                                                                                                             

       curl [options / URLs]

DESCRIPTION                                                                                                                                          

- curl  is  a  tool  to transfer data from or to a server, using one of the supported protocols (DICT, FILE, FTP, FTPS, GOPHER, HTTP, HTTPS,IMAP, IMAPS, LDAP, LDAPS, POP3, POP3S, RTMP, RTSP, SCP, SFTP, SMB, SMBS, SMTP, SMTPS, TELNET and TFTP). The command is  designed  to  work  without user interaction.                                                                                     

- curl  offers  a  busload  of  useful tricks like proxy support, user authentication, FTP upload, HTTP post, SSL connections, cookies, file transfer resume, Metalink, and more. As you will see below, the number of features will make your head spin!

URL                                                                                                                                                  

- The URL syntax is protocol-dependent. You'll find a detailed description in RFC 3986.                                                         
- You can specify multiple URLs or parts of URLs by writing part sets within braces as in:           
			```
			http://site.{one,two,three}.com
			```
			
- or you can get sequences of alphanumeric series by using [] as in:      
         ```
         ftp://ftp.example.com/file[1-100].txt 
            
         ftp://ftp.example.com/file[001-100].txt    (with leading zeros)        
         
         ftp://ftp.example.com/file[a-z].txt
         ```

- Nested sequences are not supported, but you can use several ones next to each other:           
			```
			http://example.com/archive[1996-1999]/vol[1-4]/part{a,b,c}.html
			```

bash

```bash
# Basic GET
curl https://example.com

# Follow redirects [`-L` told curl to **follow every redirect** automatically:]
curl -L https://bit.ly/xxx

# Show response headers only
curl -I https://example.com

# Show request + response headers (verbose)
curl -v https://example.com

# POST JSON data
curl -X POST -H "Content-Type: application/json" -d '{"key":"val"}' https://api.example.com

# Download file
curl -O https://example.com/file.zip

# Save with custom name
curl -o myfile.zip https://example.com/file.zip

# Resume failed download
curl -C - -O https://example.com/large.zip

# Test with specific IP (bypass DNS)
curl --resolve example.com:443:192.168.1.100 https://example.com

# Ignore SSL cert (testing only!)
curl -k https://self-signed.badssl.com

# Show timing breakdown
curl -w "@curl-format.txt" -o /dev/null -s https://example.com

# Send custom headers
curl -H "Authorization: Bearer TOKEN" https://api.example.com

# take backup from odoo db
curl -X POST \
 -F "master_pwd=YOUR_MASTER_PASSWORD" \
 -F "name=YOUR_DATABASE_NAME" \ 
 -F "backup_format=zip" \ 
 -o "/path/to/save/backup_$(date +%F).zip" \ http://localhost:8069/web/database/backup
```


The response **"changes"** because of two `curl` flags: **`-L`** (follow redirects) and **`-v`** (verbose). Here's exactly what happened in each command:

---

## The Redirect Chain

Your server has **3 layers** of responses:

plain

```plain
curl http://...         →  301  →  "Please use HTTPS"
     ↓
curl https://...        →  302  →  "Please go to /web/login"
     ↓
curl https://.../web/login  →  200  →  Actual HTML page
```

---

## Command 1: `curl -vL` (Verbose + Follow Redirects)

bash

```bash
curl -vL http://erp-stage.kapl.org.sa
```

**What you saw:** Huge output with TLS handshake, HTTP/2, cookies, then HTML.

**Why:** `-L` told curl to **follow every redirect** automatically:

1. `http://` → `301` → `https://` (curl follows)
    
2. `https://` → `302` → `/web/login` (curl follows)
    
3. `/web/login` → `200` + HTML (final page shown)
    

`-v` showed all the **behind-the-scenes** connection details (TLS handshake, certificates, HTTP/2 negotiation, cookies).

---

## Command 2: `curl -v` (Verbose, NO Redirect Follow)

bash

```bash
curl -v http://erp-stage.kapl.org.sa
```

**What you saw:** Just the `301 Moved Permanently` HTML page.

**Why:** **No `-L`** = curl **stops** at the first response. It shows you the 301 page with the redirect instruction, but doesn't follow it.

plain

```plain
< HTTP/1.1 301 Moved Permanently
< Location: https://erp-stage.kapl.org.sa/
<html><head><title>301 Moved Permanently</title></head>...
```

---

## Command 3: `curl -L` (Follow Redirects, NOT Verbose)

bash

```bash
curl -L http://erp-stage.kapl.org.sa
```

**What you saw:** Just the final HTML page content.

**Why:** `-L` followed all redirects (same chain as Command 1), but **without `-v`** you only see the **final response body** — no TLS details, no headers, no handshake.

---

## Command 4: `curl` (No Flags)

bash

```bash
curl http://erp-stage.kapl.org.sa
```

**What you saw:** The `301 Moved Permanently` HTML page.

**Why:** No `-L` = **doesn't follow redirects**. Same as Command 2 but without the verbose connection details.

---

## Summary Table

Table

|Command|`-L`?|`-v`?|Result|
|:--|:--|:--|:--|
|`curl -vL`|Yes|Yes|Full journey: TLS + HTTP/2 + cookies + final HTML|
|`curl -v`|No|Yes|Stops at 301, shows connection details only|
|`curl -L`|Yes|No|Final HTML only, no details|
|`curl`|No|No|Stops at 301, shows only the redirect page|

---

## The Redirect Chain Visualized

plain

```plain
┌─────────────────────────────────────────────────────────────┐
│  curl -vL http://erp-stage.kapl.org.sa                        │
│                                                             │
│  Step 1:  HTTP 80                                            │
│    → 301 Redirect to https://                                │
│    curl follows (-L)                                         │
│                                                             │
│  Step 2:  HTTPS 443                                            │
│    → TLSv1.3 handshake                                       │
│    → HTTP/2 302 Redirect to /web/login                       │
│    curl follows (-L)                                         │
│                                                             │
│  Step 3:  HTTPS 443 /web/login                                │
│    → HTTP/2 200 OK                                           │
│    → Set cookies (session_id)                                │
│    → HTML page displayed                                     │
│                                                             │
│  Without -L: You'd only see Step 1's 301 page                │
│  Without -v: You'd only see the final HTML, no handshake     │
└─────────────────────────────────────────────────────────────┘
```

---

## Quick Reference

Table

|Flag|What It Does|
|:--|:--|
|`-L`|**Follow** `301`/`302` redirects automatically|
|`-v`|**Verbose** — show headers, TLS handshake, connection details|
|`-I`|**Headers only** — just check status, no body|
|`-s`|**Silent** — hide progress meter|
|`-o`|Save output to file|

---


**wget:**

NAME                                                                                                                                                 

       Wget - The non-interactive network downloader.

DESCRIPTION                                                                                                                                          

- GNU Wget is a free utility for non-interactive download of files from the Web.  It supports HTTP, HTTPS, and FTP protocols, as well as retrieval through HTTP proxies.

- Wget is non-interactive, meaning that it can work in the background, while the user is not logged on.  This allows you to start a retrieval and disconnect from the system, letting Wget finish the work.  By contrast, most of the Web browsers require constant user's  presence, which can be a great hindrance when transferring a lot of data.
   
bash

```bash
# Download file
wget https://example.com/file.zip

# Download recursively (mirror website)
wget -r -l 5 https://example.com

# Download in background
wget -b https://example.com/large.zip

# Resume download
wget -c https://example.com/large.zip

# Spider mode (check links without downloading)
wget --spider -r https://example.com
```

### Quick Decision Tree

plain

```plain
"Is my web server responding correctly?" → curl -I or curl -v
"API returning wrong data?" → curl -v with headers/body
"Download this file/script?" → curl -O or wget
"Check SSL certificate?" → curl -v (shows cert info)
"Follow redirects?" → curl -L
"Mirror a website?" → wget -r
"Test from outside my network?" → curl from another server
```

---

## Master Quick Decision Tree

plain

```plain
┌─────────────────────────────────────────────────────────┐
│  "Is the service listening locally?"                     │
│  → ss -tlnp                                             │
├─────────────────────────────────────────────────────────┤
│  "What process owns this port?"                          │
│  → lsof -i :PORT                                        │
├─────────────────────────────────────────────────────────┤
│  "Can I reach it from outside?"                          │
│  → nmap -p PORT host  OR  curl from remote              │
├─────────────────────────────────────────────────────────┤
│  "Is data actually flowing?"                             │
│  → ss -tnp (established connections)                    │
├─────────────────────────────────────────────────────────┤
│  "WHAT is being sent / WHY is it broken?"                │
│  → tcpdump -i any port PORT                             │
├─────────────────────────────────────────────────────────┤
│  "Is the HTTP response correct?"                         │
│  → curl -v URL                                          │
├─────────────────────────────────────────────────────────┤
│  "Disk full, deleted files still there?"                 │
│  → lsof +L1                                             │
├─────────────────────────────────────────────────────────┤
│  "Security audit / find exposed ports?"                  │
│  → nmap -A localhost                                    │
└─────────────────────────────────────────────────────────┘
```


---
----
---

# [7] `dig`

`dig` is a DNS lookup tool — it tells you **how domain names translate to IP addresses** and vice versa. Unlike `curl` (which talks to web servers), `dig` talks to **DNS servers**.

## What DNS Does

When you type `erp-stage.kapl.org.sa`, your computer asks a DNS server:

> "What's the IP address for `erp-stage.kapl.org.sa`?"

DNS replies with something like:

> "It's `46.101.173.117`"

`dig` lets you **see this conversation** and **debug DNS issues**.

---

## Basic `dig` Commands

bash

```bash
# Simple lookup
dig erp-stage.kapl.org.sa

# Short answer only
dig +short erp-stage.kapl.org.sa
# Output: 46.101.173.117

# Reverse lookup (IP → domain)
dig -x 46.101.173.117

# Query specific DNS server (e.g., Google)
dig @8.8.8.8 erp-stage.kapl.org.sa

# Trace full resolution path
dig +trace erp-stage.kapl.org.sa

# Check MX records (mail servers)
dig MX kapl.org.sa

# Check TXT records (SPF, verification)
dig TXT kapl.org.sa

# Check NS records (name servers)
dig NS kapl.org.sa

# Check all records
dig ANY kapl.org.sa
```

---

## Reading `dig` Output

bash

```bash
dig erp-stage.kapl.org.sa
```

plain

```plain
; <<>> DiG 9.16.1-Ubuntu <<>> erp-stage.kapl.org.sa
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 12345
;; flags: qr rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1

;; QUESTION SECTION:
;erp-stage.kapl.org.sa.     IN      A

;; ANSWER SECTION:
erp-stage.kapl.org.sa.  300     IN      A       46.101.173.117

;; Query time: 45 msec
;; SERVER: 127.0.0.53#53(127.0.0.53)
;; WHEN: Mon Jun 15 19:56:00 UTC 2026
;; MSG SIZE  rcvd: 67
```

## `;; flags: qr rd ra`

Table

| Flag | Meaning                 | Value in Your Output                                 |
| :--- | :---------------------- | :--------------------------------------------------- |
| `qr` | **Query/Response**      | Present = this is a **response** (not a query)       |
| `rd` | **Recursion Desired**   | Present = client asked server to do recursive lookup |
| `ra` | **Recursion Available** | Present = server **supports** recursive lookups      |

**Other flags you might see:**

Table

| Flag | Meaning                  | When You See It                                          |
| :--- | :----------------------- | :------------------------------------------------------- |
| `aa` | **Authoritative Answer** | Server is the **authority** for this domain (not cached) |
| `tc` | **Truncated**            | Response was too big for UDP, retry with TCP             |
| `ad` | **Authenticated Data**   | DNSSEC validated (with `+dnssec`)                        |
| `cd` | **Checking Disabled**    | Client asked to skip DNSSEC validation                   |

Table

|Section|Meaning|
|:--|:--|
|`QUESTION`|What you asked: "A record for erp-stage.kapl.org.sa?"|
|`ANSWER`|DNS reply: IP is `46.101.173.117`, TTL is 300 seconds|
|`SERVER`|Which DNS server answered (your local `systemd-resolved`)|
|`Query time`|How long the lookup took|
|`status: NOERROR`|Success (other values: `NXDOMAIN` = not found, `SERVFAIL` = server error)|

---

## Record Types Explained

Table

|Type|What It Is|Example Use|
|:--|:--|:--|
|`A`|IPv4 address|`46.101.173.117`|
|`AAAA`|IPv6 address|`2001:db8::1`|
|`CNAME`|Alias to another domain|`www.example.com` → `example.com`|
|`MX`|Mail server|`mail.kapl.org.sa`|
|`TXT`|Text records|SPF, DKIM, verification codes|
|`NS`|Name servers|Who manages this domain's DNS|
|`SOA`|Start of authority|Domain's primary DNS info|

---

## When to Use `dig`

Table

|Situation|Command|Why|
|:--|:--|:--|
|"Is this domain pointing to the right IP?"|`dig +short domain.com`|Quick check after DNS changes|
|"Why can't I reach this site?"|`dig domain.com`|See if DNS resolves at all|
|"Did my DNS change propagate?"|`dig @8.8.8.8 domain.com`|Check Google's DNS vs your local|
|"Is mail configured?"|`dig MX domain.com`|Verify mail server records|
|"What's the TTL?"|`dig domain.com`|See how long records are cached|
|"Is this IP associated with a domain?"|`dig -x 46.101.173.117`|Reverse lookup|

---

## `dig` vs `nslookup` vs `host`

Table

| Tool         | Use Case                                                              |
| :----------- | :-------------------------------------------------------------------- |
| `dig`        | **Full control**, detailed output, debugging — preferred by sysadmins |
| `nslookup`   | Interactive mode, older, Windows default                              |
| `host`       | **Simple output**, just the answer — good for scripts                 |
| `resolvectl` | Modern systemd tool, shows DNS configuration                          |

---

## Practical Example: Debugging Your Server

bash

```bash
# Check your domain points to your server
dig +short erp-stage.kapl.org.sa
# Should return: 46.101.173.117

# Check if DNS is cached (TTL countdown)
dig erp-stage.kapl.org.sa | grep "ANSWER SECTION" -A2
# 300 = 5 minutes, decreases as you query

# Check from different DNS servers
dig @8.8.8.8 erp-stage.kapl.org.sa      # Google
dig @1.1.1.1 erp-stage.kapl.org.sa      # Cloudflare

# If they return different IPs, DNS hasn't fully propagated

# Check reverse DNS (does IP match domain?)
dig -x 46.101.173.117
# Should return: erp-stage.kapl.org.sa.
```

---

## Quick Reference

bash

```bash
dig +short domain.com          # Just the IP
dig @8.8.8.8 domain.com       # Use specific DNS server
dig +trace domain.com         # Show full resolution path
dig MX domain.com             # Mail servers
dig TXT domain.com            # Text/verification records
dig -x 1.2.3.4                # Reverse IP lookup
dig +short CNAME www.example.com   # Find canonical name
```

---

## `dig` vs `curl` — Different Layers

Table

|Tool|Layer|What It Does|
|:--|:--|:--|
|`dig`|**DNS** (Layer 3)|"What's the IP for this name?"|
|`curl`|**HTTP** (Layer 7)|"Send me this web page"|

**Workflow:**

plain

```plain
You type: erp-stage.kapl.org.sa
    ↓
dig finds: 46.101.173.117
    ↓
curl connects to: 46.101.173.117:80 or :443
    ↓
nginx serves: HTTP 301 → HTTPS → HTML page
```

`dig` is for **name resolution debugging**. `curl` is for **web server debugging**.

---


# [8] `resolvectl`

`resolvectl` is the modern **systemd** tool for DNS resolution. It replaces `systemd-resolve` and shows **how your system resolves names**, not just what a DNS server says.

---

## `dig` vs `resolvectl`

Table

|Tool|Queries|Shows|
|:--|:--|:--|
|`dig`|External DNS servers directly|Raw DNS records (A, MX, TXT, etc.)|
|`resolvectl`|Your **local** systemd-resolved service|What your system actually uses, caching, DNS config|

`dig` talks to DNS servers. `resolvectl` talks to **your system's DNS resolver** and shows its behavior.

---

## Essential Commands

bash

```bash
# Resolve a domain (like dig, but through systemd)
resolvectl query erp-stage.kapl.org.sa

# Show DNS configuration for all interfaces
resolvectl status

# Show DNS servers your system uses
resolvectl status | grep "DNS Servers"

# Show cached entries
resolvectl show-cache

# Flush DNS cache (after DNS changes)
resolvectl flush-caches

# Show statistics
resolvectl statistics

# Resolve with specific protocol
resolvectl query --protocol=dns erp-stage.kapl.org.sa
resolvectl query --protocol=llmnr hostname.local

# Show per-interface DNS settings
resolvectl status eth0

# Show what domains are routed where
resolvectl status | grep "DNS Domain"
```

---

## Reading `resolvectl status`

bash

```bash
resolvectl status
```

plain

```plain
Global
         Protocols: +LLMNR +mDNS -DNSOverTLS DNSSEC=no/unsupported
  resolv.conf mode: stub

Link 2 (eth0)
    Current Scopes: DNS
         Protocols: +DefaultRoute +LLMNR -mDNS -DNSOverTLS DNSSEC=no/unsupported
Current DNS Server: 8.8.8.8
       DNS Servers: 8.8.8.8 1.1.1.1
        DNS Domain: kapl.org.sa
```

Table

|Section|Meaning|
|:--|:--|
|`Global`|System-wide settings|
|`Protocols`|What features are enabled (LLMNR, mDNS, DNS-over-TLS)|
|`resolv.conf mode: stub`|systemd-resolved manages `/etc/resolv.conf`|
|`Link 2 (eth0)`|Per-network-interface settings|
|`Current DNS Server`|Which server is actively used right now|
|`DNS Servers`|All configured servers (falls back to next if first fails)|
|`DNS Domain`|Search domain — `hostname` becomes `hostname.kapl.org.sa`|

---

## `resolvectl query` Output

bash

```bash
resolvectl query erp-stage.kapl.org.sa
```

plain

```plain
erp-stage.kapl.org.sa: 46.101.173.117   -- link: eth0
                       (erp-stage.kapl.org.sa)

-- Information acquired via protocol DNS in 45.2ms.
-- Data is authenticated: no
```

Table

|Part|Meaning|
|:--|:--|
|`46.101.173.117`|Resolved IP|
|`-- link: eth0`|Which network interface provided this|
|`protocol DNS`|Used standard DNS (not LLMNR/mDNS)|
|`45.2ms`|How long it took|
|`authenticated: no`|Not DNSSEC-signed|

---

## When to Use `resolvectl` vs `dig`

Table

|Situation|Use|Why|
|:--|:--|:--|
|"What's the IP?" (quick check)|`resolvectl query` or `dig +short`|Both work, `resolvectl` shows cache info|
|"Is my DNS config correct?"|`resolvectl status`|Shows what your system actually uses|
|"DNS changed, why still old IP?"|`resolvectl flush-caches` then `resolvectl query`|Clears local cache|
|"Which DNS server am I using?"|`resolvectl status`|Shows `Current DNS Server`|
|"Debug DNS server response"|`dig`|Raw protocol view, more detail|
|"Check MX/TXT/SOA records"|`dig`|`resolvectl` only does basic A/AAAA queries|
|"Is mDNS/LLMNR working?"|`resolvectl query --protocol=llmnr hostname.local`|Tests local network discovery|

---

## Practical Example: DNS Troubleshooting

bash

```bash
# 1. Check your system's DNS config
resolvectl status | grep -E "DNS Server|Current"

# 2. Try resolving through your system
resolvectl query erp-stage.kapl.org.sa

# 3. If wrong IP or slow, flush cache
resolvectl flush-caches

# 4. Try again
resolvectl query erp-stage.kapl.org.sa

# 5. Compare with direct DNS query (bypass systemd)
dig @8.8.8.8 erp-stage.kapl.org.sa

# 6. If dig works but resolvectl doesn't → systemd-resolved issue
# If both fail → DNS server or network issue
```

---

## Quick Reference

bash

```bash
resolvectl status                    # Full DNS config
resolvectl query domain.com          # Resolve domain
resolvectl flush-caches              # Clear DNS cache
resolvectl show-cache                # Show cached entries
resolvectl statistics                # Performance stats
resolvectl dns eth0 8.8.8.8           # Set DNS server for interface
resolvectl domain eth0 kapl.org.sa   # Set search domain
resolvectl revert eth0               # Reset to defaults
```

---

## Key Difference

Table

|`dig`|`resolvectl`|
|:--|:--|
|Direct to DNS servers|Through your system's resolver|
|Raw protocol details|System behavior and caching|
|All record types (A, MX, TXT, etc.)|Mostly A/AAAA + basic info|
|No cache awareness|Shows cache, TTL, authentication|
|Good for server debugging|Good for **client/system debugging**|

Use `resolvectl` when you suspect **your machine's DNS setup** is the problem. Use `dig` when you suspect **the DNS server or records** are wrong.



---

Table

|Tool|Target (What It Queries/Talks To)|Primary Use For|
|:--|:--|:--|
|`ss`|**Kernel socket table** (local system memory)|See what services are listening, active connections, connection states, queue sizes|
|`lsof`|**Process file descriptor table**|Find which process owns a port/file, detect deleted-but-open files eating disk space|
|`nmap`|**Remote hosts** (active network scanning)|Security audits, discover open ports on remote servers, service version detection|
|`tcpdump`|**Network interface** (raw packets on the wire)|Capture and inspect actual packet content, debug protocol issues, analyze traffic flow|
|`Wireshark`|**Saved `.pcap` files** or live interfaces|Deep visual protocol analysis, TLS decryption, reconstruct conversations, graph traffic|
|`curl`|**HTTP/HTTPS servers** (application layer)|Test web APIs, follow redirects, check headers, download files, debug HTTP responses|
|`wget`|**HTTP/HTTPS/FTP servers**|Download files, mirror websites, resume interrupted downloads|
|`dig`|**DNS servers** (direct protocol queries)|Query specific DNS records (A, MX, TXT, etc.), debug DNS resolution, check propagation|
|`resolvectl`|**Local systemd-resolved service**|Check system's DNS configuration, flush cache, see what resolver actually uses, debug client-side DNS behavior|
|`netstat`|**Kernel network tables** (legacy)|Same as `ss` but older and slower — use only on legacy systems|

---

## Top 3 Things a DevOps Engineer MUST Know About DNS

Since you just ran a DNS capture, here are the non-negotiables:

### 1. **DNS is a Cache Stack, Not a Single Source of Truth**

Your query hit `127.0.0.53` (local cache) → which may have hit `/etc/resolv.conf` → corporate DNS → upstream resolver → authoritative nameserver. **Every layer caches independently.** When you change a DNS record, you're not "propagating" — you're **waiting for TTLs to expire** at each cache layer. That TTL of `189` seconds? That's the only thing controlling how fast your failover or deployment switch happens.

**DevOps impact:** Lower TTLs before migrations. Don't assume `dig` from your laptop matches what your production server sees.

### 2. **DNS Uses UDP (Port 53) by Default, But Falls Back to TCP**

Small queries (like yours, 67 bytes) fly over UDP — fast, stateless. But large responses (DNSSEC, SPF/TXT records, zone transfers) exceed the UDP packet size and **must use TCP**. If your security groups or firewall only allow UDP/53, you'll get mysterious truncated responses or resolution failures.

**DevOps impact:** Always allow **both** UDP/53 and TCP/53 in your VPC security groups, container egress rules, and firewall policies.

### 3. **"It's Always DNS" is a Meme Because It's True**

Before any application connection happens, a DNS lookup must succeed. If DNS is slow or failing, your microservices, Kubernetes pods, and CI/CD pipelines will all look like they're experiencing "network outages" — even when the target service is perfectly healthy. Your `dig` + `tcpdump` combo is the **first diagnostic tool** you should reach for, not `ping` or `curl`.

**DevOps impact:** Monitor DNS resolution time from inside your pods/nodes, not just external health checks. CoreDNS failures in Kubernetes are a classic source of "intermittent" service unavailability.

---

## Quick Follow-Up Lab

Want to see the actual packets? Run this **without** the background `&` so output stays synchronized:

bash

```bash
# Terminal 1: Watch DNS (run this first)
sudo tcpdump -i any -n port 53 -l

# Terminal 2: Trigger a fresh lookup (bypass cache with a random subdomain)
dig +norecurse $(date +%s).test.ensan25.dev.exp-sa.com
```

The `+norecurse` flag forces the server to not use its cache, and the random subdomain ensures a cache miss — you'll see the full packet flow.


----
---

