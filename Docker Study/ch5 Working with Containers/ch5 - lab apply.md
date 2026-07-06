# [1] Lab: Docker Fundamentals — From Container Creation to Secure Networking

##  [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#1.2 Inspect the Container's Internals|1.2 Inspect the Container's Internals]]


```bash
# Full JSON config
docker inspect web-staging

# Specific fields
docker inspect web-staging --format='{{.State.Pid}}'
# → The process ID on the HOST (for namespace inspection)

docker inspect web-staging --format='{{.GraphDriver.Data}}'
# → Shows the OverlayFS layers (LowerDir, UpperDir, MergedDir, WorkDir)
```


[Q]
root@ahmadubuntu:/home/ahmad# docker inspect web-staging --format='{{.GraphDriver.Data}}'

template parsing error: template: :1:14: executing "" at <.GraphDriver.Data>: map has no entry for key "GraphDriver"

[A]
That error means your Docker storage driver doesn't expose `GraphDriver.Data` in the inspect output — this depends on which storage driver Docker is using on your system.

Let's figure out what driver you have and inspect the layers the right way.

---

### Step 1: Check Your Storage Driver

bash

```bash
docker info --format '{{.Driver}}'
```

**Common outputs:**

Table

|Driver|Notes|
|:--|:--|
|`overlay2`|Modern default, exposes `GraphDriver.Data`|
|`zfs`|Used on ZFS filesystems|
|`btrfs`|Used on Btrfs filesystems|
|`devicemapper`|Older, RHEL/CentOS legacy|
|`fuse-overlayfs`|Rootless Docker|

### Step 2: Inspect Based on Your Driver

### If `overlay2` (most common):

The field might be nested differently. Try:

bash

```bash
docker inspect web-staging --format='{{json .GraphDriver}}'
```

Or get the full JSON and search:

bash

```bash
docker inspect web-staging | grep -i "merged\|upper\|lower"
```


[Q]
root@ahmadubuntu:/home/ahmad# docker info --format '{{.Driver}}'
overlayfs
root@ahmadubuntu:/home/ahmad# docker inspect web-staging --format='{{json .GraphDriver}}'
null
root@ahmadubuntu:/home/ahmad# docker inspect web-staging | grep -i "merged\|upper\|lower"
root@ahmadubuntu:/home/ahmad#

[A]

Your Docker is using **`overlayfs`** (not `overlay2`) — this is the newer, simplified driver used in modern Ubuntu and rootless setups. It doesn't expose the same `GraphDriver.Data` metadata as `overlay2`.

Here's how to inspect layers with `overlayfs`:

### Method 1: Find the Filesystem Directly

bash

```bash
# Get the container's overlayfs mount point
docker inspect web-staging --format='{{.GraphDriver.Name}}'
# → should show "overlayfs" or similar

# Find where the container's rootfs is mounted
findmnt | grep overlay | grep web-staging
```

Or more directly:

bash

```bash
# List all overlay mounts
mount | grep overlay

# Look for one with your container ID
mount | grep "$(docker inspect web-staging --format='{{.Id}}' | cut -c1-12)"
```

```
root@ahmadubuntu:/home/ahmad# mount | grep overlay
overlay on /var/lib/docker/rootfs/overlayfs/56a44f6b6b83bc1bbfd1116fb0b01569ed36cba74189787376a11242be3ba597 type overlay (rw,relatime,lowerdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/168/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/165/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/164/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/163/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/162/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/161/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/160/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/159/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/158/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/131/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/130/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/129/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/127/fs,upperdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/169/fs,workdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/169/work,nouserxattr)
overlay on /var/lib/docker/rootfs/overlayfs/80dab4fe6438d99922f997b01cca16d6deefeb447170957bddef8e1f172a557a type overlay (rw,relatime,lowerdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/407/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/405/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/404/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/403/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/402/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/401/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/400/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/399/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/397/fs,upperdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/fs,workdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/work,nouserxattr)

root@ahmadubuntu:/home/ahmad# mount | grep "$(docker inspect web-staging --format='{{.Id}}' | cut -c1-12)"
overlay on /var/lib/docker/rootfs/overlayfs/80dab4fe6438d99922f997b01cca16d6deefeb447170957bddef8e1f172a557a type overlay (rw,relatime,lowerdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/407/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/405/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/404/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/403/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/402/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/401/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/400/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/399/fs:/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/397/fs,upperdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/fs,workdir=/var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/work,nouserxattr)

root@ahmadubuntu:/home/ahmad# docker info --format '{{.DockerRootDir}}'
/var/lib/docker

root@ahmadubuntu:/home/ahmad# ls /var/lib/docker/
buildkit  containers  engine-id  image  network  plugins  rootfs  runtimes  swarm  tmp  volumes
root@ahmadubuntu:/home/ahmad#
```

Now we can see exactly how your system works. Your Docker uses **containerd's snapshotter** for layers, not the classic Docker `overlay2` driver. Here's what we found and how to inspect it:

### What Your Output Reveals

Your container `web-staging` has this OverlayFS mount:

plain

```plain
overlay on /var/lib/docker/rootfs/overlayfs/80dab4fe6438... 
```

With these layers:

Table

