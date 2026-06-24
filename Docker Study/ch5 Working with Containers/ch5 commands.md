# [1] `docker inspect`
```
docker inspect
```


The user wants to understand what `docker inspect` does and how to use its `man` page. This is a straightforward explanation question about a Docker CLI command. I should explain:

1. What `docker inspect` does at a high level
    
2. How to read its man page
    
3. Key options and common usage patterns
    
4. Practical examples
    

This doesn't require any tools - just a clear, structured explanation. Let me provide a comprehensive answer.

Search

docker inspect command man page documentation 2026

9 results

Here's everything you need to know about `docker inspect` and how to read its man page.



---

## What `docker inspect` Does

`docker inspect` returns **low-level, detailed information** about Docker objects in JSON format. It's the "X-ray" command — it shows you everything Docker knows about a container, image, volume, network, or other object.

**Objects you can inspect:**

- Container
    
- Image
    
- Volume
    
- Network
    
- Node (Swarm)
    
- Service (Swarm)
    
- Task
    
- Plugin


## **When to Use `docker inspect`**

### Quick Reference: What Problem Are You Solving?

Table

|You Need To...|Use `docker inspect`|Example|
|:--|:--|:--|
|**Find a container's IP address**|✅ Yes|`docker inspect -f '{{.NetworkSettings.IPAddress}}' myapp`|
|**See what command a container runs**|✅ Yes|`docker inspect -f '{{.Config.Cmd}}' myapp`|
|**Check if a container is using too much memory**|❌ No|Use `docker stats`|
|**See real-time CPU usage**|❌ No|Use `docker stats`|
|**Check why a container exited**|✅ Yes|`docker inspect -f '{{.State.ExitCode}}' myapp`|
|**View container logs**|❌ No|Use `docker logs`|
|**See what ports are mapped**|✅ Yes|`docker inspect -f '{{json .HostConfig.PortBindings}}' myapp`|
|**List running containers**|❌ No|Use `docker ps`|
|**Check image layers**|✅ Yes|`docker inspect -f '{{json .RootFS.Layers}}' nginx`|
|**See environment variables**|✅ Yes|`docker inspect -f '{{range .Config.Env}}{{.}} {{end}}' myapp`|
|**Debug a networking issue**|✅ Yes|`docker inspect -f '{{json .NetworkSettings}}' myapp`|
|**Check security settings**|✅ Yes|`docker inspect -f '{{json .HostConfig.CapDrop}}' myapp`|

---

### The Rule of Thumb

> **Use `docker inspect` when you need to see the _configuration and state metadata_ of a Docker object.**
> 
> **Use other commands when you need _runtime metrics_ or _logs_.**

Table

|Category|`docker inspect`|Other Commands|
|:--|:--|:--|
|**Configuration**|✅ Env vars, commands, mounts, networks||
|**State**|✅ Status, exit code, health, PID||
|**Metadata**|✅ Labels, creation time, image used||
|**Real-time metrics**|❌|`docker stats`|
|**Logs/stdout**|❌|`docker logs`|
|**Process list**|❌|`docker top`|
|**Filesystem changes**|❌|`docker diff`|
|**Events timeline**|❌|`docker events`|

---

### Real-World Scenarios

#### Scenario 1: Container Won't Start

bash

```bash
# Check exit code and error message
docker inspect myapp --format='{{.State.ExitCode}}'
docker inspect myapp --format='{{.State.Error}}'

# Check if restart policy is looping it
docker inspect myapp --format='{{.HostConfig.RestartPolicy}}'
```

#### Scenario 2: Can't Connect to Container

bash

```bash
# Check IP address
docker inspect myapp --format='{{.NetworkSettings.IPAddress}}'

# Check port bindings
docker inspect myapp --format='{{json .NetworkSettings.Ports}}'

# Check if it's on the right network
docker inspect myapp --format='{{json .NetworkSettings.Networks}}'
```

#### Scenario 3: Security Audit

bash

```bash
# Check if running as root
docker inspect myapp --format='{{.Config.User}}'

# Check capabilities
docker inspect myapp --format='{{json .HostConfig.CapAdd}}'
docker inspect myapp --format='{{json .HostConfig.CapDrop}}'

# Check if read-only
docker inspect myapp --format='{{.HostConfig.ReadonlyRootfs}}'
```

