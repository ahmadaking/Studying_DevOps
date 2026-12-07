# 📘 Chapter 8: Exploring Docker Compose

---

## 8.0 What This Chapter Covers

Table

|Lesson|Topic|What You'll Learn|
|:--|:--|:--|
|8.1|**Getting Started with Compose**|`compose.yaml` structure, `docker compose up/down`, services|
|8.2|**Compose Networking**|Default networks, custom networks, service discovery|
|8.3|**Compose Storage**|Named volumes, bind mounts, volume drivers|
|8.4|**Environment & Config**|`.env` files, `environment`, `secrets`, config management|
|8.5|**Build Integration**|`build:` context, Dockerfile integration, multi-stage builds|
|8.6|**Dependency & Health**|`depends_on`, health checks, startup order|
|8.7|**Production Patterns**|Profiles, overrides, `compose.prod.yaml`, limitations|

---

## 8.1 Why This Chapter Matters for Your Project

You've already built and debugged a multi-container stack manually:

Table

|What You Did Manually|Compose Replaces It|
|:--|:--|
|`docker network create`|`networks:` section|
|`docker run -p -v -e --network`|`ports:`, `volumes:`, `environment:`|
|Connecting Flask + Nginx + PostgreSQL|`depends_on:` + service names|
|`docker exec` debugging|`docker compose exec <service>`|
|Cleaning up with `docker rm`|`docker compose down`|

This chapter formalizes your ad-hoc commands into **declarative, version-controlled, reproducible infrastructure**.

---

## 8.2 Key Commands You'll Learn

bash

```bash
# Lifecycle
docker compose up -d
docker compose down
docker compose down -v
docker compose restart

# Inspection
docker compose ps
docker compose logs -f
docker compose config
docker compose top

# Execution
docker compose exec <service> <command>
docker compose run --rm <service> <command>

# Build
docker compose build
docker compose up -d --build
```

---

## 8.3 Connection to Your Troubleshooting Challenges

Your Phase 4 challenges map directly to Compose concepts:

Table

|Your Challenge|Compose Lesson|
|:--|:--|
|Wrong DB password|`environment:` and `.env` files|
|Wrong network|`networks:` and service name resolution|
|Delete database container|Named volumes for persistence|
|Change Flask port → 502|`ports:` mapping and `depends_on`|
|Stop PostgreSQL|`docker compose stop db` and cascading failure|
|Fill disk with images|`docker compose down --rmi all`|

---

## 8.4 Suggested Study Approach

Table

|Step|Action|Time|
|:--|:--|:--|
|1|Write a `compose.yaml` for your existing Flask/Nginx/PostgreSQL stack|30 min|
|2|Test `docker compose up -d` and verify service discovery|20 min|
|3|Add health checks and `depends_on`|20 min|
|4|Create a `compose.prod.yaml` override|20 min|

---

## 8.5 Quick Preview: Service Name DNS

In Compose, you don't need IP addresses:

yaml

```yaml
services:
  web:
    environment:
      API_URL: http://api:8000   # "api" resolves automatically
  api:
    environment:
      DB_HOST: db               # "db" resolves automatically
  db:
    image: postgres:15
```

This works because Compose creates a **default bridge network** and runs an **embedded DNS server** for the project.

---

## 8.6 What Comes After Chapter 8

Table

| Chapter | Topic             | Your Project Connection       |
| :------ | :---------------- | :---------------------------- |
| 9       | Docker Storage    | Volumes, bind mounts, drivers |
| 10      | Docker Networking | Bridge, overlay, host mode    |
| 11      | Docker Swarm      | Orchestration basics          |
| 12      | Kubernetes        | Production orchestration      |

---
---

# 📘 Chapter 8 — Lesson 8.1: Getting Started with Docker Compose

---

## 8.1.1 Three-Level Summary

### ⏱️ 30 Seconds

> Docker Compose lets you define and run multi-container applications in a single YAML file. Instead of typing long `docker run` commands for every container, you write `compose.yaml` and run `docker compose up`.

### ⏱️ 5 Minutes

> Compose is a tool for defining multi-container Docker applications. You configure services (containers), networks, and volumes in a declarative YAML file — traditionally `docker-compose.yml`, now officially `compose.yaml`. 
> Running `docker compose up` creates everything: 
> 	- it builds images if needed, 
> 	- creates a default bridge network for the project, 
> 	- starts containers in dependency order, 
> 	- and attaches them to that network. 
> Containers in the same Compose project can reach each other by service name.
>  `docker compose down` stops and removes containers and networks, while `docker compose ps` and `logs` give you operational visibility.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Running a real application requires multiple containers: web server, application server, database, cache, queue, etc. Typing individual `docker run` commands with all the flags (`-p`, `-v`, `-e`, `--network`) is:

- Error-prone
    
- Hard to reproduce
    
- Impossible to version control
    

Compose solves this by declaring the entire stack in one file that can be committed to Git, shared with teammates, and deployed consistently.

#### The `compose.yaml` Structure

yaml

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./html:/usr/share/nginx/html
    networks:
      - frontend

  api:
    image: python:3.11-alpine
    environment:
      API_KEY: secret
    networks:
      - backend

  db:
    image: postgres:15
    volumes:
      - db_data:/var/lib/postgresql/data
    networks:
      - backend

networks:
  frontend:
  backend:

volumes:
  db_data:
```

**Key sections:**

Table

|Section|Purpose|
|:--|:--|
|`services`|Containers you want to run. Each key is a service name (also the DNS name).|
|`networks`|Custom bridge networks. Compose creates them automatically if declared.|
|`volumes`|Named volumes for persistent data. Docker manages them.|

#### How Compose Names Things

When you run `docker compose up` in a directory called `myproject`:

- **Project name:** `myproject` (from the directory name, or `-p` flag)
- **Container names:** `myproject-web-1`, `myproject-db-1`
- **Network name:** `myproject_frontend`, `myproject_backend`
- **Volume name:** `myproject_db_data`
    

This namespacing lets you run multiple Compose projects on the same Docker host without conflicts.

#### From `docker run` to Compose

Table

|`docker run`|`compose.yaml`|
|:--|:--|
|`docker run -d -p 8080:80 nginx`|`ports: ["8080:80"]` under a service|
|`docker run -e KEY=val`|`environment: {KEY: val}`|
|`docker run -v host:container`|`volumes: ["host:container"]`|
|`docker run --network mynet`|`networks: [mynet]`|
|`docker build -t myapp .`|`build: .`|

#### Key Commands

Table

|Command|What It Does|
|:--|:--|
|`docker compose up`|Creates and starts everything. `-d` for detached.|
|`docker compose up -d --build`|Rebuilds images before starting.|
|`docker compose down`|Stops and removes containers, networks.|
|`docker compose down -v`|Also removes named volumes.|
|`docker compose ps`|Lists running services.|
|`docker compose logs`|Shows logs from all services. `-f` to follow.|
|`docker compose logs <service>`|Logs from one service.|
|`docker compose exec <service> <cmd>`|Runs a command in a running service container.|
|`docker compose stop`|Stops services without removing them.|
|`docker compose start`|Starts stopped services.|
|`docker compose config`|Validates and prints the resolved YAML.|

---

## 8.1.2 Analogy Engine

> **Docker Compose is like a restaurant's prep sheet.**
> 
> Instead of the head chef yelling individual orders to each cook ("Grill, start the steak! Salad station, wash the lettuce! Oven, preheat to 400!"), the prep sheet lists every task for every station in one document. Each cook reads their section and starts in the right order. If the restaurant closes and reopens tomorrow, the same prep sheet ensures consistency. The prep sheet is the `compose.yaml`; the kitchen is your Docker host.

---

## 8.1.3 Three-Level Explanation

### 🟢 Beginner

`docker compose up` reads `compose.yaml` and starts all your containers at once. Containers can talk to each other using their service names as hostnames. `docker compose down` cleans everything up. It's much easier than running multiple `docker run` commands.

### 🟡 Intermediate

Compose creates an isolated environment per project. 
The default network it creates gives you DNS resolution between services automatically — no manual `docker network create` needed. 
Use `docker compose config` to validate your YAML before running it. 
Understand that `volumes:` in the top-level creates named volumes managed by Docker, while `volumes:` under a service can also bind-mount host paths. 
Use `.env` files for secrets and environment-specific values that shouldn't be in Git.

### 🔴 Production

- Compose is designed for **local development and single-host deployment**, not production clustering. 
- In production, you use Kubernetes or Docker Swarm.
- However, the Compose specification is now an open standard, and tools like `docker compose` (the plugin) and `kompose` can translate Compose files to Kubernetes manifests. 
- The book's production message: master Compose for development and CI, but don't run `docker compose up` on a production server expecting high availability, rolling updates, or auto-scaling.

---

## 8.1.4 Hands-On Lab: Your First Compose Stack

_Estimated time: 30–40 minutes_

### Step 1: Create the Directory and File

bash

```bash
mkdir ~/compose-lab && cd ~/compose-lab
```

**`compose.yaml`:**

yaml

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./index.html:/usr/share/nginx/html/index.html:ro
    depends_on:
      - api

  api:
    image: python:3.11-alpine
    command: >
      sh -c "echo 'from http.server import HTTPServer, BaseHTTPRequestHandler
      class Handler(BaseHTTPRequestHandler):
          def do_GET(self):
              self.send_response(200)
              self.end_headers()
              self.wfile.write(b\"Hello from API!\n")
      HTTPServer((\"\", 8000), Handler).serve_forever()' > app.py &&
      python app.py"
    ports:
      - "8000:8000"

  db:
    image: redis:alpine
```

**`index.html`:**

HTML

```html
<!DOCTYPE html>
<html>
<head><title>Compose Lab</title></head>
<body>
  <h1>Frontend is up</h1>
  <p>Check the API at <a href="http://localhost:8000">localhost:8000</a></p>
</body>
</html>
```

### Step 2: Validate and Start

bash

```bash
# Validate the file
docker compose config

# Start everything in detached mode
docker compose up -d

# Check status
docker compose ps

# View logs
docker compose logs

# Follow logs
docker compose logs -f
```

### Step 3: Test Connectivity

bash

```bash
# From your host
curl http://localhost:8080      # Nginx frontend
curl http://localhost:8000      # Python API

# From the web container, reach the API by service name
docker compose exec web wget -qO- http://api:8000

# From the API container, check if Redis is reachable
docker compose exec api nc -z db 6379 && echo "Redis reachable"
```

### Step 4: Inspect What Compose Created

bash

```bash
# Networks
docker network ls | grep compose-lab

# Volumes (none in this lab, but if you had them)
docker volume ls

# Containers
docker ps | grep compose-lab
```

### Step 5: Stop and Clean Up

bash

```bash
# Stop without removing
docker compose stop

# Start again
docker compose start

# Stop and remove containers + networks
docker compose down

# Remove everything including volumes (if any)
docker compose down -v
```

---

## 8.1.5 Troubleshooting Scenario

**Scenario:** You run `docker compose up` and see `Error response from daemon: driver failed programming external connectivity... bind: address already in use`.

**Debug walkthrough:**

1. **Check what's using the port**
    
    bash
    
    ```bash
    ss -tlnp | grep :8080
    ```
    
2. **Fix options:**
    
    - Change the port mapping in `compose.yaml`: `"8081:80"`
        
    - Or stop the conflicting service on the host
        
3. **Re-run**
    
    bash
    
    ```bash
    docker compose up -d
    ```
    

---

## 8.1.6 Interview Questions

### 🟢 Junior

- **Q:** What is Docker Compose used for?
    - **A:** Defining and running multi-container Docker applications with a YAML file.
        
- **Q:** What command starts all services in a Compose file?
    - **A:** `docker compose up`
        

### 🟡 Mid-Level

- **Q:** How do containers in the same Compose project communicate?
    
    - **A:** Compose creates a default network, and containers can reach each other by service name.
        
- **Q:** What's the difference between `docker compose stop` and `docker compose down`?
    - **A:** `stop` halts containers but keeps them. `down` stops and removes containers, networks, and optionally volumes.
        

### 🔴 Senior

- **Q:** Is Docker Compose suitable for production? Why or why not?
    - **A:** Not for multi-node production. **Compose is single-host** and lacks ==ويفتقر الى== built-in high availability, rolling updates, or auto-scaling. 
    - Use Kubernetes or Swarm for production orchestration. 
    - Compose is excellent for development, CI, and single-node deployments.
        

---

## 8.1.7 Flashcards

Table

|Q|A|
|:--|:--|
|What file does Docker Compose read by default?|`compose.yaml` (or `docker-compose.yml`)|
|What command validates a Compose file?|`docker compose config`|
|What creates the default network for Compose services?|`docker compose up`|
|How do you reach the `db` service from `web`?|`http://db:5432` (service name as hostname)|
|What flag runs Compose in the background?|`-d`|
|What removes containers AND volumes?|`docker compose down -v`|
|What does `depends_on` do?|Controls startup order (not health-based readiness)|
|Can Compose build images from a Dockerfile?|Yes — `build: .`|

---

## 8.1.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`compose.yaml`|Standardized local development environment|
|`docker compose up -d`|Quick single-host deployment|
|Service names as DNS|Simplifies inter-service communication|
|Named volumes|Persistent data in development|
|`depends_on`|Startup ordering (not a health check)|
|`.env` files|Environment-specific configuration|

---

## 8.1.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|`services:`|`Deployments` + `Services`|
|`networks:`|`Services` (ClusterIP) + CNI|
|`volumes:`|`PersistentVolumeClaims`|
|`depends_on:`|`initContainers`|
|`docker compose up`|`kubectl apply -f manifests/`|
|`docker compose logs`|`kubectl logs` + Stern|
|Single-host|Multi-node cluster|

