# [1] Lab: Docker Fundamentals — From Container Creation to Secure Networking

### Objectives

- Create, inspect, and manage containers
    
- Understand layers, namespaces, and capabilities
    
- Build a secure multi-container app with custom networking
    
- Troubleshoot connectivity issues
    

---

### Prerequisites

- Docker installed and running
    
- Terminal with `sudo` access (for `iptables`, `ip` commands)
    

---

## Part 1: Container Lifecycle & Inspection (Lesson 1–3)

### 1.1 Create vs. Run

bash

```bash
# Create but don't start
docker create --name web-staging nginx:alpine

# Verify it exists but isn't running
docker ps -a | grep web-staging
# → STATUS: Created

# Start it
docker start web-staging

# Now it's running
docker ps | grep web-staging
# → STATUS: Up
```

**Question:** What's the difference between `docker create` and `docker run`?

> `create` prepares the container (filesystem, config, state store entry) without starting the process. `run` does both.

---

### 1.2 Inspect the Container's Internals

bash

```bash
# Full JSON config
docker inspect web-staging

# Specific fields
docker inspect web-staging --format='{{.State.Pid}}'
# → The process ID on the HOST (for namespace inspection)

docker inspect web-staging --format='{{.GraphDriver.Data}}'
# → Shows the OverlayFS layers (LowerDir, UpperDir, MergedDir, WorkDir)
```

**Verify OverlayFS on disk:**

bash

```bash
# Get the merged directory path
MERGED=$(docker inspect web-staging --format='{{.GraphDriver.Data.MergedDir}}')
echo $MERGED
# → /var/lib/docker/overlay2/abc123.../merged

# You can ls this — it's what the container sees
sudo ls $MERGED
# → bin  dev  etc  home  lib  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var
```

---

### 1.3 Inspect Linux Namespaces

bash

```bash
# Get the container's PID on the host
PID=$(docker inspect web-staging --format='{{.State.Pid}}')
echo $PID

# View the namespaces this process is in
sudo ls -la /proc/$PID/ns/
# → ipc  mnt  net  pid  user  uts

# Compare to your shell
echo $$
sudo ls -la /proc/$$/ns/
# → Different inode numbers = different namespaces
```

**Each namespace isolates one aspect:**

Table

|File|Namespace|What It Isolates|
|:--|:--|:--|
|`ipc`|IPC|Shared memory, semaphores|
|`mnt`|Mount|Filesystem mount points|
|`net`|Network|Network interfaces, routes, firewall|
|`pid`|PID|Process IDs|
|`user`|User|User and group IDs|
|`uts`|UTS|Hostname and domain name|

---

## Part 2: Image Layers & History (Lesson 3)

### 2.1 Inspect Image Layers

bash

```bash
# See how the image was built
docker history nginx:alpine

# See the layer hashes
docker image inspect nginx:alpine --format='{{json .RootFS.Layers}}' | jq .
```

**Build a custom image to see layers in action:**

bash

```bash
mkdir -p ~/docker-lab && cd ~/docker-lab

cat > Dockerfile << 'EOF'
FROM alpine:latest
RUN apk add --no-cache curl
RUN echo "Config v1" > /etc/app.conf
COPY ./hello.txt /app/hello.txt
CMD ["sh"]
EOF

echo "Hello from layer lab" > hello.txt

docker build -t layer-demo .
```

**Inspect the layers:**

bash

```bash
docker history layer-demo
# → Each line = one layer
# → The COPY layer is tiny (just your text file)
# → The RUN apk layer is larger (curl + dependencies)
```

**Verify layer sharing:**

bash

```bash
# Build another image from the same base
cat > Dockerfile2 << 'EOF'
FROM alpine:latest
RUN apk add --no-cache curl
RUN echo "Different app" > /etc/app.conf
CMD ["sh"]
EOF

docker build -f Dockerfile2 -t layer-demo2 .

# Both images share the alpine base and curl layers
# Only the config layer differs
```

---

## Part 3: Secure Container Configuration (Lesson 3–4)

### 3.1 Create a Hardened Container

bash

```bash
docker run -d \
  --name secure-app \
  --hostname app-01 \
  --env NODE_ENV=production \
  --env LOG_LEVEL=warn \
  --user 1000:1000 \
  --read-only \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --memory 256m \
  --cpus 0.5 \
  --pids-limit 50 \
  --restart unless-stopped \
  -p 8080:80 \
  nginx:alpine
```

**Verify the security settings:**

bash

