# 🐳 Docker Swarm: Complete Guide

---

## 1️⃣ What is Docker Swarm?

**Docker Swarm** is Docker's native **container orchestration** and **clustering** tool. It turns a pool of Docker hosts into a single virtual Docker host.

Table

|Feature|Description|
|:--|:--|
|**Built-in**|Comes with Docker — no extra install needed|
|**Declarative**|You describe _what_ you want; Swarm figures out _how_|
|**Self-healing**|If a container dies, Swarm recreates it|
|**Load balancing**|Built-in routing mesh distributes traffic|
|**Rolling updates**|Zero-downtime deployments out of the box|
|**Scaling**|Scale services up/down with one command|

> **Swarm Mode** = A Docker engine running as part of a cluster (manager or worker).

---

## 2️⃣ Architecture

### The Cluster

plain

```plain
┌─────────────────────────────────────────────────────────────┐
│                        SWARM CLUSTER                         │
│  ┌──────────────┐         ┌──────────────┐                 │
│  │   MANAGER    │◄───────►│   MANAGER    │  Raft Consensus │
│  │  (Leader)    │  Raft   │  (Replica)   │  (Odd number)   │
│  └──────┬───────┘         └──────┬───────┘                 │
│         │   Gossip Network        │                         │
│         ▼                        ▼                         │
│  ┌──────────────┐         ┌──────────────┐                 │
│  │    WORKER    │         │    WORKER    │                 │
│  │  (Run tasks) │         │  (Run tasks) │                 │
│  └──────────────┘         └──────────────┘                 │
└─────────────────────────────────────────────────────────────┘
```

### Managers vs Workers

Table

|Role|Responsibility|Count Rule|
|:--|:--|:--|
|**Manager**|Schedules tasks, maintains cluster state, handles API|Minimum 1, recommended 3 or 5 (for HA)|
|**Worker**|Runs containers (tasks)|Can be 0+ (but usually 2+)|
|**Manager + Worker**|Can do both|Common in small clusters|

> **Raft Consensus:** Managers use the Raft algorithm to agree on cluster state. You need an **odd number** of managers (1, 3, 5, 7) to avoid split-brain scenarios.

---

## 3️⃣ Core Concepts

Table

|Concept|Definition|Analogy|
|:--|:--|:--|
|**Stack**|A group of related services deployed together|A "project" or "app"|
|**Service**|A definition of a container to run (image, replicas, config)|A "job description"|
|**Task**|A single running container instance|An "employee doing the job"|
|**Node**|A Docker host in the cluster|A "computer"|
|**Secret**|Encrypted sensitive data|A "password vault"|
|**Config**|Non-sensitive configuration files|A "settings file"|
|**Network**|Overlay network for multi-host communication|A "virtual LAN"|
|**Ingress**|Built-in load balancing mesh|A "traffic router"|

### Service Types

Table

|Type|Use Case|Example|
|:--|:--|:--|
|**Replicated**|Run X copies of a container|Flask API with 3 replicas|
|**Global**|Run exactly 1 copy on **every** node|Monitoring agent, log collector|

---

## 4️⃣ Key Swarm Features Explained

### 🔀 Ingress Load Balancing (Routing Mesh)

When you publish a port in Swarm mode, it creates a **routing mesh**:

plain

```plain
User hits: http://ANY_NODE_IP:80
                    │
                    ▼
        ┌─────────────────────┐
        │   Swarm Ingress     │  ← Every node listens on port 80
        │   (IPVS / iptables) │
        └─────────────────────┘
                    │
        ┌─────────┴─────────┐
        ▼                   ▼
   [Nginx-1]           [Nginx-2]   ← Routes to healthy replicas
   on Worker-1         on Worker-2
```

**Key point:** You can access the service from **any node in the cluster**, even if that node isn't running the container.

### 🌐 Overlay Networks

- Enable containers on **different hosts** to communicate
    
- Encrypted option available (`--opt encrypted`)
    
- Each service gets a **virtual IP (VIP)** that load-balances across tasks
    

### 🔐 Secrets

