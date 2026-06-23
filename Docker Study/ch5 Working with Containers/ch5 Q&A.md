# [1] why need to drop capabilities?

[Q] 
```
docker create \
  --name myapp \
  --hostname app-01 \           # UTS namespace — container's own hostname
  --env NODE_ENV=production \    # Environment variables
  --env-file ./secrets.env \     # Load env from file
  --workdir /app \               # Working directory inside container
  --user 1000:1000 \             # Run as non-root (UID:GID)
  --read-only \                  # Make root filesystem read-only
  --restart unless-stopped \     # Auto-restart policy
  --memory 512m \                # Memory limit (cgroups)
  --cpus 1.0 \                   # CPU limit (cgroups)
  --cap-drop ALL \               # Drop all Linux capabilities
  --cap-add NET_BIND_SERVICE \   # Add back specific capability
  -v app-data:/data \            # Named volume
  -p 8080:80 \                   # Port mapping
  nginx:alpine
```

we used 
  ```
  --user 1000:1000 \             # Run as non-root (UID:GID)
  ```

and 
```
 --read-only \                  # Make root filesystem read-only
```

why need to drop capabilities?

[A]

Great question — this is the core of **defense in depth**. Each flag protects against a _different_ attack vector. Using one does not make the others redundant.

---

## The Three Layers Protect Different Things

Table

|Flag|Protects Against|Does NOT Protect Against|
|:--|:--|:--|
|`--user 1000:1000`|Running as root inside the container|Kernel-level exploits; capabilities still in the process bounding set|
|`--read-only`|Modifying application code/binaries|Network attacks; killing processes; mounting filesystems|
|`--cap-drop ALL`|Using Linux kernel privileges|Writing to volumes; normal file operations as UID 1000|

---

## Why `--user 1000:1000` Is Not Enough

Even if the app runs as UID 1000, the **container process still carries a bounding set of capabilities** in the Linux kernel. These aren't actively used by UID 1000, but they are _waiting_.

**The setuid binary problem:** Many images contain binaries with the `setuid` bit (e.g., `ping`, `sudo`, `passwd`). If an attacker compromises the app and finds such a binary, they can execute it to become **root inside the container** — and instantly inherit all the capabilities in the bounding set.

bash

```bash
# Without --cap-drop ALL:
# Attacker as UID 1000 → finds setuid binary → becomes root
# → now has CAP_SYS_ADMIN, CAP_NET_RAW, CAP_SYS_PTRACE, etc.
# → can mount filesystems, escape container, debug other processes

# With --cap-drop ALL:
# Attacker as UID 1000 → becomes root via setuid binary
# → bounding set is EMPTY → has zero capabilities
# → cannot mount, cannot escape via capability-based paths
```

---

## Why `--read-only` Is Not Enough

`--read-only` prevents writes to the root filesystem (`/usr`, `/etc`, `/bin`). But capabilities allow **kernel operations** that have nothing to do with filesystem writes:

Table

|Capability|What Attacker Could Do Without `--cap-drop ALL`|
|:--|:--|
|`CAP_NET_RAW`|Craft raw packets, ARP spoof, ping sweep the network|
|`CAP_SYS_PTRACE`|Attach to and inject code into other containers' processes|
|`CAP_SYS_ADMIN`|Mount filesystems, pivot_root, container escape|
|`CAP_KILL`|Send SIGKILL to any process on the host (including host PID 1)|
|`CAP_CHOWN`|Change ownership of files on writable volumes|

Also, `--read-only` doesn't stop writes to:

- **Named volumes** (`/data` in your example)
    
- **`/tmp`, `/dev/shm`, `/var/run`** (unless you explicitly mount them as `noexec`)
    
- **Network sockets** or **process manipulation**
    

---

## Why `--cap-drop ALL` Is Not Enough

Dropping capabilities doesn't change the fact that the process is still UID 1000 and can:

- Write to any volume mounted at `/data`
    
- Read application source code
    
- Make outbound network connections
    
- Consume CPU/memory (unless limited by cgroups)
    

That's why you need all three.

---

## The Real Attack Scenario

Imagine an attacker exploits an **RCE vulnerability** in your nginx app:

plain