```bash
# Check capabilities
docker inspect secure-app --format='{{json .HostConfig.CapAdd}}'
# → ["NET_BIND_SERVICE"]

docker inspect secure-app --format='{{json .HostConfig.CapDrop}}'
# → ["ALL"]

# Check user
docker inspect secure-app --format='{{.Config.User}}'
# → 1000:1000

# Check read-only
docker inspect secure-app --format='{{.HostConfig.ReadonlyRootfs}}'
# → true
```

**Test the hardening:**

bash

```bash
# Try to write to root filesystem (should fail)
docker exec secure-app sh -c "echo test > /tmp/test.txt"
# → sh: can't create /tmp/test.txt: Read-only file system

# But nginx can still serve on port 80 (NET_BIND_SERVICE works)
curl http://localhost:8080
# → Welcome to nginx!
```


---

### 3.2 Compare with Default (Insecure) Container

bash

```bash
docker run -d \
  --name insecure-app \
  -p 8081:80 \
  nginx:alpine
```

**Compare capabilities:**

bash

```bash
# Get PIDs
SECURE_PID=$(docker inspect secure-app --format='{{.State.Pid}}')
INSECURE_PID=$(docker inspect insecure-app --format='{{.State.Pid}}')

# Check effective capabilities
sudo capsh --decode=$(cat /proc/$SECURE_PID/status | grep CapEff | awk '{print $2}')
# → Only cap_net_bind_service

sudo capsh --decode=$(cat /proc/$INSECURE_PID/status | grep CapEff | awk '{print $2}')
# → ~14 capabilities including chown, kill, net_raw, sys_chroot, etc.
```

---

## Part 4: Custom Bridge Networking (Lesson 4)

### 4.1 Create a Custom Network

bash

```bash
# Create a user-defined bridge network
docker network create \
  --driver bridge \
  --subnet 172.28.0.0/16 \
  --gateway 172.28.0.1 \
  my-app-network

# Inspect it
docker network inspect my-app-network
```

> look into :  [[Studying/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[6] Subnet in Networks|ch5 Related Side Reading : [6]Subnet in Networks]]

---

### 4.2 Deploy a Multi-Container App

bash

```bash
# Database container
docker run -d \
  --name db \
  --network my-app-network \
  --env POSTGRES_USER=app \
  --env POSTGRES_PASSWORD=secret123 \
  --env POSTGRES_DB=mydb \
  postgres:15-alpine



---

# Write the app to a file (no quote escaping hell)
mkdir -p /tmp/docker-api

cat > /tmp/docker-api/app.js << 'EOF'
const express = require("express");
const { Pool } = require("pg");

const pool = new Pool({
  host: process.env.DB_HOST,
  user: process.env.DB_USER,
  password: process.env.DB_PASS,
  database: process.env.DB_NAME
});

const app = express();

app.get("/health", (req, res) => {
  res.json({ status: "ok" });
});

app.listen(3000, () => {
  console.log("API on :3000");
});
EOF


# API container
# `-v /tmp/docker-api:/app` : mount the file is on your host at `/tmp/docker-api/app.js` to working dir
docker run -d \
  --name api \
  --network my-app-network \
  --env DB_HOST=db \
  --env DB_USER=app \
  --env DB_PASS=secret123 \
  --env DB_NAME=mydb \
  -p 3000:3000 \
  -w /app \
  -v /tmp/docker-api:/app \
  node:18-alpine \
  sh -c "npm install pg express && node app.js"

```

**Wait for postgres to start, then test:**

bash

```bash
# Test DNS resolution inside the API container
docker exec api nslookup db
# → db has address 172.28.0.2

# Test connectivity
docker exec api ping -c 2 db
# → 64 bytes from db (172.28.0.2)

# Test from host
curl http://localhost:3000/health
# → {"status":"ok"}
```

---

### 4.3 Verify Network Isolation

bash

```bash
# Create another app on a DIFFERENT network
docker network create isolated-network

docker run -d \
  --name isolated-app \
  --network isolated-network \
  nginx:alpine

# Try to reach db from isolated-app (should FAIL)
docker exec isolated-app ping -c 2 db
# → ping: bad address 'db'
# → DNS doesn't resolve because they're on different networks

# Even by IP, it might fail (depending on iptables rules)
docker exec isolated-app ping -c 2 172.28.0.2
# → No route to host (networks are segmented)
```

---

### 4.4 Inspect iptables Rules

bash

```bash
# See Docker's NAT rules for port forwarding

sudo iptables -t nat -L DOCKER -n --line-numbers
Chain DOCKER (2 references)
num  target     prot opt source               destination         
1    DNAT       6    --  0.0.0.0/0            0.0.0.0/0            tcp dpt:8090 to:172.18.0.2:8000
2    DNAT       6    --  0.0.0.0/0            0.0.0.0/0            tcp dpt:3000 to:172.28.0.3:3000


# See the custom bridge rules
sudo iptables -L DOCKER-USER -n

# See the FORWARD chain (inter-container traffic)
sudo iptables -L FORWARD -n | grep 172.28
```