---

## 8.1.10 Lesson Complete

**What the book wants you to know:**

- Compose turns multiple `docker run` commands into one declarative file
    
- It automatically creates networks and enables service discovery
    
- It's the standard for local development and testing multi-container apps
    
- It's NOT a production orchestrator — learn it as a stepping stone to Kubernetes

---
---


# 📘 Chapter 8 — Lesson 8.2: Compose Networking

_Following the book's actual coverage._

---

## 8.2.1 Three-Level Summary

### ⏱️ 30 Seconds

> Docker Compose creates a **default bridge network** for every project. Containers in the same project can reach each other by **service name**. You can also define **custom networks** to isolate services (e.g., frontend vs. backend) or connect to **external networks** created outside Compose.

### ⏱️ 5 Minutes

> When you run `docker compose up`, Compose automatically creates a default bridge network named after your project (e.g., `myproject_default`). 
> Every service joins this network unless told otherwise. 
> This gives you DNS resolution by service name out of the box. 
> You can declare explicit networks under the top-level `networks:` key to segment traffic — for example, putting your web server and API on a `frontend` network while keeping your database on a `backend` network that only the API can access. 
> You can also mark networks as `external: true` to use networks created by `docker network create` or another Compose project.
>  The book covers aliases, IPv4 addressing, and the key production point: Compose networking is single-host by default; multi-host requires Swarm or Kubernetes.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Without Compose, you manually create networks and attach containers:

bash

```bash
docker network create frontend
docker network create backend
docker run --network frontend --name web nginx
docker run --network frontend --network backend --name api myapp
docker run --network backend --name db postgres
```

Compose replaces this with declarative YAML, automatic DNS, and project-scoped isolation.

#### The Default Network

If your `compose.yaml` has no `networks:` section, Compose still creates one:

yaml

```yaml
services:
  web:
    image: nginx
  api:
    image: myapp
```

- Network name: `<project>_default`
- Both `web` and `api` are attached
- `api` can reach `web` at `http://web:80`
- `web` can reach `api` at `http://api:8080`
    

#### Custom Networks for Segmentation

yaml

```yaml
services:
  web:
    image: nginx
    networks:
      - frontend

  api:
    image: myapp
    networks:
      - frontend
      - backend

  db:
    image: postgres
    networks:
      - backend

networks:
  frontend:
    driver: bridge
  backend:
    driver: bridge
    internal: true   # No external access
```

**Result:**

- `web` can talk to `api`
- `api` can talk to `web` and `db`
- `db` can talk to `api`
- `web` **cannot** reach `db` directly
- `backend` network has no route to the internet (if `internal: true`)
    

#### External Networks

Use a network created outside Compose:

yaml

```yaml
services:
  web:
    image: nginx
    networks:
      - existing-net

networks:
  existing-net:
    external: true
```

Or specify the exact name:

yaml

```yaml
networks:
  existing-net:
    external: true
    name: my-custom-network
```

#### Aliases

A service can have multiple DNS names on a network:

yaml

```yaml
services:
  db:
    image: postgres
    networks:
      backend:
        aliases:
          - database
          - postgres
```

Now other containers can reach it as `db`, `database`, or `postgres`.

#### Static IP Addresses (Usually Avoided)

yaml

```yaml
services:
  web:
    image: nginx
    networks:
      frontend:
        ipv4_address: 172.20.0.5

networks:
  frontend:
    driver: bridge
    ipam:
      config:
        - subnet: 172.20.0.0/16
```

The book generally **discourages** static IPs because they break when the subnet changes or when scaling. Use service names instead.

---

## 8.2.2 Analogy Engine

> **Compose's default network is like an office building's internal phone system.**
> 
> Every employee (service) gets an extension number (IP), but you don't need to remember numbers — you dial by name. The receptionist (Docker's embedded DNS) connects you. If you move desks (container restarts and gets a new IP), the receptionist updates the directory automatically.

> **Custom networks are like security zones in a building.**
> 
> The lobby (`frontend`) is where visitors (users) arrive. The secure lab (`backend`) is where sensitive work happens. You need a keycard to move between zones. The receptionist in the lobby doesn't have the directory for the secure lab — you can't call the lab from the lobby directly.

---

## 8.2.3 Three-Level Explanation

### 🟢 Beginner

Compose gives every service a name. If you have `web` and `api` services, `api` can reach `web` by typing `http://web`. You don't need IP addresses. If you want to keep your database separate, put it on its own network.

### 🟡 Intermediate

The default network is convenient but offers no segmentation. Define explicit networks to control which services can talk to which. Use `internal: true` for networks that should never reach the internet (databases, caches). Use `external: true` to connect to networks managed by other tools or teams. Remember that `depends_on` controls startup order, not network access — a service on the `frontend` network cannot reach a service on `backend` unless explicitly attached to both.

### 🔴 Production

In production, network segmentation is a security requirement, not a convenience. Compose on a single host can enforce this, but it doesn't replace firewalls or service mesh policies. The default bridge driver is single-host only. If you need containers on different hosts to communicate, you need Swarm's `overlay` driver or Kubernetes CNI. When migrating from Compose to Kubernetes, your custom networks map to `Services` and `NetworkPolicies`.

---

## 8.2.4 Hands-On Lab: Compose Networking

_Estimated time: 30–40 minutes_

### Step 1: Default Network Behavior

bash

```bash
mkdir ~/compose-net-lab && cd ~/compose-net-lab
```

**`compose.yaml`:**

yaml

```yaml
services:
  web:
    image: nginx:alpine

  api:
    image: alpine
    command: sh -c 'while true; do wget -qO- http://web; sleep 5; done'
```

Run:

bash

```bash
docker compose up -d
docker compose logs api -f
```

You should see nginx HTML output. The `api` service reached `web` by name with zero configuration.

Inspect:

bash

```bash
docker network ls | grep compose-net-lab
docker network inspect compose-net-lab_default
```

### Step 2: Custom Networks with Segmentation

Replace `compose.yaml`:

yaml

```yaml
services:
  web:
    image: nginx:alpine
    networks:
      - frontend

  api:
    image: alpine
    command: sh -c 'while true; do wget -qO- http://web; sleep 5; done'
    networks:
      - frontend
      - backend

  db:
    image: redis:alpine
    networks:
      - backend

networks:
  frontend:
  backend:
    internal: true
```

Run:

bash

```bash
docker compose down
docker compose up -d
```

Test:

bash

```bash
# api can reach web
docker compose exec api wget -qO- http://web

# api can reach db
docker compose exec api nc -z db 6379 && echo "DB reachable"

# web CANNOT reach db (different networks)
docker compose exec web nc -z db 6379
# Expected: fails
```

### Step 3: External Network

bash

```bash
# Create a network manually
docker network create shared-net
```

Update `compose.yaml`:

yaml

```yaml
services:
  web:
    image: nginx:alpine
    networks:
      - shared-net

networks:
  shared-net:
    external: true
```

Run:

bash

```bash
docker compose down
docker compose up -d
docker network inspect shared-net
# web is attached
```

### Step 4: Aliases

yaml

```yaml
services:
  web:
    image: nginx:alpine
    networks:
      default:
        aliases:
          - proxy
          - gateway

  tester:
    image: alpine
    command: sh -c 'while true; do wget -qO- http://proxy; sleep 5; done'
```

Run and verify:

bash

```bash
docker compose logs tester -f
# tester reaches nginx via "proxy" alias
```

### Cleanup

bash

```bash
docker compose down
docker network rm shared-net 2>/dev/null
cd ~ && rm -rf ~/compose-net-lab
```

---

## 8.2.5 Troubleshooting Scenario

**Scenario:** Your `frontend` container cannot reach `backend` by name. `docker compose up` succeeded, but `curl http://backend` from `frontend` returns `Could not resolve host`.

**Debug walkthrough:**

1. **Are they on the same network?**
    
    bash
    
    ```bash
    docker network inspect <project>_default
    ```
    
    Check if both containers are listed.
    
2. **Did you override networks and forget one?**
    
    yaml
    
    ```yaml
    services:
      frontend:
        networks:
          - frontend-net   # ONLY this network
      backend:
        # no networks: key → uses default only
    ```
    
    Fix: Attach both to the same network, or don't override.
    
3. **Is the service name correct?**
    
    bash
    
    ```bash
    docker compose config --services
    ```
    
    Verify the exact name — case-sensitive.
    
4. **Check DNS from inside**
    
    bash
    
    ```bash
    docker compose exec frontend getent hosts backend
    ```
    
5. **Check if you used `links:` (legacy)** The book discourages `links`. Remove it and use proper networks.
    

---

## 8.2.6 Interview Questions

### 🟢 Junior

- **Q:** How do containers in the same Compose file find each other?
    
    - **A:** By service name, using the default network that Compose creates automatically.
        
- **Q:** What does `internal: true` on a network do?
    
    - **A:** Prevents the network from having external access (no internet gateway).
        

### 🟡 Mid-Level

- **Q:** Can a service belong to multiple networks in Compose?
    
    - **A:** Yes — list multiple networks under the service.
        
- **Q:** What's the difference between a Compose-managed network and an `external` network?
    
    - **A:** Compose-managed networks are created and destroyed with `docker compose up/down`. External networks are managed outside Compose and persist.
        

### 🔴 Senior

- **Q:** How would you migrate a Compose network topology to Kubernetes?
    
    - **A:** Each Compose custom network maps to a Kubernetes `Service` (ClusterIP for internal communication). Network segmentation in Compose (`frontend`/`backend`) maps to `NetworkPolicy` resources. The default Compose DNS behavior is handled by CoreDNS in Kubernetes.
        

---

## 8.2.7 Flashcards

Table

|Q|A|
|:--|:--|
|What network driver does Compose use by default?|`bridge`|
|What is the default network name?|`<project>_default`|
|How do you reach the `api` service from `web`?|`http://api`|
|What key isolates a network from the internet?|`internal: true`|
|What key uses a pre-existing network?|`external: true`|
|Can you assign static IPs in Compose?|Yes, but discouraged|
|What is an alias in Compose networking?|An extra DNS name for a service on a network|
|Is Compose networking multi-host?|No — single host only without Swarm|

---

## 8.2.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Default network|Quick start, but no segmentation|
|Custom networks|Service isolation and security zones|
|`internal: true`|Database/cache networks without external exposure|
|`external: true`|Integration with existing infrastructure|
|Aliases|Backward-compatible DNS during migrations|
|Service names as DNS|Eliminates hardcoded IPs|

---

## 8.2.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|`networks:`|`Services` (ClusterIP) + `NetworkPolicies`|
|Default network|Default `Service` mesh per namespace|
|`internal: true`|`NetworkPolicy` denying egress/ingress|
|`external: true`|Pre-existing `Services` or endpoints|
|Aliases|Multiple `Service` names or `ExternalName`|
|Single-host bridge|CNI plugin (Calico, Cilium, etc.)|

---

## 8.2.10 Lesson Complete

**What the book wants you to know:**

- Compose automatically networks services together
    
- Use explicit networks to segment and secure traffic
    
- Avoid static IPs; rely on DNS names
    
- External networks integrate with existing infrastructure
    
- Compose networking is single-host only
    

---

---

# 📘 Chapter 8 — Lesson 8.3: Compose Storage

_Following the book's actual coverage._

---

## 8.3.1 Three-Level Summary

### ⏱️ 30 Seconds

> Docker Compose can mount **named volumes** (Docker-managed persistent storage) and **bind mounts** (host directories mapped into containers) via the `volumes:` key. 
> Named volumes survive `docker compose down`, while bind mounts let you edit code on your host and see changes instantly inside the container.

### ⏱️ 5 Minutes

> - Compose supports two primary storage patterns: **named volumes** for persistent data (databases, uploads, state) and **bind mounts** for development (live code syncing). 
> - In `compose.yaml`, a service-level `volumes:` list defines mounts. 
> - A top-level `volumes:` section declares named volumes that Docker manages independently of the container lifecycle. 
> - You can also use volume drivers for remote or specialized storage. 
> - The book emphasizes that `docker compose down -v` destroys named volumes — a common data-loss mistake — and that bind mounts create host dependency, making the stack less portable.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Containers are ephemeral. When a container is removed, its writable layer is deleted. If your database runs in a container, you need the data to survive restarts, updates, and re-creations. Compose provides a declarative way to attach persistent storage to services.

