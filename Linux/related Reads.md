# The `/proc` Directory: The Kernel's Live Dashboard

`/proc` is not a real filesystem on disk. It's a **virtual filesystem** created by the kernel in memory. It exposes the kernel's internal data structures as files and directories you can read (and sometimes write).

> **Think of `/proc` as the kernel's "status report" that updates in real time.**

---

## The Two Types of `/proc` Content

Table

|Type|What It Is|Examples|
|:--|:--|:--|
|**Process directories**|One directory per running process, named by PID|`/proc/1234/`, `/proc/5678/`|
|**System-wide files**|Kernel configuration, hardware info, statistics|`/proc/cpuinfo`, `/proc/meminfo`|

---

## Part 1: Process Directories (`/proc/<PID>/`)

Every running process gets a directory. When the process dies, the directory disappears.

### The Most Important Files in `/proc/<PID>/`

Table

|File|What It Shows|DevOps Use|
|:--|:--|:--|
|**`cmdline`**|The exact command that started the process|"What is this process actually running?"|
|**`cwd`**|Symbolic link to current working directory|"Where is this process running from?"|
|**`environ`**|Environment variables|"What PATH, DATABASE_URL, etc. does it see?"|
|**`exe`**|Symbolic link to the executable binary|"Which binary file is this?"|
|**`fd/`**|Directory of open file descriptors|"What files, sockets, pipes is it holding?"|
|**`maps`**|Memory map (address space layout)|"Where is heap, stack, libraries loaded?"|
|**`status`**|Human-readable process status|"PID, PPID, UID, memory, threads, state"|
|**`stat`**|Machine-readable process status|For scripts: parse CPU time, start time|
|**`statm`**|Memory statistics in pages|RSS, shared, text, data sizes|
|**`task/`**|One subdirectory per thread|Inspect individual threads|
|**`limits`**|Resource limits (ulimit)|"What are the hard/soft limits?"|
|**`smaps`**|Detailed memory map with sizes|"Which mappings consume the most RAM?"|
|**`net/`**|Network sockets and connections|"What is this process connected to?"|
|**`mounts`**|Mount points visible to this process|"What filesystems can it see?" (containers)|
|**`ns/`**|Namespace links (for containers)|"Which namespaces is this process in?"|

---

### Deep Dive: `/proc/<PID>/status`

This is your go-to file for quick process inspection.

bash

```bash
cat /proc/1234/status
```

Example output with explanations:

plain

```plain
Name:   odoo-bin              # Process name (from argv[0])
Umask:  0022                  # File creation mask
State:  S (sleeping)          # Process state (R, S, D, Z, T)
Tgid:   1234                  # Thread group ID (same as PID for main thread)
Ngid:   0                     # NUMA group ID
Pid:    1234                  # This process's PID
PPid:   1                     # Parent PID (systemd = 1)
TracerPid: 0                  # PID of tracing process (0 = not traced)
Uid:    1000  1000  1000  1000  # Real, effective, saved set, filesystem UID
Gid:    1000  1000  1000  1000  # Same for group IDs
FDSize: 256                   # File descriptor table size
Groups: 4 24 27 30 46 1000    # Supplementary group IDs
NStgid: 1234  5               # PID in namespace hierarchy (container)
NSpid:  1234  5               # PID in namespace
NSpgid: 1234  5               # Process group ID in namespace
NSsid:  1234  5               # Session ID in namespace

VmPeak:  1048576 kB           # Peak virtual memory size (VIRT max)
VmSize:  1024000 kB           # Current virtual memory size (VIRT)
VmLck:   0 kB                 # Locked memory
VmPin:   0 kB                 # Pinned memory
VmHWM:   524288 kB            # Peak resident memory (RSS max)
VmRSS:   512000 kB            # Current resident memory (RSS)
RssAnon: 450000 kB            # Anonymous RSS (heap, stack)
RssFile: 62000 kB             # File-backed RSS (shared libs, mmap)
RssShmem: 0 kB                # Shared memory RSS
VmData:  400000 kB            # Data segment size (heap)
VmStk:   132 kB               # Stack size
VmExe:   4096 kB              # Text segment size (code)
VmLib:   45000 kB             # Shared library size
VmPTE:   2048 kB              # Page table entries size
VmSwap:  0 kB                # Swapped-out memory

Threads: 25                    # Number of threads
SigQ:   0/15565               # Signals queued / max allowed
SigPnd: 0000000000000000      # Pending signals for thread
ShdPnd: 0000000000000000      # Pending signals for process
SigBlk: 0000000000000000      # Blocked signals
SigIgn: 0000000000001000      # Ignored signals
SigCgt: 0000000180000000      # Caught signals

CapInh: 0000000000000000      # Inheritable capabilities
CapPrm: 0000000000003000      # Permitted capabilities
CapEff: 0000000000003000      # Effective capabilities
CapBnd: 000001ffffffffff      # Capability bounding set
CapAmb: 0000000000000000      # Ambient capabilities

NoNewPrivs: 1                  # No new privileges allowed
Seccomp: 2                    # Seccomp mode (0=disabled, 1=strict, 2=filter)

 voluntary_ctxt_switches: 15000   # Voluntary context switches
nonvoluntary_ctxt_switches: 500    # Forced context switches (preempted)
```