```plain
1. Attacker gets shell as UID 1000 inside container
   │
   ├── --user 1000:1000 blocks: writing to /usr/share/nginx, installing rootkits
   │
   ├── --read-only blocks: modifying nginx binaries, config files
   │
   └── --cap-drop ALL blocks: 
       ├── Mounting a new filesystem to escape
       ├── Using raw sockets to attack the host network
       ├── PTRACE'ing into other containers
       └── Even if they find a setuid binary and become root → zero capabilities
```

**Without `--cap-drop ALL`, the attacker only needs to find ONE setuid binary or ONE kernel exploit that requires a capability. With `--cap-drop ALL`, that entire class of attacks vanishes.**

---

## The Analogy: Office Building Security

> **The container is an office in a shared building.**

- **`--user 1000:1000`** = "You are a regular employee, not the building manager"
    
- **`--read-only`** = "You can't remodel the office or change the furniture"
    
- **`--cap-drop ALL`** = "Even if you steal the manager's ID badge, the magnetic strip has been deactivated — you can't open the server room, the electrical panel, or the other tenants' offices"
    

---

## One More Subtlety

In your example, you added `--cap-add NET_BIND_SERVICE` back. This is the **minimal privilege** pattern:

bash

```bash
--user 1000:1000 \
--cap-drop ALL \
--cap-add NET_BIND_SERVICE
```

This works because modern Docker supports **ambient capabilities** — it can grant `NET_BIND_SERVICE` to a non-root user so nginx can bind to port 80 **without** needing root privileges. Without this, UID 1000 couldn't bind to port 80.

---

## Bottom Line

Table

|Question|Answer|
|:--|:--|
|"Doesn't `--user 1000` make `--cap-drop` unnecessary?"|No — capabilities are in the bounding set waiting for a privilege escalation|
|"Doesn't `--read-only` make `--cap-drop` unnecessary?"|No — capabilities enable non-filesystem attacks (network, process, mount)|
|"Doesn't `--cap-drop` make `--user 1000` unnecessary?"|No — UID 1000 can still write to volumes and exfiltrate data|

**Use all three. They are independent security layers.**

---
---


## [2] What Is the "State Store"?

The Docker daemon maintains a **persistent database** of everything it manages — containers, images, networks, volumes, and their configurations. Think of it as Docker's "registry of record."

Where it lives:

- **On disk:** `/var/lib/docker/containers/<container-id>/` (config, logs, metadata)
    
- **Also:** `/var/lib/docker/buildx/` or legacy `boltdb` files for the daemon's internal state
    

---

### What "Registers" Means

When Docker "registers" a newly created container, it writes a permanent record containing:

Table

|Data Written|Why It Matters|
|:--|:--|
|**Container ID** (64-char hex)|Globally unique identifier|
|**Name** (`myapp` or `nostalgic_einstein`)|Human-readable handle|
|**Image reference** (`nginx:alpine`)|What the container was built from|
|**HostConfig**|Port mappings, volume mounts, restart policy, CPU/memory limits|
|**NetworkSettings**|IP address, bridge network, MAC address|
|**Mount points**|Where OverlayFS layers, volumes, and tmpfs are attached|
|**State** (`created`, `running`, `exited`)|Current lifecycle status|
|**Labels**|Your metadata (`app=todo-api`, `env=production`)|

---

### Why This Step Exists

Without registration, the container would be a **ghost process** — running on the system but invisible to Docker.

bash

```bash
# After 'docker create', the container exists in the state store
# even though no process is running
docker ps -a
# → CONTAINER ID   IMAGE    COMMAND   CREATED   STATUS    NAMES
# → abc123...      nginx    "nginx"   2s ago    Created   myapp
```

The state store is what makes these commands work:

Table

|Command|What It Reads From|
|:--|:--|
|`docker ps`|State store (filtering by status)|
|`docker inspect myapp`|State store (full JSON config)|
|`docker start myapp`|State store (finds the container spec to execute)|
|`docker rm myapp`|Deletes the state store entry + filesystem|

---

### The Analogy: Hospital Patient Registration

> **Creating a container without registering** = A patient walks into a hospital, gets a bed, but nobody wrote their name down. The nurses can't find their chart, can't give meds, and if they leave, there's no record they were ever there.
> 
> **Registering in the state store** = The patient gets a wristband, a chart in the system, a room assignment, and a billing record. Now every department can look them up by ID or name. Even if they're just sleeping (not actively being treated), the hospital knows they exist.

