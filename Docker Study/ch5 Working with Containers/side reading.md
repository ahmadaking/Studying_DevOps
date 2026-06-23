# [1] What Are Linux Capabilities?

In Linux, the `root` user traditionally has **all powers**. But Linux kernel engineers realized root's powers can be split into **fine-grained privileges** called _capabilities_.

Table

|Capability|What It Lets You Do|
|:--|:--|
|`CAP_NET_BIND_SERVICE`|Bind to network ports below 1024 (like 80, 443)|
|`CAP_CHOWN`|Change file ownership (`chown`)|
|`CAP_SETUID`|Change process user ID|
|`CAP_SYS_ADMIN`|Mount filesystems, pivot_root, tons of admin ops|
|`CAP_NET_RAW`|Create raw network packets (ping, packet sniffing)|
|`CAP_SYS_PTRACE`|Trace/debug other processes|

There are ~40 capabilities. By default, Docker containers run as `root` inside the container — but Docker drops most dangerous capabilities and keeps only a small whitelist.

---

## `--cap-drop ALL`

This flag **removes every single capability** from the container's process.

bash

```bash
docker run --cap-drop ALL nginx
```

**Effect:** The process inside the container has **zero special privileges**, even if it runs as `root` (UID 0). It becomes a regular user in terms of what it can do to the system.

**Analogy:** Imagine a security guard who normally carries a keyring with 40 keys (open any door, access the vault, shut off power, etc.). `--cap-drop ALL` takes away the entire keyring. The guard can still stand there and look imposing, but they can't open any doors.

---

## `--cap-add NET_BIND_SERVICE`

This adds **one specific capability back** after dropping everything.

bash

```bash
docker run --cap-drop ALL --cap-add NET_BIND_SERVICE nginx
```

**Effect:** The container can **only** bind to privileged ports (0-1024). It cannot do anything else that requires root privileges.

**Why this pattern?** Nginx wants to listen on port 80 (a privileged port). Without `CAP_NET_BIND_SERVICE`, even root inside the container can't bind to port 80.

**Analogy:** After taking away the guard's entire keyring, you hand back **exactly one key** — the key to the front lobby. They can't access the vault, the server room, or the electrical panel. Just the lobby.

---

## The Full Security Pattern

This is the **principle of least privilege** in action:

bash

```bash
docker run -d \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --read-only \
  --user 1000:1000 \
  nginx:alpine
```

Table

|Flag|Security Purpose|
|:--|:--|
|`--cap-drop ALL`|Start from zero trust|
|`--cap-add NET_BIND_SERVICE`|Grant only the minimum needed|
|`--read-only`|Prevent filesystem modifications|
|`--user 1000:1000`|Don't run as root|

---

## Production Relevance

Table

|Without Cap Restrictions|With Cap Restrictions|
|:--|:--|
|If an attacker escapes the container, they have ~14 default Docker capabilities|They have **only** what you explicitly granted|
|A compromised app can mount filesystems, modify network config, trace processes|Even if the app is compromised, it can't pivot to deeper attacks|
|Compliance auditors flag your containers|Passes security audits and CIS Docker Benchmark|

**Real-world example:** The 2019 runc container escape vulnerability (CVE-2019-5736) was significantly harder to exploit if the container had dropped `CAP_SYS_ADMIN`.

---

## Interview Questions

**Junior:** What does `--cap-drop ALL` do?

> It removes all Linux capabilities from the container process, stripping it of all special privileges.

**Mid-Level:** Why would you drop all capabilities and then add one back?

> It's defense in depth. You start from zero privileges and explicitly whitelist only what the application strictly needs. This limits the blast radius if the container is compromised.

**Senior:** Can a container with `--cap-drop ALL --cap-add NET_BIND_SERVICE` still be dangerous?

> Yes, but the attack surface is much smaller. It can bind to low ports but can't mount filesystems, change users, load kernel modules, or debug other processes. However, if the app itself has vulnerabilities (e.g., RCE), the attacker is still inside the application — capability dropping just prevents _container escape_ and _host compromise_.


---
---

# [2] The 7 Primary Linux Namespaces