#### Scenario 4: Image Analysis

bash

```bash
# See what base image was used
docker inspect nginx:alpine --format='{{.Config.Image}}'

# See image creation command
docker inspect nginx:alpine --format='{{.Config.Cmd}}'

# See image size and layers
docker inspect nginx:alpine --format='{{.Size}}'
docker inspect nginx:alpine --format='{{json .RootFS.Layers}}'
```

---

### When NOT to Use `docker inspect`

Table

|Instead of...|Use This|Why|
|:--|:--|:--|
|`docker inspect` for logs|`docker logs myapp`|Logs are streaming data, not metadata|
|`docker inspect` for CPU/memory now|`docker stats myapp`|`inspect` shows limits, not usage|
|`docker inspect` for file changes|`docker diff myapp`|`diff` compares layers, `inspect` doesn't|
|`docker inspect` for running processes|`docker top myapp`|`top` shows live processes|
|`docker inspect` for build history|`docker history myimage`|History shows layer-by-layer build steps|

---

### Quick Decision Tree

plain

```plain
Need info about a container/image/volume/network?
    │
    ├── Is it about CONFIGURATION or STATE?
    │   ├── Env vars, commands, mounts, ports, IP, labels
    │   │   └── YES → docker inspect
    │   │
    │   ├── Exit code, health status, start time
    │   │   └── YES → docker inspect
    │   │
    │   └── Real-time CPU, memory, network I/O
    │       └── NO → docker stats
    │
    ├── Is it about LOGS or OUTPUT?
    │   └── NO → docker logs
    │
    ├── Is it about FILESYSTEM CHANGES?
    │   └── NO → docker diff
    │
    └── Is it about RUNNING PROCESSES?
        └── NO → docker top
```

---

### Summary

Table

| | |
|:--|:--|
|**`docker inspect`**|Static metadata — what IS this object, how is it configured, what is its current state|
|**`docker stats`**|Dynamic metrics — what is it DOING right now|
|**`docker logs`**|Output — what did it SAY|
|**`docker diff`**|Filesystem — what CHANGED|
|**`docker top`**|Processes — what is RUNNING|

---

---

## How to Read the Man Page

### Open the Man Page

bash

```bash
# Main docker inspect man page
man docker-inspect

# Or via docker help
docker inspect --help
```

### Man Page Structure

Table

|Section|What It Contains|
|:--|:--|
|**NAME**|Command name and one-line description|
|**SYNOPSIS**|Syntax: `docker inspect [OPTIONS] NAME\|ID [NAME\|ID...]`|
|**DESCRIPTION**|What the command does and how it works|
|**EXAMPLES**|Real-world usage examples|
|**OPTIONS**|Flags like `-f`, `-s`, `--type`|
|**SEE ALSO**|Related commands|

---

### Key Options Explained

Table

|Option|Short|Purpose|Example|
|:--|:--|:--|:--|
|`--format`|`-f`|Extract specific fields using Go templates|`docker inspect -f '{{.State.Pid}}' mycontainer`|
|`--size`|`-s`|Show container disk usage|`docker inspect -s mycontainer`|
|`--type`||Specify object type when names conflict|`docker inspect --type=image nginx`|

---

## How `--format` Works (The Most Important Part)

The output is JSON. `--format` uses **Go templates** to extract specific values.

### Basic Syntax

bash

```bash
# Get a single field
docker inspect web-staging --format='{{.State.Pid}}'
# → 1234

# Get nested fields with dots
docker inspect web-staging --format='{{.NetworkSettings.IPAddress}}'
# → 172.17.0.2

# Get a field that might be empty (safe access)
docker inspect web-staging --format='{{.Config.Hostname}}'
```

### Common Template Patterns

Table

|Pattern|Meaning|Example Output|
|:--|:--|:--|
|`{{.Field}}`|Direct field access|Container ID, PID, status|
|`{{.Parent.Field}}`|Nested field|`{{.NetworkSettings.IPAddress}}`|
|`{{range .List}}...{{end}}`|Loop over arrays|Iterate over ports, env vars|
|`{{index .Map "key"}}`|Access map by key|Get specific port binding|
|`{{json .}}`|Output as JSON|For piping to `jq`|

