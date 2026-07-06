# What to Read Next: A DevOps Roadmap Through OSTEP

You've finished the most important chapter for daily operations (Process API). Here's what to read next, ranked by **how often you'll use it in production**.

---

## 🟥 READ IMMEDIATELY: Chapter 6 — Mechanism: Direct Execution

**Why it matters:** This explains what happens when you type `sudo`, run a container, or see `Permission denied`.

**What you'll learn:**

- **User mode vs. Kernel mode** — Why your app can't directly touch hardware
    
- **System calls** — The trap mechanism behind every `strace` line you see
    
- **Timer interrupts** — How the kernel stops a runaway process to let others run
    
- **Context switches** — The mechanics of how `top` shows multiple processes "running" on one core
    

**DevOps payoff:**

- You'll understand why containers need **capabilities** (not full root)
    
- You'll understand **seccomp** (blocking syscalls) and why Docker uses it
    
- You'll understand why `strace` shows `trap` and `sigreturn`
    
- You'll understand why `kill -9` on a process in `D` state doesn't work (it's in kernel mode, not user mode)
    

> **Read this next.** It connects directly to everything you just learned about `fork()`/`exec()`.

---

## 🟧 READ NEXT: Part 2 — Concurrency (Chapters 25–26: Threads & Thread API)

**Why it matters:** Every modern application is multi-threaded. When a Java app hangs, a Python container OOMs, or a Node.js service deadlocks, this is the layer you're debugging.

**What you'll learn:**

- How threads share memory (same address space, different stacks)
    
- Thread creation (`pthread_create`) vs. process creation (`fork()`)
    
- Race conditions and why they happen
    

**DevOps payoff:**

- Understanding thread dumps from `jstack`, `py-spy`, or `gdb`
    
- Why a container with 50 threads uses 50MB+ just in stack space
    
- Why "my app is using 100% CPU on 1 core but has 32 threads" happens (scheduling, locks)
    
- Preparing you for Kubernetes CPU limits and thread pinning
    

> **Read Chapter 25 (Threads) and 26 (Thread API).** Skim the deep lock internals (Ch 27–32) unless you plan to write concurrent code.

---

## 🟨 HIGH PRIORITY: Part 3 — Persistence (Chapters starting around 33–37)

**Why it matters:** Storage is half your job. Volume mounts fill up, I/O latency kills databases, and `df -h` lies to you in containers.

**What you'll learn:**

- How file systems actually work (inodes, directories, data blocks)
    
- Disk I/O scheduling and why SSDs behave differently than HDDs
    
- RAID basics (if you manage bare metal or VMs)
    
- The `fsync()` syscall and why databases care about it
    

**DevOps payoff:**

- Why `rm -rf huge-directory` is slow (directory traversal, not data deletion)
    
- Why `du` and `df` disagree (open file handles, sparse files)
    
- Understanding Docker volume drivers, bind mounts, and overlayfs
    
- Debugging "disk full" when `df` says 50% used (inodes exhausted)
    
- Why database containers need `O_DIRECT` or specific filesystem mount options
    

> **Read the file system intro chapters.** Save deep RAID/distributed storage for later.

---

## 🟩 MEDIUM PRIORITY: Scheduling (Chapters 7–8)

**Why it matters:** CPU contention, `nice` values, load averages, and why your container is "throttled."

**What you'll learn:**

- How the kernel decides which process runs next
    
- Multi-Level Feedback Queue (MLFQ) — why interactive shells feel responsive
    
- Proportional share scheduling — the basis for cgroup `cpu.shares`
    

**DevOps payoff:**

- Understanding `load average` (1/5/15 min) — it's about the **run queue**, not just CPU %
    
- Why `nice +19` doesn't guarantee your backup job won't impact production
    
- How Kubernetes CPU requests/limits map to scheduler weights
    
- Why a process with 100 threads on a 4-core box fights itself
    

> **Read Chapter 7 (Scheduling Intro) and 8 (MLFQ).** Chapters 9–10 are academic; skip unless you're tuning HPC clusters.

---

## 🟦 MEDIUM PRIORITY: Memory (Chapters 12–15)

**Why it matters:** You already hit OOMs and segfaults. This explains the machinery behind them.

**What you'll learn:**

- Address spaces, segmentation, paging
    
- Virtual-to-physical address translation
    
- The TLB (Translation Lookaside Buffer) and why huge pages matter
    

**DevOps payoff:**

- Why `mmap` vs `malloc` matters for database performance
    
- Understanding transparent huge pages (THP) and why Redis/Oracle disable them
    
- Why container memory limits count RSS + cache + kernel structures
    
- Understanding swap behavior (swappiness, OOM killer vs. swapping)
    

> **Read Chapter 12 (Memory API) and 13 (Address Space).** Deep paging theory (Ch 18–24) is useful but less urgent.

---

## ⬜ LOWER PRIORITY (For Later)

Table

|Topic|Why It's Lower Priority|
|:--|:--|
|**Ch 16–24: Deep Paging/VMM**|Useful for database tuning, but you'll rarely touch this directly|
|**Ch 27–32: Locks, Semaphores, CVs**|Critical if you write C/go/rust. As an operator, you observe symptoms (deadlocks), but rarely fix them at the lock level|
|**Ch 10: Multiprocessor Scheduling**|Niche unless you're running HPC or latency-sensitive financial systems|
|**Ch 23: VMMs**|Interesting for virtualization, but you're using containers, not VMware|

---

## Your Optimal Reading Order

plain

```plain
WEEK 1-2:  Ch 6  (Direct Execution) ──────┐
                                           ├──► These two give you the "CPU layer"
WEEK 3-4:  Ch 7-8 (Scheduling) ────────────┘

WEEK 5-6:  Ch 25-26 (Threads) ─────────────┐
                                           ├──► These two give you the "Application layer"
WEEK 7-8:  Part 3 intro (File Systems) ────┘

ONGOING:   Ch 12-15 (Memory) as needed when debugging OOMs
```

---

## The Honest Truth

As a junior DevOps, **80% of your daily debugging** involves:

1. **Processes** (✅ you know this now)
    
2. **System calls / privileges** (Ch 6 — read next)
    
3. **Threads / concurrency** (Ch 25–26 — read after)
    
4. **Storage / I/O** (Part 3 — read next month)
    

The rest is valuable background that makes you a senior engineer over time. But those four areas are where you'll spend your first year of on-call rotations.

**Start Chapter 6 tomorrow.** It directly answers the question: _"What actually happens when I run `docker run` and why does it need root for some things but not others?"_