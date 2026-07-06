# **Docker Architecture — The Full Picture**

---

## 1. The Big Picture

plain

```plain
┌─────────────────────────────────────────────────────────────────────────────┐
│                           YOUR MACHINE                                      │
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │                    Docker Client (CLI)                               │   │
│  │  docker run, docker ps, docker inspect, docker build...              │   │
│  │  (talks to daemon via REST API over Unix socket /var/run/docker.sock)│   │
│  └────────────────────────────┬─────────────────────────────────────────┘   │
│                               │                                             │
│                               ▼                                             │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │                    Docker Daemon (dockerd)                             │ │
│  │  ┌─────────────────┐  ┌───────────────────┐  ┌─────────────────┐       │ │
│  │  │  Image Service  │  │  Container Service│  │  Network Service│       │ │
│  │  │  (pull, push,   │  │  (create, start,  │  │  (bridge, host, │       │ │
│  │  │   build, cache) │  │   stop, remove)   │  │   overlay, etc) │       │ │
│  │  └─────────────────┘  └───────────────────┘  └─────────────────┘       │ │
│  │                                                                        │ │
│  │  ┌────────────────────────────────────────────────────────────────────┐│ │
│  │  │              containerd (container runtime)                        ││ │
│  │  │  ┌─────────────────┐  ┌────────────────┐  ┌──────────────────────┐ ││ │
│  │  │  │  Image Store    │  │  Snapshotter   │  │  Task Service        │ ││ │
│  │  │  │  (image metadata│  │ (layer storage │  │ (container processes)│ ││ │
│  │  │  │   & manifests)  │  │   driver)      │  │                      │ ││ │
│  │  │  └─────────────────┘  └────────────────┘  └──────────────────────┘ ││ │
│  │  └────────────────────────────────────────────────────────────────────┘│ │
│  │                                                                        │ │
│  │  ┌────────────────────────────────────────────────────────────────┐    │ │
│  │  │              runc (OCI runtime)                                │    │ │
│  │  │  (creates namespaces, cgroups, mounts — the actual container)  │    │ │
│  │  └────────────────────────────────────────────────────────────────┘    │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │              Linux Kernel                                            │   │
│  │  ┌───────────┐  ┌─────────┐  ┌──────────┐  ┌────────────────────────┐│   │
│  │  │Namespaces │  │ Cgroups │  │ OverlayFS│  │ Network Stack          ││   │
│  │  │(isolation)│  │(limits) │  │(layers)  │  │(veth, bridge, iptables)││   │ 
│  │  └───────────┘  └─────────┘  └──────────┘  └────────────────────────┘│   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────┐        │
│  │              Hardware (CPU, RAM, Disk, NIC)                     │        │
│  └─────────────────────────────────────────────────────────────────┘        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Each Component Explained

### Docker Client (CLI)

Table

|Aspect|Details|
|:--|:--|
|**What**|The `docker` command you type in your terminal|
|**Job**|Parse your commands, validate arguments, send HTTP requests to dockerd|
|**Location**|`/usr/bin/docker`|
|**Talks to**|Docker daemon via `/var/run/docker.sock` (Unix socket) or TCP|

bash

```bash
# You type:
docker run -d nginx

# Client translates to:
POST /v1.45/containers/create
POST /v1.45/containers/<id>/start
```

---

### Docker Daemon (dockerd)

Table

|Aspect|Details|
|:--|:--|
|**What**|The background service that does all the work|
|**Job**|Manage images, containers, networks, volumes|
|**Location**|`/usr/bin/dockerd`|
|**Listens on**|`/var/run/docker.sock`|

**dockerd has three main subsystems:**

Table

|Subsystem|Manages|
|:--|:--|
|**Image Service**|Pulling, pushing, building, caching images|
|**Container Service**|Creating, starting, stopping, removing containers|
|**Network Service**|Bridge, host, overlay networks, port mappings|

**dockerd delegates the actual container execution to containerd.**

---

### containerd

Table

|Aspect|Details|
|:--|:--|
|**What**|Industry-standard container runtime (donated by Docker to CNCF)|
|**Job**|Manage container lifecycle, image storage, and snapshots|
|**Location**|`/usr/bin/containerd`|
|**Runs as**|System service|

**containerd has three key parts:**

Table

|Part|What It Does|
|:--|:--|
|**Image Store**|Stores image manifests, configs, layer references|
|**Snapshotter**|Manages filesystem layers (overlayfs, zfs, btrfs, etc.)|
|**Task Service**|Creates and manages running container processes|

**Why it exists:** Docker decoupled its runtime into containerd so other tools (Kubernetes, Podman, nerdctl) could use the same standard runtime.

---

### runc

Table

|Aspect|Details|
|:--|:--|
|**What**|Low-level OCI-compliant container runtime|
|**Job**|Actually creates the container process using Linux kernel features|
|**Location**|`/usr/bin/runc`|
|**Called by**|containerd|

**What runc does when starting a container:**

plain

```plain
1. Reads OCI runtime spec (config.json)
2. Creates Linux namespaces (PID, Network, Mount, UTS, IPC, User)
3. Sets up cgroups (CPU, memory limits)
4. Mounts the root filesystem (OverlayFS layers)
5. Sets up network interfaces (veth pair, bridge)
6. Executes the container's entrypoint process
```

**runc is the last mile — it talks directly to the Linux kernel.**

---

### Linux Kernel Features

Table

|Feature|What It Does|Docker Usage|
|:--|:--|:--|
|**Namespaces**|Isolate what a process can _see_|PID, Network, Mount, UTS, IPC, User|
|**Cgroups**|Limit what a process can _use_|CPU, memory, disk I/O, pids|
|**OverlayFS**|Stack filesystem layers efficiently|Image layers + writable container layer|
|**Network Stack**|Virtual interfaces, bridges, routing|veth pairs, docker0 bridge, iptables NAT|
|**Capabilities**|Fine-grained root privileges|CAP_NET_BIND_SERVICE, etc.|
|**Seccomp**|Filter allowed syscalls|Default Docker seccomp profile|

---

## 3. How a `docker run` Flows Through the Stack

plain

```plain
You type: docker run -d -p 8080:80 --name web nginx:alpine
           │
           ▼