---

## Practical Examples

### Container Information

bash

```bash
# Process ID on host (for namespace inspection)
docker inspect web-staging --format='{{.State.Pid}}'

# Container status
docker inspect web-staging --format='{{.State.Status}}'
# → running, exited, paused, etc.

# Start time
docker inspect web-staging --format='{{.State.StartedAt}}'

# Exit code (if stopped)
docker inspect web-staging --format='{{.State.ExitCode}}'

# Is it running?
docker inspect web-staging --format='{{.State.Running}}'
```

### Network Information

bash

```bash
# IP address (default bridge)
docker inspect web-staging --format='{{.NetworkSettings.IPAddress}}'

# IP on a specific custom network
docker inspect web-staging --format='{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'

# All port bindings
docker inspect web-staging --format='{{range $p, $conf := .NetworkSettings.Ports}}{{$p}} -> {{(index $conf 0).HostIp}}:{{(index $conf 0).HostPort}} {{end}}'

# MAC address
docker inspect web-staging --format='{{.NetworkSettings.MacAddress}}'
```

### Configuration Information

bash

```bash
# Environment variables
docker inspect web-staging --format='{{range .Config.Env}}{{.}} {{end}}'

# Command that runs when container starts
docker inspect web-staging --format='{{.Config.Cmd}}'

# Entrypoint
docker inspect web-staging --format='{{.Config.Entrypoint}}'

# Image used
docker inspect web-staging --format='{{.Config.Image}}'

# Working directory
docker inspect web-staging --format='{{.Config.WorkingDir}}'

# User the container runs as
docker inspect web-staging --format='{{.Config.User}}'
```

### HostConfig (Runtime Settings)

bash

```bash
# Restart policy
docker inspect web-staging --format='{{.HostConfig.RestartPolicy.Name}}'

# Memory limit
docker inspect web-staging --format='{{.HostConfig.Memory}}'

# CPU limit
docker inspect web-staging --format='{{.HostConfig.CpuQuota}}'

# Capabilities
docker inspect web-staging --format='{{json .HostConfig.CapAdd}}'
docker inspect web-staging --format='{{json .HostConfig.CapDrop}}'

# Read-only rootfs?
docker inspect web-staging --format='{{.HostConfig.ReadonlyRootfs}}'

# Port bindings
docker inspect web-staging --format='{{json .HostConfig.PortBindings}}'
```

### Mounts and Volumes

bash

```bash
# All mounts
docker inspect web-staging --format='{{json .Mounts}}' | jq .

# Specific volume source/destination
docker inspect web-staging --format='{{range .Mounts}}{{.Source}} -> {{.Destination}} {{end}}'
```

---

## Multiple Objects at Once

bash

```bash
# Inspect multiple containers
docker inspect web-staging secure-app

# Inspect container AND image with same name
docker inspect --type=container nginx
docker inspect --type=image nginx
```

---

## Full JSON Output (For Exploration)

When you don't know the field path, dump everything and search:

bash

```bash
# Full JSON (pretty-printed)
docker inspect web-staging | jq .

# Save to file for exploration
docker inspect web-staging > /tmp/container.json
cat /tmp/container.json | jq 'keys'           # Top-level keys
cat /tmp/container.json | jq '.State | keys'  # State sub-keys
cat /tmp/container.json | jq '.Config | keys' # Config sub-keys
```

---

## Quick Reference: Most Useful `--format` Templates

bash

```bash
# One-liner status check
docker inspect web-staging --format='Name: {{.Name}} | Status: {{.State.Status}} | PID: {{.State.Pid}} | IP: {{.NetworkSettings.IPAddress}}'

# Health check info
docker inspect web-staging --format='{{.State.Health.Status}}'

# When did it start?
docker inspect web-staging --format='{{.State.StartedAt}}'

# How much memory is it using?
docker inspect web-staging --format='{{.State.MemoryStats.usage}}'
```

---

## How to Explore the Man Page Effectively

bash

```bash
# Open the man page
man docker-inspect

# Search within man page (press / then type):
/EXAMPLES        # Jump to examples section
/format          # Search for format flag
/NetworkSettings # Search for network fields

# Navigate:
q                # Quit man page
n                # Next search result
N                # Previous search result
Space            # Page down
b                # Page up
```