--> better explanation : [](ch8%20Related%20Side%20Reading.md#[Q2.]%20Docker%20Volumes%20and%20Mount%20types|Docker%20Volumes%20and%20Mount%20types)
#### Named Volumes

yaml

```yaml
services:
  db:
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

**How it works:**

- Docker creates a volume named `<project>_postgres_data` on the host (usually under `/var/lib/docker/volumes/`).
- It mounts this directory into the container at `/var/lib/postgresql/data`.
- When the container is removed, the volume remains.
- When `docker compose up` runs again, the volume is re-attached.
    

**Lifecycle behavior:**

Table

|Command|What Happens to Named Volume|
|:--|:--|
|`docker compose stop`|Volume stays|
|`docker compose down`|Volume stays|
|`docker compose down -v`|**Volume is deleted**|
|`docker compose rm`|Volume stays|
|`docker volume rm`|Volume is deleted manually|

#### Bind Mounts

yaml

```yaml
services:
  web:
    image: nginx:alpine
    volumes:
      - ./html:/usr/share/nginx/html:ro
```

**How it works:**

- The host directory `./html` is mounted into the container at `/usr/share/nginx/html`.
    
- Changes on the host are reflected immediately in the container.
    
- The `:ro` flag makes it read-only inside the container.
    

**Use cases:**

- Live code reloading during development
    
- Mounting config files from the host
    
- Sharing build artifacts between host and container
    

**Downside:**

- Creates a hard dependency on the host filesystem structure.
- Breaks portability — the path `./html` must exist on every machine.
    

#### Short Syntax vs. Long Syntax

**Short (most common):**

yaml

```yaml
volumes:
  - postgres_data:/var/lib/postgresql/data
  - ./html:/usr/share/nginx/html:ro
```

**Long (more explicit):**

yaml

```yaml
volumes:
  - type: volume
    source: postgres_data
    target: /var/lib/postgresql/data
  - type: bind
    source: ./html
    target: /usr/share/nginx/html
    read_only: true
```

#### Relative Path Behavior

Paths like `./data` or `~/backups` are resolved relative to the `compose.yaml` file's location, not your current shell directory. This makes the stack self-contained.

#### Volume Drivers (Briefly Mentioned in Book)

For production or specialized needs, you can specify a driver:

yaml

```yaml
volumes:
  shared_storage:
    driver: rexray/ebs  # AWS EBS volumes
```

Most users stick to the default `local` driver.

---

## 8.3.2 Analogy Engine

> **A named volume is like a storage unit you rent.**
> 
> You move into an apartment (container). Your furniture (data) is in a storage unit (named volume) across town. If the apartment burns down (container removed), your furniture is safe. When you move into a new apartment (new container), you rent the same storage unit. But if you tell the moving company to _dispose_ of everything (`docker compose down -v`), your furniture is gone forever.

> **A bind mount is like working from a shared whiteboard.**
> 
> You and your teammate both write on the same whiteboard mounted on the office wall. When you write something, they see it instantly. When they erase something, it's gone for you too. But if your teammate works from home, they don't have that whiteboard — the setup only works in this specific office (host).

---

## 8.3.3 Three-Level Explanation

### 🟢 Beginner

Use `volumes:` in `compose.yaml` to keep data when containers restart. If you write `- db_data:/var/lib/postgresql/data`, Docker creates `db_data` and saves it. Use `./folder:/container/path` to share files from your computer into the container for development.

### 🟡 Intermediate

Named volumes are managed by Docker and stored in `/var/lib/docker/volumes/`. They are portable across Compose restarts but not across hosts unless you use a driver like NFS or cloud storage. Bind mounts are great for development but should rarely be used in production because they couple the container to the host filesystem. Always be careful with `docker compose down -v` — the `-v` flag deletes named volumes and is a common cause of accidental data loss.

### 🔴 Production

In production, never use bind mounts for application data. Use named volumes with appropriate drivers, or better yet, avoid storing state in containers entirely — use managed databases (RDS, Cloud SQL) and object storage (S3). 
If you must use Docker volumes in production, implement automated backups independent of the container lifecycle. Monitor disk usage with `docker system df` and alert before volumes fill the host. Document which volumes contain irreplaceable data and which are caches that can be rebuilt.

---

## 8.3.4 Hands-On Lab: Compose Storage

_Estimated time: 30–40 minutes_

### Step 1: Named Volume Persistence

bash

```bash
mkdir compose-storage-lab && cd compose-storage-lab
```

**`compose.yaml`:**

yaml

```yaml
services:
  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: labuser
      POSTGRES_PASSWORD: secret
      POSTGRES_DB: labdb
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
```

Run and create data:

bash

```bash
docker compose up -d
docker compose exec db psql -U labuser -d labdb -c "CREATE TABLE test (id int); INSERT INTO test VALUES (42);"
docker compose exec db psql -U labuser -d labdb -c "SELECT * FROM test;"
# Output: 42
```

Stop and remove containers:

bash

```bash
docker compose down
docker volume ls | grep pgdata  # Volume still exists
```

Restart and verify data survived:

bash

```bash
docker compose up -d
docker compose exec db psql -U labuser -d labdb -c "SELECT * FROM test;"
# Output: 42
```

### Step 2: The Danger of `down -v`

bash

```bash
docker compose down -v
docker volume ls | grep pgdata  # GONE
docker compose up -d
docker compose exec db psql -U labuser -d labdb -c "SELECT * FROM test;"
# ERROR: relation "test" does not exist
```

**Lesson:** `-v` destroys named volumes. Use it only when you intend to wipe state.

### Step 3: Bind Mount for Development

Create a host directory:

bash

```bash
mkdir -p compose-storage-lab/html
echo "<h1>Hello from host</h1>" > compose-storage-lab/html/index.html
```

Update `compose.yaml`:

yaml

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./html:/usr/share/nginx/html:ro
```

Run and test:

bash

```bash
docker compose up -d
curl http://localhost:8080
# Output: <h1>Hello from host</h1>
```

Edit live:

bash

```bash
echo "<h1>Updated live</h1>" > ~/compose-storage-lab/html/index.html
curl http://localhost:8080
# Output: <h1>Updated live</h1>
```

### Step 4: Mixing Both Patterns

yaml

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./html:/usr/share/nginx/html:ro
      - web_logs:/var/log/nginx

  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: labuser
      POSTGRES_PASSWORD: secret
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
  web_logs:
```

Run:

bash

```bash
docker compose up -d
docker compose exec web ls -la /var/log/nginx
# access.log and error.log are persisted in named volume web_logs
```

### Cleanup

bash

```bash
docker compose down -v
cd ~ && rm -rf ~/compose-storage-lab
```

---

## 8.3.5 Troubleshooting Scenario

**Scenario:** Your team runs `docker compose down -v` in CI to clean up after tests. Suddenly, the staging database is wiped and needs 2 hours to re-seed.

**Debug walkthrough:**

1. **Understand what `-v` does**
    
    bash
    
    ```bash
    docker compose down --help
    ```
    
    `-v, --volumes` = "Remove named volumes declared in the `volumes` section"
    
2. **Separate concerns**
    
    - Use `docker compose down` (without `-v`) for normal restarts.
    - Use `docker compose rm -f` to remove stopped containers without touching volumes.
    - Only use `-v` in CI if the volume is truly ephemeral (test caches, not databases).
        
3. **Protect critical volumes** Move seed data to an init script that runs on container start, so even if the volume is wiped, the database self-populates.
    
4. **Alternative: external volumes**
    
    yaml
    
    ```yaml
    volumes:
      pgdata:
        external: true
    ```
    
    Now `docker compose down -v` won't delete it because Compose doesn't manage it.
    

---

## 8.3.6 Interview Questions

### 🟢 Junior

- **Q:** What's the difference between a named volume and a bind mount?
    
    - **A:** A named volume is managed by Docker in its storage area and persists across container removals. A bind mount maps a specific host directory into the container.
        
- **Q:** How do you make data survive `docker compose down`?
    
    - **A:** Use a named volume and do NOT pass the `-v` flag to `docker compose down`.
        

### 🟡 Mid-Level

- **Q:** Why shouldn't you use bind mounts in production?
    - **A:** Bind mounts create a hard dependency on the host filesystem path. The container is no longer portable — it fails if the path doesn't exist or has wrong permissions on another host.
        
- **Q:** Where does Docker store named volumes by default?
    - **A:** `/var/lib/docker/volumes/<volume-name>/_data` on Linux.
        

### 🔴 Senior

- **Q:** A `docker compose down -v` in CI wiped a database volume. How do you prevent this without changing the CI script?
    - **A:** Mark the volume as `external: true` in `compose.yaml`. This removes it from Compose's lifecycle management — `down -v` will error instead of deleting it. Alternatively, use a volume driver that snapshots data, or ensure the database initialization scripts can re-seed automatically.
        
#### ما معنى `external: true`؟

مثال:

```
services:
  db:
    image: postgres
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
    external: true
```

هنا أنت تخبر Docker Compose:

> "لا تنشئ هذا الـ Volume ولا تحذفه، فهو موجود بالفعل وأديره أنا بنفسي."

لذلك يجب أن يكون الـ Volume موجودًا مسبقًا، مثلًا:

```
docker volume create postgres_data
```

بعدها يمكن لـ Compose استخدامه، لكنه لن يحذفه حتى عند تشغيل:

```
docker compose down -v
```

لأن الـ Volume أصبح **خارج إدارة Compose** (Externally Managed).

---

## 8.3.7 Flashcards

Table

|Q|A|
|:--|:--|
|What key declares a named volume in a service?|`volumes:` under the service|
|What key declares the volume itself at the top level?|`volumes:` at the root of `compose.yaml`|
|What flag deletes named volumes during teardown?|`-v` on `docker compose down`|
|What is the default volume driver?|`local`|
|What mount type maps a host path?|Bind mount|
|What does `:ro` at the end of a mount mean?|Read-only inside the container|
|Are named volumes portable across hosts?|No — they exist on the host where created|
|What is the risk of bind mounts?|Host path dependency, less portability|

---

## 8.3.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Named volumes|Persistent container data; backup target|
|`docker compose down -v`|Dangerous; document when it's safe to use|
|Bind mounts|Development only; avoid in production|
|`external: true`|Protects volumes from accidental Compose deletion|
|Volume drivers|Enables remote/cloud storage backends|
|Init scripts|Self-healing data seeding after volume loss|

---

## 8.3.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|Named volumes (`volumes:`)|`PersistentVolumeClaims`|
|Bind mounts|`hostPath` volumes (discouraged)|
|Volume drivers|`StorageClass` + CSI drivers|
|`docker volume ls`|`kubectl get pvc`|
|`docker compose down -v`|`kubectl delete pvc` (also destructive)|

---

## 8.3.10 Lesson Complete

**What the book wants you to know:**

- Named volumes persist data across container lifecycles
    
- Bind mounts are for development, not production
    
- `docker compose down -v` deletes volumes — use with extreme caution
    
- Top-level `volumes:` declares named volumes; service-level `volumes:` mounts them
    
- External volumes escape Compose lifecycle management
    

---

# 📘 Chapter 8 — Lesson 8.4: Environment & Config

_Following the book's actual coverage._

---

## 8.4.1 Three-Level Summary

### ⏱️ 30 Seconds

> Docker Compose reads environment variables from your shell and from `.env` files. You can inject them into containers using the `environment:` or `env_file:` keys. Never hardcode secrets in `compose.yaml` — use `.env` files (gitignored) or Docker secrets.

### ⏱️ 5 Minutes

> Compose resolves variables in `compose.yaml` using shell environment variables first, then a project-specific `.env` file. 
> The `environment:` key sets explicit values or passes shell variables through. 
> The `env_file:` key loads an entire file of key-value pairs. 
> *For sensitive data*, Docker provides a `secrets:` mechanism, though on non-Swarm setups it mounts secrets as files rather than using the secure Swarm backend. 
> The book emphasizes separating configuration by environment (dev, staging, prod) using multiple Compose files and `.env` files, and warns that `ARG` in Dockerfiles is for build-time variables while `ENV` is for runtime.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Your `compose.yaml` ***should not*** contain:
	- passwords, 
	- API keys, 
	- or host-specific paths. 
These change per environment (your laptop vs. CI vs. staging). You need a clean way to inject configuration without editing the YAML file or committing secrets to Git.

#### Variable Precedence ==أولوية المتغيرات== in Compose

Compose resolves variables in this order (highest to lowest):
==أي: إذا كان نفس المتغير موجودًا في أكثر من مكان، فمن الذي سيفوز؟==
1. **Shell environment variables** (`export DB_PASSWORD=secret`)
2. **`.env` file** in the same directory as `compose.yaml`
3. **Docker daemon defaults** (for some values)
4. **Hardcoded defaults** in `compose.yaml` (`${VAR:-default}`)
    

#### `.env` File Convention

bash

```bash
# .env
COMPOSE_PROJECT_NAME=myapp
POSTGRES_USER=app
POSTGRES_PASSWORD=changeme
POSTGRES_DB=myapp
API_PORT=8000
```

yaml

```yaml
# compose.yaml
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
  api:
    image: myapp
    ports:
      - "${API_PORT}:8000"
```

**Rules:**

- `.env` must be in the same directory as `compose.yaml`
- `.env` should be **gitignored**
- Compose automatically loads `.env` — no flag needed
    

#### `env_file:` vs. `environment:`

Table

|Feature|`environment:`|`env_file:`|
|:--|:--|:--|
|Sets env vars in container|Yes|Yes|
|Source|Inline or shell vars|External file|
|Use case|Few vars, explicit visibility|Many vars, shared across services|
|Can use variable substitution|Yes|No — literal values only|

yaml

```yaml
services:
  api:
    env_file:
      - .env
      - .env.local   # Can load multiple files
    environment:
      DEBUG: "true"   # Overrides values from env_file
```

#### Build-Time vs. Runtime

Table

|Dockerfile|Compose|When Available|
|:--|:--|:--|
|`ARG`|`args:`|Build time only|
|`ENV`|`environment:`|Build time + runtime|

yaml

```yaml
services:
  api:
    build:
      context: .
      args:
        APP_VERSION: ${APP_VERSION}  # Passed to Dockerfile ARG
    environment:
      APP_VERSION: ${APP_VERSION}      # Available inside running container
```

#### Secrets in Compose

Without Swarm, Compose handles secrets by mounting them as files:

yaml

```yaml
services:
  api:
    image: myapp
    secrets:
      - db_password

secrets:
  db_password:
    file: ./secrets/db_password.txt
```

Inside the container, the secret is available at `/run/secrets/db_password`.

**Important:** This is **not** encrypted at rest. It is a file mount. True Docker secrets require Swarm or Kubernetes.

#### Multiple Compose Files for Environments

bash

```bash
# Base file
docker compose -f compose.yaml -f compose.prod.yaml up -d
```

**`compose.prod.yaml` (overrides):**

yaml

```yaml
services:
  api:
    environment:
      DEBUG: "false"
    deploy:
      replicas: 3
```

Compose merges the files. Values in the later file override the earlier file.

### أولوية المتغيرات (Variable Precedence)

عندما تكتب متغيرًا مثل `${DB_PASSWORD}` داخل `compose.yaml`، فإن Docker Compose يبحث عن قيمته بالترتيب التالي من الأعلى أولوية إلى الأقل:

![IMG-20260720145100147](../../../Attachment/IMG-20260720145100147.png)

أي إذا كان نفس المتغير موجودًا في أكثر من مكان، فإن الرقم الأصغر هو الذي يفوز.

#### مثال عملي

```
export DB_PASSWORD=shell_secret
```

```
# .env
DB_PASSWORD=env_secret
```

```
services:
  db:
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD:-default_secret}
```

النتيجة داخل الحاوية:

POSTGRES_PASSWORD

shell_secret

لأن متغير الـ Shell أعلى أولوية من ملف `.env` ومن القيمة الافتراضية.

#### ملف .env

ملف `.env` يُستخدم لتخزين القيم التي يريد Compose استبدالها داخل `compose.yaml`.

```
# .env
COMPOSE_PROJECT_NAME=myapp
POSTGRES_USER=app
POSTGRES_PASSWORD=changeme
POSTGRES_DB=myapp
API_PORT=8000
```

```
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}

  api:
    image: myapp
    ports:
      - "${API_PORT}:8000"
