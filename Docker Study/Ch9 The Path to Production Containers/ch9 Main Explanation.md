# 📘 Chapter 9: The Path to Production Containers

---

## 9.0 What This Chapter Covers

Table

| Lesson | Topic                           | What You'll Learn                                                               |
| :----- | :------------------------------ | :------------------------------------------------------------------------------ |
| 9.1    | **Production-Ready Images**     | Multi-stage builds, minimal base images, `.dockerignore`, image size            |
| 9.2    | **Image Security & Scanning**   | CVE scanning, Distroless/Alpine, secrets management, signing                    |
| 9.3    | **Registry & Tagging Strategy** | Immutable tags, private registries, never use `:latest`                         |
| 9.4    | **Runtime Hardening**           | Non-root users, read-only filesystems, capability dropping, `no-new-privileges` |
| 9.5    | **CI/CD Integration**           | Build pipelines, automated testing, scan gates, GitOps                          |
| 9.6    | **Observability in Production** | Structured logging, metrics, health checks, tracing                             |
| 9.7    | **Security Deep Dive**          | seccomp, AppArmor/SELinux, rootless containers, supply chain                    |

---

## 9.1 Why This Chapter Matters for Your Project

You've already built, debugged, and composed containers. This chapter answers the question: **"How do I deploy this without getting fired?"**

Table

|What You Did in Development|What Production Demands|
|:--|:--|
|`python:3.11` full image (900MB)|`python:3.11-slim` or Distroless (120MB)|
|Ran as `root` inside container|Run as unprivileged user|
|Writable filesystem everywhere|Read-only root with `tmpfs` for temp data|
|Tagged everything `:latest`|Immutable tags with git SHA + semver|
|No vulnerability scanning|Block CI on CRITICAL/HIGH CVEs|
|Hardcoded secrets in env vars|Secrets injected at runtime, scanned out of images|
|Logs to files inside container|Logs to stdout, collected by aggregator|

This chapter transforms your **working** container into a **production-grade** artifact.

---

## 9.2 Key Concepts You'll Learn

yaml

```yaml
# The Production Container Checklist
image:
  base: minimal          # alpine, slim, or distroless
  size: < 200MB         # multi-stage build
  user: nonroot         # UID > 1000
  tag: immutable        # 1.2.3-sha-abc123, never 'latest'

security:
  scan: required        # trivy, docker scan, snyk
  read_only: true       # root filesystem
  capabilities: dropped # cap_drop: [ALL]
  no_new_privs: true    # prevent privilege escalation

runtime:
  logs: stdout          # structured JSON
  metrics: exposed      # /metrics endpoint
  healthcheck: defined  # docker/k8s health probe
  resources: limited    # memory + CPU limits
```

---

## 9.3 Connection to Your Troubleshooting Challenges

Your Phase 4 and Chapter 7 debugging maps directly to production hardening:

Table

|Problem You Hit|Chapter 9 Hardening Lesson|
|:--|:--|
|Container too large, slow pulls|Multi-stage builds + slim base images|
|`Permission denied` errors|Proper `USER` directives and file ownership|
|Secrets visible in `docker inspect`|Runtime secrets, not build-time `ARG`|
|Container restarted but state lost|Read-only filesystems force stateless design|
|Logs filled disk|stdout logging + external aggregation|
|OOM kills|Resource limits as guardrails, not afterthoughts|

---

## 9.4 Suggested Study Approach

Table

|Step|Action|Time|
|:--|:--|:--|
|1|Compare your dev Dockerfile vs. a hardened production version|20 min|
|2|Scan your current images with Trivy or `docker scan`|20 min|
|3|Rebuild your Flask app with `python:3.11-slim` + non-root user|30 min|
|4|Add read-only filesystem and `cap_drop: [ALL]` to your Compose|20 min|
|5|Tag your images with semver + git SHA, never `latest`|10 min|

---

## 9.5 Quick Preview: The Production Mindset Shift

**Development mindset:** _"Does it run?"_

**Production mindset:** _"Can it survive an attacker, a traffic spike, a disk fill, and a teammate leaving — all at 3 AM?"_

The book teaches five shifts:

Table

|#|Mindset Shift|
|:--|:--|
|1|**Small is secure** — Every MB and every package is attack surface|
|2|**Immutable is reproducible** — Tags should point to the same bits forever|
|3|**Least privilege** — If the container doesn't need it, remove it|
|4|**Observability by design** — You can't debug what you can't see|
|5|**Shift left on security** — Scan at build time, not after deployment|

---

## 9.6 What Comes After Chapter 9

Table

|Chapter|Topic|Your Project Connection|
|:--|:--|:--|
|10|Docker Compose|Multi-container local development (already covered)|
|11|Docker Swarm|Native clustering and service orchestration|
|12|Kubernetes|Production-grade container orchestration at scale|
|13|Security Deep Dive|seccomp, AppArmor, capabilities, rootless Docker|

---
---

# 📘 Chapter 9 — Lesson 9.1: Production-Ready Images [V1]

_Synthesized from standard Docker production practices aligned with the chapter title._

---

## 9.1.1 Three-Level Summary

### ⏱️ 30 Seconds

> Taking a container to production means more than `docker run`.
> It requires :
> 	- small images, 
> 	- secure images, 
> 	- automated builds, 
> 	- vulnerability scanning, 
> 	- proper tagging, 
> 	- and runtime hardening — 
> 	- read-only filesystems, 
> 	- non-root users, 
> 	- and dropped capabilities.

### ⏱️ 5 Minutes

> Production containers are a supply chain artifact ==حاويات الإنتاج تُعد أحد مخرجات سلسلة توريد البرمجيات==. 
> The path starts with optimizing the image: multi-stage builds to reduce attack surface, distroless or minimal base images to shrink size, and `.dockerignore` to prevent leaking secrets. Before deployment, scan images for CVEs using `docker scan` or Trivy. Push immutable, tagged images to a registry — never use `:latest` in production. At runtime, enforce least privilege: run as a non-root user (`USER`), make the filesystem read-only (`read_only: true`), drop unnecessary capabilities (`cap_drop`), and avoid privileged mode. The book likely ties this together as a pipeline: code → build → scan → sign → push → deploy → monitor.


#### ما المقصود بـ "Supply Chain" هنا؟

لا يقصد سلسلة توريد البضائع، وإنما **Software Supply Chain**، أي رحلة البرنامج منذ كتابة الكود حتى تشغيله في الإنتاج.

مثلاً:
```
Developer writes code
        │
        ▼
Git Push
        │
        ▼
CI Pipeline
        │
        ▼
Run Tests
        │
        ▼
Build Docker Image
        │
        ▼
Scan Image
        │
        ▼
Push to Registry
        │
        ▼
Deploy to Kubernetes
```

في هذه السلسلة، **Docker Image** (ومن ثم الحاويات التي تُشغَّل منها) هي **Artifact** ناتج عن عملية البناء، وليست شيئًا يُبنى أو يُعدَّل مباشرة على خادم الإنتاج

#### لماذا استخدم كلمة Artifact؟

لأن أفضل الممارسات تقول:

- ❌ لا تدخل إلى خادم الإنتاج وتثبت البرامج يدويًا.
- ❌ لا تعدّل الحاوية بعد تشغيلها.
- ✅ ابنِ صورة Docker مرة واحدة في الـ CI.
- ✅ اختبرها.
- ✅ افحصها أمنيًا.
- ✅ انشر **نفس الصورة** إلى الإنتاج.

لذلك تُعتبر صورة Docker (والحاويات الناتجة عنها) **Artifact** من الـ CI/CD Pipeline.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

A Dockerfile that works on your laptop is often unsafe, bloated, and unready for production. 
The "path" is the transformation from **development convenience** to **production hardening**.

#### Image Optimization

**Multi-stage builds** (covered earlier, but critical here):

dockerfile

```dockerfile
FROM golang:1.21 AS builder
WORKDIR /app
COPY . .
RUN go build -o myapp

FROM gcr.io/distroless/static-debian12
COPY --from=builder /app/myapp /myapp
USER nonroot:nonroot
ENTRYPOINT ["/myapp"]
```

**Why this matters for production:**

- Smaller images = faster pulls, less disk, smaller attack surface
    
- No compiler tools in final image = harder for attackers to compile exploits
    
- Distroless images have no shell — `docker exec` attacks are harder
    

**`.dockerignore` is a security tool:**

plain

```plain
.env
.git
*.pem
*.key
node_modules
__pycache__
```

#### Vulnerability Scanning

bash

```bash
# Docker Hub integration (requires login)
docker scan myapp:1.0.0

# Or use Trivy (open source, industry standard)
trivy image myapp:1.0.0
```

**What to do with scan results:**