---

## Summary

Table

|You Want To...|Use This|
|:--|:--|
|See everything about a container|`docker inspect mycontainer`|
|Get just one value|`docker inspect -f '{{.Field}}' mycontainer`|
|Explore the JSON structure|`docker inspect mycontainer \| jq .`|
|Check network info|`docker inspect -f '{{.NetworkSettings.IPAddress}}' mycontainer`|
|Check resource limits|`docker inspect -f '{{.HostConfig.Memory}}' mycontainer`|
|Check security settings|`docker inspect -f '{{json .HostConfig.CapAdd}}' mycontainer`|

---



## [Q1] Do `docker inspect` structure diff based on on the storage driver?


The user is asking whether the structure of `docker inspect` output differs based on the storage driver (overlayfs vs overlay2 vs others). This is a good question about Docker internals.

The answer is: **Yes and No** - let me explain:

1. The **top-level structure** of `docker inspect` is mostly the same regardless of storage driver. The JSON schema for containers/images is standardized.
    
2. However, the **GraphDriver section** differs significantly between drivers:
    
    - `overlay2` exposes `Data` with `LowerDir`, `UpperDir`, `MergedDir`, `WorkDir`
        
    - `overlayfs` (containerd snapshotter) may return `null` or different structure
        
    - `zfs`, `btrfs`, `devicemapper` each have their own `Data` fields
        
3. The user already experienced this - they got `null` for `.GraphDriver` on their overlayfs system.
    

Let me provide a clear, structured answer.**Yes — the `GraphDriver` section of `docker inspect` output differs significantly based on your storage driver.** The rest of the output stays the same.

---

### What Stays the Same (All Drivers)

These top-level sections are **identical** regardless of driver:

Table

|Section|Example Fields|Driver-Independent?|
|:--|:--|:--|
|`Id`|Container ID|✅ Yes|
|`Created`|Timestamp|✅ Yes|
|`Path`|Entrypoint binary|✅ Yes|
|`Args`|Command arguments|✅ Yes|
|`State`|Status, Pid, ExitCode, Running|✅ Yes|
|`Config`|Env, Cmd, Entrypoint, Image, Labels|✅ Yes|
|`NetworkSettings`|IPAddress, Ports, MacAddress|✅ Yes|
|`HostConfig`|Memory, CpuQuota, CapAdd, RestartPolicy|✅ Yes|
|`Mounts`|Source, Destination, Type|✅ Yes|

---

### What Differs: The `GraphDriver` Section

This is where your storage driver shows its internals.

#### Overlay2 (Classic Docker)

bash

```bash
docker inspect mycontainer --format='{{json .GraphDriver}}' | jq .
```

JSON

```json
{
  "Data": {
    "LowerDir": "/var/lib/docker/overlay2/abc123/diff:/var/lib/docker/overlay2/def456/diff",
    "MergedDir": "/var/lib/docker/overlay2/abc123/merged",
    "UpperDir": "/var/lib/docker/overlay2/abc123/diff",
    "WorkDir": "/var/lib/docker/overlay2/abc123/work"
  },
  "Name": "overlay2"
}
```

Table

|Field|Meaning|
|:--|:--|
|`LowerDir`|Read-only image layers (colon-separated)|
|`MergedDir`|The unified view (what container sees)|
|`UpperDir`|Writable container layer|
|`WorkDir`|OverlayFS internal scratch space|

---

#### OverlayFS (Containerd Snapshotter — Your System)

bash

```bash
docker inspect web-staging --format='{{json .GraphDriver}}'
# → null
```

On your system, `GraphDriver` returns `null` because the layer management moved to **containerd's snapshotter**. The mount info lives in a different subsystem.

**Where the data actually is on your system:**

bash

```bash
# The mount itself (from your earlier output)
mount | grep overlay | grep web-staging

# Which shows:
# lowerdir=/var/lib/containerd/.../snapshots/407/fs:...:397/fs
# upperdir=/var/lib/containerd/.../snapshots/408/fs
# workdir=/var/lib/containerd/.../snapshots/408/work
```