---

### Deep Dive: `/proc/<PID>/fd/`

Shows every open file, socket, pipe, and device.

bash

```bash
ls -la /proc/1234/fd/
```

Example output:

plain

```plain
lrwx------ 1 odoo odoo 64 Jun 16 10:00 0 -> /dev/null
lrwx------ 1 odoo odoo 64 Jun 16 10:00 1 -> /var/log/odoo/odoo.log
lrwx------ 1 odoo odoo 64 Jun 16 10:00 2 -> /var/log/odoo/odoo.log
lrwx------ 1 odoo odoo 64 Jun 16 10:00 3 -> socket:[12345678]
lrwx------ 1 odoo odoo 64 Jun 16 10:00 4 -> /opt/odoo/odoo/addons/web/static/src/js/web_client.js
lrwx------ 1 odoo odoo 64 Jun 16 10:00 5 -> pipe:[12345679]
lrwx------ 1 odoo odoo 64 Jun 16 10:00 6 -> /var/lib/odoo/sessions/session_abc123
lrwx------ 1 odoo odoo 64 Jun 16 10:00 7 -> socket:[12345680]
```

Table

|FD|Points To|What It Means|
|:--|:--|:--|
|`0`|`/dev/null`|stdin (closed/redirected)|
|`1`|`/var/log/odoo/odoo.log`|stdout (redirected to log)|
|`2`|`/var/log/odoo/odoo.log`|stderr (same as stdout)|
|`3`|`socket:[12345678]`|TCP/UDP socket (network connection)|
|`4`|file path|Open file (addon code)|
|`5`|`pipe:[12345679]`|Pipe (inter-process communication)|
|`6`|file path|Session storage file|
|`7`|`socket:[12345680]`|Another network socket|

> **To see what a socket connects to:**

bash

```bash
# FD 3 is socket:[12345678]
# Find the inode in /proc/net/tcp
grep 12345678 /proc/1234/net/tcp
# Shows: local IP:port, remote IP:port, connection state
```

---

### Deep Dive: `/proc/<PID>/maps`

Shows the complete memory layout — every mapping in the address space.

bash

```bash
cat /proc/1234/maps | head -20
```

Example output:

plain

```plain
55d3a4c8a000-55d3a4f8a000 r-xp 00000000 08:01 1310734    /usr/bin/python3.10
55d3a4f8a000-55d3a4f8b000 r--p 00300000 08:01 1310734    /usr/bin/python3.10
55d3a4f8b000-55d3a4f8c000 rw-p 00301000 08:01 1310734    /usr/bin/python3.10
55d3a4f8c000-55d3a4f8d000 rw-p 00000000 00:00 0          [heap]
7f8b2c000000-7f8b2c021000 rw-p 00000000 00:00 0 
7f8b2c021000-7f8b30000000 ---p 00000000 00:00 0 
7f8b34000000-7f8b34021000 rw-p 00000000 00:00 0 
7f8b34021000-7f8b38000000 ---p 00000000 00:00 0 
7f8b3a000000-7f8b3a800000 rw-p 00000000 00:00 0 
7f8b3a800000-7f8b3b000000 ---p 00000000 00:00 0 
7f8b3b7fd000-7f8b3b7fe000 ---p 00000000 00:00 0 
7f8b3b7fe000-7f8b3bffd000 rw-p 00000000 00:00 0          [stack:1235]
7f8b3bffd000-7f8b3bffe000 ---p 00000000 00:00 0 
7f8b3bffe000-7f8b3c7fd000 rw-p 00000000 00:00 0          [stack:1236]
7f8b3c7fd000-7f8b3c7fe000 ---p 00000000 00:00 0 
7f8b3c7fe000-7f8b3cffd000 rw-p 00000000 00:00 0          [stack:1237]
7f8b3cffd000-7f8b3cffe000 ---p 00000000 00:00 0 
7f8b3cffe000-7f8b3d7fd000 rw-p 00000000 00:00 0          [stack:1238]
7f8b3d7fd000-7f8b3d7fe000 ---p 00000000 00:00 0 
7f8b3d7fe000-7f8b3dffd000 rw-p 00000000 00:00 0          [stack:1239]
```