bash

```bash
# Create a secret
echo "my_password" | docker secret create db_password -

# Used in compose.swarm.yaml as:
secrets:
  - db_password   # Mounted at /run/secrets/db_password
```

Table

|Property|Detail|
|:--|:--|
|Encrypted|Yes, at rest and in transit|
|Mount location|`/run/secrets/secret_name`|
|Read-only|Yes, inside container|
|Updateable|No — must create new secret and redeploy|

### 📦 Configs

Same as secrets but for **non-sensitive** data (config files, JSON, etc.).

---

## 5️⃣ Complete Command Reference

### 🚀 Cluster Lifecycle

bash

```bash
# Initialize a new swarm (first manager)
docker swarm init --advertise-addr <MANAGER_IP>

# Output gives you a join token for workers

# Join as a worker (run on worker node)
docker swarm join --token <TOKEN> <MANAGER_IP>:2377

# Join as a manager
docker swarm join --token <MANAGER_TOKEN> <MANAGER_IP>:2377

# Leave the swarm (worker)
docker swarm leave

# Leave the swarm (manager — forces if last manager)
docker swarm leave --force

# Get join tokens
docker swarm join-token worker
docker swarm join-token manager

# Inspect swarm
docker swarm inspect
```

### 🖥️ Node Management

bash

```bash
# List all nodes
docker node ls

# Inspect a node
docker node inspect <NODE_ID>

# Promote worker to manager
docker node promote <NODE_NAME>

# Demote manager to worker
docker node demote <NODE_NAME>

# Drain node (move tasks away, for maintenance)
docker node update --availability drain <NODE_NAME>

# Active node (accept new tasks)
docker node update --availability active <NODE_NAME>

# Pause node (don't accept new tasks, keep running ones)
docker node update --availability pause <NODE_NAME>

# Add label to node (for placement constraints)
docker node update --label-add zone=frontend <NODE_NAME>
docker node update --label-add zone=backend <NODE_NAME>

# Remove label
docker node update --label-rm zone <NODE_NAME>

# Remove node from cluster
docker node rm <NODE_ID>
```

### 📋 Service Management

bash

```bash
# Create a service
docker service create --name myapp --replicas 3 -p 80:80 nginx

# List services
docker service ls

# Inspect service
docker service inspect <SERVICE_NAME>

# View tasks (containers) of a service
docker service ps <SERVICE_NAME>

# Scale a service
docker service scale myapp=5

# Update a service (rolling update)
docker service update --image nginx:1.25 myapp

# Add environment variable
docker service update --env-add KEY=VALUE myapp

# Remove environment variable
docker service update --env-rm KEY myapp

# Update placement constraint
docker service update --constraint-add 'node.role==worker' myapp

# Rollback to previous version
docker service update --rollback myapp

# View logs
docker service logs <SERVICE_NAME>
docker service logs -f <SERVICE_NAME>   # Follow

# Remove service
docker service rm <SERVICE_NAME>
```

### 📦 Stack Management (Compose in Swarm)

bash

```bash
# Deploy a stack
docker stack deploy -c compose.yaml -c compose.swarm.yaml mystack

# List stacks
docker stack ls

# List services in a stack
docker stack ps mystack

# List all services in a stack
docker stack services mystack

# View logs for entire stack
docker stack logs mystack

# Remove a stack
docker stack rm mystack

# Verify merged config without deploying
docker compose -f compose.yaml -f compose.swarm.yaml config
```

### 🔐 Secret & Config Management

bash

```bash
# === SECRETS ===
# Create from stdin
echo "password123" | docker secret create db_password -

# Create from file
docker secret create db_password ./password.txt

# List secrets
docker secret ls

# Inspect secret
docker secret inspect db_password

# Remove secret
docker secret rm db_password

# === CONFIGS ===
# Create from file
docker config create nginx_conf ./nginx.conf

# List configs
docker config ls

# Inspect config
docker config inspect nginx_conf

# Remove config
docker config rm nginx_conf
```

### 🌐 Network Management

bash

