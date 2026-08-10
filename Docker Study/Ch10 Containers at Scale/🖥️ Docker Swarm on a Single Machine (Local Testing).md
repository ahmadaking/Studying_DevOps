# 🖥️ Docker Swarm on a Single Machine (Local Testing)

You can absolutely run a full Swarm cluster on **one machine** — the single node becomes both **Manager** and **Worker**. Perfect for testing your `compose.swarm.yaml` before production.

---

## 1️⃣ Initialize Single-Node Swarm

bash

```bash
# Initialize swarm on your local machine
docker swarm init

# If you have multiple network interfaces, specify one:
docker swarm init --advertise-addr 192.168.1.100
```

**Output:**

plain

```plain
Swarm initialized: current node (abc123...) is now a manager.

To add a worker to this swarm, run:
    docker swarm join --token SWMTKN-1-xxx 192.168.1.100:2377
```

> **On a single machine, you don't need to join any workers.** The manager node can also run containers.

### Verify

bash

```bash
docker node ls
```

**Output:**

plain

```plain
ID          HOSTNAME   STATUS  AVAILABILITY  MANAGER STATUS  ENGINE VERSION
abc123...   mypc       Ready   Active        Leader          27.x.x
```

Table

|Column|Meaning|
|:--|:--|
|`Leader`|This is the manager (and only node)|
|`Active`|Accepting tasks (containers)|
|`Ready`|Node is healthy|

---

## 2️⃣ Create Secrets (Required Before Deploy)

Your `compose.swarm.yaml` uses **external secrets**. Create them first:

bash

```bash
# Create the secrets your compose file expects
echo "postgres" | docker secret create postgres_user -
echo "your_secure_password" | docker secret create postgres_password -

# Verify
docker secret ls
```

**Output:**

plain

```plain
ID          NAME              DRIVER    CREATED
xyz789...   postgres_user               5 seconds ago
def456...   postgres_password           5 seconds ago
```

> ⚠️ **Important:** If you don't create secrets first, `docker stack deploy` will fail with "secret not found".

---

## 3️⃣ Deploy Your Stack

Assuming your files are in the current directory:

bash

```bash
# Deploy the stack
docker stack deploy -c compose.yaml -c compose.swarm.yaml portal

# Or if your base file is named docker-compose.yml:
docker stack deploy -c docker-compose.yml -c compose.swarm.yaml portal
```

**Output:**

plain

```plain
Creating network portal_frontend_prod
Creating network portal_backend_prod
Creating secret postgres_user
Creating secret postgres_password
Creating service portal_postgres
Creating service portal_redis
Creating service portal_flask
Creating service portal_nginx
```

---

## 4️⃣ Verify Everything Works

### Check Services

bash

```bash
docker stack ls
```

plain

```plain
NAME      SERVICES
portal    4
```

### Check Tasks (Containers)

bash

```bash
docker stack ps portal
```

**Example output:**

plain

```plain
ID    NAME              IMAGE              NODE   DESIRED STATE  CURRENT STATE
x1    portal_postgres.1 postgres:16-alpine mypc   Running        Running 30s ago
x2    portal_redis.1    redis:7-alpine     mypc   Running        Running 30s ago
x3    portal_flask.1    flask:latest       mypc   Running        Running 25s ago
x4    portal_flask.2    flask:latest       mypc   Running        Running 25s ago
x5    portal_flask.3    flask:latest       mypc   Running        Running 25s ago
x6    portal_nginx.1    nginx:latest       mypc   Running        Running 20s ago
x7    portal_nginx.2    nginx:latest       mypc   Running        Running 20s ago
```

> Notice: **3 Flask replicas** and **2 Nginx replicas** running on the single node!

### Check Individual Service

bash

```bash
docker service ls
```

plain

```plain
ID    NAME              MODE        REPLICAS  IMAGE
...   portal_postgres   replicated  1/1       postgres:16-alpine
...   portal_redis      replicated  1/1       redis:7-alpine
...   portal_flask      replicated  3/3       flask:latest
...   portal_nginx      replicated  2/2       nginx:latest
```

### Check Logs

bash

```bash
# All services in the stack
docker stack logs portal

# Specific service
docker service logs portal_flask

# Follow logs (like tail -f)
docker service logs -f portal_flask
```

---

## 5️⃣ Test Swarm Features on Single Machine

### 🔀 Test Ingress Load Balancing

Even on one machine, the **ingress routing mesh** works:

bash

```bash
# Nginx is published on port 80 (ingress mode)
curl http://localhost

# Or from another device on your network:
curl http://YOUR_MACHINE_IP:80
```

**What happens:** Swarm routes to one of the 2 Nginx replicas automatically.

### 🌐 Test Overlay Networks

bash

```bash
# See the networks created
docker network ls
```

**Output:**

plain

```plain
NETWORK ID   NAME                   DRIVER  SCOPE
...          portal_frontend_prod   overlay swarm
...          portal_backend_prod    overlay swarm
...          ingress                overlay swarm
```

**Test internal communication:**

bash

```bash
# Enter a Flask container
docker exec -it $(docker ps -q -f name=portal_flask) sh

# From inside, ping postgres (DNS works across overlay network)
ping postgres

# Or test Redis
redis-cli -h redis ping
```