---

### What Happens If the State Store Breaks?

If `/var/lib/docker` gets corrupted:

- `docker ps` might show containers that no longer have running processes
    
- Or hide containers that are still running (orphaned processes)
    
- This is why you never manually delete files from `/var/lib/docker` — always use `docker rm`
    

---

### Bottom Line

**"Registers the container in its state store" = The Docker daemon writes a permanent metadata record so it can track, manage, and reference the container throughout its entire lifecycle, even before the actual process starts.**


---
---

# [3] **Inbound vs. Outbound Traffic**

## The Analogy: Your Apartment Building

> **Your container = Your apartment** **The host = The apartment building** **The internet = The city outside**

Table

|Direction|Apartment Analogy|Network Meaning|
|:--|:--|:--|
|**Outbound**|You walk out of your apartment, through the building lobby, to the city|Container initiates a connection **to** the outside world|
|**Inbound**|A delivery person comes from the city, through the lobby, to your apartment|Outside world initiates a connection **to** the container|

---

## Outbound: Container → Outside

**What it is:** The container wants to reach something external — download a package, call an API, query a database.

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│  ┌───────────┐                          │
│  │ Container │  "I want to reach Google"│
│  │ 172.17.0.2│ ─────► NAT ─────► eth0   │
│  │           │    (docker0 masquerade)  │
│  │           │    Source IP rewritten   │
│  │           │    to 10.0.0.5 (host IP) │
│  └───────────┘                          │
│         │                               │
│         ▼                               │
│    8.8.8.8 (Google DNS)                 │
│    "Reply goes to 10.0.0.5"             │
│         │                               │
│         ▼                               │
│    Host receives reply, NAT table       │
│    knows to forward to 172.17.0.2       │
└─────────────────────────────────────────┘
```

**How it works:**

- Container sends packet with source IP `172.17.0.2` (private, non-routable)
- Docker's `iptables` rule on `docker0` bridge **rewrites (masquerades)** the source IP to the host's IP (`10.0.0.5`)
- Google replies to `10.0.0.5`
- Host's NAT table remembers: "this connection belongs to `172.17.0.2`"
- Host forwards the reply to the container
    

**No port mapping needed** — outbound is allowed by default.

bash

```bash
# From inside the container
docker exec myapp curl https://api.github.com
# → Works! Outbound is NAT'd automatically.
```

---

## Inbound: Outside → Container

**What it is:** Someone on the internet wants to reach your container's service — visit your website, call your API.

**The problem:** The container has a private IP (`172.17.0.2`). No one on the internet can route to it directly. Private IPs are not reachable from the outside.

**The solution:** Port mapping (`-p`).

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│  Public IP: 10.0.0.5:8080               │
│         │                               │
│         ▼                               │
│    iptables DNAT rule:                  │
│    "8080 on host → 80 on container"     │
│         │                               │
│         ▼                               │
│  ┌─────────┐                            │
│  │ Container│  "I see traffic on port 80"│
│  │ 172.17.0.2│ ◄────── Port 80           │
│  │         │                            │
│  └─────────┘                            │
│         ▲                               │
│    "Reply goes back through             │
│     the same path, NAT un-done"         │
└─────────────────────────────────────────┘
```

**How it works:**

bash

```bash
docker run -d -p 8080:80 nginx
#    ↑host    ↑container
#    port     port
```

1. Browser hits `http://10.0.0.5:8080`
    
2. Host's `iptables` sees port 8080, rewrites destination to `172.17.0.2:80`
    
3. Container's nginx receives the request on port 80
    
4. Reply goes back through the same path, destination IP rewritten back to `10.0.0.5`
    

**Verify the DNAT rule:**

bash

```bash
sudo iptables -t nat -L DOCKER -n --line-numbers
# → DNAT tcp -- anywhere anywhere tcp dpt:8080 to:172.17.0.2:80
```

---

## Visual Summary

plain

