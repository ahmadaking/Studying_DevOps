

# Chapter 7: Debugging Containers

## 7.1 What This Chapter Covers

Table

| Lesson | Topic                                | What You'll Learn                                              |
| :----- | :----------------------------------- | :------------------------------------------------------------- |
| 1      | **Container Logs**                   | `docker logs`, log drivers, structured logging                 |
| 2      | **Executing Commands in Containers** | `docker exec`, `nsenter`, debugging live containers            |
| 3      | **Inspecting Container State**       | `docker inspect`, process inspection, filesystem inspection    |
| 4      | **Network Debugging**                | `docker network inspect`, connectivity testing, DNS resolution |
| 5      | **Resource and Performance**         | `docker stats`, `docker top`, CPU/memory/disk analysis         |
| 6      | **Tracing System Calls**             | `strace`, `dtrace`, `perf` — low-level debugging               |
| 7      | **Core Dumps and Crashes**           | Capturing and analyzing container crashes                      |
| 8      | **Docker Events**                    | `docker events`, real-time monitoring of Docker daemon         |
| 9      | **Troubleshooting Scenarios**        | Common failure patterns and resolution steps                   |

---

## 7.2 Why This Chapter Matters for Your Project

You've already **lived** many of these debugging situations:

Table

|Problem You Hit|Chapter 7 Tool/Topic|
|:--|:--|
|Flask container restarting|`docker logs`, `docker inspect` health status|
|`psycopg2` missing|`docker exec` to inspect installed packages|
|Nginx permission denied|`docker exec` + `docker logs` to trace startup|
|DNS resolution failure in build|`docker run` with network testing|
|Image size analysis|`docker history`, `docker inspect`|
|Container user verification|`docker exec whoami`, `docker inspect .Config.User`|

This chapter formalizes the **ad-hoc debugging** you already practiced.

---

## 7.3 Key Commands You'll Learn

bash

```bash
# Logs
docker logs container_name
docker logs --tail 100 --follow container_name

# Execute in running container
docker exec -it container_name /bin/sh
docker exec container_name ps aux          # if procps installed

# Inspect state
docker inspect container_name
docker inspect --format='{{.State.Status}}' container_name
docker inspect --format='{{.State.ExitCode}}' container_name

# Process inspection
docker top container_name
docker stats container_name

# Network debugging
docker network ls
docker network inspect network_name
docker exec container_name nslookup service_name

# Filesystem inspection
docker diff container_name          # What changed in container filesystem?
docker export container_name -o container.tar

# Events stream
docker events --filter container=container_name

# System-level (host)
sudo strace -p $(docker inspect --format='{{.State.Pid}}' container_name)
```

---

## 7.4 Connection to Your 7 Troubleshooting Challenges (Phase 4)

Your Phase 4 challenges map directly to Chapter 7:

Table

|Your Challenge|Chapter 7 Topic|
|:--|:--|
|Wrong DB password|`docker logs` for error messages, `docker inspect` for env vars|
|Wrong network|`docker network inspect`, `docker exec ping/nslookup`|
|Delete database container|`docker volume inspect` for persistence verification|
|Delete the volume|`docker volume ls`, backup/restore concepts|
|Change Flask port → 502|`docker logs nginx`, `docker exec curl` for proxy testing|
|Stop PostgreSQL|`docker events`, `docker logs` for cascading failure analysis|
|Fill disk with images|`docker system df`, `docker image prune`|

---

## 7.5 Suggested Study Approach

Since you've already debugged extensively, I recommend:

Table

|Step|Action|Time|
|:--|:--|:--|
|1|Skim the chapter for new commands you haven't used|30 min|
|2|Practice `docker events` and `docker diff` — these are less commonly known|20 min|
|3|Try `strace` on a running container process|30 min|
|4|Review your Phase 4 troubleshooting notes — map each to a Chapter 7 tool|20 min|

---

## 7.6 Quick Preview: `docker events`

A tool you likely haven't used yet:

bash

```bash
# Terminal 1: Watch all Docker events
docker events --filter type=container

# Terminal 2: Start/stop containers
docker compose up -d
docker compose stop flask
docker compose start flask

# Terminal 1 shows:
# 2026-07-19T00:00:00.000000000+00:00 container create ...
# 2026-07-19T00:00:01.000000000+00:00 container start ...
# 2026-07-19T00:00:10.000000000+00:00 container stop ...
# 2026-07-19T00:00:15.000000000+00:00 container start ...
```

This is powerful for **real-time monitoring** and **audit trails**.

---

## 7.7 What Comes After Chapter 7

Table

|Chapter|Topic|Your Project Connection|
|:--|:--|:--|
|8|Docker Networking|Your `frontend`/`backend` networks|
|9|Docker Storage|Your `postgres_data` volume|
|10|Docker Compose|Your full `compose.yaml` stack|
|11|Docker Swarm|Orchestration (beyond your current scope)|
|12|Kubernetes|Container orchestration at scale|

---


# 📘 Chapter 7 — Lesson 1: Container Logs

---

## 7.1 Lesson Overview

**Topic:** Container Logs — `docker logs`, log drivers, structured logging

**What You'll Learn:**

- How Docker captures stdout/stderr from containers
    
- How to read, follow, and filter logs
    
- How log drivers work and why they matter in production
    
- How to configure log rotation
    
- The bridge from Docker logs to Kubernetes observability
    

---

## 7.1.2 Three-Level Summary

#### ⏱️ 30 Seconds

> Container logs are the **stdout/stderr streams** captured by Docker from your running application. They are the first place you look when a container crashes, misbehaves, or returns errors.

#### ⏱️ 5 Minutes

> Docker captures everything a container writes to **standard output (stdout)** and **standard error (stderr)**. By default, these are stored in a JSON file on the host (`/var/lib/docker/containers/<id>/<id>-json.log`). You access them via `docker logs`. In production, you configure a **log driver** (like `json-file`, `journald`, `fluentd`, or `awslogs`) to ship logs to a centralized system. Logs are ephemeral by default — if the container is removed, the logs go with it unless you use persistent drivers or sidecars.

#### ⏱️ 30 Minutes (Full Deep Dive)

##### What Problem It Solves

When a container crashes or behaves unexpectedly, you can't SSH into it like a VM. You need a way to see what the application was thinking. Container logs provide that window.

##### Why It Exists

Docker's philosophy is: **containers are cattle, not pets** ==الحاويات هي ماشية، وليست حيوانات أليفة==. You don't log into them; you observe them from the outside. Logs are the primary observability signal.

##### How It Works Internally

1. **Your app writes to stdout/stderr** (File descriptors 1 and 2).
2. **Docker's container runtime** intercepts these streams.
3. **The log driver** decides where they go:
    - `json-file` (default): Writes to a JSON file on disk. Rotatable but host-local.
    - `journald`: Sends to systemd journal.
    - `syslog`: Classic Unix logging - Sends to a syslog server..
    - **`fluentd`**, **`gelf`**, **`awslogs`**, **`splunk`**, **`gcplogs`**, **`logentries`**, **`etwlogs`**: Other integrations : Ships to external aggregators.
    - `none`: Disables logging entirely.