Table

|Column|Meaning|
|:--|:--|
|`55d3a4c8a000-55d3a4f8a000`|Virtual address range (start-end)|
|`r-xp`|Permissions: read, execute, private (copy-on-write)|
|`00000000`|File offset (0 for anonymous mappings)|
|`08:01`|Device major:minor (disk partition)|
|`1310734`|Inode number (0 for anonymous)|
|`/usr/bin/python3.10`|Backing file (or `[heap]`, `[stack]`, `[vdso]`)|

**Permission codes:**

- `r` = read, `w` = write, `x` = execute, `p` = private, `s` = shared
    

---

## Part 2: System-Wide `/proc` Files

Table

|File|What It Shows|DevOps Use|
|:--|:--|:--|
|**`/proc/cpuinfo`**|CPU model, cores, flags, MHz|Capacity planning, check for AES-NI, AVX|
|**`/proc/meminfo`**|Total RAM, free, buffers, cached, available|"Do I need more memory?"|
|**`/proc/loadavg`**|1, 5, 15-minute load averages|"Is the system overloaded?"|
|**`/proc/uptime`**|Seconds since boot, idle time|Calculate boot time, availability|
|**`/proc/version`**|Kernel version string|"Am I on a supported kernel?"|
|**`/proc/cmdline`**|Kernel boot parameters|"What was passed at boot?"|
|**`/proc/filesystems`**|Supported filesystem types|"Can I mount XFS?"|
|**`/proc/mounts`**|Currently mounted filesystems|"Where is /var mounted?"|
|**`/proc/partitions`**|Disk partitions and sizes|Storage inventory|
|**`/proc/diskstats`**|Disk I/O statistics|"Which disk is busy?"|
|**`/proc/net/`**|Network statistics and connections|The most used directory for network debugging|
|**`/proc/sys/`**|Kernel tunable parameters|`sysctl` writes here|

---

### Deep Dive: `/proc/meminfo`

bash

```bash
cat /proc/meminfo
```

plain

```plain
MemTotal:       16384000 kB      # Total physical RAM
MemFree:         2048000 kB      # Completely unused RAM
MemAvailable:    8192000 kB      # RAM available for new apps (includes cache)
Buffers:          512000 kB      # Filesystem buffer cache
Cached:          6144000 kB      # Page cache (file contents in RAM)
SwapCached:            0 kB      # Pages moved to swap and back
Active:          7168000 kB      # Recently used memory
Inactive:        4096000 kB      # Less recently used (candidate for swap)
Active(anon):    5120000 kB      # Active anonymous pages (heap, stack)
Inactive(anon):  2048000 kB      # Inactive anonymous pages
Active(file):    2048000 kB      # Active file-backed pages
Inactive(file):  2048000 kB      # Inactive file-backed pages
Unevictable:           0 kB      # Pages that can't be swapped (mlock)
Mlocked:               0 kB      # Pages locked with mlock()
SwapTotal:       8388608 kB      # Total swap space
SwapFree:        8388608 kB      # Free swap space
Dirty:              1024 kB      # Pages modified in RAM, not written to disk
Writeback:             0 kB      # Pages currently being written to disk
AnonPages:       6144000 kB      # Total anonymous pages (no file backing)
Mapped:          2048000 kB      # Memory-mapped files
Shmem:            512000 kB      # Shared memory (tmpfs, POSIX shm)
Slab:             768000 kB      # Kernel data structures cache
SReclaimable:     512000 kB      # Reclaimable slab (can be freed)
SUnreclaim:      256000 kB      # Unreclaimable slab (kernel internals)
KernelStack:       32768 kB      # Kernel stack usage
PageTables:       102400 kB      # Page table overhead
NFS_Unstable:          0 kB      # NFS pages sent but not committed
Bounce:                0 kB      # Bounce buffer (for DMA)
WritebackTmp:          0 kB      # Temporary writeback buffers
CommitLimit:    16576000 kB      # RAM + swap - overcommit reserve
Committed_AS:   10240000 kB      # Virtual memory currently committed
VmallocTotal:   34359738367 kB   # Total vmalloc space
VmallocUsed:        1024 kB      # Used vmalloc space
VmallocChunk:          0 kB      # Largest contiguous vmalloc chunk
Percpu:             8192 kB      # Per-CPU allocations
HardwareCorrupted:     0 kB      # Hardware-detected corrupted pages
AnonHugePages:     2048000 kB      # Transparent huge pages (anonymous)
ShmemHugePages:        0 kB      # Transparent huge pages (shared)
ShmemPmdMapped:        0 kB      # PMD-mapped shared memory
FileHugePages:         0 kB      # File-backed huge pages
FilePmdMapped:         0 kB      # PMD-mapped file pages
CmaTotal:              0 kB      # Contiguous memory allocator total
CmaFree:               0 kB      # Contiguous memory allocator free
HugePages_Total:       0         # Number of huge pages
HugePages_Free:        0         # Free huge pages
HugePages_Rsvd:        0         # Reserved huge pages
HugePages_Surp:        0         # Surplus huge pages
Hugepagesize:       2048 kB      # Size of each huge page
Hugetlb:               0 kB      # Total hugetlb memory
DirectMap4k:      512000 kB      # Directly mapped 4K pages
DirectMap2M:    16384000 kB      # Directly mapped 2M pages
DirectMap1G:           0 kB      # Directly mapped 1G pages
```