```plain
┌─────────────────────────────────────────────────────────┐
│                      INTERNET                           │
│                                                         │
│   User's Browser          External API (Google, AWS)    │
│        │                         ▲                      │
│        │    INBOUND              │    OUTBOUND          │
│        │    (port 8080)          │    (any port)        │
│        ▼                         │                      │
│┌──────────────┐                  │                      │
││  Host:8080   │◄─────────────────┘                      │
││  10.0.0.5    │  NAT (iptables DNAT)                    │
│└──────┬───────┘                                         │
│       │                                                 │
│       ▼  Port mapping                                   │
│┌──────────────┐                                         │
││  Container   │                                         │
││  172.17.0.2  │◄──────────────────────────────────────┘
││  Port 80     │  NAT (iptables MASQUERADE)
│└──────────────┘
└─────────────────────────────────────────────────────────┘
```

Table

|Direction|Who Initiates|Needs `-p`?|NAT Type|
|:--|:--|:--|:--|
|**Outbound**|Container|No|MASQUERADE (source IP rewritten)|
|**Inbound**|External client|Yes|DNAT (destination IP rewritten)|

---

## Common Confusion

**"I can `curl google.com` from my container, but I can't `curl` my container from my laptop."**

- **Outbound works** because NAT is automatic.
    
- **Inbound fails** because no one knows the private IP `172.17.0.2`, and private IPs are not routable on the internet. You need `-p` to punch a hole through the host.
    

---

## Analogy: Office Building with Reception

> **Outbound:** You walk out of your office, through the lobby, to the street. The doorman lets you out. No appointment needed.
> 
> **Inbound:** A client wants to visit your office. They can't just walk into your office — they don't know your room number, and the building has a single public address. So you tell them: _"Come to the building at 10.0.0.5, ask for extension 8080 at reception."_ The receptionist (iptables DNAT) forwards them to your office (port 80).


---
---

# [4] **NAT Masquerade**

## Simple Definition

> **Masquerade** = Hiding your private IP behind a public IP, like wearing a mask.

The host "wears the mask" of its public IP when speaking on behalf of the container. The outside world sees the host, not the container.

---

## The Problem

Your container has a private IP like `172.17.0.2`. If it sends a packet to Google with this source IP:

plain

```plain
Container → Google
Source: 172.17.0.2
Dest:   8.8.8.8

Google replies to 172.17.0.2
```

**Google drops the reply.** Why? Because `172.17.0.2` is a **private IP** (RFC 1918). Routers on the internet are configured to discard packets with private source or destination IPs. Private IPs only exist inside local networks.

---

## The Solution: Masquerade

Before the packet leaves the host, **iptables rewrites the source IP** to the host's public IP:

plain

```plain
Container → Host (iptables) → Internet → Google
Source: 172.17.0.2     →     Source: 10.0.0.5
Dest:   8.8.8.8              Dest:   8.8.8.8

Google replies to 10.0.0.5
Host receives it, looks up NAT table, forwards to 172.17.0.2
```

**The container is "masquerading" as the host.**

---