So the layer info **exists**, but Docker's `inspect` doesn't expose it in `GraphDriver.Data` because containerd manages it separately.

---

#### ZFS Driver

JSON

```json
{
  "Data": {
    "MntDir": "/var/lib/docker/zfs/graph/abc123"
  },
  "Name": "zfs"
}
```

No `LowerDir`/`UpperDir` — ZFS uses **snapshots and clones**, not overlay stacking.

---

#### Btrfs Driver

JSON

```json
{
  "Data": {
    "Subvolumes": [
      "/var/lib/docker/btrfs/subvolumes/abc123",
      "/var/lib/docker/btrfs/subvolumes/def456"
    ]
  },
  "Name": "btrfs"
}
```

Btrfs uses **subvolumes** for layers.

---

#### Devicemapper (Legacy)

JSON

```json
{
  "Data": {
    "DeviceId": "123",
    "DeviceName": "docker-253:1-abc123",
    "DeviceSize": "10737418240"
  },
  "Name": "devicemapper"
}
```

Devicemapper uses **block devices** (thin provisioning), not filesystem layers.

---

### Summary Table

Table

|Driver|`GraphDriver.Name`|`GraphDriver.Data` Contains|Layer Mechanism|
|:--|:--|:--|:--|
|`overlay2`|`overlay2`|`LowerDir`, `MergedDir`, `UpperDir`, `WorkDir`|Stacked directories|
|`overlayfs`|`overlayfs` or `null`|Often `null` (containerd manages separately)|Containerd snapshotter|
|`zfs`|`zfs`|`MntDir`|ZFS snapshots/clones|
|`btrfs`|`btrfs`|`Subvolumes` array|Btrfs subvolumes|
|`devicemapper`|`devicemapper`|`DeviceId`, `DeviceName`, `DeviceSize`|Block thin provisioning|

---

### Why This Matters

Table

| Scenario                                          | Impact                                                                              |
| :------------------------------------------------ | :---------------------------------------------------------------------------------- |
| **Writing scripts that parse `GraphDriver.Data`** | Must handle `null` or different keys per driver                                     |
| **Debugging layer issues**                        | Need driver-specific commands (`ctr` for overlayfs, `zfs list` for ZFS)             |
| **Migrating between systems**                     | Layer paths change; backup/restore scripts break                                    |
| **Disk usage analysis**                           | `docker system df` works everywhere, but manual layer inspection is driver-specific |

---

### How to Write Driver-Agnostic Scripts

Instead of relying on `GraphDriver.Data`, use these portable alternatives:

bash

```bash
# Works on ALL drivers
docker diff mycontainer           # What changed
docker system df -v               # Disk usage
docker history myimage            # Image layers

# Container runtime info (always available)
docker inspect mycontainer --format='{{.State.Pid}}'
docker inspect mycontainer --format='{{.Config.Image}}'

# Mount info (works if you have mount access)
findmnt | grep $(docker inspect mycontainer --format='{{.Id}}' | cut -c1-12)
```

---

### Bottom Line

> **`docker inspect` is 95% identical across drivers. The only difference is `GraphDriver.Data`, which exposes the storage driver's internal layer implementation — and may be `null` when containerd manages layers separately (as on your system).**

---

---

# [2] `docker history`

## What It Does

> `docker history` shows the **layer-by-layer build history** of a Docker image. Each line represents one instruction from the Dockerfile and how much disk space it added.

---

## Basic Usage

bash

```bash
docker history nginx:alpine
```

**Typical output:**

plain

```plain
IMAGE          CREATED        CREATED BY                                      SIZE      COMMENT
abc123def456   2 weeks ago    /bin/sh -c #(nop)  CMD ["nginx" "-g" "daemon…   0B        
789xyz012345   2 weeks ago    /bin/sh -c #(nop)  STOPSIGNAL SIGQUIT          0B        
def789abc012   2 weeks ago    /bin/sh -c #(nop)  EXPOSE 80                   0B        
456def789abc   2 weeks ago    /bin/sh -c #(nop)  ENTRYPOINT ["/docker-entr…   0B        
123abc456def   2 weeks ago    /bin/sh -c #(nop) COPY file:abc in /etc/ng…   1.02kB    
xyz789abc456   2 weeks ago    /bin/sh -c set -x     && addgroup -g 101 -S…   16.2MB    
012xyz789abc   2 weeks ago    /bin/sh -c #(nop)  ENV PKG_RELEASE=1          0B        
789abc012xyz   2 weeks ago    /bin/sh -c #(nop)  ENV NGINX_VERSION=1.25.3   0B    
<missing>      2 weeks ago    /bin/sh -c #(nop)  CMD ["/bin/sh"]             0B        
<missing>      2 weeks ago    /bin/sh -c #(nop) ADD file:abc in /           7.73MB    
```