> **Key metric:** `MemAvailable` (not `MemFree`) tells you how much RAM is truly available for new applications. It includes reclaimable cache.

---

### Deep Dive: `/proc/net/` (Network Debugging Goldmine)

Table

|File|What It Shows|
|:--|:--|
|**`tcp`**|All TCP connections (local/remote IP:port, state, inode)|
|**`tcp6`**|IPv6 TCP connections|
|**`udp`**|UDP sockets|
|**`udp6`**|IPv6 UDP sockets|
|**`unix`**|Unix domain sockets|
|**`raw`**|Raw sockets|
|**`dev`**|Network interface statistics (packets, bytes, errors)|
|**`route`**|Kernel routing table|
|**`arp`**|ARP cache (IP to MAC mappings)|
|**`sockstat`**|Socket statistics summary|
|**`netstat`**|Network statistics (SNMP counters)|
|**`snmp`**|SNMP MIB statistics|
|**`wireless`**|Wireless interface statistics|
|**`softnet_stat`**|Per-CPU network processing stats|

**Example: Reading active TCP connections**

bash

```bash
cat /proc/net/tcp
```

plain

```plain
  sl  local_address rem_address   st tx_queue rx_queue tr tm->when retrnsmt   uid  timeout inode
   0: 00000000:1F90 00000000:0000 0A 00000000:00000000 00:00000000 00000000     0        0 12345678 1 0000000000000000 100 0 0 10 0
   1: 0A000102:1F90 0A000103:D431 01 00000000:00000000 00:00000000 00000000  1000        0 12345679 1 0000000000000000 20 4 30 10 -1
```

**Decoding:**

- `local_address`: `0A000102:1F90` = `10.0.1.2:8080` (hex IP, hex port)
    
- `rem_address`: `0A000103:D431` = `10.0.1.3:54321`
    
- `st`: `0A` = `LISTEN`, `01` = `ESTABLISHED` (see `/proc/net/tcp` states)
    
- `uid`: `1000` = owner user ID
    
- `inode`: `12345679` = socket inode (matches `/proc/<PID>/fd/`)
    

> **To convert hex IP to dotted decimal:**

bash

```bash
python3 -c "import socket, struct; print(socket.inet_ntoa(struct.pack('<I', 0x0A000102)))"
# Output: 10.0.1.2
```

---

### Deep Dive: `/proc/sys/` (Kernel Tuning)

This is where `sysctl` reads and writes. Every file is a kernel parameter.

bash

```bash
# Read a parameter
cat /proc/sys/net/ipv4/tcp_max_syn_backlog
# Output: 512

# Write a parameter (temporary, until reboot)
echo 65536 > /proc/sys/net/ipv4/tcp_max_syn_backlog

# Permanent: add to /etc/sysctl.conf
```

**Important subdirectories:**

Table