4. **Log rotation** prevents disk exhaustion (`max-size`, `max-file`).
5. You retrieve logs with `docker logs` — but **only if the driver supports it** (`json-file` and `journald` do; most others don't).
    

##### Where It Appears in Production

- **CrashLoopBackOff debugging**: `kubectl logs` (same concept, different CLI).
- **Centralized observability**: ELK stack, Datadog, Splunk, CloudWatch.
- **Audit trails**: Who did what, when.
- **Alerting**: Log-based alerts for ERROR patterns.
    

---

## 7.1.3 Analogy Engine

> **Container logs are like a plane's black box.**
> 
> The plane (container) flies autonomously. If it crashes, you don't ask the plane — you recover the black box (logs) to understand what happened. Different airlines (log drivers) store black box data differently: some keep it locally, some transmit to ground control in real-time.

---

## 7.1.4 Three-Level Explanation

#### 🟢 Beginner

`docker logs` shows you what the application printed. If your Flask app crashes with `ModuleNotFoundError`, you'll see it in `docker logs`. Use `--follow` to watch live, `--tail` to see the end.

#### 🟡 Intermediate

Logs are handled by a **log driver**. The default `json-file` driver stores logs as JSON on the host filesystem. This means:

- Logs consume host disk space.
- If the host dies, logs are lost.
- You can configure log rotation with `--log-opt max-size=10m --log-opt max-file=3`.
- For production, switch to `fluentd` or `journald` to centralize.
    

#### 🔴 Production

In production, *never* rely on `docker logs` as your primary observability tool. Why?

- **Ephemeral**: Containers restart; local logs vanish.
- **Scale**: You can't `docker logs` across 500 nodes.
- **Performance**: High-volume logging to `json-file` can cause disk I/O pressure.
    

**Production pattern**: Use a **log driver** that ships to a centralized system, or run a **logging sidecar** (e.g., Fluent Bit) that reads the container's log file and forwards it. 
Configure log rotation aggressively. 
Treat stdout/stderr as the **only** log stream your app should write to (12-factor app methodology).

---

## 7.1.5 Log Rotation — Explained in Depth

#### What Is Actually Happening?

Imagine you have a notebook where you write down everything that happens in your house — every light switch, every door opening, every sound. If you never buy a new notebook, that one notebook grows until it's the size of a car. Then your house has no room left.

**That's what `json-file` does by default.** It keeps one file that grows forever.

#### How Rotation Works

When you set:

bash

```bash
--log-opt max-size=10m \
--log-opt max-file=3
```

Here's the lifecycle:

Table

|Stage|What Happens|
|:--|:--|
|**Fresh start**|Docker creates `container-id-json.log`|
|**File hits 10MB**|Docker closes the current file, renames it to `container-id-json.log.1`, and starts a new `container-id-json.log`|
|**File hits 10MB again**|`container-id-json.log.1` → `container-id-json.log.2`, current → `.1`, new file created|
|**File hits 10MB a 3rd time**|`container-id-json.log.2` → `container-id-json.log.3`, `.1` → `.2`, current → `.1`, new file created|
|**File hits 10MB a 4th time**|`container-id-json.log.3` gets **deleted**, `.2` → `.3`, `.1` → `.2`, current → `.1`, new file created|

**Result:** You always have at most 3 files, each at most 10MB = **30MB max** per container.

#### Why This Matters in Production

A real story: A company had a Python app that printed a debug line on every request. At 10,000 requests/second, that's 10,000 lines per second. Without rotation, the log file hit **800GB in 3 days** and crashed the server because the disk was full. The container kept running — but the host couldn't write anything else.

**Rule:** If you use `json-file` in production, you _must_ set `max-size` and `max-file`. No exceptions.

#### Setting It Globally

You don't have to add these flags to every `docker run`. You can set defaults for the entire Docker daemon in `/etc/docker/daemon.json`:

JSON

```json
{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3",
    "labels": "production_status",
    "env": "OS_VERSION"
  }
}
```

Then restart Docker:

bash

```bash
sudo systemctl restart docker
```

Now **every container** on this host gets log rotation automatically.

---

## 7.1.6 The Syslog Driver — Explained in Depth

#### What Is Syslog?

**Syslog** is a standard protocol that Unix/Linux systems have used for decades to send log messages over the network. Think of it as a **postal service for logs**.

Your container writes a log line → Docker's syslog driver puts it in an envelope → sends it to a **syslog server** (like rsyslog, syslog-ng, or a cloud service) → that server stores or forwards it.

#### Why Use Syslog Instead of `json-file`?

Table

|`json-file`|`syslog`|
|:--|:--|
|Logs stay on the Docker host|Logs leave the host immediately|
|You use `docker logs` to read them|You can't use `docker logs` anymore|
|If the host dies, logs are gone|Logs are safe on the syslog server|
|You manage disk space|The syslog server manages storage|
|Good for 1-2 hosts|Good for 10, 100, 1000 hosts|

**The book's point:** When you have many Docker hosts, you don't want to SSH into each one to run `docker logs`. You want all logs in one place. Syslog is the simplest way to do that.

#### TCP vs UDP — The Critical Choice

This is one of the most important details in the book. Let me break it down:

##### UDP (User Datagram Protocol)

- **How it works:** Throws the log message over the network like a paper airplane. No confirmation. No waiting.
- **Pros:** Fast. Never blocks your container. If the syslog server is down, your container doesn't care — it keeps running.
- **Cons:** Some log messages might get lost. If the network is congested, logs disappear.
- **Book's recommendation:** Use UDP for reliability _of your application_. Your app stays up even if logging breaks.
    

##### TCP (Transmission Control Protocol)

- **How it works:** Knocks on the door, waits for the syslog server to answer, shakes hands, delivers the message, waits for confirmation.
- **Pros:** Every log message is guaranteed to arrive. Ordered. Reliable.
- **Cons:** If the syslog server is down or slow, your container **waits**. And waits. And waits. This can freeze your container at startup or during runtime.
- **Book's warning:** TCP sounds better, but in practice it creates outages.
    

**The book explicitly recommends UDP** because a logging problem should never take down your application.

#### TLS Encryption

The syslog driver supports TLS. This means logs are encrypted in transit between Docker and the syslog server. Important if logs contain sensitive data (passwords, tokens, user data).

bash

```bash
docker run --log-driver syslog \
  --log-opt syslog-address=tcp+tls://logs.example.com:6514 \
  ...
```

#### Tagging and Format

Syslog messages have a standard format called **RFC 5424**. You can configure Docker to use this format so your syslog server understands the metadata (timestamp, severity, container name, etc.).

bash

```bash
--log-opt syslog-format=rfc5424
```

---

## 7.1.7 The One-Driver Limit — Explained in Depth

#### The Rule

**One container. One log driver. Period.**

You cannot do this:

bash

```bash
# THIS DOES NOT WORK
docker run --log-driver json-file \
           --log-driver syslog \
           ...
```

Docker will reject this. You must choose.

#### The Tradeoff Visualized

plain

```plain
Option A: json-file
┌─────────────────┐
│   Container     │
│   stdout/stderr │
└────────┬────────┘
         │
    ┌────▼────┐
    │ json-file│  ← You can run `docker logs` here
    │  (disk)  │
    └────┬─────┘
         │
    ┌────▼────┐
    │  local   │
    │  JSON    │
    │  files   │
    └─────────┘

Option B: syslog
┌─────────────────┐
│   Container     │
│   stdout/stderr │
└────────┬────────┘
         │
    ┌────▼────┐
    │  syslog  │  ← No `docker logs` possible
    │ (network)│
    └────┬─────┘
         │
    ┌────▼────────────┐
    │  Remote syslog  │
    │    server       │
    │  (centralized)  │
    └─────────────────┘
```

#### Why Does This Limit Exist?

Docker's logging architecture is designed around a single pipeline. The container runtime opens one logging pipe and sends everything to one destination. Supporting multiple drivers would require duplicating every log line, handling backpressure differently for each, and managing multiple failure modes.

**The book's practical advice:** If you need both local `docker logs` AND centralized collection, you have two workarounds:

1. **Use `json-file` + a log shipper sidecar**  
    A second container reads the JSON log file and forwards it. But this is complex.
2. **Use `json-file` and collect at the host level**  
    A daemon like Fluent Bit or Filebeat runs on the Docker host, reads the JSON files, and forwards them. *This is the most common production pattern.*
    

---

## 7.1.8 Blocking vs Non-Blocking — Explained in Depth

### The Problem

Your application writes to stdout. Docker intercepts it. The log driver delivers it.

Here's the chain:

plain

```plain
Your App → stdout → Docker runtime → Log Driver → Disk or Network
```

**By default, every step is synchronous (blocking).**

This means: 
	- if the log driver is slow, your app waits. 
	- If the disk is saturated, your app waits. 
	- If the syslog server is down (TCP), your app waits.

**Your application is frozen because of logging.**

#### Real-World Example

Imagine a Go web server handling 10,000 requests/second. Each request prints one log line. Suddenly, the syslog server (TCP) goes down. The Go server tries to write the next log line, blocks, stops processing requests. **Your app is down because of logging.**

#### The Solution: Non-Blocking Mode

bash

```bash
docker run --log-driver json-file \
  --log-opt mode=non-blocking \
  --log-opt max-buffer-size=4m \
  ...
```

Here's what changes:

Table

|Blocking Mode (Default)|Non-Blocking Mode|
|:--|:--|
|App waits for log delivery|App writes to a memory buffer and continues immediately|
|Backpressure protects you|Backpressure is ignored|
|Slow logging slows your app|App runs full speed|
|No logs are lost (unless disk full)|If buffer fills up, **new logs are dropped**|

#### The Memory Buffer

plain

```plain
┌─────────────────┐
│   Application   │
│  (full speed)   │
└────────┬────────┘
         │
    ┌────▼─────────────────────────┐
    │   Memory Buffer (e.g. 4MB)   │
    │  ┌────┐┌────┐┌────┐┌────┐  │
    │  │log1││log2││log3││ ...│  │
    │  └────┘└────┘└────┘└────┘  │
    └────┬─────────────────────────┘
         │
    ┌────▼────┐
    │ Log     │
    │ Driver  │  ← Works at its own pace
    │ (disk/  │
    │ network)│
    └─────────┘
```

- The app dumps logs into the buffer instantly.
- The log driver pulls from the buffer at its own speed.
- If the buffer hits `max-buffer-size`, **new incoming logs are discarded**.
- The old logs in the buffer keep trying to drain.
    

#### When to Use Which?

Table

|Scenario|Recommendation|
|:--|:--|
|Small app, local development|Blocking (default) — simple, no lost logs|
|High-throughput production app|Non-blocking — app performance is priority|
|Critical financial logs|Blocking — you cannot afford to lose a single log|
|Syslog over TCP|Consider non-blocking to prevent syslog outages from freezing apps|

---

## 7.1.9 Summary Table: All Log Drivers Mentioned in the Book

Table

|Driver|Supports `docker logs`?|Best For|Book's Coverage|
|:--|:--|:--|:--|
|`json-file`|✅ Yes|Default, local debugging, development|**Deep**|
|`syslog`|❌ No|Centralized logging at scale|**Moderate**|
|`journald`|✅ Yes|systemd-based Linux distros (RHEL, Ubuntu 16+)|Mentioned|
|`fluentd`|❌ No|Structured logging pipelines|Listed only|
|`gelf`|❌ No|Graylog integration|Listed only|
|`awslogs`|❌ No|AWS CloudWatch|Listed only|
|`splunk`|❌ No|Splunk Enterprise|Listed only|
|`gcplogs`|❌ No|Google Cloud Logging|Listed only|
|`logentries`|❌ No|Rapid7 Logentries|Listed only|
|`etwlogs`|❌ No|Windows Event Tracing|Listed only|
|`none`|❌ No|Disabling logs entirely|Mentioned|

---

## 7.1.10 The Book's Core Message About Logging

The authors want you to remember three things:

1. **Logs fill disks.** Always configure rotation if using `json-file`.
2. **One driver per container.** Choose wisely. If you need both local and centralized, use `json-file` and collect at the host level.
3. **Logging can break your app.** TCP syslog and blocking mode can freeze containers. UDP and non-blocking mode protect application availability.
    


---
## 7.1.11 Hands-On Lab: Container Logs Mastery

_Estimated time: 30–40 minutes_

### Setup

bash

```bash
# Terminal 1: Run a container that generates logs
docker run --name log-generator -d alpine sh -c 'while true; do echo "$(date) - INFO: System operational"; echo "$(date) - ERROR: Simulated glitch" >&2; sleep 2; done'

# Terminal 2: Follow the logs live
docker logs --follow --tail 10 log-generator

# Terminal 3: Try these commands
docker logs --tail 5 log-generator          # Last 5 lines
docker logs --since 1m log-generator        # Last 1 minute only
docker logs --timestamps log-generator      # With Docker timestamps
```

#### Log Driver Inspection

bash

```bash
# What driver is this container using?
docker inspect --format='{{.HostConfig.LogConfig.Type}}' log-generator

# Where is the log file on disk?
docker inspect --format='{{.LogPath}}' log-generator

# Peek at the raw JSON (careful with large files)
sudo tail -n 5 $(docker inspect --format='{{.LogPath}}' log-generator)
```

#### Log Rotation Exercise

bash

```bash
# Stop and remove the test container
docker stop log-generator && docker rm log-generator

# Run with log rotation configured
docker run --name log-rotator -d \
  --log-driver json-file \
  --log-opt max-size=1k \
  --log-opt max-file=3 \
  alpine sh -c 'while true; do seq 1 100; sleep 1; done'

# Wait 30 seconds, then check
ls -lah $(docker inspect --format='{{.LogPath}}' log-rotator | xargs dirname)
# You should see rotated log files
```

#### Structured Logging Lab

bash

```bash
# Run an app that outputs JSON logs (structured)
docker run --name structured-logger -d \
  alpine sh -c 'while true; do echo "{\"timestamp\":\"$(date -Iseconds)\",\"level\":\"INFO\",\"msg\":\"heartbeat\"}"; sleep 3; done'

# Parse with jq (install jq first if needed)
docker logs structured-logger | jq .
```

**Your job as DevOps:**

1. Tell developers: **"Log to stdout in JSON format."**
2. Configure Docker daemon with a log driver that ships to your aggregator.
3. Set log rotation so the host doesn't die.
    

#### Cleanup

bash

```bash
docker stop log-generator log-rotator structured-logger 2>/dev/null
docker rm log-generator log-rotator structured-logger 2>/dev/null
```

---

## 7.1.12 Troubleshooting Scenario

**Scenario**: You run `docker logs my-app` and see **nothing**. The container is running, but there are no logs.

**Debug walkthrough**:

1. **Is the app actually writing to stdout/stderr?**
    
    bash
    
    ```bash
    docker exec my-app ps aux          # See the process
    docker exec my-app cat /var/log/app.log  # Maybe it logs to a file inside?
    ```
    
    _Fix_: Update the app to log to stdout, or use a symlink/stdout redirect in the Dockerfile.
    
2. **Is the log driver set to `none`?**
    
    bash
    
    ```bash
    docker inspect --format='{{.HostConfig.LogConfig.Type}}' my-app
    ```
    
    _Fix_: Recreate the container with `--log-driver json-file` or your preferred driver.
    
3. **Did the container just start?**
    
    bash
    
    ```bash
    docker logs --since 10m my-app

    ```

    ```
    ❯ docker logs --help
    Usage:  docker logs [OPTIONS] CONTAINER

Fetch the logs of a container

Aliases:
  docker container logs, docker logs

Options:
      --details        Show extra details provided to logs
  -f, --follow         Follow log output
      --since string   Show logs since timestamp (e.g. "2013-01-02T13:23:37Z") or relative (e.g. "42m" for 42 minutes)
  -n, --tail string    Number of lines to show from the end of the logs (default "all")
  -t, --timestamps     Show timestamps
      --until string   Show logs before a timestamp (e.g. "2013-01-02T13:23:37Z") or relative (e.g. "42m" for 42 minutes)

    ```
    
4. **Disk full?**
    
    bash
    
    ```bash
    docker system df
    df -h /var/lib/docker
    ```
    
    _Fix_: Rotate logs, prune images, or increase disk.
    

---

## 7.1.13 Interview Questions

#### 🟢 Junior

- **Q**: What's the difference between `docker logs` and `docker exec`?
    
    - **A**: `docker logs` reads stdout/stderr history. `docker exec` runs a new command inside the container.
        
- **Q**: How do you follow logs in real-time?
    
    - **A**: `docker logs --follow <container>` (or `-f`).
        

#### 🟡 Mid-Level

- **Q**: Where does Docker store logs by default, and what format?
    - **A**: `/var/lib/docker/containers/<container-id>/<container-id>-json.log` in JSON format.
        
- **Q**: How do you prevent logs from filling up the disk?
    - **A**: Configure log rotation with `--log-opt max-size` and `--log-opt max-file`, or use an external log driver.
        

#### 🔴 Senior

- **Q**: Your production cluster has 500 nodes. A user reports an intermittent error ==خطأ متقطع==. How do you find the relevant logs?
    - **A**: `docker logs` is impractical at scale. I would ensure all nodes use a centralized log driver (e.g., Fluentd → Elasticsearch, or cloud-native like CloudWatch Logs). Then I query the aggregator by timestamp, container name, and trace ID.
        
- **Q**: An app logs to `/var/log/app.log` inside the container. What's the best way to make this visible via `docker logs`?
    - **A**: Create a symlink from `/var/log/app.log` to `/dev/stdout` in the Dockerfile, or configure the app to log to stdout directly. 
      Alternatively, run a sidecar that tails the file and outputs to stdout.
        

---

### 7.1.13 Flashcards (Anki-Style)

Table

|Q|A|
|:--|:--|
|What Docker command reads container stdout/stderr?|`docker logs <container>`|
|What flag follows logs in real-time?|`--follow` or `-f`|
|What is the default Docker log driver?|`json-file`|
|Where are `json-file` logs stored on the host?|`/var/lib/docker/containers/<id>/<id>-json.log`|
|What log driver ships logs to systemd journal?|`journald`|
|How do you limit log file size?|`--log-opt max-size=10m`|
|What happens to logs when a container is removed?|They are deleted (unless using a persistent external driver)|
|Why shouldn't production rely on `docker logs`?|Containers are ephemeral; logs should be centralized|

---

## 7.1.14 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`docker logs`|Local debugging only — not a production observability strategy|
|Log Drivers|Critical for shipping logs to ELK/Splunk/Datadog|
|Log Rotation|Prevents disk exhaustion and cascading failures|
|Structured Logging (JSON)|Enables efficient parsing and querying at scale|
|stdout/stderr|The 12-factor app standard for container logging|

---

## 7.1.15 Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker logs <container>`|`kubectl logs <pod>`|
|`--log-driver fluentd`|Fluent Bit / Fluentd DaemonSet|
|`--log-opt max-size`|Not native; use logrotate or sidecar|
|`json-file` driver|Container runtime (containerd/cri-o) handles similarly|
|`docker logs --follow`|`kubectl logs -f <pod>`|

---

## 7.1.16 Lesson Complete

**What you should now understand:**

- How Docker captures and stores logs
    
- The difference between local `json-file` logs and centralized logging
    
- How to configure log rotation
    
- Why stdout/stderr is the golden path for containers
    


---
---

# 📘 Chapter 7 — Lesson 2: Executing Commands in Containers

_Following the book's actual coverage._

---

## 7.2 Lesson Overview

**Topic:** Executing Commands in Containers — `docker exec`, `nsenter`, debugging live containers

**What the Book Covers:**

- `docker exec`: Running new processes inside a running container
    
- Interactive vs non-interactive execution (`-i`, `-t`, `-it`)
    
- Running commands as a specific user (`-u`)
    
- Process inspection inside containers (`ps`, `top`)
    
- `nsenter`: Entering a container's Linux namespaces from the host
    
- Why minimal images make debugging harder
    

---

## 7.2.1 Three-Level Summary

### ⏱️ 30 Seconds

> `docker exec` lets you run a new command inside an already-running container — like opening a new terminal tab into the same machine. `nsenter` is a Linux tool that lets you enter a container's namespaces (network, processes, filesystem) directly from the host, even when `docker exec` isn't enough.

### ⏱️ 5 Minutes

> When a container is running but misbehaving, you often need to peek inside without stopping it.
>  `docker exec` starts a new process inside the container's existing namespaces — it shares the same network, filesystem, and process tree.
>  You can run a shell (`docker exec -it container /bin/sh`), run a single diagnostic command (`docker exec container ps aux`), or inspect files. 
>  However, many production images (Alpine, Distroless, Scratch) don't include shells or tools like `curl`, `ps`, or `vim`. 
>  When `docker exec` is insufficient, `nsenter` allows you to enter the container's namespaces from the **host** using the container's PID, giving you host-level debugging power inside the container's isolated world.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Containers are isolated. You can't SSH into them. When an app is running but producing wrong results, slow responses, or mysterious errors, you need a way to investigate from the inside without killing the container.

#### How `docker exec` Works Internally

When you run:

bash

```bash
docker exec -it mycontainer /bin/sh
```

Docker does this:

1. Finds the running container's main process (PID 1 inside the container).
2. Identifies the Linux namespaces that process belongs to: 
   PID namespace, network namespace, mount namespace, IPC namespace, UTS namespace.
3. Creates a **new process** on the host.
4. Places that new process into the **same namespaces** as the container.
5. Runs your command (`/bin/sh`) inside those namespaces.
    

**Result:** The new process feels like it's inside the container. It sees the same filesystem, same network interfaces, same environment variables. But it's a separate process — killing it doesn't kill the container.

#### Interactive Flags Explained

Table

|Flag|Name|What It Does|
|:--|:--|:--|
|`-i`|Interactive|Keeps STDIN open. Lets you type into the process.|
|`-t`|TTY|Allocates a pseudo-terminal. Gives you a proper shell prompt, command history, and terminal features like `Ctrl+C`.|

**`-it` together** gives you a fully interactive shell session.

**Without `-i`:** You can't type input. The command runs but you can't interact. 
**Without `-t`:** You get raw output, no prompt, no line editing. Fine for one-shot commands.

#### Running as a Different User

bash

```bash
docker exec -u www-data mycontainer whoami
```

This runs `whoami` as the `www-data` user inside the container. Useful for permission debugging — "Does this file fail because the app user can't read it?"

#### The Minimal Image Problem

Many production images are built to be tiny:
- **Alpine:** Has `/bin/sh` but not `bash`. Has basic tools.
- **Distroless:** No shell at all. No `ps`, no `curl`, no `ls`.
- **Scratch:** Empty except for your binary.
    

If you try:

bash

```bash
docker exec -it my-distroless-app /bin/sh
```

You get: `OCI runtime exec failed: exec failed: unable to start container process: exec: "/bin/sh": stat /bin/sh: no such file or directory`

**The book's point:** `docker exec` only works if the tool you want to run exists inside the container.

#### How `nsenter` Solves This

`nsenter` is a Linux command, not a Docker command. It stands for **Namespace Enter**.

It lets you pick a **target process** on the host and enter **any of its namespaces**:

- `--target <PID>`: The host PID of the container's main process
- `--mount`: Enter the mount namespace (see the container's filesystem)
- `--net`: Enter the network namespace (use the container's network interfaces)
- `--pid`: Enter the PID namespace (see the container's processes)
- `--uts`: Enter the UTS namespace (see the container's hostname)
- `--ipc`: Enter the IPC namespace (shared memory)
- `--all`: Enter all namespaces at once
    

**Example:**

bash

```bash
# Get the container's PID on the host
PID=$(docker inspect --format='{{.State.Pid}}' mycontainer)

# Enter the container's network namespace from the host
sudo nsenter --target $PID --net

# Now you're "inside" the network namespace. You can run host tools:
ip addr
ss -tlnp
curl http://localhost:8080  # Hits the container's localhost, not the host's
```

**Why this matters:** Even if the container has no shell, no `curl`, no `ip` command — your **host** has those tools. `nsenter` lets you use the host's tools inside the container's isolated world.

---

## 7.2.2 Analogy Engine

> **`docker exec` is like calling a repair technician into your apartment.**
> 
> The apartment (container) is already occupied. You ring the bell, the technician enters through the front door, and works inside using the apartment's own tools (wrench, screwdriver). If the apartment has no tools, the technician can't do much.
> 
> **`nsenter` is like a building superintendent with a master key.**
> 
> The superintendent doesn't enter through the front door. They use a master key to access the building's infrastructure — the electrical room, the plumbing, the network cables — from the outside. They use their own professional tools (which the apartment doesn't have) to diagnose problems inside the walls.

---

## 7.2.3 Three-Level Explanation

### 🟢 Beginner

`docker exec -it mycontainer /bin/sh` opens a shell inside a running container. Use it to check files, run commands, or debug. If the container doesn't have `/bin/sh` (like Distroless images), this fails.

### 🟡 Intermediate

`docker exec` creates a new process in the container's namespaces. It shares the filesystem and network but is a separate process. Use `-u` to run as a different user for permission testing. When containers lack debugging tools, use `nsenter` from the host: find the container's PID with `docker inspect`, then `sudo nsenter --target <PID> --net` to use host tools inside the container's network namespace.

### 🔴 Production

In production, never assume you can `docker exec` into a container. Secure environments disable `docker exec` entirely. 
Design your containers with observability in mind: 
	- include health checks, 
	- expose metrics endpoints, 
	- and ship logs centrally.
When incidents happen and `docker exec` is unavailable, `nsenter` from a privileged host node is your last-resort surgical tool. Understand that `nsenter --net` lets you capture network traffic from the host using `tcpdump` inside the container's namespace — invaluable for debugging "works on my machine" networking issues.

---

## 7.2.4 Hands-On Lab: `docker exec` and `nsenter`

_Estimated time: 35–45 minutes_

### Part A: Basic `docker exec`

bash

```bash
# Run a container in the background
docker run -d --name web --rm nginx:alpine

# Execute a single command and see the output
docker exec web nginx -v

# Execute as a specific user
docker exec -u nginx web whoami
# Output: nginx

# Open an interactive shell
docker exec -it web /bin/sh

# Inside the shell, try:
hostname          # Shows the container ID
ps aux            # Shows nginx processes
ip addr           # Shows container network interfaces
cat /etc/nginx/nginx.conf
exit
```

### Part B: Non-Interactive vs Interactive

bash

```bash
# Non-interactive: just get output
docker exec web cat /etc/nginx/conf.d/default.conf

# Interactive without TTY: you can type, but it's raw
docker exec -i web sh
# Type: echo hello
# Press Ctrl+D to send EOF

# Interactive with TTY: proper shell experience
docker exec -it web sh
```

### Part C: The Minimal Image Problem

bash

```bash
# Try to exec into a distroless image (Google's distroless nginx)
docker run -d --name distroless --rm gcr.io/distroless/nginx-debian12

# This FAILS:
docker exec -it distroless /bin/sh
# Error: /bin/sh: no such file or directory

# This also FAILS:
docker exec distroless ps aux
# Error: ps: no such file or directory

# You can't debug from inside. This is why the book introduces nsenter.
docker stop distroless
```

### Part D: `nsenter` — Entering Namespaces from the Host

bash

```bash
# Run a container with no shell (simulate the problem)
docker run -d --name debug-me --rm alpine sh -c 'while true; do sleep 1000; done'

# Step 1: Get the container's PID on the host
PID=$(docker inspect --format='{{.State.Pid}}' debug-me)
echo "Container PID on host: $PID"

# Step 2: Enter the container's mount namespace
# You see the container's filesystem, but use host tools
sudo nsenter --target $PID --mount --uts --ipc --net --pid -- /bin/sh

# Inside nsenter, try:
ps aux              # Shows only container processes (because --pid)
hostname            # Shows container hostname (because --uts)
ip addr             # Shows container network (because --net)
ls /                # Shows container filesystem (because --mount)
exit

# Step 3: Enter ONLY the network namespace
# Useful for network debugging without entering everything else
sudo nsenter --target $PID --net

# Now you can use host-installed tools to debug container network:
ip addr
ss -tlnp
# ping, curl, tcpdump, etc. (if installed on host)
exit
```

### Part E: Network Debugging with `nsenter`

bash

```bash
# Run an app that listens on port 5000
docker run -d --name netapp --rm -p 5000:5000 python:3.11-alpine \
  sh -c 'python -m http.server 5000'

# Get PID
PID=$(docker inspect --format='{{.State.Pid}}' netapp)

# Enter network namespace and test from inside
sudo nsenter --target $PID --net -- curl -s http://localhost:5000
# Output: Directory listing (or whatever the server returns)

# Compare: from the host, localhost:5000 might not work if binding is container-only
curl -s http://localhost:5000
# This works because of -p 5000:5000, but if it didn't map, nsenter would still work
```

### Cleanup

bash

```bash
docker stop web debug-me netapp 2>/dev/null
```

---

## 7.2.5 Troubleshooting Scenario

**Scenario:** Your Flask container is returning 500 errors. `docker logs` shows `Permission denied: '/app/data.db'`. You need to verify the file permissions from inside.

**Debug walkthrough:**

1. **Check who the container runs as**
    
    bash
    
    ```bash
    docker exec my-flask ps aux
    # Or if ps isn't available:
    docker exec my-flask cat /proc/1/status | grepUid
    ```
    
2. **Check the file ownership**
    
    bash
    
    ```bash
    docker exec my-flask ls -la /app/data.db
    # Output: -rw------- 1 root root ... /app/data.db
    ```
    
    **Problem:** File is owned by `root`, but the app runs as `appuser`.
    
3. **Verify by running as the app user**
    
    bash
    
    ```bash
    docker exec -u appuser my-flask ls -la /app/data.db
    # Output: Permission denied
    ```
    
    **Confirmed:** The app user can't read the file.
    
4. **Fix options:**
    
    - Fix the Dockerfile to `chown` the file to the correct user during build.
        
    - Or temporarily fix in the running container (won't persist after restart):
        
        bash
        
        ```bash
        docker exec -u root my-flask chown appuser:appuser /app/data.db
        ```
        
5. **If the container has no shell (`distroless`):**
    
    bash
    
    ```bash
    PID=$(docker inspect --format='{{.State.Pid}}' my-flask)
    sudo nsenter --target $PID --mount -- ls -la /app/data.db
    ```
    

---

## 7.2.6 Interview Questions

### 🟢 Junior

- **Q:** What's the difference between `docker run` and `docker exec`?
    - **A:** `docker run` creates a **new container**. `docker exec` runs a command in an **existing, running container**.
        
- **Q:** What does `docker exec -it` mean?
    - **A:** `-i` keeps STDIN open for interaction. `-t` allocates a pseudo-TTY for a proper terminal experience. Together they give you an interactive shell.
        

### 🟡 Mid-Level

- **Q:** You try `docker exec -it myapp /bin/bash` and get "no such file or directory." What's wrong?
    - **A:** The image doesn't contain `/bin/bash`. Try `/bin/sh` (Alpine), or the image is Distroless/Scratch and has no shell at all.
        
- **Q:** How do you run a command as a different user inside a container?
    - **A:** `docker exec -u <username> <container> <command>`
        
- **Q:** What is `nsenter` and when would you use it instead of `docker exec`?
    - **A:** `nsenter` is a Linux tool that enters a process's namespaces from the host. Use it when the container lacks debugging tools (no shell, no `curl`, no `ps`) or when you need host-level tools (like `tcpdump`, `strace`) inside the container's isolated environment.
        

### 🔴 Senior

- **Q:** A security team disables `docker exec` in production. How do you debug a running container?
    - **A:** Use `nsenter` from the host node. Find the container's PID via `/proc` or container runtime metadata, then `sudo nsenter --target <PID> --net --mount` to inspect namespaces. Alternatively, ensure the app exposes `/debug/pprof` (Go), JFR (Java), or Prometheus metrics so debugging doesn't require shell access.
        
- **Q:** Explain the difference between entering `--net` namespace vs `--pid` namespace with `nsenter`.
    - **A:** `--net` puts you in the container's network namespace — you see its interfaces, routing table, and sockets.
     `--pid` puts you in the container's process namespace — `ps` shows only the container's processes, and PID 1 is the container's init process. You can combine them or use them independently for targeted debugging.
        

---

## 7.2.7 Flashcards

Table

|Q|A|
|:--|:--|
|What command runs a command in an existing container?|`docker exec`|
|What flags give you an interactive terminal shell?|`-i` (interactive) and `-t` (TTY), combined as `-it`|
|How do you run `docker exec` as a specific user?|`docker exec -u <user> <container> <cmd>`|
|Why might `docker exec -it container /bin/sh` fail?|The image lacks a shell (e.g., Distroless, Scratch)|
|What Linux tool enters a process's namespaces from the host?|`nsenter`|
|How do you find a container's PID on the host?|`docker inspect --format='{{.State.Pid}}' <container>`|
|What `nsenter` flag enters the network namespace?|`--net`|
|What `nsenter` flag enters all namespaces at once?|`--all`|
|Can you use host tools like `tcpdump` inside a container's network?|Yes, via `nsenter --target <PID> --net`|
|Does `docker exec` create a new process?|Yes, it's a new process in the container's namespaces|

---

## 7.2.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`docker exec`|Primary debugging tool for live containers|
|`docker exec -u`|Permission debugging — verify user-specific behavior|
|Minimal images (Distroless)|Smaller attack surface, but harder to debug|
|`nsenter`|Host-level debugging when containers lack tools|
|`--net` namespace entry|Network debugging without container tools|
|`--pid` namespace entry|Process inspection from host perspective|
|Disabling `docker exec`|Security hardening in some environments|

---

## 7.2.9 Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker exec -it <container> sh`|`kubectl exec -it <pod> -- sh`|
|`docker exec -u <user>`|`kubectl exec -it <pod> --user=<user>` (limited support)|
|`nsenter --target <PID>`|`crictl inspect` + `nsenter` on the node, or `kubectl debug` (ephemeral containers)|
|No shell in container|`kubectl debug` launches an ephemeral debug container in the pod's namespaces|
|Host network namespace|`hostNetwork: true` in pod spec (similar concept)|

> **Key K8s note:** Kubernetes has `kubectl debug` which creates an **ephemeral container** in the same namespaces as your target pod. This is K8s's answer to the "no shell in Distroless" problem — you don't need `nsenter` on the node.

---

## 7.2.10 Lesson Complete

**What the book wants you to know:**

- `docker exec` is your first tool for live container debugging
    
- It creates a new process in the container's existing namespaces
    
- Many production images lack shells — plan for this
    
- `nsenter` is your escape hatch: use host tools inside container namespaces
    
- Know your PIDs: `docker inspect --format='{{.State.Pid}}'` bridges Docker and Linux
    

---
---

# 📘 Chapter 7 — Lesson 3: Inspecting Container State

_Following the book's actual coverage._

---

## 7.3 Lesson Overview

**Topic:** Inspecting Container State — `docker inspect`, process inspection, filesystem inspection

**What the Book Covers:**

- `docker inspect`: Reading the full JSON state of a container
    
- Go templates (`--format`) to extract specific fields
    
- `docker top`: Viewing processes inside a container
    
- `docker diff`: Seeing what changed in the container's filesystem
    
- `docker export`: Exporting a container's filesystem as a tar archive
    

---

## 7.3.1 Three-Level Summary

### ⏱️ 30 Seconds

> `docker inspect` dumps everything Docker knows about a container — its config, state, network, mounts, and more — as JSON. `docker top` shows the processes running inside. `docker diff` shows files changed since the image was created.

### ⏱️ 5 Minutes

> Containers are black boxes from the outside. `docker inspect` opens the hood by outputting a large JSON object with fields like `.State.Status` (running, exited), `.State.ExitCode`, `.Config.Env`, `.NetworkSettings.IPAddress`, and `.Mounts`. Because the JSON is huge, you use Go templates (`--format`) to pull single values. `docker top` lists the OS processes inside the container from the host's perspective. `docker diff` compares the current container filesystem against the original image layers, showing which files were added (`A`), changed (`C`), or deleted (`D`). `docker export` flattens the entire container filesystem into a tar file you can examine offline.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

When a container crashes, misbehaves, or behaves differently than expected, you need to understand:

- **Is it running?** What was its exit code?
    
- **What environment variables and commands were configured?**
    
- **What IP address does it have?**
    
- **What processes are actually running inside?**
    
- **Did something inside the filesystem change?**
    

You can't answer these by looking at the image or Dockerfile alone. You need the container's **runtime state**.

#### How `docker inspect` Works

`docker inspect` queries the Docker daemon's internal state database for the container and returns a single JSON object. This object has major sections:

Table

|Section|Contains|
|:--|:--|
|`Id`|Full container ID|
|`Created`|Timestamp when container was created|
|`Path`|The command being run (PID 1)|
|`Args`|Arguments to that command|
|`State`|Running status, exit code, error message, timestamps|
|`Image`|The image ID the container was created from|
|`Config`|Env vars, labels, user, working dir, exposed ports, command|
|`HostConfig`|Restart policy, log config, binds, network mode, resource limits|
|`NetworkSettings`|IP address, gateway, MAC address, port mappings|
|`Mounts`|Volume and bind mount details|

The output is **massive**. The book teaches you to use Go templates to extract only what you need.

#### Go Templates (`--format`)

Docker uses Go's text/template syntax. Common patterns:

bash

```bash
# Just the status
docker inspect --format='{{.State.Status}}' mycontainer

# Exit code (crucial for debugging crashes)
docker inspect --format='{{.State.ExitCode}}' mycontainer

# When it started
docker inspect --format='{{.State.StartedAt}}' mycontainer

# The command it was supposed to run
docker inspect --format='{{.Config.Cmd}}' mycontainer

# First environment variable (index 0)
docker inspect --format='{{index .Config.Env 0}}' mycontainer

# Loop over all env vars
docker inspect --format='{{range .Config.Env}}{{.}}{{"\n"}}{{end}}' mycontainer

# IP address
docker inspect --format='{{.NetworkSettings.IPAddress}}' mycontainer

# Check if restart policy is set
docker inspect --format='{{.HostConfig.RestartPolicy.Name}}' mycontainer
```

#### `docker top` — Process Inspection

`docker top` shows the host's view of the container's processes. It runs `ps` on the host but filters to the container's PID namespace.

bash

```bash
docker top mycontainer
```

Output columns (host view):

- `UID` / `PID` / `PPID` / `C` / `STIME` / `TTY` / `TIME` / `CMD`
- Note: The `PID` shown is the **host PID**, not the container PID.
    

If the container has no `ps` command inside it, `docker top` still works because it runs on the host.

#### `docker diff` — Filesystem Inspection

When a container runs, any writes go into the writable container layer on top of the read-only image layers. `docker diff` shows you exactly what changed:

Table

|Prefix|Meaning|
|:--|:--|
|`A`|Added (new file not in the image)|
|`C`|Changed (file exists in image but was modified)|
|`D`|Deleted (file from image was removed)|

bash

```bash
docker diff mycontainer
```

Example output:

plain

```plain
A /tmp/app-cache
C /etc/nginx/nginx.conf
D /var/log/nginx/access.log
```

**Why this matters:** If your app crashes because a config file is wrong, `docker diff` tells you whether someone (or something) modified it at runtime.

#### `docker export` — Offline Filesystem Inspection

`docker export` creates a flat tar archive of the container's entire filesystem — all layers merged together. This is useful for:

- Forensics ==الطب الشرعي== : Examine files without the container running
- Migration: Move a container's state (though not recommended for stateful apps)
- Backup: Snapshot the filesystem
    

bash

```bash
docker export mycontainer -o mycontainer.tar
tar -tf mycontainer.tar | head
```

**Important:** `docker export` exports the filesystem only. It does **not** include metadata like environment variables, ports, or commands. For that, you need `docker inspect`.

---

## 7.3.2 Analogy Engine

> **`docker inspect` is like a car's vehicle history report (VIN check).**
> 
> It tells you everything: when it was built, what engine is inside, who owns it, its current location, whether it's running or totaled, and any accidents (exit codes). But the report is 50 pages long. Go templates are like using the index to jump to just the "Accident History" section.

> **`docker diff` is like a hotel room inspection after checkout.**
> 
> The hotel has a standard room layout (the image). After a guest leaves (container stops), housekeeping checks what changed: a new towel on the floor (Added), a moved lamp (Changed), a missing remote (Deleted). This tells you what the guest actually did.

> **`docker export` is like photographing every inch of the hotel room.**
> 
> You get a complete snapshot of the room's state at that exact moment. You can study the photo later without entering the room again.

---

## 7.3.3 Three-Level Explanation

### 🟢 Beginner

`docker inspect mycontainer` prints a huge JSON blob. Use `--format` to get just one piece of info, like the exit code or IP address. `docker top` shows what processes are running. `docker diff` shows files that were added, changed, or deleted inside the container.

### 🟡 Intermediate

`docker inspect` reveals the gap between what you _configured_ (Dockerfile) and what _actually happened_ at runtime. The exit code in `.State.ExitCode` is the first thing to check when a container crashes — `0` means success, `1` means general error, `137` means SIGKILL (often OOM), `143` means SIGTERM. `docker diff` is powerful for detecting runtime config drift: if `/etc/nginx/nginx.conf` shows `C`, someone or something modified it after startup.

### 🔴 Production

In production,
- `docker inspect` is your first diagnostic after any incident. 
Script it into your runbooks: 
	- check `.State.ExitCode`, `.State.Error`, `.RestartCount`, 
	- and `.HostConfig.RestartPolicy`.
- `docker diff` reveals whether *attackers* or misbehaving apps modified the filesystem.
- `docker export` is useful for forensic preservation ==لأغراض الحفظ الجنائي== — export the container before restarting it, so you preserve evidence of the failure state.

---

## 7.3.4 Hands-On Lab: Inspecting Container State

_Estimated time: 30–40 minutes_

### Part A: `docker inspect` Deep Dive

bash

```bash
# Run a container that will exit with code 1
docker run --name inspect-demo --rm -e MY_VAR=hello -p 8080:80 nginx:alpine \
  sh -c 'echo "Starting..."; sleep 2; exit 1'

# It's stopped now. Inspect it before it auto-removes (--rm)
docker inspect inspect-demo
```

**Now extract specific fields:**

bash

```bash
# 1. What is its current status?
docker inspect --format='{{.State.Status}}' inspect-demo
# Expected: "exited"

# 2. What was the exit code?
docker inspect --format='{{.State.ExitCode}}' inspect-demo
# Expected: 1

# 3. When did it exit?
docker inspect --format='{{.State.FinishedAt}}' inspect-demo

# 4. What environment variable did we set?
docker inspect --format='{{range .Config.Env}}{{.}}{{"\n"}}{{end}}' inspect-demo
# Should see MY_VAR=hello

# 5. What command was configured?
docker inspect --format='{{.Config.Cmd}}' inspect-demo

# 6. What is the restart policy?
docker inspect --format='{{.HostConfig.RestartPolicy.Name}}' inspect-demo
# Expected: "no" (default)

# 7. What port mappings exist?
docker inspect --format='{{json .NetworkSettings.Ports}}' inspect-demo
```

### Part B: `docker top`

bash

```bash
# Run a container with multiple processes
docker run -d --name top-demo nginx:alpine

# See processes from host perspective
docker top top-demo

# Compare with: run ps inside the container
docker exec top-demo ps aux

# Notice: docker top shows HOST PIDs
# docker exec ps shows container PIDs (nginx is PID 1 inside)
```

### Part C: `docker diff`

bash

```bash
# Run a container and make changes
docker run -d --name diff-demo --rm alpine sh -c 'sleep 300'

# Add a file
docker exec diff-demo sh -c 'echo "new data" > /tmp/mydata.txt'

# Modify a file
docker exec diff-demo sh -c 'echo "modified" >> /etc/hosts'

# Delete a file
docker exec diff-demo rm /etc/apk/repositories

# Now check what changed
docker diff diff-demo
```

**Expected output:**

plain

```plain
A /tmp/mydata.txt
C /etc/hosts
D /etc/apk/repositories
```

### Part D: `docker export`

bash

```bash
# Export the filesystem
docker export diff-demo -o diff-demo-filesystem.tar

# Examine the tar without extracting
tar -tf diff-demo-filesystem.tar | grep -E '^(tmp/|etc/hosts|etc/apk/)'

# Extract and inspect a specific file
tar -xf diff-demo-filesystem.tar -O etc/hosts

# Compare with the original image
docker run --rm alpine cat /etc/hosts
```

### Part E: Combining Tools (Real-World Debug)

bash

```bash
# Simulate a crashed container
docker run --name crash-demo alpine sh -c 'echo "Config loaded"; exit 42'

# Investigate without panicking
echo "Status: $(docker inspect --format='{{.State.Status}}' crash-demo)"
echo "Exit Code: $(docker inspect --format='{{.State.ExitCode}}' crash-demo)"
echo "Error Message: $(docker inspect --format='{{.State.Error}}' crash-demo)"
echo "Started At: $(docker inspect --format='{{.State.StartedAt}}' crash-demo)"
echo "Finished At: $(docker inspect --format='{{.State.FinishedAt}}' crash-demo)"

# Check if it was supposed to restart
docker inspect --format='{{.HostConfig.RestartPolicy}}' crash-demo
```

### Cleanup

bash

```bash
docker stop diff-demo 2>/dev/null
docker rm inspect-demo top-demo diff-demo crash-demo 2>/dev/null
rm -f diff-demo-filesystem.tar
```

---

## 7.3.5 Troubleshooting Scenario

**Scenario:** A container keeps restarting. `docker ps` shows `Restarting (1) 5 seconds ago`. You need to find out why.

**Debug walkthrough:**

1. **Check the exit code**
    
    bash
    
    ```bash
    docker inspect --format='{{.State.ExitCode}}' myapp
    ```
    
    - `1`: General error — check logs
    - `137` (`128 + 9`): SIGKILL — likely OOM (Out of Memory)
    - `143` (`128 + 15`): SIGTERM — graceful shutdown or health check failure
    - `126`: Command invoked cannot execute (permission issue)
    - `127`: Command not found
        
2. **Check the error message**
    
    bash
    
    ```bash
    docker inspect --format='{{.State.Error}}' myapp
    ```
    
    Sometimes Docker stores a human-readable error here.
    
3. **Check restart count**
    
    bash
    
    ```bash
    docker inspect --format='{{.RestartCount}}' myapp
    ```
    
    High restart count = chronic problem, not a one-time glitch.
    
4. **Check logs**
    
    bash
    
    ```bash
    docker logs --tail 50 myapp
    ```
    
5. **Check if the command was correct**
    
    bash
    
    ```bash
    docker inspect --format='{{.Path}} {{.Args}}' myapp
    ```
    
    Maybe the command path is wrong or arguments are malformed.
    
6. **Check resource limits**
    
    bash
    
    ```bash
    docker inspect --format='{{.HostConfig.Memory}}' myapp
    docker inspect --format='{{.HostConfig.CpuShares}}' myapp
    ```
    
    If memory is too low, the kernel OOM-kills the container (exit 137).
    

---

## 7.3.6 Interview Questions

### 🟢 Junior

- **Q:** What does `docker inspect` do?
    - **A:** It outputs detailed JSON information about a container or image's configuration and runtime state.
        
- **Q:** How do you get just the IP address of a container?
    - **A:** `docker inspect --format='{{.NetworkSettings.IPAddress}}' <container>`
        
- **Q:** What does `docker top` show?
    - **A:** The processes running inside the container, from the host's perspective.
        

### 🟡 Mid-Level

- **Q:** A container exited with code 137. What happened?
    - **A:** `137 = 128 + 9`, meaning SIGKILL. Most commonly caused by the Linux OOM killer when the container exceeds its memory limit.
        
- **Q:** What's the difference between `docker diff` and `docker export`?
    - **A:** `docker diff` shows a list of changed files (A/C/D) compared to the image.
       `docker export` creates a full tar archive of the container's current filesystem.
        
- **Q:** Why might `docker top` show different PIDs than `ps` inside the container?
    - **A:** `docker top` shows host PIDs. Inside the container, the same process might be PID 1 due to the PID namespace. The host sees the real PID.
        

### 🔴 Senior

- **Q:** How would you preserve a container's state for post-mortem analysis ==تحليل ما بعد الوفاة== after a crash?
    - **A:** Run `docker inspect` to capture metadata and config. 
      Run `docker export` to capture the filesystem. 
      Save both to an artifact store. 
      Do this **before** restarting the container, as restart wipes the previous state.
        
- **Q:** A container's behavior changed after running for 3 days, but the image hasn't changed. How do you detect filesystem drift?
    - **A:** Use `docker diff` to compare the container's current filesystem against the image. Any `C` (changed) or `A` (added) files indicate runtime modifications — possibly from a misbehaving app, a security breach, or a volume mount overwriting config.
        

---

## 7.3.7 Flashcards

Table

|Q|A|
|:--|:--|
|What command shows a container's full JSON state?|`docker inspect <container>`|
|How do you extract just the exit code?|`docker inspect --format='{{.State.ExitCode}}'`|
|What exit code means OOM kill?|`137` (128 + SIGKILL(9))|
|What does `docker top` display?|Processes inside the container (host PID view)|
|What do `A`, `C`, `D` mean in `docker diff`?|Added, Changed, Deleted|
|What does `docker export` create?|A flat tar archive of the container filesystem|
|Does `docker export` include environment variables?|No — only filesystem. Use `docker inspect` for metadata|
|What is the default restart policy?|`no` (no automatic restart)|
|How do you check a container's restart count?|`docker inspect --format='{{.RestartCount}}'`|
|What section of inspect output contains env vars?|`.Config.Env`|

---

## 7.3.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`docker inspect`|First diagnostic tool for any container incident|
|`.State.ExitCode`|Determines root cause: app error, OOM, signal kill|
|`.State.Error`|Docker's own error message about the failure|
|`.RestartCount`|Indicates chronic vs transient failure|
|Go templates (`--format`)|Essential for scripting and runbook automation|
|`docker top`|Process inspection without needing shell access|
|`docker diff`|Detects runtime config drift and unauthorized changes|
|`docker export`|Forensic preservation of container filesystem|

---

## 7.3.9 Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker inspect`|`kubectl describe pod` (human-readable) + `kubectl get pod -o yaml` (full JSON/YAML)|
|`--format='{{.State.ExitCode}}'`|`kubectl get pod <pod> -o jsonpath='{.status.containerStatuses[0].state.terminated.exitCode}'`|
|`docker top`|`kubectl top pod` (metrics) or `kubectl exec <pod> -- ps aux`|
|`docker diff`|No direct equivalent; ephemeral containers or node access needed|
|`docker export`|No direct equivalent; use `kubectl cp` to copy files, or `kubectl debug`|
|`.RestartCount`|`kubectl get pod` shows `RESTARTS` column|

---

## 7.3.10 Lesson Complete

**What the book wants you to know:**

- `docker inspect` is your window into the container's full state — learn Go templates to avoid drowning in JSON
    
- Exit codes tell the story: `0` success, `1` error, `137` OOM, `143` SIGTERM
    
- `docker top` shows processes from the host side
    
- `docker diff` detects filesystem drift at runtime
    
- `docker export` preserves filesystem state for offline analysis
    

---
---

# 📘 Chapter 7 — Lesson 4: Network Debugging

_Following the book's actual coverage._

---

## 7.4 Lesson Overview

**Topic:** Network Debugging — `docker network inspect`, connectivity testing, DNS resolution

**What the Book Covers:**

- `docker network ls` and `docker network inspect`
    
- How Docker's embedded DNS works for container name resolution
    
- Connectivity testing between containers (`ping`, `curl`, `nslookup`, `dig`)
    
- Bridge networks and how containers communicate
    
- Host networking mode and its tradeoffs
    
- Common network failure patterns
    

---

## 7.4.1 Three-Level Summary

### ⏱️ 30 Seconds

> Docker creates virtual networks (bridges) that connect containers. Containers on the same network can reach each other by name thanks to Docker's built-in DNS. When networking breaks, you use `docker network inspect` to see the layout, and standard Linux tools (`ping`, `curl`, `nslookup`) from inside the container to test connectivity.

### ⏱️ 5 Minutes

> By default, Docker attaches containers to a `bridge` network. Each container gets its own IP address. Docker runs a lightweight DNS server at `127.0.0.11` inside each container, resolving container names to IPs on the same custom network. `docker network inspect` shows you every container attached to a network, their IP addresses, MAC addresses, and gateway settings. When a container can't reach another, you debug by checking: (1) Are they on the same network? (2) Does DNS resolve the name? (3) Can you ping the IP directly? (4) Are ports actually listening? The book also covers `host` networking (container shares the host's network stack, no isolation) as a performance option with security tradeoffs.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Microservices talk to each other over the network. If the frontend can't reach the backend, or the backend can't reach the database, your application is down. Unlike traditional servers where you check `/etc/hosts` or DNS servers, Docker containers have their own network namespaces, virtual interfaces, and internal DNS. Debugging requires understanding this virtual layer.

#### How Docker Networking Works (Book's Scope)

**Default Bridge (`docker0`)**

- When Docker is installed, it creates a virtual bridge called `docker0` on the host.
- By default, containers attach to this bridge unless you specify otherwise.
- Containers get IPs in the `172.17.0.0/16` range (by default).
- Containers on the default bridge **cannot** reach each other by name — *only by IP*.
    

**User-Defined Bridge Networks**

- When you create a network (`docker network create mynet`), Docker creates a new bridge.
- Containers on this network **can** resolve each other by name.
- Docker embeds a DNS server at `127.0.0.11:53` inside each container on a custom bridge.
- This DNS server maps container names to their current IPs.
    

**Host Networking**

- `--network host` removes network isolation.
- The container uses the host's network interfaces directly.
- No port mapping needed (`-p` is ignored).
- Fastest performance, but zero network isolation.
    

**None Networking**

- `--network none` gives the container only a loopback interface.
- No external connectivity at all.
    

#### `docker network inspect`

This command outputs JSON showing:

- The network's subnet and gateway
- Every container attached, with its IP and MAC address
- The network driver in use (`bridge`, `host`, `overlay`, etc.)
- Options like `com.docker.network.bridge.name`
    

#### DNS in Docker

On custom bridge networks:
- Container names are DNS names.
- `ping backend` from the `frontend` container works if both are on the same custom network.
- Docker's DNS server caches and updates as containers start/stop.
    

On the default bridge:

- No embedded DNS for name resolution.
- You must use `--link` (legacy, discouraged) or IP addresses.
    

#### Connectivity Testing Tools

The book expects you to know standard Linux tools, run via `docker exec`:

- `ping <ip>` — Is the host reachable at the IP layer?
- `curl http://service:8080/health` — Is the HTTP endpoint responding?
- `nslookup service` — Does DNS resolve the name?
- `dig service` — Detailed DNS query information
- `ss -tlnp` or `netstat` — What ports are listening inside the container?
    

---

## 7.4.2 Analogy Engine

> **Docker's custom bridge network is like an apartment building's internal intercom system.**
> 
> Each apartment (container) has a room number (IP address). But instead of remembering room numbers, the intercom has a directory by name: press "Alice" and it rings Alice's apartment. The building manager (Docker DNS) maintains this directory. If Alice moves to a different room (restarts and gets a new IP), the directory updates automatically.
> 
> The default bridge is like a hotel where rooms don't have name directories — you must know the exact room number.

> **Host networking is like removing the apartment walls entirely.**
> 
> The occupant lives directly in the main house. They can run out the front door immediately (no NAT, no port mapping), but they have no privacy and can interfere with everyone else in the house.

---

## 7.4.3 Three-Level Explanation

### 🟢 Beginner

Containers on the same Docker network can talk to each other. Use `docker network inspect` to see who's on the network. If one container can't reach another, `docker exec` into it and try `ping`, `curl`, or `nslookup` to see where the chain breaks.

### 🟡 Intermediate

- The default `bridge` network doesn't provide DNS name resolution between containers. 
- Create a custom bridge network with `docker network create` to get automatic DNS. 
- `docker network inspect` reveals the subnet, gateway, and every attached container's IP.
- When debugging, test in this order: 
	(1) `nslookup` to verify DNS, 
	(2) `ping` to verify IP reachability, 
	(3) `curl` to verify the application is actually responding on the port.

### 🔴 Production

- In production, *never* rely on the default bridge network. 
- Always create explicit networks for your application tiers (frontend, backend, database). 
- Host networking bypasses Docker's port mapping and NAT, giving bare-metal network performance — useful for high-throughput proxies or monitoring agents, but it sacrifices isolation and makes port conflicts likely. 
- When DNS fails inside a container, remember that Docker's embedded DNS at `127.0.0.11` forwards to the host's `/etc/resolv.conf` for external domains. If external DNS fails but internal container names resolve, the issue is upstream of Docker.

---

## 7.4.4 Hands-On Lab: Network Debugging

_Estimated time: 35–45 minutes_

### Part A: Inspect the Default Network

bash

```bash
# List all networks
docker network ls

# Inspect the default bridge
docker network inspect bridge

# Notice: it shows the subnet (e.g., 172.17.0.0/16) but few containers
# because containers must be running to appear
```

### Part B: Create a Custom Network and Test DNS

bash

```bash
# Create a custom bridge network
docker network create myapp-net

# Run a backend service
docker run -d --name backend --network myapp-net nginx:alpine

# Run a frontend container on the same network
docker run -d --name frontend --network myapp-net alpine sh -c 'sleep 300'

# From frontend, test DNS resolution
docker exec frontend nslookup backend
Server:         127.0.0.11
Address:        127.0.0.11:53

** server can't find backend.localdomain: NXDOMAIN

** server can't find backend.localdomain: NXDOMAIN


# Test reachability
docker exec frontend ping -c 3 backend
PING backend (172.21.0.2): 56 data bytes
64 bytes from 172.21.0.2: seq=0 ttl=64 time=1.466 ms
64 bytes from 172.21.0.2: seq=1 ttl=64 time=6.271 ms
64 bytes from 172.21.0.2: seq=2 ttl=64 time=0.077 ms

--- backend ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 0.077/2.604/6.271 ms


# Test HTTP
docker exec frontend wget -qO- http://backend

<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html { color-scheme: light dark; }
body { width: 35em; margin: 0 auto;
font-family: Tahoma, Verdana, Arial, sans-serif; }
</style>
</head>
<body>
<h1>Welcome to nginx!</h1>
<p>If you see this page, nginx is successfully installed and working.
Further configuration is required for the web server, reverse proxy, 
API gateway, load balancer, content cache, or other features.</p>

<p>For online documentation and support please refer to
<a href="https://nginx.org/">nginx.org</a>.<br/>
To engage with the community please visit
<a href="https://community.nginx.org/">community.nginx.org</a>.<br/>
For enterprise grade support, professional services, additional 
security features and capabilities please refer to
<a href="https://f5.com/nginx">f5.com/nginx</a>.</p>

<p><em>Thank you for using nginx.</em></p>
</body>
</html>


# Inspect the network to see both containers
docker network inspect myapp-net

[
    {
        "Name": "myapp-net",
        "Id": "f2389a2ae66bca733ea232410be743a35434cca1a7d05ebebc42ef5827b16452",
        "Created": "2026-07-19T12:37:40.943959494Z",
        "Scope": "local",
        "Driver": "bridge",
        "EnableIPv4": true,
        "EnableIPv6": false,
        "IPAM": {
            "Driver": "default",
            "Options": {},
            "Config": [
                {
                    "Subnet": "172.21.0.0/16",
                    "Gateway": "172.21.0.1"
                }
            ]
        },
        "Internal": false,
        "Attachable": false,
        "Ingress": false,
        "ConfigFrom": {
            "Network": ""
        },
        "ConfigOnly": false,
        "Options": {},
        "Labels": {},
        "Containers": {
            "338ae39d7e6709407965fc0c4a077d1cd55d2fcb3201be3167529d4f4b1f4727": {
                "Name": "backend",
                "EndpointID": "488c5c4b8a56d8ef729dd0d337f5af43a70fa2d1af4c8b897a6dc7106484551f",
                "MacAddress": "72:00:fa:5d:64:49",
                "IPv4Address": "172.21.0.2/16",
                "IPv6Address": ""
            },
            "db9652443a26099d58c2f284382fa9cf957102014e24ab783b833d29d8eb0eeb": {
                "Name": "frontend",
                "EndpointID": "8241af8fdeffa31b867700106a4662986152bc68268b35431cd5b0ead07c2108",
                "MacAddress": "32:2f:e4:7d:8f:5a",
                "IPv4Address": "172.21.0.3/16",
                "IPv6Address": ""
            }
        },
        "Status": {
            "IPAM": {
                "Subnets": {
                    "172.21.0.0/16": {
                        "IPsInUse": 5,
                        "DynamicIPsAvailable": 65531
                    }
                }
            }
        }
    }
]
```

### Part C: Default Bridge vs Custom Bridge (The DNS Difference)

bash

```bash
# Run two containers on the DEFAULT bridge (no --network)
docker run -d --name default-a alpine sh -c 'sleep 300'
docker run -d --name default-b alpine sh -c 'sleep 300'

# Try to reach default-b by name from default-a
docker exec default-a ping -c 1 default-b
# FAILS: ping: bad address 'default-b'

# But you CAN reach by IP
docker inspect --format='{{.NetworkSettings.Networks.bridge.IPAddress}}' default-b
# e.g., 172.17.0.4

docker exec default-a ping -c 1 172.17.0.4
# SUCCEEDS
PING 172.17.0.4 (172.17.0.4): 56 data bytes
64 bytes from 172.17.0.4: seq=0 ttl=64 time=0.196 ms

--- 172.17.0.4 ping statistics ---
1 packets transmitted, 1 packets received, 0% packet loss
round-trip min/avg/max = 0.196/0.196/0.196 ms

# This proves: default bridge has NO DNS for container names
```

### Part D: Host Networking Mode

bash

```bash
# Check what ports are in use on your host first
ss -tlnp | grep :80

# Run nginx with host networking
docker run -d --name host-nginx --network host nginx:alpine

# Notice: NO -p flag needed. It binds directly to host port 80.
curl http://localhost:80

# Inspect the network settings
docker inspect --format='{{.HostConfig.NetworkMode}}' host-nginx
# Output: host

# Cleanup
docker stop host-nginx && docker rm host-nginx
```

### Part E: Debugging a Broken Connection

bash

```bash
# Simulate a broken setup: app on wrong network
docker network create frontend-net
docker network create backend-net

docker run -d --name api --network backend-net nginx:alpine
docker run -d --name web --network frontend-net alpine sh -c 'sleep 300'

# web tries to reach api
docker exec web ping -c 1 api
# FAILS: bad address 'api'

# Why? They're on different networks. Inspect both:
docker network inspect frontend-net
docker network inspect backend-net

# Fix: connect api to frontend-net too
docker network connect frontend-net api

# Now retry
docker exec web ping -c 1 api
# SUCCEEDS
```

### Part F: Using `docker network inspect` for Forensics

bash

```bash
# After Part E, inspect the network api is on
docker network inspect backend-net --format='{{json .Containers}}'

# See the IP address assigned to api
docker inspect --format='{{.NetworkSettings.Networks.backend-net.IPAddress}}' api
```

### Cleanup

bash

```bash
docker stop backend frontend default-a default-b web api 2>/dev/null
docker rm backend frontend default-a default-b web api 2>/dev/null
docker network rm myapp-net frontend-net backend-net 2>/dev/null
```

---

## 7.4.5 Troubleshooting Scenario

**Scenario:** Your Flask app container can't connect to the PostgreSQL container. The error is: `psycopg2.OperationalError: could not translate host name "db" to address: Name or service not known`.

**Debug walkthrough:**

1. **Are they on the same network?**
    
    bash
    
    ```bash
    docker network inspect myapp-network
    ```
    
    Look for both `flask` and `db` in the `Containers` section. If one is missing, that's the problem.
    
2. **Can the Flask container resolve the name?**
    
    bash
    
    ```bash
    docker exec flask nslookup db
    ```
    
    If this fails, DNS isn't working. Likely causes:
    
    - They're on different networks.
        
    - They're on the default bridge network (which has no DNS).
        
    - The container name isn't `db` (check `docker ps`).
        
3. **Can you ping by IP?**
    
    bash
    
    ```bash
    DB_IP=$(docker inspect --format='{{.NetworkSettings.Networks.myapp-network.IPAddress}}' db)
    docker exec flask ping -c 1 $DB_IP
    ```
    
    If ping by IP works but `nslookup` fails, it's a DNS/network configuration issue, not a routing issue.
    
4. **Is PostgreSQL actually listening?**
    
    bash
    
    ```bash
    docker exec flask sh -c "nc -z db 5432 && echo 'open' || echo 'closed'"
    ```
    
    Or install `postgresql-client` and test:
    
    bash
    
    ```bash
    docker exec flask pg_isready -h db -p 5432
    ```
    
5. **Check if the DB container exposes the port correctly**
    
    bash
    
    ```bash
    docker inspect --format='{{.Config.ExposedPorts}}' db
    ```
    
    Note: Exposing a port in the image doesn't publish it. But on a custom bridge network, containers communicate directly on the container port — publishing with `-p` is only needed for host access.
    

---

## 7.4.6 Interview Questions

### 🟢 Junior

- **Q:** How do containers talk to each other by name?
    
    - **A:** On a custom bridge network, Docker provides an embedded DNS server that resolves container names to IPs.
        
- **Q:** What command shows all containers attached to a network?
    
    - **A:** `docker network inspect <network-name>`
        
- **Q:** Why does `ping container-name` fail on the default bridge?
    
    - **A:** The default bridge network does not support DNS name resolution between containers.
        

### 🟡 Mid-Level

- **Q:** What's the difference between `-p 8080:80` and `--network host`?
    
    - **A:** `-p 8080:80` maps host port 8080 to container port 80 through NAT. `--network host` makes the container use the host's network stack directly — no NAT, no port mapping, but no network isolation either.
        
- **Q:** A container can reach Google but not another container. What's likely wrong?
    - **A:** External connectivity works (routing/DNS to internet is fine), but internal name resolution or network attachment is broken. Check that both containers are on the same custom bridge network.
        
- **Q:** Where does Docker's DNS server live inside a container?
    - **A:** At `127.0.0.11:53`, injected into `/etc/resolv.conf`.
        

### 🔴 Senior

- **Q:** When would you use *host* networking in production, and what are the risks?
    - **A:** Use it for high-performance networking workloads (e.g., load balancers, network monitoring) where NAT overhead is unacceptable. 
      Risks: no network isolation, port conflicts with host services, reduced security boundary, harder to reason about network policies.
        
- **Q:** A container resolves internal names correctly but external domains fail. Where do you look?
    - **A:** Docker's embedded DNS (`127.0.0.11`) forwards external queries to the host's DNS configuration. Check the host's `/etc/resolv.conf` and whether the host can resolve external domains. Also check if corporate VPNs or firewalls intercept DNS.
        

---

## 7.4.7 Flashcards

Table

|Q|A|
|:--|:--|
|What command lists Docker networks?|`docker network ls`|
|What command inspects a network's containers and config?|`docker network inspect <name>`|
|What network driver is used by default?|`bridge`|
|Can containers on the default bridge resolve each other by name?|No — only by IP|
|What IP does Docker's embedded DNS listen on?|`127.0.0.11`|
|What flag creates a container with no network?|`--network none`|
|What flag uses the host's network directly?|`--network host`|
|What tool tests DNS resolution from inside a container?|`nslookup` or `dig`|
|What tool tests if a port is open?|`curl`, `wget`, or `nc` (netcat)|
|Can a container be attached to multiple networks?|Yes — `docker network connect`|

---

## 7.4.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Custom bridge networks|Required for service discovery and name resolution|
|Default bridge|Avoid for multi-container apps — no DNS, harder to manage|
|`docker network inspect`|Essential for verifying container attachments and IP allocation|
|Embedded DNS (`127.0.0.11`)|Enables service discovery without external dependencies|
|Host networking|High-performance niche use; avoid for general workloads|
|`--network none`|Security hardening for isolated batch jobs|

---

## 7.4.9 Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker network create`|`kubectl create namespace` + CNI plugin configuration|
|Custom bridge network|Pod network (CNI-managed, e.g., Calico, Cilium, Flannel)|
|`docker network inspect`|`kubectl get pod -o wide` (shows pod IPs)|
|Embedded DNS (`127.0.0.11`)|CoreDNS cluster DNS (`kube-dns`)|
|Container name DNS|Service DNS (`service-name.namespace.svc.cluster.local`)|
|`--network host`|`hostNetwork: true` in pod spec|
|`--network none`|No direct equivalent; use network policies to isolate|

---

## 7.4.10 Lesson Complete

**What the book wants you to know:**

- Always use custom bridge networks for multi-container applications — the default bridge lacks DNS.
    
- `docker network inspect` reveals the network topology, IPs, and attached containers.
    
- Debug connectivity with `nslookup` → `ping` → `curl` in that order.
    
- Host networking removes isolation for performance; understand the tradeoff.
    

---
---

# 📘 Chapter 7 — Lesson 5: Resource and Performance

_Following the book's actual coverage._

---

## 7.5 Lesson Overview

**Topic:** Resource and Performance — `docker stats`, `docker top`, CPU/memory/disk analysis

**What the Book Covers:**

- `docker stats`: Real-time resource usage of running containers
    
- `docker top`: Viewing container processes from the host
    
- CPU limits and shares (`--cpus`, `--cpu-shares`)
    
- Memory limits and OOM behavior (`--memory`, `--memory-swap`)
    
- Disk I/O and space usage (`docker system df`)
    
- Why containers crash from resource exhaustion
    

---

## 7.5.1 Three-Level Summary

### ⏱️ 30 Seconds

> `docker stats` shows live CPU, memory, network, and disk usage for all running containers. Use it to spot which container is consuming too many resources. `docker top` shows the processes inside a container from the host's view. Resource limits prevent one container from starving others.

### ⏱️ 5 Minutes

> Docker shares the host's CPU and memory among all containers. Without limits, a single runaway container can consume everything and crash the host.
> `docker stats` streams a live table of per-container usage. You set hard limits with `--memory` (RAM cap) and `--cpus` (CPU quota). 
> When a container exceeds its memory limit, the Linux OOM killer terminates it with exit code 137. 
> CPU limits use a quota/period mechanism: 
> 	- Docker gives the container a slice of time every 100ms.
> `--cpu-shares` provides relative weighting when containers compete. 
> `docker system df` shows disk usage by images, containers, and volumes — critical for preventing disk-full outages.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

In production, you run multiple containers on one host. If one container has a memory leak or enters an infinite loop, it can consume all host resources and cause a cascading failure. Resource limits are your safety net.

#### How `docker stats` Works

`docker stats` queries the Linux cgroup filesystem for each container and presents it in a readable table.

Columns explained:

Table

|Column|Meaning|
|:--|:--|
|`CONTAINER`|Container ID (truncated)|
|`NAME`|Container name|
|`CPU %`|Percentage of host CPU being used|
|`MEM USAGE / LIMIT`|Current RAM usage vs the hard limit|
|`MEM %`|Percentage of the limit being used|
|`NET I/O`|Network bytes sent/received|
|`BLOCK I/O`|Disk bytes read/written|
|`PIDS`|Number of processes inside the container|

**Key insight:** `CPU %` can exceed 100% on multi-core systems. 
			100% means one full core. 
			If you have 4 cores, 400% is possible.

#### CPU Limits: Quota vs Shares

**Hard limit (`--cpus`):**

bash

```bash
docker run --cpus="1.5" myapp
```

This container can use at most 1.5 CPU cores. Docker implements this using cgroup CPU quota:

- Period = 100,000 microseconds (100ms)
- Quota = 150,000 microseconds (150ms per 100ms = 1.5 cores)
    

If the container tries to use more, it is throttled.

**Relative weight (`--cpu-shares`):**

bash

```bash
docker run --cpu-shares=512 myapp
docker run --cpu-shares=1024 myapp2
```

Default is 1024. When CPU is contested ==متنازع عليه==, `myapp2` gets twice the CPU time as `myapp`. But if CPU is idle, both can use as much as they want. Shares only matter **during contention**.

#### Memory Limits and OOM

**Hard limit (`--memory`):**

bash

```bash
docker run --memory="512m" myapp
```

The container cannot use more than 512MB of RAM.

**What happens when the limit is hit:**

1. The container's memory allocation request fails.
2. Linux OOM killer scans processes inside the container.
3. It kills the largest or most offending process.
4. If the main process (PID 1) is killed, the container exits with code **137** (128 + SIGKILL(9)).
    

**Swap limit (`--memory-swap`):**

- `--memory-swap` must be >= `--memory`.
- If set equal to `--memory`, swap is disabled.
- If set larger, the container can spill to swap when RAM is full.
    

bash

```bash
docker run --memory="512m" --memory-swap="512m" myapp  # No swap allowed
docker run --memory="512m" --memory-swap="1g" myapp    # 512M RAM + 512M swap
```

#### `docker system df`

Shows disk usage across Docker objects:

bash

```bash
docker system df
```

Output:

plain

```plain
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          15        5         4.234GB   2.891GB
Containers      8         3         1.102GB   890.5MB
Local Volumes   12        4         2.456GB   1.234GB
Build Cache     20        -         567.3MB   567.3MB
```

- `ACTIVE`: Currently in use.
    
- `RECLAIMABLE`: Safe to delete (not referenced by running containers).
    

Use `docker system prune` to clean up dangling objects.

---

## 7.5.2 Analogy Engine

> **Resource limits are like circuit breakers in your house.**
> 
> Without circuit breakers, one appliance with a short can draw unlimited power and burn down the house. The breaker trips at 15 amps, cutting off that appliance and saving everything else. Docker's `--memory` limit is the breaker. When a container draws too much RAM, the OOM killer trips — the container dies, but the host survives.

> **`docker stats` is like a real-time electricity meter for every room.**
> 
> You can see which room is using the most power right now. If the kitchen suddenly spikes to 5000 watts, you know the problem is there — not the bedroom.

> **CPU shares are like dividing a pizza.**
> 
> If there's only one pizza (contested CPU), and Alice has a ticket for 2 slices while Bob has a ticket for 1 slice, Alice gets twice as much. But if there are unlimited pizzas (idle CPU), both eat as much as they want.

---

## 7.5.3 Three-Level Explanation

### 🟢 Beginner

`docker stats` shows you which containers are using CPU and memory right now. If a container is slow or crashing, check its memory usage. If it's near the limit, increase `--memory` or fix the memory leak. Exit code 137 means the container was killed for using too much memory.

### 🟡 Intermediate

`--cpus` sets a hard ceiling on CPU usage using cgroup quotas. `--cpu-shares` only matters when containers compete for CPU. For memory, always set `--memory` in production. Without it, a container can consume all host RAM and trigger system-wide swapping or OOM kills of other processes. Use `--memory-swap` equal to `--memory` to disable swap entirely — swap is slower than RAM and hides memory pressure.

### 🔴 Production

In production, resource limits are *non-negotiable*. Set them at the daemon level in **`/etc/docker/daemon.json`** or enforce them via orchestrator (Kubernetes requests/limits). Monitor `docker stats` during load testing to establish baselines. A container using 100% of its memory limit is a ticking time bomb — the next allocation triggers OOM. Disk monitoring via `docker system df` should be automated with alerts before the host reaches 85% capacity. Remember: `docker stats` shows host-relative CPU percentages, so 200% on an 8-core machine is only 25% total capacity.

---

## 7.5.4 Hands-On Lab: Resource and Performance

_Estimated time: 30–40 minutes_

### Part A: `docker stats` in Action

bash

```bash
# Terminal 1: Run a CPU-intensive container
docker run -d --name cpu-hog alpine sh -c 'while :; do :; done'

# Terminal 2: Run a memory-consuming container
docker run -d --name mem-hog alpine sh -c 'python3 -c "
import time
x = []
while True:
    x.append(b\"A\" * 1024 * 1024)  # 1MB chunks
    time.sleep(0.1)
"'

# Terminal 3: Watch live stats
docker stats
```

**Watch the table:**

- `cpu-hog` CPU % will climb toward 100% (one full core).
- `mem-hog` MEM USAGE will grow steadily.
    

Press `Ctrl+C` to exit `docker stats`.

### Part B: Setting and Testing Memory Limits

bash

```bash
# Run with a 50MB memory limit
docker run -d --name limited-mem --memory="50m" --memory-swap="50m" alpine \
  sh -c 'python3 -c "
import time
x = []
while True:
    x.append(b\"A\" * 1024 * 1024)
    time.sleep(0.1)
"'

# Watch it in stats
docker stats limited-mem --no-stream
```

**What happens:**

- MEM USAGE climbs to ~50MB.
- Then the container exits (killed by OOM).
- Check the exit code:
    

bash

```bash
docker inspect --format='{{.State.ExitCode}}' limited-mem
# Expected: 137
```

### Part C: CPU Throttling

bash

```bash
# Run a CPU-intensive task with a 0.25 core limit
docker run -d --name cpu-limited --cpus="0.25" alpine \
  sh -c 'while :; do :; done'

# Compare with unlimited
docker run -d --name cpu-unlimited alpine \
  sh -c 'while :; do :; done'

# Watch both
docker stats cpu-limited cpu-unlimited --no-stream
```

**Observe:**

- `cpu-limited` caps at ~25% CPU.
    
- `cpu-unlimited` climbs toward 100%.
    

### Part D: CPU Shares (Contention Test)

bash

```bash
# Run two containers competing for CPU, with different shares
docker run -d --name share-low --cpu-shares=256 alpine sh -c 'while :; do :; done'
docker run -d --name share-high --cpu-shares=2048 alpine sh -c 'while :; do :; done'

# Watch the ratio
docker stats share-low share-high --no-stream
```

**Expected:** When both are busy, `share-high` gets roughly 8x more CPU time than `share-low` (2048 / 256 = 8).

### Part E: Disk Usage with `docker system df`

bash

```bash
# See current usage
docker system df

# See verbose details
docker system df -v

# Clean up unused objects
docker system prune -f
```

### Part F: `docker top` for Process Details

bash

```bash
# Run a multi-process container
docker run -d --name multi-proc alpine sh -c '
  sleep 1000 &
  sleep 1000 &
  sleep 1000 &
  sleep 1000
'

# See processes from host perspective
docker top multi-proc

# Compare with inside the container
docker exec multi-proc ps aux
```

**Notice:** `docker top` shows host PIDs. `ps aux` inside shows container PIDs (where the first `sleep` is PID 1).

### Cleanup

bash

```bash
docker stop cpu-hog mem-hog limited-mem cpu-limited cpu-unlimited share-low share-high multi-proc 2>/dev/null
docker rm cpu-hog mem-hog limited-mem cpu-limited cpu-unlimited share-low share-high multi-proc 2>/dev/null
```

---

## 7.5.5 Troubleshooting Scenario

**Scenario:** Your container exits randomly in production. `docker logs` shows nothing. `docker ps` shows it as `Exited (137)`.

**Debug walkthrough:**

1. **Recognize the exit code**
    
    bash
    
    ```bash
    docker inspect --format='{{.State.ExitCode}}' myapp
    ```
    
    `137 = 128 + 9 = SIGKILL`. Most likely OOM.
    
2. **Check memory usage history**
    
    bash
    
    ```bash
    docker stats myapp --no-stream
    ```
    
    If MEM USAGE is at or near the LIMIT, you found the cause.
    
3. **Verify the limit**
    
    bash
    
    ```bash
    docker inspect --format='{{.HostConfig.Memory}}' myapp
    ```
    
    Maybe the limit is too low for the workload.
    
4. **Check host-level OOM logs**
    
    bash
    
    ```bash
    sudo dmesg | grep -i "killed process"
    ```
    
    The kernel logs which process it killed and why.
    
5. **Fix options:**
    
    - Increase `--memory` if the app legitimately needs more.
        
    - Fix the memory leak if usage grows unbounded.
        
    - Add swap as a buffer (with performance penalty): `--memory-swap="1g"`.
        

---

## 7.5.6 Interview Questions

### 🟢 Junior

- **Q:** What does `docker stats` show?
    
    - **A:** Live CPU, memory, network I/O, block I/O, and PIDs for running containers.
        
- **Q:** What exit code indicates an OOM kill?
    
    - **A:** `137` (128 + SIGKILL(9)).
        
- **Q:** How do you limit a container to 512MB of RAM?
    
    - **A:** `docker run --memory="512m" <image>`.
        

### 🟡 Mid-Level

- **Q:** What's the difference between `--cpus` and `--cpu-shares`?
    - **A:** `--cpus` is a hard limit (throttling). `--cpu-shares` is a relative weight only applied when CPU is contested.
        
- **Q:** Why would you set `--memory-swap` equal to `--memory`?
    - **A:** To disable swap entirely. Swap hides memory pressure and degrades performance.
        
- **Q:** A container shows 250% CPU in `docker stats`. Is that possible?
    - **A:** Yes, on a multi-core system. 250% means 2.5 full CPU cores.
        

### 🔴 Senior

- **Q:** A container with `--memory="1g"` is killed by OOM, but `docker stats` never showed it reaching 1GB. Why?
    - **A:** Possible reasons: 
	      (1) The kernel counts kernel memory and page cache toward the cgroup limit, not just RSS. 
	      (2) A spike occurred between `docker stats` polling intervals. 
	      (3) The container hit the limit and was killed before the next stats refresh.
        
- **Q:** How would you prevent a single container from causing a *host-wide outage*?
    - **A:** 
      - Set `--memory`, `--cpus`, and `--pids-limit` on every container. 
      - Use `docker system df` monitoring with alerts. 
      - Run containers under a non-root user. 
      - Consider `ulimits` for file descriptors. 
      - In Kubernetes, this maps to resource quotas and limit ranges.
        

---

## 7.5.7 Flashcards

Table

|Q|A|
|:--|:--|
|What command shows live container resource usage?|`docker stats`|
|What exit code means OOM kill?|`137`|
|What flag sets a hard CPU limit?|`--cpus`|
|What flag sets relative CPU priority?|`--cpu-shares`|
|What is the default `--cpu-shares` value?|`1024`|
|What flag sets a memory limit?|`--memory` or `-m`|
|What does `--memory-swap` equal to `--memory` do?|Disables swap|
|What command shows disk usage by Docker objects?|`docker system df`|
|What does `docker top` show?|Container processes from the host's PID namespace|
|Can `docker stats` show CPU over 100%?|Yes, on multi-core hosts|

---

## 7.5.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`docker stats`|Live performance monitoring and incident response|
|`--memory`|Prevents runaway containers from exhausting host RAM|
|`--cpus`|Guarantees predictable CPU availability|
|`--cpu-shares`|Fair scheduling during resource contention|
|`--memory-swap`|Controls swap behavior; disable for predictable performance|
|`docker system df`|Disk capacity planning and cleanup|
|Exit code 137|Immediate signal of memory-related failure|
|OOM killer logs (`dmesg`)|Kernel-level confirmation of memory pressure|

---

## 7.5.9 Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker stats`|`kubectl top pod` (metrics-server required)|
|`--memory`|`resources.limits.memory`|
|`--memory-swap`|Not directly exposed; controlled by kubelet|
|`--cpus`|`resources.limits.cpu`|
|`--cpu-shares`|`resources.requests.cpu` (relative scheduling weight)|
|`docker system df`|No direct equivalent; node-level monitoring|
|OOM kill (exit 137)|Pod status `OOMKilled`, event in `kubectl describe pod`|
|`docker top`|`kubectl exec <pod> -- ps aux`|

---

## 7.5.10 Lesson Complete

**What the book wants you to know:**

- `docker stats` is your real-time resource dashboard
    
- Always set `--memory` and `--cpus` in production
    
- Exit code 137 = OOM = check your memory limits
    
- `--cpu-shares` is relative; `--cpus` is absolute
    
- Monitor disk with `docker system df` to prevent host outages


---
---

# 📘 Chapter 7 — Lesson 6: Tracing System Calls

_Following the book's actual coverage._

---

## 7.6 Lesson Overview

**Topic:** Tracing System Calls — `strace`, `dtrace`, `perf` — low-level debugging

**What the Book Covers:**

- Using `strace` from the host to trace a container's system calls
    
- Attaching `strace` to a running container process via its host PID
    
- `dtrace` as a dynamic tracing tool (platform-specific)
    
- `perf` for Linux performance counters and profiling
    
- Why low-level tracing is needed when logs and `docker exec` aren't enough
    

---

## 7.6.1 Three-Level Summary

### ⏱️ 30 Seconds

> `strace`, `dtrace`, and `perf` are system-level debugging tools that run on the **host**, not inside the container. They let you see exactly what a containerized process is doing at the kernel level — which files it opens, which network calls it makes, where it hangs, and why it crashes.

### ⏱️ 5 Minutes

> When a container misbehaves and logs are silent, you need to observe the process from the outside. 
> - `strace` *traces every system call a process makes* — `open`, `read`, `write`, `connect`, `clone`, etc. You attach it to a container process from the host using the host PID (found via `docker inspect --format='{{.State.Pid}}'`).
>  - `dtrace` *provides dynamic instrumentation for systems* that support it (BSD, Solaris, macOS).
>  - `perf` samples CPU performance counters to find hotspots, cache misses, and bottlenecks. 
>  
>  These tools require host privileges and a solid understanding of Linux internals, but they reveal truths that application logs cannot.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Sometimes containers fail in ways that produce no logs:

- The app hangs before it can log anything.
- It crashes inside a library with a cryptic error ==خطأ غامض==.
- It can't open a file, but the error message is vague.
- Network connections time out with no explanation.
    

`docker logs` shows stdout/stderr.
`docker exec` lets you poke around. 
But neither shows you the **kernel boundary** — the exact moment the process asked the kernel for something and the kernel said yes, no, or hung.

#### How `strace` Works

`strace` is a Linux utility that uses the `ptrace` system call to attach to a process and intercept every system call it makes. It prints:

- The system call name
- Its arguments
- Its return value
- Any errors (`ENOENT`, `EACCES`, `ECONNREFUSED`, etc.)
    

**To trace a container process:**

1. Find the process's PID **on the host**:
    
    bash
    
    ```bash
    PID=$(docker inspect --format='{{.State.Pid}}' mycontainer)
    ```
    
2. Run `strace` as root on the host, targeting that PID:
    
    bash
    
    ```bash
    sudo strace -p $PID
    ```
    

**Key flags:**

Table

|Flag|Meaning|
|:--|:--|
|`-p <PID>`|Attach to a running process|
|`-f`|Follow child processes (forks/clones)|
|`-e trace=open,openat`|Filter to specific syscalls|
|`-e trace=network`|Trace all network-related syscalls|
|`-e trace=file`|Trace file operations|
|`-o output.txt`|Write to file instead of terminal|
|`-s 256`|Print up to 256 chars of string arguments|
|`-y`|Print file paths associated with file descriptors|

#### `dtrace` — Dynamic Tracing

`dtrace` is a comprehensive dynamic tracing framework originally from Sun Solaris, now available on BSD systems and macOS. On Linux, its availability is limited (there's `systemtap` as an alternative, or `bpftrace` as a modern equivalent).

The book mentions `dtrace` as a tool for dynamic instrumentation — you can trace kernel functions, system calls, and user-space probes without modifying code. However, it's **not universally available on Linux**, so the book treats it as a secondary/advanced tool.

#### `perf` — Linux Performance Counters

`perf` is the Linux profiler. It uses hardware performance counters built into modern CPUs to sample:

- CPU cycles per instruction
- Cache misses
- Branch mispredictions
- Context switchesx
- Page faults
    

You can profile a specific process:

bash

```bash
sudo perf top -p $(docker inspect --format='{{.State.Pid}}' mycontainer)
```

Or record a profile for later analysis:

bash

```bash
sudo perf record -p $PID -g -- sleep 30
sudo perf report
```

#### Why These Run on the Host

Containers share the host kernel. 
The kernel *doesn't care* about container boundaries when it comes to system calls — it just sees processes with PIDs.
`strace` and `perf` operate at the kernel level, so they naturally run on the host and target the host PID of the container process.

This is also why you need **root access on the host** to use them effectively.

---

## 7.6.2 Analogy Engine

> **`strace` is like a wiretap on a phone line.**
> 
> You can't hear what the person is _thinking_ (application logic), but you hear every word they say to the operator (the kernel). If they ask for a file and the operator says "that doesn't exist," you hear the exact moment and reason for the failure — even if the person never tells anyone.

> **`perf` is like a heart monitor during a stress test.**
> 
> The patient (container) is running on a treadmill. The monitor samples heart rate, blood pressure, and oxygen levels at regular intervals. Afterward, the doctor sees exactly when the heart was overworked and which muscle groups were struggling.

---

## 7.6.3 Three-Level Explanation

### 🟢 Beginner

`strace` shows every request your app makes to the Linux kernel. If an app says "file not found" but you think the file exists, `strace` reveals the exact path the app actually tried to open. You run it from the host, targeting the container's PID.

### 🟡 Intermediate

`strace -p $(docker inspect --format='{{.State.Pid}}' container)` attaches to a live container process. Use `-f` to trace child processes (critical for apps that spawn workers). Use `-e trace=network` to debug connection issues, or `-e trace=file` for permission problems. `perf top -p <PID>` shows which functions are consuming CPU time. These tools require host root privileges because they use `ptrace` and performance monitoring APIs.

### 🔴 Production

In production, `strace` is a last-resort surgical tool — it has significant performance overhead (every syscall triggers a context switch into `strace`). Never run it on a high-throughput service without understanding the cost. `perf` is safer for sampling-based profiling but still requires host access. In Kubernetes, this translates to node-level debugging via `kubectl debug node` or running privileged debug pods. The book's core message: when all else fails, the kernel doesn't lie.

---

## 7.6.4 Hands-On Lab: Tracing System Calls

_Estimated time: 30–40 minutes_

### Prerequisites

`strace` and `perf` must be installed on your **host** (not inside the container):

bash

```bash
# Check if available
which strace
which perf

# Install if missing (Ubuntu/Debian)
sudo apt-get install -y strace linux-tools-common linux-tools-generic

# Install if missing (RHEL/CentOS)
sudo yum install -y strace perf
```

### Part A: Basic `strace` on a Container

bash

```bash
# Run a simple container
docker run -d --name strace-target alpine sh -c 'while true; do sleep 1; done'

# Get its host PID
PID=$(docker inspect --format='{{.State.Pid}}' strace-target)
echo "Host PID: $PID"

# Attach strace to see what it's doing (will be boring — just sleeping)
sudo strace -p $PID -e trace=nanosleep
# Press Ctrl+C after a few seconds
```

### Part B: Trace File Operations

bash

```bash
# Run a container that reads a file
docker run -d --name file-reader alpine \
  sh -c 'while true; do cat /etc/hostname; sleep 2; done'

PID=$(docker inspect --format='{{.State.Pid}}' file-reader)

# Trace only file-related syscalls
sudo strace -p $PID -e trace=openat,read,close -s 256

# You should see lines like:
# openat(AT_FDCWD, "/etc/hostname", O_RDONLY|O_CLOEXEC) = 3
# read(3, "abc123\n", 1024) = 7
# close(3) = 0

# Press Ctrl+C to detach
```

### Part C: Trace a Failing Container

bash

```bash
# Run a container that tries to open a non-existent file
docker run -d --name failing-app alpine \
  sh -c 'while true; do cat /missing/file.txt; sleep 2; done'

PID=$(docker inspect --format='{{.State.Pid}}' failing-app)

# Trace file operations
sudo strace -p $PID -e trace=openat,open -s 256

# You will see:
# openat(AT_FDCWD, "/missing/file.txt", O_RDONLY) = -1 ENOENT (No such file or directory)

# This proves exactly what path the app tried and what error it got
```

### Part D: Follow Child Processes (`-f`)

bash

```bash
# Run a shell script that forks
docker run -d --name forker alpine \
  sh -c 'while true; do echo "tick"; (echo "tock"); sleep 1; done'

PID=$(docker inspect --format='{{.State.Pid}}' forker)

# Without -f, you only see the main shell
# With -f, you see the subshells too
sudo strace -p $PID -f -e trace=write,clone

# Look for clone() calls creating new processes
# Press Ctrl+C
```

### Part E: Trace Network Syscalls

bash

```bash
# Run a container that makes HTTP requests
docker run -d --name net-caller alpine \
  sh -c 'while true; do wget -qO- http://example.com >/dev/null 2>&1; sleep 3; done'

PID=$(docker inspect --format='{{.State.Pid}}' net-caller)

# Trace network-related syscalls
sudo strace -p $PID -e trace=network -s 256

# You'll see socket(), connect(), sendto(), recvfrom()
# For connect(), look at the IP and port it's trying to reach
```

### Part F: `perf` CPU Profiling

bash

```bash
# Run a CPU-intensive container
docker run -d --name cpu-burner alpine \
  sh -c 'while :; do :; done'

PID=$(docker inspect --format='{{.State.Pid}}' cpu-burner)

# Sample CPU usage for 10 seconds
sudo perf top -p $PID
# Shows which functions are consuming CPU
# For a shell loop, you'll see a lot of time in the shell interpreter

# Or record for detailed analysis
sudo perf record -p $PID -g -- sleep 10
sudo perf report --sort=dso,symbol
```

### Cleanup

bash

```bash
docker stop strace-target file-reader failing-app forker net-caller cpu-burner 2>/dev/null
docker rm strace-target file-reader failing-app forker net-caller cpu-burner 2>/dev/null
```

---

## 7.6.5 Troubleshooting Scenario

**Scenario:** Your application container starts, logs nothing, and exits after 30 seconds. `docker logs` is empty. `docker inspect` shows exit code 1. You need to know what's happening.

**Debug walkthrough:**

1. **Check if it's even executing**
    
    bash
    
    ```bash
    docker top myapp
    ```
    
    If you see the process running, it's not a startup failure.
    
2. **Attach strace before it dies**
    
    bash
    
    ```bash
    PID=$(docker inspect --format='{{.State.Pid}}' myapp)
    sudo strace -p $PID -f -e trace=write,openat,exit_group -o /tmp/strace.log &
    ```
    
    Wait for the container to exit, then examine `/tmp/strace.log`.
    
3. **Look for the last few lines**
    
    bash
    
    ```bash
    tail -20 /tmp/strace.log
    ```
    
    You might see:
    
    plain
    
    ```plain
    openat(AT_FDCWD, "/app/config.yaml", O_RDONLY) = -1 ENOENT
    exit_group(1) = ?
    ```
    
    **Diagnosis:** The app tries to open a config file that doesn't exist, then exits with code 1. It never reached the logging initialization.
    
4. **Fix:** Ensure the config file is mounted or built into the image.
    

---

## 7.6.6 Interview Questions

### 🟢 Junior

- **Q:** What is `strace` used for?
    
    - **A:** Tracing system calls made by a process — showing exactly what it asks the kernel to do.
        
- **Q:** Can you run `strace` inside a container?
    
    - **A:** You can if the container has `strace` installed and sufficient privileges, but typically you run it from the host targeting the container's host PID.
        

### 🟡 Mid-Level

- **Q:** How do you attach `strace` to a running container?
    
    - **A:** Get the container's host PID with `docker inspect --format='{{.State.Pid}}'`, then run `sudo strace -p <PID>` from the host.
        
- **Q:** What does `strace -f` do?
    
    - **A:** Follows child processes created via `fork()` or `clone()`. Essential for tracing apps that spawn workers.
        
- **Q:** What's the difference between `strace` and `perf`?
    
    - **A:** `strace` traces every system call (event-driven, high overhead). `perf` samples hardware counters at intervals (lower overhead, better for CPU profiling).
        

### 🔴 Senior

- **Q:** What are the risks of running `strace` in production?
    
    - **A:** High performance overhead — every syscall causes a ptrace stop and context switch. Throughput can drop by 50% or more. It can also fill disks quickly if output is verbose. Use it sparingly and target specific syscalls with `-e trace=...`.
        
- **Q:** A containerized app hangs indefinitely. Logs stop. How do you find where it's stuck?
    
    - **A:** Attach `strace -p <PID>` and look for the last syscall. If it's stuck on `connect()` or `read()`, you've found the blocking operation. Check the file descriptor or IP it's waiting on. Combine with `ss -tlnp` or `lsof` to identify the remote endpoint.
        

---

## 7.6.7 Flashcards

Table

|Q|A|
|:--|:--|
|What tool traces Linux system calls?|`strace`|
|What flag follows child processes in strace?|`-f`|
|What flag filters to specific syscalls?|`-e trace=...`|
|How do you find a container's host PID?|`docker inspect --format='{{.State.Pid}}'`|
|What does `perf top` show?|Real-time CPU usage by function/symbol|
|What is the performance cost of `strace`?|High — every syscall triggers a context switch|
|What syscall does `strace` use internally?|`ptrace`|
|What error code means "file not found"?|`ENOENT`|
|What error code means "permission denied"?|`EACCES`|
|Can `strace` trace network operations?|Yes — `-e trace=network`|

---

## 7.6.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`strace`|Last-resort debugging for hangs, crashes, silent failures|
|`strace -f`|Essential for multi-process apps (workers, shells)|
|`strace -e trace=...`|Reduces overhead by filtering syscalls|
|`perf`|CPU profiling without excessive overhead|
|Host PID requirement|Requires node-level access; plan for privileged debugging|
|Syscall errors (`ENOENT`, `EACCES`)|Reveal root causes that logs obscure|

---

## 7.6.9 Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker inspect --format='{{.State.Pid}}'`|`crictl inspect` or `kubectl get pod -o jsonpath='{.status.containerStatuses[0].containerID}'` + runtime lookup|
|`sudo strace -p <PID>`|Node-level access: `kubectl debug node` or SSH to node + `crictl ps` + `strace`|
|`perf top -p <PID>`|Node-level profiling; consider `kubectl debug` with privileged ephemeral containers|
|Host PID namespace|`hostPID: true` in pod spec (allows seeing node PIDs from pod)|

---

## 7.6.10 Lesson Complete

**What the book wants you to know:**

- `strace` reveals the exact system calls a containerized process makes
    
- Run it from the host using the container's host PID
    
- Use `-f` for multi-process apps and `-e` to filter syscalls
    
- `perf` profiles CPU usage with lower overhead than `strace`
    
- These tools require host privileges and are for deep debugging, not daily use

---
---


# 📘 Chapter 7 — Lesson 7: Core Dumps and Crashes

_Following the book's actual coverage._

---

## 7.7 Lesson Overview

**Topic:** Core Dumps and Crashes — Capturing and analyzing container crashes

**What the Book Covers:**

- What happens when a containerized process crashes (segfault, abort)
- How Linux core dumps work inside containers
- Why core dumps are disabled by default in containers
- Configuring the host and container to capture core dumps
- Using `ulimits` (`--ulimit core=-1`) to allow core file generation 
- Extracting and analyzing core dumps from a container's filesystem
    

---

## 7.7.1 Three-Level Summary

### ⏱️ 30 Seconds

> When a process crashes with a segfault, the kernel can write a **core dump** ==تفريغ الذاكرة الأساسية==  — a snapshot of its memory — to disk. In containers, this is disabled by default via `ulimit`. You must enable it, ensure the dump directory is writable, and then extract the file to analyze it with `gdb`.

### ⏱️ 5 Minutes

> By default, Docker sets `ulimit core=0`, meaning crashed processes produce no core dumps. To capture one, you run the container with `--ulimit core=-1` (unlimited) and ensure the working directory or `/tmp` is writable. When the app segfaults, the kernel writes `core` or `core.<pid>` to the container's filesystem. You then use `docker cp` to extract it, or mount a host directory as a volume so the dump survives container death. The core dump is analyzed with `gdb` on the host (or in a debug container with symbols) to find the exact line of code that crashed.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Sometimes a container exits with code 139 (`SIGSEGV`, segmentation fault) or 134 (`SIGABRT`, abort). The logs show nothing useful — maybe just `Segmentation fault (core dumped)` or nothing at all. You need to see the memory state at the moment of death to find the bug.

#### Why Core Dumps Are Disabled by Default

Docker applies a `ulimit` to containers that sets the maximum core file size to `0`. This means:

- The kernel is told: "If this process crashes, do not write a core file."
- Reason: Core dumps can be huge (same size as the process's RAM). In a containerized environment with many ephemeral processes, this would fill disks instantly.
    

#### How to Enable Core Dumps

**Step 1: Allow core dumps via ulimits**

bash

```bash
docker run --ulimit core=-1 myapp
```

`-1` means unlimited size. You can also set a hard cap like `core=104857600` (100MB).

**Step 2: Ensure a writable location** The kernel writes the core dump to the process's **current working directory** by default. In a container, this must be writable. If your app runs as a non-root user, that user needs write permission.

**Step 3: Configure the core dump pattern (host-level)** The host's `/proc/sys/kernel/core_pattern` controls where and how core dumps are named:

bash

```bash
cat /proc/sys/kernel/core_pattern
# Common output: |/usr/share/apport/apport %p %s %c %d %P %E
# Or simply: core
```

If the pattern starts with `|` (pipe), the kernel sends the core dump to a program (like `systemd-coredump` or `apport`). This can complicate container capture. For simple container debugging, a pattern like `core.%p` (where `%p` is the PID) is easier.

**Step 4: Handle container death** If the container exits when the app crashes, the core dump file is lost with the container filesystem — unless:

- You wrote it to a **volume** (bind mount or named volume)
- You copied it out before the container is removed
- You use `--rm=false` and then `docker cp`
    

#### Extracting the Core Dump

bash

```bash
# Container crashed but still exists (not removed yet)
docker ps -a | grep myapp

# Copy the core file out
docker cp myapp:/app/core.123 ./core.123
```

#### Analyzing with GDB

bash

```bash
# You need the binary WITH debug symbols, or at least the exact binary that crashed
gdb /path/to/myapp ./core.123

# In GDB:
(gdb) bt          # Backtrace — shows the call stack at crash
(gdb) info locals # Local variables
(gdb) info registers # CPU registers
```

#### Container-Specific Complications

1. **PID namespaces:** The PID in the core filename is the **container PID**, but the host may see a different PID. The core pattern `%p` uses the PID as seen by the kernel (host PID).
    
2. **Missing debug symbols:** Production images are often stripped. You may need a separate "debug" image with symbols to analyze the core.
    
3. **Piped core handlers:** If the host uses `systemd-coredump`, the core may be stored on the host, not in the container. Check `coredumpctl list` on the host.
    

---

## 7.7.2 Analogy Engine

> **A core dump is like an airplane's black box after a crash.**
> 
> The plane (process) suddenly nosedives. The black box records the exact state of all instruments, control positions, and pilot inputs at the final moment. Without it, investigators can only guess what went wrong. With it, they can reconstruct the exact sequence of events. A core dump is the black box of a process crash — it contains memory, registers, and the call stack at the exact moment of death.

> **Disabling core dumps by default is like a hospital not doing autopsies to save freezer space.**
> 
> Autopsies (core dumps) reveal the cause of death, but they require storage and resources. For a hospital with thousands of patients, storing every autopsy is impractical. So they only do them when specifically requested. Docker takes the same approach: no core dumps unless you explicitly enable them.

---

## 7.7.3 Three-Level Explanation

### 🟢 Beginner

When an app crashes with "segmentation fault," you can make it leave behind a core dump file. In Docker, this is turned off by default. Add `--ulimit core=-1` when you run the container. After the crash, copy the `core` file out with `docker cp` and open it in `gdb` to see where the crash happened.

### 🟡 Intermediate

Core dumps are controlled by the `RLIMIT_CORE` ulimit. Docker defaults it to `0`. To capture dumps, set `--ulimit core=-1` and ensure the working directory is writable. The host's `/proc/sys/kernel/core_pattern` determines the filename and location. If the pattern pipes to a handler like `apport`, the dump may land on the host filesystem, not the container's. Use volumes to persist dumps across container restarts. For analysis, you need the exact binary that produced the crash — ideally with debug symbols.

### 🔴 Production

In production, core dumps are a double-edged sword. They reveal memory contents, which may include secrets (tokens, passwords, encryption keys). Never collect core dumps without considering data security. Use a dedicated volume mount for dumps with restricted permissions. Automate core dump capture with a sidecar or init system that uploads dumps to a secure store (S3 with encryption) before the container exits. In Kubernetes, this maps to `core_pattern` configuration on nodes and ephemeral debug containers. Always pair core dump analysis with symbol files stored separately from production images.

---

## 7.7.4 Hands-On Lab: Core Dumps in Containers

_Estimated time: 30–40 minutes_

### Prerequisites

You need a program that will crash. We'll use a small C program.

### Part A: Build a Crashing Container

**`crash.c`:**

c

```c
#include <stdio.h>

int main() {
    printf("Running...\n");
    int *p = NULL;
    *p = 42;  // Segmentation fault: writing to address 0
    return 0;
}
```

**`Dockerfile`:**

dockerfile

```dockerfile
FROM gcc:alpine AS builder
WORKDIR /app
COPY crash.c .
RUN gcc -g -o crash crash.c

FROM alpine:latest
WORKDIR /app
COPY --from=builder /app/crash /app/crash
# Keep the binary with symbols for debugging
CMD ["/app/crash"]
```

**Build and run (no core dump):**

bash

```bash
docker build -t crash-app .
docker run --name crash-test crash-app
# Output: Running... Segmentation fault (core dumped)
# But no core file is actually produced!
```

### Part B: Verify Core Dumps Are Disabled by Default

bash

```bash
# Check the ulimit inside the container
docker run --rm crash-app sh -c 'ulimit -c'
# Output: 0
```

### Part C: Enable and Capture a Core Dump

bash

```bash
# Run with core dumps enabled and a volume for persistence
docker run --rm \
  --ulimit core=-1 \
  --name crash-test \
  -v $(pwd)/dumps:/app \
  crash-app

# Check if core file was created
ls -la dumps/
# You should see: core, core.1, or core.<pid>
```

### Part D: Extract and Analyze

bash

```bash
# If you didn't use a volume, copy from a non-rm container
docker run --ulimit core=-1 --name crash-test2 crash-app
docker cp crash-test2:/app/core ./core
docker rm crash-test2

# Analyze with GDB (install if needed)
sudo apt-get install -y gdb  # or equivalent

gdb ./crash ./core

# In GDB:
(gdb) bt
# Output shows:
# #0  0x0000... in main () at crash.c:7
# This points directly to line 7: *p = 42;
```

### Part E: Check Host Core Pattern

bash

```bash
cat /proc/sys/kernel/core_pattern
```

If it shows something like `|/usr/share/apport/apport ...`, your host is intercepting core dumps. You may need to check:

bash

```bash
# For systemd-coredump
coredumpctl list
coredumpctl info <pid>
```

### Part F: Non-Root User Complication

bash

```bash
# Run as non-root user
docker run --rm --ulimit core=-1 --user 1000:1000 -v $(pwd)/dumps:/app crash-app

# This may FAIL to write core because /app is owned by root
# Fix: Ensure the directory is writable by the user
docker run --rm --ulimit core=-1 --user 1000:1000 -v $(pwd)/dumps:/app crash-app
# (You may need to chown the dumps directory to 1000:1000 on the host first)
```

### Cleanup

bash

```bash
docker rmi crash-app 2>/dev/null
rm -f crash.c Dockerfile dumps/core* 2>/dev/null
rmdir dumps 2>/dev/null
```

---

## 7.7.5 Troubleshooting Scenario

**Scenario:** Your Go application container exits with code `139`. `docker logs` shows nothing after startup. You suspect a nil pointer dereference in a library.

**Debug walkthrough:**

1. **Confirm the signal**
    
    bash
    
    ```bash
    docker inspect --format='{{.State.ExitCode}}' mygoapp
    ```
    
    `139 = 128 + 11 = SIGSEGV`. Confirmed segfault.
    
2. **Re-run with core dumps enabled**
    
    bash
    
    ```bash
    docker run -d --ulimit core=-1 \
      -v /host/dumps:/app/dumps \
      --workdir /app/dumps \
      mygoapp
    ```
    
3. **Wait for crash, then check**
    
    bash
    
    ```bash
    ls /host/dumps/
    # Should see core.<pid>
    ```
    
4. **Analyze**
    
    bash
    
    ```bash
    # You need the exact binary with debug symbols
    # If your production image is stripped, use the build-stage binary
    gdb /path/to/binary/with/symbols /host/dumps/core.12345
    
    (gdb) bt
    # Shows the exact function and line
    ```
    
5. **If no core file appears**
    
    - Check `ulimit -c` inside the container: should be `unlimited` or a large number.
        
    - Check write permissions on the working directory.
        
    - Check host `core_pattern` — may be piped to a system handler.
        

---

## 7.7.6 Interview Questions

### 🟢 Junior

- **Q:** What exit code indicates a segmentation fault?
    
    - **A:** `139` (128 + SIGSEGV(11)).
        
- **Q:** Why don't containers produce core dumps by default?
    
    - **A:** Docker sets `ulimit core=0` by default to prevent disk exhaustion from large memory dumps.
        
- **Q:** How do you enable core dumps in a container?
    
    - **A:** `docker run --ulimit core=-1 <image>`
        

### 🟡 Mid-Level

- **Q:** A container crashes and you need a core dump, but the container is removed on exit (`--rm`). How do you capture it?
    
    - **A:** Mount a host volume where the core dump is written, so it persists after the container is removed. Or remove `--rm`, copy the file with `docker cp`, then remove the container manually.
        
- **Q:** What is `/proc/sys/kernel/core_pattern` and why does it matter for containers?
    
    - **A:** It defines where and how core dumps are written. If it pipes to a handler like `apport` or `systemd-coredump`, the dump may be stored on the host, not in the container filesystem.
        
- **Q:** Can you analyze a core dump without debug symbols?
    
    - **A:** Yes, but you get less information. You can see the call stack but not variable values or source lines. For best results, keep the unstripped binary from your build stage.
        

### 🔴 Senior

- **Q:** What security risks do core dumps pose in production?
    
    - **A:** Core dumps contain the full memory image of the process, which may include secrets (API keys, passwords, encryption keys, user data). They must be stored encrypted, access-controlled, and purged according to data retention policies.
        
- **Q:** How would you automate core dump collection across a Kubernetes cluster?
    
    - **A:** Configure the node-level `core_pattern` to write to a known host path. Run a DaemonSet that watches that path and uploads dumps to encrypted object storage (S3 with KMS). Ensure the pod's working directory and ulimits are configured appropriately. Use debug symbols stored separately in a symbol server.
        

---

## 7.7.7 Flashcards

Table

|Q|A|
|:--|:--|
|What exit code means segmentation fault?|`139` (128 + 11)|
|What exit code means abort/SIGABRT?|`134` (128 + 6)|
|What Docker flag enables core dumps?|`--ulimit core=-1`|
|What is the default `ulimit core` in Docker?|`0` (disabled)|
|What tool analyzes core dumps?|`gdb`|
|What GDB command shows the crash call stack?|`bt` (backtrace)|
|Where does the kernel write core dumps by default?|Process's current working directory|
|What host file controls core dump naming/location?|`/proc/sys/kernel/core_pattern`|
|Why might a core dump not appear even with `--ulimit core=-1`?|Working directory not writable, or host `core_pattern` pipes to a handler|
|Do core dumps contain sensitive data?|Yes — full memory image including secrets|

---

## 7.7.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`--ulimit core=-1`|Required for crash analysis; use with caution|
|Volume-mounted dump directory|Persists core dumps across container death|
|`core_pattern`|Host-level configuration affects container behavior|
|Stripped binaries|Production images lack symbols; keep build artifacts for debugging|
|Core dump security|Memory snapshots contain secrets; encrypt and restrict access|
|`gdb`|Essential post-mortem analysis tool|

---

## 7.7.9 Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`--ulimit core=-1`|Not directly exposed in pod spec; configure via container runtime or init containers|
|Volume for core dumps|`hostPath` volume or `emptyDir` mounted at working directory|
|Host `core_pattern`|Node-level configuration; managed by cluster admins|
|`docker cp` to extract|`kubectl cp` from pod, or DaemonSet uploader|
|Debug symbols|Stored in separate debug image or symbol server|

---

## 7.7.10 Lesson Complete

**What the book wants you to know:**

- Core dumps are disabled by default in Docker via `ulimit`
    
- Enable with `--ulimit core=-1` and ensure writable storage
    
- The host's `core_pattern` determines where dumps go
    
- Use `gdb` with the original binary to analyze crashes
    
- Core dumps contain sensitive memory data — handle securely

---
---

# 📘 Chapter 7 — Lesson 8: Docker Events

_Following the book's actual coverage._

---

## 7.8 Lesson Overview

**Topic:** Docker Events — `docker events`, real-time monitoring of the Docker daemon

**What the Book Covers:**

- `docker events`: Streaming real-time events from the Docker daemon
- Filtering events by container, image, type, or label
- Historical queries with `--since` and `--until`
- Common event types: create, start, stop, die, destroy, pull, push
- Using events for audit trails, automation, and incident response
    
---

## 7.8.1 Three-Level Summary

### ⏱️ 30 Seconds

> `docker events` streams everything the Docker daemon does in real-time — containers starting, stopping, images being pulled, volumes being created. You can filter it to watch just one container or one type of action. It's the audit log of your Docker host.

### ⏱️ 5 Minutes

> The Docker daemon emits events for nearly every operation: `create`, `start`, `stop`, `die`, `destroy`, `kill`, `pull`, `push`, `tag`, `untag`, `volume create`, `network connect`, and more. `docker events` connects to the daemon's event stream and prints them in real-time. You can filter with `--filter container=name`, `--filter event=stop`, or `--filter type=image` to reduce noise. For historical analysis, use `--since 1h` or `--until now`. This is invaluable for answering "What happened to this container?" when you weren't watching, and for triggering automation scripts that react to container lifecycle changes.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

When a container mysteriously restarts, disappears, or fails, you need a *timeline of what the Docker daemon did*. Logs show application output. `docker inspect` shows current state. But only `docker events` shows the **sequence of daemon actions** that led to the current state.

#### How It Works

The Docker daemon maintains an in-memory event journal (with a limited buffer). When you run `docker events`, the CLI opens a long-lived HTTP connection to the daemon's API and receives events as they happen. The daemon also supports querying historical events within the buffer window.

#### Event Types You Should Know

Table

|Event|Meaning|
|:--|:--|
|`create`|Container was created (but not started)|
|`start`|Container started running|
|`stop`|Container was stopped gracefully|
|`kill`|Container received a signal (usually SIGKILL)|
|`die`|Container's main process exited|
|`destroy`|Container was removed (`docker rm`)|
|`restart`|Container was restarted (by policy or manual)|
|`pause` / `unpause`|Container was paused/unpaused|
|`pull` / `push`|Image was pulled/pushed|
|`tag` / `untag`|Image was tagged/untagged|
|`volume create` / `volume destroy`|Volume lifecycle|
|`network connect` / `disconnect`|Container joined/left a network|

#### Filtering

Without filters, `docker events` is overwhelming on a busy host.

bash

```bash
# Watch only one container
docker events --filter container=myapp

# Watch only stop and die events
docker events --filter event=stop --filter event=die

# Watch only container-type events
docker events --filter type=container

# Combine filters
docker events --filter container=myapp --filter event=die
```

#### Historical Queries

bash

```bash
# Events from the last hour
docker events --since 1h

# Events from a specific timestamp
docker events --since 2026-07-19T10:00:00

# Events in a time window
docker events --since 30m --until 10m
```

#### The Event Format

Each line is a JSON-like structure:

plain

```plain
2026-07-19T12:00:01.123456789+00:00 container die 123abc456def (image=nginx:alpine, name=web)
```

Components:

- **Timestamp:** Nanosecond precision with timezone
- **Type:** `container`, `image`, `volume`, `network`, `daemon`
- **Action:** `die`, `start`, `stop`, etc.
- **ID:** Object ID (container ID, image ID, etc.)
- **Attributes:** Key-value pairs in parentheses
    

---

## 7.8.2 Analogy Engine

> **`docker events` is like a building's security camera footage.**
> 
> `docker logs` tells you what the tenant was saying inside their apartment. `docker inspect` is a photo of the apartment right now. But `docker events` is the lobby security footage showing who entered, who left, when the fire alarm was pulled, and when maintenance arrived. If a tenant disappears, the security footage tells you whether they moved out voluntarily, were evicted, or there was a fire.

---

## 7.8.3 Three-Level Explanation

### 🟢 Beginner

`docker events` shows a live stream of everything Docker is doing. Open one terminal, run `docker events`, then in another terminal start and stop containers — you'll see them appear in the event stream. Use `--filter` to focus on just one container.

### 🟡 Intermediate

The event stream is the definitive audit log for Docker daemon actions. When a container restarts unexpectedly, `docker events --filter container=myapp` reveals whether it was a manual `docker restart`, a health check failure, an OOM kill (`die` followed by `start` if restart policy is set), or a host reboot. Combine with `--since` to narrow the time window. Note that events are buffered in memory — if the daemon restarts, history is lost.

### 🔴 Production

In production, `docker events` ***should not be your primary monitoring tool*** — it has no persistence and consumes daemon resources if many clients connect. Instead, pipe it to a log aggregator or use the Docker API to feed an event-driven automation system. For example, a sidecar can watch `docker events --filter event=die` and trigger alerts, cleanup jobs, or orchestrator notifications. In Kubernetes, this maps to the kubelet's event stream and the cluster event recorder, which are the persistent, queryable equivalents.

---

## 7.8.4 Hands-On Lab: Docker Events

_Estimated time: 20–30 minutes_

### Part A: Basic Event Stream

bash

```bash
# Terminal 1: Start watching all events
docker events

# Terminal 2: Do some Docker operations
docker run -d --name event-test alpine sleep 300
docker stop event-test
docker start event-test
docker rm -f event-test

# Watch Terminal 1 fill with events
```

### Part B: Filtered Events

bash

```bash
# Terminal 1: Watch only container start and stop
docker events --filter event=start --filter event=stop

# Terminal 2:
docker run -d --name filter-demo alpine sleep 300
docker stop filter-demo
docker start filter-demo
docker rm filter-demo

# Terminal 1 only shows start and stop lines
```

### Part C: Track a Specific Container's Lifecycle

bash

```bash
# Terminal 1:
docker events --filter container=tracked

# Terminal 2:
docker run -d --name tracked alpine sleep 300
docker pause tracked
docker unpause tracked
docker kill tracked
docker rm tracked

# Terminal 1 shows the full lifecycle sequence
```

### Part D: Historical Query

bash

```bash
# Run some actions first
docker run -d --name hist-test alpine sleep 300
docker stop hist-test
docker rm hist-test

# Now query the last 5 minutes
docker events --since 5m --filter container=hist-test

# Query with exact timestamps
docker events --since 2026-07-19T12:00:00 --until 2026-07-19T13:00:00
```

### Part E: Image Events

bash

```bash
# Terminal 1:
docker events --filter type=image

# Terminal 2:
docker pull alpine:latest
docker tag alpine:latest myalpine:v1
docker rmi myalpine:v1

# Terminal 1 shows pull, tag, untag, remove
```

### Cleanup

bash

```bash
docker stop $(docker ps -aq) 2>/dev/null
docker rm $(docker ps -aq) 2>/dev/null
```

---

## 7.8.5 Troubleshooting Scenario

**Scenario:** You come back from lunch and find your `payment-api` container is gone. `docker ps -a` doesn't show it. `docker logs` is unavailable because the container was removed. What happened?

**Debug walkthrough:**

1. **Check recent events**
    
    bash
    
    ```bash
    docker events --since 2h --filter container=payment-api
    ```
    
2. **Look for the sequence**
    
    plain
    
    ```plain
    ... container die  abc123... (name=payment-api, exitCode=137)
    ... container destroy abc123... (name=payment-api)
    ```
    
    `die` followed immediately by `destroy` suggests something removed it after death.
    
3. **Check if it was OOM-killed**
    
    - `exitCode=137` in the die event confirms OOM kill.
    - No manual `stop` or `kill` event means it wasn't a human action.
        
4. **Check if a cleanup script or orchestrator removed it**
    
    - If you see `destroy` without a preceding `docker rm` command you ran, check if a CI/CD pipeline, a cron job, or a container management tool is purging dead containers.
        
5. **Check daemon-level events**
    
    bash
    
    ```bash
    docker events --since 2h --filter type=daemon
    ```
    
    A daemon restart would show as a `reload` or `restart` event, which clears the event buffer.
    

---

## 7.8.6 Interview Questions

### 🟢 Junior

- **Q:** What does `docker events` do?
    
    - **A:** Streams real-time events from the Docker daemon, showing actions like container start, stop, create, and destroy.
        
- **Q:** How do you watch only events for one container?
    
    - **A:** `docker events --filter container=<name>`
        

### 🟡 Mid-Level

- **Q:** A container is missing. How do you find out when and how it was removed?
    
    - **A:** `docker events --filter container=<name> --filter event=destroy --since 1h`. Look for the `destroy` event and what preceded it.
        
- **Q:** What's the difference between `stop`, `kill`, and `die` events?
    
    - **A:** `stop` means a graceful stop was requested. `kill` means a signal was sent (often SIGKILL). `die` means the main process has exited — it follows both `stop` and `kill` (and also happens on crashes).
        
- **Q:** Are Docker events persisted after a daemon restart?
    
    - **A:** No. Events are held in memory with a limited buffer. A daemon restart clears them.
        

### 🔴 Senior

- **Q:** How would you use `docker events` for automation?
    
    - **A:** Pipe the event stream to a script or program that reacts to specific events — e.g., on `container die` with `exitCode!=0`, trigger an alert or a cleanup job. For production reliability, use the Docker API directly rather than parsing CLI output, and ensure the consumer handles reconnections if the stream breaks.
        
- **Q:** In a multi-node environment, what's the limitation of `docker events`?
    
    - **A:** `docker events` is local to one Docker daemon. In a cluster (Swarm or Kubernetes), you need to aggregate events from every node, or rely on the orchestrator's centralized event system instead.
        

---

## 7.8.7 Flashcards

Table

|Q|A|
|:--|:--|
|What command streams Docker daemon events?|`docker events`|
|What flag filters by container name?|`--filter container=<name>`|
|What event fires when a container's main process exits?|`die`|
|What event fires when a container is removed?|`destroy`|
|What event fires when a container is gracefully stopped?|`stop`|
|Can you query past events?|Yes, with `--since` and `--until`|
|Are events persisted across daemon restarts?|No|
|What event type covers images?|`type=image`|
|What does `exitCode=137` in a die event mean?|OOM kill or SIGKILL|
|What is the event stream format?|Timestamp, type, action, ID, attributes|

---

## 7.8.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`docker events`|Audit trail for container lifecycle actions|
|`--filter`|Essential for reducing noise on busy hosts|
|`--since` / `--until`|Post-incident timeline reconstruction|
|`die` event|Critical for detecting crashes and OOMs|
|`destroy` event|Detects unauthorized or automated removal|
|Event buffer limits|Not a long-term log; integrate with external systems|
|Daemon restart|Clears event history; plan for persistence|

---

## 7.8.9 Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker events`|`kubectl get events` (cluster-wide, persisted in etcd)|
|`--filter container=name`|`kubectl get events --field-selector involvedObject.name=<pod>`|
|`--filter event=die`|Pod status `Failed`, `OOMKilled`, `Error`|
|`--since 1h`|`kubectl get events --field-selector lastTimestamp>2026-07-19T11:00:00Z`|
|Real-time stream|`kubectl get events --watch`|
|Daemon event buffer|Kubernetes events are persisted in etcd (time-limited)|

---

## 7.8.10 Lesson Complete

**What the book wants you to know:**

- `docker events` is the daemon's audit stream
    
- Filter aggressively — the raw stream is overwhelming
    
- Use it to reconstruct "what happened" after incidents
    
- Events are ephemeral — don't rely on them for long-term history
    
- The sequence `die` → `destroy` tells you if a container was cleaned up automatically
    

---
---

# 📘 Chapter 7 — Lesson 9: Troubleshooting Scenarios

_Following the book's actual coverage._

---

## 7.9 Lesson Overview

**Topic:** Troubleshooting Scenarios — Common failure patterns and resolution steps

**What the Book Covers:**

- Applying all Chapter 7 tools to real-world incidents
- Container restart loops, crash loops, and exit code diagnosis
- "Works on my machine" — local vs production differences
- Disk full, network unreachable, permission denied
- Building a systematic debugging workflow
    

---

## 7.9.1 Three-Level Summary

### ⏱️ 30 Seconds

> Most container failures fall into patterns: restart loops (check exit codes and logs), permission issues (check user and volume ownership), network problems (verify DNS and connectivity), and resource exhaustion (check stats and limits). The book teaches a systematic workflow: inspect state, read logs, check resources, trace if needed.

### ⏱️ 5 Minutes

> The book synthesizes all prior lessons into a troubleshooting methodology. Start with `docker ps` and `docker inspect` to establish state and exit codes. Read `docker logs` for application errors. Check `docker stats` for resource pressure. Use `docker exec` or `nsenter` for live inspection. Use `docker events` to reconstruct what happened. Use `strace` when the app hangs silently. Common patterns include: containers exiting immediately (wrong command or missing files), restart loops (health check failures or OOM), DNS failures (wrong network or missing name resolution), and disk full (`docker system df` + log rotation). The key is to move from symptom to root cause without guessing.

### ⏱️ 30 Minutes (Full Breakdown)

#### The Systematic Workflow

The book implicitly teaches this order:

Table

|Step|Tool|Question Answered|
|:--|:--|:--|
|1|`docker ps -a`|Is the container running, stopped, or restarting?|
|2|`docker inspect`|What's the exit code? When did it start/stop? What's the restart policy?|
|3|`docker logs`|What did the application say before dying?|
|4|`docker events`|Did something external stop or kill it?|
|5|`docker stats`|Is it out of memory or CPU?|
|6|`docker exec` / `nsenter`|Can I inspect the live state?|
|7|`strace`|What is the kernel seeing?|
|8|`docker diff`|Did the filesystem change unexpectedly?|

#### Common Failure Patterns

**Pattern 1: Container exits immediately**

- Symptom: `docker run` returns instantly, `docker ps` shows nothing (or `Exited`).
- Check: `docker inspect --format='{{.State.ExitCode}}'`
- Common causes:
    - Command not found (`127`)
    - Missing config file or env var (`1`)
    - Wrong architecture (e.g., ARM image on x86)
        

**Pattern 2: Restart loop**

- Symptom: `docker ps` shows `Restarting (1) 5 seconds ago`.
- Check: `docker inspect --format='{{.RestartCount}}'` and exit code.
- Common causes:
    - App crashes on startup (bad config, missing dependency)
    - OOM kill (`137`) — memory limit too low
    - Port already in use — can't bind
    - Health check failing
        

**Pattern 3: Permission denied**

- Symptom: App starts but can't read/write files.
- Check: `docker exec` + `ls -la` on the target path.
- Common causes:
    - Container runs as non-root but files are owned by root
    - Bind mount from host has wrong UID/GID
    - Missing `chmod` or `chown` in Dockerfile
        

**Pattern 4: Network unreachable / DNS fails**

- Symptom: `Connection refused`, `Name or service not known`.
- Check: `docker network inspect`, `docker exec` + `nslookup`, `ping`.
- Common causes:
    - Containers on different networks
    - Using default bridge (no DNS)
    - Port not exposed or mapped correctly
    - Firewall rules on host
        

**Pattern 5: Disk full**

- Symptom: `No space left on device`, containers fail to start.
- Check: `docker system df`, `df -h /var/lib/docker`.
- Common causes:
    - Unrotated logs filling disk
    - Dangling images/volumes not pruned
    - Container writing large files to writable layer
        

**Pattern 6: Hangs / no logs**

- Symptom: Container is running but unresponsive, no log output.
- Check: `docker top`, `docker stats`, `strace -p <PID>`.
- Common causes:
    - Deadlock in application
    - Blocking on network call with no timeout
    - Waiting for a resource that never becomes available
        

---

## 7.9.2 Analogy Engine

> **Troubleshooting a container is like diagnosing a patient in an emergency room.**
> 
> - The nurse (`docker ps`) checks if the patient is breathing. 
> - The chart (`docker inspect`) shows vital history and admission reason. 
> - The patient tells you symptoms (`docker logs`). 
> - Security footage (`docker events`) shows if someone else caused the injury. 
> - Blood pressure and heart rate (`docker stats`) reveal internal stress. 
> - If the patient is unconscious ==غير واعي==, the doctor does a physical exam (`docker exec`). 
> - If still unclear, they run X-rays and blood tests (`strace`, `docker diff`). 
> - You don't order every test for every patient — you start with observation and escalate.

---

## 7.9.3 Three-Level Explanation

### 🟢 Beginner

When a container fails, check these in order: (1) Is it running? (`docker ps -a`) (2) What's the exit code? (`docker inspect`) (3) What do the logs say? (`docker logs`) Most problems are solved here.

### 🟡 Intermediate

Build a mental checklist: exit code → logs → events → stats → exec → strace. Match the symptom to the pattern. Restart loops usually mean bad config or OOM. Immediate exits mean wrong command or missing files. Network issues mean DNS or wrong network. Use `docker events` to distinguish human actions from automatic failures.

### 🔴 Production

In production, never troubleshoot in production without a runbook. Document the exact commands and expected outputs for each failure pattern. Automate the collection of inspect output, logs, and events at failure time (sidecar or init container). Ensure disk monitoring and log rotation are in place before incidents happen. The goal is mean time to recovery (MTTR), not heroic debugging.

---

## 7.9.4 Hands-On Lab: Troubleshooting Scenarios

_Estimated time: 40–50 minutes_

### Scenario A: Immediate Exit

bash

```bash
# Run a container with a typo in the command
docker run --name typo-exit alpine /bin/shs -c "echo hello"

# Diagnose
docker ps -a | grep typo-exit
docker inspect --format='{{.State.ExitCode}}' typo-exit
# Expected: 127 (command not found)

docker logs typo-exit
# Empty or error

# Fix
docker run --name typo-fixed alpine /bin/sh -c "echo hello"
```

### Scenario B: Restart Loop (OOM)

bash

```bash
# Run with too little memory
docker run -d --name oom-loop --memory="10m" --restart=unless-stopped alpine \
  sh -c 'python3 -c "x=[]; [x.append(b\"A\"*1024*1024) for _ in range(100)]"'

# Wait 30 seconds
sleep 30

# Diagnose
docker ps -a | grep oom-loop
docker inspect --format='{{.State.Status}} {{.RestartCount}} {{.State.ExitCode}}' oom-loop
# Expected: restarting, high count, 137

docker logs oom-loop
# Probably empty or truncated

docker events --filter container=oom-loop --since 2m
# See die/start cycle

# Fix: increase memory or fix the leak
docker update --memory="100m" oom-loop
# (Or recreate with proper limits)
```

### Scenario C: Permission Denied

bash

```bash
# Create a file on host as root
sudo touch /tmp/secret.txt
sudo chmod 600 /tmp/secret.txt

# Run container as non-root with bind mount
docker run -d --name perm-issue --user 1000:1000 -v /tmp/secret.txt:/app/secret.txt:ro alpine \
  sh -c 'cat /app/secret.txt; sleep 300'

# Diagnose
docker logs perm-issue
# Expected: Permission denied

docker exec perm-issue ls -la /app/secret.txt
# Shows owner is root, mode 600, user 1000 can't read

# Fix: chown on host, or don't use bind mount, or run as root (not recommended)
sudo chown 1000:1000 /tmp/secret.txt
```

### Scenario D: DNS Failure on Default Bridge

bash

```bash
# Two containers on default bridge
docker run -d --name db-default alpine sleep 300
docker run -d --name app-default alpine sleep 300

# Try to reach db by name
docker exec app-default ping -c 1 db-default
# FAILS

# Diagnose
docker network inspect bridge
# Both are attached, but no DNS names

docker exec app-default nslookup db-default
# FAILS (or use getent hosts)

# Fix: create custom network
docker network create fixed-net
docker network connect fixed-net db-default
docker network connect fixed-net app-default
docker exec app-default ping -c 1 db-default
# SUCCEEDS
```

### Scenario E: Disk Full from Logs

bash

```bash
# Run a container with no log rotation, generating massive output
docker run -d --name log-flood alpine \
  sh -c 'while true; do seq 1 100000; done'

# Wait 60 seconds
sleep 60

# Diagnose
docker system df
# Containers size is huge

docker inspect --format='{{.LogPath}}' log-flood
sudo du -sh $(docker inspect --format='{{.LogPath}}' log-flood)
# Shows massive log file

# Fix: stop container, prune, and recreate with log rotation
docker stop log-flood
docker rm log-flood
docker system prune -f

docker run -d --name log-fixed --log-opt max-size=10m --log-opt max-file=3 alpine \
  sh -c 'while true; do echo "heartbeat"; sleep 1; done'
```

### Scenario F: Silent Hang

bash

```bash
# Run a container that blocks on a missing service
docker run -d --name silent-hang alpine \
  sh -c 'while ! nc -z db 5432; do sleep 1; done; echo "Connected!"'

# Diagnose
docker ps | grep silent-hang
# Shows "Up" — it's running but doing nothing visible

docker logs silent-hang
# Empty — it hasn't reached the echo yet

docker top silent-hang
# Shows sleep/nc looping

docker exec silent-hang ps aux
# Same

# Check what it's waiting on
docker exec silent-hang getent hosts db
# Fails — no db host

# Fix: create the db container on same network, or fix the connection logic
```

### Cleanup

bash

```bash
docker stop $(docker ps -aq) 2>/dev/null
docker rm $(docker ps -aq) 2>/dev/null
docker network rm fixed-net 2>/dev/null
sudo rm -f /tmp/secret.txt
```

---

## 7.9.5 Troubleshooting Scenario (Capstone)

**Scenario:** Your production web app container is in a restart loop. `docker ps` shows `Restarting (1) 5 seconds ago`. The last `docker logs` lines show `Listening on port 8080...` then nothing.

**Debug walkthrough:**

1. **Inspect state**
    
    bash
    
    ```bash
    docker inspect --format='{{.State.ExitCode}} {{.RestartCount}} {{.State.Error}}' webapp
    ```
    
    Output: `137 12` (OOM, 12 restarts, no error string)
    
2. **Check memory limit**
    
    bash
    
    ```bash
    docker inspect --format='{{.HostConfig.Memory}}' webapp
    ```
    
    Output: `104857600` (100MB)
    
3. **Check stats**
    
    bash
    
    ```bash
    docker stats webapp --no-stream
    ```
    
    MEM USAGE bounces near 100MB then drops.
    
4. **Check host OOM logs**
    
    bash
    
    ```bash
    sudo dmesg | grep "Killed process"
    ```
    
    Confirms OOM killer.
    
5. **Check if it's a leak or just insufficient limit**
    
    - If the app normally uses 50MB but spikes to 150MB during startup, increase limit.
        
    - If usage grows steadily over hours, it's a memory leak in the app.
        
6. **Fix**
    
    bash
    
    ```bash
    docker update --memory="512m" webapp
    ```
    
    Or fix the leak and redeploy.
    

---

## 7.9.6 Interview Questions

### 🟢 Junior

- **Q:** A container exits immediately after `docker run`. What's your first check?
    
    - **A:** `docker ps -a` to see the exit code, then `docker logs` to read the error.
        
- **Q:** What does exit code 127 mean?
    
    - **A:** Command not found — the container tried to run something that doesn't exist.
        

### 🟡 Mid-Level

- **Q:** A container is stuck in a restart loop with exit code 137. What's likely wrong?
    
    - **A:** OOM kill. The memory limit is too low, or the app has a memory leak. Check `docker stats` and host `dmesg`.
        
- **Q:** `docker logs` is empty but the container keeps restarting. How do you debug?
    
    - **A:** Check `docker inspect` for exit code and error. Use `docker events` to see the restart pattern. If the app dies before initializing logging, use `strace` to catch the failure.
        
- **Q:** A container can't reach another container by name, but both are running. What do you check?
    
    - **A:** Are they on the same custom bridge network? The default bridge has no DNS. Check with `docker network inspect`.
        

### 🔴 Senior

- **Q:** Describe your systematic approach to debugging a "silent failure" in production.
    
    - **A:** 
	    - (1) `docker inspect` for state, exit code, and config. 
	    - (2) `docker logs` for application errors. 
	    - (3) `docker events` for external actions. 
	    - (4) `docker stats` for resource pressure. 
	    - (5) `docker exec` or `nsenter` for live state if running. 
	    - (6) `strace` for kernel-level blocking. 
	    - (7) `docker diff` for filesystem drift. I automate the collection of steps 1-4 at failure time so I don't need to reproduce.
        
- **Q:** How do you prevent disk-full outages from container logs?
    
    - **A:** 
	    - Set `--log-opt max-size` and `--log-opt max-file` on every container, or configure defaults in `/etc/docker/daemon.json`. 
	    - Monitor `docker system df` with alerts at 80% capacity. 
	    - Run `docker system prune` in automation for dangling objects. 
	    - Never use the container writable layer for persistent data.
        

---

## 7.9.7 Flashcards

Table

|Q|A|
|:--|:--|
|First command to check a failed container?|`docker ps -a`|
|What exit code means command not found?|`127`|
|What exit code means OOM kill?|`137`|
|What exit code means SIGABRT?|`134`|
|What tool shows if something external stopped a container?|`docker events`|
|What tool shows resource pressure?|`docker stats`|
|What tool shows filesystem changes?|`docker diff`|
|What tool traces kernel-level blocking?|`strace`|
|Default bridge network supports DNS names?|No|
|How to fix unrotated log disk usage?|`--log-opt max-size` and `--log-opt max-file`|

---

## 7.9.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Systematic workflow|Reduces MTTR and prevents guesswork|
|Exit code diagnosis|Immediate categorization of failure type|
|`docker events`|Distinguishes human error from system failure|
|`docker stats` + limits|Prevents cascading resource exhaustion|
|Log rotation|Prevents disk-full outages|
|Custom bridge networks|Required for reliable service discovery|
|`strace` for silent hangs|Last-resort tool for unlogged failures|
|Runbooks|Documented procedures for on-call engineers|

---

## 7.9.9 Kubernetes Bridge

Table

|Docker Pattern|Kubernetes Equivalent|
|:--|:--|
|`docker ps -a` + exit code|`kubectl get pods`, `kubectl describe pod`|
|`docker logs`|`kubectl logs`|
|`docker events`|`kubectl get events`, `kubectl describe pod` events|
|`docker stats`|`kubectl top pod`|
|`docker exec`|`kubectl exec`|
|`strace` on node|`kubectl debug node` or privileged debug pod|
|Restart loop|`CrashLoopBackOff` pod status|
|OOM kill|Pod status `OOMKilled`|
|Disk full from logs|Node disk pressure, log rotation at runtime level|

---

## 7.9.10 Lesson Complete — Chapter 7 Summary

**All 9 lessons covered:**

Table

|Lesson|Topic|Key Tool|
|:--|:--|:--|
|7.1|Container Logs|`docker logs`, log drivers, rotation|
|7.2|Executing Commands|`docker exec`, `nsenter`|
|7.3|Inspecting State|`docker inspect`, `docker top`, `docker diff`, `docker export`|
|7.4|Network Debugging|`docker network inspect`, DNS, connectivity tests|
|7.5|Resource & Performance|`docker stats`, `--memory`, `--cpus`, `docker system df`|
|7.6|Tracing System Calls|`strace`, `perf`|
|7.7|Core Dumps & Crashes|`--ulimit core=-1`, `gdb`|
|7.8|Docker Events|`docker events`, filtering, audit trail|
|7.9|Troubleshooting Scenarios|Systematic workflow, common patterns|

**What the book wants you to know:**

- Build a systematic debugging habit: inspect → logs → events → stats → exec → trace
    
- Exit codes tell the story before logs do
    
- Not everything is visible from inside the container — host-level tools are essential
    
- Prevent failures with resource limits, log rotation, and proper networking


---
---