> ~#`man iptables`  
> NAME        : iptables/ip6tables — administration tool for IPv4/IPv6 packet filtering and NAT
> SYNOPSIS.   : iptables [-t table]
> DESCRIPTION : Iptables and ip6tables are used to set up, maintain, and inspect the tables of IPv4 and IPv6 packet filter rules in the Linux kernel.  Several different tables may be defined.     
			Each table contains a number of built-in chains and may also contain user-defined chains.
>
> TABLES :There are currently five independent tables
	 -t, --table table
		 This option specifies the packet matching table which the command should operate on.
		 The tables are as follows:
			# nat:
				# This table is consulted when a packet that creates a new connection is encountered.  It consists of four built-ins: PREROUTING (for altering packets as soon as theycome  in),  INPUT  (for  altering packets destined for local sockets), OUTPUT (for altering locally-generated packets before routing), and POSTROUTING (for altering packets as they are about to go out).  IPv6 NAT support is available since kernel 3.7.
>  OPTIONS
> 	The options that are recognized by iptables and ip6tables can be divided into several different groups.
>    COMMANDS
> 	   These  options specify the desired action to perform.
> 	   -L, --list [chain]
> 			   List  all  rules in the selected chain.  If no chain is selected, all chains are listed. Like every other iptables command, it applies to the specified table (filter is the default), so NAT rules get listed by **`iptables -t nat -n -L`**
              Please note that it is often used with the `-n` option, in order to avoid long reverse DNS lookups.

---

## Part 5: Troubleshooting Scenario

### Scenario: Container Can't Reach the Internet

bash

```bash
# Simulate a broken container
docker run -d --name broken-app --network none nginx:alpine

# Try to reach out
docker exec broken-app ping -c 2 8.8.8.8
# → Network is unreachable

# Diagnose step by step
docker inspect broken-app --format='{{.HostConfig.NetworkMode}}'
# → none

# Fix: recreate with bridge network
docker rm -f broken-app
docker run -d --name fixed-app nginx:alpine
docker exec fixed-app ping -c 2 8.8.8.8
# → 64 bytes from 8.8.8.8: icmp_seq=1 ttl=117
```

---

## Part 6: Cleanup

bash

```bash
# Remove all lab containers
docker rm -f web-staging secure-app insecure-app db api isolated-app fixed-app

# Remove lab images
docker rmi layer-demo layer-demo2

# Remove lab networks
docker network rm my-app-network isolated-network

# Prune unused resources
docker system prune -f
```

---

## Lab Checklist

Table

| Task              | What You Learned                    |
| :---------------- | :---------------------------------- |
| `create` vs `run` | Container lifecycle and state store |
| `docker inspect`  | How to read container metadata      |
| `/proc/PID/ns/`   | Linux namespaces in action          |
| `docker history`  | Image layers and caching            |
| `--cap-drop ALL`  | Capability-based security           |
| `--read-only`     | Filesystem immutability             |
| Custom bridge     | DNS service discovery               |
| Network isolation | Segmentation between apps           |
| `iptables`        | How Docker implements NAT           |
| Troubleshooting   | Systematic debugging approach       |

---

---
----

# [2] Lab: Auditing Container Capabilities


Here's the **complete hands-on lab** you can run on your own machine. I'll show you exactly what commands to run and what the output means.

---



### Step 1 — Run Two Containers for Comparison

bash

```bash
# Container A: Hardened — drop everything, add back only NET_BIND_SERVICE
docker run -d --name secure-nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  nginx:alpine

# Container B: Default — Docker's default capability set
docker run -d --name default-nginx \
  nginx:alpine
```

