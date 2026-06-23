# [1] Lab: Docker Fundamentals — From Container Creation to Secure Networking

### 1.2 Inspect the Container's Internals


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

## Step 1: Check Your Storage Driver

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

## Step 2: Inspect Based on Your Driver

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

## What Your Output Reveals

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

---

## Inspect Your Container's Filesystem

### 1. View the Merged Filesystem (What the Container Sees)

bash

```bash
# This is the unified view — same as inside the container
sudo ls /var/lib/docker/rootfs/overlayfs/80dab4fe6438d99922f997b01cca16d6deefeb447170957bddef8e1f172a557a/
```

You should see the container's full root filesystem: `bin`, `etc`, `usr`, `var`, etc.

---

### 2. View the Writable Layer (Container Changes)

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

### 3. View the Read-Only Image Layers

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

### 4. Map Snapshots to Image Layers

bash

```bash
# See which snapshot IDs belong to which image
docker image inspect nginx:alpine --format='{{json .RootFS.Layers}}' | jq .

# Or use containerd directly
ctr -n moby snapshots ls | grep -E "407|408|405|404|403|402|401|400|399|397"
```

---

## Copy-on-Write in Action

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

## Summary: Your System's Architecture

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

## Quick Commands to Run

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