Linux isolates different kernel resources using seven distinct namespace types: [1](https://www.redhat.com/en/blog/7-linux-namespaces), [2](https://dev.to/ajinkya_singh_2c02bd40423/understanding-linux-namespaces-a-guide-to-process-isolation-4gbg)

1. **Mount (mnt)**: Isolates filesystem mount points, ensuring that processes in different namespaces have their own view of the directory tree. [1](https://medium.com/@ozbillwang/understanding-cgroups-and-namespaces-in-linux-the-foundations-of-containerization-e0e565eb236e), [2](https://dev.to/ajinkya_singh_2c02bd40423/understanding-linux-namespaces-a-guide-to-process-isolation-4gbg)
2. **Process ID (PID)**: Isolates process trees, giving each environment its own independent PID hierarchy. [1](https://medium.com/@ozbillwang/understanding-cgroups-and-namespaces-in-linux-the-foundations-of-containerization-e0e565eb236e)
3. **Network (net)**: Provides a completely independent network stack (interfaces, IP addresses, routing tables, port numbers). [1](https://www.abhik.ai/concepts/systems/namespaces), [2](https://medium.com/@ozbillwang/understanding-cgroups-and-namespaces-in-linux-the-foundations-of-containerization-e0e565eb236e)
4. **User (user)**: Isolates user and group IDs, allowing a process to run as **`root`** inside a container while functioning as an unprivileged user on the host machine. [1](https://www.youtube.com/watch?v=XgThPoL9mPE&t=2405), [2](https://cubepath.com/docs/advanced-topics/linux-namespaces-and-cgroups), [3](https://dev.to/ajinkya_singh_2c02bd40423/understanding-linux-namespaces-a-guide-to-process-isolation-4gbg), [4](https://www.redhat.com/en/blog/7-linux-namespaces)
5. **UTS (UNIX Time-Sharing)**: Isolates the system hostname and domain name. [1](https://www.redhat.com/en/blog/7-linux-namespaces), [2](https://medium.com/@ozbillwang/understanding-cgroups-and-namespaces-in-linux-the-foundations-of-containerization-e0e565eb236e)
6. **Inter-Process Communication (IPC)**: Segregates *shared memory*, *message queues*, and *semaphores*. [1](https://www.redhat.com/en/blog/7-linux-namespaces), [2](https://medium.com/@ozbillwang/understanding-cgroups-and-namespaces-in-linux-the-foundations-of-containerization-e0e565eb236e)
7. **Control Group (cgroup)**: Isolates the view of cgroup root directories to hide system resource constraints from enclosed processes. [1](https://dev.to/ajinkya_singh_2c02bd40423/understanding-linux-namespaces-a-guide-to-process-isolation-4gbg), [2](https://medium.com/@ozbillwang/understanding-cgroups-and-namespaces-in-linux-the-foundations-of-containerization-e0e565eb236e)


# [3] Routing table in Linux
A routing table in Linux is ==a set of rules maintained by the kernel that dictates where network traffic should be sent==. It acts as a digital map, telling your system which network interface to use and which gateway (or next hop) to pass the packet to reach its destination. [[1](https://blog.sdn.clinic/2025/01/linux-routing-fundamentals/), [2](https://www.coursera.org/articles/routing-table), [3](https://documentation.ubuntu.com/core/explanation/system-snaps/network-manager/how-to-guides/routing-tables/), [4](https://www.cyberciti.biz/faq/what-is-a-routing-table/)]

Understanding how these tables work and knowing how to manage them is a fundamental part of Linux networking. [[1](https://www.cyberciti.biz/faq/what-is-a-routing-table/)]

Key Components of a Route

When you look at a routing table, each line represents a specific rule. The main components include:

- **Destination:** The target IP address, subnet, or network where the packet is headed.
- **Gateway:** The IP address of the next router or device that will forward your packet closer to its destination. (If the destination is on your local network, this is usually shown as `*`).
- **Genmask (Subnet Mask):** Determines the size of the destination network.
- **Interface (dev):** The physical or virtual network card (e.g., `eth0`, `wlan0`) used to send the traffic.
- **Metric:** The "cost" of the route. If there are multiple ways to reach a target, the kernel prefers the route with the lowest metric. [[1](https://www.youtube.com/watch?v=zstdOS_6ajY&t=414), [2](https://www.geeksforgeeks.org/linux-unix/route-command-in-linux-with-examples/), [3](https://en.wikipedia.org/wiki/Routing_table), [4](https://datahacker.blog/index.php?option=com_content&view=article&id=55&catid=52), [5](https://blog.sdn.clinic/2025/01/linux-routing-fundamentals/)]

The Default Default Route

If your Linux machine tries to send traffic to an IP address that isn't listed in any specific route, it sends it to the **default gateway**. In a routing table, this is typically represented by a destination of `0.0.0.0` or `default`. [[1](https://opensource.com/business/16/8/introduction-linux-network-routing), [2](https://blog.sysxplore.com/p/ep2-networking-in-linux-routing-deep-dive), [3](https://www.cyberciti.biz/faq/what-is-a-routing-table/)]

Linux Routing Tables

Linux can actually maintain multiple routing tables (up to 255) to handle complex networking, such as VPNs or multi-interface setups. However, the most important ones you will interact with are: [[1](https://www.youtube.com/watch?v=zstdOS_6ajY&t=414)]

- **The Main Table (Table 254):** This is where your standard, day-to-day network routes are stored.
- **The Local Table (Table 255):** Automatically maintained by the Linux kernel, this holds high-priority routes for your machine's own IP addresses and broadcast addresses. [[1](https://serverfault.com/questions/851221/what-is-the-local-routing-table-used-for), [2](https://community.openvpn.net/openvpn/ticket/1399), [3](https://www.youtube.com/watch?v=zstdOS_6ajY&t=414)]

How to View and Manage Routing Tables

You can check and manipulate your routing tables using the modern `ip` command or the legacy `route` tool. [[1](https://www.geeksforgeeks.org/linux-unix/route-command-in-linux-with-examples/)]

**1. View your active routing table:**  
To see your system's current routes, use [ip route](https://documentation.ubuntu.com/core/explanation/system-snaps/network-manager/how-to-guides/routing-tables/): [[1](https://www.hostzealot.com/blog/how-to/what-is-routing-building-routing-tables-in-linux), [2](https://www.geeksforgeeks.org/linux-unix/route-command-in-linux-with-examples/)]

bash

```
ip route show
```

Use code with caution.

---
---


# [4] OverlayFS
**OverlayFS** is the layered, copy-on-write filesystem that makes Docker images efficient. Here's the full breakdown:

---

## Level 1 — 30 Seconds

> OverlayFS stacks multiple filesystem layers so containers can share read-only base layers while writing changes to a separate, thin top layer — like tracing paper over a blueprint.

---

## Level 2 — 5 Minutes

Docker images are built in **layers** — each instruction in a Dockerfile (`FROM`, `RUN`, `COPY`) creates a new layer. These layers are **read-only** and shared across containers. When you run a container, Docker adds a **thin writable layer** on top called the _container layer_. OverlayFS merges these layers so the container sees a single unified filesystem. If a process writes to a file in a lower (read-only) layer, OverlayFS **copies it up** to the writable layer first, then applies the change — this is **copy-on-write (CoW)**. This means 100 containers from the same image share the base layers (saving disk space), but each has its own isolated writable layer. When the container is deleted, the writable layer is deleted too — unless you use volumes.

---

## Level 3 — 30 Minutes Deep Dive

### 1. The Problem Without OverlayFS

Imagine building 10 containers from an Ubuntu image without layers:

plain

```plain
Container 1: Ubuntu base + app → 500MB
Container 2: Ubuntu base + app → 500MB
Container 3: Ubuntu base + app → 500MB
...
Total: 5GB (same files duplicated 10 times!)
```

Every container would need its own full copy of the base OS. Slow to start, wasteful on disk.

---

### 2. How OverlayFS Solves It

OverlayFS uses two (or more) directories:

Table

|Layer|Role|Writable?|Shared?|
|:--|:--|:--|:--|
|**Lowerdir** (one or more)|Base image layers|Read-only|Yes, across containers|
|**Upperdir**|Container changes|Yes|No, per-container|
|**Workdir**|Temporary work space|Yes|Internal to OverlayFS|
|**Merged**|The unified view|—|What the container sees|

plain

```plain
┌─────────────────────────────────────┐
│  Merged (what container sees)       │
│  /bin, /etc, /usr, /app, /data...   │
│  (union of all layers)                │
├─────────────────────────────────────┤
│  Upperdir (container layer)         │
│  • modified /etc/nginx/nginx.conf     │
│  • new /app/tmp/cache.txt           │
│  • deleted /usr/share/doc/...         │
│  (thin, per-container)                │
├─────────────────────────────────────┤
│  Lowerdir 2 (image layer: RUN npm i)│
│  /app/node_modules/...              │
│  (read-only, shared)                  │
├─────────────────────────────────────┤
│  Lowerdir 1 (image layer: FROM node)│
│  /usr/bin/node, /lib/...            │
│  (read-only, shared)                  │
├─────────────────────────────────────┤
│  Lowerdir 0 (base: alpine/ubuntu)   │
│  /bin/sh, /etc/passwd, /lib/...     │
│  (read-only, shared by ALL images)  │
└─────────────────────────────────────┘
```

---

### 3. The Copy-on-Write (CoW) Mechanism

**Scenario:** Container wants to modify `/etc/nginx/nginx.conf` which exists in a lower layer.

plain

```plain
Step 1: Container opens /etc/nginx/nginx.conf for writing
        │
        ▼
Step 2: OverlayFS detects the file is in a lower (read-only) layer
        │
        ▼
Step 3: COPY the file UP to the upperdir (container layer)
        │
        ▼
Step 4: Modify the copy in upperdir
        │
        ▼
Step 5: Future reads see the modified version (upperdir masks lowerdir)
```

**Key insight:** The original file in the lower layer is **never touched**. Other containers using the same image still see the pristine original.

---

### 4. Docker Image Layers in Practice

bash

```bash
# Build a simple image
cat > Dockerfile << 'EOF'
FROM alpine:latest
RUN apk add --no-cache nginx
COPY ./my-config.conf /etc/nginx/conf.d/default.conf
EOF

docker build -t mynginx .
```

Each line creates a layer:

Table

|Dockerfile Line|Layer|Size|Reusable?|
|:--|:--|:--|:--|
|`FROM alpine:latest`|Base OS|5MB|Yes, by ALL alpine-based images|
|`RUN apk add nginx`|Nginx binaries|2MB|Yes, by any image with this exact layer|
|`COPY my-config.conf`|Config file|1KB|Only if config file hash matches|

---

### 5. Inspecting Layers

bash

```bash
# See the layers of an image
docker history mynginx

# Output:
# IMAGE          CREATED BY                                      SIZE
# abc123...      COPY ./my-config.conf /etc/nginx/...           1.02kB
# def456...      RUN apk add --no-cache nginx                   2.1MB
# 789xyz...      /bin/sh -c #(nop)  CMD ["/bin/sh"]             0B
# <missing>      FROM alpine:latest                               5.61MB
```

bash

```bash
# See the actual filesystem layers on disk
docker image inspect mynginx --format='{{json .RootFS.Layers}}'

# Output (each is a SHA256 of a layer tarball):
# [
#   "sha256:a1b2c3d4...",
#   "sha256:e5f6g7h8...",
#   "sha256:i9j0k1l2..."
# ]
```

---

### 6. Where the Layers Live on Disk

bash

```bash
# Docker storage location
/var/lib/docker/overlay2/

# Each container has its own upperdir + merged view
ls /var/lib/docker/overlay2/
# → <layer-hash>/          (image layers, read-only)
# → <container-hash>/      (container layer, writable)
#   ├── diff/              (upperdir — the actual changes)
#   ├── merged/            (the unified view mounted into container)
#   └── work/              (OverlayFS work directory)
```

---

### 7. The Analogy: Tracing Paper Over Blueprints

> **Lowerdir (image layers) = Architectural blueprints**
> 
> - Printed on thick paper, permanent, shared by all construction teams
>     
> - Many buildings use the same blueprint set
>     
> 
> **Upperdir (container layer) = Tracing paper on top**
> 
> - Thin, transparent, per-building
>     
> - An architect draws a red line on the tracing paper to modify a wall
>     
> - The original blueprint underneath is untouched
>     
> - Other buildings using the same blueprint are unaffected
>     
> 
> **Merged view = What the construction crew sees**
> 
> - They see the blueprint + the redline modifications as one unified plan
>     
> 
> **Copy-on-Write = When you want to erase a wall**
> 
> - The wall is drawn on the blueprint (lower layer)
>     
> - You can't erase the blueprint — it's read-only
>     
> - So you trace the wall onto your tracing paper, then draw an X through it
>     
> - From now on, everyone looking at your building sees "no wall"
>     
> - But the blueprint still has the wall for other buildings
>     

---

### 8. Production Implications

Table

|Scenario|OverlayFS Behavior|Best Practice|
|:--|:--|:--|
|**Image pull**|Downloads only missing layers|Use common base images to maximize cache hits|
|**Container start**|Mounts existing layers + new upperdir|Near-instant startup|
|**Container writes**|CoW copies files to upperdir|Heavy writes to the container layer are slow — use volumes|
|**Container delete**|Upperdir is removed|Stateless by default — persist data in volumes|
|**Image build cache**|Reuses unchanged layers|Order Dockerfile from least-changing to most-changing|

---

### 9. Why Container Writes Can Be Slow

bash

```bash
# BAD: Writing large files to the container layer
docker run -d myapp
# App writes 1GB log file to /var/log/app.log
# → OverlayFS copies the entire file to upperdir on first write
# → Slow, and lost when container is removed

# GOOD: Write to a named volume (bypasses OverlayFS)
docker run -d -v app-logs:/var/log myapp
# → Direct write to ext4/xfs volume, no CoW overhead
# → Persists after container deletion
```

---

### 10. Interview Questions

**Junior:** What is a Docker image layer?

> An image layer is a read-only filesystem snapshot. Each Dockerfile instruction creates a new layer. Layers are stacked using OverlayFS, and multiple containers can share the same read-only layers.

**Mid-Level:** How does copy-on-write work in Docker?

> When a container modifies a file from a read-only image layer, OverlayFS copies that file to the container's writable upper layer before applying the change. The original layer remains untouched, so other containers are unaffected.

**Senior:** Why is `RUN apt-get update && apt-get install` better than two separate `RUN` commands?

> Each `RUN` creates a new layer. Combining them into one layer means the intermediate update files are never committed to a layer, keeping the image smaller. Also, if the install command changes, Docker's build cache invalidates from that point — but if they were separate, `apt-get update` would be cached (stale) while only the install would re-run.

**Senior+:** A container is writing heavily to `/tmp`. How does this affect performance, and how would you optimize?

> Heavy writes to the container layer trigger CoW overhead and bloat the upperdir. I'd mount `/tmp` as a `tmpfs` mount (`--tmpfs /tmp:rw,noexec,nosuid,size=100m`) for in-memory speed, or use a named volume if persistence is needed. For build stages, I'd ensure `/tmp` is cleaned before the layer is committed.


---
---

# [5] **Container Network Types**

## Level 1 — 30 Seconds

> Docker provides five network modes: **bridge** (default isolated), **host** (shares host stack), **none** (loopback only), **container** (shares another container's network), and **overlay** (multi-host Swarm). Each trades isolation for performance or complexity.

---

## Level 2 — 5 Minutes

Docker's networking is pluggable, but **five built-in modes** cover most use cases. 
- **Bridge** is the default: each container gets a private IP on a virtual subnet, NATs through the host for outbound, and port mappings (`-p`) expose services inbound. 
- **Host** mode removes all isolation — the container binds directly to the host's interfaces, useful for high-performance or multicast workloads. 
- **None** provides only loopback, for air-gapped security. 
- **Container** mode lets a sidecar share the network namespace of another container (common in Kubernetes pods). 
- **Overlay** networks span multiple Docker hosts using VXLAN tunnels, enabling service discovery across a Swarm cluster.
In production, 
- bridge networks are standard for single-host apps, 
- host mode is rare and risky, 
- and overlay is largely replaced by Kubernetes CNI plugins.

---

## Level 3 — 30 Minutes Deep Dive

### 1. Bridge Network (Default)

bash

```bash
docker run -d nginx:alpine                    # Uses default bridge
docker run -d --network my-net nginx:alpine   # Uses custom user-defined bridge
```

**Two sub-types:**

Table

|Type|Name|Behavior|
|:--|:--|:--|
|**Default bridge**|`bridge`|No DNS between containers; manual `--link` (legacy)|
|**User-defined bridge**|`docker network create my-net`|Built-in DNS; containers resolve by name|

**Architecture:**

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│  ┌─────────┐    ┌─────────┐   docker0   │
│  │  web    │◄──►│   db    │  172.17.0.1 │
│  │172.17.0.2│    │172.17.0.3│  bridge    │
│  │ veth0   │    │ veth1   │  interface  │
│  └────┬────┘    └────┬────┘             │
│       └──────────────┘                   │
│              NAT                        │
│         10.0.0.5:8080 ──► 172.17.0.2:80 │
│              (port mapping)              │
└─────────────────────────────────────────┘
```

**Port mapping mechanics:**

bash

```bash
docker run -d -p 8080:80 nginx
# Host 8080 ──► Container 80 (via iptables DNAT)
```

**Inspect the NAT rules:**

bash

```bash
sudo iptables -t nat -L DOCKER -n
# → DNAT tcp -- anywhere anywhere tcp dpt:8080 to:172.17.0.2:80
```

**Custom bridge (preferred for multi-container apps):**

bash

```bash
docker network create my-app
docker run -d --name web --network my-app nginx
docker run -d --name api --network my-app node:18

# DNS resolution works automatically
docker exec api ping web
# → PING web (172.18.0.2): 56 data bytes
```

**Production relevance:**

- Default bridge is legacy; use custom bridges for service discovery
- Each custom bridge gets its own subnet (e.g., `172.18.0.0/16`)
- Containers on different bridges cannot communicate (network segmentation)
    

---

### 2. Host Network

bash

```bash
docker run -d --network host nginx:alpine
```

**What happens:**

- Container shares the host's **network namespace** entirely
- No virtual interface, no NAT, no port mapping needed
- Container sees `eth0`, `lo`, `docker0` — everything
    

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│  ┌─────────────────────────────────┐    │
│  │         Container               │    │
│  │  (no network namespace)         │    │
│  │  Binds directly to host eth0    │    │
│  │  Port 80 = Host port 80         │    │
│  └─────────────────────────────────┘    │
│              eth0: 10.0.0.5             │
└─────────────────────────────────────────┘
```

**When to use:**

- High-throughput applications (avoid NAT overhead)
- Multicast/UDP workloads (bridge NAT breaks multicast)
- Running network debugging tools (tcpdump, nmap)
    

**When NOT to use:**

- Multi-tenant environments
- Any untrusted workload
- When you need port remapping (`-p` is ignored)
    

**Security risk:**

bash

```bash
docker run --network host alpine ip addr
# → Shows ALL host interfaces, including IPs of other containers
# → Container can bind to any port, even those "reserved" for other apps
```

---

### 3. None Network

bash

```bash
docker run -d --network none nginx:alpine
```

**What happens:**

- Container gets its own network namespace
- Only `lo` (loopback) interface exists
- No external connectivity
    

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│  ┌─────────┐                            │
│  │ Container│  lo: 127.0.0.1 only        │
│  │ (isolated)│  No eth0, no routing      │
│  └─────────┘                            │
└─────────────────────────────────────────┘
```

**Use cases:**

- Batch processing that reads from volumes only
- Cryptographic operations with no network exposure
- Compliance requirements (air-gapped workloads)
    

**Verifying:**

bash

```bash
docker exec <id> ip addr
# → 1: lo: <LOOPBACK> mtu 65536
# →    inet 127.0.0.1/8 scope host lo
# → Nothing else
```

---

### 4. Container Network (Shared Namespace)

bash

```bash
docker run -d --name main-app nginx
docker run -d --name sidecar --network container:main-app busybox tail -f /dev/null
```

**What happens:**

- `sidecar` shares `main-app`'s network namespace
- They have the **same IP address**, **same ports**, **same /proc/net**
- `localhost` inside `sidecar` refers to `main-app`
    

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│  ┌─────────────────────────────────┐    │
│  │  Shared Network Namespace       │    │
│  │  ┌─────────┐    ┌─────────┐    │    │
│  │  │ main-app│    │ sidecar │    │    │
│  │  │:80      │◄──►│:metrics │    │    │
│  │  │172.17.0.2│    │(same IP)│    │    │
│  │  └─────────┘    └─────────┘    │    │
│  └─────────────────────────────────┘    │
│              veth0 ──► docker0          │
└─────────────────────────────────────────┘
```

**Use cases (Kubernetes pod pattern):**

- **Service mesh sidecar** (Envoy, Istio proxy) intercepts traffic
- **Log shipping** (Fluent Bit reads logs from shared localhost)
- **Monitoring** (Prometheus exporter scrapes app on localhost)
    

**Verifying:**

bash

```bash
docker exec sidecar ip addr
docker exec main-app ip addr
# → Identical output — same namespace
```

---

### 5. Overlay Network

bash

```bash
docker network create --driver overlay --attachable my-overlay
docker run -d --network my-overlay nginx
```

**What happens:**

- Creates a VXLAN tunnel between Docker hosts
- Containers on different hosts appear on the same L2 network
- Docker Swarm handles routing mesh and service discovery
    

plain

```plain
┌─────────────────┐         VXLAN Tunnel         ┌─────────────────┐
│   Host A        │◄════════════════════════════►│   Host B        │
│  ┌─────────┐    │    Encapsulated L2 frames   │  ┌─────────┐    │
│  │ web-1   │────┘    over UDP port 4789       └──┤ web-2   │    │
│  │10.0.1.2 │         (transparent to apps)         │10.0.1.3 │    │
│  └─────────┘                                     └─────────┘    │
└─────────────────┘                                 └─────────────────┘
```

**Requirements:**

- Docker Swarm mode (`docker swarm init`)
- Key-value store (etcd, Consul) or Swarm's built-in raft
- UDP port 4789 open between hosts
    

**Production reality:**

- Overlay networking is **largely replaced by Kubernetes CNI** (Calico, Cilium, Flannel)
- Docker Swarm is in maintenance mode; new projects use Kubernetes
- Still relevant for legacy Swarm deployments
    

---

### 6. Comparison Matrix

Table

|Mode|Isolation|Performance|DNS|Multi-Host|Use Case|
|:--|:--|:--|:--|:--|:--|
|**Bridge (default)**|Medium|Good|❌ No|❌ No|Legacy, single-container|
|**Custom bridge**|Medium|Good|✅ Yes|❌ No|Multi-container apps|
|**Host**|None|Best|Host's|❌ No|High perf, multicast|
|**None**|Maximum|N/A|None|❌ No|Air-gapped, batch|
|**Container**|Shared|Good|Shared|❌ No|Sidecar pattern|
|**Overlay**|Medium|Good|✅ Yes|✅ Yes|Swarm clusters|

---

### 7. Production Best Practices

Table

|Practice|Why|
|:--|:--|
|Use custom bridges, not default|DNS resolution, better segmentation|
|One app = one network|Prevent accidental cross-app communication|
|Avoid `--network host`|Security risk; use `macvlan` or `ipvlan` if you need real IPs|
|Pin subnets explicitly|`docker network create --subnet 172.28.0.0/16` to avoid collisions|
|Encrypt overlay traffic|`--opt encrypted` for VXLAN encryption (performance cost)|

---

### 8. Interview Questions

**Junior:** What's the difference between bridge and host networking?

> Bridge gives the container a private IP and NATs traffic. Host removes all isolation — the container uses the host's network stack directly.

**Mid-Level:** How do containers on a custom bridge resolve each other by name?

> Docker runs an embedded DNS server at `127.0.0.11` inside each container on a custom bridge. When `api` pings `db`, the DNS resolver queries Docker's daemon, which knows the IP of the `db` container on that network.

**Mid-Level:** What is the sidecar pattern, and which network mode enables it?

> The sidecar pattern runs a helper container alongside the main app (e.g., logging, proxy). The `--network container:<name>` mode lets the sidecar share the main app's network namespace, so `localhost` connects to the main app.

**Senior:** Why is Docker's default bridge network discouraged for production?

> No built-in DNS resolution between containers (requires legacy `--link`), no automatic service discovery, and all containers share the same subnet with no segmentation. Custom user-defined bridges solve all of these.

**Senior+:** Your overlay network is dropping packets between hosts. What do you check?

> Verify UDP port 4789 is open between hosts, check MTU settings (VXLAN adds 50 bytes overhead — ensure physical MTU ≥ 1550), inspect `docker network inspect` for subnet conflicts, and verify Swarm nodes are all `Ready` with `docker node ls`.

---