> go to : [[Studying/Docker Study/ch5 Working with Containers/ch5 - lab apply#Studying/Docker Study/ch5 Working with Containers/ch5 Lab Step 1 — Run Two Containers for Comparison Step 1 — Run Two Containers for Comparison|drop capablities prblem solve]]


---

### Step 2 — Inspect Capabilities with `docker inspect`

bash

```bash
# Check the hardened container
docker inspect secure-nginx --format='{{json .HostConfig.CapAdd}}'
# Expected output:
# ["NET_BIND_SERVICE"]

docker inspect secure-nginx --format='{{json .HostConfig.CapDrop}}'
# Expected output:
# ["ALL"]
```

bash

```bash
# Check the default container
docker inspect default-nginx --format='{{json .HostConfig.CapAdd}}'
# Expected output:
# null  (Docker doesn't add extra ones beyond the default set)

docker inspect default-nginx --format='{{json .HostConfig.CapDrop}}'
# Expected output:
# null  (Docker doesn't drop any by default in older versions;
#         modern Docker drops a small set like AUDIT_WRITE, etc.)
```

---

### Step 3 — See the Effective Capability Bitmask

Every capability has a *numeric index*. Linux stores them as a **bitmask** in the process's status file.

bash

```bash
# Get the PID of the container process on the host
docker inspect secure-nginx --format='{{.State.Pid}}'
# → e.g., 12345

# Check its capabilities in the kernel
cat /proc/$(docker inspect secure-nginx --format='{{.State.Pid}}')/status | grep Cap
```

[[Studying/Docker Study/ch5 Working with Containers/ch5 - lab apply#Studying/Docker Study/ch5 Working with Containers/ch5 Lab Step 3 — See the Effective Capability Bitmask Step 3 — See the Effective Capability Bitmask - explanation|ch5 - lab apply - See the Effective Capability Bitmask - explanation]]

**Expected output for `secure-nginx` (only NET_BIND_SERVICE):**

plain

```plain
CapInh:	0000000000000400
CapPrm:	0000000000000400
CapEff:	0000000000000400
CapBnd:	0000000000000400
CapAmb:	0000000000000400
```

**Expected output for `default-nginx` (Docker's default ~14 capabilities):**

plain

```plain
CapInh:	00000000a80425fb
CapPrm:	00000000a80425fb
CapEff:	00000000a80425fb
CapBnd:	00000000a80425fb
CapAmb:	0000000000000000
```

---

### Step 4 — Decode the Bitmask with `capsh`

> `CAPSH` : capsh - capability shell wrapper

bash

```bash
# Install libcap-ng if needed: apt-get install libcap-ng-utils
# or: dnf install libcap-ng-utils

# Decode the secure container's capabilities
capsh --decode=0000000000000400
```

**Expected output:**

plain

```plain
0x0000000000000400=cap_net_bind_service
```

bash

```bash
# Decode the default container's capabilities
capsh --decode=00000000a80425fb
```

**Expected output:**

plain

```plain
0x00000000a80425fb=cap_chown,cap_dac_override,cap_fowner,cap_fsetid,
cap_kill,cap_setgid,cap_setuid,cap_setpcap,cap_net_bind_service,
cap_net_raw,cap_sys_chroot,cap_mknod,cap_audit_write,cap_setfcap
```

---

### Step 5 — Verify Inside the Container

bash

```bash
# Enter the secure container
docker exec -it secure-nginx sh

# Try to do something that requires a dropped capability
ping -c 1 8.8.8.8
# → ping: permission denied (requires CAP_NET_RAW, which was dropped)

# But nginx can still bind to port 80
nginx -g 'daemon off;' &
# → Works! Because CAP_NET_BIND_SERVICE was added back

exit
```

bash

```bash
# Enter the default container
docker exec -it default-nginx sh

ping -c 1 8.8.8.8
# → Works! Because CAP_NET_RAW is in Docker's default set

exit
```



---

## What the Fields Mean

Table

|Field|Meaning|
|:--|:--|
|`CapInh` (Inherited)|Capabilities a child process can inherit|
|`CapPrm` (Permitted)|Capabilities the process is allowed to use|
|`CapEff` (Effective)|Capabilities the process is actually using right now|
|`CapBnd` (Bounding)|Maximum set this process or its children can ever acquire|
|`CapAmb` (Ambient)|Capabilities preserved across `exec()` calls|

---

## The Security Difference at a Glance

Table

|Capability|`default-nginx`|`secure-nginx`|
|:--|:--|:--|
|`CAP_CHOWN`|✅|❌|
|`CAP_KILL`|✅|❌|
|`CAP_NET_RAW` (ping, raw sockets)|✅|❌|
|`CAP_SYS_CHROOT`|✅|❌|
|`CAP_NET_BIND_SERVICE` (port 80)|✅|✅|
|**Total**|~14|**1**|

---

## Quick Reference: Common Capabilities by Port

Table

| If your app needs to... | You need           |
| :---------------------- | :----------------- |
| Bind to port < 1024     | `NET_BIND_SERVICE` |
| Send ICMP/ping          | `NET_RAW`          |
| Change file ownership   | `CHOWN`            |
| Mount filesystems       | `SYS_ADMIN`        |
| Set UID/GID             | `SETUID`, `SETGID` |
| Load kernel modules     | `SYS_MODULE`       |
| Trace/debug processes   | `SYS_PTRACE`       |

---
---
---