```bash
# Create overlay network
docker network create --driver overlay my_overlay

# Create encrypted overlay
docker network create --driver overlay --opt encrypted my_secure_overlay

# List networks
docker network ls

# Inspect network
docker network inspect my_overlay

# Remove network
docker network rm my_overlay

# Prune unused networks
docker network prune
```

---

## 6️⃣ Your `compose.swarm.yaml` — Full Breakdown

Here's how every section in your file maps to Swarm concepts:

### Services

#### **PostgreSQL (Stateful)**

yaml

```yaml
postgres:
  image: postgres:16-alpine
  # container_name: REMOVED — Swarm manages naming
  environment:
    POSTGRES_USER_FILE: /run/secrets/postgres_user   # ← Swarm secret
    POSTGRES_PASSWORD_FILE: /run/secrets/postgres_password
  deploy:
    mode: replicated
    replicas: 1                    # Stateful = single instance
    placement:
      constraints:
        - node.role == manager     # Pin to manager for stability
    resources:
      limits: { memory: 512M, cpus: '0.5' }
      reservations: { memory: 256M, cpus: '0.25' }
    restart_policy:
      condition: any               # Restart on any failure
      delay: 10s
      max_attempts: 3
      window: 120s
    update_config:
      parallelism: 1               # Update 1 at a time
      delay: 30s
      order: stop-first            # Stop old, start new
  secrets:
    - postgres_user
    - postgres_password
```

#### **Redis (Cache)**

yaml

```yaml
redis:
  image: redis:7-alpine
  command: redis-server --appendonly yes --maxmemory 256mb ...
  deploy:
    replicas: 1
    placement:
      constraints:
        - node.role == manager     # Co-locate with DB
```

#### **Flask (Stateless, Scalable)**

yaml

```yaml
flask:
  deploy:
    mode: replicated
    replicas: 3                    # Scale horizontally
    placement:
      constraints:
        - node.role == worker      # Run on workers only
    update_config:
      parallelism: 1
      delay: 30s
      order: stop-first
      failure_action: rollback     # Auto-rollback on failure
    rollback_config:
      parallelism: 1
      delay: 30s
      order: stop-first
  ports: []                        # No direct exposure
  secrets:
    - postgres_user
    - postgres_password
```

#### **Nginx (Edge Gateway)**

yaml

```yaml
nginx:
  ports:
    - target: 8080
      published: 80
      protocol: tcp
      mode: ingress               # ← Swarm routing mesh
    - target: 8443
      published: 443
      protocol: tcp
      mode: ingress
  deploy:
    replicas: 2
    placement:
      constraints:
        - node.role == worker
    update_config:
      order: start-first          # Zero downtime for edge
```

### Top-Level Sections

#### **Secrets**

yaml

```yaml
secrets:
  postgres_user:
    external: true                # Already created via CLI
    external_name: postgres_user  # Name in Swarm
```

> Secrets must be created **before** deployment:
> 
> bash
> 
> ```bash
> echo "postgres" | docker secret create postgres_user -
> ```

#### **Volumes**

yaml

```yaml
volumes:
  postgres_data:
    driver: local                 # Use shared storage in production!
    labels:
      backup: true
      backup.schedule: daily
```

#### **Networks**

yaml

```yaml
networks:
  frontend:
    driver: overlay               # Multi-host network
    attachable: true              # Allow manual container attachment
    name: portal_frontend_prod
  backend:
    driver: overlay
    internal: true                # No external access
    attachable: false
    name: portal_backend_prod
```

---

## 7️⃣ Deploy Config Options Reference

Here's every option under `deploy:` in compose files for Swarm:

Table