```

#### ما الذي يحدث؟

- Compose يقرأ `.env` تلقائيًا.
    
- يستبدل `${POSTGRES_USER}` بالقيمة `app`.
    
- يستبدل `${API_PORT}` بالقيمة `8000`.
    

#### قواعد مهمة

- يجب أن يكون `.env` في نفس مجلد `compose.yaml`.
    
- لا ترفعه إلى Git إذا كان يحتوي أسرارًا.
    
- أضفه إلى `.gitignore`.
    

```
.env
```

### الفرق بين env_file و environment

#### env_file

يقرأ متغيرات من ملف خارجي

```
services:
  api:
    env_file:
      - .env
      - .env.local
```

مناسب عندما:

- لديك عشرات المتغيرات.
    
- تريد مشاركة نفس الملف بين عدة Services.
    
- تريد تقليل الضوضاء داخل YAML.
    

#### environment

تعريف المتغيرات مباشرة داخل Compose

```
services:
  api:
    environment:
      DEBUG: "true"
      LOG_LEVEL: info
```

مناسب عندما:

- عدد المتغيرات قليل.
    
- تريد أن تكون القيم واضحة وصريحة داخل الملف.
    
- تريد عمل override لقيم جاءت من `env_file`.
    

#### من يفوز بينهما؟

```
services:
  api:
    env_file:
      - .env
    environment:
      DEBUG: "true"
```

إذا كان `.env` يحتوي:

```
DEBUG=false
```

فالنتيجة داخل الحاوية:

DEBUG

true

لأن `environment:` يعلو على `env_file:`.

#### معلومة مهمة جدًا

الجملة:

env_file لا يدعم variable substitution

تعني أن الملف نفسه يُقرأ كقيم حرفية.

```
# file.env
URL=${HOST}:8080
```

لن يقوم Compose بتوسيع `${HOST}` داخل الملف.

سيصل إلى الحاوية حرفيًا:

```
URL=${HOST}:8080
```

### Build-Time vs Runtime

#### Build time (ARG)

```
ARG APP_VERSION
RUN echo $APP_VERSION
```

```
build:
  args:
    APP_VERSION: ${APP_VERSION}
```

متاح أثناء بناء الصورة فقط.

بعد انتهاء `docker build` يختفي ما لم تنسخه إلى `ENV`.

#### Runtime (ENV)

```
ENV APP_VERSION=1.0
```

```
environment:
  APP_VERSION: ${APP_VERSION}
```

متاح داخل الحاوية أثناء التشغيل.

يمكن للتطبيق قراءته عبر `env` أو `process.env` أو `os.environ`.

#### قاعدة ذهبية

ARG = للبناء فقط.

ENV / environment = للتشغيل (وقد يظهر أثناء البناء أيضًا إذا كان داخل الصورة).

### Secrets في Compose

```
services:
  api:
    image: myapp
    secrets:
      - db_password

secrets:
  db_password:
    file: ./secrets/db_password.txt
```

داخل الحاوية سيظهر الملف هنا:

```
/run/secrets/db_password
```

وتقرأه مثل:

```
cat /run/secrets/db_password
```

تحذير مهم

في Docker Compose العادي هذا ليس تشفيرًا حقيقيًا.

إنه مجرد file mount.

الـ Secrets الحقيقية المشفرة تحتاج Docker Swarm أو Kubernetes.

### العمل بعدة ملفات Compose

```
docker compose -f compose.yaml -f compose.prod.yaml up -d
```

Compose يدمج الملفات بالترتيب.

الملف الأخير يملك أولوية أعلى.

```
# compose.prod.yaml
services:
  api:
    environment:
      DEBUG: "false"
    deploy:
      replicas: 3
```

#### النتيجة

- أي قيمة موجودة في `compose.prod.yaml` تستبدل القيمة الموجودة في `compose.yaml`.
    
- القيم غير الموجودة تُورث من الملف الأساسي.
    

### الخلاصة التي تحفظها للمقابلات

#### أولوية القيم

![IMG-20260720145319516](../../../Attachment/IMG-20260720145319516.png)

#### فرق مهم

![IMG-20260720145333810](../../../Attachment/IMG-20260720145333810.png)
#### زمن التوفر

![IMG-20260720145346244](../../../Attachment/IMG-20260720145346244.png)

#### الأسرار

![IMG-20260720145405294](../../../Attachment/IMG-20260720145405294.png)

#### الملفات المتعددة
![IMG-20260720145416916](../../../Attachment/IMG-20260720145416916.png)

أفضل ممارسة عملية:

```
.env.example   ← يُرفع إلى Git
.env           ← لا يُرفع إلى Git
secrets/       ← لا تُرفع إلى Git
```

واستخدم `.env.example` ليعرف الفريق ما هي المتغيرات المطلوبة دون كشف القيم الحقيقية.

هذا بالضبط النمط الذي ستراه في أغلب مشاريع Docker Compose الاحترافية.

---

## 8.4.2 Analogy Engine

> **`.env` files are like a restaurant's prep list that changes by shift.**
> 
> The morning shift needs 50 eggs and 20 loaves of bread. The night shift needs 30 steaks and 100 bottles of wine. The kitchen layout (compose.yaml) never changes, but the prep list (.env) is different for each shift. You don't rewrite the kitchen manual every morning — you just swap the prep list.

> **Secrets are like the safe combination.**
> 
> Everyone knows where the safe is (the file path at `/run/secrets/`), but only the people with the combination (the container process) can read it. However, if you write the combination on a sticky note and stick it to the safe (hardcoding in compose.yaml), it's not a secret anymore.

---

## 8.4.3 Three-Level Explanation

### 🟢 Beginner

Put configuration values in a `.env` file next to your `compose.yaml`. Reference them with `${VAR}`. Don't commit `.env` to Git — add it to `.gitignore`. Use `environment:` to set a few variables, or `env_file:` to load many from a file.

### 🟡 Intermediate

Understand the precedence: shell variables override `.env` file variables. Use `.env` for non-sensitive defaults and shell exports for CI/CD overrides. For secrets, use the `secrets:` key with a `file:` source — this mounts the secret as a file at `/run/secrets/`, which is safer than environment variables (which can leak in `docker inspect` and process listings). Use multiple Compose files (`compose.yaml` + `compose.override.yaml` or `compose.prod.yaml`) to manage environment-specific changes without duplicating the entire stack.

### 🔴 Production

- In production, never use `.env` files on servers — they are plaintext and easy to leak. 
- Use a secrets manager (AWS Secrets Manager, HashiCorp Vault, Kubernetes secrets) and inject values at runtime. 
- The Compose `secrets:` feature without Swarm is just a file mount — acceptable for single-host but not true secret management. 
- For production orchestration, migrate to Kubernetes where secrets are native objects with RBAC control. 
- Always rotate secrets and never log them.

---

## 8.4.4 Hands-On Lab: Environment & Config

_Estimated time: 30–40 minutes_

### Step 1: Basic `.env` File

bash

```bash
mkdir ~/compose-env-lab && cd ~/compose-env-lab
```

**`.env`:**

bash

```bash
COMPOSE_PROJECT_NAME=envlab
POSTGRES_USER=labuser
POSTGRES_PASSWORD=labsecret
POSTGRES_DB=labdb
API_PORT=8080
```

**`compose.yaml`:**

yaml

```yaml
services:
  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}

  api:
    image: alpine
    command: sh -c 'echo "DB_USER=$$POSTGRES_USER" && echo "DB_PASS=$$POSTGRES_PASSWORD" && sleep 300'
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    ports:
      - "${API_PORT}:80"
```

Run and verify:

bash

```bash
docker compose up -d
docker compose logs api
# Should show the env vars
docker compose ps
# Should show port 8080 mapped
```

### Step 2: Override with Shell Variable

bash

```bash
# Override the port just for this invocation
API_PORT=9090 docker compose up -d
docker compose ps
# Now port 9090 is mapped instead of 8080
```

### Step 3: Using `env_file`

Create `api.env`:

bash

```bash
DEBUG=true
LOG_LEVEL=debug
```

Update `compose.yaml`:

yaml

```yaml
services:
  api:
    image: alpine
    env_file:
      - api.env
    command: sh -c 'echo "DEBUG=$$DEBUG" && echo "LOG=$$LOG_LEVEL" && sleep 300'
```

Run:

bash

```bash
docker compose up -d
docker compose logs api
```

### Step 4: Secrets (File Mount)

Create a secret:

bash

```bash
mkdir -p secrets
echo "supersecretpassword" > secrets/db_password.txt
chmod 600 secrets/db_password.txt
```

Update `compose.yaml`:

yaml

```yaml
services:
  api:
    image: alpine
    command: sh -c 'cat /run/secrets/db_password && sleep 300'
    secrets:
      - db_password

secrets:
  db_password:
    file: ./secrets/db_password.txt
```

Run and verify:

bash

```bash
docker compose up -d
docker compose logs api
# Should print: supersecretpassword
```

### Step 5: Multiple Compose Files

Create `compose.prod.yaml`:

yaml

```yaml
services:
  api:
    environment:
      DEBUG: "false"
```

Run the override:

bash

```bash
docker compose -f compose.yaml -f compose.prod.yaml config
# Shows the merged config — DEBUG is false
```

### Cleanup

bash

```bash
docker compose down
cd ~ && rm -rf ~/compose-env-lab
```

---

## 8.4.5 Troubleshooting Scenario

**Scenario:** Your CI pipeline fails with `ERROR: build path /home/runner/work/... either does not exist, is not accessible, or is not a valid URL.`

**Debug walkthrough:**

1. **Check if the `.env` file is missing in CI**
    
    bash
    
    ```bash
    cat .env
    ```
    
    If you gitignored `.env`, CI won't have it.
    
2. **Fix options:**
    
    - Set env vars in CI settings (GitHub secrets, GitLab variables, etc.)
        
    - Provide a `.env.example` committed to Git, and copy it in CI:
        
        bash
        
        ```bash
        cp .env.example .env
        ```
        
    - Use shell exports in the CI script before `docker compose up`
        
3. **Validate variable resolution**
    
    bash
    
    ```bash
    docker compose config
    ```
    
    This prints the resolved YAML. If a variable is blank, it was not loaded.
    

---

## 8.4.6 Interview Questions

### 🟢 Junior

- **Q:** How do you pass environment variables to a Compose service?
    
    - **A:** Use the `environment:` key in the service, or load them from an `.env` file.
        
- **Q:** Should you commit `.env` files to Git?
    
    - **A:** No. Add `.env` to `.gitignore` to avoid leaking secrets.
        

### 🟡 Mid-Level

- **Q:** What's the difference between `env_file` and `environment` in Compose?
    - **A:** `env_file` loads all variables from an external file. `environment` sets them explicitly in the YAML. `environment` values override `env_file` values.
        
- **Q:** How do you use different configs for dev and production?
    - **A:** Use multiple Compose files: `docker compose -f compose.yaml -f compose.prod.yaml up -d`. The later file overrides values from the first.
        

### 🔴 Senior

- **Q:** Why are environment variables a poor mechanism for secrets, and what's better?
    - **A:** 
	    - Environment variables are visible in `docker inspect`, process listings (`ps e`), and logs. 
	    - They can leak through error reporting. 
	    - Better: 
		    - use file-based secrets mounted at `/run/secrets/`, or a proper secrets manager (Vault, AWS Secrets Manager, Kubernetes secrets). 
		- In Compose without Swarm, `secrets:` mounts a file, which is slightly better than env vars but still not encrypted at rest.
        

---

## 8.4.7 Flashcards

Table

|Q|A|
|:--|:--|
|What file does Compose automatically load for env vars?|`.env`|
|What syntax references a variable in compose.yaml?|`${VAR}`|
|What key loads an entire env file into a service?|`env_file:`|
|What overrides what: shell vars or `.env` file?|Shell variables override `.env`|
|Where are Compose secrets mounted inside the container?|`/run/secrets/<name>`|
|Should `.env` be in `.gitignore`?|Yes|
|What is the difference between `ARG` and `ENV`?|`ARG` is build-time only; `ENV` is runtime|
|How do you provide a default if a variable is unset?|`${VAR:-default}`|

---

## 8.4.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`.env` files|Development only; never deploy to production servers|
|`environment:`|Acceptable for non-sensitive config|
|`secrets:` (file mount)|Better than env vars for single-host; not encrypted|
|Shell variable override|CI/CD pipeline integration|
|Multiple compose files|Environment-specific configuration without duplication|
|`${VAR:-default}`|Defensive defaults to prevent startup failures|

---

## 8.4.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|`.env` file|`ConfigMap` or `Secret` (base64 encoded)|
|`environment:`|`env:` in pod spec|
|`env_file:`|`envFrom:` + `ConfigMap`|
|`secrets:` (file mount)|`Secret` volume mount at `/run/secrets/`|
|Variable substitution|Helm templating or Kustomize|
|Multiple compose files|Kustomize overlays or Helm values files|

---

## 8.4.10 Lesson Complete

**What the book wants you to know:**

- Use `.env` files for local configuration and keep them out of Git
    
- Understand variable precedence: shell > `.env` > defaults
    
- Use `secrets:` for sensitive data, even if it's just a file mount
    
- Separate environments with multiple Compose files
    
- Never hardcode production secrets in `compose.yaml`
    

---
---

# 📘 Chapter 8 — Lesson 8.5: Build Integration

_Following the book's actual coverage._

---

## 8.5.1 Three-Level Summary

### ⏱️ 30 Seconds

> Instead of pulling pre-built images, Docker Compose can **build images from a Dockerfile** using the `build:` key. Run `docker compose build` to build all services, or `docker compose up --build` to build then start. You specify the build `context` (where Docker looks for files) and can pass `args` that become `ARG` variables in the Dockerfile.

### ⏱️ 5 Minutes

> - The `build:` key in a service tells Compose to run `docker build` instead of `docker pull`. - By default, Compose names the resulting image as `<project>_<service>` (e.g., `myapp_api`). 
> - You can set a custom `dockerfile` name, define the `context` directory (what gets sent to the daemon), and pass `args` that map to Dockerfile `ARG` instructions. 
> - This is how you integrate custom code into a multi-service stack. 
> - Multi-stage builds work naturally with Compose: 
> 	- you reference the final stage image in the service, while the Dockerfile handles compilation, dependency installation, and artifact copying. 
> - The book emphasizes that `args` are for build-time configuration (e.g., version strings, build flags) and are distinct from runtime `environment` variables.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Your application isn't just off-the-shelf images like `nginx` or `postgres`. You have custom code that needs to be containerized. Without Compose, you manually build:

bash

```bash
docker build -t myapp:v1 ./api
docker run -d myapp:v1
```

Then you build the frontend:

bash

```bash
docker build -t myweb:v1 ./web
docker run -d myweb:v1
```

Compose collapses this into one declarative file and one command.

#### The `build:` Key

yaml

```yaml
services:
  api:
    build:
      context: ./api          # Directory sent to Docker daemon
      dockerfile: Dockerfile  # Optional: defaults to 'Dockerfile'
    ports:
      - "8000:8000"