|Path|Role|
|:--|:--|
|`snapshots/407/fs` through `snapshots/397/fs`|**Lowerdirs** (read-only image layers)|
|`snapshots/408/fs`|**Upperdir** (container's writable layer)|
|`snapshots/408/work`|**Workdir** (OverlayFS internal)|
--> how did you specify this table?

### Your Raw Output

plain

```plain
overlay on /var/lib/docker/rootfs/overlayfs/80dab4fe6438... type overlay (
  rw,
  relatime,
  lowerdir=/var/lib/containerd/.../snapshots/407/fs
           :/var/lib/containerd/.../snapshots/405/fs
           :/var/lib/containerd/.../snapshots/404/fs
           :/var/lib/containerd/.../snapshots/403/fs
           :/var/lib/containerd/.../snapshots/402/fs
           :/var/lib/containerd/.../snapshots/401/fs
           :/var/lib/containerd/.../snapshots/400/fs
           :/var/lib/containerd/.../snapshots/399/fs
           :/var/lib/containerd/.../snapshots/397/fs,
  upperdir=/var/lib/containerd/.../snapshots/408/fs,
  workdir=/var/lib/containerd/.../snapshots/408/work,
  nouserxattr
)
```

---

### How I Parsed It

Table

|Mount Option|What It Means|Path in Your Output|
|:--|:--|:--|
|`lowerdir=`|Read-only base layers, stacked bottom to top|`snapshots/397/fs` (base) up to `snapshots/407/fs` (top image layer)|
|`upperdir=`|Writable container layer|`snapshots/408/fs`|
|`workdir=`|OverlayFS scratch space|`snapshots/408/work`|

---

### The Colon Separator

In `lowerdir`, the colons (`:`) separate multiple layers:

plain

```plain
lowerdir=/path/to/407/fs:/path/to/405/fs:/path/to/404/fs:...
         ↑ layer 1    ↑ layer 2    ↑ layer 3
```

The **rightmost** layer (`397`) is the **bottom** (base image). The **leftmost** layer (`407`) is the **top** image layer just below the writable layer.

---

### Why Snapshot Numbers Skip

You noticed gaps: 407, **405**, 404, 403, 402, 401, 400, 399, **397**

Missing numbers (406, 398, etc.) are likely:

- Other image layers not used by this container
    
- Layers from other images sharing the same snapshotter
    
- Intermediate build layers
    

---

### Quick Verification

You can confirm this yourself:

bash

```bash
# See the raw mount options again
mount | grep 80dab4fe6438 | tr ',' '\n'

# Count the lowerdir layers
mount | grep 80dab4fe6438 | grep -o 'snapshots/[0-9]*/fs' | wc -l
# → Should show ~10 layers

# See the full mount options cleanly
findmnt -T /var/lib/docker/rootfs/overlayfs/80dab4fe6438d99922f997b01cca16d6deefeb447170957bddef8e1f172a557a
```

---

### Inspect Your Container's Filesystem

#### 1. View the Merged Filesystem (What the Container Sees)

bash

```bash
# This is the unified view — same as inside the container
sudo ls /var/lib/docker/rootfs/overlayfs/80dab4fe6438d99922f997b01cca16d6deefeb447170957bddef8e1f172a557a/
```

You should see the container's full root filesystem: `bin`, `etc`, `usr`, `var`, etc.

---

#### 2. View the Writable Layer (Container Changes)

bash

```bash
# This is where all container writes go
sudo ls /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/fs/
```

**Test it — make a change inside the container:**

bash

```bash
# Create a file inside the container
docker exec web-staging sh -c "echo 'hello' > /tmp/test.txt"

# Now check the upperdir — the file appears here
sudo ls /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/fs/tmp/
# → test.txt
```

---

#### 3. View the Read-Only Image Layers

bash

```bash
# Each lowerdir is one image layer
# Layer 407 (topmost image layer)
sudo ls /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/407/fs/

# Layer 405
sudo ls /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/405/fs/

# And so on down to 397 (base layer)
```

These are **read-only** and **shared** across all containers using the same image.

---

#### 4. Map Snapshots to Image Layers

bash

```bash
# See which snapshot IDs belong to which image
docker image inspect nginx:alpine --format='{{json .RootFS.Layers}}' | jq .

# Or use containerd directly
ctr -n moby snapshots ls | grep -E "407|408|405|404|403|402|401|400|399|397"
```

---

### Copy-on-Write in Action

Let's demonstrate CoW on your system:

bash

```bash
# Step 1: Check the upperdir is empty (or nearly empty)
sudo ls -la /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/fs/

# Step 2: Modify a file that exists in a lower layer
docker exec web-staging sh -c "echo '# MODIFIED' >> /etc/nginx/nginx.conf"

# Step 3: Check the upperdir — the file was copied up
sudo ls -la /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/fs/etc/nginx/
# → nginx.conf (the modified copy, now in upperdir)

# Step 4: Verify the lower layer is untouched
sudo cat /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/407/fs/etc/nginx/nginx.conf 2>/dev/null || \
sudo cat /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/405/fs/etc/nginx/nginx.conf 2>/dev/null
# → Original file, unchanged
```

---

### Summary: Your System's Architecture

plain

```plain
┌─────────────────────────────────────────────────────────┐
│  Merged View                                            │
│  /var/lib/docker/rootfs/overlayfs/80dab4fe6438.../      │
│  (what container sees, union of all layers)               │
├─────────────────────────────────────────────────────────┤
│  Upperdir (writable)                                    │
│  /var/lib/containerd/.../snapshots/408/fs/              │
│  (container changes, deleted when container removed)      │
├─────────────────────────────────────────────────────────┤
│  Lowerdir 407 — nginx config layer                        │
│  Lowerdir 405 — nginx binaries layer                      │
│  Lowerdir 404 — alpine package layer                      │
│  ...                                                      │
│  Lowerdir 397 — alpine base layer                         │
│  (read-only, shared across all nginx:alpine containers)   │
│  /var/lib/containerd/.../snapshots/XXX/fs/                │
└─────────────────────────────────────────────────────────┘
```

---

### Quick Commands to Run

bash

```bash
# 1. See container's unified filesystem
sudo ls /var/lib/docker/rootfs/overlayfs/80dab4fe6438d99922f997b01cca16d6deefeb447170957bddef8e1f172a557a/

# 2. See what's in the writable layer
sudo ls -la /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/fs/

# 3. Test CoW: modify a file and watch it appear in upperdir
docker exec web-staging sh -c "echo test > /tmp/cow-test.txt"
sudo ls /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/408/fs/tmp/

# 4. Check original is untouched in lower layer
sudo find /var/lib/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/ -name "cow-test.txt"
# → Should only find it in snapshot 408 (upperdir)
```

---
---

##  [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#3.1 Create a Hardened Container|3.1 Create a Hardened Container]]

### Command 1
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

Here are the explanations for both flags:

#### `--pids-limit 50`

This sets a **maximum number of processes** the container can create.

Table

|Aspect|Details|
|:--|:--|
|**What it uses**|Linux cgroup `pids.max`|
|**What it prevents**|Fork bombs (a process that spawns unlimited child processes)|
|**What happens at limit**|New process creation fails with `resource temporarily unavailable`|
|**Default if omitted**|No limit (container can spawn unlimited processes)|

**Why 50 for nginx?**

- Nginx master process: 1
    
- Nginx worker processes: typically `auto` (matches CPU cores)
    
- With `--cpus 0.5`, nginx might spawn ~2-4 workers
    
- 50 is generous headroom for nginx + any shell commands
    

**Real attack it prevents:**

bash

```bash
# Without pids-limit:
:(){ :|:& };:   # Bash fork bomb — spawns thousands of processes
# Brings down the entire host

# With --pids-limit 50:
# Container hits limit at 50 processes, stays contained
```

---

#### `--user 1000:1000`

This means: **run the container's main process as UID 1000 and GID 1000**.

Table

|Part|Meaning|
|:--|:--|
|`1000` (first)|**UID** — User ID|
|`1000` (second)|**GID** — Group ID|

**What is UID/GID?**

- Linux identifies users by numbers, not names
    
- `root` = UID `0`
    
- Regular users typically start at `1000` (Ubuntu creates your first user as `1000`)
    

**What happens if you use `800` or `8000`?**

Table

|Value|What It Means|Will It Work?|
|:--|:--|:--|
|`800`|Run as UID 800, GID 800|Only if user 800 exists in the container's `/etc/passwd` OR the application doesn't need to look up the username|
|`8000`|Run as UID 8000, GID 8000|Same — purely numeric, no username needed|
|`0:0`|Run as root (UID 0)|Yes, but defeats security purpose|
|`1000:1000`|Run as user 1000, group 1000|Standard non-root user|

**Nginx specific behavior:**

- The nginx image has `user nginx` in its config (UID 101 typically)
    
- When you run as `1000:1000`, nginx logs a warning:
    
    plain
    
    ```plain
    the "user" directive makes sense only if the master process runs with super-user privileges, ignored
    ```
    
- Nginx ignores the `user` directive and runs as UID 1000 anyway
    
- This is fine — it's actually what we want
    

**Why not just use `nginx` user (UID 101)?**

bash

```bash
# You could:
--user nginx

# But this requires the username to exist in /etc/passwd inside the container
# Using numeric UID is more portable and explicit
```

**If you used `800:800`:**

bash

```bash
docker run --user 800:800 nginx:alpine
```

- Process runs as UID 800
    
- If the app tries to look up "who is UID 800?" (`getpwuid(800)`), it fails
    
- Most apps don't care, but some log warnings
    
- Files created by the container will be owned by UID 800 on the host/volumes
    

**If you used `8000:8000`:**

bash

```bash
docker run --user 8000:8000 nginx:alpine
```

- Same principle, just a different number
    
- No special meaning to 8000 — it's just an arbitrary UID
    
- On the host, files written to volumes will appear as owned by UID 8000
    

---

#### Quick Reference

Table

|Flag|Purpose|Underlying Linux Feature|
|:--|:--|:--|
|`--pids-limit 50`|Max 50 processes|cgroup `pids.max`|
|`--user 1000:1000`|Run as UID 1000, GID 1000|`setuid()`/`setgid()` system calls|
|`--memory 256m`|Max 256MB RAM|cgroup `memory.limit_in_bytes`|
|`--cpus 0.5`|Max 50% of one CPU|cgroup `cpu.cfs_quota_us`|

### [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#Test the hardening|Comman 2 : Test the hardening ]]

```bash
# Try to write to root filesystem (should fail)
docker exec secure-app sh -c "echo test > /tmp/test.txt"
# → sh: can't create /tmp/test.txt: Read-only file system

# But nginx can still serve on port 80 (NET_BIND_SERVICE works)
curl http://localhost:8080
# → Welcome to nginx!
```

**We face this output problem:**

```
root@ahmadubuntu:~# docker exec secure-app sh -c "echo test ? /tmp/test.txt" Error response from daemon: Container f4bfde77fcd5f0454282dc21f0f0024eba66c09872c791f1da82fe097a57036f is restarting, wait until the container is running root@ahmadubuntu:~# docker exec secure-app sh -c "echo test ? /tmp/test.txt" Error response from daemon: Container f4bfde77fcd5f0454282dc21f0f0024eba66c09872c791f1da82fe097a57036f is restarting, wait until the container is running root@ahmadubuntu:~# docker ps CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES f4bfde77fcd5 nginx:alpine "/docker-entrypoint.…" 8 minutes ago Restarting (1) 2 seconds ago secure-app 80dab4fe6438 nginx:alpine "/docker-entrypoint.…" 23 hours ago Up 23 hours 80/tcp web-staging 56a44f6b6b83 agent-architecture-review-sample_arch-agent "python -m uvicorn a…" 2 months ago Up 2 months (healthy) 0.0.0.0:8090->8000/tcp, [::]:8090->8000/tcp agent-architecture-review-sample_arch-agent_1 root@ahmadubuntu:~# docker ps CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES f4bfde77fcd5 nginx:alpine "/docker-entrypoint.…" 9 minutes ago Restarting (1) 13 seconds ago secure-app 80dab4fe6438 nginx:alpine "/docker-entrypoint.…" 23 hours ago Up 23 hours 80/tcp web-staging 56a44f6b6b83 agent-architecture-review-sample_arch-agent "python -m uvicorn a…" 2 months ago Up 2 months (healthy) 0.0.0.0:8090->8000/tcp, [::]:8090->8000/tcp agent-architecture-review-sample_arch-agent_1 root@ahmadubuntu:~# docker ps CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES f4bfde77fcd5 nginx:alpine "/docker-entrypoint.…" 9 minutes ago Restarting (1) 14 seconds ago secure-app 80dab4fe6438 nginx:alpine "/docker-entrypoint.…" 23 hours ago Up 23 hours 80/tcp web-staging 56a44f6b6b83 agent-architecture-review-sample_arch-agent "python -m uvicorn a…" 2 months ago Up 2 months (healthy) 0.0.0.0:8090->8000/tcp, [::]:8090->8000/tcp agent-architecture-review-sample_arch-agent_1 root@ahmadubuntu:~# docker exec secure-app sh -c "echo test ? /tmp/test.txt" Error response from daemon: Container f4bfde77fcd5f0454282dc21f0f0024eba66c09872c791f1da82fe097a57036f is restarting, wait until the container is running 

root@ahmadubuntu:~# docker ps CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES f4bfde77fcd5 nginx:alpine "/docker-entrypoint.…" 9 minutes ago Restarting (1) 19 seconds ago secure-app 80dab4fe6438 nginx:alpine "/docker-entrypoint.…" 23 hours ago Up 23 hours 80/tcp web-staging 56a44f6b6b83 agent-architecture-review-sample_arch-agent "python -m uvicorn a…" 2 months ago Up 2 months (healthy) 0.0.0.0:8090->8000/tcp, [::]:8090->8000/tcp agent-architecture-review-sample_arch-agent_1 root@ahmadubuntu:~# docker ps CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES f4bfde77fcd5 nginx:alpine "/docker-entrypoint.…" 9 minutes ago Restarting (1) 20 seconds ago secure-app 80dab4fe6438 nginx:alpine "/docker-entrypoint.…" 23 hours ago Up 23 hours 80/tcp web-staging 56a44f6b6b83 agent-architecture-review-sample_arch-agent "python -m uvicorn a…" 2 months ago Up 2 months (healthy) 0.0.0.0:8090->8000/tcp, [::]:8090->8000/tcp agent-architecture-review-sample_arch-agent_1 root@ahmadubuntu:~# docker exec secure-app sh -c "echo test ? /tmp/test.txt" Error response from daemon: Container f4bfde77fcd5f0454282dc21f0f0024eba66c09872c791f1da82fe097a57036f is restarting, wait until the container is running
```



Your `secure-app` container is in a **crash loop** — it keeps starting, crashing with exit code 1, and restarting. Let's diagnose and fix it.

---

#### What's Happening

Table

|Symptom|Meaning|
|:--|:--|
|`Restarting (1)`|Container exited with code 1 (error), Docker is auto-restarting it|
|`docker exec` fails|You can't exec into a container that isn't running|
|Every ~13-20 seconds|The restart cycle timing|

---

#### Root Cause: `--read-only` + Nginx Conflict

Remember how you created `secure-app`?

bash

```bash
docker run -d \
  --name secure-app \
  --read-only \          # ← Root filesystem is read-only
  --user 1000:1000 \     # ← Runs as non-root
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  nginx:alpine
```

**Nginx needs to write to several directories at startup:**

Table

|Directory|Why Nginx Needs It|Your Setting Blocks It|
|:--|:--|:--|
|`/var/run/nginx.pid`|Write PID file|`--read-only`|
|`/var/log/nginx/`|Write access/error logs|`--read-only`|
|`/tmp`|Temporary files|`--read-only`|
|`/var/cache/nginx/`|Cache directory|`--read-only`|

Nginx tries to start → can't write PID file → exits with code 1 → Docker restarts it → repeat forever.

---

#### Diagnose It

##### Check the logs

bash

```bash
docker logs secure-app --tail 20
```

**Expected output:**

plain

```plain
nginx: [emerg] open() "/var/run/nginx.pid" failed (30: Read-only file system)
```

Output
```
/docker-entrypoint.sh: Sourcing /docker-entrypoint.d/15-local-resolvers.envsh    
/docker-entrypoint.sh: Launching /docker-entrypoint.d/20-envsubst-on-templates.sh                                                                     
/docker-entrypoint.sh: Launching /docker-entrypoint.d/30-tune-worker-processes.sh                                                                     /docker-entrypoint.sh: Configuration complete; ready for start up               
2026/06/23 12:57:42 [warn] 1#1: the "user" directive makes sense only if the master process runs with super-user privileges, ignored in /etc/nginx/nginx.conf:2                            
nginx: [warn] the "user" directive makes sense only if the master process runs with super-user privileges, ignored in /etc/nginx/nginx.conf:2                                              
2026/06/23 12:57:42 [emerg] 1#1: mkdir() "/var/cache/nginx/client_temp" failed (30: Read-only file system)                                                                                 
nginx: [emerg] mkdir() "/var/cache/nginx/client_temp" failed (30: Read-only file system)                                                                                                   
/docker-entrypoint.sh: /docker-entrypoint.d/ is not empty, will attempt to perform configuration                                                                                           
/docker-entrypoint.sh: Looking for shell scripts in /docker-entrypoint.d/                                                                                                                  
/docker-entrypoint.sh: Launching /docker-entrypoint.d/10-listen-on-ipv6-by-default.sh                                                                                                      
10-listen-on-ipv6-by-default.sh: info: can not modify /etc/nginx/conf.d/default.conf (read-only file system?)                                                                              
/docker-entrypoint.sh: Sourcing /docker-entrypoint.d/15-local-resolvers.envsh                                                                                                              
/docker-entrypoint.sh: Launching /docker-entrypoint.d/20-envsubst-on-templates.sh                                                                                                          
/docker-entrypoint.sh: Launching /docker-entrypoint.d/30-tune-worker-processes.sh                                                                                                          
/docker-entrypoint.sh: Configuration complete; ready for start up                                                                                                                          
2026/06/23 12:58:43 [warn] 1#1: the "user" directive makes sense only if the master process runs with super-user privileges, ignored in /etc/nginx/nginx.conf:2                            
nginx: [warn] the "user" directive makes sense only if the master process runs with super-user privileges, ignored in /etc/nginx/nginx.conf:2                                              
2026/06/23 12:58:43 [emerg] 1#1: mkdir() "/var/cache/nginx/client_temp" failed (30: Read-only file system)                                                                                 
nginx: [emerg] mkdir() "/var/cache/nginx/client_temp" failed (30: Read-only file system)
```



##### Check the restart count and exit code

bash

```bash
docker inspect secure-app --format='{{.RestartCount}}'
# → Some high number (9, 20, etc.)
# get : 54

docker inspect secure-app --format='{{.State.ExitCode}}'
# → 1

docker inspect secure-app --format='{{.State.Error}}'
# → May show the error
```

---

##### What the Logs Reveal

Table

|Error|Meaning|
|:--|:--|
|`mkdir() "/var/cache/nginx/client_temp" failed (30: Read-only file system)`|Nginx tries to create a cache directory but `--read-only` blocks it|
|`can not modify /etc/nginx/conf.d/default.conf (read-only file system?)`|Nginx entrypoint script tries to modify config but can't|
|`the "user" directive makes sense only if the master process runs with super-user privileges`|Nginx config says `user nginx` but container runs as UID 1000 (non-root), so nginx ignores the directive|

**Exit code 1** confirms nginx failed to start.

##### But Wait — There's Another Problem

The logs also show:

plain

```plain
can not modify /etc/nginx/conf.d/default.conf (read-only file system?)
```

Nginx's entrypoint script tries to auto-configure IPv6 listening by editing `default.conf`. With `--read-only`, this fails. The script continues, but it's a sign of tension.

**Better approach:** Skip the entrypoint script and run nginx directly with a minimal config:

bash

```bash
docker rm -f secure-app

docker run -d \
  --name secure-app \
  --read-only \
  --user 1000:1000 \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --tmpfs /var/cache/nginx:rw,noexec,nosuid,size=50m \
  --tmpfs /var/run:rw,noexec,nosuid,size=10m \
  --tmpfs /tmp:rw,noexec,nosuid,size=50m \
  -p 8080:80 \
  nginx:alpine \
  nginx -g 'daemon off; error_log /dev/stderr;'
```

This bypasses the entrypoint script and runs nginx directly.

---

##### Quick Fix (Just Make It Work)

If you want the fastest fix without building a custom image:

bash

```bash
docker rm -f secure-app

docker run -d \
  --name secure-app \
  --read-only \
  --user 1000:1000 \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --tmpfs /var/cache/nginx:rw,noexec,nosuid,size=50m \
  --tmpfs /var/run:rw,noexec,nosuid,size=10m \
  --tmpfs /tmp:rw,noexec,nosuid,size=50m \
  --tmpfs /etc/nginx/conf.d:rw,noexec,nosuid,size=1m \
  -p 8080:80 \
  nginx:alpine
```

The extra `--tmpfs /etc/nginx/conf.d` lets the entrypoint script modify the config.



----
----

## [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#4.2 Deploy a Multi-Container App|4.2 Deploy a Multi-Container App]]

```
root@ahmadubuntu:/home/ahmad# docker exec api nslookup db
Server:         127.0.0.11
Address:        127.0.0.11:53

** server can't find db.localdomain: NXDOMAIN

*** Can't find db.localdomain: No answer

root@ahmadubuntu:/home/ahmad# docker ps
CONTAINER ID   IMAGE                                         COMMAND                  CREATED          STATUS                  PORTS                                         NAMES
c9fc9ca8991c   node:18-alpine                                "docker-entrypoint.s…"   40 seconds ago   Up 39 seconds           0.0.0.0:3000->3000/tcp, [::]:3000->3000/tcp   api
b1394d3a2d80   postgres:15-alpine                            "docker-entrypoint.s…"   22 minutes ago   Up 22 minutes           5432/tcp                                      db
80dab4fe6438   nginx:alpine                                  "/docker-entrypoint.…"   43 hours ago     Up 43 hours             80/tcp                                        web-staging
56a44f6b6b83   agent-architecture-review-sample_arch-agent   "python -m uvicorn a…"   2 months ago     Up 2 months (healthy)   0.0.0.0:8090->8000/tcp, [::]:8090->8000/tcp   agent-architecture-review-sample_arch-agent_1
root@ahmadubuntu:/home/ahmad# docker inspect api --format='{{json .State}}' | jq .
{
  "Status": "running",
  "Running": true,
  "Paused": false,
  "Restarting": false,
  "OOMKilled": false,
  "Dead": false,
  "Pid": 380108,
  "ExitCode": 0,
  "Error": "",
  "StartedAt": "2026-06-24T08:48:09.585079837Z",
  "FinishedAt": "0001-01-01T00:00:00Z"
}
root@ahmadubuntu:/home/ahmad# docker inspect db --format='{{json .State}}' | jq .
{
  "Status": "running",
  "Running": true,
  "Paused": false,
  "Restarting": false,
  "OOMKilled": false,
  "Dead": false,
  "Pid": 378479,
  "ExitCode": 0,
  "Error": "",
  "StartedAt": "2026-06-24T08:26:46.632404188Z",
  "FinishedAt": "0001-01-01T00:00:00Z"
}
```

[Q] ok what is wrong now?


```
root@ahmadubuntu:/home/ahmad# docker inspect db --format='{{json .NetworkSettings.Networks}}' | jq .
{
  "my-app-network": {
    "IPAMConfig": null,
    "Links": null,
    "Aliases": null,
    "DriverOpts": null,
    "GwPriority": 0,
    "NetworkID": "d5d9342d9006dee9032a8338fae3e212cfee27e3cc6ea5c9794dcfd462bd40c2",
    "EndpointID": "26d7b185ad5b969f88bca39c55e61813b263f268066a57539ff8b8d8ed8b081d",
    "Gateway": "172.28.0.1",
    "IPAddress": "172.28.0.2",
    "MacAddress": "9e:5a:f1:cb:40:47",
    "IPPrefixLen": 16,
    "IPv6Gateway": "",
    "GlobalIPv6Address": "",
    "GlobalIPv6PrefixLen": 0,
    "DNSNames": [
      "db",
      "b1394d3a2d80"
    ]
  }
}
root@ahmadubuntu:/home/ahmad# docker inspect api --format='{{json .NetworkSettings.Networks}}' | jq .
{
  "my-app-network": {
    "IPAMConfig": null,
    "Links": null,
    "Aliases": null,
    "DriverOpts": null,
    "GwPriority": 0,
    "NetworkID": "d5d9342d9006dee9032a8338fae3e212cfee27e3cc6ea5c9794dcfd462bd40c2",
    "EndpointID": "05d71750190872e14b8ca6e969ab9aac79bea8dceb0bacb6bc127aa2f1769a00",
    "Gateway": "172.28.0.1",
    "IPAddress": "172.28.0.3",
    "MacAddress": "6a:a0:e2:81:4b:ea",
    "IPPrefixLen": 16,
    "IPv6Gateway": "",
    "GlobalIPv6Address": "",
    "GlobalIPv6PrefixLen": 0,
    "DNSNames": [
      "api",
      "c9fc9ca8991c"
    ]
  }
}
root@ahmadubuntu:/home/ahmad# docker exec api cat /etc/resolv.info
cat: can't open '/etc/resolv.info': No such file or directory
root@ahmadubuntu:/home/ahmad# docker exec api cat /etc/resolv.conf
# Generated by Docker Engine.
# This file can be edited; Docker Engine will not make further changes once it
# has been modified.

nameserver 127.0.0.11
search localdomain
options edns0 trust-ad ndots:0

# Based on host file: '/etc/resolv.conf' (internal resolver)
# ExtServers: [host(127.0.0.53)]
# Overrides: []
# Option ndots from: internal
root@ahmadubuntu:/home/ahmad#
```

Both containers are on the same network (`my-app-network`) with the correct DNS (`127.0.0.11`). The issue is the `search localdomain` line in `/etc/resolv.conf`.

When you run `nslookup db`, it's appending `localdomain` and querying `db.localdomain` instead of just `db`.

---

### The Problem

bash

```bash
docker exec api nslookup db
# → server can't find db.localdomain: NXDOMAIN
```

`nslookup` is stupid — it always appends the search domain. But Docker's embedded DNS should handle bare names correctly.

**The real test:** Does `ping` or `getent` work?

bash

```bash
docker exec api ping -c 2 db
docker exec api getent hosts db
```

If these work, then DNS is actually fine — `nslookup` is just being difficult.

```
root@ahmadubuntu:/home/ahmad# docker exec api cat /etc/resolv.conf
# Generated by Docker Engine.
# This file can be edited; Docker Engine will not make further changes once it
# has been modified.

nameserver 127.0.0.11
search localdomain
options edns0 trust-ad ndots:0

# Based on host file: '/etc/resolv.conf' (internal resolver)
# ExtServers: [host(127.0.0.53)]
# Overrides: []
# Option ndots from: internal
root@ahmadubuntu:/home/ahmad# docker exec api ping -c 2 db
PING db (172.28.0.2): 56 data bytes
64 bytes from 172.28.0.2: seq=0 ttl=64 time=1.254 ms
64 bytes from 172.28.0.2: seq=1 ttl=64 time=0.090 ms

--- db ping statistics ---
2 packets transmitted, 2 packets received, 0% packet loss
round-trip min/avg/max = 0.090/0.672/1.254 ms
```


---

### Test Properly

bash

```bash
# Test with ping (uses system resolver, respects Docker DNS)
docker exec api ping -c 2 db

# Test with getent (queries /etc/hosts and DNS)
docker exec api getent hosts db

# Test with wget/curl to the API itself
docker exec api wget -qO- http://db:5432 || true
# → Should get a connection (PostgreSQL will reject HTTP, but that's a DNS success)

# Test the actual API endpoint
curl http://localhost:3000/health
```

---

### If ping Works But nslookup Doesn't

This is expected behavior. `nslookup` is a debugging tool that doesn't behave like real applications. Real apps (Node.js, Python, curl, ping) use the system resolver which handles Docker's embedded DNS correctly.


### Now Test the Full Stack

bash

```bash
# 1. Test the API health endpoint
curl http://localhost:3000/health

# 2. Check API logs to see if it connected to DB
docker logs api --tail 20

# 3. Test DB connectivity from the API container
docker exec api sh -c "apk add --no-cache postgresql-client && PGPASSWORD=secret123 psql -h db -U app -d mydb -c 'SELECT 1'"
```

bash
```
root@ahmadubuntu:/home/ahmad# curl http://localhost:3000/health                  
{"status":"ok"}


root@ahmadubuntu:/home/ahmad# docker logs api --tail 20

added 81 packages in 23s

24 packages are looking for funding
  run `npm fund` for details
npm notice
npm notice New major version of npm available! 10.8.2 -> 11.17.0
npm notice Changelog: https://github.com/npm/cli/releases/tag/v11.17.0
npm notice To update run: npm install -g npm@11.17.0
npm notice
API on :3000



root@ahmadubuntu:/home/ahmad# docker exec api sh -c "apk add --no-cache postgresql-client && PGPASSWORD=secret123 psql -h db -U app -d mydb -c 'SELECT 1'"
fetch https://dl-cdn.alpinelinux.org/alpine/v3.21/main/x86_64/APKINDEX.tar.gz
fetch https://dl-cdn.alpinelinux.org/alpine/v3.21/community/x86_64/APKINDEX.tar.gz
(1/8) Installing postgresql-common (1.2-r1)
Executing postgresql-common-1.2-r1.pre-install
(2/8) Installing lz4-libs (1.10.0-r0)
(3/8) Installing libpq (17.10-r0)
(4/8) Installing ncurses-terminfo-base (6.5_p20241006-r3)
(5/8) Installing libncursesw (6.5_p20241006-r3)
(6/8) Installing readline (8.2.13-r0)
(7/8) Installing zstd-libs (1.5.6-r2)
(8/8) Installing postgresql17-client (17.10-r0)
Executing busybox-1.37.0-r12.trigger
Executing postgresql-common-1.2-r1.trigger
* Setting postgresql17 as the default version
WARNING: opening from cache https://dl-cdn.alpinelinux.org/alpine/v3.21/main: No such file or directory
WARNING: opening from cache https://dl-cdn.alpinelinux.org/alpine/v3.21/community: No such file or directory
OK: 15 MiB in 25 packages
 ?column? 
----------
        1
(1 row)



```

### Here's what we built

a **production-style multi-container application** with custom networking, DNS service discovery, and persistent data.

---

#### The Architecture

plain

```plain
┌─────────────────────────────────────────────────────────────┐
│                    Host Machine (Ubuntu)                     │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐   │
│  │         Custom Bridge: my-app-network               │   │
│  │         Subnet: 172.28.0.0/16                       │   │
│  │         Gateway: 172.28.0.1                           │   │
│  │                                                     │   │
│  │  ┌─────────────┐         ┌─────────────────────┐   │   │
│  │  │     db      │◄──────►│        api          │   │   │
│  │  │ 172.28.0.2  │  :5432  │  172.28.0.3:3000   │   │   │
│  │  │ PostgreSQL  │  TCP    │  Node.js + Express  │   │   │
│  │  │             │         │                     │   │   │
│  │  │ • app user  │         │ • Health endpoint   │   │   │
│  │  │ • secret123 │         │ • DB connection pool│   │   │
│  │  │ • mydb      │         │ • Env vars for DB   │   │   │
│  │  └─────────────┘         └──────────┬────────────┘   │   │
│  │                                     │                │   │
│  │                                     │ Port mapping   │   │
│  │                                     │ 3000:3000      │   │
│  │                                     ▼                │   │
│  │                              Host port 3000         │   │
│  │                              (accessible from        │   │
│  │                               localhost:3000)        │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                              │
│  Host filesystem: /tmp/docker-api/app.js                     │
│  │                                                            │
│  └──► Mounted into container at /app (read-write by default) │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

#### Component by Component

##### 1. The Network (`my-app-network`)

bash

```bash
docker network create \
  --driver bridge \
  --subnet 172.28.0.0/16 \
  --gateway 172.28.0.1 \
  my-app-network
```

Table

|What It Does|Why It Matters|
|:--|:--|
|Creates an isolated L2 network|Containers on this network can talk to each other directly|
|Assigns subnet `172.28.0.0/16`|65,534 available IPs for containers|
|Runs embedded DNS at `127.0.0.11`|Containers resolve each other by name (`db`, `api`)|
|Segments traffic from default bridge|Security isolation — other containers can't reach these|

**Without this:** Both containers would be on the default `bridge` network, which has no DNS service discovery and mixes with all other containers.

---

##### 2. The Database Container (`db`)

bash

```bash
docker run -d \
  --name db \
  --network my-app-network \
  --env POSTGRES_USER=app \
  --env POSTGRES_PASSWORD=secret123 \
  --env POSTGRES_DB=mydb \
  postgres:15-alpine
```

Table

|Flag|Purpose|
|:--|:--|
|`--name db`|Becomes the DNS hostname — `api` container can reach it at `db`|
|`--network my-app-network`|Joins the custom network, gets IP `172.28.0.2`|
|`--env POSTGRES_*`|Initializes the database with user, password, and default database|

**What happens inside:**

- PostgreSQL starts on port `5432`
    
- Creates user `app` with password `secret123`
    
- Creates database `mydb`
    
- Listens on all interfaces (inside the container network)
    

---

##### 3. The Application Code (`/tmp/docker-api/app.js`)

JavaScript

```javascript
const express = require("express");
const { Pool } = require("pg");

const pool = new Pool({
  host: process.env.DB_HOST,      // "db" — resolved by Docker DNS
  user: process.env.DB_USER,      // "app"
  password: process.env.DB_PASS,  // "secret123"
  database: process.env.DB_NAME   // "mydb"
});

const app = express();

app.get("/health", (req, res) => {
  res.json({ status: "ok" });
});

app.listen(3000, () => {
  console.log("API on :3000");
});
```

Table

|Part|What It Does|
|:--|:--|
|`express`|Web framework for HTTP endpoints|
|`pg` (node-postgres)|PostgreSQL client for Node.js|
|`Pool`|Connection pool — reuses DB connections efficiently|
|`process.env.*`|Reads environment variables passed via `--env`|
|`/health` endpoint|Simple health check — returns `{"status":"ok"}`|

**Note:** The DB connection is configured but not actively used in the `/health` endpoint. In a real app, you'd query the DB here.

---

##### 4. The API Container (`api`)

bash

```bash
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

Table

|Flag|Purpose|
|:--|:--|
|`--name api`|DNS hostname for the container|
|`--network my-app-network`|Joins the same network as `db`|
|`--env DB_*`|Passes DB connection config to the app|
|`-p 3000:3000`|**Port mapping** — host `3000` → container `3000`|
|`-w /app`|Working directory — where npm installs and Node runs|
|`-v /tmp/docker-api:/app`|**Bind mount** — host code into container|
|`sh -c "npm install ... && node app.js"`|Install deps, then start the app|

---

#### The Data Flow

plain

```plain
1. User opens browser/curl
   │
   ├──► http://localhost:3000/health
        │
        ├──► Host port 3000
             │
             ├──► Docker DNAT (iptables)
                  │
                  ├──► Container api:3000
                       │
                       ├──► Express receives request
                            │
                            ├──► Returns {"status":"ok"}
                                  │
                                  ◄── Response back through chain
```

plain

```plain
2. API wants to talk to DB (if /health queried DB)
   │
   ├──► process.env.DB_HOST = "db"
        │
        ├──► Docker embedded DNS (127.0.0.11)
             │
             ├──► Resolves "db" → 172.28.0.2
                  │
                  ├──► TCP connection to db:5432
                       │
                       ├──► PostgreSQL responds
```

---

#### What We Learned (Lessons Applied)

Table

|Lesson|Applied Here|
|:--|:--|
|**Custom bridge networks**|`my-app-network` with DNS|
|**Container naming**|`db` and `api` become hostnames|
|**Environment variables**|`--env` for config, no hardcoded secrets|
|**Port mapping**|`-p 3000:3000` exposes API to host|
|**Bind mounts**|`-v` for code during development|
|**Working directory**|`-w /app` keeps npm install clean|
|**DNS troubleshooting**|`ping` works, `nslookup` misleads|

---

#### What We Didn't Do (Production Gaps)

Table

|Gap|Why It Matters|Fix|
|:--|:--|:--|
|No health check on DB|API might crash if DB isn't ready|Docker Compose `depends_on` + K8s init containers|
|No volume for DB|Data lost when container stops|`-v pgdata:/var/lib/postgresql/data`|
|Secrets in env vars|Visible in `docker inspect`|Docker secrets, K8s Secrets, or external vault|
|No restart policy|Container dies, stays dead|`--restart unless-stopped`|
|No resource limits|Can consume all host resources|`--memory`, `--cpus`|
|Bind mount in production|Host dependency, not portable|Copy code into image at build time|

---

#### The Kubernetes Bridge

This same pattern in Kubernetes:

Table

|Docker|Kubernetes|
|:--|:--|
|`docker network create`|`kind: NetworkPolicy` (or default CNI)|
|`--name db`|`metadata.name: db`|
|`--env`|`env:` in Pod spec|
|`-p 3000:3000`|`Service` with `type: NodePort` or `LoadBalancer`|
|`-v /tmp/docker-api:/app`|`ConfigMap` or build image with code|
|`docker run`|`Deployment` + `Pod`|
|Custom bridge network|`Namespace` + CNI plugin|

### [Q1] So on api containter `--env DB_HOST=db` must be db name ?

Yes — **the value of `DB_HOST` must match the container name** (or the network alias) that Docker DNS knows about.

---

#### Why `DB_HOST=db` Works

When you create the database container:

bash

```bash
docker run -d \
  --name db \          # ← This name becomes the DNS hostname
  --network my-app-network \
  ...
```

Docker's embedded DNS server registers:

- `db` → `172.28.0.2`
    
- `db.my-app-network` → `172.28.0.2`
    

So when the API container does:

JavaScript

```javascript
const pool = new Pool({
  host: process.env.DB_HOST,  // "db"
  ...
});
```

Node.js resolves `db` to `172.28.0.2` via Docker's DNS at `127.0.0.11`.

---

#### What If You Used a Different Name?

Table

|Container Name|`DB_HOST` Value|Result|
|:--|:--|:--|
|`db`|`db`|✅ Works|
|`database`|`database`|✅ Works|
|`postgres`|`postgres`|✅ Works|
|`my-db`|`my-db`|✅ Works|
|`db`|`database`|❌ Fails — `database` not found in DNS|
|`db`|`172.28.0.2`|✅ Works but brittle — IP can change|

---

#### The IP Alternative (Not Recommended)

You **could** use the IP directly:

bash

```bash
docker inspect db --format='{{.NetworkSettings.Networks.my-app-network.IPAddress}}'
# → 172.28.0.2

docker run -d \
  --env DB_HOST=172.28.0.2 \
  ...
```

**Why this is bad:**

- IP changes every time you recreate the container
    
- Hardcoded IPs are unmaintainable
    
- Defeats the purpose of DNS service discovery
    

---

#### The Kubernetes Parallel

In Kubernetes, this same pattern becomes:

yaml

```yaml
# Deployment for database
metadata:
  name: db          # ← This becomes the DNS name

# Deployment for API
env:
  - name: DB_HOST
    value: "db"     # ← Must match the Service name
```

Or better, using a Service:

yaml

```yaml
apiVersion: v1
kind: Service
metadata:
  name: db          # ← DNS name: db.default.svc.cluster.local
spec:
  selector:
    app: postgres
  ports:
    - port: 5432
```

---

#### Bottom Line

> **`DB_HOST` must match the `--name` of the database container (or its Docker network alias). Docker DNS resolves this name to the container's IP automatically.**

Table

|Approach|Good?|Why|
|:--|:--|:--|
|`DB_HOST=db`|✅ Yes|Uses Docker DNS, portable, dynamic|
|`DB_HOST=172.28.0.2`|❌ No|Brittle, IP changes, hard to maintain|
|`DB_HOST=db.my-app-network`|✅ Yes|Fully qualified, works across networks|

### [Q2] but "db" is the container name ,  what if container contain muliple dbs?


Good question — **the container name is NOT the database name**. They are two different things.

---

#### Two Different Names

Table

|Name|What It Is|Where It Lives|
|:--|:--|:--|
|**Container name** (`--name db`)|Docker's identifier for the container|Docker daemon, DNS, `docker ps`|
|**Database name** (`POSTGRES_DB=mydb`)|PostgreSQL's internal database name|Inside PostgreSQL, used in SQL queries|

---

#### What Each Does

##### Container Name (`db`)

bash

```bash
docker run -d --name db ...
```

- Used by **Docker** to identify the container
    
- Used by **Docker DNS** so other containers can reach it
    
- Used by **you** in `docker stop db`, `docker logs db`
    

##### Database Name (`mydb`)

bash

```bash
--env POSTGRES_DB=mydb
```

- Used by **PostgreSQL** to create a default database
    
- Used by **your application** when connecting: `database: process.env.DB_NAME`
    
- Used in **SQL**: `\c mydb`, `SELECT * FROM mydb.users`
    

---

#### Multiple Databases Inside One Container

Yes — **one PostgreSQL container can host multiple databases**. Here's how:

bash

```bash
# Container name is "db" (one container)
docker run -d --name db postgres:15-alpine

# Inside this ONE container, PostgreSQL can have:
#   database "mydb"
#   database "analytics"
#   database "testdb"
#   database "production"
```

**To create additional databases:**

bash

```bash
# Enter the container
docker exec -it db psql -U postgres

# Inside PostgreSQL:
CREATE DATABASE analytics;
CREATE DATABASE testdb;
\l    # List all databases
```

---

#### How the API Connects

JavaScript

```javascript
const pool = new Pool({
  host: process.env.DB_HOST,      // "db" = container name (DNS)
  user: process.env.DB_USER,      // "app" = PostgreSQL user
  password: process.env.DB_PASS,  // "secret123" = PostgreSQL password
  database: process.env.DB_NAME   // "mydb" = which DB inside PostgreSQL
});
```

Table

|Parameter|Points To|Example|
|:--|:--|:--|
|`host`|Container name (DNS)|`db`|
|`user`|PostgreSQL user|`app`|
|`password`|PostgreSQL password|`secret123`|
|`database`|Database name inside PostgreSQL|`mydb`|

---

#### Multiple Databases Scenario

If your app needs to query two databases in the same container:

JavaScript

```javascript
// Connection to "mydb"
const pool1 = new Pool({
  host: "db",
  user: "app",
  password: "secret123",
  database: "mydb"
});

// Connection to "analytics" (same container, different DB)
const pool2 = new Pool({
  host: "db",           // Same container!
  user: "app",
  password: "secret123",
  database: "analytics" // Different database inside PostgreSQL
});
```

---

#### Visual

plain

```plain
┌─────────────────────────────────────────┐
│  Container: db (Docker name)            │
│  IP: 172.28.0.2                         │
│  Port: 5432                             │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │  PostgreSQL Server              │    │
│  │                                 │    │
│  │  ┌─────────┐  ┌─────────┐       │    │
│  │  │  mydb   │  │analytics│       │    │
│  │  │  (app)  │  │  (app)  │       │    │
│  │  │  users  │  │  sales  │       │    │
│  │  │  orders │  │  stats  │       │    │
│  │  └─────────┘  └─────────┘       │    │
│  │                                 │    │
│  │  PostgreSQL user: app           │    │
│  │  PostgreSQL password: secret123 │    │
│  └─────────────────────────────────┘    │
└─────────────────────────────────────────┘
           ▲
           │
    host: "db"  ← Docker DNS resolves to 172.28.0.2
    database: "mydb"  ← PostgreSQL selects which DB
```

---

#### Bottom Line

Table

|Question|Answer|
|:--|:--|
|Is `db` the database name?|**No** — it's the container name|
|Is `mydb` the container name?|**No** — it's the database name inside PostgreSQL|
|Can one container have multiple DBs?|**Yes** — PostgreSQL is a multi-database server|
|Can multiple containers share one DB name?|**Yes** — each container runs its own PostgreSQL instance|

---

### [Q3] what `ping -c 2 db` mean?

#### Breakdown

Table

|Part|Meaning|
|:--|:--|
|`ping`|Network diagnostic tool — sends ICMP echo requests to test connectivity|
|`-c 2`|**Count = 2** — send exactly 2 packets, then stop|
|`db`|The target hostname to ping|

> The ==**Internet Control Message Protocol (ICMP)**== is a crucial, connectionless Layer 3 protocol used by network devices (like routers) to communicate status and error information regarding IP packet delivery. It acts as a diagnostic tool for network troubleshooting and does not transmit user data.
> 
> **Core Functions**:
> - **Error Reporting:** Notifies the source IP address if an issue prevents data delivery (e.g., "Destination Unreachable" or a packet's "Time to Live" expiring). [1](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol), [2](https://medium.com/@0xMuhammet/how-icmp-works-from-diagnosis-to-exploitation-34b61fbfe713)
> - **Network Diagnostics:** Drives essential troubleshooting utilities like `ping` and `traceroute` to measure latency, test reachability, and map network paths. [1](https://www.fortinet.com/resources/cyberglossary/internet-control-message-protocol-icmp), [2](https://www.youtube.com/shorts/SuqplcS_WAI)
>
>  **Common ICMP Message Types:**
> - **Echo Request & Reply:** Used to test connectivity between devices.
> - **Destination Unreachable:** Informs the sender the data cannot reach its destination.
> - **Time Exceeded:** Returned when a packet's TTL value drops to zero (preventing infinite loops).
> - **Redirect:** Tells the host to use a different, more efficient router to send packets. [1](https://www.dotcom-monitor.com/learn/glossary/icmp-ping/), [2](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol)

---

#### What It Does

plain

```plain
1. Resolves "db" to an IP address (via DNS)
2. Sends ICMP packet #1 to that IP
3. Waits for reply
4. Sends ICMP packet #2 to that IP
5. Waits for reply
6. Prints summary and exits
```

---

#### Your Output Explained

bash

```bash
docker exec api ping -c 2 db

PING db (172.28.0.2): 56 data bytes        # DNS resolved "db" → 172.28.0.2
64 bytes from 172.28.0.2: seq=0 ttl=64 time=1.254 ms   # Reply #1 received
64 bytes from 172.28.0.2: seq=1 ttl=64 time=0.090 ms   # Reply #2 received

--- db ping statistics ---
2 packets transmitted, 2 packets received, 0% packet loss    # Summary
round-trip min/avg/max = 0.090/0.672/1.254 ms               # Timing stats
```

Table

|Field|Meaning|
|:--|:--|
|`56 data bytes`|Size of ICMP packet (plus headers = 64 bytes total)|
|`seq=0`|Sequence number of packet|
|`ttl=64`|Time To Live — decrements at each router hop|
|`time=1.254 ms`|Round-trip time (how fast the reply came back)|
|`0% packet loss`|All packets reached the target and returned|

---

#### Why `-c 2` Instead of Endless Ping

Table

|Command|Behavior|Use Case|
|:--|:--|:--|
|`ping db`|Runs **forever** until you press Ctrl+C|Long-running monitoring|
|`ping -c 2 db`|Sends **exactly 2 packets**, then exits|Quick test in scripts|
|`ping -c 1 db`|Sends **1 packet**, fastest check|Minimal verification|

**In Docker containers and scripts, always use `-c`** — otherwise `ping` hangs forever.

---

#### What `ping` Proves

Table

|Result|Meaning|
|:--|:--|
|`0% packet loss`|✅ Network path exists, target is reachable|
|`100% packet loss`|❌ Target is down, network blocked, or DNS failed|
|`Unknown host`|❌ DNS resolution failed|

---

#### Bottom Line

> **`ping -c 2 db` = "Send 2 test packets to the host named 'db' and report if it responds."**

It's the simplest way to verify that **DNS resolution works** AND **network connectivity exists** between containers.

---
---
---

# [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#[2] Lab Auditing Container Capabilities|[2] Lab Auditing Container Capabilities]]

## [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#Step 1 — Run Two Containers for Comparison|Step 1 — Run Two Containers for Comparison]]

```
docker run -d --name secure-nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  nginx:alpine
```


```
root@ahmadubuntu:/home/ahmad# docker inspect secure-nginx --format='{{json .State}}' | jq .
{
  "Status": "exited",
  "Running": false,
  "Paused": false,
  "Restarting": false,
  "OOMKilled": false,
  "Dead": false,
  "Pid": 0,
  "ExitCode": 1,
  "Error": "",
  "StartedAt": "2026-06-24T10:43:39.063136403Z",
  "FinishedAt": "2026-06-24T10:43:39.275763106Z"
}

root@ahmadubuntu:/home/ahmad# docker logs secure-nginx
/docker-entrypoint.sh: /docker-entrypoint.d/ is not empty, will attempt to perform configuration
/docker-entrypoint.sh: Looking for shell scripts in /docker-entrypoint.d/
/docker-entrypoint.sh: Launching /docker-entrypoint.d/10-listen-on-ipv6-by-default.sh
10-listen-on-ipv6-by-default.sh: info: Getting the checksum of /etc/nginx/conf.d/default.conf
10-listen-on-ipv6-by-default.sh: info: Enabled listen on IPv6 in /etc/nginx/conf.d/default.conf
/docker-entrypoint.sh: Sourcing /docker-entrypoint.d/15-local-resolvers.envsh
/docker-entrypoint.sh: Launching /docker-entrypoint.d/20-envsubst-on-templates.sh
/docker-entrypoint.sh: Launching /docker-entrypoint.d/30-tune-worker-processes.sh
/docker-entrypoint.sh: Configuration complete; ready for start up
2026/06/24 10:43:39 [emerg] 1#1: chown("/var/cache/nginx/client_temp", 101) failed (1: Operation not permitted)
nginx: [emerg] chown("/var/cache/nginx/client_temp", 101) failed (1: Operation not permitted)
```

The error is clear: **nginx is trying to `chown` a directory to user `101` (the `nginx` user), but it can't because you dropped all capabilities with `--cap-drop ALL`.**

Even though you added back `NET_BIND_SERVICE`, `chown` requires `CAP_CHOWN` — which you dropped.

---

### Why This Happens

Table

|What nginx does|Why it fails|
|:--|:--|
|Entrypoint script creates `/var/cache/nginx/client_temp`|OK, directory created|
|Nginx tries to `chown` it to UID `101` (the `nginx` user)|**Fails** — needs `CAP_CHOWN`|
|Nginx exits with code `1`|Container crashes|

The `nginx:alpine` image is designed to run as root initially, then drop privileges to the `nginx` user (UID `101`). But your `--cap-drop ALL` prevents the initial `chown`.

---

### Three Fixes

#### Fix 1: Add `CAP_CHOWN` Back (Minimal Change) 

bash

```bash
docker rm -f secure-nginx

docker run -d \
  --name secure-nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --cap-add CHOWN \
  nginx:alpine
```

**Tradeoff:** You now have 2 capabilities instead of 1. Still very secure.

>Worked with me

---

---

#### Fix 2: Run as the `nginx` User Directly (Better)

Skip the root-then-drop-privileges pattern. Run as `nginx` user from the start:

bash

```bash
docker rm -f secure-nginx

docker run -d \
  --name secure-nginx \
  --user nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  nginx:alpine
```

**But wait** — the `nginx` user (UID `101`) can't bind to port `80` (privileged port). That's why you need `NET_BIND_SERVICE`.

**Test:**

bash

```bash
docker logs secure-nginx
# → Might still fail because nginx config says "listen 80" and user 101 can't without the capability
```

Actually, with `--cap-add NET_BIND_SERVICE`, the `nginx` user **can** bind to port 80. This should work.

> Did Not Work With Me

---

---

#### Fix 3: Use a Custom Dockerfile (Best for Production)

Pre-configure everything so no runtime `chown` is needed:

bash

```bash
mkdir -p ~/docker-nginx && cd ~/docker-nginx

cat > Dockerfile << 'EOF'
FROM nginx:alpine

# Remove entrypoint scripts that modify config at runtime
RUN rm -rf /docker-entrypoint.d /docker-entrypoint.sh

# Pre-create cache directories with correct ownership
RUN mkdir -p /var/cache/nginx/client_temp \
    /var/cache/nginx/proxy_temp \
    /var/cache/nginx/fastcgi_temp \
    /var/cache/nginx/uwsgi_temp \
    /var/cache/nginx/scgi_temp \
    && chown -R 101:101 /var/cache/nginx

# Use non-root user
USER 101

EXPOSE 8080

# Listen on unprivileged port (no capabilities needed)
CMD ["nginx", "-g", "daemon off; error_log /dev/stderr debug;"]
EOF

docker build -t my-nginx .

docker run -d \
  --name secure-nginx \
  --read-only \
  --user 101:101 \
  --cap-drop ALL \
  --tmpfs /var/run:rw,noexec,nosuid,size=10m \
  --tmpfs /tmp:rw,noexec,nosuid,size=50m \
  -p 8080:8080 \
  my-nginx
```

**Key changes:**

- Listens on port `8080` (unprivileged — no `NET_BIND_SERVICE` needed)
- No capabilities at all (`--cap-drop ALL` with nothing added back)
- Pre-sets ownership at build time, not runtime
- `--read-only` with `--tmpfs` for runtime writable directories
    

---

### Quick Test: Fix 2 (Simplest)

bash

```bash
docker rm -f secure-nginx

docker run -d \
  --name secure-nginx \
  --user nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  nginx:alpine

sleep 2
docker ps | grep secure-nginx
curl http://localhost:80
```

Does this work? If yes, the issue was just the missing `CHOWN` capability combined with running as root.

---

### Which Fix to Choose?

Table

| Fix                            | Security | Complexity | Use Case            |
| :----------------------------- | :------- | :--------- | :------------------ |
| Add `CHOWN`                    | Good     | Simple     | Quick fix, learning |
| Run as `nginx` user            | Better   | Simple     | Standard hardening  |
| Custom Dockerfile on port 8080 | **Best** | More work  | Production          |

---

**Try Fix 2 first and tell me if it works.** If not, we'll go to Fix 3.

---

## [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#Step 3 — See the Effective Capability Bitmask|Step 3 — See the Effective Capability Bitmask - explanation]]

```
root@ahmadubuntu:/home/ahmad# cat /proc/$(docker inspect defult-nginx --format='{{.State.Pid}}')/status | grep Cap
CapInh: 0000000000000000
CapPrm: 00000000a80425fb
CapEff: 00000000a80425fb
CapBnd: 00000000a80425fb
CapAmb: 0000000000000000
root@ahmadubuntu:/home/ahmad# cat /proc/$(docker inspect secure-nginx --format='{{.State.Pid}}')/status | grep Cap
CapInh: 0000000000000000
CapPrm: 0000000000000401
CapEff: 0000000000000401
CapBnd: 0000000000000401
CapAmb: 0000000000000000
```

These are the **Linux capability bitmasks** for a running process. Let me decode what each field means and what your specific values tell us.

---

### The Five Capability Sets

Table

|Field|Full Name|What It Means|
|:--|:--|:--|
|`CapInh`|**Inheritable**|Capabilities a child process can inherit from parent|
|`CapPrm`|**Permitted**|Capabilities the process is **allowed** to use|
|`CapEff`|**Effective**|Capabilities the process is **actually using right now**|
|`CapBnd`|**Bounding**|Maximum set this process or its children can ever acquire|
|`CapAmb`|**Ambient**|Capabilities preserved across `exec()` calls (for non-root users)|

---

## [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#Step 5 — Verify Inside the Container|Step 5 — Verify Inside the Container - apply]]

### 1st responce

```
root@ahmadubuntu:/home/ahmad# docker exec -it secure-nginx sh
/ # ping -c 2 8.8.8.8
PING 8.8.8.8 (8.8.8.8): 56 data bytes

--- 8.8.8.8 ping statistics ---
2 packets transmitted, 0 packets received, 100% packet loss
```


```
/ # nginx -g 'daemon off' &
/ # 2026/06/24 11:43:50 [emerg] 40#40: unexpected end of parameter, expecting ";" in command line
nginx: [emerg] unexpected end of parameter, expecting ";" in command line
^C

[1]+  Done(1)                    nginx -g "daemon off"
```

```
/ # nginx -g 'daemon off;' &
/ # 2026/06/24 11:44:02 [emerg] 41#41: bind() to 0.0.0.0:80 failed (98: Address in use)
nginx: [emerg] bind() to 0.0.0.0:80 failed (98: Address in use)
2026/06/24 11:44:02 [emerg] 41#41: bind() to [::]:80 failed (98: Address in use)
nginx: [emerg] bind() to [::]:80 failed (98: Address in use)
2026/06/24 11:44:02 [notice] 41#41: try again to bind() after 500ms
2026/06/24 11:44:02 [emerg] 41#41: bind() to 0.0.0.0:80 failed (98: Address in use)
nginx: [emerg] bind() to 0.0.0.0:80 failed (98: Address in use)
2026/06/24 11:44:02 [emerg] 41#41: bind() to [::]:80 failed (98: Address in use)
nginx: [emerg] bind() to [::]:80 failed (98: Address in use)
2026/06/24 11:44:02 [notice] 41#41: try again to bind() after 500ms
2026/06/24 11:44:02 [emerg] 41#41: bind() to 0.0.0.0:80 failed (98: Address in use)
nginx: [emerg] bind() to 0.0.0.0:80 failed (98: Address in use)
2026/06/24 11:44:02 [emerg] 41#41: bind() to [::]:80 failed (98: Address in use)
nginx: [emerg] bind() to [::]:80 failed (98: Address in use)
2026/06/24 11:44:02 [notice] 41#41: try again to bind() after 500ms
2026/06/24 11:44:02 [emerg] 41#41: bind() to 0.0.0.0:80 failed (98: Address in use)
nginx: [emerg] bind() to 0.0.0.0:80 failed (98: Address in use)
2026/06/24 11:44:02 [emerg] 41#41: bind() to [::]:80 failed (98: Address in use)
nginx: [emerg] bind() to [::]:80 failed (98: Address in use)
2026/06/24 11:44:02 [notice] 41#41: try again to bind() after 500ms
2026/06/24 11:44:02 [emerg] 41#41: bind() to 0.0.0.0:80 failed (98: Address in use)
nginx: [emerg] bind() to 0.0.0.0:80 failed (98: Address in use)
2026/06/24 11:44:02 [emerg] 41#41: bind() to [::]:80 failed (98: Address in use)
nginx: [emerg] bind() to [::]:80 failed (98: Address in use)
2026/06/24 11:44:02 [notice] 41#41: try again to bind() after 500ms
2026/06/24 11:44:02 [emerg] 41#41: still could not bind()
nginx: [emerg] still could not bind()
^C
```

You're seeing multiple issues here. Let me break them down:

---

#### [Q1] what is "nginx -g daemon off;"

##### What It Means

Table

|Part|Meaning|
|:--|:--|
|`nginx`|The nginx web server binary|
|`-g`|**Global directive** — set a configuration option on the command line|
|`'daemon off;'`|The directive: **run nginx in the foreground, not as a background daemon**|

---

##### The `daemon` Directive

Table

|Value|Behavior|
|:--|:--|
|`daemon on;` (default)|Nginx starts, forks into background, parent process exits|
|`daemon off;`|Nginx runs in foreground, main process stays attached to terminal|

---

##### Why Docker Needs `daemon off`

**Without it:**

plain

```plain
1. Container starts nginx
2. Nginx forks, parent exits
3. Docker sees the main process exited
4. Docker thinks the container crashed → stops the container
```

**With it:**

plain

```plain
1. Container starts nginx
2. Nginx stays in foreground
3. Docker sees the process is still running
4. Container stays alive
```

---

##### Visual

plain

```plain
┌─────────────────────────────────────────┐
│  daemon on; (default)                  │
│                                         │
│  docker start nginx                     │
│       │                                 │
│       ▼                                 │
│  ┌─────────┐                            │
│  │ nginx   │ ──► forks, parent exits    │
│  │ master  │     child runs in background│
│  └─────────┘                            │
│       │                                 │
│       ▼                                 │
│  Docker: "Process exited!"              │
│  Docker: Stops container                │
│  ❌ Container dies                      │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  daemon off;                            │
│                                         │
│  docker start nginx                     │
│       │                                 │
│       ▼                                 │
│  ┌─────────┐                            │
│  │ nginx   │ ──► stays in foreground    │
│  │ master  │     process keeps running   │
│  └─────────┘                            │
│       │                                 │
│       ▼                                 │
│  Docker: "Process still running"        │
│  Docker: Container stays up             │
│  ✅ Container lives                      │
└─────────────────────────────────────────┘
```

---

##### Where It Comes From

In the `nginx:alpine` image, this is set in the Dockerfile:

dockerfile

```dockerfile
CMD ["nginx", "-g", "daemon off;"]
```

Or in the container's `docker inspect`:

bash

```bash
docker inspect nginx:alpine --format='{{.Config.Cmd}}'
# → [nginx -g daemon off;]
```

---

##### The Semicolon Is Required

Nginx config syntax uses `;` to end directives:

Table

|Wrong|Right|
|:--|:--|
|`nginx -g 'daemon off'`|`nginx -g 'daemon off;'`|
|Missing `;` → syntax error|`;` present → valid|

That's why your earlier command failed:

bash

```bash
nginx -g 'daemon off'
# → unexpected end of parameter, expecting ";"
```

---

##### Alternative: Use `foreground` Instead

Some images use:

bash

```bash
nginx -g 'daemon off;'
```

Others use a wrapper script:

bash

```bash
#!/bin/sh
nginx -g 'daemon off;'
```

Both achieve the same thing.

---

##### Bottom Line

> **`nginx -g 'daemon off;'` tells nginx to run in the foreground so Docker can track the process and keep the container alive. Without it, nginx forks to the background and Docker thinks the container has crashed.**


---

#### [Q2] **Foreground vs. Background Processes**


##### The Core Difference

Table

|Aspect|Foreground|Background|
|:--|:--|:--|
|**Attached to terminal?**|Yes|No|
|**Shows output on screen?**|Yes|No (unless redirected)|
|**Blocks shell?**|Yes — you can't type until it exits|No — shell is free immediately|
|**Docker sees it?**|Yes — process is the container's PID 1|No — parent exits, Docker thinks container died|
|**Typical use**|Interactive apps, containers|Daemons, services on host OS|

---

##### Visual Comparison

###### Foreground (What Docker Needs)

plain

```plain
Terminal/Shell
    │
    ▼
┌─────────────┐
│   nginx     │ ◄── Process attached to terminal
│  (PID 1)    │     Docker tracks this PID
│             │     When it exits, container stops
└─────────────┘
    │
    ▼
Output appears here
Ctrl+C kills it
```

###### Background (What Host OS Uses)

plain

```plain
Terminal/Shell
    │
    ▼
┌─────────────┐     ┌─────────────┐
│   shell     │────►│   nginx     │ ◄── Forked, detached
│             │     │  (daemon)   │     Parent shell is free
│             │     │             │     Docker can't see it
└─────────────┘     └─────────────┘
                           │
                           ▼
                     Runs silently
                     May write to log file
```

---

##### In Docker Context

###### Without `daemon off` (Background — FAILS)

bash

```bash
# What nginx does by default:
nginx
# 1. Master process starts
# 2. Forks worker processes
# 3. Master exits (goes to background)
# 4. Docker: "PID 1 exited!"
# 5. Docker stops the container
```

plain

```plain
Container starts
    │
    ▼
┌─────────────┐
│ nginx master│ ──► forks workers ──► exits
│   (PID 1)   │     (now background)
└─────────────┘
    │
    ▼
Docker: "Process died!"
Container stops ❌
```

---

###### With `daemon off` (Foreground — WORKS)

bash

```bash
# What nginx does with the flag:
nginx -g 'daemon off;'
# 1. Master process starts
# 2. Spawns workers
# 3. Master stays in foreground
# 4. Docker: "PID 1 still running"
# 5. Container stays alive
```

plain

```plain
Container starts
    │
    ▼
┌─────────────┐
│ nginx master│ ◄── stays as PID 1
│   (PID 1)   │     workers attached to it
│             │
└─────────────┘
    │
    ▼
Docker: "Process alive!"
Container runs ✅
```

---

##### Linux Commands to See This

###### On Your Host (Not in Docker)

bash

```bash
# Run in foreground
sleep 30
# → Blocks for 30 seconds, Ctrl+C to stop

# Run in background
sleep 30 &
# → Immediately returns, process runs in background
# → [1] 12345 (job number and PID)

# Check background jobs
jobs
# → [1]+  Running                 sleep 30

# Bring to foreground
fg %1
# → Now attached, Ctrl+C kills it
```

---

##### In Docker: The Critical Rule

> **The container lives as long as its PID 1 process lives.** **If PID 1 exits, the container dies — regardless of background children.**

This is why every Docker image must use foreground mode:

Table

|Image|How They Stay in Foreground|
|:--|:--|
|`nginx`|`nginx -g 'daemon off;'`|
|`apache`|`apachectl -DFOREGROUND`|
|`mysql`|`mysqld` (already foreground)|
|`postgres`|`postgres` (already foreground)|
|`node`|`node app.js` (already foreground)|
|`python`|`python app.py` (already foreground)|

---

##### Your Earlier Error Explained

bash

```bash
# You ran this inside the container:
nginx -g 'daemon off;' &
# → The & puts it in BACKGROUND inside the container!

# Then you tried again:
nginx -g 'daemon off;'
# → "Address in use" because the background one was still running!
```

The `&` was the problem. Inside a container, **never use `&`** — it detaches the process from PID 1.

---

##### Bottom Line

Table

| |Foreground|Background|
|:--|:--|:--|
|**Docker**|✅ Required — PID 1 must stay alive|❌ Container dies immediately|
|**Host OS**|For interactive apps|For long-running daemons|
|**Signal handling**|Clean — signals reach the process|Complex — may lose signals|
|**Logging**|Direct to stdout/stderr (Docker captures)|Must write to files|

---

#### Issue 1: `ping` Fails (100% Packet Loss)

bash

```bash
ping -c 2 8.8.8.8
# → 100% packet loss
```

This is expected with `--cap-drop ALL`. `ping` requires `CAP_NET_RAW` to send ICMP packets. You dropped it.

**Fix:** You don't need `ping` to work in a hardened container. But if you want it:

bash

```bash
--cap-add NET_RAW
```

---

#### Issue 2: `nginx -g 'daemon off'` Syntax Error

bash

```bash
nginx -g 'daemon off'
# → unexpected end of parameter, expecting ";"
```

The `-g` flag expects a **directive with semicolon**:

Table

|Wrong|Right|
|:--|:--|
|`nginx -g 'daemon off'`|`nginx -g 'daemon off;'`|

Nginx config syntax requires `;` at the end of directives.

---

#### Issue 3: `bind() to 0.0.0.0:80 failed (98: Address in use)`

bash

```bash
nginx -g 'daemon off;'
# → bind() to 0.0.0.0:80 failed (98: Address in use)
```

**Error 98 = `EADDRINUSE`** — port 80 is already taken.

**Why:** The original nginx process (started by the container's entrypoint) is **already running** and already bound to port 80. You're trying to start a **second** nginx process on the same port.

**Check:**

bash

```bash
ps aux | grep nginx
# → You'll see the original nginx master process running
```

---

#### What's Actually Happening

Your container started successfully this time! The `secure-nginx` container is running nginx on port 80. When you `docker exec` into it and try to start nginx manually, you're conflicting with the already-running instance.

---

#### Verify the Container is Working

bash

```bash
# From the HOST (not inside the container)
curl http://localhost:80
# → Welcome to nginx!

# Or check container status
docker ps | grep secure-nginx
```

---

#### If You Want to Test nginx Commands Inside the Container

bash

```bash
docker exec -it secure-nginx sh

# Check if nginx is already running
ps aux | grep nginx
# → 1 root     nginx: master process nginx -g daemon off;
# → 101 nginx  nginx: worker process

# Test the config without starting
nginx -t
# → configuration file /etc/nginx/nginx.conf test is successful

# Reload config (if you made changes)
nginx -s reload

# Don't try to start a second nginx instance!
```

---

#### Summary of Your "Errors"

Table

|What You Saw|Reality|
|:--|:--|
|`ping` fails|Expected — `CAP_NET_RAW` dropped|
|`daemon off` syntax error|Missing `;`|
|`Address in use`|Nginx already running — you tried to start it twice|
|Container "not working"|Actually working fine — you just tested it wrong|

---

#### The Real Test

bash

```bash
# From your host:
curl -I http://localhost:80
# → HTTP/1.1 200 OK

# Or:
docker ps | grep secure-nginx
# → STATUS: Up
```

---

### 2nd responce

```
root@ahmadubuntu:/home/ahmad# curl http://localhost:80
curl: (7) Failed to connect to localhost port 80 after 0 ms: Couldn't connect to server
root@ahmadubuntu:/home/ahmad# curl http://localhost:80
curl: (7) Failed to connect to localhost port 80 after 0 ms: Couldn't connect to server
```

```
root@ahmadubuntu:/home/ahmad# docker ps
CONTAINER ID   IMAGE                                         COMMAND                  CREATED             STATUS                  PORTS                                         NAMES
9f6192eff302   nginx:alpine                                  "/docker-entrypoint.…"   19 minutes ago      Up 19 minutes           80/tcp                                        secure-nginx
9e5ecbe0aa17   nginx:alpine                                  "/docker-entrypoint.…"   About an hour ago   Up About an hour        80/tcp                                        defult-nginx
56a44f6b6b83   agent-architecture-review-sample_arch-agent   "python -m uvicorn a…"   2 months ago        Up 2 months (healthy)   0.0.0.0:8090->8000/tcp, [::]:8090->8000/tcp   agent-architecture-review-sample_arch-agent_1
```


```
root@ahmadubuntu:/home/ahmad# docker exec -it secure-nginx sh
/ # nginx -t
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
/ # ps aux | grep nginx
    1 root      0:00 nginx: master process nginx -g daemon off;
   58 root      0:00 grep nginx
/ #
```

The container is running but **no port is mapped to the host**. Look at `docker ps`:

plain

```plain
PORTS
80/tcp
```

**No `0.0.0.0:80->80/tcp`**. Just `80/tcp` means the port is exposed inside the container but not reachable from outside.

---

#### Why

You created the container without `-p 80:80`:

bash

```bash
docker run -d --name secure-nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  nginx:alpine
```

**No `-p` flag = no port mapping.**

---

#### The Fix

bash

```bash
# Remove the old container
docker rm -f secure-nginx

# Recreate WITH port mapping
docker run -d \
  --name secure-nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  -p 80:80 \
  nginx:alpine
```

**Then test:**

bash

```bash
curl http://localhost:80
```

---

#### Why Nginx Shows Only One Process

bash

```bash
ps aux | grep nginx
# → 1 root nginx: master process
# → (no worker process shown)
```

The `grep nginx` process itself appears in the output but the worker is missing because:

1. The worker runs as user `nginx` (UID 101), not root
2. Your `ps` might not show it depending on flags
    

**Check properly:**

bash

```bash
ps aux | grep -v grep | grep nginx
# or
ps -eo pid,user,comm | grep nginx
```

---

#### Also: Why Only Master Process?

With `--cap-drop ALL`, the master process starts but may not spawn workers properly because:

- The entrypoint script failed earlier (`chown` failed)
- The master is running but workers can't start due to permission issues

Actually, looking at your earlier logs, the container **started successfully this time** because you didn't use `--read-only` or `--user` — just capabilities. So it should work with port mapping.

---

#### Quick Fix Command


```bash

# Add SETUID and SETGID capabilities
docker rm -f secure-nginx

docker run -d \
  --name secure-nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --cap-add CHOWN \
  --cap-add SETUID \
  --cap-add SETGID \
  -p 80:80 \
  nginx:alpine

```

```bash
# Output
root@ahmadubuntu:/home/ahmad# docker exec secure-nginx ps aux | grep nginx       
    1 root      0:00 nginx: master process nginx -g daemon off;                  
   30 nginx     0:00 nginx: worker process                                       
   31 nginx     0:00 nginx: worker process
   
# but not working       
root@ahmadubuntu:/home/ahmad# curl -v http://172.17.0.3:80
*   Trying 172.17.0.3:80...
sudo systemctl restart docker* connect to 172.17.0.3 port 80 from 192.168.163.128 port 60556 failed: Connection refused
* Failed to connect to 172.17.0.3 port 80 after 75002 ms: Couldn't connect to server
* Closing connection
curl: (7) Failed to connect to 172.17.0.3 port 80 after 75002 ms: Couldn't connect to server


root@ahmadubuntu:/home/ahmad# sudo iptables -L FORWARD -n | grep 172.17.0.3
root@ahmadubuntu:/home/ahmad# sudo iptables -L FORWARD -n -v
Chain FORWARD (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination         
 129K  149M DOCKER-USER  0    --  *      *       0.0.0.0/0            0.0.0.0/0           
 129K  149M DOCKER-FORWARD  0    --  *      *       0.0.0.0/0            0.0.0.0/0           
root@ahmadubuntu:/home/ahmad# sudo iptables -L DOCKER -n -v
Chain DOCKER (3 references)
 pkts bytes target     prot opt in     out     source               destination         
    0     0 ACCEPT     6    --  !docker0 docker0  0.0.0.0/0            172.17.0.3           tcp dpt:80
   12   768 ACCEPT     6    --  !br-a432c0a179a8 br-a432c0a179a8  0.0.0.0/0            172.18.0.2           tcp dpt:8000
    0     0 DROP       0    --  !docker0 docker0  0.0.0.0/0            0.0.0.0/0           
    0     0 DROP       0    --  !br-a432c0a179a8 br-a432c0a179a8  0.0.0.0/0            0.0.0.0/0           
    0     0 DROP       0    --  !br-cb82c23d05ed br-cb82c23d05ed  0.0.0.0/0            0.0.0.0/0           
root@ahmadubuntu:/home/ahmad# sudo iptables -L DOCKER-USER -n -v
Chain DOCKER-USER (1 references)
 pkts bytes target     prot opt in     out     source               destination         
root@ahmadubuntu:/home/ahmad# ip addr show docker0
3: docker0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default 
    link/ether 0a:c8:29:3c:91:02 brd ff:ff:ff:ff:ff:ff
    inet6 fe80::8c8:29ff:fe3c:9102/64 scope link 
       valid_lft forever preferred_lft forever
root@ahmadubuntu:/home/ahmad# brctl show docker0 2>/dev/null || ip link show master docker0
259: veth8f0d232@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master docker0 state UP mode DEFAULT group default 
    link/ether ca:15:6b:82:a8:2a brd ff:ff:ff:ff:ff:ff link-netnsid 2
271: veth432f3fa@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master docker0 state UP mode DEFAULT group default 
    link/ether 92:ce:00:1c:78:60 brd ff:ff:ff:ff:ff:ff link-netnsid 1
root@ahmadubuntu:/home/ahmad# sudo ufw status
Status: inactive
```


**this was the fix:**

```bash
root@ahmadubuntu:/home/ahmad# docker rm -f secure-nginx
secure-nginx
root@ahmadubuntu:/home/ahmad# docker run -d \
  --name secure-nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --cap-add CHOWN \
  --cap-add SETUID \
  --cap-add SETGID \
  -p 80:80 \
  nginx:alpine
1d735dd059873d73308f43f36aa9f64bc32fc4a45ef0f5d58f2d4d0ad112bd7a

root@ahmadubuntu:/home/ahmad# ip addr show docker0
3: docker0: <NO-CARRIER,BROADCAST,MULTICAST,UP> mtu 1500 qdisc noqueue state DOWN group default 
    link/ether 0a:c8:29:3c:91:02 brd ff:ff:ff:ff:ff:ff
    inet 172.17.0.1/16 brd 172.17.255.255 scope global docker0
       valid_lft forever preferred_lft forever
    inet6 fe80::8c8:29ff:fe3c:9102/64 scope link 
       valid_lft forever preferred_lft forever

root@ahmadubuntu:/home/ahmad# curl -I http://localhost:80
HTTP/1.1 200 OK
Server: nginx/1.31.2
Date: Thu, 25 Jun 2026 08:48:55 GMT
Content-Type: text/html
Content-Length: 896
Last-Modified: Wed, 17 Jun 2026 15:58:07 GMT
Connection: keep-alive
ETag: "6a32c40f-380"
Accept-Ranges: bytes
```

Let me explain what happened:
##### What Was Broken

**`docker0` lost its IPv4 address (`172.17.0.1`)**. Without it:

Table

|Component|What It Needs|What Happened|
|:--|:--|:--|
|Host → Container routing|`docker0` as gateway|No IP = no route|
|`docker-proxy`|Bridge IP to forward packets|Ran but couldn't deliver|
|`iptables` DNAT|Container IP to NAT to|Existed but packets died at bridge|
|Container outbound|Gateway IP for default route|Worked (container could reach out?)|

Actually, container outbound probably worked because the bridge interface was still UP at L2, but host→container was broken because the host had no IP on the bridge to route through.

---

##### What `docker0` Is

`docker0` is the **default Linux bridge interface** that Docker creates for container networking.

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│                                         │
│  ┌─────────────┐                        │
│  │   docker0   │  ← Virtual bridge      │
│  │ 172.17.0.1  │     (like a switch)    │
│  │             │                        │
│  │  ┌─────┐    │                        │
│  │  │veth0│────┼────► Container A       │
│  │  │veth1│────┼────► Container B       │
│  │  └─────┘    │                        │
│  └─────────────┘                        │
│       │                                 │
│       ▼ NAT                             │
│    Host eth0                            │
│    Public IP                            │
└─────────────────────────────────────────┘
```

Table

|Property|Value|
|:--|:--|
|Type|Linux bridge (virtual L2 switch)|
|Default IP|`172.17.0.1/16`|
|Purpose|Connects all default-bridge containers to each other and the host|
|Created by|Docker daemon at startup|

When you create a container on the default bridge:

1. Docker creates a **veth pair** (virtual Ethernet cable)
2. One end attaches to `docker0`
3. Other end attaches to the container's network namespace
4. Container gets IP from `172.17.0.0/16` range

---

##### What `docker-proxy` Is

`docker-proxy` is a **userspace process** that handles port forwarding when `iptables` alone can't.

plain

```plain
┌─────────────────────────────────────────┐
│              Host Machine               │
│                                         │
│  User requests localhost:80             │
│       │                                 │
│       ▼                                 │
│  ┌──────────────┐   ┌─────────────┐     │
│  │ docker-proxy │──►│  docker0    │     │
│  │  (port 80)   │   │ 172.17.0.1  │     │
│  └──────────────┘   └──────┬──────┘     │
│       Listens on host      │             │
│       Forwards to container│             │
│                            ▼             │
│                      Container:80        │
│                      172.17.0.3          │
└─────────────────────────────────────────┘
```

Table

|When It Runs|Why|
|:--|:--|
|`-p 80:80` is used|Docker needs to forward host port to container|
|`iptables` can't handle it alone|E.g., localhost binding, IPv6, or certain kernel configs|

**Two paths for port forwarding:**

Table

|Path|Mechanism|When Used|
|:--|:--|:--|
|`iptables` DNAT|Kernel-level, faster|Default, most cases|
|`docker-proxy`|Userspace, slower|Fallback, localhost, or when iptables fails|

In your case, both were active:

bash

```bash
ps aux | grep docker-proxy | grep 80
# → docker-proxy for IPv4 (0.0.0.0:80)
# → docker-proxy for IPv6 (:: :80)
```

But `docker-proxy` couldn't deliver packets because `docker0` had no IP — there was no route to the container.

---

##### Why Restarting Docker Fixed It

bash

```bash
sudo systemctl restart docker
```

Docker daemon:

1. Destroyed the broken `docker0`
2. Recreated it with proper config
3. Assigned `172.17.0.1/16`
4. Rebuilt all `iptables` rules
5. Restarted `docker-proxy` processes with correct state

---

##### Summary Table

Table

|Component|Role|What Broke|Fix|
|:--|:--|:--|:--|
|`docker0`|Bridge interface, gateway for containers|Lost IPv4 address|Restart Docker|
|`docker-proxy`|Userspace port forwarding|Ran but couldn't route|Restart Docker|
|`iptables` DNAT|Kernel port forwarding|Rules existed but unreachable|Restart Docker|
|Container IP|`172.17.0.3`|Valid but unreachable from host|Restart Docker|

---

##### Quick Verification Commands

bash

```bash
# Check docker0 is healthy
ip addr show docker0
# → inet 172.17.0.1/16 brd 172.17.255.255 scope global docker0

# Check routing
ip route | grep docker0
# → 172.17.0.0/16 dev docker0 proto kernel scope link src 172.17.0.1

# Check iptables
sudo iptables -t nat -L DOCKER -n | grep 80
# → DNAT tcp -- !docker0 docker0 0.0.0.0/0 172.17.0.3 tcp dpt:80

# Test
curl -I http://localhost:80
# → HTTP/1.1 200 OK
```

---

##### Bottom Line

> **`docker0` is the bridge that connects containers to the host. `docker-proxy` forwards ports from the host to containers. When `docker0` lost its IP, the path broke — packets had nowhere to go. Restarting Docker recreated the bridge with the correct configuration.**


----


### [3] This troubleshooting session was packed with real-world lessons.

Yes — this troubleshooting session was packed with real-world lessons. Let me highlight the key ones:

---

#### [3.1] Key Lessons from This Session

##### 1. Capabilities Are Granular

Table

|What We Learned|Why It Matters|
|:--|:--|
|`--cap-drop ALL` removes everything|Good for security, but breaks most apps|
|`--cap-add NET_BIND_SERVICE`|Allows binding to ports < 1024|
|`--cap-add CHOWN`|Allows changing file ownership|
|`--cap-add SETUID`|Allows dropping to non-root user|
|`--cap-add SETGID`|Allows changing group identity|

**Nginx needs ALL of these to start properly:**

- `NET_BIND_SERVICE` → bind to port 80
    
- `CHOWN` → set ownership of cache directories
    
- `SETUID` + `SETGID` → drop from root to nginx user
    

---

##### 2. Defense in Depth Requires Understanding

We started with:

bash

```bash
--cap-drop ALL --cap-add NET_BIND_SERVICE
```

**This was incomplete.** The app crashed because we didn't understand what nginx actually does at startup.

**The mindset shift:**

> Security hardening is iterative. You start restrictive, observe failures, add back the minimum needed, and document why.

---

##### 3. Process Structure Matters

Table

|Observation|Meaning|
|:--|:--|
|Only master process, no workers|Privilege dropping failed|
|Master + workers running|Capabilities are sufficient|
|`ps aux` shows user `nginx`|Privilege drop succeeded|

**This is how you debug containerized apps:**

1. Check if process exists
    
2. Check if subprocesses spawned
    
3. Check who owns the processes
    
4. Check logs for the failure point
    

---

##### 4. Docker Networking Has Multiple Layers

Table

|Layer|Component|What Can Break|
|:--|:--|:--|
|Port mapping|`-p 80:80`|Missing flag, wrong port|
|Userspace proxy|`docker-proxy`|Runs but can't route|
|Bridge interface|`docker0`|**Lost IP address** ← our bug|
|iptables NAT|`iptables -t nat`|Rules point to wrong IP|
|Container interface|`veth` pair|Not attached to bridge|

**Our bug was at the bridge layer** — the deepest, least obvious layer.

---

##### 5. Diagnostic Methodology

We followed a systematic approach:

plain

```plain
symptom: curl hangs
    │
    ├──► check container running? ✅ yes
    │
    ├──► check nginx processes? ⚠️ only master
    │
    ├──► add capabilities → now has workers ✅
    │
    ├──► curl still hangs → not nginx issue
    │
    ├──► check from inside container? ✅ works
    │
    ├──► check from host? ❌ fails
    │
    ├──► check docker-proxy? ✅ running
    │
    ├──► check iptables? ✅ rules exist
    │
    ├──► check docker0 IP? ❌ MISSING!
    │
    └──► fix: restart Docker → IP restored ✅
```

**The lesson:** When the obvious layers look fine, dig deeper. Check the network infrastructure.

---

##### 6. Restarting Docker Is a Valid Fix

Table

|When to Use|When NOT to Use|
|:--|:--|
|Bridge network corruption|Production during peak hours|
|iptables rules stale|Without understanding why|
|docker-proxy stuck|As first resort without diagnosis|

**In production, you'd investigate the root cause** (why did `docker0` lose its IP?), but for learning, the restart validated the diagnosis.

---

#### The Mindset Shift

Table

|Before This Session|After|
|:--|:--|
|"Add `--cap-drop ALL` for security"|"Know what capabilities your app actually needs"|
|"Port mapping just works"|"There are 4 layers that can each break"|
|"If container is up, it's fine"|"Check processes, check logs, check network"|
|"Restart if something breaks"|"Diagnose systematically, then fix"|

---

#### Quick Reference: Hardened Nginx That Works

bash

```bash
docker run -d \
  --name secure-nginx \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --cap-add CHOWN \
  --cap-add SETUID \
  --cap-add SETGID \
  -p 80:80 \
  nginx:alpine
```

Table

|Capability|Why Nginx Needs It|
|:--|:--|
|`NET_BIND_SERVICE`|Bind to port 80|
|`CHOWN`|Change ownership of cache dirs|
|`SETUID`|Drop privileges to nginx user|
|`SETGID`|Change group to nginx group|

---

#### What to Remember for Interviews

**Q: How do you secure a container without breaking it?**

> "I start with principle of least privilege — `--cap-drop ALL`, non-root user, read-only filesystem. Then I test iteratively, adding back only the capabilities the application strictly needs. For nginx, that turned out to be `NET_BIND_SERVICE`, `CHOWN`, `SETUID`, and `SETGID`. I verify by checking process structure and testing connectivity at each layer."


---

### [4] **Docker Networking Layers Deep Dive**

---

#### The Full Stack

When you run `docker run -p 80:80`, traffic passes through **5 distinct layers** before reaching your application:

plain

```plain
┌─────────────────────────────────────────────────────────────┐
│  LAYER 1: Host Network Interface                            │
│  eth0, wlan0 — your physical connection to the world         │
│  IP: 203.0.113.5 (example)                                  │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│  LAYER 2: Port Mapping (-p 80:80)                           │
│  docker-proxy OR iptables DNAT                              │
│  "Send host port 80 to container"                           │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│  LAYER 3: Docker Bridge (docker0)                           │
│  Virtual switch connecting containers                        │
│  IP: 172.17.0.1                                             │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│  LAYER 4: Virtual Ethernet Pair (veth)                     │
│  Virtual cable: one end on bridge, one end in container      │
│  veth0 ←→ eth0 (inside container)                          │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│  LAYER 5: Container Network Namespace                       │
│  eth0 inside container — isolated interface                  │
│  IP: 172.17.0.3                                             │
│  Application listens here (nginx on port 80)                │
└─────────────────────────────────────────────────────────────┘
```

---

##### Layer 1: Host Network Interface

Table

|What|Your machine's physical or virtual network card|
|:--|:--|
|IP|Your public or local IP (e.g., `192.168.1.5`, `10.0.0.5`)|
|Role|Receives packets from the internet or local network|

**What can break:**

- Firewall on host blocks port 80
- Another service uses port 80
- Network interface down
    

**Check:**

bash

```bash
ip addr show eth0
sudo ss -tlnp | grep 80
```

---

##### Layer 2: Port Mapping

Two mechanisms, one goal: forward host port to container port.
###### Mechanism A: iptables DNAT (Preferred — Kernel Level)

bash

```bash
sudo iptables -t nat -L DOCKER -n | grep 80
# → DNAT tcp -- !docker0 docker0 0.0.0.0/0 172.17.0.3 tcp dpt:80
```

Table

|Aspect|Details|
|:--|:--|
|Speed|Fast (kernel space)|
|Visibility|`iptables -t nat -L`|
|When used|Default for most port mappings|

###### Mechanism B: docker-proxy (Userspace Fallback)

bash

```bash
ps aux | grep docker-proxy | grep 80
# → /usr/bin/docker-proxy -proto tcp -host-ip 0.0.0.0 -host-port 80 -container-ip 172.17.0.3 -container-port 80
```

Table

|Aspect|Details|
|:--|:--|
|Speed|Slower (userspace copy)|
|Visibility|Process list|
|When used|IPv6, localhost, or iptables unavailable|

**What can break:**

- iptables rules point to wrong container IP (stale after recreation)
- docker-proxy crashes or binds to wrong interface
- `-p` flag missing or wrong port
    

**Check:**

bash

```bash
sudo iptables -t nat -L DOCKER -n | grep 80
ps aux | grep docker-proxy | grep 80
```

---

##### Layer 3: Docker Bridge (docker0)

Table

|Property|Value|
|:--|:--|
|Type|Linux bridge (virtual L2 switch)|
|Default IP|`172.17.0.1/16`|
|Purpose|Connects all default-bridge containers|

**How it works:**

- Acts like a network switch
- Forwards packets between veth interfaces based on MAC addresses
- NATs outbound traffic via `iptables MASQUERADE`
    

**What can break:**

- **IP missing** ← our bug
- Bridge down
- Conflicting subnet with host network

**Check:**

bash

```bash
ip addr show docker0
ip link show docker0
```

**Our bug:**

bash

```bash
ip addr show docker0
# → NO "inet 172.17.0.1/16" — only IPv6 link-local
# → Bridge existed but couldn't route IPv4
```

---

##### Layer 4: Virtual Ethernet Pair (veth)

Table

|Property|Details|
|:--|:--|
|Type|Virtual network cable (pair of interfaces)|
|One end|`vethXXXXX` on host, attached to `docker0`|
|Other end|`eth0` inside container namespace|

**Visual:**

plain

```plain
Host side                    Container side
┌─────────┐                ┌─────────┐
│ veth0   │◄══════════════►│  eth0   │
│ (host)  │   virtual cable│(container)│
└────┬────┘                └─────────┘
     │
     └── attached to docker0
```

**What can break:**

- veth not attached to bridge
- veth interface down
- MTU mismatch

**Check:**

bash

```bash
# See veth interfaces attached to docker0
ip link show master docker0

# Or use bridge command
sudo bridge link show docker0
```

---

##### Layer 5: Container Network Namespace

Table

|Property|Details|
|:--|:--|
|Isolation|Container has its own network stack|
|Interfaces|`eth0`, `lo` (loopback)|
|IP|Assigned from bridge subnet (e.g., `172.17.0.3/16`)|
|Routing|Default gateway = bridge IP (`172.17.0.1`)|

**What can break:**

- Container has no IP (DHCP-like allocation failed)
- Default route missing
- Application not listening on right interface
    

**Check from inside container:**

bash

```bash
docker exec mycontainer ip addr
docker exec mycontainer ip route
docker exec mycontainer ss -tlnp
```

---

#### The Troubleshooting Flow

plain

```plain
curl localhost:80 fails
    │
    ▼
┌─────────────────────────────────┐
│ Check: Is container running?    │
│ docker ps | grep mycontainer    │
└────────────────────────┬────────┘
    │ No → Start container
    │ Yes → Continue
    ▼
┌─────────────────────────────────┐
│ Check: Is app listening inside? │
│ docker exec mycontainer ss -tlnp│
└────────────────────────┬────────┘
    │ No → Check app logs, config
    │ Yes → Continue
    ▼
┌─────────────────────────────────┐
│ Check: Can we reach from inside?│
│ docker exec mycontainer curl localhost│
└────────────────────────┬────────┘
    │ No → App issue (not networking)
    │ Yes → Continue (network layer issue)
    ▼
┌─────────────────────────────────┐
│ Check: Container IP exists?     │
│ docker inspect mycontainer --format='{{.NetworkSettings.IPAddress}}'│
└────────────────────────┬────────┘
    │ No → Network not attached
    │ Yes → Continue
    ▼
┌─────────────────────────────────┐
│ Check: docker0 bridge healthy?  │
│ ip addr show docker0            │
└────────────────────────┬────────┘
    │ No IP → Restart Docker
    │ Has IP → Continue
    ▼
┌─────────────────────────────────┐
│ Check: iptables DNAT correct?   │
│ sudo iptables -t nat -L DOCKER -n│
└────────────────────────┬────────┘
    │ Wrong IP → Remove/recreate container
    │ Correct → Continue
    ▼
┌─────────────────────────────────┐
│ Check: docker-proxy running?    │
│ ps aux | grep docker-proxy      │
└────────────────────────┬────────┘
    │ Missing → Restart Docker
    │ Running → Check host firewall
```

---

#### What Broke in Our Case

Table

|Layer|Status|What We Found|
|:--|:--|:--|
|L1 Host|✅ OK|curl attempted connection|
|L2 Port mapping|✅ OK|docker-proxy running, iptables rules existed|
|L3 Bridge|❌ **BROKEN**|`docker0` had no IPv4 address|
|L4 veth|✅ OK|Interfaces attached to bridge|
|L5 Container|✅ OK|Container had IP, app listening|

**The failure was at Layer 3** — the bridge lost its IP, so packets couldn't route between host and container despite all other layers appearing healthy.

---

#### Bottom Line

> **Docker networking is a stack of 5 layers. When troubleshooting, verify each layer systematically from the application outward. The deepest layers (bridge, veth) are often the culprit when symptoms are confusing — the app works internally but is unreachable externally.**

---