┌───────────────────────┐
│   Docker Client       │
│  Parses flags,        │
│  validates image name │
└──────────┬────────────┘
           │
           ▼ HTTP POST
┌─────────────────────┐
│   Docker Daemon     │
│  (dockerd)          │
│  • Checks if image  │
│    exists locally   │
│  • If not, pulls    │
│    from registry    │
│  • Prepares config  │
│    (ports, env, etc)│
└──────────┬──────────┘
           │
           ▼ gRPC call
┌─────────────────────┐
│     containerd      │
│  • Resolves image   │
│    to layers        │
│  • Asks snapshotter │
│    to prepare fs    │
│  • Generates OCI    │
│    config.json      │
└──────────┬──────────┘
           │
           ▼ exec
┌─────────────────────┐
│       runc          │
│  • Creates namespaces│
│  • Sets up cgroups  │
│  • Mounts OverlayFS │
│  • Configures veth  │
│    network interface│
│  • execs nginx      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Linux Kernel      │
│  Process running in │
│  isolated container │
│  with its own:      │
│  • PID namespace    │
│  • Network namespace│
│  • Filesystem view  │
│  • Resource limits  │
└─────────────────────┘
```

---

## 4. Where Your System Fits In

Your Ubuntu machine uses the modern Docker architecture:

plain

```plain
┌─────────────────────────────────────────┐
│  Your Machine (Ubuntu)                  │
│                                         │
│  docker client ──► dockerd              │
│                      │                  │
│                      ▼                  │
│                  containerd             │
│                      │                  │
│                      ▼                  │
│              overlayfs snapshotter      │
│              (NOT classic overlay2)     │
│                      │                  │
│                      ▼                  │
│                  runc ──► kernel      │
│                                         │
│  Layers stored at:                      │
│  /var/lib/containerd/.../snapshots/     │
│  (not /var/lib/docker/overlay2/)        │
│                                         │
│  Container rootfs mounted at:           │
│  /var/lib/docker/rootfs/overlayfs/...   │
│                                         │
└─────────────────────────────────────────┘
```

**Key difference from older Docker:**

- Classic Docker: `dockerd` → `dockerd` managed layers directly in `/var/lib/docker/overlay2/`
    
- Modern Docker: `dockerd` → `containerd` → snapshotter manages layers in `/var/lib/containerd/.../snapshots/`
    

This is why `docker inspect` returns `null` for `GraphDriver.Data` — the snapshotter owns the layer info, not dockerd.

---

## 5. Why This Architecture Matters

Table

|Benefit|Explanation|
|:--|:--|
|**Standardization**|containerd and runc are OCI standards — any compliant tool works|
|**Pluggability**|Swap snapshotter (overlayfs → zfs) without changing Docker|
|**Kubernetes compatibility**|K8s talks directly to containerd via CRI, skipping dockerd|
|**Security**|runc is minimal and auditable; less attack surface|
|**Performance**|containerd is written in Go, optimized for high churn|

---

## 6. Interview Questions

**Junior:** What is the difference between Docker and containerd?

> Docker is the full platform (CLI, daemon, build system, networking). containerd is the core container runtime that manages image storage and container execution. Docker uses containerd under the hood.

**Mid-Level:** What does runc do?

> runc is the low-level OCI runtime that creates the actual container process. It sets up Linux namespaces, cgroups, mounts the root filesystem, and executes the container's command. containerd calls runc to start containers.

**Mid-Level:** Why did Docker split into dockerd + containerd + runc?

> Separation of concerns. dockerd handles the user-facing API and high-level orchestration. containerd manages images and container lifecycle. runc is the minimal, security-focused runtime that talks to the kernel. This lets Kubernetes and other tools use containerd directly without needing Docker.

**Senior:** A container is stuck in "Created" state but won't start. Where do you debug?

> Check dockerd logs (`journalctl -u docker`), then containerd logs (`journalctl -u containerd`), then runc logs (`/run/containerd/...`). The failure could be in image pull (dockerd), snapshot preparation (containerd), or namespace/cgroup setup (runc).

---

## 7. Visual: Classic vs. Modern Docker

### Classic Docker (pre-2016)

plain

```plain
docker client ──► dockerd
                    │
                    ├── image storage
                    ├── layer management (overlay2)
                    ├── container execution
                    └── networking
```

### Modern Docker (2020+)

plain

```plain
docker client ──► dockerd (API, build, compose)
                    │
                    ▼ gRPC
                containerd (images, snapshots, tasks)
                    │
                    ├── snapshotter (overlayfs/zfs/btrfs)
                    │
                    ▼ exec
                runc (namespaces, cgroups, mounts)
                    │
                    ▼
                Linux kernel
```

---

Does this full picture help? Want me to zoom into any specific component — like how containerd's snapshotter works, or how runc reads the OCI spec?