
## 1. DOCKER_BUILDKIT and BuildKit Explained
[content from section 6.6.8 - 6.6.]



![[Studying_DevOps/Docker Study/ch6 Exploring Docker/ch6 Main Explanation#6.6.8 Production Deep Dive|Passing Secrets Safely]]

## 1.1 What Is Docker BuildKit?

Docker has **two build engines**:

Table

|Engine|Era|Features|Command|
|:--|:--|:--|:--|
|**Legacy builder**|Old Docker (pre-2019)|Basic, slow, limited|Default in very old versions|
|**BuildKit**|Modern Docker (2019+)|Fast, advanced features, secrets, cache mounts, parallel builds|`DOCKER_BUILDKIT=1` or default in newer versions|

**BuildKit** is Docker's next-generation build engine. It replaces the old builder with:

- Better performance (parallel execution, better caching)
    
- Advanced features (secrets, SSH forwarding, cache mounts)
    
- Improved output and error messages
    

---

## 1.2 Why `DOCKER_BUILDKIT=1`?

In older Docker versions, BuildKit is **opt-in**. You must enable it:

bash

```bash
DOCKER_BUILDKIT=1 docker build ...
```

In **Docker 23.0+ (2023+)**, BuildKit is the **default**. You don't need the flag. But it's still good practice to be explicit.

### Check Your Docker Version

bash

```bash
docker version
# Look for: Server: Docker Engine - Community  24.x.x or higher
```

If you have Docker 24+, BuildKit is already active by default.

---

## 1.3 The Dockerfile Syntax Line Explained

dockerfile

```dockerfile
# syntax=docker/dockerfile:1
```

Table

|Part|Meaning|
|:--|:--|
|`# syntax=`|Special Dockerfile directive (not a comment!)|
|`docker/dockerfile:1`|Use the latest version 1.x of BuildKit Dockerfile syntax|

**What it enables:**

- `--mount=type=secret`
    
- `--mount=type=cache`
    
- `--mount=type=ssh`
    
- Heredocs (`<<EOF`)
    
- Other modern features
    

**Without this line**, the old parser might reject these features even if BuildKit is enabled.

---

## 1.4 The Secret Mount Explained in Detail

### The Dockerfile Line

dockerfile

```dockerfile
RUN --mount=type=secret,id=db_pass \
    DB_PASS=$(cat /run/secrets/db_pass) && \
    ./configure --password="$DB_PASS"
```

Table

|Part|Detailed Explanation|
|:--|:--|
|`RUN`|Execute a command during build|
|`--mount=type=secret`|**BuildKit feature**: mount something temporarily for this RUN only|
|`type=secret`|The mount type is a secret (other types: cache, bind, tmpfs, ssh)|
|`id=db_pass`|**Name** of the secret. Must match the `--secret id=` in build command|
|`/run/secrets/db_pass`|**Path inside the build container** where the secret file appears|
|`cat /run/secrets/db_pass`|Read the file contents (the secret value)|
|`DB_PASS=$(...)`|Store the value in a shell variable|
|`./configure --password="$DB_PASS"`|Use the variable in your command|

---

## 1.5 Visual Step-by-Step

### Before Build (Your Machine)

plain

```plain
Your project folder/
├── Dockerfile          ← Has RUN --mount=type=secret,id=db_pass
├── .env                ← Contains: DATABASE_PASSWORD=supersecret123
└── src/
```

### Build Command

bash

```bash
DOCKER_BUILDKIT=1 docker build --secret id=db_pass,src=.env -t my-app .
```

Table

|Flag|What It Does|
|:--|:--|
|`DOCKER_BUILDKIT=1`|Use modern build engine|
|`--secret`|Pass a secret to the build|
|`id=db_pass`|Name it `db_pass` (must match Dockerfile `id=`)|
|`src=.env`|Read the actual secret from `.env` on your host|
|`-t my-app`|Tag the final image|

### During Build (Inside Docker)

plain

```plain
Build container starts
    │
    ▼
Docker sees: RUN --mount=type=secret,id=db_pass
    │
    ▼
Creates temporary mount:
    Host .env  ──────►  /run/secrets/db_pass (inside container)
    (supersecret123)      (file containing supersecret123)
    │
    ▼
Command executes:
    cat /run/secrets/db_pass  →  reads "supersecret123"
    ./configure --password="supersecret123"
    │
    ▼
RUN step finishes
    │
    ▼
Mount is DESTROYED — /run/secrets/db_pass disappears
    │
    ▼
Layer is saved — contains NO trace of the secret
```

### After Build

bash

```bash
docker run my-app env | grep PASS
# (nothing — secret never entered the image)

docker history my-app
# No PASSWORD in any layer

docker inspect my-app
# No PASSWORD in config
```

---

## 1.6 Comparison: With vs. Without BuildKit

### ❌ Without BuildKit (Old Way)

dockerfile

```dockerfile
ARG DATABASE_PASSWORD
ENV DATABASE_PASSWORD=${DATABASE_PASSWORD}
RUN ./configure --password="$DATABASE_PASSWORD"
```

Problems:

- Password visible in `docker history`
    
- Password in `docker inspect`
    
- Password in every registry that stores the image
    
- Anyone with image access can extract it
    

### ✅ With BuildKit (Modern Way)

dockerfile

```dockerfile
# syntax=docker/dockerfile:1
RUN --mount=type=secret,id=db_pass \
    DB_PASS=$(cat /run/secrets/db_pass) && \
    ./configure --password="$DB_PASS"
```

Advantages:

- Password **never in image**
    
- Password **never in history**
    
- Password **never in registry**
    
- Only exists temporarily during build
    

---

## 1.7 Quick Lab

bash

```bash
mkdir /tmp/secret-lab && cd /tmp/secret-lab

# Create a fake secret file
echo "MY_SECRET=supersecret123" > .env

# Create a Dockerfile using BuildKit secrets
cat << 'EOF' > Dockerfile
# syntax=docker/dockerfile:1
FROM alpine
RUN --mount=type=secret,id=my_secret \
    echo "The secret is: $(cat /run/secrets/my_secret)" && \
    echo "Build completed!"
CMD ["echo", "Secret is not here!"]
EOF

# Build WITH BuildKit and secret
DOCKER_BUILDKIT=1 docker build --secret id=my_secret,src=.env -t secret-test .

# Try to find the secret in the image
docker history secret-test
# No secret visible

docker inspect secret-test --format='{{.Config.Env}}'
# No secret in environment

docker run secret-test
# Output: Secret is not here!

# Cleanup
cd && rm -rf /tmp/secret-lab
docker rmi secret-test
```

---

## 1.8 Summary Table

Table

|Concept|Explanation|
|:--|:--|
|**BuildKit**|Modern Docker build engine with advanced features|
|`DOCKER_BUILDKIT=1`|Enables BuildKit (required in older Docker versions)|
|`# syntax=docker/dockerfile:1`|Tells Dockerfile parser to use modern syntax|
|`--mount=type=secret`|Temporarily mounts a secret file during one RUN step|
|`id=NAME`|Identifies which secret to mount|
|`/run/secrets/NAME`|Where the secret appears inside the build container|
|`src=FILE`|Where the secret lives on your host machine|

---

## 1.8 The Bottom Line

Table

|Question|Answer|
|:--|:--|
|What is BuildKit?|Docker's modern, faster build engine|
|Why do I need `DOCKER_BUILDKIT=1`?|To enable it (older Docker) or be explicit|
|What does `# syntax=` do?|Enables new Dockerfile features|
|Where does the secret come from?|A file on your host (`src=.env`)|
|Where does the secret go inside the build?|`/run/secrets/id_name`|
|Is the secret in the final image?|**No** — that's the whole point|

---
---


# 2. BuildKit Secrets Explained  
[content from section 6.6.8 - 6.6.]

## 2.1 The Problem

Using `ARG` or `ENV` for secrets **bakes them into the image**:

dockerfile

```dockerfile
ARG DATABASE_PASSWORD=secret123
ENV DATABASE_PASSWORD=${DATABASE_PASSWORD}
```

Anyone can extract it:

bash

```bash
docker history my-image
# Shows: ENV DATABASE_PASSWORD=secret123

docker inspect my-image
# Shows the password in plain text
```

The secret is **permanently stored** in image layers. Even if you delete the Dockerfile, the secret remains in the registry and any pulled image.

---

## 2.2 The BuildKit Solution

BuildKit secrets **mount sensitive files temporarily during build** without ever writing them to layers.

---

## 2.3 How It Works Step by Step

### 2.3.1 The Dockerfile

dockerfile

```dockerfile
# syntax=docker/dockerfile:1
RUN --mount=type=secret,id=db_pass \
    DB_PASS=$(cat /run/secrets/db_pass) && \
    ./configure --password="$DB_PASS"
```

Table

|Part|Meaning|
|:--|:--|
|`# syntax=docker/dockerfile:1`|Enables BuildKit syntax|
|`--mount=type=secret,id=db_pass`|Mount a secret named `db_pass` as a temporary file|
|`/run/secrets/db_pass`|Where the secret appears inside the build container|
|`cat /run/secrets/db_pass`|Read the secret value|
|`./configure --password="$DB_PASS"`|Use the secret in a command|

### 2.3.2 The Build Command

bash

```bash
DOCKER_BUILDKIT=1 docker build --secret id=db_pass,src=.env .
```

Table

|Part|Meaning|
|:--|:--|
|`DOCKER_BUILDKIT=1`|Enable BuildKit (required for secrets)|
|`--secret id=db_pass`|Name of the secret (must match `id=` in Dockerfile)|
|`src=.env`|Path on **your host** where the secret lives|

---

## 2.4 What Actually Happens During Build

plain

```plain
1. Docker starts building
        │
        ▼
2. Reaches RUN --mount=type=secret...
        │
        ▼
3. Temporarily mounts .env from host → /run/secrets/db_pass in container
        │
        ▼
4. Command runs, reads the secret, uses it
        │
        ▼
5. Build step completes
        │
        ▼
6. Secret mount is REMOVED — nothing written to layer
        │
        ▼
7. Final image has NO trace of the secret
```

---

## 2.5 Visual Comparison

### 2.5.1 BAD: Secret in ENV/ARG (leaks forever)

plain

```plain
Build context → Dockerfile → Image layers → Registry → Pulled by anyone
                    │              │
                    ▼              ▼
              ENV PASS=secret    docker history shows PASS=secret
```

### 2.5.2 GOOD: BuildKit Secret (never touches layers)

plain

```plain
Host .env ──temp mount──► Build container ──► Secret used ──► Mount removed
                              │                                    │
                              ▼                                    ▼
                        /run/secrets/db_pass              NOT in final image
```

---

## 2.6 Key Properties

Table

|Property|BuildKit Secret|
|:--|:--|
|**In final image?**|❌ No|
|**In `docker history`?**|❌ No|
|**In `docker inspect`?**|❌ No|
|**Visible in layers?**|❌ No|
|**Where does it live?**|Only on host, mounted temporarily|
|**Requires BuildKit?**|✅ Yes|

---

## 2.7 Another Example: SSH Key for Private Git Repo

dockerfile

```dockerfile
# syntax=docker/dockerfile:1
FROM node:20-alpine

RUN apk add --no-cache openssh-client git

# Mount SSH key to clone private repo
RUN --mount=type=ssh,id=github \
    git clone git@github.com:mycompany/private-repo.git /app
```

Build:

bash

```bash
# Start SSH agent and add key
eval $(ssh-agent)
ssh-add ~/.ssh/id_rsa

# Build with SSH forwarding
DOCKER_BUILDKIT=1 docker build --ssh default -t my-app .
```

The SSH key is used during `git clone` but **never enters the image**.

---

## 2.8 Summary

Table

|Method|Safe?|Why|
|:--|:--|:--|
|`ARG PASSWORD`|❌ No|Baked into image layers|
|`ENV PASSWORD`|❌ No|Visible at runtime and in inspect|
|`COPY .env .`|❌ No|File permanently in image|
|BuildKit `--mount=type=secret`|✅ Yes|Temporary mount, never persisted|

---

## 2.9 The Rule

> **If a value is sensitive (passwords, tokens, keys), never use `ARG`, `ENV`, or `COPY`. Use BuildKit secrets or mount from a secrets manager at runtime.**


---
---

# 3. How container will use the pass by BuildKit ?

Great question — this reveals the key distinction:

> **BuildKit secrets are for _build-time_ secrets. Runtime secrets need a different mechanism.**

---

## 3.1 Build-Time vs. Runtime Secrets

Table

|Phase|When|Example|Solution|
|:--|:--|:--|:--|
|**Build-time**|`docker build`|API key to download private package|BuildKit `--mount=type=secret`|
|**Runtime**|`docker run`|Database password app needs to connect|Environment variables, mounted files, secrets managers|

**BuildKit secrets disappear after build.** They are never in the image. So how does the running container get its password?

---

## 3.2 How Containers Get Secrets at Runtime

### Method 1: Environment Variables (Common, Simple)

bash

```bash
# Pass at runtime
docker run -e DATABASE_PASSWORD=supersecret123 my-app
```

Inside the container, the app reads it:

Python

```python
# Python
import os
db_pass = os.environ['DATABASE_PASSWORD']
```

JavaScript

```javascript
// Node.js
const dbPass = process.env.DATABASE_PASSWORD;
```

**Pros:** Easy, standard **Cons:** Visible in `docker inspect`, process list, logs

---

### Method 2: Mounted Files (Better)

bash

```bash
# Create secret file on host
echo "supersecret123" > /tmp/db_password.txt

# Mount into container (read-only)
docker run -v /tmp/db_password.txt:/run/secrets/db_password:ro my-app
```

App reads from file:

Python

```python
with open('/run/secrets/db_password') as f:
    db_pass = f.read().strip()
```

**Pros:** Not in environment, can set permissions **Cons:** File management overhead

---

### Method 3: Docker Secrets (Swarm Mode)

bash

```bash
# Create secret in Docker Swarm
echo "supersecret123" | docker secret create db_password -

# Use in service
docker service create --name my-app --secret db_password my-image
```

Inside container:

Python

```python
with open('/run/secrets/db_password') as f:
    db_pass = f.read().strip()
```

**Pros:** Encrypted at rest, managed by Docker **Cons:** Requires Swarm or Kubernetes equivalent

---

### Method 4: Kubernetes Secrets (Production Standard)

yaml

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: db-secret
type: Opaque
stringData:
  password: supersecret123
---
apiVersion: v1
kind: Pod
spec:
  containers:
    - name: app
      image: my-app:1.0
      env:
        - name: DATABASE_PASSWORD
          valueFrom:
            secretKeyRef:
              name: db-secret
              key: password
```

**Pros:** Native Kubernetes, RBAC control, encryption at rest **Cons:** Kubernetes-specific

---

## 3.3 The Full Picture: Build vs. Run

plain

```plain
┌─────────────────────────────────────────────────────────────┐
│  BUILD PHASE (on your machine / CI server)                  │
│                                                             │
│  .env file on host                                          │
│       │                                                     │
│       ▼                                                     │
│  DOCKER_BUILDKIT=1 docker build                             │
│       --secret id=db_pass,src=.env                          │
│       │                                                     │
│       ▼                                                     │
│  Build container: /run/secrets/db_pass ← temporary mount    │
│       │                                                     │
│       ▼                                                     │
│  RUN npm ci (downloads private package using secret)        │
│       │                                                     │
│       ▼                                                     │
│  Secret mount REMOVED — not in image layers                 │
│                                                             │
│  Final image: NO secrets baked in                           │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  RUNTIME PHASE (container running in production)            │
│                                                             │
│  Kubernetes Secret / Docker Secret / Mounted file           │
│       │                                                     │
│       ▼                                                     │
│  docker run -e DB_PASS=...  OR  -v /secrets:/run/secrets    │
│       │                                                     │
│       ▼                                                     │
│  Running container: DB_PASS available via env or file       │
│       │                                                     │
│       ▼                                                     │
│  App connects to database using runtime-provided secret     │
│                                                             │
│  Container sees secret ONLY at runtime, NOT in image        │
└─────────────────────────────────────────────────────────────┘
```

---

## 3.4 Summary

Table

|Question|Answer|
|:--|:--|
|How does container get the password?|Provided at **runtime**, not build time|
|Why not bake it in with BuildKit?|BuildKit secrets are for **building**, not **running**|
|Best practice for runtime secrets?|Kubernetes Secrets, Docker Secrets, or mounted files|
|Never do what?|Never put passwords in `ENV` or `ARG` in Dockerfile|

---

## 3.4 The Rule

> **BuildKit secrets = for downloading, compiling, building with private resources.** **Runtime secrets = for connecting, authenticating, operating in production.**

These are **separate problems** with **separate solutions**.


---
---