```

**What happens:**

1. Compose sends the `./api` directory to the Docker daemon as the build context.
    
2. The daemon runs `docker build` using `./api/Dockerfile`.
    
3. The resulting image is tagged automatically (e.g., `myproject_api`).
    
4. Compose then runs a container from that image.
    

#### Build Arguments

yaml

```yaml
services:
  api:
    build:
      context: ./api
      args:
        APP_VERSION: 1.2.3
        BUILD_ENV: production
```

**Dockerfile:**

dockerfile

```dockerfile
ARG APP_VERSION
ARG BUILD_ENV
RUN echo "Building version ${APP_VERSION} for ${BUILD_ENV}"
```

**Rules:**

- `args` in Compose map to `ARG` in Dockerfile.
- They are only available at build time, not runtime.
- If an `ARG` has no default in the Dockerfile and no value in Compose, the build fails.
    

#### Multi-Stage Builds with Compose

dockerfile

```dockerfile
# Dockerfile
FROM golang:1.21 AS builder
WORKDIR /app
COPY . .
RUN go build -o myapp

FROM alpine:latest
RUN apk add --no-cache ca-certificates
COPY --from=builder /app/myapp /usr/local/bin/myapp
CMD ["myapp"]
```

yaml

```yaml
services:
  api:
    build:
      context: ./api
    image: myapp:latest  # Optional: force a specific tag
```

Compose builds the Dockerfile. The final stage (`alpine`) becomes the service image. The `builder` stage is discarded.

دعني أشرح ما يحدث خطوة بخطوة:

##### 1. يبدأ Compose بعملية البناء

```
services:
  api:
    build:
      context: ./api
```

يعادل تقريبًا تنفيذ:

```
docker build ./api
```

---

##### 2. Docker يقرأ الـ Dockerfile

```
FROM golang:1.21 AS builder
```

ينشئ مرحلة اسمها:

```
builder
```

---

##### 3. يبني التطبيق

```
COPY . .
RUN go build -o myapp
```

ينتج ملفًا:

```
/app/myapp
```

داخل مرحلة **builder** فقط.

---

##### 4. يبدأ المرحلة الثانية

```
FROM alpine:latest
```

هذه صورة جديدة تمامًا.

ليس بها:

- Go
- Source Code
- Build Tools

---

##### 5. ينسخ الملف التنفيذي فقط

```
COPY --from=builder /app/myapp /usr/local/bin/myapp
```

لاحظ أنه لا ينسخ:

```
*.go
go.mod
go.sum
```

ولا ينسخ مترجم Go.

بل ينسخ فقط:

```
myapp
```

---

##### 6. الصورة النهائية

تصبح تقريبًا:

```
alpine
│
├── ca-certificates
└── /usr/local/bin/myapp
```

ولا تحتوي على:

```
golang
gcc
git
source code
```

---

#### ماذا يقصد الكتاب بعبارة:

> The builder stage is discarded.

لا يعني أن Docker لم يبنِ مرحلة `builder`.

بل يعني:

- Docker استخدمها أثناء البناء.
- أخذ منها الملف التنفيذي.
- لم يجعلها الصورة النهائية التي سيشغّلها Compose.

أي أن:

```
builder
      │
      │  COPY
      ▼
+------------------+
| final alpine     |
| myapp            |
+------------------+
```

ثم عند تشغيل:

```
docker compose up
```

سيتم تشغيل:

```
alpine
```

وليس

```
golang
```

---

#### هل مرحلة `builder` تُحذف تمامًا؟

ليس دائمًا.

مع **BuildKit** (وهو الوضع الافتراضي في الإصدارات الحديثة)، يتم الاحتفاظ بطبقات البناء في **Cache** لتسريع عمليات البناء اللاحقة، لكن **لا يتم استخدامها كصورة تشغيل (runtime image)**.

بمعنى آخر:

- ✅ الخدمة تعمل باستخدام **المرحلة الأخيرة فقط** (`alpine`).
- ✅ مرحلة `builder` قد تبقى في الـ **build cache** لتسريع إعادة البناء.
- ❌ لا تُستخدم كحاوية تشغيل ولا تُدفع إلى الـ Registry كالصورة النهائية (إلا إذا طلبت ذلك صراحة).

---

#### Image Naming

When you use `build:` without `image:`, Compose names the image:

plain

```plain
<project>_<service>
```

Example: in directory `myapp`, service `api` → image `myapp_api`.

If you add `image: myapp/api:v1`, Compose tags the built image with that name.

#### Build vs. Up

Table

|Command|What It Does|
|:--|:--|
|`docker compose build`|Builds all services with `build:` defined.|
|`docker compose build api`|Builds only the `api` service.|
|`docker compose up --build`|Builds images, then starts containers.|
|`docker compose up -d --no-build`|Starts containers without rebuilding.|

#### Caching

Docker caches each build layer. Compose respects this. If you change source code, the `COPY . .` layer invalidates and everything after it rebuilds. If you only change `compose.yaml` runtime settings, the image doesn't rebuild.

---

## 8.5.2 Analogy Engine

> **Using `build:` in Compose is like a restaurant with its own bakery.**
> 
> Instead of buying bread from a supplier (`image: nginx`), the restaurant bakes it fresh every morning (`build: ./bakery`). The head chef (Compose) sends the recipe (Dockerfile) and ingredients (build context) to the bakers (Docker daemon). The bread comes out, gets labeled with the restaurant's name (image tag), and goes straight to the tables (containers). If the chef changes the recipe ingredients (`args`), the bread is rebaked. If the chef just changes the table arrangement (ports, environment), the existing bread is used.

---

## 8.5.3 Three-Level Explanation

### 🟢 Beginner

Add `build: .` to a service and Compose will build a Dockerfile in that directory. Run `docker compose up --build` to build and start everything at once. Use `args` to pass values into the Dockerfile during build.

### 🟡 Intermediate

The `context` directory is what gets sent to the Docker daemon. Keep it small — exclude large files with `.dockerignore`. Use `args` for build-time variables (version strings, feature flags) and `environment` for runtime variables. Multi-stage builds reduce final image size; Compose builds the full Dockerfile but only the final stage becomes the running container. Tag images explicitly with `image:` if you need to push to a registry later.

### 🔴 Production

- In production, don't build on the production server. Build in CI, push to a registry, and use `image:` in production Compose files. 
- The `build:` key is for development and CI only. 
- Use `.dockerignore` aggressively to prevent sending secrets or large artifacts to the daemon. 
- Cache mounts (`RUN --mount=type=cache`) speed up repeated builds. 
- For multi-service apps, build order matters only if services depend on each other's images — otherwise, builds are parallelized.

---

## 8.5.4 Hands-On Lab: Build Integration

_Estimated time: 30–40 minutes_

### Step 1: Basic Build

bash

```bash
mkdir ~/compose-build-lab && cd ~/compose-build-lab
mkdir api
```

**`api/Dockerfile`:**

dockerfile

```dockerfile
FROM python:3.11-alpine
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

**`api/requirements.txt`:**

plain

```plain
flask
```

**`api/app.py`:**

Python

```python
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from built image!\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

**`compose.yaml`:**

yaml

```yaml
services:
  api:
    build:
      context: ./api
    ports:
      - "5000:5000"
```

Run:

bash

```bash
docker compose up --build -d
curl http://localhost:5000
# Output: Hello from built image!
```

Check the built image:

bash

```bash
docker images | grep compose-build-lab
```

### Step 2: Build Arguments

Update `api/Dockerfile`:

dockerfile

```dockerfile
FROM python:3.11-alpine
ARG APP_VERSION=unknown
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
RUN echo "Version: ${APP_VERSION}" > version.txt
CMD ["python", "app.py"]
```

Update `compose.yaml`:

yaml

```yaml
services:
  api:
    build:
      context: ./api
      args:
        APP_VERSION: 1.2.3
    ports:
      - "5000:5000"
```

Rebuild and verify:

bash

```bash
docker compose up --build -d
docker compose exec api cat /app/version.txt
# Output: Version: 1.2.3
```

### Step 3: Multi-Stage Build

Replace `api/Dockerfile`:

dockerfile

```dockerfile
FROM python:3.11-alpine AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-alpine
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
ENV PATH=/root/.local/bin:$PATH
CMD ["python", "app.py"]
```

Build and check size:

bash

```bash
docker compose build
docker images | grep compose-build-lab_api
# Compare with non-multi-stage if you have one
```

### Step 4: Explicit Image Tag

Update `compose.yaml`:

yaml

```yaml
services:
  api:
    build:
      context: ./api
      args:
        APP_VERSION: 1.2.3
    image: myapp/api:1.2.3
    ports:
      - "5000:5000"
```

Build and verify:

bash

```bash
docker compose build
docker images | grep myapp/api
# Output: myapp/api  1.2.3
```

### Step 5: `.dockerignore`

Create `api/.dockerignore`:

plain

```plain
__pycache__
*.pyc
.env
.git
```

This prevents sending unnecessary files to the daemon, speeding up builds.

### Cleanup

bash

```bash
docker compose down
docker rmi myapp/api:1.2.3 compose-build-lab_api 2>/dev/null
cd ~ && rm -rf ~/compose-build-lab
```

---

## 8.5.5 Troubleshooting Scenario

**Scenario:** You change `api/app.py` and run `docker compose up`, but the changes don't appear. The old code is still running.

**Debug walkthrough:**

1. **Did you rebuild?**
    
    bash
    
    ```bash
    docker compose up --build -d
    ```
    
    Without `--build`, Compose uses the existing image.
    
2. **Is the change in the build context?** Check if the file is excluded by `.dockerignore`.
    
3. **Is Docker caching the layer?** If you edited a file copied early in the Dockerfile (e.g., `requirements.txt`), all subsequent layers rebuild. If you edited a file copied at the end (e.g., `COPY . .`), only the last layer rebuilds — which is fast.
    
4. **Did you mount a bind volume that shadows the built code?**
    
    yaml
    
    ```yaml
    volumes:
      - ./api:/app
    ```
    
    If this exists, the container sees host files, not the built image files. The bind mount overrides the `COPY` instruction.
    

---

## 8.5.6 Interview Questions

### 🟢 Junior

- **Q:** How do you tell Compose to build an image instead of pulling it?
    
    - **A:** Use the `build:` key in the service, specifying the `context` directory.
        
- **Q:** What command builds and starts services in one step?
    
    - **A:** `docker compose up --build`
        

### 🟡 Mid-Level

- **Q:** What's the difference between `args` and `environment` in Compose?
    - **A:** `args` are passed to the Dockerfile at build time and map to `ARG`. `environment` sets variables inside the running container and maps to `ENV`.
        
- **Q:** How does Compose name an image built from a service?
    - **A:** By default, `<project>_<service>`. You can override with the `image:` key.
        

### 🔴 Senior

- **Q:** Why shouldn't you use `build:` in a production Compose file?
    - **A:** 
	    - Production should use immutable, pre-built images from a registry. 
	    - Building on the production host introduces variability, longer deploy times, and potential supply chain risks. 
	    - The production file should use `image:` only; build in CI.
        
- **Q:** A developer has `volumes: [./api:/app]` and `build: ./api` in the same service. What problem can this cause?
    - **A:** The bind mount shadows the built image contents. If the developer installs dependencies during the build (`pip install`, `npm install`), they exist in the image but are hidden by the bind mount at runtime. The container sees the host directory, which may lack `node_modules` or virtualenvs, causing "module not found" errors.
        

هذه من أكثر المشاكل شيوعًا في Docker، خاصة مع Node.js وPython.

الفكرة الأساسية هي:

> **الـ Bind Mount يغطي (Shadows أو Masks) الملفات الموجودة داخل الـ Image.**

دعنا نفهم ذلك خطوة بخطوة.

---

#### المرحلة الأولى: بناء الـ Image

لنفترض أن لديك:

```
services:
  api:
    build: ./api
    volumes:
      - ./api:/app