---

## What Each Column Means

Table

|Column|Meaning|
|:--|:--|
|`IMAGE`|Layer ID (or `<missing>` if layer was squashed/optimized)|
|`CREATED`|When this layer was built|
|`CREATED BY`|The Dockerfile instruction that created this layer|
|`SIZE`|How much this layer added to the image|
|`COMMENT`|Optional build comment|

---

## Key Insight: `SIZE` Column

Table

|Size|Meaning|
|:--|:--|
|`0B`|Metadata change only (ENV, CMD, ENTRYPOINT, EXPOSE) — no new files|
|`1.02kB`|Small file copied (config file)|
|`7.73MB`|Base OS layer (Alpine Linux files)|
|`16.2MB`|Package installation (nginx binaries + dependencies)|

**The sum of all non-zero sizes = total image size.**

---

## When to Use It

### 1. **Debugging Image Bloat**

Your image is unexpectedly large. Find which layer added the bulk.

bash

```bash
docker history myimage
# → Spot the 500MB layer from "RUN apt-get install"
```

**Fix:** Combine RUN commands, clean up in same layer:

dockerfile

```dockerfile
# BAD — layer 1 is huge, layer 2 doesn't shrink it
RUN apt-get update && apt-get install -y build-essential
RUN apt-get clean

# GOOD — all in one layer, clean up before commit
RUN apt-get update && apt-get install -y build-essential && apt-get clean && rm -rf /var/lib/apt/lists/*
```

---

### 2. **Understanding How an Image Was Built**

You inherit `FROM` an image you didn't build. See what it does.

bash

```bash
docker history node:18-alpine
# → See: base Alpine, then add Node, then set PATH, then CMD
```

---

### 3. **Verifying Build Cache Hits**

Did Docker use cache or rebuild?

bash

```bash
docker history myimage:latest
docker history myimage:previous
# → Compare CREATED timestamps and IMAGE IDs
```

If layers have different IDs, they were rebuilt.

---

### 4. **Finding Security Issues**

Spot suspicious layers:

bash

```bash
docker history someimage
# → "RUN curl http://shady-site.com | bash"  ← Red flag!
```

---

### 5. **Teaching / Documentation**

Show someone how a Dockerfile translates to layers.

dockerfile

```dockerfile
FROM alpine
RUN apk add nginx
COPY index.html /usr/share/nginx/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

bash

```bash
docker history myimage
# → Shows exactly 5 layers matching 5 instructions
```

---

## Common Flags

Table

| Flag         | Purpose                                            | Example                                                    |
| :----------- | :------------------------------------------------- | :--------------------------------------------------------- |
| `--no-trunc` | Don't truncate ==لا تقطع== the `CREATED BY` column | `docker history --no-trunc nginx`                          |
| `-q`         | Show only layer IDs                                | `docker history -q nginx`                                  |
| `--format`   | Custom output format                               | `docker history --format "{{.Size}} {{.CreatedBy}}" nginx` |

---

## When NOT to Use It

Table

| Instead of...                                  | Use This                       | Why                                                   |
| :--------------------------------------------- | :----------------------------- | :---------------------------------------------------- |
| `docker history` for running container changes | `docker diff`                  | `history` shows image layers, not runtime changes     |
| `docker history` for total image size          | `docker images`                | `images` shows the compressed size directly           |
| `docker history` for layer contents            | `docker inspect` + `dive` tool | `history` doesn't show _what files_ are in each layer |

---

## Pro Tool: `dive` (Better Than `docker history`)

bash

```bash
# Install dive
wget https://github.com/wagoodman/dive/releases/download/v0.12.0/dive_0.12.0_linux_amd64.deb
sudo dpkg -i dive_0.12.0_linux_amd64.deb