|Option|Description|Example|
|:--|:--|:--|
|`mode`|`replicated` or `global`|`mode: replicated`|
|`replicas`|Number of instances|`replicas: 3`|
|`resources.limits`|Hard resource cap|`memory: 512M, cpus: '0.5'`|
|`resources.reservations`|Guaranteed resources|`memory: 256M, cpus: '0.25'`|
|`placement.constraints`|Rules for node selection|`node.role == worker`|
|`placement.preferences`|Spread across labels|`spread: node.availability.zone`|
|`restart_policy.condition`|When to restart|`any`, `on-failure`, `none`|
|`restart_policy.delay`|Wait before restart|`delay: 10s`|
|`restart_policy.max_attempts`|Max restart tries|`max_attempts: 3`|
|`restart_policy.window`|Time to decide if restart worked|`window: 120s`|
|`update_config.parallelism`|Tasks updated simultaneously|`parallelism: 1`|
|`update_config.delay`|Wait between updates|`delay: 30s`|
|`update_config.order`|`stop-first` or `start-first`|`order: stop-first`|
|`update_config.failure_action`|`pause`, `rollback`, `continue`|`failure_action: rollback`|
|`update_config.monitor`|Time to monitor after update|`monitor: 60s`|
|`rollback_config`|Same as update_config|For automatic rollbacks|
|`labels`|Metadata on service|`labels: [env=prod]`|

---

## 8️⃣ Complete Workflow Example

### Step 1: Set Up Cluster

bash

```bash
# On Manager-1
docker swarm init --advertise-addr 192.168.1.10

# Output: Copy the join token

# On Worker-1
docker swarm join --token SWMTKN-1-xxx 192.168.1.10:2377

# On Worker-2
docker swarm join --token SWMTKN-1-xxx 192.168.1.10:2377

# Verify
docker node ls
```

### Step 2: Create Secrets

bash

```bash
echo "postgres" | docker secret create postgres_user -
echo "super_secret_password" | docker secret create postgres_password -
```

### Step 3: Deploy Stack

bash

```bash
docker stack deploy -c compose.yaml -c compose.swarm.yaml portal
```

### Step 4: Verify

bash

```bash
docker stack ls
docker stack ps portal
docker service ls
docker service logs portal_flask
```

### Step 5: Scale

bash

```bash
docker service scale portal_flask=5
```

### Step 6: Update

bash

```bash
# Update image
docker service update --image myapp:2.0 portal_flask

# Or update compose and redeploy
docker stack deploy -c compose.yaml -c compose.swarm.yaml portal
```

### Step 7: Rollback (if needed)

bash

```bash
docker service update --rollback portal_flask
```

### Step 8: Remove Stack

bash

```bash
docker stack rm portal
```

---

## 9️⃣ Swarm vs Kubernetes

Table

|Feature|Docker Swarm|Kubernetes|
|:--|:--|:--|
|**Complexity**|Simple, built-in|Complex, steep learning curve|
|**Setup**|One command|Multiple components|
|**YAML**|Docker Compose format|Custom Kubernetes manifests|
|**Scaling**|Simple command|More powerful but complex|
|**Auto-scaling**|No built-in HPA|Built-in horizontal pod autoscaler|
|**Storage**|Basic volume support|Rich storage ecosystem|
|**Ecosystem**|Smaller|Huge ecosystem, cloud-native standard|
|**Best for**|Small-medium teams, simple apps|Large, complex, enterprise apps|

---

## 🔟 Best Practices

1. **Use odd number of managers** (1, 3, 5) for Raft consensus
    
2. **Don't run workloads on managers** (use `node.role == worker` constraints)
    
3. **Use secrets for sensitive data**, never env vars for passwords
    
4. **Set resource limits** on every service to prevent starvation
    
5. **Use healthchecks** so Swarm knows when to restart/recreate
    
6. **Use `failure_action: rollback`** for safer deployments
    
7. **Use overlay networks** with `internal: true` for backend isolation
    
8. **Label nodes** for fine-grained placement (e.g., `gpu=true`, `ssd=true`)
    
9. **Monitor your cluster** with `docker node ls` and `docker service ps`
    
10. **Use shared storage** (NFS, Ceph, etc.) for volumes in multi-node setups
    

---

Docker Swarm is a powerful, simple orchestrator perfect for teams that want container clustering without the complexity of Kubernetes. Your `compose.swarm.yaml` follows all the best practices: secrets, resource limits, placement constraints, overlay networks, and rolling updates.