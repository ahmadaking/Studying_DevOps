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

> look into :  [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[6] Subnet in Networks|ch5 Related Side Reading : [6]Subnet in Networks]]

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

> go to : [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 - lab apply#Studying/Docker Study/ch5 Working with Containers/ch5 Lab Step 1 — Run Two Containers for Comparison Step 1 — Run Two Containers for Comparison|drop capablities prblem solve]]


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

[[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 - lab apply#Studying/Docker Study/ch5 Working with Containers/ch5 Lab Step 3 — See the Effective Capability Bitmask Step 3 — See the Effective Capability Bitmask - explanation|ch5 - lab apply - See the Effective Capability Bitmask - explanation]]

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



# [3] Lab: PostgreSQL with Persistent Storage (on lesson 5)

### Step 1: Create Volume and Database

bash

```bash
docker volume create pg-data

docker run -d \
  --name db-lab \
  -v pg-data:/var/lib/postgresql/data \
  --env POSTGRES_USER=lab \
  --env POSTGRES_PASSWORD=lab123 \
  --env POSTGRES_DB=labdb \
  postgres:15-alpine
```

### Step 2: Create Some Data

bash

```bash
docker exec -it db-lab psql -U lab -d labdb -c "CREATE TABLE users (id SERIAL PRIMARY KEY, name TEXT);"
docker exec -it db-lab psql -U lab -d labdb -c "INSERT INTO users (name) VALUES ('Ahmad');"
docker exec -it db-lab psql -U lab -d labdb -c "SELECT * FROM users;"
```

### Step 3: Destroy and Recreate Container

bash

```bash
# Create volume
docker volume create postgres-data

# Run container with correct env vars
docker run -d \
  --name db-lab \
  --network my-app-network \
  -v postgres-data:/var/lib/postgresql/data \
  --env POSTGRES_USER=lab \
  --env POSTGRES_PASSWORD=secret123 \
  --env POSTGRES_DB=labdb \
  postgres:15-alpine

# Wait for initialization (CRITICAL — don't rush this)
sleep 15

# Check logs — should show "initializing" NOT "Skipping"
docker logs db-lab --tail 20


docker exec -it db-lab-new psql -U lab -d labdb -c "SELECT * FROM users;"
# → Ahmad is still there!
```

```

root@ahmadubuntu:/home/ahmad# docker exec -it db-lab psql -U lab -d labdb -c "CREATE TABLE users (id SERIAL PRIMARY KEY, name TEXT);"
CREATE TABLE
root@ahmadubuntu:/home/ahmad# docker exec -it db-lab psql -U lab -d labdb -c "INSERT INTO users (name) VALUES ('Ahmad');"
INSERT 0 1
root@ahmadubuntu:/home/ahmad# docker exec -it db-lab psql -U lab -d labdb -c "SELECT * FROM users;"
 id | name  
----+-------
  1 | Ahmad
(1 row)

root@ahmadubuntu:/home/ahmad# docker exec -it db-lab psql -U lab -d labdb -c "\du"
                                   List of roles
 Role name |                         Attributes                         | Member of 
-----------+------------------------------------------------------------+-----------
 lab       | Superuser, Create role, Create DB, Replication, Bypass RLS | {}

root@ahmadubuntu:/home/ahmad# docker exec -it db-lab psql -U lab -d labdb -c "\l"
                                             List of databases
   Name    | Owner | Encoding |  Collate   |   Ctype    | ICU Locale | Locale Provider | Access privileges 
-----------+-------+----------+------------+------------+------------+-----------------+-------------------
 labdb     | lab   | UTF8     | en_US.utf8 | en_US.utf8 |            | libc            | 
 postgres  | lab   | UTF8     | en_US.utf8 | en_US.utf8 |            | libc            | 
 template0 | lab   | UTF8     | en_US.utf8 | en_US.utf8 |            | libc            | =c/lab           +
           |       |          |            |            |            |                 | lab=CTc/lab
 template1 | lab   | UTF8     | en_US.utf8 | en_US.utf8 |            | libc            | =c/lab           +
           |       |          |            |            |            |                 | lab=CTc/lab
(4 rows)


root@ahmadubuntu:/home/ahmad# docker exec db-lab ls -la /var/lib/postgresql/
total 12
drwxrwxrwt    1 postgres postgres      4096 Jun 16 23:02 .
drwxr-xr-x    1 root     root          4096 Jun 16 23:02 ..
drwx------   19 postgres postgres      4096 Jun 25 19:55 data
```
### Step 4: Inspect the Volume

bash

```bash
docker volume inspect pg-data
sudo ls /var/lib/docker/volumes/pg-data/_data/
```

```
root@ahmadubuntu:/home/ahmad# docker volume inspect postgres-data 
[
    {
        "CreatedAt": "2026-06-25T19:54:50Z",
        "Driver": "local",
        "Labels": null,
        "Mountpoint": "/var/lib/docker/volumes/postgres-data/_data",
        "Name": "postgres-data",
        "Options": null,
        "Scope": "local"
    }
]


root@ahmadubuntu:/home/ahmad# ls /var/lib/docker/volumes/postgres-data/_data
base    pg_commit_ts  pg_hba.conf    pg_logical    pg_notify    pg_serial     pg_stat      pg_subtrans  pg_twophase  pg_wal   postgresql.auto.conf  postmaster.opts
global  pg_dynshmem   pg_ident.conf  pg_multixact  pg_replslot  pg_snapshots  pg_stat_tmp  pg_tblspc    PG_VERSION   pg_xact  postgresql.conf       postmaster.pid
```

---

## Summary Table

Table

| Storage        | Persistence   | Speed       | Security | Portability | Use Case             |
| :------------- | :------------ | :---------- | :------- | :---------- | :------------------- |
| Writable layer | ❌ Lost on rm  | Medium      | Low      | High        | Nothing important    |
| Bind mount     | ✅ Host disk   | Medium      | Low      | Low         | Development, configs |
| Named volume   | ✅ Docker disk | Medium      | Medium   | High        | Databases, state     |
| tmpfs          | ❌ RAM only    | **Fastest** | **High** | High        | Temp, secrets, cache |

---
---

# [4] Lab: Resource Limits in Action (on lesson 6)

## Step 1: Create a Memory Hog

bash

```bash
# Run without limits (DANGEROUS on small hosts)
docker run -d --name hog alpine sh -c "apk add stress-ng && stress-ng --vm 1 --vm-bytes 2G --timeout 60s"

# Watch it consume memory
docker stats hog
```

## Step 2: Run with Memory Limit

bash

```bash
docker rm -f hog

docker run -d --name hog-limited --memory 256m --memory-swap 256m alpine sh -c "apk add stress-ng && stress-ng --vm 1 --vm-bytes 2G --timeout 60s"

# Watch it get OOM killed
docker stats hog-limited
docker logs hog-limited
docker inspect hog-limited --format='{{.State.OOMKilled}}'
# → true
```

## Step 3: CPU Throttling

bash

```bash
# Run CPU stress without limit
docker run -d --name cpu-hog alpine sh -c "apk add stress-ng && stress-ng --cpu 4 --timeout 60s"
docker stats cpu-hog
# → CPU usage: ~400% (all cores)

# Run with limit
docker rm -f cpu-hog
docker run -d --name cpu-hog-limited --cpus 0.5 alpine sh -c "apk add stress-ng && stress-ng --cpu 4 --timeout 60s"
docker stats cpu-hog-limited
# → CPU usage: ~50% (throttled)
```

---

## Summary Table

Table

|Resource|Docker Flag|Exceeds Limit|K8s Equivalent|
|:--|:--|:--|:--|
|CPU|`--cpus`|Throttled (slower)|`limits.cpu`|
|Memory|`--memory`|OOM killed|`limits.memory`|
|Swap|`--memory-swap`|OOM killed (if equal to memory)|N/A|
|PIDs|`--pids-limit`|Can't fork more|N/A|
|Disk read|`--device-read-bps`|Throttled|N/A|
|Disk write|`--device-write-bps`|Throttled|N/A|

---

## Break down each line of this memory stress test lab.
### Line 1: The Command

bash

```bash
docker run -d --name hog alpine sh -c "apk add stress-ng && stress-ng --vm 1 --vm-bytes 2G --timeout 60s"
```

Table

|Part|Meaning|
|:--|:--|
|`docker run`|Create and start a new container|
|`-d`|**Detached** — run in background, don't attach to terminal|
|`--name hog`|Name the container "hog" for easy reference|
|`alpine`|Use the **Alpine Linux** image (tiny, ~5MB)|
|`sh -c "..."`|Run a shell command string|
|`apk add stress-ng`|Install the **stress-ng** tool (Alpine package manager)|
|`&&`|Run next command only if first succeeds|
|`stress-ng`|The stress testing tool|
|`--vm 1`|Create **1 virtual memory stressor** (one memory allocation worker)|
|`--vm-bytes 2G`|Allocate **2 gigabytes** of RAM per worker|
|`--timeout 60s`|Run for **60 seconds**, then exit|

**What it does:** Creates a container that allocates and hammers 2GB of RAM for 60 seconds.

---

### Line 2: Monitor

bash

```bash
docker stats hog
```

Table

|Part|Meaning|
|:--|:--|
|`docker stats`|Show real-time resource usage of running containers|
|`hog`|Target container name|

**What it shows:**

plain

```plain
CONTAINER ID   NAME   CPU %   MEM USAGE / LIMIT   MEM %   NET I/O   BLOCK I/O   PIDS
abc123...      hog    0.00%   2.0GiB / 7.7GiB     26.0%   0B / 0B   0B / 0B     2
```

Table

|Column|Meaning|
|:--|:--|
|`CPU %`|Percentage of host CPU used|
|`MEM USAGE / LIMIT`|RAM used vs. total available to container|
|`MEM %`|Percentage of limit used|
|`NET I/O`|Network traffic|
|`BLOCK I/O`|Disk read/write|
|`PIDS`|Number of processes|

---

### What You See Without Limits

plain

```plain
MEM USAGE / LIMIT: 2.0GiB / 7.7GiB
MEM %: 26%
```

- Container uses **2GB** because that's what `stress-ng` requested
    
- If your host has 8GB, it uses 26%
    
- If you had **less than 2GB free**, it would use swap or trigger OOM killer
    

---

### The Danger

Table

|Scenario|What Happens|
|:--|:--|
|Host has 4GB RAM, 3GB free|Stress uses 2GB, host has 1GB left — slow but survives|
|Host has 2GB RAM, 1GB free|Stress tries 2GB, host swaps heavily, becomes unresponsive|
|Host has 1GB RAM|Stress tries 2GB, **OOM killer** kills random processes|

**That's why the comment says "DANGEROUS on small hosts."**

---

### The Full Lab Flow

plain

```plain
Step 1: Run hog without limits
    │
    ▼
┌─────────────────────────────────────────┐
│  Container "hog"                        │
│  stress-ng allocates 2GB RAM            │
│  No limit = can consume freely          │
│                                         │
│  docker stats shows:                    │
│  MEM USAGE: 2.0GiB                      │
│  No throttling, no killing              │
└─────────────────────────────────────────┘
    │
    ▼
Step 2: Run hog WITH --memory 256m
    │
    ▼
┌─────────────────────────────────────────┐
│  Container "hog-limited"                │
│  stress-ng tries 2GB                    │
│  Hits 256MB limit → OOM killed          │
│                                         │
│  docker stats shows:                    │
│  Container disappears                   │
│  docker inspect shows OOMKilled: true   │
└─────────────────────────────────────────┘
```

---

### Quick Test

bash

```bash
# Run the hog
docker run -d --name hog alpine sh -c "apk add stress-ng && stress-ng --vm 1 --vm-bytes 2G --timeout 60s"

# Watch it (press Ctrl+C to exit stats)
docker stats hog

# After 60 seconds, check if it survived
docker ps -a | grep hog
docker inspect hog --format='{{.State.ExitCode}}'
# → 0 (success, exited cleanly after timeout)
```

---

### Then Compare With Limit

bash

```bash
# Run with 256MB limit
docker run -d --name hog-limited --memory 256m --memory-swap 256m alpine sh -c "apk add stress-ng && stress-ng --vm 1 --vm-bytes 2G --timeout 60s"

# Watch it get killed
docker stats hog-limited
# → Container disappears from stats

# Check what happened
docker inspect hog-limited --format='{{.State.OOMKilled}}'
# → true
```

---

### Bottom Line

Table

|Without `--memory`|With `--memory 256m`|
|:--|:--|
|Uses what it asks for (2GB)|Killed at 256MB|
|Can destabilize host|Host protected|
|Clean exit after 60s|OOM killed mid-run|

---

# [5] Hands-On Lab (~20 Minutes) (Lesson 9)

### Step 1: Create a container that handles SIGTERM gracefully

bash

```bash
# Create a test script that catches SIGTERM
cat << 'EOF' > graceful.py
import signal
import sys
import time

def handle_sigterm(signum, frame):
    print("Received SIGTERM. Cleaning up...")
    # Simulate cleanup: close connections, flush data
    time.sleep(2)
    print("Cleanup done. Exiting gracefully.")
    sys.exit(0)

signal.signal(signal.SIGTERM, handle_sigterm)
print("Running. Waiting for SIGTERM...")
while True:
    time.sleep(1)
EOF

docker run -d --name graceful \
  -v $(pwd)/graceful.py:/app/graceful.py \
  python:3.11-alpine python /app/graceful.py
```

### Step 2: Stop it gracefully

bash

```bash
# Terminal A: Watch logs
docker logs -f graceful

# Terminal B: Stop with default timeout
docker stop graceful

# In Terminal A, you should see:
# "Received SIGTERM. Cleaning up..."
# "Cleanup done. Exiting gracefully."
```

### Step 3: Verify clean exit

bash

```bash
docker inspect graceful --format='{{.State.ExitCode}}'
# Should print: 0
```

### Step 4: Compare with a non-graceful stop

bash

```bash
# Run the same container
docker run -d --name graceful2 \
  -v $(pwd)/graceful.py:/app/graceful.py \
  python:3.11-alpine python /app/graceful.py

# Kill it immediately (no grace period)
docker kill graceful2

docker inspect graceful2 --format='{{.State.ExitCode}}'
# Should print: 137  (128 + 9 = SIGKILL)
```

### Step 5: Test the PID 1 trap

bash

```bash
# Using shell form - signals get trapped
docker run -d --name shell-trap python:3.11-alpine sh -c "python -c 'import time; time.sleep(999)'"

# Try to stop
time docker stop shell-trap
# Takes ~10 seconds because sh doesn't forward SIGTERM to python

docker inspect shell-trap --format='{{.State.ExitCode}}'
# 137 - killed by SIGKILL after timeout
```

### Step 6: Clean up

bash

```bash
docker rm -f graceful graceful2 shell-trap
rm graceful.py
```

---