> **DNS Service Discovery:** Containers find each other by service name (`postgres`, `redis`, `flask`, `nginx`).

### 📈 Test Scaling

bash

```bash
# Scale Flask to 5 replicas
docker service scale portal_flask=5

# Verify
docker service ps portal_flask
```

**Output:**

plain

```plain
NAME              IMAGE         NODE  DESIRED STATE  CURRENT STATE
portal_flask.1    flask:latest  mypc  Running        Running 2 minutes ago
portal_flask.2    flask:latest  mypc  Running        Running 2 minutes ago
portal_flask.3    flask:latest  mypc  Running        Running 2 minutes ago
portal_flask.4    flask:latest  mypc  Running        Running 10 seconds ago
portal_flask.5    flask:latest  mypc  Running        Running 10 seconds ago
```

> All 5 replicas run on your single machine!

### 🔄 Test Rolling Update

bash

```bash
# Update Flask image (simulates deployment)
docker service update --image flask:v2.0 portal_flask

# Watch the rolling update happen
docker service ps portal_flask
```

You'll see Swarm **stop old, start new** one by one (because of `parallelism: 1` and `order: stop-first`).

### 🛡️ Test Auto-Restart

bash

```bash
# Kill a Flask container
docker kill $(docker ps -q -f name=portal_flask)

# Watch Swarm recreate it
docker service ps portal_flask
```

Swarm detects the failure and starts a new task to maintain `3/3` replicas.

---

## 6️⃣ Placement Constraints on Single Node

Your `compose.swarm.yaml` has constraints like:

yaml

```yaml
placement:
  constraints:
    - node.role == manager    # Postgres, Redis
    - node.role == worker     # Flask, Nginx
```

**On a single node, this works because:**

- Your node is **both** manager AND worker
    
- Swarm evaluates `node.role == manager` → **TRUE** ✅
    
- Swarm evaluates `node.role == worker` → **TRUE** ✅ (managers can run tasks unless you explicitly prevent it)
    

> If you want to **simulate a manager-only node** (no workloads), you must drain it:
> 
> bash
> 
> ```bash
> docker node update --availability drain $(docker info -f '{{.Swarm.NodeID}}')
> ```
> 
> But then your services with `node.role == worker` won't deploy because there's no worker!

---

## 7️⃣ Useful Testing Commands

bash

```bash
# See merged config (great for debugging)
docker compose -f compose.yaml -f compose.swarm.yaml config

# Inspect a service's full config
docker service inspect --pretty portal_flask

# See which node a task is on
docker service ps portal_flask --format "table {{.Name}}\t{{.Node}}\t{{.CurrentState}}"

# Real-time stats of all services
docker stats

# Enter a running container
docker exec -it <CONTAINER_ID> sh

# Check if secrets are mounted correctly
docker exec -it $(docker ps -q -f name=portal_postgres) cat /run/secrets/postgres_user
```

---

## 8️⃣ Cleanup

bash

```bash
# Remove the stack (stops and removes all services, networks)
docker stack rm portal

# Remove secrets
docker secret rm postgres_user postgres_password

# Leave swarm (destroys the cluster)
docker swarm leave --force

# Clean up unused volumes
docker volume prune

# Clean up everything (volumes, networks, images)
docker system prune -a --volumes
```

---

## 9️⃣ Quick Reference: Single-Node Swarm Test Workflow

bash

```bash
# 1. Init
docker swarm init

# 2. Create secrets
echo "postgres" | docker secret create postgres_user -
echo "password123" | docker secret create postgres_password -

# 3. Deploy
docker stack deploy -c compose.yaml -c compose.swarm.yaml portal

# 4. Verify
docker stack ps portal
docker service ls

# 5. Test
curl http://localhost          # Test ingress
docker service scale portal_flask=5   # Test scaling

# 6. Cleanup
docker stack rm portal
docker swarm leave --force
```

---

## 🔟 Important Notes for Single-Machine Testing

Table

|Consideration|Explanation|
|:--|:--|
|**No real HA**|If the machine dies, everything dies. This is just for testing.|
|**Resource limits still apply**|Don't set `replicas: 100` — your machine will run out of RAM/CPU|
|**Volumes are local**|Data lives on this single machine. In real Swarm, use shared storage (NFS, etc.)|
|**Ingress works locally**|`localhost:80` routes to Nginx replicas via the routing mesh|
|**Overlay networks work**|Even on one host, containers get their own virtual network|
|**Placement constraints work**|Single node satisfies both `manager` and `worker` roles|

---

## 🧪 Bonus: Test Failure Scenarios

bash

```bash
# 1. Simulate a node failure (from Swarm's perspective)
docker node update --availability drain $(docker info -f '{{.Swarm.NodeID}}')

# Watch: all tasks get "Shutdown" because no other node exists
docker stack ps portal

# 2. Bring it back
docker node update --availability active $(docker info -f '{{.Swarm.NodeID}}')

# Watch: Swarm recreates all tasks
docker stack ps portal
```

This proves Swarm is managing the lifecycle — even if it's just one node!