```

والـ Dockerfile:

```
FROM python:3.11

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

أثناء تنفيذ:

```
docker build
```

يحدث الآتي:

```
Host
api/
 ├── app.py
 ├── requirements.txt
```

↓

ينسخ Docker الملفات إلى الـ Image

↓

```
Image

/app
 ├── app.py
 ├── requirements.txt
 └── Packages installed
```

لاحظ أن:

```
RUN pip install
```

تم أثناء البناء.

---

#### المرحلة الثانية: تشغيل الحاوية بدون Bind Mount

إذا شغلت الحاوية هكذا:

```
services:
  api:
    build: ./api
```

فداخل الحاوية سترى:

```
/app
    app.py
    requirements.txt
```

وكل شيء يعمل.

---

#### المرحلة الثالثة: إضافة Bind Mount

الآن أضفت:

```
volumes:
  - ./api:/app
```

ماذا يحدث؟

بدلاً من استخدام

```
/app
```

الموجود داخل الـ Image

يقوم Docker بعمل Mount للمجلد الموجود على جهازك فوقه.

فتصبح الصورة هكذا:

```
Image

/app
    app.py
    requirements.txt
```

لكن عند تشغيل الحاوية

```
Host

./api
    app.py
    requirements.txt
```

↓

يقوم Docker بعمل

```
./api
      │
      ▼
Container

/app
```

فتصبح الحاوية ترى:

```
Container

/app
    app.py
    requirements.txt
```

وليس الملفات الأصلية الموجودة داخل الـ Image.

---

#### لماذا يقول Shadows؟

تخيل أن داخل الـ Image يوجد:

```
/app
    file1
    file2
```

ثم عملت:

```
./api:/app
```

وأنت على جهازك لديك فقط:

```
./api
    file1
```

النتيجة داخل الحاوية تصبح:

```
/app
    file1
```

أما

```
file2
```

فقد اختفى.

ليس لأنه حذف.

بل لأنه أصبح مخفيًا خلف الـ Bind Mount.

ولهذا تسمى:

> Shadowing

أو

> Masking

---

#### مثال Node.js

Dockerfile

```
COPY package*.json .

RUN npm install

COPY . .
```

بعد البناء يصبح داخل الـ Image:

```
/app

package.json
server.js
node_modules/
```

كل شيء ممتاز.

---

ثم تشغل:

```
volumes:
  - ./api:/app
```

وعلى جهازك لديك:

```
./api

package.json
server.js
```

لكن لا يوجد:

```
node_modules
```

لأنك أضفته إلى `.gitignore`.

---

الحاوية الآن ترى:

```
/app

package.json
server.js
```

وأين ذهب؟

```
node_modules
```

اختفى.

فتشغل التطبيق:

```
npm start
```

ويظهر:

```
Error:
Cannot find module express
```

رغم أنك نفذت:

```
npm install
```

أثناء الـ Build.

---

#### نفس المشكلة مع Python

Dockerfile

```
RUN pip install -r requirements.txt
```

لو كنت تستخدم Virtual Environment داخل `/app/venv`

ثم عملت:

```
volumes:
  - ./api:/app
```

فسيختفي:

```
venv/
```

وتحصل على:

```
ModuleNotFoundError
```

---

#### لماذا يحدث ذلك؟

لأن الـ Image يحتوي على:

```
Image

/app
```

لكن الـ Bind Mount يقول:

```
انس هذا كله

واستخدم

./api
```

---

#### كيف يتجنب الناس هذه المشكلة؟

في Node.js يستخدمون غالبًا:

```
services:
  api:
    build: .

    volumes:
      - .:/app
      - /app/node_modules
```

لاحظ السطر الثاني.

هذا Anonymous Volume يمنع مجلد `node_modules` الموجود داخل الحاوية من أن يُغطى بواسطة الـ Bind Mount، فيبقى موجودًا داخل الحاوية بينما تظل بقية ملفات المشروع مرتبطة بالمجلد على جهازك.

---

## الخلاصة

- أثناء **البناء (Build)** تُنسخ الملفات إلى الـ Image وتُثبت الاعتمادات (`pip install` أو `npm install`).
- عند **التشغيل (Run)**، إذا استخدمت `./api:/app` فإن مجلد `/app` داخل الـ Image يصبح **مخفيًا** ويستبدل بمجلد `./api` من جهازك.
- إذا كان مجلد المضيف لا يحتوي على الملفات أو الاعتمادات التي كانت موجودة داخل الـ Image (مثل `node_modules` أو `venv`)، فسيفشل التطبيق برسائل مثل **"Module not found"** أو **"Cannot find module"**.

لهذا السبب يُستخدم **Bind Mount** عادةً لتطوير الكود، مع الحرص على عدم تغطية المجلدات التي تحتوي على الاعتمادات المثبتة داخل الـ Image.

---

## 8.5.7 Flashcards

Table

|Q|A|
|:--|:--|
|What key tells Compose to build an image?|`build:`|
|What sub-key defines the directory sent to the daemon?|`context:`|
|What sub-key passes values to Dockerfile `ARG`?|`args:`|
|What command builds all services?|`docker compose build`|
|What flag builds before starting?|`--build`|
|What key tags the built image explicitly?|`image:`|
|Are `args` available at runtime?|No — build-time only|
|What file excludes files from the build context?|`.dockerignore`|
|What is the default image name from Compose build?|`<project>_<service>`|
|Do multi-stage builds work with Compose?|Yes — final stage becomes the service image|

---

## 8.5.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`build:`|Development and CI only|
|`context:`|Keep small with `.dockerignore`|
|`args`|Build-time configuration (versions, flags)|
|`image:`|Required for production registry workflows|
|Multi-stage builds|Smaller attack surface, faster deploys|
|`docker compose up --build`|Local dev workflow; never production deploy|

---

## 8.5.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|`build:`|Not native — K8s uses pre-built images|
|`context:`|CI pipeline workspace|
|`args`|Build arguments in CI (Dockerfile `ARG`)|
|`image:`|`image:` in pod/deployment spec|
|Multi-stage Dockerfile|Same Dockerfile works for K8s builds|
|`.dockerignore`|Same best practice for CI builds|

---

## 8.5.10 Lesson Complete

**What the book wants you to know:**

- `build:` integrates Dockerfile construction into your stack
    
- Use `args` for build-time, `environment` for runtime
    
- Tag images with `image:` if you need to push or reference them elsewhere
    
- Multi-stage builds reduce final image size and work seamlessly with Compose
    
- Build in CI, not on production hosts


---
---

# 📘 Chapter 8 — Lesson 8.6: Dependency & Health

_Following the book's actual coverage._

---

## 8.6.1 Three-Level Summary

### ⏱️ 30 Seconds

> `depends_on` controls the **startup order** of services in Compose. It ensures the database starts before the API, but it does **not** wait for the database to be "ready" — only for the container to be running. For true readiness, use **health checks** so that a service only starts after its dependency passes a health test.

### ⏱️ 5 Minutes

> Compose starts services in dependency order: 
> 	- if `api` `depends_on` `db`, Compose creates and starts `db` first. 
> 	- However, `depends_on` only waits for the container state to be `running`, not for the application inside to be ready. 
> 	- A database container may be "running" but still initializing. 
> 	- This leads to race conditions where `api` tries to connect before Postgres is accepting connections. 
> 	- The solution is **`depends_on`** with **`condition: service_healthy`** (Compose v3+ file format 3.4+), which blocks startup until the dependency's health check passes. 
> 	- You define health checks in the service using the **`healthcheck:`** key with an interval, timeout, retries, and start period. 
> The book also covers `restart` policies, which work with health checks to create self-healing local stacks.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

In a multi-service stack, order matters. You can't start an API server before its database is ready. But "ready" means two things:

1. **Container is running** — the process started
2. **Application is accepting work** — the database is listening, migrations ran, etc.
    

`depends_on` alone only solves #1. Health checks solve #2.

#### `depends_on` Basics

yaml

```yaml
services:
  db:
    image: postgres:15

  api:
    image: myapp
    depends_on:
      - db
```

**What this does:**

- `docker compose up` creates `db` container first
- Then creates `api` container
- But `api` may start **before** Postgres is ready to accept connections
    

#### The Race Condition

Text

```text
Timeline:
T+0s   Compose starts db container
T+1s   db container status = "running" (Postgres still initializing)
T+2s   Compose starts api container
T+3s   api tries to connect to db → CONNECTION REFUSED
T+5s   Postgres finishes init → now ready
T+3s   api has already crashed or retried
```

#### Health Checks

yaml

```yaml
services:
  db:
    image: postgres:15
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      timeout: 3s
      retries: 5
      start_period: 10s

  api:
    image: myapp
    depends_on:
      db:
        condition: service_healthy
```

**How it works:**

- Compose starts `db`
- Runs the health check every `interval` seconds
- After `retries` consecutive successes, `db` status becomes `healthy`
- Only then does Compose start `api`
    

**Health check options:**

Table

| Key            | Meaning                                                                                                         |
| :------------- | :-------------------------------------------------------------------------------------------------------------- |
| `test`         | Command to run. Can be `["CMD", "curl", "-f", "http://localhost"]` or `["CMD-SHELL", "command"]`                |
| `interval`     | How often to check (default: 30s)                                                                               |
| `timeout`      | How long to wait for the command to return (default: 30s)                                                       |
| `retries`      | Consecutive failures before marking unhealthy ==الفشل المتكرر قبل تصنيف الحالة على أنها غير صحية== (default: 3) |
| `start_period` | Grace period during startup when failures don't count (default: 0s)                                             |
| `disable`      | Set to `true` to disable (useful in overrides)                                                                  |

#### Conditions for `depends_on`

yaml

```yaml
depends_on:
  db:
    condition: service_healthy    # Wait for health check
  cache:
    condition: service_started    # Just wait for container to start (default)
  init:
    condition: service_completed_successfully  # For one-off init jobs
```

#### `service_completed_successfully`

Useful for database migrations or schema setup:

yaml

```yaml
services:
  migrate:
    image: myapp
    command: python manage.py migrate
    depends_on:
      db:
        condition: service_healthy

  api:
    image: myapp
    depends_on:
      migrate:
        condition: service_completed_successfully
```

Now `api` waits for migrations to finish successfully.

#### Restart Policies

yaml

```yaml
services:
  api:
    image: myapp
    restart: unless-stopped
```

Table

| Policy           | Behavior                                            |
| :--------------- | :-------------------------------------------------- |
| `no`             | Never restart (default)                             |
| `always`         | Always restart if it stops, unless manually stopped |
| `unless-stopped` | Restart unless manually stopped                     |
| `on-failure`     | Restart only if the container exits with an error   |

**Interaction with health checks:**

- A health check failure does **not** trigger a restart by itself
- Health checks are for dependency ordering and load balancer readiness
- Combine with an external watchdog or orchestrator for restart-on-unhealthy
    
##### علاقة Restart Policy بالـ Health Check

لنفترض لديك:

```
healthcheck:
```

وأصبح الـ Health Check:

```
healthy

↓

unhealthy
```

هل يعيد Docker تشغيل الحاوية؟

**الإجابة: لا.**

Docker يغير الحالة فقط:

```
STATUS

Up 10m (unhealthy)
```

ولا يوقفها ولا يعيد تشغيلها.

---

###### لماذا؟

لأن Health Check وظيفته أن يقول:

> التطبيق داخل الحاوية لم يعد يعمل كما ينبغي.

وليس:

> اقتل الحاوية.

---

##### من الذي يعيد تشغيل الحاوية إذا أصبحت Unhealthy؟

في البيئات الاحترافية:

- Kubernetes
- Docker Swarm
- Nomad
- أو Watchdog خارجي (مثل systemd أو Monit أو سكربت مراقبة)

هذه الأنظمة تراقب الـ Health Check، وإذا بقيت الحاوية `unhealthy` لفترة معينة، تقوم بإعادة تشغيلها أو استبدالها.

---

##### أي سياسة تستخدم؟

|السيناريو|السياسة المناسبة|
|---|---|
|تطوير محلي|`no`|
|خدمة ويب (Nginx، API، Odoo...)|`unless-stopped`|
|قواعد بيانات (PostgreSQL، MySQL، Redis...)|`unless-stopped`|
|مهمة مؤقتة (Batch Job)|`on-failure` أو `no` حسب الحاجة|
|تريد أن تعود الحاوية دائمًا بعد أي توقف أو إعادة تشغيل للنظام|`always`|

###### ما الذي أستخدمه في أغلب مشاريع DevOps؟

في معظم مشاريع الإنتاج التي تُدار بـ Docker Compose (بدون Kubernetes)، ستجد غالبًا:

```
restart: unless-stopped
```

لأنه يحقق توازنًا جيدًا:

- يعيد تشغيل الحاوية إذا تعطلت أو بعد إعادة تشغيل الخادم.
- لكنه يحترم قرارك إذا أوقفت الحاوية يدويًا لأغراض الصيانة أو الاختبار.
---

## 8.6.2 Analogy Engine

> **`depends_on` without health checks is like a restaurant opening before the kitchen is ready.**
> 
> The host seats guests (starts the API) because the kitchen door is open (container is running). But the chefs haven't arrived yet (database is still initializing). Orders pile up, guests get angry (connection refused), and the restaurant gets bad reviews (crashed app). The health check is the manager verifying the kitchen is actually cooking before seating anyone.

> **`service_completed_successfully` is like a construction crew finishing foundation work before the framers arrive.**
> 
> The foundation team (migrate) must finish their job completely before the framers (API) can start. If the foundation cracks (migration fails), the framers shouldn't start building on top of it.

---

## 8.6.3 Three-Level Explanation

### 🟢 Beginner

`depends_on` makes sure your database starts before your app. But the app might still crash if the database isn't ready. Add a `healthcheck` to the database and use `condition: service_healthy` so the app waits until the database is truly ready.

### 🟡 Intermediate

`depends_on` only controls startup order, not runtime dependencies. A service can still fail if its dependency crashes later. Health checks use a command (like `pg_isready`, `curl`, or a custom script) to verify readiness. Set `start_period` generously for slow-starting services like JVM apps or databases. Use `service_completed_successfully` for one-off initialization jobs (migrations, schema loads). Restart policies keep services alive, but don't confuse them with health checks — they solve different problems.

### 🔴 Production

- In production, never rely on `depends_on` for distributed system coordination. 
- It's a single-host, single-startup construct. 
- Use a proper init system or orchestrator that handles :
	- retries, 
	- backoff, 
	- and circuit breaking. 
- Health checks in Compose map to Kubernetes **`livenessProbe`** and **`readinessProbe`**. 
- The **`livenessProbe`** determines if a container should be restarted; the **`readinessProbe`** determines if it should receive traffic. 
- In Compose, you only get a crude approximation of readiness ==لن تحصل إلا على تقدير تقريبي تقريبي للاستعداد.==. 
- For production resilience ==لضمان مرونة الإنتاج==, implement retry logic in your application code — don't depend on the infrastructure to sequence everything perfectly.

---

## 8.6.4 Hands-On Lab: Dependency & Health

_Estimated time: 30–40 minutes_

### Step 1: The Race Condition (Without Health Checks)

bash

```bash
mkdir ~/compose-health-lab && cd ~/compose-health-lab
```

**`compose.yaml`:**

yaml

```yaml
services:
  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: lab
      POSTGRES_PASSWORD: lab
      POSTGRES_DB: lab

  api:
    image: alpine
    command: sh -c 'echo "Connecting to db..."; nc -z db 5432 && echo "SUCCESS" || echo "FAILED"; sleep 300'
    depends_on:
      - db
```

Run:

bash

```bash
docker compose up -d
docker compose logs api
```

**Result:** Often `FAILED` because `api` starts before Postgres is listening.

### Step 2: Add Health Check

Update `compose.yaml`:

yaml

```yaml
services:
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
      retries: 10
      start_period: 5s

  api:
    image: alpine
    command: sh -c 'echo "Connecting to db..."; nc -z db 5432 && echo "SUCCESS" || echo "FAILED"; sleep 300'
    depends_on:
      db:
        condition: service_healthy
```

Run:

bash

```bash
docker compose down
docker compose up -d
docker compose logs api
# Now shows SUCCESS consistently
```

Check health status:

bash

```bash
docker compose ps
# db should show "healthy" in the status column
```

### Step 3: Init Container Pattern

Add a migration step:

yaml

```yaml
services:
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
      retries: 10

  migrate:
    image: alpine
    command: sh -c 'echo "Running migrations..."; sleep 3; echo "Migrations complete"'
    depends_on:
      db:
        condition: service_healthy

  api:
    image: alpine
    command: sh -c 'echo "API starting..."; sleep 300'
    depends_on:
      migrate:
        condition: service_completed_successfully
```

Run and verify order:

bash

```bash
docker compose down
docker compose up -d
docker compose logs -f
# Order: db healthy → migrate runs → api starts
```

### Step 4: Restart Policy

yaml

```yaml
services:
  flaky:
    image: alpine
    command: sh -c 'echo "Attempt $$i"; sleep 2; exit 1'
    restart: unless-stopped
    deploy:
      restart_policy:
        condition: on-failure
        delay: 5s
        max_attempts: 3
```

Run:

bash

```bash
docker compose up -d
docker compose ps
# Watch it restart a few times then give up
```

### Cleanup

bash

```bash
docker compose down
cd ~ && rm -rf ~/compose-health-lab
```

---

## 8.6.5 Troubleshooting Scenario

**Scenario:** Your API container crashes on startup with `connection refused` to Postgres, even though you have `depends_on`. It works on the second `docker compose up`.

**Debug walkthrough:**

1. **Check if you're using `condition: service_healthy`**
    
    yaml
    
    ```yaml
    depends_on:
      - db   # ← This is NOT enough
    ```
    
    This only waits for the container to exist, not for Postgres to listen.
    
2. **Add a health check to `db`**
    
    yaml
    
    ```yaml
    db:
      healthcheck:
        test: ["CMD-SHELL", "pg_isready -U myuser"]
    ```
    
3. **Update `depends_on`**
    
    yaml
    
    ```yaml
    api:
      depends_on:
        db:
          condition: service_healthy
    ```
    
4. **Verify**
    
    bash
    
    ```bash
    docker compose ps
    # db should show (healthy) before api starts
    ```
    

---

## 8.6.6 Interview Questions

### 🟢 Junior

- **Q:** What does `depends_on` do in Compose?
    
    - **A:** Controls the order in which services are started.
        
- **Q:** Does `depends_on` wait for a service to be "ready"?
    
    - **A:** No — by default it only waits for the container to be running, not for the application inside to be ready.
        

### 🟡 Mid-Level

- **Q:** How do you make a service wait until its dependency is actually healthy?
    - **A:** Add a `healthcheck` to the dependency, then use `depends_on: { condition: service_healthy }`.
        
- **Q:** What is `service_completed_successfully` used for?
    - **A:** For one-off initialization jobs (like database migrations) that must finish before the main application starts.
        

### 🔴 Senior

- **Q:** Why shouldn't production systems rely solely on `depends_on` for service coordination?
    - **A:** 
	    - `depends_on` is single-host, single-startup only. 
	    - It doesn't handle:
		    - runtime failures, 
		    - retries, 
		    - or distributed systems. 
		- Production should use application-level retry logic with exponential backoff, circuit breakers, and an orchestrator that handles health checks across the cluster.
        
- **Q:** What's the difference between a Docker health check and a restart policy?
    - **A:** A health check determines if a container is healthy/ready. 
      A restart policy determines what to do when a container exits.
       They are independent — an unhealthy container is not automatically restarted unless something else triggers it.
        

---

## 8.6.7 Flashcards

Table

|Q|A|
|:--|:--|
|What key controls startup order in Compose?|`depends_on`|
|Does `depends_on` wait for the app to be ready?|No — only for the container to be running|
|What condition waits for a health check to pass?|`condition: service_healthy`|
|What condition waits for a one-off job to finish?|`condition: service_completed_successfully`|
|What key defines a health check?|`healthcheck:`|
|What are the health check sub-keys?|`test`, `interval`, `timeout`, `retries`, `start_period`|
|What restart policy restarts unless manually stopped?|`unless-stopped`|
|Do health check failures trigger restarts?|No — not by themselves|

---

## 8.6.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|`depends_on`|Development convenience only|
|`condition: service_healthy`|Better startup sequencing|
|`healthcheck`|Maps to K8s readiness/liveness probes|
|`service_completed_successfully`|Init container pattern|
|Restart policies|Self-healing on single host|
|Application retries|The only truly reliable approach|

---

## 8.6.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|`depends_on`|`initContainers`|
|`condition: service_healthy`|`readinessProbe`|
|`healthcheck`|`livenessProbe` + `readinessProbe`|
|`restart`|`restartPolicy` in pod spec|
|`service_completed_successfully`|`initContainers` with sequential completion|
|Startup ordering|Pod startup probes + init containers|

---

## 8.6.10 Lesson Complete

**What the book wants you to know:**

- `depends_on` is for startup order, not readiness
    
- Use health checks + `condition: service_healthy` to prevent race conditions
    
- `service_completed_successfully` handles one-off init jobs
    
- Restart policies keep containers alive but don't replace health checks
    
- Application-level retry logic is the real production solution
    

---

---

# 📘 Chapter 8 — Lesson 8.7: Production Patterns

_Following the book's actual coverage._

---

## 8.7.1 Three-Level Summary

### ⏱️ 30 Seconds

> Docker Compose is for **development and single-node deployments**, not production clustering. However, you can use 
> 	- **multiple Compose files** (`compose.yaml` + `compose.prod.yaml`) to separate environments, 
> 	- **profiles** to toggle optional services, 
> 	- and **overrides** to change behavior without duplicating config. 
> The book's bottom line: master Compose for dev, but migrate to Swarm or Kubernetes for real production.

### ⏱️ 5 Minutes

> - The Compose specification supports merging multiple YAML files, allowing you to maintain a base `compose.yaml` for development and override it with `compose.prod.yaml` for production-specific changes (replicas, resource limits, different environment variables). 
> - **Profiles** (introduced in Compose v1.28+) let you define optional services — like debug tools or one-off jobs — that only start when explicitly requested (`--profile debug`). 
> - The book also covers **`extends`** for sharing service definitions across files. 
> - Despite these features ==على الرغم من هذه الميزات==, the authors emphasize Compose's hard limits: 
> 	- single-host only, 
> 	- no built-in rolling updates, 
> 	- no auto-scaling, 
> 	- and no self-healing across nodes. 
> - For production, treat Compose as a development artifact that feeds into a real orchestrator.

### ⏱️ 30 Minutes (Full Breakdown)

#### What Problem It Solves

Your `compose.yaml` works great on your laptop, but production needs:

- Different environment variables
- No bind mounts (development code syncing)
- Resource limits
- No build contexts (pre-built registry images)
- Maybe fewer services (no local mail catcher or debug tools)
    
You don't want to copy-paste the entire file. You want to **layer** changes.

#### Multiple Compose Files (Overrides)

**Base file — `compose.yaml`:**

yaml

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./html:/usr/share/nginx/html:ro

  api:
    build: ./api
    ports:
      - "8000:8000"
    environment:
      DEBUG: "true"
      LOG_LEVEL: debug

  db:
    image: postgres:15-alpine
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
```

**Production override — `compose.prod.yaml`:**

yaml

```yaml
services:
  web:
    volumes: []  # Remove bind mount
    restart: unless-stopped

  api:
    image: registry.example.com/myapp:1.2.3
    build: !reset null  # Remove build context
    environment:
      DEBUG: "false"
      LOG_LEVEL: warn
    deploy:
      resources:
        limits:
          cpus: '1.0'
          memory: 512M

  db:
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD}  # From CI/CD secret
    restart: unless-stopped

volumes:
  pgdata:
    driver: local
```

**How to run:**

bash

```bash
# Development
docker compose up -d

# Production
docker compose -f compose.yaml -f compose.prod.yaml up -d
```

**Merge rules:**

- Later files override earlier files
- Lists are **replaced**, not merged (unless you use YAML anchors or `!reset`)
- You can remove keys by setting them to `null` or using `!reset` (Compose v2+)
    

#### Profiles

Profiles let you mark services as optional:

yaml

```yaml
services:
  backend:
    image: myapp
    profiles:
      - backend
      - full

  frontend:
    image: nginx
    profiles:
      - frontend
      - full

  mailcatcher:
    image: mailhog/mailhog
    profiles:
      - debug

  db:
    image: postgres:15
    # No profile = always started
```

**Usage:**

bash

```bash
# Start only default services (db only)
docker compose up -d

# Start backend + db
docker compose --profile backend up -d

# Start everything
docker compose --profile full up -d

# Start with debug tools
docker compose --profile debug up -d
```

**Use cases:**

- Debug sidecars (mailcatcher, adminer, portainer)
- One-off jobs (migrations, backups, seeders)
- Optional frontend/backend splits in monorepos
    

#### `extends` (Sharing Config)

If multiple projects share a common service pattern:

**`common.yaml`:**

yaml

```yaml
services:
  base-api:
    image: myapp
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
```

**`compose.yaml`:**

yaml

```yaml
services:
  api:
    extends:
      file: common.yaml
      service: base-api
    ports:
      - "8000:8000"