# Use it
dive nginx:alpine
```

**What `dive` adds:**

- Interactive exploration of each layer
- See exactly which files were added/modified/deleted per layer
- Efficiency score (how much wasted space)
- Filter by file type, size, etc.
    

---

## Bottom Line

> **`docker history` is your X-ray for *image layers*. Use it to understand bloat==فهم التضخم==, verify caching, audit security, and teach how Dockerfiles translate to disk usage.**

---
---

# [3] `docker diff`

## What It Does

> `docker diff` shows **what changed in a container's filesystem** compared to its original image. It reveals files that were **added (A)**, **modified (C)**, or **deleted (D)** during runtime.

---

## Basic Usage

bash

```bash
docker diff mycontainer
```

**Typical output:**

plain

```plain
A /tmp
A /tmp/test.txt
C /etc/nginx/nginx.conf
D /usr/share/nginx/html/index.html
```

Table

|Prefix|Meaning|
|:--|:--|
|`A`|**Added** — file/directory didn't exist in the image, was created at runtime|
|`C`|**Changed** — file existed in the image, was modified at runtime|
|`D`|**Deleted** — file existed in the image, was removed at runtime|

---

## When to Use It

### 1. **Debugging "It Works on My Machine"**

App behaves differently after running. Check what files changed:

bash

```bash
docker diff api
# → C /app/config.json
# Someone modified the config at runtime!
```

---

### 2. **Auditing Runtime Modifications**

Security check — did the container modify anything unexpected?

bash

```bash
docker diff secure-app
# → A /tmp/malicious.sh
# → C /etc/passwd
# Red flags! Container was compromised or misbehaving.
```

---

### 3. **Understanding Stateful vs. Stateless**

Before committing a container to a new image, see what changed:

bash

```bash
docker diff web-staging
# → A /var/log/nginx/access.log
# → A /var/run/nginx.pid
# These are runtime files — shouldn't be in the image
```

---

### 4. **Verifying `--read-only` Works**

Confirm a read-only container truly didn't modify anything:

bash

```bash
docker diff secure-app
# → (empty output)
# ✅ Nothing changed — read-only is working
```

Or if you forgot `--read-only`:

bash

```bash
docker diff insecure-app
# → A /var/cache/nginx/client_temp
# → C /var/log/nginx/access.log
# → These should be in tmpfs or volumes, not the container layer
```

---

### 5. **Troubleshooting Permission Issues**

App fails because it can't write? See where it tried:

bash

```bash
docker diff broken-app
# → A /var/www/html (but with wrong owner?)
# → Check: docker exec broken-app ls -la /var/www/html
```

---

## Practical Example

bash

```bash
# Start a container
docker run -d --name test-nginx nginx:alpine

# Check diff — should be empty (nothing changed yet)
docker diff test-nginx
# → (no output)

# Modify something inside
docker exec test-nginx sh -c "echo '# MODIFIED' >> /etc/nginx/nginx.conf"

# Check diff again
docker diff test-nginx
# → C /etc/nginx/nginx.conf
# → C /etc/nginx
# → C /etc

# Add a new file
docker exec test-nginx touch /tmp/newfile.txt

# Check diff
docker diff test-nginx
# → C /etc/nginx/nginx.conf
# → C /etc/nginx
# → C /etc
# → A /tmp
# → A /tmp/newfile.txt

# Delete something
docker exec test-nginx rm /usr/share/nginx/html/index.html