- Fail CI builds on CRITICAL/HIGH CVEs (==Common Vulnerabilities and Exposures==) ==**الثغرات الأمنية والتعرّضات الشائعة**.==
	> [[Studying_DevOps/Docker Study/Ch9 The Path to Production Containers/ch9 Related Side Reading#[1.] CVEs|What is CVEs?]]
- Establish a base image update cadence (monthly minimum) ==**ضع جدولًا منتظمًا لتحديث الصور الأساسية (Base Images)، بحيث يتم التحديث مرة واحدة على الأقل كل شهر.**==
```
لماذا يجب تحديثها؟

لأنها تحتوي على:

- نظام تشغيل (مثل Alpine أو Ubuntu)
- مكتبات النظام
- OpenSSL
- glibc
- Python أو Node.js
- أدوات أخرى

بمرور الوقت تُكتشف ثغرات أمنية (CVEs) في هذه المكونات.
```


- Use `alpine` or `distroless` to reduce CVE count vs. full Ubuntu
    

#### Registry & Tagging Strategy

**Never use `:latest` in production:**

yaml

```yaml
# Bad
image: myapp:latest

# Good
image: myapp:1.2.3-sha-abc123
```

**Why:** `latest` is mutable. Today's `latest` is different from yesterday's. Production deployments must be **immutable and reproducible**.

**Tagging schema:**

- `1.2.3` — semantic version
    
- `1.2.3-sha-abc123` — version + git short SHA
    
- `1.2.3-20260721` — version + build date
    

#### Runtime Hardening

**Non-root user:**

dockerfile

```dockerfile
RUN addgroup -S appgroup && adduser -S appuser -G appgroup
USER appuser
```

**Read-only root filesystem:**

yaml

```yaml
services:
  api:
    image: myapp:1.2.3
    read_only: true
    tmpfs:
      - /tmp
      - /var/run
```

**Drop capabilities:**

yaml

```yaml
services:
  api:
    cap_drop:
      - ALL
    cap_add:
      - NET_BIND_SERVICE  # Only if binding to ports < 1024
```

**No privileged mode:**

yaml

```yaml
services:
  api:
    privileged: false  # Never true in production
```

**Security options:**

yaml

```yaml
services:
  api:
    security_opt:
      - no-new-privileges:true
```

---

## 9.1.2 Analogy Engine

> **A production container is like a Formula 1 car vs. your daily driver.**
> 
> Your daily driver (dev container) has comfy seats, a sound system, GPS, and cupholders — everything you might want. The F1 car (production container) has none of that. It has exactly what it needs to go fast and survive the race: a roll cage, fire suppression, and a helmet requirement for the driver. Every extra part is weight and risk. You don't drive the F1 car to the grocery store, and you don't race the daily driver.

---

## 9.1.3 Three-Level Explanation

### 🟢 Beginner

Production containers should be small, use specific version tags (not `latest`), and run as non-root. Scan your images for vulnerabilities before deploying. Use read-only filesystems where possible.

### 🟡 Intermediate

Multi-stage builds separate compile-time dependencies from runtime. Distroless images remove shells and package managers, shrinking the attack surface. Tag images with both semantic versions and git SHAs for traceability. In Compose or Kubernetes, use `securityContext` / `cap_drop` / `read_only` to enforce hardening. Scanning should be automated in CI — block deployments with critical CVEs.

### 🔴 Production

- The "path to production" is a supply chain: 
	- source code → reproducible build → vulnerability scan → signed artifact → immutable registry tag → hardened runtime. 
- Each step must be auditable. 
- Use ***cosign*** or **Docker Content Trust** for image signing.  [[Studying_DevOps/Docker Study/Ch9 The Path to Production Containers/ch9 Related Side Reading#[2.] What is `cosign`?|What is `cosign`]] , [[Studying_DevOps/Docker Study/Ch9 The Path to Production Containers/ch9 Related Side Reading#[3.] What is `Docker Content Trust` | What is `Docker Content Trust`?]]
- Implement admission controllers (OPA/Kyverno in Kubernetes) to reject pods that run as root, use `:latest`, or lack resource limits. 
- The book's core message: convenience and security are in tension — production chooses security.

---

## 9.1.4 Hands-On Lab: Hardening a Container for Production

_Estimated time: 30–40 minutes_

### Step 1: Build a Fat Image

bash

```bash
mkdir ~/prod-lab && cd ~/prod-lab
```

**`Dockerfile.fat`:**

dockerfile

```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

**`app.py`:**

Python

```python
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

**`requirements.txt`:**

plain

```plain
flask
```

Build and check size:

bash

```bash
docker build -f Dockerfile.fat -t myapp:fat .
docker images myapp:fat
# Likely ~900MB+
```

### Step 2: Build a Hardened Image

**`Dockerfile.prod`:**

dockerfile

```dockerfile
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-slim
WORKDIR /app

# Create non-root user
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

# Copy from builder
COPY --from=builder /root/.local /home/appuser/.local
COPY app.py .
RUN chown -R appuser:appgroup /app

# Set environment and user
ENV PATH=/home/appuser/.local/bin:$PATH
USER appuser

# Read-only hint (enforced at runtime)
EXPOSE 5000
CMD ["python", "app.py"]
```

Build and compare:

bash

```bash
docker build -f Dockerfile.prod -t myapp:prod .
docker images myapp:prod
# Likely ~150MB — 6x smaller
```

### Step 3: Scan for Vulnerabilities

If you have Docker Hub login:

bash

```bash
docker scan myapp:fat
docker scan myapp:prod
```

Or install Trivy:

bash

```bash
# Install Trivy (Ubuntu/Debian)
sudo apt-get install -y trivy  # or download binary

trivy image myapp:fat
trivy image myapp:prod
```

**Observe:** The fat image has significantly more CVEs.

### Step 4: Runtime Hardening with Compose

**`compose.prod.yaml`:**

yaml

```yaml
services:
  api:
    image: myapp:prod
    ports:
      - "5000:5000"
    read_only: true
    user: "999:999"  # appuser UID:GID
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    tmpfs:
      - /tmp
```

Run:

bash

```bash
docker compose -f compose.prod.yaml up -d
curl http://localhost:5000
```

### Step 5: Verify Hardening

bash

```bash
# Check user
docker compose -f compose.prod.yaml exec api id
# Output: uid=999(appuser) gid=999(appgroup)

# Check if filesystem is read-only
docker compose -f compose.prod.yaml exec api touch /app/test
# Should fail: Read-only file system

# Check capabilities
docker compose -f compose.prod.yaml exec api capsh --print
# Should show empty bounding set
```

### Cleanup

bash

```bash
docker compose -f compose.prod.yaml down
docker rmi myapp:fat myapp:prod
cd ~ && rm -rf ~/prod-lab
```

---

## 9.1.5 Troubleshooting Scenario

**Scenario:** Your production container fails to start with `Error: EACCES: permission denied, open '/app/logs/server.log'`.

**Debug walkthrough:**

1. **Check if filesystem is read-only**
    
    yaml
    
    ```yaml
    read_only: true
    ```
    
    If yes, the app cannot write to `/app`.
    
2. **Fix options:**
    
    - Write logs to `/tmp` (mounted as `tmpfs`)
        
    - Use a named volume for writable data:
        
        yaml
        
        ```yaml
        volumes:
          - app_logs:/app/logs
        ```
        
    - Or remove `read_only: true` (less secure)
        
3. **Better fix:** Configure the app to log to stdout instead of files. This is the 12-factor approach and works perfectly with Docker log drivers.
    

---

## 9.1.6 Interview Questions

### 🟢 Junior

- **Q:** Why shouldn't you use the `:latest` tag in production?
    
    - **A:** It's mutable — the image it points to can change, making deployments non-reproducible.
        
- **Q:** What does running a container as non-root prevent?
    
    - **A:** If an attacker escapes the container, they have limited privileges on the host.
        

### 🟡 Mid-Level

- **Q:** What is a multi-stage build and why is it good for production?
    
    - **A:** It separates build dependencies from runtime. The final image contains only the compiled artifact, reducing size and attack surface.
        
- **Q:** What does `read_only: true` do, and how do you handle apps that need to write files?
    
    - **A:** It makes the root filesystem read-only. Use `tmpfs` mounts for temporary data or named volumes for persistent data. Better yet, write to stdout/stderr.
        

### 🔴 Senior

- **Q:** Describe a complete supply chain from `git push` to production deployment.
    
    - **A:** Git push triggers CI → checkout code → run tests → build image with semantic version + git SHA → scan for CVEs → sign image with cosign → push to private registry → CD pulls signed image → deploy to staging → run smoke tests → promote to production with immutable tag. Runtime enforces: non-root, read-only root, dropped capabilities, no-new-privileges, resource limits.
        
- **Q:** An image scan shows 50 CVEs in `python:3.11` but only 3 in `python:3.11-slim`. Why?
    - **A:** The full image includes compilers, system tools, and extra packages that increase the attack surface. The slim image removes many of these, reducing the number of vulnerable components.
        

---

## 9.1.7 Flashcards

Table

|Q|A|
|:--|:--|
|What tag should you never use in production?|`latest`|
|What Dockerfile instruction sets the runtime user?|`USER`|
|What Compose key makes the root filesystem read-only?|`read_only: true`|
|What key drops all Linux capabilities?|`cap_drop: [ALL]`|
|What does `no-new-privileges:true` prevent?|Processes from gaining additional privileges|
|What is the purpose of multi-stage builds in production?|Smaller images, reduced attack surface|
|What tool scans Docker images for CVEs?|`docker scan`, Trivy, Clair|
|Why are distroless images secure?|No shell, no package manager, minimal attack surface|
|What file prevents secrets from entering the build context?|`.dockerignore`|
|What is the 12-factor logging standard?|Log to stdout/stderr, not files|

---

## 9.1.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Multi-stage builds|Essential for small, secure images|
|Distroless/slim base images|Minimize CVE count|
|`.dockerignore`|Prevents secret leakage in build context|
|Immutable tags|Reproducible deployments|
|Vulnerability scanning|Gate in CI/CD pipeline|
|Non-root user|Host security boundary|
|Read-only root fs|Prevents runtime tampering|
|Capability dropping|Principle of least privilege|
|Image signing|Supply chain integrity|

---

## 9.1.9 Kubernetes Bridge

Table

|Docker Compose / Dockerfile|Kubernetes|
|:--|:--|
|`USER`|`securityContext.runAsUser`|
|`read_only: true`|`securityContext.readOnlyRootFilesystem`|
|`cap_drop: [ALL]`|`securityContext.capabilities.drop: [ALL]`|
|`no-new-privileges`|`securityContext.allowPrivilegeEscalation: false`|
|`privileged: false`|`securityContext.privileged: false`|
|Image scanning|Admission controllers (Kyverno, OPA Gatekeeper)|
|Immutable tags|Pod spec `imagePullPolicy: IfNotPresent` + specific tag|

---

## 9.1.10 Lesson Complete

**What this chapter wants you to know:**

- Production containers are hardened, scanned, and immutable
    
- Small images are secure images
    
- Runtime hardening (non-root, read-only, capabilities) is non-negotiable
    
- The path is a pipeline: build → scan → sign → deploy
    

---
---

# 📘 Chapter 9 — Lesson 9.1: Production-Ready Images [V2]

_Main content: Hardening, scanning, and optimizing container images. Book content woven in as conceptual foundation._

---

## 9.1.1 Three-Level Summary

### ⏱️ 30 Seconds

> Production images must be small, secure, and immutable. Use multi-stage builds to discard compilers, minimal base images to reduce CVEs, and `.dockerignore` to prevent secret leakage. Scan everything before it reaches a registry. Never use `:latest`.

### ⏱️ 5 Minutes

> A production container image is a supply-chain artifact, not just a runnable package. The book frames this as the modern "shipping container" — a standardized, executable box that machinery can move without caring what's inside. But standardization is only the start. The image must also be **hardened**: multi-stage builds separate build-time dependencies from runtime, reducing size and attack surface. Minimal bases (`alpine`, `slim`, `distroless`) contain fewer packages, which means fewer CVEs. `.dockerignore` prevents secrets from entering the build context. Vulnerability scanning (Trivy, Docker Scan) gates the pipeline. Immutable tags (`1.2.3-sha-abc123`) guarantee reproducibility. The book's 4-step progression (local → CI → registry → deploy) and 3 requirements (repeatable, configurable, executable) explain _why_ we do this: the image is the artifact that travels through that pipeline, and it must survive each step intact.

### ⏱️ 30 Minutes (Full Breakdown)

#### The Core Problem: Your Dev Image is a Security Disaster

A typical development image:

dockerfile

```dockerfile
FROM python:3.11          # 900MB+, hundreds of packages
WORKDIR /app
COPY . .                  # Often copies .env, .git, secrets
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
```

**What's wrong:**

- **Massive attack surface:** `python:3.11` includes compilers, dev tools, and system packages you don't need in production.
    
- **Secret leakage:** `COPY . .` grabs `.env`, `.git`, `*.pem` — and even if you `RUN rm .env` later, it lives forever in the layer history.
    
- **No reproducibility:** If you tag it `:latest`, today's build is different from yesterday's.
    
- **No verification:** You have no idea how many CVEs are inside until an attacker finds them.
    

#### The Solution: Hardening the Executable Artifact

The book calls the container image an **"executable artifact"** — the standardized package that the deployment pipeline delivers. We treat that artifact as something that must be **minimal, scanned, and immutable**.

---

**1. Multi-Stage Builds: Discard the Build Tools**

dockerfile

```dockerfile
# Stage 1: Build
FROM golang:1.21 AS builder
WORKDIR /app
COPY . .
RUN go build -o myapp

# Stage 2: Runtime — only the binary
FROM gcr.io/distroless/static-debian12
COPY --from=builder /app/myapp /myapp
USER nonroot:nonroot
ENTRYPOINT ["/myapp"]
```

**Why this works:**

- Compilers, git, and curl don't ship to production.
    
- The final image contains exactly one executable and its runtime dependencies.
    
- Even if an attacker escapes the app, there's no shell to exploit.
    

---

**2. Minimal Base Images: Fewer Packages = Fewer CVEs**

Table

|Base Image|Size|CVE Count|Production Fit|
|:--|:--|:--|:--|
|`python:3.11`|~900MB|Very High|Development only|
|`python:3.11-slim`|~120MB|Medium|Good default|
|`python:3.11-alpine`|~60MB|Low|Size-optimized|
|`distroless`|~50MB|Very Low|Maximum hardening|

**Tradeoff note:** `alpine` uses `musl libc`, which can break some Python wheels. `slim` uses standard `glibc` and is the safest default for most teams.

---

**3. `.dockerignore`: The First Line of Defense**

plain

```plain
.env
.env.*
*.pem
*.key
secrets/
credentials.json
__pycache__/
*.pyc
.git/
```

**The book's layer history reality:** Docker images are immutable stacks of layers. If a secret enters layer 3, it stays there forever — even if you delete it in layer 4. Anyone with image access can extract it:

bash

```bash
docker save myapp -o myapp.tar
# Extract layer tarballs and grep for secrets
```

`.dockerignore` ensures sensitive files never enter the build context, so they can never be accidentally `COPY`'d.

---

**4. Vulnerability Scanning: Gate the Pipeline**

bash

```bash
# Scan before push
trivy image myapp:1.0.0

# Or Docker Hub integration
docker scan myapp:1.0.0
```

**What scanners check:**

- OS packages (`dpkg`, `rpm`, `apk`) against CVE databases
    
- Language packages (`pip`, `npm`, `gem`) against advisory databases
    
- Exposed secrets in layers
    

**CI gate:** Fail builds on CRITICAL or HIGH CVEs. The book's DevOps pipeline section (page 231) emphasizes that only **passed builds** ship to the registry.

---

**5. Immutable Tagging: Never Use `:latest`**

The book stresses that the registry is the **interchange point** between builds and deployments. That interchange only works if the artifact is trustworthy.

Table

|Tag|Safe?|Why|
|:--|:-:|:--|
|`myapp:latest`|❌ No|Mutable — changes without warning|
|`myapp:1.2.3`|✅ Better|Semantic version, but can be overwritten|
|`myapp:1.2.3-sha-abc123`|✅ Best|Version + git SHA = truly immutable|
|`myapp:1.2.3@sha256:def...`|✅ Best|Digest pinning prevents any mutation|

The book's pipeline (page 232) explicitly warns: _"Always pass the precise Docker tag... If you always use `latest`, then you won’t be able to guarantee that another job has not moved that tag just after your build was kicked off."_

---

**6. The Book's Framing: Where This Fits in Production**

![[Screenshot 2026-07-21 at 12.21.41 PM.png]]

The book describes a **concern stack** (Figure 9-1, page 221). Docker handles the bottom layers; the platform (K8s/Swarm) handles the top. **Packaging and Delivery** is the layer where your hardened image lives.

The book's 3 requirements for any production system:

1. **Repeatable** → Immutable tags + Dockerfile in Git
    
2. **Configurable** → Env vars at runtime, not secrets in image
    
3. **Executable** → The hardened image itself
    

The book's 4-step progression:

1. Local build/test → You iterate on the Dockerfile
    
2. CI build → The hardened image is built and scanned
    
3. Push to registry → Only clean images enter
    
4. Deploy → Orchestrator pulls the immutable tag
    

Your hardening work happens in steps 1 and 2. If you skip it, step 4 deploys a vulnerable, bloated container.

---

## 9.1.2 Analogy Engine

> **A hardened image is like a Formula 1 car.**
> 
> Your daily driver (dev container) has comfy seats, a sound system, GPS, and cupholders. The F1 car (production container) has none of that. It has exactly what it needs to go fast and survive the race: a roll cage, fire suppression, and a helmet requirement for the driver. Every extra part is weight and risk. You don't drive the F1 car to the grocery store, and you don't race the daily driver.

> **The book's shipping container analogy explains the "why."**
> 
> Before Docker, every app was a different shape — a Ruby app needed RVM, a Java app needed a specific JDK, a Python app needed virtualenv. Deploying them together was like loading a ship with barrels, crates, and loose grain. Docker makes every app the same shape: a container. The crane (orchestrator) doesn't care if it's a database or a web server — it just moves the box. **But the box itself must be sturdy enough to survive the voyage.**

---

## 9.1.3 Three-Level Explanation

### 🟢 Beginner

Production images should be small, use specific version tags (not `latest`), and run as non-root. Scan your images for vulnerabilities before deploying. Use `.env` files that are gitignored and injected at runtime — never put passwords in the Dockerfile.

### 🟡 Intermediate

Multi-stage builds separate compile-time dependencies from runtime. Distroless images remove shells and package managers, shrinking the attack surface. Tag images with both semantic versions and git SHAs for traceability. The book's layer history reality means deleted files are still recoverable — use `.dockerignore` to prevent secrets from entering the context. In CI, scan with Trivy and fail the pipeline on CRITICAL/HIGH CVEs.

### 🔴 Production

The image is a supply-chain artifact. Implement defense-in-depth: (1) `.dockerignore` prevents secrets in context, (2) multi-stage builds discard build tools, (3) base images are pinned by digest, (4) scanning gates the registry push, (5) immutable tags guarantee reproducibility. The book's platform stack (Figure 9-1) shows that Docker handles packaging/delivery, but the orchestrator handles scheduling and service discovery. Your job is to ensure the artifact handed to the orchestrator is hardened. Sign images with cosign or Docker Content Trust to prevent tampering in transit.

---

## 9.1.4 Hands-On Lab: Hardening the Executable Artifact

_Estimated time: 35–45 minutes_

### Part A: Build a "Traditional" Dev Image

bash

```bash
mkdir ~/ch9-prod-lab && cd ~/ch9-prod-lab
```

**`Dockerfile.dev`:**

dockerfile

```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

**`requirements.txt`:**

txt

```txt
flask
```

**`app.py`:**

Python

```python
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

**Fake secret to test leakage:**

bash

```bash
echo "DB_PASSWORD=supersecret123" > .env
```

Build:

bash

```bash
docker build -f Dockerfile.dev -t myapp:dev .
docker images myapp:dev
# Note the size (~900MB)
```

### Part B: Prove Secret Leakage (The Book's Layer History)

bash

```bash
docker save myapp:dev -o myapp-dev.tar
mkdir extract && tar -xf myapp-dev.tar -C extract

# Find which layer contains .env
cd extract
for layer in */layer.tar; do
  tar -tf "$layer" | grep -q ".env" && echo "LEAKED in: $layer"
done
cd ..
```

**Result:** `.env` is permanently embedded in a layer tarball.

### Part C: Build the Hardened Production Image

**`.dockerignore`:**

Text

```text
.env
.env.*
*.pem
*.key
secrets/
__pycache__/
*.pyc
.git/
Dockerfile.dev
```

**`Dockerfile.prod`:**

dockerfile

```dockerfile
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-slim
WORKDIR /app

RUN groupadd -r appgroup && useradd -r -g appgroup appuser

COPY --from=builder /root/.local /home/appuser/.local
COPY app.py .
RUN chown -R appuser:appgroup /app

ENV PATH=/home/appuser/.local/bin:$PATH
USER appuser

EXPOSE 5000
CMD ["python", "app.py"]
```

Build and compare:

bash

```bash
docker build -f Dockerfile.prod -t myapp:1.0.0-sha-$(git rev-parse --short HEAD 2>/dev/null || echo "abc123") .
docker images | grep myapp
```

**Observe:**

- Size dropped from ~900MB to ~120MB
    
- `.env` is excluded by `.dockerignore`
    
- Image runs as `appuser`, not root
    

### Part D: Scan (If Trivy Available)

bash

```bash
# Install if needed: https://github.com/aquasecurity/trivy/releases
trivy image myapp:dev
trivy image myapp:1.0.0-sha-*
```

**Observe:** The dev image has significantly more CVEs.

### Part E: Simulate the Book's Pipeline

bash

```bash
# Step 2: CI build (we just did it)
# Step 3: Tag for registry (immutable)
docker tag myapp:1.0.0-sha-abc123 localhost:5000/myapp:1.0.0-sha-abc123

# Step 4: Deploy
docker run -d --name prod-app -p 5000:5000 myapp:1.0.0-sha-abc123
curl http://localhost:5000
docker inspect prod-app --format='{{.Config.User}}'
# Output: appuser
```

### Cleanup

bash

```bash
docker stop prod-app && docker rm prod-app
docker rmi myapp:dev myapp:1.0.0-sha-abc123 localhost:5000/myapp:1.0.0-sha-abc123 2>/dev/null
rm -rf ~/ch9-prod-lab
```

---

## 9.1.5 Troubleshooting Scenario

**Scenario:** Your CI pipeline builds a `python:3.11-alpine` image, but the app crashes with `ImportError: cannot import name '...' from 'cryptography'`. The dev image (`python:3.11`) works fine.

**Debug walkthrough:**

1. **Alpine uses `musl libc`, not `glibc`** Some Python wheels with C extensions are compiled against `glibc` and fail on Alpine.
    
2. **Fix options:**
    
    - Switch to `python:3.11-slim` (glibc-compatible, still small)
        
    - Or install Alpine build deps and compile from source:
        
        dockerfile
        
        ```dockerfile
        FROM python:3.11-alpine
        RUN apk add --no-cache gcc musl-dev libffi-dev openssl-dev
        RUN pip install cryptography
        ```
        
3. **The book's advice:** Standardize on one mechanism. Don't mix Alpine and Debian-based images in the same environment — it creates confusion.
    

---

## 9.1.6 Interview Questions

### 🟢 Junior

- **Q:** Why shouldn't you use the `:latest` tag in production?
    
    - **A:** It's mutable — the image it points to can change, making deployments non-reproducible. The book warns that another build job might move the tag right after yours.
        
- **Q:** What does `.dockerignore` do for security?
    
    - **A:** It prevents sensitive files from being included in the Docker build context, so they can't be accidentally copied into the image.
        

### 🟡 Mid-Level

- **Q:** What is a multi-stage build and why is it good for production?
    
    - **A:** It separates build dependencies from the runtime image. The final image only contains the compiled artifact, reducing size and attack surface.
        
- **Q:** A developer says: "I ran `rm secret.txt` in the Dockerfile, so the secret is gone." Is this correct?
    
    - **A:** No. Docker images are layered and immutable. The `rm` creates a new layer that hides the file, but the original layer with the file still exists. Anyone can extract it using `docker save` and layer inspection.
        

### 🔴 Senior

- **Q:** The book describes Docker's role in production as handling packaging and delivery, while the platform handles scheduling and service discovery. How does your image hardening strategy interact with the platform?
    
    - **A:** Docker produces the hardened artifact; the platform orchestrates it. The image must be small enough for fast pulls across the cluster, signed for integrity verification by admission controllers, and free of secrets so the platform's secret injection (K8s Secrets, Vault) is the single source of truth. Hardening happens at the Docker layer; distribution and runtime enforcement happen at the platform layer.
        
- **Q:** Describe the complete supply chain from `git push` to production deployment using the book's 4-step progression plus hardening gates.
    
    - **A:** (1) Local: Developer writes Dockerfile with multi-stage build and `.dockerignore`. (2) CI: Build server builds image, runs tests by overriding CMD (`docker run ... /opt/app/test.sh`), scans with Trivy. (3) Registry: Only passed builds are tagged with immutable version+SHA and pushed. (4) Deploy: Orchestrator pulls signed image by digest, injects runtime config via env vars, and enforces security context (non-root, read-only). The book emphasizes testing the exact image that ships — no separate "test build."
        

---

## 9.1.7 Flashcards

Table

|Q|A|
|:--|:--|
|What tag should you never use in production?|`latest`|
|What file prevents secrets from entering the build context?|`.dockerignore`|
|Why is `rm secret.txt` in Dockerfile insecure?|The file remains in previous layer history|
|What is the purpose of multi-stage builds?|Discard build tools, ship only runtime artifacts|
|What base image has the smallest attack surface?|`scratch` or `distroless`|
|What does Trivy scan for?|OS and language package CVEs|
|What are the book's 3 production requirements?|Repeatable, configurable, executable|
|What is the book's 4-step progression?|Local build → CI build → Registry push → Deploy|
|What does pinning by digest prevent?|Tag mutation attacks|
|Are `ARG` values visible in the final image?|Yes — in `docker history`|

---

## 9.1.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Multi-stage builds|Essential for small, secure images|
|Minimal base images|Reduced CVE count, faster pulls|
|`.dockerignore`|First line of defense against secret leakage|
|Layer history|Immutable — secrets cannot be "deleted"|
|Immutable tags|Reproducible deployments; book's pipeline requirement|
|Vulnerability scanning|Mandatory CI gate|
|Digest pinning|Prevents supply chain tampering|
|Non-root user|Host security boundary|
|The book's 3 requirements|Framework for evaluating any deployment system|

---

## 9.1.9 Kubernetes Bridge

Table

|Docker Hardening|Kubernetes Enforcement|
|:--|:--|
|Minimal image|Same Dockerfile best practice|
|`.dockerignore`|Same build context discipline|
|Immutable tags|Pod `image` field with digest|
|Image scanning|Admission controllers (Kyverno, OPA)|
|Image signing|Cosign verification at admission|
|Non-root user|`securityContext.runAsUser`|
|Read-only root fs|`securityContext.readOnlyRootFilesystem`|
|No secrets in image|`Secret` volumes + external secret operators|

---

## 9.1.10 Lesson Complete

**What you should know:**

- The image is the executable artifact that travels through the deployment pipeline
    
- Harden it with multi-stage builds, minimal bases, `.dockerignore`, and scanning
    
- The book's shipping analogy explains why standardization matters; hardening explains why the box must be sturdy
    
- Immutable tags and the 4-step progression ensure the artifact that reaches production is exactly what was tested
    

---
---

# 📘 Chapter 9 — Lesson 9.2: Runtime Hardening & Resource Limits

_Main content: Securing the running container. Book content woven in as conceptual foundation._

---

## 9.2.1 Three-Level Summary

### ⏱️ 30 Seconds

> Run containers as non-root, drop Linux capabilities, make the root filesystem read-only, and set memory/CPU limits. These are the runtime seatbelts that prevent a compromised or runaway container from destroying the host.

### ⏱️ 5 Minutes

> The book describes Docker's standardized **job control** (`docker start`, `stop`, `kill`, `run`) as the lowest abstraction that makes all applications behave the same way — replacing systemd, init.d, and custom scripts. 
> Above that sit **resource limits**, where Docker's cgroup integration provides fine-grained control that traditional systems achieved only with coarse VM sizing or `ulimit`. 
> 
> We build on this: production hardening means using those primitives to enforce least privilege. Run as a non-root user (`USER` in Dockerfile) so an escaped process has limited host access. Drop all Linux capabilities (`cap_drop: [ALL]`) and add back only the minimum needed. Mount the root filesystem as read-only (`read_only: true`) so attackers or bugs cannot modify system files. Set memory and CPU limits so a runaway process or memory leak triggers a clean OOM kill rather than host instability. The book notes that without resource limits, you can't take advantage of one of Docker's core values: running multiple applications on the same machine without interference.

### ⏱️ 30 Minutes (Full Breakdown)

#### The Book's Foundation: Standardized Job Control

The book places **job control** at the bottom of the production concern stack (Figure 9-1, page 221):
![[Screenshot 2026-07-21 at 12.21.41 PM.png]]
> _"The Docker engine provides a strong set of primitives around job control — for example, `docker container start`, `docker container stop`, `docker container run`, and `docker container kill` — which map to most of the critical steps in the lifecycle of an application."_

**Why this matters for hardening:** 
	- Before Docker, every app had a different init script, different signal handling, and different restart behavior. 
	- Standardized job control means your hardening policies (restart on failure, kill on OOM, graceful shutdown) apply uniformly to every container.

#### The Book's Foundation: Resource Limits

The book continues (page 222):

> _"With Linux containers, you can easily apply a wide set of resource controls to your containers via cgroups... We highly recommend that you take the time to do this once you're comfortable with the needs of your application. If you don't, you won't be able to take advantage of one of the core features of containerized applications: running multiple applications on the same machine, largely without interference."_

**The hardening connection:** Resource limits are not just performance tuning — they are **blast radius containment** ==إنها **منطقة احتواء نطاق الانفجار**.==. A container without a memory limit can consume all host RAM, triggering the kernel OOM killer to target _other_ processes, or causing the host to swap to death.

---

#### Supplemental: The Runtime Hardening Stack

Once the container is running, you need four defensive layers:

Table

| Layer            | Mechanism         | What It Blocks                                    |
| :--------------- | :---------------- | :------------------------------------------------ |
| **Identity**     | Non-root user     | Host privilege escalation if container escapes    |
| **Filesystem**   | Read-only root    | Malware persistence, config tampering             |
| **Capabilities** | `cap_drop: [ALL]` | Abusing kernel privileges (e.g., `CAP_SYS_ADMIN`) |
| **Resources**    | Memory/CPU limits | Denial-of-service on the host                     |

---

**1. Non-Root User: The Identity Boundary**

dockerfile

```dockerfile
# Dockerfile
RUN groupadd -r appgroup && useradd -r -g appgroup appuser
USER appuser
```

**Why:** If an attacker escapes the container namespace, they are `appuser` (UID 999) on the host, not `root` (UID 0). Most host systems have no permissions for UID 999.

**In Compose:**

yaml

```yaml
services:
  api:
    image: myapp:1.0.0
    user: "999:999"
```

---

**2. Read-Only Root Filesystem: The Immutable Runtime**

yaml

```yaml
services:
  api:
    image: myapp:1.0.0
    read_only: true
```

**What breaks:** Any process that tries to write to `/app/logs`, `/tmp`, `/var/run`, or install packages at runtime.

**Fixes:**

- Write logs to stdout (12-factor), not files
    
- Use `tmpfs` for temporary directories:
    
    yaml
    
    ```yaml
    tmpfs:
      - /tmp
      - /var/run
    ```
    
- Use named volumes for legitimate persistent data:
    
    yaml
    
    ```yaml
    volumes:
      - app_logs:/app/logs
    ```
    

---

**3. Capability Dropping: The Privilege Firewall**

Linux capabilities are fine-grained privileges. By default, Docker grants a subset (e.g., `chown`, `dac_override`, `fowner`, `fsetid`, `kill`, `setgid`, `setuid`, `setpcap`, `net_bind_service`, `sys_chroot`). Most apps need **none** of these.

yaml

```yaml
services:
  api:
    cap_drop:
      - ALL
    cap_add:
      - NET_BIND_SERVICE  # Only if binding to ports < 1024
```

**Why:** Even as non-root, a container with `CAP_SYS_ADMIN` can mount filesystems, escape namespaces, and compromise the host. Dropping all and adding back only what's needed is the principle of least privilege.

---

**4. Resource Limits: The Blast Radius Cap**

The book's recommendation to set limits once you know your app:

yaml

```yaml
services:
  api:
    deploy:
      resources:
        limits:
          cpus: '0.50'
          memory: 512M
        reservations:
          cpus: '0.25'
          memory: 256M
```

**What happens when limits are hit:**

- **CPU limit:** Throttled. The app slows down but stays alive.
    
- **Memory limit:** The kernel OOM-kills the container (exit code 137). The host survives.
    

**Without limits:** A memory leak or fork bomb in one container can destabilize the entire host, killing unrelated containers and system processes.

---

## 9.2.2 Analogy Engine

> **The book's job control is like a universal remote for every appliance.**
> 
> Before Docker, every appliance (application) had its own remote (init script) with different buttons. The TV used a power button; the fan used a pull cord; the heater used a dial. Docker gives every appliance the same remote: Play, Pause, Stop, and Kill. Hardening is the security system on that remote — making sure a toddler (attacker) can't press the buttons that open the front door.

> **Resource limits are like circuit breakers in an apartment building.**
> 
> Without circuit breakers, one tenant running a space heater can burn down the whole building. The breaker trips at 15 amps, cutting off that apartment and saving everyone else. Docker's `--memory` limit is the breaker. The OOM killer is the fire marshal who shuts down the overloaded unit.

---

## 9.2.3 Three-Level Explanation

### 🟢 Beginner

Run containers as non-root. Add `read_only: true` to prevent filesystem changes. Drop all capabilities with `cap_drop: [ALL]`. Set memory limits so a runaway container doesn't crash the server.

### 🟡 Intermediate

The book's standardized job control (`docker start/stop/kill`) means every app behaves the same way — you don't need custom init scripts. Resource limits via cgroups are finer-grained than VM sizing. Combine these: use `USER` in Dockerfile to drop root, `read_only: true` to prevent runtime tampering, and `cap_drop` to remove kernel privileges. Use `tmpfs` for directories that need ephemeral writes (`/tmp`, `/var/run`). Set both limits and reservations so the scheduler (Docker Compose locally, K8s in production) knows how much capacity to allocate.

### 🔴 Production

The book notes that without resource limits, you can't safely co-locate multiple apps on one host. In production, hardening is non-negotiable. Implement admission policies (OPA/Kyverno in K8s) that reject pods running as root, without resource limits, or with `privileged: true`. Use `security_opt: [no-new-privileges:true]` to prevent `setuid` binaries from escalating. Monitor OOM kills as a critical alert — they indicate either a resource limit that's too tight or a memory leak that needs fixing. The read-only root filesystem forces developers to architect for statelessness, which is the core of cloud-native design.

---

## 9.2.4 Hands-On Lab: Runtime Hardening

_Estimated time: 30–40 minutes_

### Step 1: Create a Vulnerable Baseline

bash

```bash
mkdir ~/ch9-hardening-lab && cd ~/ch9-hardening-lab
```

**`Dockerfile`:**

dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN pip install flask
COPY app.py .
CMD ["python", "app.py"]
```

**`app.py`:**

Python

```python
from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    user = os.getenv('USER', 'unknown')
    return f"Running as user: {user}\n"

@app.route('/write')
def write():
    try:
        with open('/app/test.txt', 'w') as f:
            f.write('can write')
        return "Write succeeded\n"
    except Exception as e:
        return f"Write failed: {e}\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

**`compose.vulnerable.yaml`:**

yaml

```yaml
services:
  api:
    build: .
    ports:
      - "5000:5000"
```

Run:

bash

```bash
docker compose -f compose.vulnerable.yaml up -d --build
curl http://localhost:5000
# Output: Running as user: root
curl http://localhost:5000/write
# Output: Write succeeded
```

### Step 2: Hardened Compose File

**`compose.hardened.yaml`:**

yaml

```yaml
services:
  api:
    build:
      context: .
      dockerfile: Dockerfile
    image: myapp:hardened
    ports:
      - "5000:5000"
    user: "999:999"
    read_only: true
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    tmpfs:
      - /tmp
    deploy:
      resources:
        limits:
          cpus: '0.50'
          memory: 256M
```

Update `Dockerfile` to create the user:

dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN pip install flask
COPY app.py .
RUN groupadd -r appgroup && useradd -r -g appgroup appuser
USER appuser
CMD ["python", "app.py"]
```

Run:

bash

```bash
docker compose -f compose.hardened.yaml up -d --build
```

### Step 3: Verify Hardening

bash

```bash
# Check user
curl http://localhost:5000
# Output: Running as user: appuser

# Check write is blocked
curl http://localhost:5000/write
# Output: Write failed: [Errno 30] Read-only file system: '/app/test.txt'

# Check capabilities
docker compose -f compose.hardening.yaml exec api capsh --print 2>/dev/null || \
docker compose -f compose.hardened.yaml exec api cat /proc/self/status | grep Cap
# Should show empty or minimal capability set

# Check resources
docker stats $(docker compose -f compose.hardened.yaml ps -q)
# MEM LIMIT should show 256MiB
```

### Step 4: Test Resource Limit

Trigger a memory leak:

bash

```bash
docker compose -f compose.hardened.yaml exec api python -c "
import time
x = []
while True:
    x.append(b'A' * 1024 * 1024)
    time.sleep(0.1)
"
```

Watch in another terminal:

bash

```bash
docker stats $(docker compose -f compose.hardened.yaml ps -q)
```

**Result:** Container hits 256MB and is killed (exit code 137). The host remains stable.

### Cleanup

bash

```bash
docker compose -f compose.vulnerable.yaml down
docker compose -f compose.hardened.yaml down
docker rmi myapp:hardened
cd ~ && rm -rf ~/ch9-hardening-lab
```

---

## 9.2.5 Troubleshooting Scenario

**Scenario:** Your hardened container fails to start with `Error: EACCES: permission denied, open '/app/logs/server.log'`.

**Debug walkthrough:**

1. **Check if filesystem is read-only**
    
    yaml
    
    ```yaml
    read_only: true
    ```
    
    Yes — the app cannot write to `/app`.
    
2. **Check if the app is running as non-root**
    
    yaml
    
    ```yaml
    user: "999:999"
    ```
    
    Yes — even if the directory were writable, the user might not own it.
    
3. **Fix options:**
    
    - **Best:** Configure the app to log to stdout. Docker captures stdout automatically.
        
    - **Alternative:** Add a named volume for logs:
        
        yaml
        
        ```yaml
        volumes:
          - app_logs:/app/logs
        ```
        
    - **Alternative:** Use `tmpfs` if logs are ephemeral:
        
        yaml
        
        ```yaml
        tmpfs:
          - /app/logs
        ```
        
4. **The book's perspective:** The app should be agnostic to where it runs. Logging to stdout means it works the same in Docker Compose, Kubernetes, or a traditional server.
    

---

## 9.2.6 Interview Questions

### 🟢 Junior

- **Q:** Why should containers run as non-root?
    
    - **A:** If an attacker escapes the container, they have limited privileges on the host.
        
- **Q:** What does `read_only: true` do?
    
    - **A:** Makes the container's root filesystem read-only, preventing runtime modifications.
        

### 🟡 Mid-Level

- **Q:** What are Linux capabilities, and why drop them?
    
    - **A:** Capabilities are fine-grained kernel privileges. Dropping all (`cap_drop: [ALL]`) and adding back only what's needed follows least privilege and prevents kernel abuse.
        
- **Q:** The book says resource limits let you run multiple apps on the same machine without interference. What happens without memory limits?
    
    - **A:** A runaway container can consume all host RAM, causing the kernel to OOM-kill other processes or trigger heavy swapping, destabilizing the entire host.
        

### 🔴 Senior

- **Q:** A developer argues that `read_only: true` breaks their app because it needs to write temporary files. How do you solve this without removing the protection?
    
    - **A:** Use `tmpfs` mounts for ephemeral directories (`/tmp`, `/var/run`). For persistent data, use named volumes. The app should be refactored to log to stdout instead of files, which is the 12-factor standard and works with Docker's log drivers natively.
        
- **Q:** The book describes job control as Docker's lowest abstraction. How does standardized `docker stop/kill` enable better incident response than traditional init systems?
    
    - **A:** Every container responds to the same signals and lifecycle commands, regardless of what's inside. Incident playbooks don't need app-specific logic. You can uniformly drain, kill, or restart services across a heterogeneous stack without knowing if the container runs Java, Python, or Go.
        

---

## 9.2.7 Flashcards

Table

|Q|A|
|:--|:--|
|What key drops all Linux capabilities?|`cap_drop: [ALL]`|
|What makes the root filesystem read-only?|`read_only: true`|
|What does `no-new-privileges:true` prevent?|`setuid` binaries from escalating privileges|
|What is the exit code for OOM kill?|`137`|
|What Docker primitive standardizes process lifecycle?|`docker start`, `stop`, `kill`, `run`|
|What Linux feature enforces resource limits?|cgroups|
|What does the book recommend once you know your app's needs?|Set resource limits|
|What is the UID of a non-root user in the lab?|`999`|
|What mount type allows ephemeral writes on read-only root?|`tmpfs`|
|What should apps log to instead of files?|stdout/stderr|

---

## 9.2.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Non-root user|Host security boundary|
|`read_only: true`|Prevents runtime tampering|
|`cap_drop: [ALL]`|Principle of least privilege|
|`no-new-privileges`|Blocks privilege escalation attacks|
|Memory limits|Blast radius containment|
|CPU limits|Noisy neighbor prevention|
|`tmpfs`|Ephemeral writable directories|
|stdout logging|12-factor + Docker log driver compatibility|
|Standardized job control|Uniform incident response across all apps|

---

## 9.2.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|`user: "999:999"`|`securityContext.runAsUser: 999`|
|`read_only: true`|`securityContext.readOnlyRootFilesystem: true`|
|`cap_drop: [ALL]`|`securityContext.capabilities.drop: [ALL]`|
|`security_opt: no-new-privileges`|`securityContext.allowPrivilegeEscalation: false`|
|`deploy.resources.limits`|Pod `resources.limits`|
|`tmpfs`|`emptyDir` with `medium: Memory`|
|`docker stop/kill`|`kubectl delete pod` + graceful termination|

---

## 9.2.10 Lesson Complete

**What you should know:**

- The book's standardized job control and cgroup limits are the foundation
    
- Hardening builds on that foundation: non-root, read-only, capability dropping, resource limits
    
- Without resource limits, you cannot safely co-locate containers
    
- Without identity and capability restrictions, an escaped container is a root breach
    
- The read-only root forces cloud-native architecture: stateless apps, stdout logging, externalized state
    

---
---

# 📘 Chapter 9 — Lesson 9.3: Registry, Tagging & Configuration

_Main content: Immutable tags, private registries, and secret management. Book content woven in as conceptual foundation: Networking & Configuration._

---

## 9.3.1 Three-Level Summary

### ⏱️ 30 Seconds

> Never use `:latest` in production. Tag images with immutable identifiers (semver + git SHA). Push to a private registry. Inject configuration at runtime via environment variables — never bake secrets into the image.

### ⏱️ 5 Minutes

> The registry is the **interchange point** between builds and deployments (book, page 233). It stores the executable artifact and makes it available to any host. But that artifact must be **addressable immutably** — `:latest` is a mutable pointer that destroys reproducibility. Use semantic versions combined with git SHAs so every tag points to exactly one layer digest forever. The book's **Networking** section (page 223) tells applications to rely on platform-provided DNS and dynamic port mapping, avoiding protocols with random return ports like FTP. The **Configuration** section (page 224) emphasizes environment variables as the portable, container-native mechanism — warning against file-based config that breaks observability and portability. We combine these: the registry delivers the immutable image, the platform network provides connectivity, and runtime env vars provide configuration without baking secrets into layers.

### ⏱️ 30 Minutes (Full Breakdown)

#### The Book's Foundation: Packaging & Delivery

The book describes the registry as the standardized shipping depot:

> _"The registry is the interchange point between builds and deployments. It also allows us to share the image with our peers and other builds that might be built on top of it."_ (page 233)

And earlier on registry options:

> _"The easiest path... is a paid subscription to a hosted, commercial image registry... Several cloud providers... have image-hosting services... You can, of course, also build and maintain an internal private registry."_ (page 224)

**The hardening connection:** If the registry is the interchange, it must be trustworthy. Unsigned, unscanned, mutably-tagged images entering the registry are like counterfeit goods entering a supply chain.
**الرابط المحكم:** إذا كان السجل هو نقطة التبادل، فيجب أن يكون جديراً بالثقة. الصور غير الموقعة وغير الممسوحة ضوئياً والتي تحمل علامات قابلة للتغيير والتي تدخل السجل تُشبه البضائع المقلدة التي تدخل سلسلة التوريد.

---

#### The Book's Foundation: Networking

The book gives three rules for containerized networking (page 223):

1. **Rely on the platform to map ports dynamically** — Don't hardcode host ports.
2. **Avoid protocols like FTP or RTSP** — Random return ports are difficult to support.
3. **Rely on the DNS provided by Docker or the platform** — Service names resolve automatically.
    

**The hardening connection:** Hardcoded IPs and ports are brittle and create shadow infrastructure. Dynamic port mapping and platform DNS mean your configuration only needs service names (`db`, `api`), not addresses.

---

#### The Book's Foundation: Configuration

The book is explicit about configuration (page 224):

> _"Docker's native mechanism is to use environment variables, and this works across all modern platforms. Some systems... make it relatively easy to rely on more traditional configuration files. Kubernetes... makes it relatively easy to rely on files, but we recommend against it if you truly want a portable, container-native application. We find that this can significantly impact the observability of the application."_

**The hardening connection:** Files baked into images or mounted from host paths are less portable and harder to audit. Environment variables are visible in `docker inspect` (for debugging) and can be injected at runtime without modifying the image.

هذه الفقرة تتحدث عن **أفضل طريقة لإدارة إعدادات التطبيق (Configuration)** داخل الحاويات، ولماذا يوصي مؤلفو الكتاب باستخدام **Environment Variables** بدلًا من ملفات الإعدادات كلما أمكن.

لنفصلها.

---

##### ما المقصود بـ Configuration؟

هي أي إعداد يحتاجه التطبيق حتى يعمل.

مثل:

- عنوان قاعدة البيانات
- اسم المستخدم
- كلمة المرور
- رقم المنفذ
- وضع التشغيل (Development / Production)
- API Keys

مثال:

```
DB_HOST=db
DB_PORT=5432
DB_USER=admin
DB_PASSWORD=secret
DEBUG=false
```

كل هذه تعتبر **Configuration**.

---

##### ماذا يقول الكتاب؟

الكتاب يقول:

> **الطريقة الأصلية (Native) في Docker هي استخدام Environment Variables.**

أي بدلاً من كتابة:

```
config.ini
```

أو

```
settings.json
```

أو

```
application.yaml
```

يفضل أن تكتب:

```
environment:
  DB_HOST: db
  DB_PORT: 5432
```

---

##### لماذا؟

لأنها تعمل في كل مكان.

سواء كنت تستخدم:

- Docker Compose
- Kubernetes
- ECS
- Nomad
- Azure Container Apps

جميعها تدعم Environment Variables.

---

##### مثال

بدلاً من:

```
volumes:
  - ./config.yaml:/app/config.yaml
```

يصبح:

```
environment:
  DB_HOST: postgres
  DB_NAME: app
  DEBUG: "false"
```

---

##### لماذا لا يحب الكتاب ملفات الإعدادات؟

لنفترض أن لديك:

```
config.yaml
```

ويحتوي:

```
db:
  host: postgres
  password: secret
```

ثم قمت بعمل:

```
volumes:
  - ./config.yaml:/app/config.yaml
```

الآن أصبحت الحاوية تعتمد على:

```
Host

config.yaml
```

أي أن التطبيق لم يعد مستقلًا.

---

إذا نقلت الحاوية إلى:

- جهاز آخر
- Kubernetes
- AWS

يجب أن تتأكد أيضًا من نقل:

```
config.yaml
```

وهذا يقلل من **Portability** (قابلية النقل).

---

##### ماذا يقصد بـ Portable؟

أي أن نفس الصورة Docker تعمل في أي مكان.

مثلاً:

```
Docker Image
```

يمكن تشغيلها على:

```
Laptop

↓

Docker Compose

↓

Kubernetes

↓

AWS ECS
```

دون تعديل الصورة.

كل ما يتغير هو:

```
Environment Variables
```

---

##### ماذا يقصد بـ "Observability"؟

Observability تعني:

> مدى سهولة معرفة كيف يعمل التطبيق وما هي إعداداته أثناء التشغيل.

---

مثلاً لديك حاوية.

يمكنك تنفيذ:

```
docker inspect container
```

وسترى:

```
"Env": [
    "DB_HOST=db",
    "DEBUG=false",
    "PORT=8080"
]
```

أي أن جميع الإعدادات واضحة.

---

أما إذا كانت داخل ملف:

```
config.yaml
```

فلن تراها مباشرة.

قد تضطر إلى:

```
docker exec
```

ثم

```
cat config.yaml
```

وقد يكون الملف داخل Volume خارجي.

فيصبح تتبع الإعدادات أصعب.

---

##### ماذا يقصد بـ

> injected at runtime

أي أن الإعدادات تدخل إلى الحاوية وقت التشغيل.

بدلاً من:

```
Dockerfile

↓

COPY config.yaml
```

نفعل:

```
environment:
  DB_HOST: db
```

وقت التشغيل.

---

##### لماذا هذا أفضل؟

لأن نفس الصورة Docker يمكن استخدامها في كل البيئات.

بدون إعادة Build.

---

مثلاً:

Development

```
environment:
  DEBUG: "true"
```

Production

```
environment:
  DEBUG: "false"
```

لكن الصورة نفسها هي:

```
myapp:1.0
```

---

##### ماذا يقصد بـ

> Files baked into images

أي أنك فعلت:

```
COPY config.yaml /app/config.yaml
```

فأصبحت الإعدادات جزءًا من الصورة.

إذا أردت تغيير:

```
DEBUG=true
```

إلى

```
DEBUG=false
```

يجب:

```
Edit file

↓

docker build

↓

docker push

↓

Deploy
```

وهذا غير عملي.

---

##### أما باستخدام Environment Variables

يكفي:

```
environment:
  DEBUG: "false"
```

ولا تحتاج إلى إعادة بناء الصورة.

---

##### هل هذا يعني أننا لا نستخدم الملفات أبدًا؟

لا.

هناك حالات يفضل فيها استخدام الملفات، مثل:

- شهادات SSL
- مفاتيح SSH
- ملفات TLS
- Secrets في Kubernetes (غالبًا تُركب كملفات)
- ملفات إعداد كبيرة ومعقدة يصعب تمثيلها بمتغيرات البيئة

لكن بالنسبة لمعظم إعدادات التطبيقات (Database URL، Ports، Feature Flags، Debug Mode...) فإن **Environment Variables** هي الخيار الموصى به لأنها أبسط وأكثر قابلية للنقل.

---

##### الخلاصة

الكتاب يتبنى مبدأ من مبادئ **The Twelve-Factor App**:

> **اجعل إعدادات التطبيق (Configuration) منفصلة عن الصورة (Image).**

أي:

- ❌ لا تخزن إعدادات البيئة داخل الصورة.
- ❌ لا تجعل التطبيق يعتمد على ملفات إعدادات موجودة على الجهاز المضيف إن لم يكن هناك داعٍ.
- ✅ مرّر الإعدادات وقت التشغيل باستخدام **Environment Variables**.
- ✅ احتفظ بصورة Docker واحدة، واستخدمها في جميع البيئات، مع تغيير الإعدادات فقط عبر المتغيرات أو آليات إدارة الإعدادات الخاصة بمنصة التشغيل.
---

#### Supplemental: Immutable Tagging Strategy

**The `:latest` Problem**

Table

|Tag|Mutable?|Reproducible?|Safe for Production?|
|:--|:-:|:-:|:-:|
|`myapp:latest`|✅ Yes|❌ No|❌ Never|
|`myapp:1.2.3`|⚠️ Can be overwritten|⚠️ Risky|⚠️ Weak|
|`myapp:1.2.3-sha-abc123`|❌ No|✅ Yes|✅ Good|
|`myapp:1.2.3@sha256:def...`|❌ No|✅ Yes|✅ Best|

The book's CI pipeline section (page 232) explicitly warns:

> _"Always pass the precise Docker tag... If you always use `latest`, then you won’t be able to guarantee that another job has not moved that tag just after your build was kicked off."_

**Tagging schema for production:**

- `1.2.3` — human-readable semantic version
    
- `1.2.3-7-gabc123` — version + git describe (7 commits ahead, SHA abc123)
    
- `sha-abc123` — bare git SHA for absolute precision
    
- `1.2.3@sha256:abc...` — digest pinning (immune to tag mutation)
    

---

#### Supplemental: Private Registries & Authentication

**Options:**

- **Docker Hub** — Public default; private repos require subscription
    
- **Cloud registries** — Amazon ECR, Google GCR, Azure ACR
    
- **Self-hosted** — Docker Registry, Harbor, GitLab Container Registry
    

**Authentication:**

bash

```bash
docker login registry.example.com
# Credentials stored in ~/.docker/config.json (base64, not encrypted)
```

**In CI:**

bash

```bash
echo "$REGISTRY_PASSWORD" | docker login -u "$REGISTRY_USER" --password-stdin
```

**In production:** Use IAM roles (ECR), service accounts (GCR), or image pull secrets (Kubernetes) — never hardcode credentials.

---

#### Supplemental: Runtime Secret Injection

The book says env vars are the native mechanism. We add: **env vars must not contain secrets in the image**.

Table

|Approach|Where Secret Lives|Risk|
|:--|:--|:--|
|`ENV DB_PASSWORD=secret` in Dockerfile|Image layer|❌ Permanent leak|
|`ARG` + `ENV`|Image history|❌ Visible in `docker history`|
|Runtime `environment:` in Compose|Host/Compose file|⚠️ OK for dev|
|Docker `secrets:` mount|Host file, mounted at runtime|✅ Better|
|Kubernetes `Secret` + env|etcd (base64)|✅ Standard|
|External vault (HashiCorp, AWS SM)|External service|✅ Best|

**The 12-factor approach:** Store secrets in the environment, not the code. In Docker terms: inject at runtime, never at build time.

---

## 9.3.2 Analogy Engine

> **The registry is like a bonded warehouse at the port.**
> 
> Ships (build servers) drop off sealed containers (images). Other ships (production hosts) pick them up. The warehouse (registry) guarantees the seal hasn't been broken (immutability/digest). If you just write "latest shipment" on the manifest, the crane operator doesn't know which box to lift. You need a bill of lading with exact container numbers (semver + SHA).

> **Environment variables are like address labels stuck on at delivery.**
> 
> The shipping box (image) is identical for every customer. But the address label (env var) tells it where to go: staging or production, which database to call, which API key to use. If you print the address inside the box (bake into image), you need a different box for every customer — defeating the purpose of standardization.

---

## 9.3.3 Three-Level Explanation

### 🟢 Beginner

Tag your images with version numbers, not `latest`. Push them to a registry so servers can pull them. Set configuration with environment variables when you start the container — don't put passwords in the Dockerfile.

### 🟡 Intermediate

The registry is the interchange point between CI and production. Immutable tags (version + git SHA) guarantee that the image tested is the image deployed. The book's networking rules mean your app should use service names and let the platform map ports — don't hardcode IPs. For configuration, the book recommends environment variables over files because they're more portable and observable. Secrets should be injected at runtime via Compose `secrets:`, Kubernetes `Secret`, or a vault — never via `ARG` or `COPY` into the image.

### 🔴 Production

Implement a tagging policy enforced in CI: reject any push without a semver tag. Sign images with cosign or Notary before registry push. Use digest pinning (`image@sha256:...`) in production manifests to prevent tag mutation attacks. The book's warning against file-based config is because it breaks the "test what you ship" principle — environment variables are the same across local, CI, and production; mounted config files differ by environment. For secrets, use an external vault with dynamic short-lived credentials. Rotate registry credentials and audit pulls.

---

## 9.3.4 Hands-On Lab: Registry, Tags & Runtime Config

_Estimated time: 30–40 minutes_

### Step 1: Immutable Tagging

bash

```bash
mkdir ~/ch9-registry-lab && cd ~/ch9-registry-lab
git init  # So we can generate git SHAs
```

**`Dockerfile`:**

dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN pip install flask
COPY app.py .
USER nobody
CMD ["python", "app.py"]
```

**`app.py`:**

Python

```python
from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    env = os.getenv('DEPLOY_ENV', 'unknown')
    return f"Hello from {env}!\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

Build with immutable tag:

bash

```bash
VERSION="1.0.0"
SHA=$(git rev-parse --short HEAD 2>/dev/null || echo "nosh")
TAG="${VERSION}-sha-${SHA}"
docker build -t myapp:${TAG} .
docker images myapp
```

### Step 2: Simulate Registry Push

bash

```bash
# Tag for a "private registry"
docker tag myapp:${TAG} localhost:5000/myapp:${TAG}

# In real life: docker push localhost:5000/myapp:${TAG}
echo "Ready to push: localhost:5000/myapp:${TAG}"
```

### Step 3: Runtime Configuration (Book's Preferred Method)

**`compose.yaml`:**

yaml

```yaml
services:
  api:
    image: myapp:${TAG}
    ports:
      - "5000:5000"
    environment:
      DEPLOY_ENV: production
```

Run:

bash

```bash
TAG=${TAG} docker compose up -d
curl http://localhost:5000
# Output: Hello from production!
```

### Step 4: Prove `:latest` is Dangerous

bash

```bash
# Build v1
echo 'v1' >> version.txt
docker build -t myapp:latest -t myapp:v1 .

# Build v2 (different code)
echo 'v2' >> version.txt
docker build -t myapp:latest -t myapp:v2 .

# Now "latest" points to v2, but a host that cached v1 might not pull
# This is why immutable tags matter
docker images myapp
```

### Step 5: Secret Injection (Not in Image)

Create a fake secret:

bash

```bash
echo "API_KEY=secret123" > .env
```

**`compose.with-secret.yaml`:**

yaml

```yaml
services:
  api:
    image: myapp:${TAG}
    ports:
      - "5000:5000"
    environment:
      DEPLOY_ENV: staging
    env_file:
      - .env
```

Run:

bash

```bash
TAG=${TAG} docker compose -f compose.with-secret.yaml up -d
docker compose -f compose.with-secret.yaml exec api env | grep API_KEY
# Shows API_KEY=secret123

# But verify it's NOT in the image
docker run --rm myapp:${TAG} env | grep API_KEY
# Empty — secret is runtime-only
```

### Cleanup

bash

```bash
docker compose down
docker compose -f compose.with-secret.yaml down
docker rmi myapp:${TAG} localhost:5000/myapp:${TAG} myapp:latest myapp:v1 myapp:v2 2>/dev/null
cd ~ && rm -rf ~/ch9-registry-lab
```

---

## 9.3.5 Troubleshooting Scenario

**Scenario:** Production is running `myapp:latest`. You build a new `:latest` locally and push. Production doesn't update. Why?

**Debug walkthrough:**

1. **Docker pull policy** Default is `IfNotPresent`. If the host already has a `:latest` image, it won't pull again.
    
2. **Layer cache confusion** Even if it pulls, Docker may not realize the remote `:latest` changed because layers are cached by digest, not tag.
    
3. **Fix:**
    
    - Use immutable tags: `myapp:1.2.3-sha-abc123`
        
    - Force pull: `docker pull myapp:1.2.3-sha-abc123` before run
        
    - In Kubernetes: `imagePullPolicy: Always` is a band-aid; immutable tags are the cure
        

---

## 9.3.6 Interview Questions

### 🟢 Junior

- **Q:** Why shouldn't you use `:latest` in production?
    
    - **A:** It's mutable — the image it points to can change, so you can't guarantee which version is running. The book warns that another build job might move the tag right after yours.
        
- **Q:** How do you pass configuration to a container without modifying the image?
    
    - **A:** Environment variables injected at runtime.
        

### 🟡 Mid-Level

- **Q:** What's the difference between a public registry (Docker Hub) and a private one?
    
    - **A:** Public registries are accessible to anyone; private registries require authentication and are scoped to an organization. Cloud providers (ECR, GCR) integrate with IAM for credential management.
        
- **Q:** The book recommends environment variables over configuration files. Why?
    
    - **A:** Environment variables are more portable across platforms (Compose, Swarm, K8s) and more observable — you can see them in `docker inspect` and system tools. File-based config breaks the "test what you ship" principle because the file contents differ by environment.
        

### 🔴 Senior

- **Q:** How do you prevent tag mutation attacks in a supply chain?
    
    - **A:** Pin images by digest (`image@sha256:...`) rather than tag. Sign images with cosign or Docker Content Trust. The registry should reject unsigned pushes. In CI, enforce that only immutable tags (semver + SHA) are pushed.
        
- **Q:** A team wants to use mounted config files (like `config.yml`) instead of env vars, arguing it's easier to manage complex nested config. How do you respond using the book's reasoning?
    
    - **A:** The book explicitly warns against file-based config for portable, container-native apps. It impacts observability — you can't easily see file contents from `docker inspect` or standard tooling. It also means the container isn't the same artifact across environments; you're shipping different config per environment rather than one image with runtime configuration. For complex config, use env vars with JSON strings, or use a configuration service that the app queries at startup.
        

---

## 9.3.7 Flashcards

Table

|Q|A|
|:--|:--|
|What tag should you never use in production?|`latest`|
|What is the registry's role in the pipeline?|Interchange point between builds and deployments|
|What is the book's preferred configuration mechanism?|Environment variables|
|Why does the book warn against file-based config?|Less portable, impacts observability|
|What are the three networking rules from the book?|Platform maps ports, avoid random-port protocols, rely on platform DNS|
|What makes a tag immutable?|Semantic version + git SHA or digest pinning|
|Where should secrets live?|Runtime injection, not image layers|
|What is `docker history` useful for?|Auditing build steps and `ARG` values|
|What does digest pinning prevent?|Tag mutation attacks|
|What are registry options?|Docker Hub, cloud registries (ECR/GCR/ACR), self-hosted|

---

## 9.3.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Immutable tags|Reproducible deployments|
|Registry as interchange|Central artifact distribution|
|Private registry|Access control and compliance|
|Env vars for config|Portability and observability|
|Runtime secret injection|Security boundary|
|Digest pinning|Supply chain integrity|
|Image signing|Tamper-proof distribution|
|Platform DNS|Service discovery without hardcoded IPs|

---

## 9.3.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|`image: tag`|Pod `image:` field|
|Immutable tags|Same requirement|
|Digest pinning|`image@sha256:...` in pod spec|
|`environment:`|`env:` and `envFrom:`|
|`env_file:`|`ConfigMap` referenced via `envFrom:`|
|Docker secrets mount|`Secret` volume mounts|
|Private registry auth|`imagePullSecrets`|
|Platform DNS|CoreDNS cluster DNS|

---

## 9.3.10 Lesson Complete

**What you should know:**

- The registry is the book's "interchange point" — treat it as a hardened supply chain checkpoint
    
- Immutable tags are non-negotiable for reproducibility
    
- The book's networking and configuration advice shapes how you architect: dynamic ports, platform DNS, env vars over files
    
- Secrets at runtime, not in the image
    

---
---

# 📘 Chapter 9 — Lesson 9.4: Logging, Monitoring & Observability

_Main content: Production observability patterns. Book content woven in as aid: The DevOps Pipeline._

---

## 9.4.1 Three-Level Summary

### ⏱️ 30 Seconds

> Applications must log to stdout/stderr, expose health checks, and emit metrics. Docker captures stdout; the platform centralizes it. Your job is to make the app observable, not to build the observability platform.

### ⏱️ 5 Minutes

> The book divides observability into **logging** and **monitoring**. 
> - For logging, Docker collects stdout/stderr, but by default it stays local. The platform (K8s/Swarm) or a log driver (Fluentd, CloudWatch) centralizes it. The application only needs to emit structured logs to stdout — the 12-factor approach [[Studying_DevOps/Docker Study/Ch9 The Path to Production Containers/ch9 Related Side Reading#[4.] 12-Factor App| 12-Factor App]] . 
> 
> - For monitoring, Docker's standardized health checks simplify application health assessment. The book mentions Prometheus and APM vendors (Datadog, New Relic, Honeycomb) as platforms that aggregate container metrics.
> 	- In dynamic systems, monitoring moves from human-paged response to automated platform intervention — though humans remain the final line of defense. 
> 
> - The book's **DevOps Pipeline** section (pages 230–234) shows how testing fits in: 
> 	- trigger a build, tag the image precisely, 
> 	- run the test suite by overriding the container's `CMD`, 
> 	- capture the exit code or output string, 
> 	- and only push passed builds to the registry. 
> 
> - We combine these: observability is how you know the pipeline succeeded and how you debug production when it doesn't.

### ⏱️ 30 Minutes (Full Breakdown)

#### The Book's Foundation: Logging

The book states (page 224–225):

> _"Docker can collect all the logs from your containers and ship them somewhere. But by default, that somewhere is not even off of the local system... your platform will be responsible for handling logs from lots of applications on lots of systems, so you'll probably want to centralize these logs into a system that significantly improves visibility and simplifies troubleshooting."_

And the critical application contract:

> _"From the application's standpoint, you only need to make sure it sends them to stdout or stderr and let Docker or the platform handle the rest."_

**The hardening/observability connection:** If your app writes logs to `/var/log/app.log` inside the container, you break the platform contract. The file disappears when the container dies. stdout is the universal interface.

---

#### The Book's Foundation: Monitoring

The book continues (page 225):

> _"The ability to health-check applications in a standardized way, as discussed in Chapter 6, means that the process for monitoring application health is simplified... systems like Prometheus... APM vendors, like New Relic, Datadog, or Honeycomb, all have first-class support for Linux containers."_

And on human vs. automated response:

> _"In older systems, it is generally engineers who are paged and respond to issues... In dynamic systems, this work generally moves into more automated processes that belong inside the platform... a human will still need to be the final line of defense."_

**The pipeline connection:** Monitoring tells you whether the artifact that passed CI is actually healthy in production. Health checks are the bridge between the pipeline's test phase and runtime assurance.

---

#### The Book's Foundation: The DevOps Pipeline

The book details the CI workflow (pages 230–234):

Table

|Step|Action|Key Detail|
|:--|:--|:--|
|1|Build triggered|Webhook from Git or manual trigger|
|2|Build image|On CI worker or remote dockerd|
|3|Tag image|Version or commit hash — **never `latest`**|
|4|Run test container|Override `CMD` to run test suite: `docker container run ... /opt/app/test.sh`|
|5|Capture result|Exit code or parse output for `Result: SUCCESS!`|
|6|Push to registry|Only if tests pass|

Critical quote:

> _"You should build your container image exactly as you'll ship it to production. If you need to make concessions for testing, they should be externally provided switches, either via environment variables or through command-line arguments. The whole idea is to test the exact build that you'll ship."_

And on external dependencies:

> _"With some work, you can do this with tools like Docker Compose... Being able to test your application in an environment that looks like where it will live is a huge win."_

---

#### Supplemental: The Three Pillars of Observability

Table

|Pillar|What It Is|Docker/Compose Mechanism|Production Tooling|
|:--|:--|:--|:--|
|**Logs**|Timestamped events|stdout/stderr captured by log driver|ELK, Fluentd, CloudWatch, Datadog|
|**Metrics**|Numeric measurements over time|`docker stats`, app `/metrics` endpoint|Prometheus, Grafana, InfluxDB|
|**Traces**|Request flow across services|OpenTelemetry, sidecar injection|Jaeger, Zipkin, Honeycomb|

**Structured Logging (JSON)** Plain text logs are hard to parse at scale. Production apps should emit JSON:

JSON

```json
{"timestamp":"2026-07-21T12:40:00Z","level":"ERROR","msg":"DB connection failed","service":"api","trace_id":"abc123"}
```

This enables filtering, aggregation, and alerting in the centralized platform.

**Health Checks** The book references Chapter 6 health checks. 
In production, these become:

- **Liveness probe:** Is the process alive? If not, restart it.
- **Readiness probe:** Is the app ready to accept traffic? If not, remove from load balancer.
- **Startup probe:** For slow-starting apps, give them time before liveness kicks in.
    

**Metrics Endpoint** Expose a `/metrics` endpoint (Prometheus format) so the platform can scrape:

plain

```plain
http_requests_total{method="GET",status="200"} 1027
process_resident_memory_bytes 65536000
```

---

## 9.4.2 Analogy Engine

> **The book's logging advice is like a restaurant kitchen's ticket printer.**
> 
> Every order (event) prints on a ticket (log line). The chef doesn't file the ticket in a drawer inside the kitchen — they stick it on a rail where anyone can see it (stdout). At the end of the night, the manager collects all tickets to analyze speed and errors (centralized logging). If the chef filed tickets in a personal notebook inside the kitchen (container filesystem), the manager would never see them — they'd be thrown out with the trash when the kitchen closes (container dies).

> **The book's pipeline is like a Formula 1 pit stop.**
> 
> The car pulls in (git push). The crew builds the exact same car that qualified (builds image). They run a 3-second systems check (test suite with overridden CMD). Only if the check passes do they release the car back to the track (push to registry). They never swap the engine between the check and the race — the car that passed the check is the exact car that races.

---

## 9.4.3 Three-Level Explanation

### 🟢 Beginner

Make your app print logs to stdout. Don't write log files inside the container. Add a health check endpoint (`/health`) that returns 200 if the app is okay. In the pipeline, run tests inside the container before pushing the image to the registry.

### 🟡 Intermediate

- The book's contract with the platform is simple: 
	- app logs to stdout/stderr, 
	- Docker captures it, 
	- the platform centralizes it. 
- Structured JSON logs make parsing and alerting possible. 
- Health checks standardize monitoring across all applications — the platform (Prometheus, K8s probes) uses them to decide whether to route traffic or restart containers. 
- The book's pipeline emphasizes testing the **exact** image that ships: 
	- override `CMD` to run tests, 
	- pass env vars for test mode, 
	- and use the exit code to gate the registry push. 
	- Use Docker Compose in CI to spin up databases and caches for integration testing.

### 🔴 Production

Observability is not a feature you bolt on — it's a requirement for operating distributed systems. The book notes that in dynamic platforms, monitoring moves from human-paged response to automated intervention. But automation requires high-quality signals: structured logs with trace IDs for correlation, RED metrics (Rate, Errors, Duration) for service health, and distributed traces for latency analysis. The pipeline must emit observability data too: build duration, test pass rates, scan results, and deployment frequency. A "passed" build that emits no metrics or logs in production is a black box — you can't tell if it's healthy or why it fails.

---

## 9.4.4 Hands-On Lab: Observability & Pipeline Testing

_Estimated time: 35–45 minutes_

### Step 1: Structured Logging App

bash

```bash
mkdir ~/ch9-obs-lab && cd ~/ch9-obs-lab
```

**`app.py`:**

Python

```python
import json
import sys
import os
from datetime import datetime, timezone
from flask import Flask

app = Flask(__name__)

def log(level, msg, **extra):
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": level,
        "msg": msg,
        "service": "api",
        **extra
    }
    print(json.dumps(entry), flush=True)

@app.route('/')
def hello():
    log("INFO", "Request received", path="/", method="GET")
    return "Hello\n"

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

@app.route('/error')
def error():
    log("ERROR", "Simulated error", path="/error")
    return "Error\n", 500

if __name__ == '__main__':
    log("INFO", "Starting application", port=5000)
    app.run(host='0.0.0.0', port=5000)
```

**`Dockerfile`:**

dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN pip install flask
COPY app.py .
USER nobody
CMD ["python", "app.py"]
```

**`compose.yaml`:**

yaml

```yaml
services:
  api:
    build: .
    ports:
      - "5000:5000"
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
      interval: 5s
      timeout: 3s
      retries: 3
```

Run:

bash

```bash
docker compose up -d --build
docker compose logs -f api
```

In another terminal:

bash

```bash
curl http://localhost:5000/
curl http://localhost:5000/error
```

**Observe:** JSON logs appear in `docker compose logs`.

### Step 2: Health Check Verification

bash

```bash
docker compose ps
# api should show "healthy"

docker inspect --format='{{.State.Health.Status}}' $(docker compose ps -q api)
# Output: healthy
```

### Step 3: Simulate the Book's Pipeline Test

The book says: _"test the exact build that you'll ship"_ by overriding `CMD`.

bash

```bash
# Build the production image
docker compose build

# Run tests inside the exact image (overriding CMD)
docker run --rm \
  -e ENVIRONMENT=testing \
  $(docker compose config --format=json | python3 -c "import sys,json; print(json.load(sys.stdin)['services']['api']['image'])" 2>/dev/null || echo "ch9-obs-lab-api") \
  sh -c 'python -c "
import urllib.request
import sys
try:
    r = urllib.request.urlopen(\"http://localhost:5000/health\")
    print(\"Health check: PASS\" if r.status == 200 else \"Health check: FAIL\")
    sys.exit(0 if r.status == 200 else 1)
except Exception as e:
    print(f\"Health check: FAIL - {e}\")
    sys.exit(1)
"'

# Note: This won't work perfectly because the container exits before Flask starts.
# The book's actual pattern is to run the test script against the running app.
```

**Better approach — match the book's pattern:**

Create **`test.sh`:**

bash

```bash
#!/bin/sh
echo "Running tests..."
sleep 2  # Wait for app to start
curl -sf http://localhost:5000/health >/dev/null && echo "Result: SUCCESS!" || echo "Result: FAILURE!"
```

Run the app and test together (book's integration pattern):

bash

```bash
docker compose up -d
docker compose exec api sh -c 'sleep 2; curl -sf http://localhost:5000/health && echo "Result: SUCCESS!" || echo "Result: FAILURE!"'
```

### Step 4: Compose for Integration Dependencies (Book's Pattern)

The book mentions using Compose for integration test dependencies. Add a database:

Update **`compose.yaml`:**

yaml

```yaml
services:
  api:
    build: .
    ports:
      - "5000:5000"
    environment:
      DB_HOST: db
    depends_on:
      db:
        condition: service_healthy

  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: lab
      POSTGRES_PASSWORD: lab
      POSTGRES_DB: lab
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U lab -d lab"]
      interval: 2s
      timeout: 3s
      retries: 5
```

Run integration test:

bash

```bash
docker compose up -d
docker compose exec api sh -c 'nc -z db 5432 && echo "DB reachable: SUCCESS" || echo "DB reachable: FAIL"'
```

### Cleanup

bash

```bash
docker compose down
cd ~ && rm -rf ~/ch9-obs-lab
```

---

## 9.4.5 Troubleshooting Scenario

**Scenario:** Your app logs to `/var/log/app.log` inside the container. You can't see logs with `docker logs`, and when the container restarts, the logs are gone.

**Debug walkthrough:**

1. **Check the log driver**
    
    bash
    
    ```bash
    docker inspect --format='{{.HostConfig.LogConfig.Type}}' myapp
    ```
    
    Probably `json-file`, which only captures stdout/stderr.
    
2. **Check if the app writes to stdout**
    
    bash
    
    ```bash
    docker exec myapp cat /var/log/app.log
    ```
    
    The file exists inside the container but Docker doesn't know about it.
    
3. **Fix options:**
    
    - **Best:** Redirect app logs to stdout:
        
        Python
        
        ```python
        import logging
        logging.basicConfig(stream=sys.stdout, level=logging.INFO)
        ```
        
    - **Alternative:** Symlink `/var/log/app.log` to `/dev/stdout` in Dockerfile:
        
        dockerfile
        
        ```dockerfile
        RUN ln -sf /dev/stdout /var/log/app.log
        ```
        
4. **The book's advice:** _"From the application's standpoint, you only need to make sure it sends them to stdout or stderr and let Docker or the platform handle the rest."_
    

---

## 9.4.6 Interview Questions

### 🟢 Junior

- **Q:** Where should a containerized application write its logs?
    
    - **A:** To stdout and stderr. Docker captures these; the platform centralizes them.
        
- **Q:** What is the purpose of a health check endpoint?
    
    - **A:** To tell the platform whether the application is healthy and ready to receive traffic.
        

### 🟡 Mid-Level

- **Q:** The book says to test the exact image that ships to production. How do you run tests without shipping test code in the final image?
    
    - **A:** Override the `CMD` or `ENTRYPOINT` at runtime: `docker run myapp:tag /opt/app/test.sh`. The test script can live outside the image or in a CI workspace that mounts into the container.
        
- **Q:** Why is structured logging (JSON) better than plain text in production?
    
    - **A:** Plain text requires regex parsing, which is fragile and slow. JSON allows the log aggregator to index fields directly, enabling fast filtering, alerting, and correlation by `trace_id`, `user_id`, etc.
        

### 🔴 Senior

- **Q:** The book notes that in dynamic systems, monitoring moves from human-paged response to automated platform intervention. What signals does the platform need to do this safely?
    
    - **A:** It needs reliable health checks (liveness/readiness), resource metrics (CPU/memory pressure), and business metrics (error rates, latency). Without these, automated restart loops can amplify failures — imagine a container that fails health checks because its downstream database is down; restarting it endlessly doesn't help. The platform needs enough signal to distinguish "app is broken" from "app's dependency is broken."
        
- **Q:** How would you implement the book's pipeline recommendation for a microservice with 5 dependencies (databases, caches, queues)?
    
    - **A:** Use Docker Compose in CI to define the full integration environment: the app under test plus real (not mocked) dependencies running as containers. The CI job runs `docker compose up`, executes the test suite against the app container by overriding its `CMD`, captures the exit code, and on success pushes the app image (not the dependency images) to the registry. This matches the book's principle: _"test your application in an environment that looks like where it will live."_
        

---

## 9.4.7 Flashcards

Table

|Q|A|
|:--|:--|
|Where should apps write logs?|stdout/stderr|
|What captures stdout/stderr from containers?|Docker log driver|
|What does the platform do with logs?|Centralizes them (ELK, CloudWatch, etc.)|
|What is a health check?|Endpoint or command that verifies app health|
|What does the book say about monitoring in dynamic systems?|Moves from human response to automated platform intervention|
|How do you test the exact image that ships?|Override CMD at runtime|
|What tool does the book suggest for integration test dependencies?|Docker Compose|
|What log format enables efficient parsing?|Structured JSON|
|What are the three pillars of observability?|Logs, metrics, traces|
|What exit code indicates test success in the book's pipeline?|0|

---

## 9.4.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|stdout logging|Platform contract; required for centralized observability|
|Structured JSON|Enables filtering, alerting, and correlation|
|Health checks|Standardized monitoring input for platform automation|
|Metrics endpoints|`/metrics` for Prometheus scraping|
|Pipeline testing exact image|Guarantees what ships is what was tested|
|Compose for integration tests|Real dependencies, not mocks|
|Exit code gating|Automated pass/fail for CI|
|APM tools|Datadog, New Relic, Honeycomb for deep application insight|

---

## 9.4.9 Kubernetes Bridge

Table

|Docker Compose / Docker|Kubernetes|
|:--|:--|
|`docker logs`|`kubectl logs`|
|`healthcheck` in Compose|`livenessProbe`, `readinessProbe`, `startupProbe`|
|`docker stats`|`kubectl top pod` + metrics-server|
|stdout logging|Container runtime captures same stdout/stderr|
|JSON logs|Fluent Bit / Fluentd parse and forward|
|Prometheus `/metrics`|PodMonitor / ServiceMonitor for scraping|
|Compose integration tests|Kind, K3s, or ephemeral test clusters|
|`docker run ... test.sh`|`kubectl run` or test Jobs|

---

## 9.4.10 Lesson Complete

**What you should know:**

- The platform contract is simple: log to stdout, expose health checks
    
- The book's pipeline tests the exact image by overriding CMD
    
- Docker Compose enables realistic integration testing with real dependencies
    
- Observability is the signal that makes automated platform intervention possible

---
---

# 📘 Chapter 9 — Lesson 9.5: CI/CD Integration

_Main content: Build pipelines, automated testing, scan gates, and GitOps. Book content woven in as conceptual foundation: The DevOps Pipeline (pages 230–234)._

---

## 9.5.1 Three-Level Summary

### ⏱️ 30 Seconds

> CI/CD for containers means: code commit triggers an automated pipeline that builds the image, runs tests inside it, scans for vulnerabilities, tags it immutably, and pushes only clean builds to a registry. The exact image tested is the exact image deployed.

### ⏱️ 5 Minutes

> - The book describes the progression from manual steps to a fluid workflow: 
> 	- local build → CI build → registry push → deploy. 
> - The 4-step pipeline (pages 230–234) is: 
> 	- (1) build triggered by webhook or manual trigger, 
> 	- (2) image built and tagged with version/commit hash, 
> 	- (3) test container runs by overriding `CMD` with the test suite, 
> 	- (4) passed builds ship to the registry. 
> - **The critical rule:** test the exact image you'll ship — no separate "test build."
> - We extend this with modern gates: 
> 	- vulnerability scanning blocks CRITICAL/HIGH CVEs, 
> 	- image signing guarantees integrity, 
> 	- and GitOps (Git as the single source of truth for deployment state) automates the deploy step. 
> - The book's 3 production requirements — repeatable, configurable, executable — are enforced by the pipeline itself.



---

#### Supplemental: The Modern Container CI/CD Pipeline

**Pipeline Stages:**

plain

```plain
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Source    │───▶│    Build    │───▶│    Test     │───▶│    Gate     │───▶│   Deploy    │
│  (Git Push) │    │(docker build)│    │(Override CMD)│   │(Scan/Sign)  │    │(GitOps/K8s) │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

**Stage 1: Source**

- Developer pushes code → webhook triggers CI
    
- Git commit SHA becomes part of the image tag
    

**Stage 2: Build**

- CI worker runs `docker build` using the Dockerfile
    
- `.dockerignore` prevents secret leakage
    
- Multi-stage build produces minimal image
    

**Stage 3: Test**

- Override `CMD` to run test suite: `docker run myapp:tag /opt/app/test.sh`
    
- Use Docker Compose to spin up real dependencies (DB, cache)
    
- Capture exit code: 0 = pass, non-zero = fail
    
- The book: _"docker container run will exit with the exit status of the command that was invoked in the container"_
    

**Stage 4: Gate**

- **Vulnerability scan:** Trivy/Clair scan the image; fail on CRITICAL/HIGH
    
- **Lint:** [[Studying_DevOps/Docker Study/Ch9 The Path to Production Containers/ch9 Related Side Reading#[5.] Hadolint|Hadolint]] checks Dockerfile best practices
    
- **Sign:** [[Studying_DevOps/Docker Study/Ch9 The Path to Production Containers/ch9 Related Side Reading#Cosign|Cosign]]/Notary signs the image for integrity
    
- **Size check:** Reject images over threshold (e.g., 200MB)
    

**Stage 5: Deploy (GitOps)**

- Push image to registry with immutable tag
    
- GitOps tool (ArgoCD, Flux) watches Git repo for deployment manifests
    
- Manifest update triggers automated sync to cluster
    
- Rollback = revert Git commit → cluster syncs previous state
    

---

#### Supplemental: GitOps Explained

**Traditional CD:** CI  system has credentials to cluster, runs `kubectl apply` directly.

**GitOps:** Git is the single source of truth. The cluster pulls desired state from Git.

Table

Table
 

|Aspect|Traditional CD|GitOps|
|:--|:--|:--|
|Source of truth|CI pipeline state|Git repository|
|Deployment trigger|CI pushes to cluster|Cluster pulls from Git|
|Rollback|Re-run pipeline|Git revert + sync|
|Audit trail|CI logs|Git history|
|Drift detection|None|Automatic reconciliation|

**GitOps repository structure:**

yaml

```yaml
# gitops-repo/
# ├── apps/
# │   ├── api/
# │   │   ├── deployment.yaml    # Pod spec with immutable image tag
# │   │   ├── service.yaml
# │   │   └── kustomization.yaml
# │   └── db/
# └── environments/
#     ├── staging/
#     └── production/
```

**ArgoCD example:**

yaml

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: myapp
spec:
  project: default
  source:
    repoURL: https://github.com/org/gitops-repo.git
    targetRevision: HEAD
    path: apps/api
  destination:
    server: https://kubernetes.default.svc
    namespace: production
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
```

هذا الجزء يحاول أن يشرح **لماذا ظهر GitOps**، وما الفرق بينه وبين الطريقة التقليدية لنشر التطبيقات.

الفكرة في البداية قد تبدو معقدة، لكنها بسيطة جدًا إذا ربطتها بما تعرفه عن GitHub Actions وKubernetes.

---

##### أولًا: الطريقة التقليدية (Traditional CD)

لنفترض أن لديك GitHub Actions.

بعد أن تعمل:

```
Build Image
```

ثم

```
Push Image
```

يأتي آخر خطوة:

```
kubectl apply -f deployment.yaml
```

أي أن الـ CI هو الذي يتصل بالـ Kubernetes Cluster.

الشكل يكون:

```
Developer
      │
      ▼
Git Push
      │
      ▼
GitHub Actions
      │
      ├── Build
      ├── Test
      ├── Push Image
      └── kubectl apply
              │
              ▼
        Kubernetes
```

لاحظ شيئًا مهمًا:

> **GitHub Actions يحتاج Credentials للدخول إلى الـ Cluster.**

أي يجب أن تضع داخل GitHub Secrets:

- Kubernetes Token
- أو kubeconfig

حتى يستطيع تنفيذ:

```
kubectl apply
```

وهذه هي الطريقة التقليدية.

---

##### المشكلة

ماذا لو فشل الـ Pipeline؟

أو أحد المهندسين دخل إلى الـ Cluster ونفذ:

```
kubectl edit deployment api
```

وأصبح:

```
replicas: 10
```

بينما Git يحتوي:

```
replicas: 3
```

الآن حدث اختلاف.

من هو الصحيح؟

Git؟

أم الـ Cluster؟

لا يوجد أحد يراقب ذلك.

---

##### هنا يأتي GitOps

بدلاً من أن يذهب الـ CI إلى الـ Cluster...

نجعل الـ Cluster هو الذي يذهب إلى Git.

أي نعكس الاتجاه.

بدلاً من:

```
CI
 │
 ▼
Cluster
```

تصبح:

```
Cluster
 │
 ▼
Git
```

وهذا هو معنى الجملة:

> **The cluster pulls desired state from Git**

أي:

> الكلاستر يسحب الحالة المطلوبة من Git.

---

##### لماذا سميت Desired State؟

لأن Git يصف:

> كيف يجب أن يكون النظام.

مثلاً:

```
replicas: 3

image: api:v2

port: 8080
```

هذه تسمى:

> **Desired State**

أي:

"هذه هي الحالة التي أريد أن يكون عليها النظام."

---

##### ماذا يفعل ArgoCD؟

ArgoCD يجلس داخل Kubernetes.

كل عدة ثوانٍ يفعل:

```
Git

↓

هل يوجد Commit جديد؟

↓

نعم

↓

طبق التغييرات
```

بدون GitHub Actions.

---

##### لذلك يقول الجدول

###### Source of Truth

###### Traditional

```
CI Pipeline
```

هو الذي يقرر ماذا ينشر.

---

###### GitOps

```
Git Repository
```

هو المرجع الوحيد.

أي لو اختلف Git مع Cluster...

Git هو الصحيح.

---

##### Deployment Trigger

###### Traditional

```
CI

↓

kubectl apply
```

---

###### GitOps

```
Git Commit

↓

ArgoCD يلاحظ

↓

Deploy
```

---

##### Rollback

في الطريقة التقليدية

إذا أردت الرجوع للإصدار السابق.

قد تضطر إلى:

```
Run Pipeline Again
```

---

أما GitOps

يكفي:

```
git revert
```

ثم:

```
git push
```

بعدها:

```
ArgoCD

↓

يرى Commit الجديد

↓

يعيد النشر
```

ولهذا كتب:

```
Git revert + sync
```

---

##### Audit Trail

في Traditional

تبحث في:

```
GitHub Actions Logs
```

حتى تعرف:

من نشر؟

ومتى؟

---

أما GitOps

كل شيء موجود في:

```
Git History
```

أي:

```
git log
```

يكفي لمعرفة:

- من غيّر؟
- ماذا غيّر؟
- متى؟

---

##### Drift Detection

وهذه من أهم مميزات GitOps.

لنفترض أن شخصًا نفذ:

```
kubectl scale deployment api --replicas=20
```

لكن Git يحتوي:

```
replicas: 3
```

ArgoCD يرى:

```
Git

3 replicas

Cluster

20 replicas
```

فيقول:

> هناك Drift.

إذا كان:

```
selfHeal: true
```

سيقوم تلقائيًا بإرجاعها إلى:

```
20

↓

3
```

وهذا هو معنى:

> Automatic Reconciliation

أي:

يجعل الواقع مطابقًا لما في Git.

---

##### هيكل GitOps Repository

لاحظ هذا:

```
apps/
   api/
      deployment.yaml
      service.yaml
```

هذا هو:

> ما أريد تشغيله.

---

ثم:

```
environments/

    staging/

    production/
```

أي يمكن أن يكون لديك:

```
staging

↓

image:v2-rc
```

بينما:

```
production

↓

image:v2
```

في نفس Repository.

---

##### ماذا يفعل هذا الملف؟

```
kind: Application
```

هذا ليس Deployment.

هذا ملف خاص بـ ArgoCD.

هو يقول لـ ArgoCD:

> راقب هذا الـ Repository.

```
repoURL:
```

أي:

من أين يسحب Git؟

---

```
path:
```

أي:

أي Folder يحتوي Kubernetes YAML؟

---

```
namespace:
```

أي:

أين أنشر؟

---

```
automated:
```

أي:

إذا وجدت Commit جديدًا...

انشره تلقائيًا.

---

```
selfHeal: true
```

إذا عدل أحد الـ Cluster يدويًا...

أعده كما هو في Git.

---

```
prune: true
```

إذا حذفت Deployment من Git...

احذفه أيضًا من Kubernetes.

---

##### الخلاصة

الفرق الحقيقي بين الطريقتين يمكن تلخيصه في سؤال واحد:

- **في الطريقة التقليدية:** _من يدفع (Push) التغييرات إلى Kubernetes؟_  
    **الإجابة:** نظام الـ CI (مثل GitHub Actions أو Jenkins) هو الذي يتصل بالـ Cluster وينفذ `kubectl apply`.
- **في GitOps:** _من يسحب (Pull) التغييرات؟_  
    **الإجابة:** أداة مثل **ArgoCD** تعمل داخل الـ Cluster، تراقب مستودع Git باستمرار، وعندما ترى تغييرًا تقوم هي بتطبيقه.

لهذا يُقال إن **Git أصبح "المصدر الوحيد للحقيقة" (Single Source of Truth)**: إذا اختلف ما هو موجود في الـ Cluster عما هو موجود في Git، فإن ArgoCD يعتبر أن Git هو المرجع الصحيح ويعيد الكلاستر ليطابقه تلقائيًا. وهذا ما يجعل عمليات النشر، والرجوع للإصدارات السابقة، وتتبع التغييرات أكثر أمانًا وتنظيمًا.

---

#### Supplemental: CI/CD Tools for Containers

Table

Table

|Tool|Purpose|Book Connection|
|:--|:--|:--|
|GitHub Actions / GitLab CI|Pipeline orchestration|Modern evolution of the book's "build server"|
|Jenkins|Traditional CI with Docker plugins|The book explicitly mentions Jenkins plugins|
|Docker BuildKit|Advanced image building|Faster, more secure builds|
|Trivy / Clair|Vulnerability scanning|Extends the book's scan recommendation|
|Hadolint|Dockerfile linting|Enforces best practices from Lessons 9.1–9.4|
|Cosign / Notary|Image signing|Supply chain integrity beyond the book|
|ArgoCD / Flux|GitOps deployment|Automates the book's "deploy" step|
|Helm|Package management for K8s|The book's "Compose → Helm/Kustomize" bridge|

---

## 9.5.2 Analogy Engine

> **The book's pipeline is like a restaurant's kitchen pass.**
> 
> The chef (developer) finishes a dish (code commit). The expediter (CI pipeline) checks: Does it look right? (build) Does it taste right? (test) Is the temperature safe? (scan) Only then does the server (GitOps) take it to the table (production). If the health inspector (security scan) finds a problem, the dish never leaves the kitchen. And the expediter always checks the _exact_ dish going to the table — never a "practice plate."

> **GitOps is like a thermostat.**
> 
> You set the temperature on the dial (Git repo declares desired state). The thermostat (ArgoCD/Flux) continuously compares the room temperature (actual cluster state) to the dial setting. If someone opens a window (manual change to cluster), the heater turns on to restore the set temperature. The dial is the single source of truth — not the room's current temperature.

---

## 9.5.3 Three-Level Explanation

### 🟢 Beginner

When you push code, a CI pipeline should automatically build your Docker image, run tests inside it, and push it to a registry if tests pass. Use version tags (not `latest`). GitOps means your deployment configuration lives in Git, and the cluster automatically syncs to match what's in Git.

### 🟡 Intermediate

The book's pipeline (pages 230–234) has 4 key steps: trigger → build → test → push. The critical rule is testing the _exact_ image that ships — override `CMD` at runtime to run tests, don't create a separate test image. Use Docker Compose in CI to spin up real dependencies (DB, Redis) for integration tests. Add modern gates: Trivy scan blocks CVEs, Hadolint enforces Dockerfile best practices, Cosign signs the image. GitOps (ArgoCD/Flux) replaces manual `kubectl apply` — the cluster watches Git and self-heals drift.

### 🔴 Production

The pipeline is a supply chain control point. Every stage must be auditable and reversible. The book's warning about `latest` tags applies doubly in CI: if your pipeline tags builds as `latest`, rollback is impossible — you don't know which version was running. Immutable tags (semver + SHA) let you correlate Git commits, CI builds, and running containers. GitOps provides drift detection: if someone manually edits a deployment, the tool reverts it. Implement pipeline as code (`.github/workflows/`, `.gitlab-ci.yml`) so the pipeline itself is version-controlled. Use separate pipelines for PRs (build + test only) and main branch merges (build + test + scan + sign + deploy). The book's 3 requirements — repeatable, configurable, executable — are enforced: repeatable because Git triggers the same pipeline every time; configurable because env vars are injected at each stage; executable because the output is a signed, scanned image.

---

## 9.5.4 Hands-On Lab: Building a Container CI/CD Pipeline

_Estimated time: 40–50 minutes_

### Step 1: Create the Application

bash

```bash
mkdir ~/ch9-cicd-lab && cd ~/ch9-cicd-lab
git init
```

**`app.py`:**

Python

```python
from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    env = os.getenv('DEPLOY_ENV', 'development')
    return f"Hello from {env}!\n"

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

**`requirements.txt`:**

txt

```txt
flask
```

**`test.sh` (the book's pattern — test the exact image):**

bash

```bash
#!/bin/sh
echo "Running health check test..."
sleep 2
curl -sf http://localhost:5000/health >/dev/null && echo "Result: SUCCESS!" || echo "Result: FAILURE!"
exit $?
```

**`Dockerfile`:**

dockerfile

```dockerfile
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-slim
WORKDIR /app

RUN groupadd -r appgroup && useradd -r -g appgroup appuser

COPY --from=builder /root/.local /home/appuser/.local
COPY app.py test.sh ./
RUN chown -R appuser:appgroup /app

ENV PATH=/home/appuser/.local/bin:$PATH
USER appuser

EXPOSE 5000
CMD ["python", "app.py"]
```

**`.dockerignore`:**

Text

```text
.env
.git
__pycache__/
*.pyc
```

### Step 2: Simulate the Book's Pipeline Locally

bash

```bash
# Stage 1: Build
VERSION="1.0.0"
SHA=$(git rev-parse --short HEAD 2>/dev/null || echo "abc123")
TAG="${VERSION}-sha-${SHA}"

docker build -t myapp:${TAG} .

# Verify image
docker images myapp:${TAG}
```

### Step 3: Test the Exact Image (Book's Pattern)

bash

```bash
# Start the app container
docker run -d --name test-app -p 5000:5000 myapp:${TAG}

# Run tests against it (from host, simulating CI worker)
sleep 2
curl -sf http://localhost:5000/health && echo "Result: SUCCESS!" || echo "Result: FAILURE!"

# Or run test.sh inside the exact image (overriding CMD)
docker run --rm myapp:${TAG} sh /app/test.sh

# Cleanup test container
docker stop test-app && docker rm test-app
```

### Step 4: Simulate Scan Gate

bash

```bash
# If Trivy is installed:
# trivy image --exit-code 1 --severity HIGH,CRITICAL myapp:${TAG}

# Simulate scan pass/fail
echo "Scanning image for vulnerabilities..."
echo "Result: 0 CRITICAL, 2 HIGH (below threshold)"
echo "Scan: PASSED"
```

### Step 5: Push to Registry (Simulated)

bash

```bash
# Tag for registry
docker tag myapp:${TAG} localhost:5000/myapp:${TAG}

# In real CI:
# docker push localhost:5000/myapp:${TAG}

echo "Would push: localhost:5000/myapp:${TAG}"
```

### Step 6: GitOps-Style Deployment Manifest

**`k8s-deployment.yaml`:**

yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp
spec:
  replicas: 2
  selector:
    matchLabels:
      app: myapp
  template:
    metadata:
      labels:
        app: myapp
    spec:
      containers:
      - name: api
        image: localhost:5000/myapp:1.0.0-sha-abc123  # Immutable tag!
        ports:
        - containerPort: 5000
        env:
        - name: DEPLOY_ENV
          value: "production"
        resources:
          limits:
            memory: "256Mi"
            cpu: "500m"
          requests:
            memory: "128Mi"
            cpu: "250m"
        securityContext:
          runAsNonRoot: true
          readOnlyRootFilesystem: true
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
```

**The GitOps principle:** This file lives in Git. ArgoCD watches it. When you update the image tag and push to Git, ArgoCD deploys the change. Rollback = revert this file.

### Step 7: Simulate GitOps Update

bash

```bash
# Update the image tag in the manifest
NEW_TAG="1.0.1-sha-def456"
sed -i "s|localhost:5000/myapp:.*|localhost:5000/myapp:${NEW_TAG}|" k8s-deployment.yaml

git add k8s-deployment.yaml
git commit -m "deploy: update myapp to ${NEW_TAG}"

# In real GitOps: ArgoCD detects the commit and syncs the cluster
echo "GitOps would now sync the cluster to match Git state"
```

### Cleanup

bash

```bash
docker rmi myapp:${TAG} localhost:5000/myapp:${TAG} 2>/dev/null
cd ~ && rm -rf ~/ch9-cicd-lab
```

---

## 9.5.5 Troubleshooting Scenario

**Scenario:** Your CI pipeline builds and tests pass, but production crashes on startup with `ImportError`. The dev image works fine.

**Debug walkthrough:**

1. **Check if you're testing the exact image**
    
    The book warns: _"You should build your container image exactly as you'll ship it to production."_
    
    Are you running tests against a `Dockerfile.test` that installs extra dev dependencies? If so, the production image is untested.
    
2. **Check the CMD override**
    
    bash
    
    ```bash
    # Wrong: tests run with dev dependencies
    docker build -f Dockerfile.dev -t myapp:test .
    docker run myapp:test pytest
    
    # Right: test the production image
    docker build -f Dockerfile -t myapp:prod .
    docker run myapp:prod /opt/app/test.sh
    ```
    
3. **Check environment differences**
    
    Are you passing `ENVIRONMENT=testing` in CI but `ENVIRONMENT=production` has different code paths? The book recommends external switches (env vars) for testing, but the app behavior should be consistent.
    
4. **Fix:** Ensure the CI pipeline builds one image, tests that exact image, and pushes only that image. No "dev" vs "prod" image divergence.
    

---

## 9.5.6 Interview Questions

### 🟢 Junior

- **Q:** What does CI/CD mean for Docker containers?
    
    - **A:** Continuous Integration automatically builds and tests the image on every code change. Continuous Delivery/Deployment automates pushing the tested image to a registry and deploying it to production.
        
- **Q:** Why should you never use `:latest` in a CI/CD pipeline?
    
    - **A:** It's mutable — if multiple builds run concurrently, they might overwrite each other's `latest` tag, making it impossible to know which version was tested or deployed.
        

### 🟡 Mid-Level

- **Q:** The book says to "test the exact build that you'll ship." How do you do this without including test code in the production image?
    
    - **A:** Build one image with the production Dockerfile. At test time, override the `CMD` or `ENTRYPOINT` to run the test script: `docker run myapp:tag /opt/app/test.sh`. The test script can live in the CI workspace and be mounted into the container, or the image can include a lightweight test script that runs health checks.
        
- **Q:** What is GitOps and how does it differ from traditional CI/CD deployment?
    
    - **A:** GitOps uses Git as the single source of truth for deployment state. A tool like ArgoCD watches the Git repo and automatically syncs the cluster to match. Traditional CI/CD has the pipeline push changes to the cluster directly. GitOps provides better audit trails (Git history), drift detection, and rollback (Git revert).
        

### 🔴 Senior

- **Q:** Describe the complete supply chain from `git push` to production deployment, incorporating the book's pipeline and modern security gates.
    
    - **A:** (1) Git push triggers CI via webhook. (2) CI builds image with immutable tag (semver + SHA). (3) Hadolint lints Dockerfile. (4) Unit tests run by overriding CMD inside the built image. (5) Docker Compose spins up integration environment; integration tests run. (6) Trivy scans image for CVEs; fail on CRITICAL/HIGH. (7) Cosign signs the image. (8) Image pushed to private registry. (9) GitOps tool (ArgoCD) detects manifest update in Git repo (new image tag). (10) ArgoCD syncs the cluster, deploying the signed image. (11) Kubernetes admission controller verifies signature and security context before pod creation. Rollback = revert Git commit.
        
- **Q:** A team wants to use `latest` tags in their GitOps repo because "it's simpler." How do you convince them otherwise?
    
    - **A:** `latest` destroys reproducibility and rollback. If production breaks, you can't correlate the running container to a Git commit or CI build. Immutable tags (semver + SHA) let you trace any running container back to its source code, build logs, and scan results. In GitOps, the Git repo's history becomes your deployment audit trail — but only if the manifest contains immutable references.
        

---

## 9.5.7 Flashcards

Table

|Q|A|
|:--|:--|
|What are the 4 steps in the book's pipeline?|Trigger → Build → Test → Push|
|How do you test the exact image that ships?|Override CMD at runtime|
|What tool watches Git and syncs the cluster?|ArgoCD, Flux|
|What is the single source of truth in GitOps?|Git repository|
|What does drift detection mean?|Tool detects and reverts manual cluster changes|
|What gate blocks images with CRITICAL CVEs?|Vulnerability scanning (Trivy, Clair)|
|What signs images for supply chain integrity?|Cosign, Docker Content Trust|
|Why use Docker Compose in CI?|Spin up real dependencies for integration tests|
|What does Hadolint check?|Dockerfile best practices|
|How do you rollback in GitOps?|Revert the Git commit|

---

## 9.5.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Immutable tags in CI|Reproducible builds and deployments|
|Testing exact image|Guarantees what ships is what was tested|
|Vulnerability scan gate|Prevents CVEs from reaching registry|
|Image signing|Supply chain integrity|
|GitOps|Automated, auditable, self-healing deployments|
|Pipeline as code|Version-controlled, reviewable CI/CD|
|Docker Compose in CI|Realistic integration testing|
|Separate PR vs merge pipelines|Security (no deploy on PR)|

---

## 9.5.9 Kubernetes Bridge

Table

|Docker/Compose CI|Kubernetes/GitOps|
|:--|:--|
|`docker build`|Kaniko, BuildKit, or cluster builder|
|`docker run ... test.sh`|Kubernetes Job for testing|
|`docker push`|Registry push (same)|
|Compose for integration tests|Kind, K3s, or ephemeral test namespace|
|GitOps manifest update|ArgoCD Application, Flux Kustomization|
|Immutable tags|Pod `image` field with digest|
|Image signing|Cosign verification at admission|
|`docker scan`|Admission controller (Kyverno, OPA)|

---

## 9.5.10 Lesson Complete

**What you should know:**

- The book's 4-step pipeline is the foundation: trigger → build → test → push
    
- Test the exact image that ships by overriding CMD, not by building a separate test image
    
- Modern pipelines add gates: lint, scan, sign
    
- GitOps uses Git as the single source of truth, with automated cluster sync and drift detection
    
- Immutable tags are non-negotiable for traceability and rollback
    

---

---

# 📘 Chapter 9 — Lesson 9.6: Observability in Production

_Main content: Structured logging, metrics, health checks, and tracing. Book content woven in as conceptual foundation: Logging & Monitoring (pages 224–225), The DevOps Pipeline (pages 230–234)._

---

## 9.6.1 Three-Level Summary

### ⏱️ 30 Seconds

> Production observability means: 
> 	- apps log structured JSON to stdout, 
> 	- expose `/health` 
> 	- and `/metrics` endpoints, 
> 	- and propagate trace IDs across requests. 
> Docker captures stdout; the platform centralizes it. You can't debug what you can't see.

### ⏱️ 5 Minutes

> - The book divides observability into **logging** and **monitoring**. 
> - For logging, Docker captures stdout/stderr, but by default it stays local — the platform centralizes it. The application contract is simple: emit structured logs to stdout. 
> - For monitoring, Docker's standardized health checks simplify health assessment across all applications. 
> - The book mentions Prometheus and APM vendors (Datadog, New Relic, Honeycomb) as platforms that aggregate metrics.
> 
> We extend this to the **three pillars of observability**: 
> 	- logs (timestamped events), 
> 	- metrics (numeric measurements over time), 
> 	- and traces (request flow across services). 
> Structured JSON logs enable parsing and alerting. 
> A `/metrics` endpoint (Prometheus format) allows the platform to scrape performance data. Distributed tracing (OpenTelemetry) follows requests across microservices. 
> The book's pipeline testing (pages 230–234) connects here: 
> 	the same health check used in CI gates becomes the liveness probe in production.

### ⏱️ 30 Minutes (Full Breakdown)

#### The Book's Foundation: Logging

The book states (pages 224–225):

> _"Docker can collect all the logs from your containers and ship them somewhere. But by default, that somewhere is not even off of the local system... your platform will be responsible for handling logs from lots of applications on lots of systems, so you'll probably want to centralize these logs into a system that significantly improves visibility and simplifies troubleshooting."_

And the critical application contract:

> _"From the application's standpoint, you only need to make sure it sends them to stdout or stderr and let Docker or the platform handle the rest."_

**The observability connection:** stdout is the universal interface. But _what_ you emit to stdout matters. Plain text logs are hard to parse at scale. Structured JSON enables filtering, aggregation, and correlation.

---

#### The Book's Foundation: Monitoring

The book continues (page 225):

> _"The ability to health-check applications in a standardized way... means that the process for monitoring application health is simplified... systems like Prometheus... APM vendors, like New Relic, Datadog, or Honeycomb, all have first-class support for Linux containers."_

And on the shift from human to automated response:

> _"In older systems, it is generally engineers who are paged and respond to issues... In dynamic systems, this work generally moves into more automated processes that belong inside the platform... a human will still need to be the final line of defense."_

**The observability connection:** Standardized health checks are the signal that enables automation. But health checks alone are insufficient — you need metrics to detect degradation before failure, and traces to find the root cause in distributed systems.

---

#### Supplemental: The Three Pillars of Observability

**1. Logs — Timestamped Events**

Structured JSON format:

JSON

```json
{
  "timestamp": "2026-07-21T15:44:00Z",
  "level": "ERROR",
  "msg": "Database connection timeout",
  "service": "api",
  "trace_id": "abc123def456",
  "user_id": "789",
  "duration_ms": 5000,
  "error": "connection timeout after 5000ms"
}
```

**Why structured:** Log aggregators (ELK, Fluentd, CloudWatch) can index fields directly. You can query: `service:api AND level:ERROR AND duration_ms > 3000`.

**Correlation with trace IDs:** Every incoming request gets a `trace_id` propagated through all services. When a user reports an error, search by `trace_id` to see the complete request journey.

**2. Metrics — Numeric Measurements**

Prometheus exposition format:

Text

```text
# HELP http_requests_total Total HTTP requests
# TYPE http_requests_total counter
http_requests_total{method="GET",status="200",path="/api/users"} 1027
http_requests_total{method="POST",status="500",path="/api/users"} 3

# HELP process_resident_memory_bytes Resident memory size in bytes
# TYPE process_resident_memory_bytes gauge
process_resident_memory_bytes 65536000

# HELP http_request_duration_seconds HTTP request duration
# TYPE http_request_duration_seconds histogram
http_request_duration_seconds_bucket{le="0.1"} 950
http_request_duration_seconds_bucket{le="0.5"} 995
http_request_duration_seconds_bucket{le="+Inf"} 1000
```

**The RED method for services:**

- **Rate:** Requests per second (`http_requests_total`)
    
- **Errors:** Error rate (`http_requests_total{status=~"5.."}`)
    
- **Duration:** Request latency (`http_request_duration_seconds`)
    

**3. Traces — Request Flow Across Services**

OpenTelemetry trace:

plain

```plain
Trace: abc123def456
├── Span: api-gateway (0ms - 5ms)
│   └── Span: auth-service (1ms - 3ms)
│       └── Span: database (2ms - 3ms)  ← Bottleneck!
└── Span: notification-service (1ms - 4ms)
```

**Why traces matter:** In microservices, a single user request touches 5–20 services. Logs show what happened in one service; traces show the entire journey and identify which service caused latency.

هذا الجزء لا يحاول أن يعلمك أدوات مثل Prometheus أو OpenTelemetry بقدر ما يحاول أن يغير **طريقة تفكيرك** كمهندس DevOps.

الفكرة هي:

> **إذا تعطل التطبيق، كيف تعرف ماذا حدث؟**

الإجابة هي: **Observability**.

---

##### ما هي Observability؟

تخيل أن لديك تطبيقًا بسيطًا:

```
User
   │
   ▼
Nginx
   │
   ▼
API
   │
   ▼
PostgreSQL
```

أحد المستخدمين يقول:

> "الموقع بطيء."

كيف تعرف السبب؟

هل:

- الـ API بطيء؟
- قاعدة البيانات؟
- الشبكة؟
- الذاكرة ممتلئة؟
- هناك أخطاء؟

هنا يأتي دور الـ Observability.

---

الكتاب يقسمها إلى ثلاثة أشياء.

##### 1) Logs

السؤال الذي تجيب عنه:

> **ماذا حدث؟**

مثلاً:

```
10:30 User Login

10:31 Database Timeout

10:32 Connection Restored
```

أي أنها مجرد **أحداث**.

---

مثال:

```
{
  "level":"ERROR",
  "message":"Database timeout"
}
```

هذا يخبرك:

> حدث خطأ.

لكن لا يخبرك:

- كم مرة يحدث؟
- هل هو سبب البطء؟
- هل يؤثر على كل المستخدمين؟

---

##### 2) Metrics

السؤال الذي تجيب عنه:

> **كيف أداء النظام؟**

ليست أحداثًا.

بل أرقامًا.

مثلاً:

```
CPU = 90%

RAM = 70%

Requests/sec = 500

Latency = 120 ms
```

---

مثال.

لو رأيت:

```
CPU

10%

15%

20%

95%
```

تعرف أن هناك مشكلة قبل أن يشتكي المستخدم.

---

لهذا يقول الكتاب:

Health Check وحده لا يكفي.

لماذا؟

لأن:

Health Check قد يكون:

```
Healthy
```

لكن:

```
Latency = 4 seconds
```

أي أن التطبيق يعمل...

لكن ببطء شديد.

---

##### 3) Traces

وهذا هو الجزء الذي يحير معظم الناس.

السؤال الذي يجيب عنه:

> **أين حدثت المشكلة؟**

وليس:

> ماذا حدث؟

---

تخيل تطبيق Microservices.

```
User

↓

API Gateway

↓

Auth

↓

Orders

↓

Payment

↓

Inventory

↓

Database
```

طلب واحد من المستخدم مر على:

6 خدمات.

---

الآن المستخدم يقول:

> "شراء المنتج استغرق 10 ثوان."

من السبب؟

هل:

Gateway؟

Auth؟

Orders؟

Database؟

لا تعرف.

---

هنا يأتي Trace.

---

الكتاب رسم:

```
Trace

API Gateway

↓

Auth

↓

Database
```

ويقول:

```
Database

← Bottleneck
```

أي أن قاعدة البيانات أخذت معظم الوقت.

---

إذن:

Logs

تخبرك:

> ماذا حدث؟

Metrics

تخبرك:

> هل النظام جيد أم سيئ؟

Traces

تخبرك:

> أين المشكلة؟

---

##### لماذا الثلاثة معًا؟

لنفترض:

أحد العملاء اشتكى.

---

###### Logs

```
ERROR

Database timeout
```

تعرف أن هناك Timeout.

لكن لا تعرف لماذا.

---

###### Metrics

```
CPU

98%
```

تعرف أن السيرفر تحت ضغط.

لكن لا تعرف أي طلب تسبب بذلك.

---

###### Trace

```
Request

↓

API

5 ms

↓

Database

4800 ms
```

الآن تعرف أن:

السبب الحقيقي هو Database.

---

لهذا يسمونها:

Three Pillars.

أي:

كل واحد يكمل الآخر.

---

##### ما معنى Trace ID؟

هذا مهم جدًا.

الكتاب كتب:

```
trace_id

abc123
```

تخيل أن المستخدم ضغط:

```
Buy Now
```

فيتم إعطاء هذا الطلب رقمًا.

مثلاً:

```
abc123
```

ثم ينتقل مع الطلب.

```
Gateway

trace abc123

↓

API

trace abc123

↓

Redis

trace abc123

↓

Database

trace abc123
```

كل خدمة تسجل نفس الرقم.

---

بعد أسبوع يقول العميل:

> الطلب لم ينجح.

يعطيك الوقت.

تبحث عن:

```
abc123
```

فتجد رحلة الطلب كاملة.

بدل أن تبحث في ملايين الأسطر.

---

##### لماذا يقول Health Checks ليست كافية؟

لأن:

Health Check يقول فقط:

```
Healthy
```

أو

```
Unhealthy
```

ولا أكثر.

---

لكن قد يكون التطبيق:

```
Healthy
```

وفي نفس الوقت:

```
Latency

5 seconds
```

أي أن الموقع بطيء جدًا.

Health Check لن يخبرك بذلك.

---

##### لماذا ذكر Prometheus وDatadog؟

لأنها أدوات تجمع:

Metrics.

---

ولماذا ذكر ELK؟

لأنه يجمع:

Logs.

---

ولماذا ذكر OpenTelemetry؟

لأنه يجمع:

Traces.

---

##### ماذا يقصد بالفقرة التي قبلها؟

هذه الفقرة مهمة جدًا:

> _"In older systems, it is generally engineers who are paged and respond to issues..."_

يقصد:

**في الماضي**، إذا تعطل السيرفر:

```
Server Down

↓

يتصل النظام بالمهندس

↓

المهندس يستيقظ

↓

يدخل SSH

↓

يحاول الإصلاح
```

كل شيء يعتمد على الإنسان.

---

أما اليوم مع Kubernetes والمنصات الحديثة:

```
Health Check Failed

↓

Kubernetes

↓

Restart Container
```

أو:

```
CPU مرتفع

↓

Horizontal Pod Autoscaler

↓

يشغل Pod جديدًا
```

أي أن المنصة تعالج كثيرًا من المشاكل تلقائيًا، ولا تستدعي المهندس إلا إذا لم تستطع حلها بنفسها.

---

###### الخلاصة التي يريد الكتاب أن يوصلك إليها

الكتاب يريد أن يغيّر طريقة التفكير من:

> **"كيف أعرف أن التطبيق يعمل؟"**

إلى:

> **"كيف أجعل النظام يصف حالته بنفسه، ويكتشف المشاكل، ويعطي المنصة معلومات كافية لتتخذ قرارات تلقائية؟"**

ولهذا تحتاج إلى الثلاثة معًا:

- **Logs**: تخبرك **ماذا حدث** (الأحداث والرسائل).
- **Metrics**: تخبرك **كيف أداء النظام** (الأرقام والاتجاهات، مثل معدل الطلبات واستهلاك الموارد).
- **Traces**: تخبرك **أين حدثت المشكلة** داخل رحلة الطلب بين الخدمات.

ولهذا السبب تُسمى **Three Pillars of Observability**: كل ركن يجيب عن سؤال مختلف، وعند جمعها تحصل على صورة كاملة عن حالة النظام بدلاً من الاعتماد على نوع واحد من البيانات فقط.

---

#### Supplemental: Health Checks → Production Probes ==مجسات==

The book's health checks (Chapter 6) become Kubernetes probes:

Table

Table

|Probe Type|Purpose|Failure Action|
|:--|:--|:--|
|**Liveness**|Is the process alive?|Restart container|
|**Readiness**|Is the app ready for traffic?|Remove from load balancer|
|**Startup**|Has the app finished starting?|Delay liveness/readiness checks|

**Example:**

yaml

```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 10
  periodSeconds: 5

readinessProbe:
  httpGet:
    path: /ready
    port: 5000
  initialDelaySeconds: 5
  periodSeconds: 3
```

**The book's pipeline connection:** The same `/health` endpoint used in CI testing (`docker run ... /opt/app/test.sh`) becomes the liveness probe in production. Test what you ship; ship what you test.

هذا الجزء يريد أن يربط بين **ما تعلمته في Docker** وما ستتعلمه في **Kubernetes**.

الفكرة الأساسية هي:

> **الـ Health Check الذي كنت تكتبه في Docker يتحول في Kubernetes إلى Probes أكثر ذكاءً.**

---

##### أولاً: تذكر Docker Health Check

في Docker كنت تكتب مثلاً:

```
HEALTHCHECK CMD curl -f http://localhost:5000/health || exit 1
```

أو في Compose:

```
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
```

نتيجته تكون فقط:

```
healthy

أو

unhealthy
```

وهذا كل شيء.

Docker لا يعرف ماذا يفعل أكثر من ذلك.

---

##### في Kubernetes

Kubernetes أخذ نفس الفكرة...

ثم قسمها إلى **3 أنواع**.

---

##### 1) Liveness Probe

السؤال الذي تسأله:

> **هل التطبيق ما زال حيًا؟**

وليس:

> هل هو جاهز للمستخدم؟

---

مثلاً:

```
API

↓

دخل في Deadlock

↓

لم يعد يرد
```

الـ Liveness Probe يحاول الوصول إلى:

```
/health
```

إذا لم يرد.

يقول Kubernetes:

> هذا التطبيق مات.

ثم يفعل:

```
Kill Container

↓

Start New Container
```

ولهذا الجدول يقول:

```
Failure Action

Restart Container
```

---

##### مثال

```
livenessProbe:
  httpGet:
    path: /health
```

كل:

```
5 seconds
```

يرسل طلبًا إلى:

```
GET /health
```

إذا حصل:

```
200
```

فكل شيء جيد.

إذا حصل:

```
500
```

عدة مرات.

سيعيد تشغيل الحاوية.

---

##### 2) Readiness Probe

هذا مختلف تمامًا.

السؤال هنا:

> **هل التطبيق جاهز لاستقبال المستخدمين؟**

قد يكون التطبيق يعمل...

لكن غير جاهز.

---

مثال.

عند تشغيل API.

يحتاج:

- الاتصال بقاعدة البيانات.
- تحميل Cache.
- الاتصال بـ Redis.

قد يستغرق:

```
20 seconds
```

---

في هذه الفترة.

التطبيق:

```
Running
```

لكن إذا وصل مستخدم.

سيفشل.

---

إذن:

```
Liveness

↓

Alive
```

لكن:

```
Readiness

↓

Not Ready
```

---

ماذا يفعل Kubernetes؟

لا يعيد تشغيله.

بل يقول للـ Load Balancer:

> لا ترسل له أي طلبات.

ولهذا كتب:

```
Failure Action

Remove from Load Balancer
```

أي:

الحاوية تبقى تعمل...

لكن لا يصلها Traffic.

---

##### مثال

لديك:

```
Pod A

Ready
```

```
Pod B

Ready
```

```
Pod C

Not Ready
```

الـ Service سيرسل الطلبات إلى:

```
A

B
```

ولن يرسل شيئًا إلى:

```
C
```

حتى يصبح:

```
Ready
```

---

##### 3) Startup Probe

هذا النوع أضيف لاحقًا.

ويحل مشكلة التطبيقات البطيئة في الإقلاع.

---

مثلاً:

Odoo.

أنت تعرف أنه قد يحتاج:

```
45 seconds
```

حتى يبدأ.

---

لو استخدمت فقط:

```
Liveness
```

بعد:

```
10 seconds
```

سيقول:

> التطبيق لا يعمل.

ثم:

```
Restart
```

ثم:

```
Restart
```

ثم:

```
Restart
```

ولن يعمل أبدًا.

---

هنا يأتي:

```
Startup Probe
```

ويقول:

> انتظر حتى ينتهي التطبيق من الإقلاع.

ولا تبدأ:

- Liveness
- Readiness

قبل ذلك.

ولهذا كتب:

```
Delay liveness/readiness checks
```

---

##### مثال الجدول

|Probe|السؤال|إذا فشل|
|---|---|---|
|Liveness|هل التطبيق حي؟|Restart|
|Readiness|هل يستطيع استقبال المستخدمين؟|Remove from Load Balancer|
|Startup|هل انتهى من الإقلاع؟|استمر بالانتظار ولا تبدأ الفحوص الأخرى|

---

##### ماذا يقصد آخر فقرة؟

هذه أهم جملة.

> The same `/health` endpoint used in CI testing becomes the liveness probe in production.

يعني:

لا تكتب:

```
/health
```

مرة للـ CI.

ثم:

```
/health2
```

للـ Kubernetes.

---

بل:

نفس Endpoint.

مثلاً:

```
GET /health
```

---

في CI

```
GitHub Actions

↓

docker run

↓

curl /health

↓

Passed
```

---

وفي Production

```
Kubernetes

↓

GET /health

↓

Passed
```

---

أي أنك تختبر:

نفس الشيء.

---

ولهذا كتب:

> **Test what you ship; ship what you test.**

أي:

> **اختبر ما ستنشره، وانشر ما اختبرته.**

وهذه من أهم مبادئ DevOps.

لا تجعل بيئة الاختبار تختلف عن بيئة الإنتاج.

---

##### لماذا هذه فكرة ممتازة؟

تخيل أنك اختبرت:

```
/test
```

في CI.

لكن Kubernetes يستخدم:

```
/health
```

قد ينجح الاختبار.

لكن يفشل الإنتاج.

---

أما إذا كان الاثنان يستخدمان:

```
/health
```

فأنت تضمن أن ما نجح في الاختبار...

هو نفسه الذي سيُستخدم في الإنتاج.

---

###### اربطها بما تعرفه في Docker

الرحلة الطبيعية تكون هكذا:

```
Dockerfile
    │
    ├── HEALTHCHECK /health
    │
    ▼
Docker Compose
    │
    ├── depends_on:
    │     condition: service_healthy
    │
    ▼
CI Pipeline
    │
    ├── docker run
    ├── curl /health
    │
    ▼
Kubernetes
    │
    ├── startupProbe
    ├── readinessProbe
    └── livenessProbe
```

أي أن **فكرة الـ Health Check نفسها لا تتغير**، وإنما تصبح أكثر تخصصًا في Kubernetes:

- **Startup Probe**: هل انتهى التطبيق من الإقلاع؟
- **Readiness Probe**: هل هو جاهز لاستقبال الطلبات؟
- **Liveness Probe**: هل ما زال حيًا ويعمل بشكل صحيح؟
---

## 9.6.2 Analogy Engine

> **The book's logging advice is like a restaurant kitchen's ticket printer.**
> 
> Every order (event) prints on a ticket (log line). The chef doesn't file the ticket in a drawer inside the kitchen — they stick it on a rail where anyone can see it (stdout). At the end of the night, the manager collects all tickets to analyze speed and errors (centralized logging). If the chef filed tickets in a personal notebook inside the kitchen (container filesystem), the manager would never see them — they'd be thrown out with the trash when the kitchen closes (container dies).

> **Metrics are like a car's dashboard.**
> 
> You don't wait for the engine to explode to check the oil. The dashboard shows temperature, RPM, fuel level continuously. A spike in temperature (metric) warns you before engine failure (outage). Prometheus is the dashboard; Grafana is the display. Alerts are the check-engine light.

> **Traces are like a package tracking number.**
> 
> You ship a package from New York to Tokyo. The tracking number lets you see: departed NY hub, arrived Anchorage, cleared customs in Tokyo, out for delivery. Without tracking, if the package is late, you don't know _where_ it's stuck. Trace IDs let you follow a request through every microservice and identify the bottleneck.

---

## 9.6.3 Three-Level Explanation

### 🟢 Beginner

Make your app print logs to stdout in JSON format. Add a `/health` endpoint that returns 200 if the app is okay. Don't write log files inside the container — they disappear when it restarts. In production, a tool like Prometheus collects metrics from your app.

### 🟡 Intermediate

The book's contract with the platform is: app logs to stdout/stderr, Docker captures it, the platform centralizes it. But plain text logs are hard to parse — use structured JSON with fields like `timestamp`, `level`, `service`, and `trace_id`. Expose a `/metrics` endpoint in Prometheus format so the platform can scrape RED metrics (Rate, Errors, Duration). Health checks from the book's pipeline become production probes: liveness (restart if dead), readiness (remove from traffic if not ready), startup (give slow apps time). The book emphasizes that monitoring moves from human-paged response to automated platform intervention — but this requires high-quality signals.

### 🔴 Production

Observability is not a feature you bolt on — it's a requirement for operating distributed systems. The three pillars serve different purposes: logs answer "what happened," metrics answer "how is it trending," traces answer "where is the bottleneck." Implement **correlation IDs**: every incoming request gets a `trace_id` propagated through headers to all downstream services. This lets you reconstruct the entire request journey from any single log line. Use **sampling** for traces (1% in high-traffic systems) to avoid overhead. Set **SLOs** (Service Level Objectives) based on metrics: "99th percentile latency < 200ms." Alert on SLO burn rate, not absolute thresholds. The book's warning that "a human will still need to be the final line of defense" means observability dashboards and runbooks must be designed for human incident response when automation fails.

---

## 9.6.4 Hands-On Lab: Implementing the Three Pillars

_Estimated time: 40–50 minutes_

### Step 1: Structured Logging App

bash

```bash
mkdir ~/ch9-obs-lab && cd ~/ch9-obs-lab
```

**`app.py`:**

Python

```python
import json
import sys
import os
import time
import random
from datetime import datetime, timezone
from flask import Flask, request

app = Flask(__name__)

def log_event(level, msg, **extra):
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": level,
        "msg": msg,
        "service": "api",
        "trace_id": request.headers.get("X-Trace-ID", "unknown"),
        **extra
    }
    print(json.dumps(entry), flush=True)

@app.route('/')
def hello():
    log_event("INFO", "Request received", path="/", method="GET")
    return "Hello\n"

@app.route('/slow')
def slow():
    duration = random.uniform(0.1, 0.5)
    time.sleep(duration)
    log_event("WARN", "Slow endpoint called", duration_ms=int(duration*1000))
    return f"Slow response ({duration:.2f}s)\n"

@app.route('/error')
def error():
    log_event("ERROR", "Simulated error", path="/error")
    return "Error\n", 500

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

@app.route('/metrics')
def metrics():
    # Simple Prometheus-format metrics
    return """# HELP http_requests_total Total requests
# TYPE http_requests_total counter
http_requests_total{method="GET",status="200"} 100

# HELP process_resident_memory_bytes Memory usage
# TYPE process_resident_memory_bytes gauge
process_resident_memory_bytes 45056000
""", 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    log_event("INFO", "Starting application", port=5000)
    app.run(host='0.0.0.0', port=5000)
```

**`Dockerfile`:**

dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN pip install flask
COPY app.py .
USER nobody
CMD ["python", "app.py"]
```

**`compose.yaml`:**

yaml

```yaml
services:
  api:
    build: .
    ports:
      - "5000:5000"
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
      interval: 5s
      timeout: 3s
      retries: 3
```

Run:

bash

```bash
docker compose up -d --build
```

### Step 2: Verify Structured Logging

bash

```bash
# Generate some traffic
curl -H "X-Trace-ID: abc123" http://localhost:5000/
curl -H "X-Trace-ID: abc123" http://localhost:5000/slow
curl -H "X-Trace-ID: def456" http://localhost:5000/error

# View structured logs
docker compose logs -f api
```

**Observe:** Each log line is valid JSON with `timestamp`, `level`, `msg`, `service`, and `trace_id`.

### Step 3: Verify Metrics Endpoint

bash

```bash
curl http://localhost:5000/metrics
```

**Observe:** Prometheus-format metrics. In production, Prometheus would scrape this every 15–30 seconds.

### Step 4: Verify Health Check

bash

```bash
docker compose ps
# Should show "healthy"

docker inspect --format='{{.State.Health.Status}}' $(docker compose ps -q api)
# Output: healthy
```

### Step 5: Simulate Trace Correlation

bash

```bash
# In one terminal, watch logs
docker compose logs -f api | grep abc123

# In another, generate a traced request
curl -H "X-Trace-ID: abc123" http://localhost:5000/
curl -H "X-Trace-ID: abc123" http://localhost:5000/slow
```

**Result:** All log lines for that request share `trace_id: abc123`, enabling correlation across services.

### Step 6: Simulate the Book's Pipeline Test with Observability

bash

```bash
# Build image
docker compose build

# Test the exact image (book's pattern)
docker run --rm $(docker compose config --format=json | python3 -c "import sys,json; print(json.load(sys.stdin)['services']['api']['image'])" 2>/dev/null || echo "ch9-obs-lab-api") \
  sh -c 'python -c "
import urllib.request
import sys
try:
    r = urllib.request.urlopen(\"http://localhost:5000/health\")
    print(\"Health: PASS\" if r.status == 200 else \"Health: FAIL\")
    sys.exit(0 if r.status == 200 else 1)
except Exception as e:
    print(f\"Health: FAIL - {e}\")
    sys.exit(1)
"'

# Better: test against running container
docker compose up -d
docker compose exec api sh -c 'sleep 1; curl -sf http://localhost:5000/health && echo "Result: SUCCESS!" || echo "Result: FAILURE!"'
```

### Cleanup

bash

```bash
docker compose down
cd ~ && rm -rf ~/ch9-obs-lab
```

---

## 9.6.5 Troubleshooting Scenario

**Scenario:** Your app logs to `/var/log/app.log` inside the container. You can't see logs with `docker logs`, and when the container restarts, the logs are gone.

**Debug walkthrough:**

1. **Check the log driver**
    
    bash
    
    ```bash
    docker inspect --format='{{.HostConfig.LogConfig.Type}}' myapp
    ```
    
    Probably `json-file`, which only captures stdout/stderr.
    
2. **Check if the app writes to stdout**
    
    bash
    
    ```bash
    docker exec myapp cat /var/log/app.log
    ```
    
    The file exists inside the container but Docker doesn't know about it.
    
3. **Fix options:**
    
    - **Best:** Redirect app logs to stdout:
        
        Python
        
        ```python
        import logging
        import sys
        logging.basicConfig(stream=sys.stdout, level=logging.INFO, format='%(message)s')
        ```
        
    - **Alternative:** Symlink `/var/log/app.log` to `/dev/stdout` in Dockerfile:
        
        dockerfile
        
        ```dockerfile
        RUN ln -sf /dev/stdout /var/log/app.log
        ```
        
4. **The book's advice:** _"From the application's standpoint, you only need to make sure it sends them to stdout or stderr and let Docker or the platform handle the rest."_
    

---

## 9.6.6 Interview Questions

### 🟢 Junior

- **Q:** Where should a containerized application write its logs?
    
    - **A:** To stdout and stderr. Docker captures these; the platform centralizes them.
        
- **Q:** What is the purpose of a health check endpoint?
    
    - **A:** To tell the platform whether the application is healthy and ready to receive traffic.
        

### 🟡 Mid-Level

- **Q:** Why is structured logging (JSON) better than plain text in production?
    
    - **A:** Plain text requires regex parsing, which is fragile and slow. JSON allows the log aggregator to index fields directly, enabling fast filtering, alerting, and correlation by `trace_id`, `user_id`, etc.
        
- **Q:** The book says monitoring moves from human-paged response to automated platform intervention in dynamic systems. What signals does the platform need to do this safely?
    
    - **A:** Reliable health checks (liveness/readiness), resource metrics (CPU/memory pressure), and business metrics (error rates, latency). Without these, automated restart loops can amplify failures — imagine a container that fails health checks because its downstream database is down; restarting it endlessly doesn't help.
        

### 🔴 Senior

- **Q:** How would you implement distributed tracing across a microservice architecture?
    
    - **A:** Use OpenTelemetry to instrument each service. Incoming requests generate or propagate a `trace_id` via HTTP headers (`X-Trace-ID`). Each service creates spans for its operations, recording start time, duration, and metadata. A collector (Jaeger, Zipkin, Honeycomb) aggregates spans into traces. Sampling (1–10%) controls overhead. Correlate logs by including `trace_id` in every log entry.
        
- **Q:** The book notes that "a human will still need to be the final line of defense." How do you design observability for human incident response?
    
    - **A:** Dashboards must answer: "What changed?" (deployment correlation), "What's affected?" (service dependency maps), and "Where's the bottleneck?" (trace waterfalls). Runbooks linked to alerts provide context. Log queries should be pre-built: "Show all errors for trace_id=X in the last hour." Metrics should use SLO-based alerting (burn rate) rather than static thresholds to reduce noise. The goal is to get a human from "paged" to "root cause" in <5 minutes.
        

---

## 9.6.7 Flashcards

Table

|Q|A|
|:--|:--|
|Where should apps write logs?|stdout/stderr|
|What format enables efficient log parsing?|Structured JSON|
|What are the three pillars of observability?|Logs, metrics, traces|
|What does a liveness probe do?|Restarts container if app is dead|
|What does a readiness probe do?|Removes container from traffic if not ready|
|What are RED metrics?|Rate, Errors, Duration|
|What is a trace_id used for?|Correlating logs across services|
|What tool scrapes Prometheus metrics?|Prometheus server|
|What does the book say about monitoring in dynamic systems?|Moves from human response to automated platform intervention|
|What is the 12-factor logging standard?|Log to stdout/stderr, not files|

---

## 9.6.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|stdout logging|Platform contract; required for centralized observability|
|Structured JSON|Enables filtering, alerting, and correlation|
|Health checks|Standardized monitoring input for platform automation|
|`/metrics` endpoint|Prometheus scraping for RED metrics|
|Trace IDs|Cross-service request correlation|
|SLO-based alerting|Reduces noise, focuses on user impact|
|Pre-built runbooks|Human incident response efficiency|
|The book's pipeline testing|Health checks tested in CI become production probes|

---

## 9.6.9 Kubernetes Bridge

Table

|Docker/Compose|Kubernetes|
|:--|:--|
|`docker logs`|`kubectl logs`|
|`healthcheck` in Compose|`livenessProbe`, `readinessProbe`, `startupProbe`|
|`docker stats`|`kubectl top pod` + metrics-server|
|stdout logging|Container runtime captures same stdout/stderr|
|JSON logs|Fluent Bit / Fluentd parse and forward|
|Prometheus `/metrics`|PodMonitor / ServiceMonitor for scraping|
|Trace headers|Istio/Linkerd auto-inject trace propagation|

---

## 9.6.10 Lesson Complete

**What you should know:**

- The platform contract is simple: log to stdout, expose health checks, emit metrics
    
- The three pillars (logs, metrics, traces) answer different questions
    
- Structured JSON with trace IDs enables correlation across services
    
- The book's health checks tested in CI become production probes
    
- Observability is the signal that makes automated platform intervention possible — and human incident response effective when automation fails
    

---

---

# 📘 Chapter 9 — Lesson 9.7: Security Deep Dive

_Main content: seccomp, AppArmor/SELinux, rootless containers, and supply chain security. Book content woven in as conceptual foundation: Production concerns stack (Figure 9-1, page 221), Runtime hardening context._

---

## 9.7.1 Three-Level Summary

### ⏱️ 30 Seconds

> Production container security means: 
> 	- drop all capabilities, 
> 	- use seccomp and AppArmor profiles, 
> 	- run rootless Docker where possible, 
> 	- sign images, 
> 	- and scan everything. 
> Defense in depth — no single layer is enough.

### ⏱️ 5 Minutes

> The book's production concern stack (Figure 9-1, page 221) shows Docker handling packaging/delivery while the platform handles scheduling and service discovery. 
> 
> Security spans both layers. 
> At the Docker layer: 
> 	 the image must be minimal (fewer CVEs), scanned, and signed. 
> At runtime: 
> 	the container must run as non-root with dropped capabilities, read-only root filesystem, and resource limits (Lessons 9.1–9.3). 
> 
> We go deeper: 
> 	- **seccomp** :
> 		- filters which syscalls the container can make, 
> 		- blocking dangerous ones like `mount` or `pivot_root`. 
> 	- **AppArmor/SELinux**:
> 		- enforce mandatory access controls — what files the container can read/write. -- - 
> 	- **Rootless Docker** runs the daemon as an unprivileged user, so even if the daemon is compromised, the attacker isn't root on the host. 
> 	- **Supply chain security** means:
> 		- signing images (Cosign), 
> 		- verifying signatures at deployment (admission controllers), 
> 		- and scanning for CVEs at every stage. 
> The book's warning that "convenience and security are in tension ==تتعارض الراحة والأمان.== — production chooses security" is the guiding principle.

![[Screenshot 2026-07-21 at 12.21.41 PM.png]]
### ⏱️ 30 Minutes (Full Breakdown)

#### The Book's Foundation: Security in the Concern Stack

The book's Figure 9-1 (page 221) divides production concerns into Docker-handled layers (bottom) and platform-handled layers (top). Security is cross-cutting:

plain

```plain
┌─────────────────────────────────────┐
│         Application                 │  ← Your code
├─────────────────────────────────────┤
│    Service Discovery                │  ← Platform (K8s DNS)
├─────────────────────────────────────┤
│    Scheduling / Orchestration       │  ← Platform (K8s scheduler)
├─────────────────────────────────────┤
│    Monitoring / Logging             │  ← Platform (Prometheus, ELK)
├─────────────────────────────────────┤
│    Configuration                    │  ← Docker + Platform (env vars)
├─────────────────────────────────────┤
│    Networking                       │  ← Docker (bridge/overlay)
├─────────────────────────────────────┤
│    Packaging & Delivery             │  ← Docker (registry, images)
├─────────────────────────────────────┤
│    Resource Limits                  │  ← Docker (cgroups)
├─────────────────────────────────────┤
│    Job Control                      │  ← Docker (start/stop/kill)
└─────────────────────────────────────┘
        ↑
   Security spans ALL layers
```

**The hardening connection:** Each layer has its own security controls. Defense in depth means securing every layer, not just one.

---

#### Supplemental: Defense in Depth Layers ==الدفاع متعدد الطبقات==

Table

| Layer                                      | Mechanism                                 | What It Blocks                              |
| :----------------------------------------- | :---------------------------------------- | :------------------------------------------ |
| **Image**                                  | Minimal base, multi-stage, scanning       | CVEs, secret leakage                        |
| **Registry**                               | Private registry, signing, immutable tags | Tampering, tag mutation                     |
| **Runtime Identity**                       | Non-root user, user namespaces            | Host privilege escalation                   |
| **Runtime Filesystem**                     | Read-only root, `tmpfs`, volumes          | Malware persistence                         |
| **Runtime Privileges**                     | Capability dropping, `no-new-privileges`  | Kernel privilege abuse                      |
| **Runtime Syscalls**                       | seccomp profile                           | Dangerous syscalls (`mount`, `pivot_root`)  |
| **Runtime MAC** (Mandatory Access Control) | AppArmor/SELinux profile                  | Unauthorized file access                    |
| **Runtime Resources**                      | cgroups (memory/CPU limits)               | DoS on host                                 |
| **Daemon**                                 | Rootless Docker, TLS                      | Daemon compromise → host root               |
| **Platform**                               | Admission controllers, network policies   | Non-compliant deployments, lateral movement |

---

#### Supplemental: seccomp (Secure Computing Mode) — Syscall Filtering

**What is seccomp?** Secure Computing Mode filters which system calls a process can make. Docker's default seccomp profile blocks ~44 dangerous syscalls.

**Default blocked syscalls include:**

- `mount` — mount filesystems (container escape vector)
- `pivot_root` — change root filesystem
- `clock_settime` — manipulate system clock
- `reboot` — reboot the host
    

**Custom seccomp profile:**

JSON

```json
{
  "defaultAction": "SCMP_ACT_ERRNO",
  "architectures": ["SCMP_ARCH_X86_64"],
  "syscalls": [
    {
      "names": ["accept", "bind", "clone", "close", "connect", "exit", "futex", "getpid", "getrandom", "listen", "nanosleep", "open", "read", "write"],
      "action": "SCMP_ACT_ALLOW"
    }
  ]
}
```

**Usage:**

bash

```bash
docker run --security-opt seccomp=custom-profile.json myapp
```

**In Compose:**

yaml

```yaml
services:
  api:
    security_opt:
      - seccomp:custom-profile.json
```

هذا الموضوع من أكثر المواضيع التي تُسأل في مقابلات **Senior DevOps** و **Platform Engineer**، لكنه قد يبدو معقدًا في البداية. دعنا نبسطه.

---

##### أولًا: ما هو System Call؟

عندما يكتب برنامج C أو Python أو Go:

```
open("file.txt")
```

فالبرنامج **لا يفتح الملف بنفسه**.

بل يطلب من نواة Linux (Kernel):

> "من فضلك افتح هذا الملف."

هذا الطلب يسمى **System Call (syscall)**.

أي أن الـ **System Call هي الباب الوحيد** الذي يتواصل من خلاله أي برنامج مع الـ Kernel.

أمثلة:

```
Program
   │
   ├── read()
   ├── write()
   ├── open()
   ├── fork()
   ├── mount()
   └── socket()
           │
           ▼
        Linux Kernel
```

كل شيء يحتاجه البرنامج من النظام يمر عبر syscalls.

---

##### لماذا هذا مهم أمنيًا؟

إذا تمكن مهاجم من تشغيل كود داخل الـ Container، فهو أيضًا سيستخدم syscalls.

مثلاً يريد أن:

- يركب Filesystem جديد (`mount`)
- يغير Root Filesystem (`pivot_root`)
- يعيد تشغيل الجهاز (`reboot`)
- يغير وقت النظام (`clock_settime`)

كل هذه العمليات تمر عبر الـ Kernel.

إذن لو منعنا هذه الـ syscalls...

لن يستطيع تنفيذها حتى لو نجح في تشغيل كود داخل الحاوية.

وهنا يأتي دور **seccomp**.

---

##### ما هو seccomp؟

الاسم اختصار لـ:

> **Secure Computing Mode**

وهو ميزة في Linux تسمح بإنشاء **فلتر للـ syscalls**.

الفكرة:

```
Program
     │
     ▼
 seccomp Filter
     │
 ┌── Allowed ✔
 │
 └── Blocked ✖
     │
     ▼
 Linux Kernel
```

أي قبل أن يصل الطلب إلى الـ Kernel...

يمر أولًا على seccomp.

---

##### Docker يستخدم seccomp افتراضيًا

عندما تشغل:

```
docker run nginx
```

Docker لا يسمح للحاوية بكل syscalls.

بل يستخدم **Default seccomp profile**.

هذا الـ Profile يمنع حوالي **44 syscall** تعتبر خطيرة.

لذلك أنت تستخدم seccomp حتى لو لم تكتب أي إعدادات.

---

##### لماذا يمنع mount؟

مثلاً يوجد syscall:

```
mount()
```

وظيفته:

```
mount /dev/sdb /mnt
```

لو استطاع Container تنفيذه...

قد يحاول تركيب أجزاء من نظام المضيف (Host).

وهذا قد يساعد في **الهروب من الحاوية (Container Escape)**.

لذلك Docker يمنعه.

---

##### لماذا يمنع pivot_root؟

`pivot_root()`

يغير الـ Root Filesystem بالكامل.

هذا شيء تحتاجه أدوات إنشاء الحاويات أثناء الإعداد، لكنه ليس شيئًا يحتاجه تطبيق ويب عادي أثناء التشغيل.

لذلك يمنع.

---

##### لماذا يمنع reboot؟

تخيل تطبيق Flask يستطيع تنفيذ:

```
reboot()
```

سيعيد تشغيل السيرفر بالكامل!

واضح لماذا هذا ممنوع.

---

##### لماذا يمنع clock_settime؟

إذا استطاع المهاجم تغيير الساعة:

- قد يفسد الـ Logs.
- قد يؤثر على الشهادات (Certificates).
- قد يسبب مشاكل في بروتوكولات التشفير.
- قد يربك أنظمة المراقبة.

لذلك يُمنع أيضًا.

---

##### ماذا يعني هذا الملف؟

```
{
  "defaultAction": "SCMP_ACT_ERRNO"
}
```

هذه أهم سطر.

معناه:

> أي syscall غير موجودة في القائمة...

```
ممنوعة
```

وسيعيد النظام Error.

أي أن السياسة هنا هي:

```
Everything is denied
```

إلا ما تسمح به أنت.

---

##### ثم تأتي القائمة

```
"names": [
   "read",
   "write",
   "open",
   "close"
]
```

أي:

اسمح بهذه syscalls فقط.

مثلاً:

```
read()
```

مسموح

```
write()
```

مسموح

```
open()
```

مسموح

أما:

```
mount()
```

غير موجود.

إذن...

```
Permission denied
```

---

##### ماذا يعني

```
SCMP_ACT_ALLOW
```

يعني:

اسمح بهذه syscall.

---

بينما

```
SCMP_ACT_ERRNO
```

يعني:

لا تنفذها.

وأرجع Error للبرنامج.

---

##### لماذا توجد clone؟

لاحظ:

```
clone
```

هذه syscall ينشئ بها Linux Process أو Thread جديدًا.

لو منعتها...

لن يستطيع Python إنشاء Threads.

ولا Java.

ولا Go.

فتتوقف برامج كثيرة.

لذلك هي مسموحة.

---

##### كيف يستخدم Docker هذا الملف؟

```
docker run \
--security-opt seccomp=custom-profile.json \
myapp
```

أي:

لا تستخدم الـ Default Profile.

بل استخدم هذا الملف.

---

##### وفي Compose

```
services:
  api:
    security_opt:
      - seccomp:custom-profile.json
```

أي نفس الفكرة.

---

##### هل سنكتب ملفات seccomp بأنفسنا؟

في معظم الشركات: **لا**.

السيناريو المعتاد هو:

- استخدام **Docker Default seccomp profile**، لأنه مناسب لمعظم التطبيقات.
- تعديل أو إنشاء Profile مخصص فقط إذا كان لديك تطبيق ذو متطلبات خاصة أو متطلبات أمنية صارمة.

كتابة Profile مخصص تتطلب معرفة دقيقة بالـ syscalls التي يحتاجها التطبيق؛ إذا منعت syscall ضرورية، قد يتوقف التطبيق عن العمل.

---

##### كيف يرتبط seccomp ببقية طبقات الحماية؟

تخيل مهاجمًا اخترق تطبيقك داخل الحاوية:

1. **Non-root User** يمنعه من الحصول على صلاحيات مرتفعة داخل الحاوية.
2. **Read-only Filesystem** يمنعه من تعديل ملفات النظام.
3. **Capability Dropping** يسحب منه صلاحيات Linux غير الضرورية.
4. **seccomp** يمنعه من استدعاء syscalls الحساسة حتى لو حاول ذلك.
5. **AppArmor أو SELinux** يفرض قيودًا إضافية على الملفات والموارد التي يمكنه الوصول إليها.

كل طبقة لا تغني عن الأخرى، لكنها تجعل الهجوم أصعب بكثير وتحد من تأثيره إذا نجح في اختراق التطبيق.

---

#### Supplemental: AppArmor / SELinux — Mandatory Access Control

**AppArmor (Ubuntu/Debian):** Profile-based MAC. Defines what files a process can access.

**Default Docker AppArmor profile:** `docker-default` — restricts container processes from accessing host files, raw network sockets, etc.

**Custom AppArmor profile:**

bash

```bash
# Load profile
sudo apparmor_parser -r -W /etc/apparmor.d/docker-myapp

# Run with profile
docker run --security-opt apparmor=docker-myapp myapp
```

**SELinux (RHEL/CentOS/Fedora):** Label-based MAC. Every file and process has a label; access is granted only if labels match.

**Docker SELinux modes:**

- `--security-opt label=type:container_t` — standard container
- `--security-opt label=disable` — **dangerous**, disables SELinux
    

**The book's context:** The book mentions that "the platform" handles concerns above Docker. In Kubernetes, Pod Security Standards enforce these controls automatically.



هذا الموضوع يكمل ما شرحناه عن **seccomp**، لكن الفرق بينهما مهم جدًا.

- **seccomp** يتحكم في: _ما هي الـ System Calls التي يستطيع البرنامج تنفيذها؟_
- **AppArmor / SELinux** يتحكمان في: _ما هي الملفات والموارد التي يستطيع البرنامج الوصول إليها؟_

أي أنهما طبقتان مختلفتان من الحماية.

---

##### أولًا: ما هو MAC؟

MAC اختصار لـ:

> **Mandatory Access Control**

في Linux يوجد نوعان مشهوران من التحكم في الصلاحيات:

###### 1. DAC (Discretionary Access Control)

وهو النظام التقليدي الذي تعرفه.

مثلاً:

```
chmod 600 secret.txt
```

أو

```
chown ahmad file.txt
```

أي أن مالك الملف هو من يحدد من يستطيع القراءة أو الكتابة.

---

###### 2. MAC (Mandatory Access Control)

هنا حتى لو كانت صلاحيات Linux تسمح بالوصول...

يمكن لـ AppArmor أو SELinux أن يقول:

> **لا، هذا الوصول ممنوع.**

أي أن MAC يضيف طبقة فوق صلاحيات Linux التقليدية.

---

##### مثال بسيط

لنفترض أن لديك:

```
/etc/passwd
```

والتطبيق يعمل كـ root داخل الحاوية.

عادةً يستطيع قراءة الملف.

لكن AppArmor قد يقول:

```
❌ يمنع الوصول
```

رغم أن Linux نفسه يسمح.

---

##### AppArmor

يستخدم غالبًا في:

- Ubuntu
- Debian

فكر فيه كأنه **قائمة قوانين (Profile)** لكل برنامج.

مثلاً:

```
برنامج nginx

✔ يستطيع قراءة

/etc/nginx

✔ يستطيع قراءة

/var/www

✔ يستطيع فتح المنفذ 80

❌ لا يستطيع قراءة

/etc/shadow

❌ لا يستطيع قراءة

/root
```

أي أن لكل برنامج "قائمة مسموحات".

---

##### Docker يستخدم AppArmor

على Ubuntu، عند تشغيل:

```
docker run nginx
```

يطبق Docker تلقائيًا Profile اسمه:

```
docker-default
```

هذا الـ Profile يمنع أشياء كثيرة مثل:

- الوصول إلى ملفات النظام الحساسة.
- استخدام Raw Sockets.
- بعض العمليات الإدارية التي لا يحتاجها التطبيق.

أي أنك تستفيد من AppArmor حتى بدون إعدادات إضافية.

---

##### ماذا يعني هذا؟

```
sudo apparmor_parser -r -W /etc/apparmor.d/docker-myapp
```

هذا الأمر يقوم بتحميل Profile جديد إلى النظام.

بعدها يصبح اسمه:

```
docker-myapp
```

---

ثم:

```
docker run \
--security-opt apparmor=docker-myapp \
myapp
```

أي:

> استخدم هذا الـ Profile بدلًا من `docker-default`.

---

##### SELinux

SELinux منتشر أكثر في:

- RHEL
- CentOS
- Fedora

فلسفته مختلفة قليلًا.

---

بدلاً من الاعتماد على Profiles...

يعتمد على **Labels**.

---

###### ما هي Labels؟

كل شيء في النظام يحصل على Label.

مثلاً:

```
Process A

Label:

container_t
```

و

```
File

Label:

container_file_t
```

وعندما يحاول البرنامج فتح الملف...

يقارن SELinux بين الـ Labels.

إذا كانت السياسة تسمح:

```
✔ يسمح
```

إذا لم تسمح:

```
❌ يمنع
```

---

##### مثال

تخيل:

```
Container

↓

يريد قراءة

↓

/etc/shadow
```

Linux قد يقول:

```
مسموح
```

لكن SELinux يرى أن Label الملف لا يسمح بذلك.

إذن:

```
Permission denied
```

---

##### ماذا يعني

```
--security-opt label=type:container_t
```

أي:

شغل الحاوية بالـ Label القياسي للحاويات.

وهذا هو الوضع الطبيعي.

---

##### ماذا يعني

```
--security-opt label=disable
```

يعني:

```
أوقف SELinux
```

أي أنك أزلت طبقة حماية كاملة.

ولهذا كتبوا:

> **Dangerous**

لأن أي اختراق للحاوية يصبح أخطر.

---

##### مقارنة بين AppArmor و SELinux

|AppArmor|SELinux|
|---|---|
|يعتمد على Profiles|يعتمد على Labels|
|أسهل في التعلم|أكثر قوة ومرونة|
|شائع في Ubuntu|شائع في RHEL|
|يحدد ما يستطيع البرنامج فعله|يحدد أي Process يستطيع الوصول لأي Resource|

---

##### أين يأتي Kubernetes؟

الكتاب يقول:

> المنصة (Platform) تتولى هذه الأمور.

أي أنك في Docker تدير هذه الخيارات يدويًا.

أما في Kubernetes...

فتكتب سياسة مرة واحدة.

مثلاً:

```
securityContext:
  runAsNonRoot: true
```

أو

```
securityContext:
  seccompProfile:
    type: RuntimeDefault
```

أو

```
appArmorProfile:
  type: RuntimeDefault
```

ثم تطبق على جميع الـ Pods.

وبالإضافة إلى ذلك، تستطيع **Pod Security Standards** أو سياسات مشابهة منع أي Pod يخالف قواعد الأمان، مثل تشغيل الحاويات كمستخدم root أو تعطيل seccomp أو AppArmor.

---

##### كيف تتذكر الفرق بسهولة؟

تخيل تطبيقًا داخل حاوية يريد تنفيذ هجوم:

1. **Capabilities** → هل يملك صلاحيات Linux الإضافية؟
2. **seccomp** → هل يُسمح له باستدعاء هذه الـ syscall أصلًا؟
3. **AppArmor / SELinux** → حتى لو استطاع استدعاء syscall مثل `open()`، هل يُسمح له بفتح **هذا الملف أو هذا المورد تحديدًا**؟

لذلك يمكن أن ينجح استدعاء `open()` من ناحية seccomp، ثم يُرفض الوصول إلى الملف من ناحية AppArmor أو SELinux. كل طبقة تتحقق من شيء مختلف، ولهذا تعمل معًا كجزء من استراتيجية **Defense in Depth** بدلًا من أن تكون بدائل لبعضها.


---

#### Supplemental: Rootless Docker

**The problem:** The Docker daemon runs as root. If compromised ==في حالة اختراقها==, the attacker has root on the host.

**Rootless Docker:** Runs the daemon as an unprivileged user using user namespaces.

bash

```bash
# Install rootless Docker
dockerd-rootless-setuptool.sh install

# Run containers as non-root user
docker run --rm hello-world
```

**What rootless Docker does:**

- Maps container root (UID 0) to a high UID on the host (e.g., 100000)
    
- Even if an attacker escapes as "container root," they're just UID 100000 on the host — no privileges
    

**Tradeoffs:**

- Slower performance for some operations
    
- Can't bind to ports < 1024 without additional setup
    
- Not all storage drivers work
    

---

#### Supplemental: Supply Chain Security

**Image Signing:**

bash

```bash
# Sign with Cosign
cosign sign --key cosign.key myregistry/myapp:1.0.0-sha-abc123

# Verify at deployment
cosign verify --key cosign.pub myregistry/myapp:1.0.0-sha-abc123
```

**Admission Controller (Kyverno/OPA):**

yaml

```yaml
# Kyverno policy: require signed images
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata:
  name: verify-image
spec:
  validationFailureAction: Enforce
  rules:
  - name: check-image-signature
    match:
      resources:
        kinds:
        - Pod
    verifyImages:
    - imageReferences:
      - "myregistry/myapp:*"
      attestors:
      - entries:
        - keys:
            publicKeys: |
              -----BEGIN PUBLIC KEY-----
              MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAE...
              -----END PUBLIC KEY-----
```

**The complete supply chain:**

plain

```plain
Developer pushes code
        │
        ▼
    CI Pipeline
        │
        ├── Build image (multi-stage, minimal base)
        ├── Lint Dockerfile (Hadolint)
        ├── Run tests (exact image)
        ├── Scan for CVEs (Trivy) ──► FAIL if CRITICAL
        ├── Sign image (Cosign)
        └── Push to registry
                  │
                  ▼
    Kubernetes Cluster
        │
        ├── Admission controller verifies signature
        ├── Security context enforces non-root, read-only
        ├── seccomp profile filters syscalls
        ├── AppArmor/SELinux restricts file access
        └── cgroups limit resources
```

---

## 9.7.2 Analogy Engine

> **seccomp is like a nightclub bouncer with a strict guest list.**
> 
> The bouncer (seccomp) has a list of approved guests (allowed syscalls). If someone tries to bring in a weapon (dangerous syscall like `mount`), they're immediately ejected. The default Docker profile is a well-curated list; a custom profile is a VIP-only list with even fewer names.

> **AppArmor/SELinux is like a hotel key card system.**
> 
> Your key card (security label) only opens your room and the lobby. It doesn't open other guests' rooms, the staff areas, or the electrical closet. Even if you steal someone else's card, it only opens what they're authorized for. In a container, the app might run as the same user ID, but the label restricts what files it can touch.

> **Rootless Docker is like a flight simulator.**
> 
> The pilot (container) thinks they're flying a real plane (has root inside the container). But they're actually in a simulator (user namespace) — if they crash, the real airport (host) is unaffected. The "altitude" they see is fake; their real altitude is zero (unprivileged on host).

---

## 9.7.3 Three-Level Explanation

### 🟢 Beginner

Run containers as non-root. Drop all capabilities with `cap_drop: [ALL]`. Use `read_only: true` to prevent filesystem changes. Scan images for vulnerabilities before deploying. Don't use `:latest` tags.

### 🟡 Intermediate

Defense in depth means securing every layer. At the image layer: multi-stage builds, minimal bases, `.dockerignore`, and scanning. At runtime: non-root user, read-only root, dropped capabilities, and resource limits. Go deeper with seccomp (blocks dangerous syscalls), AppArmor/SELinux (restricts file access), and rootless Docker (runs daemon as unprivileged user). Sign images with Cosign and verify signatures at deployment with admission controllers. The book's concern stack shows security spans Docker and platform layers.

### 🔴 Production

Implement a zero-trust container security model. The image is built once, scanned, signed, and never modified. Runtime enforcement is automated: admission controllers reject unsigned images or pods running as root; Pod Security Standards enforce seccomp, AppArmor, and capability restrictions cluster-wide. Rootless Docker eliminates the root daemon attack vector. Audit every layer: `docker history` shows build steps; registry logs show pull/push events; Kubernetes audit logs show API server actions. The book's warning that "convenience and security are in tension" means: developers want `privileged: true` and mounted host sockets for debugging; production requires the opposite. Security policies must be enforced by automation, not documentation.

---

## 9.7.4 Hands-On Lab: Defense in Depth

_Estimated time: 45–55 minutes_

### Step 1: Create the Application

bash

```bash
mkdir ~/ch9-security-lab && cd ~/ch9-security-lab
```

**`app.py`:**

Python

```python
from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    user = os.getenv('USER', 'unknown')
    uid = os.getuid()
    return f"Running as user={user}, uid={uid}\n"

@app.route('/check')
def check():
    # Try to read a sensitive host file (will fail with proper hardening)
    try:
        with open('/etc/shadow', 'r') as f:
            return "SECURITY FAIL: Can read /etc/shadow\n", 500
    except PermissionError:
        return "SECURITY PASS: Cannot read /etc/shadow\n"

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

**`Dockerfile`:**

dockerfile

```dockerfile
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-slim
WORKDIR /app

RUN groupadd -r appgroup && useradd -r -g appgroup appuser

COPY --from=builder /root/.local /home/appuser/.local
COPY app.py .
RUN chown -R appuser:appgroup /app

ENV PATH=/home/appuser/.local/bin:$PATH
USER appuser

EXPOSE 5000
CMD ["python", "app.py"]
```

**`requirements.txt`:**

txt

```txt
flask
```

### Step 2: Vulnerable Baseline

**`compose.vulnerable.yaml`:**

yaml

```yaml
services:
  api:
    build: .
    ports:
      - "5000:5000"
    # No hardening at all
```

bash

```bash
docker compose -f compose.vulnerable.yaml up -d --build
curl http://localhost:5000/check
# If running as root and without AppArmor, might show "SECURITY FAIL"
docker compose -f compose.vulnerable.yaml down
```

### Step 3: Hardened Runtime

**`compose.secure.yaml`:**

yaml

```yaml
services:
  api:
    build: .
    ports:
      - "5000:5000"
    user: "999:999"  # appuser
    read_only: true
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
      # Use Docker's default seccomp profile (applied automatically)
      # Or specify custom: - seccomp:custom.json
    tmpfs:
      - /tmp
    deploy:
      resources:
        limits:
          cpus: '0.50'
          memory: 256M
```

bash

```bash
docker compose -f compose.secure.yaml up -d --build
```

### Step 4: Verify Hardening

bash

```bash
# Check user
curl http://localhost:5000/
# Output: Running as user=appuser, uid=999

# Check filesystem access
curl http://localhost:5000/check
# Output: SECURITY PASS: Cannot read /etc/shadow

# Check capabilities
docker compose -f compose.secure.yaml exec api capsh --print 2>/dev/null || \
docker compose -f compose.secure.yaml exec api cat /proc/self/status | grep Cap
# Should show empty or minimal capability set

# Check read-only filesystem
docker compose -f compose.secure.yaml exec api touch /app/test
# Should fail: Read-only file system

# Check resources
docker stats $(docker compose -f compose.secure.yaml ps -q)
```

### Step 5: Simulate Image Scanning

bash

```bash
# Build image for scanning
docker build -t myapp:security-test .

# If Trivy is installed:
# trivy image --severity HIGH,CRITICAL myapp:security-test

# Simulate scan output
echo "Scanning myapp:security-test..."
echo "CRITICAL: 0"
echo "HIGH: 2 (openssl, libssl)"
echo "MEDIUM: 12"
echo "Recommendation: Update base image to python:3.11-slim-bookworm"
```

### Step 6: Simulate Supply Chain (Signing)

bash

```bash
# If Cosign is installed:
# cosign generate-key-pair
# cosign sign --key cosign.key myapp:security-test
# cosign verify --key cosign.pub myapp:security-test

# Simulate
echo "Signing image with Cosign..."
echo "Signature verified: myapp:security-test@sha256:abc123..."
echo "Admission controller would allow this pod"
```

### Cleanup

bash

```bash
docker compose -f compose.vulnerable.yaml down 2>/dev/null
docker compose -f compose.secure.yaml down
docker rmi myapp:security-test 2>/dev/null
cd ~ && rm -rf ~/ch9-security-lab
```

---

## 9.7.5 Troubleshooting Scenario

**Scenario:** Your hardened container fails to start with `Error: EACCES: permission denied, open '/app/logs/server.log'`. The app worked before adding `read_only: true`.

**Debug walkthrough:**

1. **Check if filesystem is read-only**
    
    yaml
    
    ```yaml
    read_only: true
    ```
    
    Yes — the app cannot write to `/app`.
    
2. **Check if the app is running as non-root**
    
    yaml
    
    ```yaml
    user: "999:999"
    ```
    
    Yes — even if the directory were writable, the user might not own it.
    
3. **Fix options:**
    
    - **Best:** Configure the app to log to stdout:
        
        Python
        
        ```python
        import logging
        import sys
        logging.basicConfig(stream=sys.stdout, level=logging.INFO)
        ```
        
    - **Alternative:** Add a named volume for logs:
        
        yaml
        
        ```yaml
        volumes:
          - app_logs:/app/logs
        ```
        
    - **Alternative:** Use `tmpfs` if logs are ephemeral:
        
        yaml
        
        ```yaml
        tmpfs:
          - /app/logs
        ```
        
4. **The book's perspective:** The app should be agnostic to where it runs. Logging to stdout means it works the same in Docker Compose, Kubernetes, or a traditional server.
    

---

## 9.7.6 Interview Questions

### 🟢 Junior

- **Q:** Why should containers run as non-root?
    
    - **A:** If an attacker escapes the container, they have limited privileges on the host.
        
- **Q:** What does `cap_drop: [ALL]` do?
    
    - **A:** Removes all Linux capabilities from the container, preventing kernel privilege abuse.
        

### 🟡 Mid-Level

- **Q:** What is seccomp and what does it protect against?
    
    - **A:** seccomp (secure computing mode) filters which system calls a container can make. It blocks dangerous syscalls like `mount` or `pivot_root` that could be used for container escape.
        
- **Q:** What is the difference between AppArmor and SELinux?
    
    - **A:** Both are Mandatory Access Control (MAC) systems. AppArmor uses profiles to define what files a process can access (path-based, common on Ubuntu/Debian). SELinux uses labels on files and processes (common on RHEL/CentOS). Both restrict container access to host resources beyond what standard Unix permissions allow.
        

### 🔴 Senior

- **Q:** Describe a complete defense-in-depth strategy for container security from image build to runtime.
    
    - **A:** (1) **Image:** Multi-stage build with minimal base (Alpine/distroless), `.dockerignore` prevents secret leakage, Hadolint enforces best practices. (2) **Registry:** Private registry, immutable tags, Trivy scan gates, Cosign signing. (3) **Deployment:** Admission controller (Kyverno/OPA) verifies signature, rejects root, enforces resource limits. (4) **Runtime:** Non-root user, read-only root FS, `cap_drop: [ALL]`, seccomp profile, AppArmor/SELinux profile, cgroups limits. (5) **Platform:** Network policies restrict lateral movement, audit logs track API server actions. (6) **Daemon:** Rootless Docker eliminates root daemon attack vector.
        
- **Q:** A developer needs to debug a production issue and requests `privileged: true` and a host volume mount for the container. How do you respond?
    
    - **A:** `privileged: true` disables almost all security controls (seccomp, AppArmor, capability dropping) and is never acceptable in production. For debugging: use `kubectl debug` (ephemeral debug containers in Kubernetes), `docker exec` into the running container, or capture logs/traces without modifying the container. If the issue can't be reproduced without privileges, it indicates a gap in observability — add metrics, structured logging, or distributed tracing instead of weakening security. The book's principle applies: convenience and security are in tension; production chooses security.
        

---

## 9.7.7 Flashcards

Table

|Q|A|
|:--|:--|
|What does seccomp filter?|System calls (syscalls)|
|What is the default Docker seccomp profile?|Blocks ~44 dangerous syscalls|
|What do AppArmor/SELinux enforce?|Mandatory Access Control (MAC)|
|What is rootless Docker?|Docker daemon runs as unprivileged user|
|What does rootless Docker use?|User namespaces|
|What signs images for supply chain integrity?|Cosign, Docker Content Trust|
|What verifies signatures at deployment?|Admission controllers (Kyverno, OPA)|
|What is defense in depth?|Security at every layer, not just one|
|What does `privileged: true` disable?|seccomp, AppArmor, capability dropping|
|What is the book's security principle?|Convenience and security are in tension — production chooses security|

---

## 9.7.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|seccomp|Blocks dangerous syscalls|
|AppArmor/SELinux|Restricts file access beyond Unix permissions|
|Rootless Docker|Eliminates root daemon attack vector|
|Image signing|Supply chain integrity|
|Admission controllers|Automated policy enforcement at deploy time|
|Pod Security Standards|Cluster-wide security baseline|
|Defense in depth|No single point of failure in security|
|Audit logging|Forensic analysis and compliance|

---

## 9.7.9 Kubernetes Bridge

Table

|Docker / Compose|Kubernetes|
|:--|:--|
|`--security-opt seccomp`|`securityContext.seccompProfile`|
|`--security-opt apparmor`|Pod annotation or `securityContext`|
|Rootless Docker|User namespaces in K8s (beta)|
|`cap_drop: [ALL]`|`securityContext.capabilities.drop: [ALL]`|
|`read_only: true`|`securityContext.readOnlyRootFilesystem: true`|
|`no-new-privileges`|`securityContext.allowPrivilegeEscalation: false`|
|Image signing (Cosign)|Kyverno/OPA Gatekeeper verification|
|Private registry|`imagePullSecrets` + registry authentication|

---

## 9.7.10 Lesson Complete

**What you should know:**

- Security is defense in depth — no single layer is sufficient
    
- seccomp filters syscalls; AppArmor/SELinux restricts file access
    
- Rootless Docker runs the daemon unprivileged, containing daemon compromise
    
- Supply chain security requires signing, scanning, and verification at every stage
    
- The book's principle: convenience and security are in tension — production chooses security
    
- Admission controllers automate security policy enforcement in Kubernetes
    

---

**Chapter 9 Complete.** You've now covered:

- **9.1** Production-Ready Images (multi-stage, minimal bases, scanning, immutable tags)
    
- **9.2** Runtime Hardening (non-root, read-only, capabilities, resource limits)
    
- **9.3** Registry & Configuration (private registries, env vars, runtime secrets)
    
- **9.4** Observability (structured logging, metrics, traces, health checks)
    
- **9.5** CI/CD Integration (pipelines, GitOps, testing exact images)
    
- **9.6** Observability in Production (three pillars, correlation, SLOs)
    
- **9.7** Security Deep Dive (seccomp, AppArmor, rootless, supply chain)