```

This reduces duplication across microservices.

---

## 8.7.2 Analogy Engine

> **Multiple Compose files are like a restaurant's base menu plus seasonal specials.**
> 
> The base menu (compose.yaml) has burgers, fries, and drinks. The summer menu (compose.prod.yaml) replaces the hot chocolate with iced tea and adds a patio seating fee. You don't print a whole new menu — you just overlay the changes. The customer still gets burgers and fries, but the drinks and pricing are adjusted for the season.

> **Profiles are like a car's trim levels.**
> 
> The base model (no profile) has an engine and wheels. The sport trim (`--profile sport`) adds a spoiler and bigger wheels. The luxury trim (`--profile luxury`) adds leather seats and a sunroof. You don't buy three cars — you buy one chassis and activate the features you want.

---

## 8.7.3 Three-Level Explanation

### 🟢 Beginner

Use `docker compose -f compose.yaml -f compose.prod.yaml up` to layer production changes on top of your base file. Use profiles to add optional services like debug tools without changing your main file.

### 🟡 Intermediate

Understand merge behavior: 
	- later files override earlier ones. 
	- Lists are replaced, not appended. 
	- Use `!reset` or `null` to remove development-only keys (like `build:` or bind mounts) in production. 
	- Profiles are powerful for monorepos where different teams need different subsets of services. 
However, remember that even with overrides, Compose is still single-host.

### 🔴 Production

- The book is explicit: **Do not run Compose in production expecting Kubernetes features.** Use Compose as a **contract** between dev and ops — the `compose.yaml` defines what the app needs, and the production platform (K8s, ECS, etc.) fulfills that contract. 
- Tools like `kompose` convert Compose to Kubernetes YAML. 
- Docker Swarm can natively deploy a Compose stack with `docker stack deploy`, but even Swarm is being deprecated in favor of Kubernetes. 
- Your production pattern should be: 
	- dev runs `docker compose up`, 
	- CI builds and tests with Compose, 
	- production runs `kubectl apply`.


هذه الفقرة تتحدث عن **الدور الحقيقي لـ Docker Compose**، وهي من أهم الأفكار التي يجب أن يفهمها أي DevOps Engineer.

---

#### الفكرة الأساسية

الكتاب يقول:

> **لا تستخدم Docker Compose في الإنتاج (Production) وأنت تتوقع منه إمكانيات Kubernetes.**

أي أن Compose ليس بديلًا لـ Kubernetes.

---

#### لماذا؟

Docker Compose صُمم أساسًا لـ:

- التطوير (Development)
- الاختبارات (Testing)
- تشغيل التطبيق محليًا

وليس لإدارة مئات الحاويات على عشرات أو مئات الخوادم.

---

#### ماذا ينقص Compose مقارنة بـ Kubernetes؟

مثلاً:

Compose يستطيع تشغيل:

```
API
Database
Redis
```

لكن لا يستطيع إدارة أمور مثل:

- Auto Scaling
- Self Healing
- Rolling Updates
- Load Balancing بين عدة Nodes
- توزيع الحاويات على عدة Servers
- Service Discovery على مستوى Cluster
- High Availability

كل هذه وظائف Kubernetes.

---

#### إذًا ما وظيفة Compose؟

الكتاب يقول:

> استخدم Compose كـ **Contract** بين المطور (Developer) وفريق التشغيل (Ops).

أي أن ملف:

```
compose.yaml
```

لا يمثل **كيفية تشغيل التطبيق في الإنتاج**،

بل يمثل:

> **ما الذي يحتاجه التطبيق لكي يعمل؟**

---

##### مثال

لديك:

```
services:
  api:
    image: my-api
    ports:
      - "8080:8080"

  db:
    image: postgres
    volumes:
      - db_data:/var/lib/postgresql/data
```

هذا الملف يقول:

التطبيق يحتاج إلى:

- API
- PostgreSQL
- Volume
- المنفذ 8080

ولا يهم من سيحقق هذه المتطلبات.

---

#### من يحقق هذا الـ Contract؟

في بيئة التطوير:

```
Developer

↓

docker compose up
```

Compose هو الذي ينشئ:

```
API

DB

Network

Volumes
```

---

أما في الإنتاج:

قد يكون لديك Kubernetes.

حينها لا تستخدم Compose لتشغيل التطبيق.

بل تترجم نفس الفكرة إلى Kubernetes.

فيصبح Kubernetes هو الذي يوفر:

- الـ Pods
- الـ Services
- الـ Volumes
- الـ Secrets

---

#### لماذا سماه Contract؟

لأنه يشبه العقد بين طرفين.

المطور يقول:

> تطبيقي يحتاج:

- PostgreSQL
- Redis
- منفذ 8080
- Volume

وفريق الـ Ops يقول:

> حسنًا...

سأوفرها على Kubernetes.

---

#### kompose

يوجد برنامج اسمه:

```
kompose
```

وظيفته:

تحويل:

```
compose.yaml
```

إلى

```
deployment.yaml

service.yaml

persistent-volume.yaml
```

الخاصة بـ Kubernetes.

أي:

```
compose.yaml

↓

kompose

↓

Kubernetes YAML
```

هل هو مثالي؟

لا.

هو نقطة بداية فقط.

بعدها غالبًا تحتاج إلى تعديل الملفات يدويًا.

---

#### Docker Swarm

كان Docker يمتلك Orchestrator اسمه:

```
Docker Swarm
```

وكان بإمكانك تشغيل Compose عليه مباشرة:

```
docker stack deploy
```

بدل:

```
docker compose up
```

أي أن نفس ملف Compose تقريبًا يمكن تشغيله على Cluster.

لكن...

اليوم معظم الشركات اتجهت إلى:

```
Kubernetes
```

ولهذا أصبح Swarm قليل الاستخدام مقارنةً به، ولم يعد الخيار السائد للمشاريع الجديدة.

---

#### النمط الصحيح للإنتاج

الكتاب يقترح هذا التسلسل:

##### أثناء التطوير

المطور يشغل المشروع:

```
docker compose up
```

ويختبر التطبيق.

---

##### أثناء CI

GitHub Actions مثلًا:

```
Checkout

↓

docker compose build

↓

docker compose up

↓

Run Tests

↓

docker compose down
```

أي أن الـ CI يستخدم Compose أيضًا.

---

##### عند النشر

لا يستخدم:

```
docker compose up
```

بل يستخدم Kubernetes.

مثلاً:

```
kubectl apply -f deployment.yaml
```

أو:

```
helm upgrade
```

---

#### لماذا هذه الطريقة ممتازة؟

لأن المطور والـ CI يعملان بنفس البيئة تقريبًا.

```
Developer

↓

Compose
```

```
CI

↓

Compose
```

ثم يأتي Kubernetes ويشغل نفس التطبيق لكن بطريقة مناسبة للإنتاج.

---

#### الشكل الكامل

```
Developer

        │
        ▼

docker compose up

        │

Develop & Test

        │
        ▼

Git Push

        │
        ▼

GitHub Actions

        │
        ▼

docker compose build

docker compose up

Run Tests

        │
        ▼

Build Image

        │
        ▼

Push Image Registry

        │
        ▼

Kubernetes

kubectl apply

        │
        ▼

Pods

Services

Ingress

Volumes

Secrets
```

---

##### الخلاصة

لا تنظر إلى **Docker Compose** على أنه منصة إنتاج (Production Platform)، بل انظر إليه على أنه **وصفٌ لاحتياجات التطبيق** (Application Specification).

في المشاريع الحديثة يكون النمط المعتاد هو:

- **التطوير المحلي:** `docker compose up`
- **الاختبارات في CI:** `docker compose up` ثم تشغيل الاختبارات
- **الإنتاج:** نشر الصور المبنية إلى Kubernetes (أو منصة مشابهة مثل Amazon ECS) التي تتولى تحقيق نفس متطلبات التطبيق مع ميزات الإنتاج مثل التوسع، والتعافي الذاتي، والتحديثات التدريجية.
---

## 8.7.4 Hands-On Lab: Production Patterns

_Estimated time: 30–40 minutes_

### Step 1: Base + Override

bash

```bash
mkdir ~/compose-prod-lab && cd ~/compose-prod-lab
```

**`compose.yaml`:**

yaml

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./html:/usr/share/nginx/html:ro

  api:
    build: ./api
    ports:
      - "8000:8000"
    environment:
      DEBUG: "true"

  db:
    image: redis:alpine
```

**`compose.prod.yaml`:**

yaml

```yaml
services:
  web:
    volumes: !reset null  # Remove dev bind mount
    restart: unless-stopped

  api:
    image: myapp:1.0.0
    build: !reset null
    environment:
      DEBUG: "false"
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 256M

  db:
    restart: unless-stopped
```

**`html/index.html`:**

HTML

```html
<h1>Hello</h1>
```

Create a fake `api` Dockerfile if you want to test build:

bash

```bash
mkdir api && echo -e "FROM alpine\nCMD sleep 300" > api/Dockerfile
```

Run dev:

bash

```bash
docker compose up -d
docker compose ps
```

Run production merge:

bash

```bash
docker compose -f compose.yaml -f compose.prod.yaml config
# Inspect the merged output — no build, no bind mount, DEBUG=false
```

### Step 2: Profiles

Update `compose.yaml`:

yaml

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"

  db:
    image: redis:alpine

  adminer:
    image: adminer
    ports:
      - "8081:8080"
    profiles:
      - debug

  backup:
    image: alpine
    command: sh -c 'echo "Backing up..."; sleep 5'
    profiles:
      - maintenance
```

Run without profiles:

bash

```bash
docker compose up -d
docker compose ps
# Only web and db start
```

Run with debug:

bash

```bash
docker compose --profile debug up -d
docker compose ps
# web, db, and adminer are running
```

Run maintenance job:

bash

```bash
docker compose --profile maintenance up backup
# Runs backup then exits
```

### Step 3: Extends

**`common.yaml`:**

yaml

```yaml
services:
  base-app:
    image: alpine
    restart: unless-stopped
```

**`compose.yaml`:**

yaml

```yaml
services:
  app:
    extends:
      file: common.yaml
      service: base-app
    command: sh -c 'echo "Running app"; sleep 300'
```

Run:

bash

```bash
docker compose up -d
docker compose ps
# app has restart policy from common.yaml
```

### Cleanup

bash

```bash
docker compose down
cd ~ && rm -rf ~/compose-prod-lab
```

---

## 8.7.5 Troubleshooting Scenario

**Scenario:** You run `docker compose -f compose.yaml -f compose.prod.yaml up` but the bind mount from dev is still active. The override didn't work.

**Debug walkthrough:**

1. **Check your override syntax**
    
    yaml
    
    ```yaml
    # Wrong — this tries to set volumes to null literally
    volumes: null
    
    # Correct — removes the key entirely
    volumes: !reset null
    ```
    
2. **Verify with config**
    
    bash
    
    ```bash
    docker compose -f compose.yaml -f compose.prod.yaml config
    ```
    
    Look for the merged output. If the bind mount is still there, the override isn't matching.
    
3. **Check Compose version** `!reset` requires Compose v2. If you're on v1, use:
    
    yaml
    
    ```yaml
    volumes: []
    ```
    
    This replaces the list with an empty one.
    

---

## 8.7.6 Interview Questions

### 🟢 Junior

- **Q:** How do you use different configs for dev and production in Compose?
    
    - **A:** Use multiple files: `docker compose -f compose.yaml -f compose.prod.yaml up -d`
        
- **Q:** What are profiles in Compose?
    
    - **A:** They let you define optional services that only start when you pass `--profile <name>`.
        

### 🟡 Mid-Level

- **Q:** What happens when two Compose files define the same service key?
    - **A:** The later file overrides the earlier file. Lists are replaced, not merged.
        
- **Q:** How would you remove a `build:` key in production using an override file?
    - **A:** Set `build: !reset null` in the override file (Compose v2), or `build: null`.
        

### 🔴 Senior

- **Q:** The book says Compose is not for production. What is the recommended path from Compose to production orchestration?
    
    - **A:** Treat Compose as the development contract. Use tools like `kompose` to convert to Kubernetes manifests, or rewrite the deployment as Helm charts/Kustomize. For simpler needs, Docker Swarm can deploy Compose files with `docker stack deploy`, but Kubernetes is the industry standard. The key is: same containers, different orchestrator.
        

---

## 8.7.7 Flashcards

Table

|Q|A|
|:--|:--|
|What command merges multiple Compose files?|`docker compose -f file1 -f file2 up`|
|What key enables optional services?|`profiles:`|
|How do you start services with a specific profile?|`docker compose --profile <name> up`|
|What does `!reset null` do?|Removes a key from the merged config|
|What is `extends` used for?|Sharing service definitions across files|
|Can Compose auto-scale across servers?|No|
|Can Compose do rolling updates?|No|
|What is the production migration path from Compose?|Kubernetes or managed container services|

---

## 8.7.8 Production Readiness Mapping

Table

|Concept|Production Relevance|
|:--|:--|
|Multiple compose files|Environment-specific configuration layering|
|`!reset` / `null`|Removing dev-only keys in production|
|Profiles|Optional services for debug, jobs, or partial stacks|
|`extends`|DRY service definitions in large projects|
|`docker compose` in prod|Discouraged — use K8s, ECS, or Swarm instead|
|`kompose`|Automated migration path to Kubernetes|

---

## 8.7.9 Kubernetes Bridge

Table

|Docker Compose|Kubernetes|
|:--|:--|
|Multiple compose files|Kustomize bases + overlays, or Helm values files|
|`profiles`|Helm conditionals or Kustomize components|
|`extends`|Kustomize bases or Helm library charts|
|`deploy.resources`|Pod resource requests/limits|
|`restart`|Pod restart policies|
|`!reset`|Kustomize patches or Helm `null` values|

---

## 8.7.10 Chapter 8 Complete

**All 7 lessons covered:**

Table

|Lesson|Topic|Key Takeaway|
|:--|:--|:--|
|8.1|Getting Started|`compose.yaml` replaces multiple `docker run` commands|
|8.2|Networking|Custom networks segment traffic; service names are DNS|
|8.3|Storage|Named volumes persist; bind mounts are dev-only|
|8.4|Environment & Config|`.env` files for local; secrets as file mounts|
|8.5|Build Integration|`build:` for dev/CI; `image:` for production|
|8.6|Dependency & Health|`depends_on` orders startup; health checks ensure readiness|
|8.7|Production Patterns|Compose is for dev; use K8s/Swarm for production|

**What the book wants you to know:**

- Compose is the bridge from single containers to multi-service applications
    
- It excels at development consistency and local testing
    
- It is intentionally limited to single-host deployment
    
- Your Compose file is a contract — the services, networks, and volumes it defines are portable to any orchestrator
    

---