# Check diff
docker diff test-nginx
# → C /etc/nginx/nginx.conf
# → C /etc/nginx
# → C /etc
# → A /tmp
# → A /tmp/newfile.txt
# → D /usr/share/nginx/html/index.html
```

---

## Common Flags

Table

|Flag|Purpose|Example|
|:--|:--|:--|
|(none)|Default — shows A/C/D for all changes|`docker diff mycontainer`|

**Note:** `docker diff` has no flags. It's intentionally simple.

---

## When NOT to Use It

Table

| Instead of...                       | Use This             | Why                                                                  |
| :---------------------------------- | :------------------- | :------------------------------------------------------------------- |
| `docker diff` for image layers      | `docker history`     | `diff` shows runtime changes, `history` shows build layers           |
| `docker diff` for disk usage        | `docker system df`   | `diff` doesn't show sizes, just what changed                         |
| `docker diff` for file contents     | `docker exec cat`    | `diff` only shows that a file changed, not how                       |
| `docker diff` for deleted container | Nothing — impossible | `diff` only works on running or stopped containers, not removed ones |

---

## Limitations

Table

| Limitation                    | Explanation                                                                     |
| :---------------------------- | :------------------------------------------------------------------------------ |
| **Only filesystem changes**   | Doesn't show network, process, or memory changes                                |
| **No size information**       | Tells you _what_ changed, not _how much_                                        |
| **Container must exist**      | Can't diff a removed container                                                  |
| **No timestamp**              | Doesn't tell you _when_ the change happened                                     |
| **Directory changes cascade** | Modifying `/etc/nginx/nginx.conf` also marks `/etc/nginx` and `/etc` as changed |

### **Directory changes cascade**

#### What It Means

When you modify a file inside a directory, Docker marks **the file AND all its parent directories** as changed (`C`).

---

#### Example

bash

```bash
# Start fresh
docker run -d --name cascade nginx:alpine

# Modify ONE file deep in the tree
docker exec cascade sh -c "echo '# MOD' >> /etc/nginx/nginx.conf"

# Check diff
docker diff cascade
```

**Output:**

plain

```plain
C /etc/nginx/nginx.conf    ← The actual file changed
C /etc/nginx               ← Parent directory changed (metadata)
C /etc                     ← Grandparent directory changed (metadata)
```

**Three lines for ONE file change.**

---

#### Why This Happens

Linux filesystems store **metadata** on directories too:

Table

|Metadata|What It Is|
|:--|:--|
|`mtime`|Last modification time|
|`ctime`|Last change time (permissions, ownership)|
|Size|Directory entry count|

When you create/modify/delete a file inside a directory, the directory's **mtime** and **ctime** are updated. Docker sees this as a directory change and marks it `C`.

---

#### Visual

plain

```plain
Before:
/etc/
└── nginx/
    └── nginx.conf   (mtime: 10:00)

After modifying nginx.conf:
/etc/                ← mtime changed to 10:05 → C
└── nginx/           ← mtime changed to 10:05 → C
    └── nginx.conf   ← content changed → C
```

---

#### Is This a Problem?

Table

|Aspect|Impact|
|:--|:--|
|**Accuracy**|✅ Correct — directories DID change|
|**Noise**|⚠️ Can clutter output for deep paths|
|**Disk usage**|❌ None — it's just metadata, not duplicating files|

---

#### How to Read It

bash

```bash
docker diff cascade
```

plain

```plain
C /etc                    ← Ignore — just parent directory
C /etc/nginx              ← Ignore — just parent directory  
C /etc/nginx/nginx.conf   ← ✅ This is the ACTUAL changed file
```

**Focus on the deepest path** — that's where the real change happened. The parent directories are just bookkeeping.

---

#### Another Example: Adding a File

bash

```bash
docker exec cascade touch /tmp/a/b/c/new.txt

docker diff cascade
```

plain

```plain
A /tmp/a/b/c/new.txt    ← Actual new file
A /tmp/a/b/c             ← Parent created (if didn't exist)
A /tmp/a/b               ← Parent created
A /tmp/a                 ← Parent created
A /tmp                   ← Parent created
```

---

#### Bottom Line

> **When Docker marks a directory as `C`, it doesn't mean the directory's contents all changed — it means the directory's metadata (modification time) changed because something inside it was added, modified, or deleted. Always look for the deepest path to find the real change.**



---

## Comparison: `docker diff` vs. `docker history`

Table

| |`docker diff`|`docker history`|
|:--|:--|:--|
|**What it shows**|Runtime filesystem changes|Build-time image layers|
|**When to use**|Container is running/stopped|Image is built|
|**Output**|A/C/D prefixes|Layer IDs, sizes, commands|
|**Scope**|One container|One image|
|**Persistence**|Lost when container removed|Permanent part of image|

---

## Bottom Line

> **`docker diff` is your runtime filesystem audit tool. Use it to see what a container actually modified — essential for debugging, security, and verifying read-only policies.**


---
---