## Visual

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│  Public IP: 10.0.0.5                    │
│         ▲                               │
│         │ MASQUERADE                    │
│         │ "Rewrite source to 10.0.0.5"  │
│  ┌──────┴──────┐                        │
│  │   iptables  │                        │
│  │  NAT table  │                        │
│  │  172.17.0.2:34567 → 10.0.0.5:45678  │
│  └──────┬──────┘                        │
│         │                               │
│  ┌──────┴──────┐                        │
│  │  Container  │                        │
│  │ 172.17.0.2  │ "curl google.com"      │
│  │ Port 34567  │                        │
│  └─────────────┘                        │
└─────────────────────────────────────────┘
```

---

## The Actual iptables Rule

bash

```bash
sudo iptables -t nat -L POSTROUTING -n -v
```

You'll see something like:

plain

```plain
Chain POSTROUTING (policy ACCEPT)
target     prot opt source               destination
MASQUERADE  all  --  172.17.0.0/16       0.0.0.0/0
```

**What this means:**

- `POSTROUTING` = After routing decision, as packet leaves
- `MASQUERADE` = Rewrite source IP to the outgoing interface's IP
- `172.17.0.0/16` = Any Docker container on the default bridge
- `0.0.0.0/0` = Going anywhere
    

---

## Masquerade vs. DNAT

Table

| |Masquerade|DNAT|
|:--|:--|:--|
|**Direction**|Outbound (container → outside)|Inbound (outside → container)|
|**What changes**|Source IP|Destination IP|
|**Why**|Private IPs can't route on internet|No one knows the private IP|
|**Docker flag**|Automatic, no flag needed|`-p 8080:80`|
|**iptables chain**|POSTROUTING|PREROUTING|

---

## Analogy: Company Mail Room

> Your company has one public address: `123 Main St`.
> 
> **You (container)** send a letter to a client. Your return address is `Room 302, Internal Building` — the client can't reply to that.
> 
> The **mail room (masquerade)** rewrites your return address to `123 Main St` before sending it out.
> 
> When the client replies to `123 Main St`, the mail room looks at the tracking number, knows it belongs to you, and delivers it to `Room 302`.

---

## Bottom Line

**Masquerade** = The host pretends to be the container on the internet, so replies come back to the host, which then forwards them to the correct container.


---
---

# [5] **NAT — Network Address Translation**

## Simple Definition

> **NAT** is a router/firewall feature that rewrites IP addresses in packets as they pass through. It lets many devices with **private IPs** share a single **public IP** to reach the internet.

Think of it as a **mail forwarding service** for IP addresses.

---

## Why NAT Exists

There aren't enough public IPv4 addresses for every device. So networks use **private IP ranges** internally:

Table

|Range|Use|
|:--|:--|
|`10.0.0.0 – 10.255.255.255`|Large networks|
|`172.16.0.0 – 172.31.255.255`|Medium networks (Docker uses `172.17.x.x`)|
|`192.168.0.0 – 192.168.255.255`|Home/small office networks|

**The rule:** Private IPs work fine _inside_ a network, but **the internet drops them**. NAT solves this by translating private ↔ public at the boundary.

---

## How NAT Works (Two Directions)

### Outbound: Private → Public

plain

```plain
Your laptop (192.168.1.50) wants to visit google.com

┌─────────┐      ┌─────────────┐      ┌─────────┐
│ Laptop  │ ──►  │   Router    │ ──►  │ Google  │
│192.168.1.50│   │ (NAT box)   │      │8.8.8.8  │
└─────────┘      └─────────────┘      └─────────┘
                      │
                      ▼ NAT rewrites source IP
                 "192.168.1.50" → "203.0.113.5"
                      (router's public IP)

Google replies to 203.0.113.5
Router remembers: "this belongs to 192.168.1.50"
Forwards it to your laptop
```

### Inbound: Public → Private

plain

```plain
Someone wants to reach your web server

┌─────────┐      ┌─────────────┐      ┌─────────┐
│ Client  │ ──►  │   Router    │ ──►  │ Server  │
│ anywhere│      │ (NAT box)   │      │192.168.1.10│
└─────────┘      └─────────────┘      └─────────┘
                      │
                      ▼ NAT rewrites destination IP
                 "203.0.113.5:80" → "192.168.1.10:80"
                      (port forwarding rule)
```

---

## NAT in Docker

Docker uses NAT in **both directions** automatically:

Table

|Direction|Docker Action|What You See|
|:--|:--|:--|
|**Container → Internet**|Source NAT (MASQUERADE)|`172.17.0.2` becomes host's IP|
|**Internet → Container**|Destination NAT (DNAT)|Host port `8080` becomes container port `80`|

bash

```bash
# This creates a DNAT rule
docker run -p 8080:80 nginx

# This creates a MASQUERADE rule (automatic)
docker run nginx
# container curls google.com → host rewrites source IP
```

---

## The Analogy: Apartment Building Reception

> **NAT = The building's reception desk**
> 
> - **Outbound:** You (apartment 302) send a letter. Your return address is "Apt 302" — useless to someone outside. The receptionist crosses it out and writes "123 Main St, Building A" instead. When the reply arrives, the receptionist sees your apartment number in the log and hands it to you.
>     
> - **Inbound:** A delivery arrives at "123 Main St, Building A, Dock 8080." The receptionist checks the log: "Dock 8080 goes to apartment 302, door 80." They forward it.
>     
> 
> Without the receptionist (NAT), nothing gets in or out correctly.

---

## Bottom Line

**NAT = The mechanism that lets private IPs talk to the public internet by rewriting addresses at the network boundary.**

In Docker, NAT is the invisible glue that makes container networking work without giving every container its own public IP.