|Path|What It Controls|
|:--|:--|
|`/proc/sys/kernel/`|Process scheduling, sysrq, panic behavior|
|`/proc/sys/vm/`|Virtual memory (swappiness, overcommit, drop_caches)|
|`/proc/sys/net/`|Network stack (TCP, IP, bridge, firewall)|
|`/proc/sys/fs/`|Filesystem (file-max, inode-max, aio limits)|
|`/proc/sys/debug/`|Kernel debugging|

---

## Practical `/proc` Commands for DevOps

bash

```bash
# 1. Find process by name and inspect it
PID=$(pgrep -f "odoo-bin" | head -1)
cat /proc/$PID/status | grep -E "^(Pid|PPid|VmRSS|Threads|State)"

# 2. See what files a process has open
ls -la /proc/$PID/fd/ | head -20

# 3. See network connections of a process
cat /proc/$PID/net/tcp | head -10

# 4. See memory usage breakdown
cat /proc/$PID/status | grep -E "^(Vm|Rss)"

# 5. See detailed memory with sizes
cat /proc/$PID/smaps | grep -E "^(Size|Rss|Pss|Shared|Private)" | head -40

# 6. Check if process is in a container (namespaces)
ls -la /proc/$PID/ns/

# 7. See process resource limits
cat /proc/$PID/limits

# 8. See process environment (careful: may contain secrets)
cat /proc/$PID/environ | tr '\0' '\n' | grep -E "^(PATH|HOME|DATABASE|SECRET)" 

# 9. System memory health
cat /proc/meminfo | grep -E "^(MemTotal|MemFree|MemAvailable|Buffers|Cached|Swap)"

# 10. CPU info
cat /proc/cpuinfo | grep -E "^(processor|model name|cpu cores|flags)" | head -20

# 11. Load and uptime
cat /proc/loadavg
cat /proc/uptime

# 12. Disk I/O stats
cat /proc/diskstats | grep -E "^(   8| 253)"  # 8=SCSI/SATA, 253=device-mapper

# 13. Network interface stats
cat /proc/net/dev

# 14. Routing table
cat /proc/net/route

# 15. ARP cache
cat /proc/net/arp

# 16. Kernel version and boot params
cat /proc/version
cat /proc/cmdline

# 17. All processes summary (like ps but from /proc)
for pid in /proc/[0-9]*; do
    [ -f "$pid/status" ] || continue
    pidnum=$(basename "$pid")
    name=$(awk '/^Name:/ {print $2}' "$pid/status")
    rss=$(awk '/^VmRSS:/ {print $2}' "$pid/status")
    echo "$pidnum $name ${rss:-0}kB"
done | sort -k3 -rn | head -20
```

---

## `/proc` and Containers

In containers, `/proc` is **namespace-aware** but also **leaks host information**:

bash

```bash
# Inside a container
cat /proc/1/status        # Shows container's PID 1 (your app, not systemd)
cat /proc/self/status     # Shows namespace-relative info
cat /proc/sys/kernel/hostname  # Shows container hostname

# BUT: Some files show host info (security concern)
cat /proc/cpuinfo         # Shows ALL host CPUs
cat /proc/meminfo         # Shows ALL host RAM
cat /proc/1/net/tcp       # Shows host network connections (if not netns isolated)
```

> **In Kubernetes:** Use `securityContext` to restrict `/proc` access. `readOnlyRootFilesystem: true` helps. Some monitoring tools mount `/proc` from host to see all processes.

---

## Summary Table

Table

|`/proc` Path|What It Tells You|When You Need It|
|:--|:--|:--|
|`/proc/<PID>/status`|Process identity, memory, state|"Why is this process using so much RAM?"|
|`/proc/<PID>/fd/`|Open files and sockets|"What is this process connected to?"|
|`/proc/<PID>/maps`|Memory layout|Debugging segfaults, memory leaks|
|`/proc/<PID>/environ`|Environment variables|"What config is this process using?"|
|`/proc/<PID>/ns/`|Namespaces|"Is this in a container?"|
|`/proc/meminfo`|System memory|"Will the OOM killer strike?"|
|`/proc/loadavg`|System load|"Is the CPU overloaded?"|
|`/proc/net/tcp`|TCP connections|"Who is connected to what?"|
|`/proc/net/dev`|Interface stats|"Which NIC is saturated?"|
|`/proc/sys/`|Kernel parameters|Tuning performance, security|

---

## The One-Liner Summary

> **`/proc` is the kernel's live dashboard. Every process exposes its internals as files. The system exposes its configuration and statistics as files. There are no real disks involved — it's all kernel memory mapped to the filesystem. Master `/proc` and you can debug any running system without special tools.**