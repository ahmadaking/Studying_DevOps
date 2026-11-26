---
aliases:
  - 📘 Chapter 10 — Lesson 10.1 Docker Swarm Mode [V1].md
title: 📘 Chapter 10 — Lesson 10.1 Docker Swarm Mode [V1].md
---
## 10.1.0 What This Lesson Covers

Table

|Topic|What You'll Learn|
|:--|:--|
|Swarm vs. Swarm Mode|Why there are two "Swarms" and which one matters|
|Cluster Architecture|Managers, workers, Raft consensus, and quorum|
|Service Deployment|Creating, scaling, updating, and rolling back services|
|Networking|Overlay networks, ingress mesh, service discovery|
|Stack Deployments|Compose files for multi-service Swarm applications|
|Node Management|Draining, availability states, and maintenance|

---

## 10.1.1 Three-Level Summary

### ⏱️ 30 Seconds

> Docker Swarm mode turns multiple Docker hosts into a single virtual Docker host. 
> Initialize a manager, join workers with a token, and deploy services that automatically distribute containers across the cluster with built-in load balancing and rolling updates.

### ⏱️ 5 Minutes

> Swarm mode is Docker's native clustering capability, built directly into the Docker Engine (no separate install). 
> A cluster consists of : 
> 	- manager nodes (which maintain cluster state via Raft consensus) 
> 	- and worker nodes (which run containers). 
> You deploy **services** (not individual containers) — Swarm decides which node runs each replica. 
> The **routing mesh** means any node can accept traffic for any service. 
> **Overlay networks** enable multi-host container communication. 
> Services support : 
> 	- declarative scaling, 
> 	- rolling updates with health checks, 
> 	- and one-command rollbacks. 
> The `docker stack deploy` command accepts `docker-compose.yml` files for full application deployment.

#### كيف يفكر الـ Senior في Swarm؟

المبتدئ يرى Swarm على أنه مجموعة أوامر مثل `docker service create` و`docker stack deploy`.

أما المهندس الخبير فيراه كنظام يحقق أربعة أهداف رئيسية:

1. **Desired State**: تصف الحالة المطلوبة (مثل 5 Replicas)، وSwarm يعمل باستمرار للحفاظ عليها.
2. **Scheduling**: يقرر تلقائيًا أين تُشغَّل الحاويات بناءً على الموارد والقيود (Placement Constraints).
3. **Service Discovery & Networking**: تتواصل الخدمات بأسمائها عبر Overlay Networks، بينما يتولى Routing Mesh استقبال الطلبات وتوجيهها.
4. **Self-Healing**: إذا تعطل Container أو Worker، يعيد Swarm تشغيل النسخ لتحقيق الحالة المطلوبة دون تدخل يدوي.

لهذا فإن Docker Swarm ليس مجرد أداة لتشغيل الحاويات على عدة أجهزة، بل هو **منصة لإدارة دورة حياة التطبيق بالكامل**: من النشر (Deployment)، إلى التوسعة (Scaling)، والتحديث (Updates)، والتعافي من الأعطال (Recovery)، مع الحفاظ دائمًا على **الحالة المعلنة (Desired State)** للتطبيق.
### ⏱️ 30 Minutes

> **The Two Swarms**: Docker historically had two orchestration tools. 
> 	- "*Docker Swarm (classic)*" was a separate product that predated Swarm mode. 
> 	- "*Swarm mode*" (introduced in Docker 1.12) is built into the Docker daemon itself and is the only one you should use today. It requires zero additional installation.

> **Architecture**: 
> 	- A Swarm cluster needs one or more **manager nodes** (odd number recommended for Raft consensus (*Raft is ==a consensus algorithm خوارزمية توافق الآراء  used to manage a replicated log in distributed systems==. It ensures that multiple independent computers (nodes) agree on a sequence of states, allowing them to function as a single, fault-tolerant system.*)). 
> 	- Only one manager is the **leader** at a time. 
> 	- Managers store cluster state. 
> 	- **Worker nodes** execute containers but don't participate in consensus. 
> 	- The cluster communicates over: 
> 		- port 2377 (cluster management), 
> 		- 7946 (gossip), 
> 		- and 4789 (VXLAN overlay).

> **Service Model**: Unlike `docker run` which creates a single container, `docker service create` *declares a desired state*: "I want N replicas of this image, exposed on this port, on this network." Swarm's **reconciler** ==مُوَحِّدُ سربِ الْأَسْرَام== continuously ensures reality matches the declaration. If a container fails, Swarm starts a replacement. If you scale up, Swarm adds replicas across available nodes.

> **Routing Mesh**: When you publish a port (`--publish published=80,target=8080`), Swarm creates a **routing mesh** — an ingress load balancer running on every node. You can hit port 80 on _any_ node in the cluster, and traffic is transparently routed to a healthy container. This eliminates the need for a separate reverse proxy layer for basic load balancing.

> **Overlay Networks**: The `--driver=overlay` network creates a VXLAN tunnel between nodes. Containers on the same overlay network can communicate using service names as DNS names, regardless of which physical node they're on.

> **Updates & Rollbacks**: `docker service update` performs rolling updates one container at a time (configurable via `--update-parallelism`). You can configure `--update-order=start-first` (N+1 deployment, zero downtime) vs. `stop-first` (N-1, requires capacity). If an update fails health checks, Swarm can auto-rollback or you can manually `docker service rollback`.

> **Stack Deployments**: `docker stack deploy` reads a Compose file and creates all networks, services, and configs as a single atomic unit. This is the bridge between local `docker-compose` development and production Swarm deployment.

---

## 10.1.2 The "Apartment Building" Analogy

Table

| Concept            | Analogy                                                                                 |
| :----------------- | :-------------------------------------------------------------------------------------- |
| Single Docker host | One apartment building with a few units ==مبنى سكني واحد به عدد قليل من الوحدات==       |
| Swarm cluster      | A **city** of apartment buildings managed by one housing authority ==هيئة إسكان واحدة== |
| Manager node       | The **city hall** ==**مبنى البلدية**== — makes decisions, keeps records                 |
| Worker node        | A **building** — houses residents (containers)                                          |
| Service            | A **chain restaurant** — same menu (image), multiple locations (replicas)               |
| Routing mesh       | **UberEats** — order from any address, food comes from the nearest open kitchen         |
| Overlay network    | **Underground tunnels** — buildings connected, residents can visit each other           |
| Stack              | A **shopping mall** — multiple stores (services) sharing infrastructure                 |
| Scaling up         | Opening **more franchise locations**                                                    |
| Rolling update     | Renovating one kitchen at a time while keeping others open                              |
| Drain ==بالُوعَة== | Closing a building for **renovation** — residents moved to other buildings              |

---

## 10.1.3 Hands-On Lab: 3-Node Swarm Cluster

**Prerequisites**: Three Linux VMs or instances (cloud or local) with Docker CE installed and network connectivity between them.

**Time**: ~30 minutes

### Step 1: Initialize the Manager

bash

```bash
# SSH to your first node (e.g., 172.17.4.1)
ssh 172.17.4.1

# Initialize Swarm on the manager
sudo docker swarm init --advertise-addr 172.17.4.1

# Output:
# Swarm initialized: current node (hypysglii5syybd2zew6ovuwq) is now a manager.
# To add a worker to this swarm, run:
#     docker swarm join --token SWMTKN-1-14......a4o55z01zq 172.17.4.1:2377
```

**Save that token!** If you lose it:

bash

```bash
sudo docker swarm join-token --quiet worker
```

### Step 2: Verify Manager Status

bash

```bash
docker -H 172.17.4.1 system info | grep -A 20 "Swarm:"
docker -H 172.17.4.1 node ls
# Should show 1 node, status Active, Manager Status Leader
```

### Step 3: Join Worker Nodes

bash

```bash
# On node 2 (172.17.4.2)
ssh 172.17.4.2 "sudo docker swarm join --token SWMTKN-1-14......a4o55z01zq 172.17.4.1:2377"

# On node 3 (172.17.4.3)
ssh 172.17.4.3 "sudo docker swarm join --token SWMTKN-1-14......a4o55z01zq 172.17.4.1:2377"

# Verify all nodes
docker -H 172.17.4.1 node ls
# ID    HOSTNAME      STATUS  AVAILABILITY  MANAGER STATUS  ENGINE VERSION
# l9...  ip-172-17-4-1  Ready   Active        Leader          20.10.7
# 3d...  ip-172-17-4-2  Ready   Active                        20.10.7
# ip...  ip-172-17-4-3  Ready   Active                        20.10.7
```

### Step 4: Create an Overlay Network

bash

```bash
docker -H 172.17.4.1 network create --driver=overlay default-net
docker -H 172.17.4.1 network ls
# Should show default-net with DRIVER=overlay and SCOPE=swarm
```

### Step 5: Deploy Your First Service

bash

```bash
docker -H 172.17.4.1 service create \
  --detach=true \
  --name quantum \
  --replicas 2 \
  --publish published=80,target=8080 \
  --network default-net \
  spkane/quantum-game:latest

# Verify
docker -H 172.17.4.1 service ls
# ID    NAME     MODE        REPLICAS  IMAGE                      PORTS
# iu... quantum  replicated  2/2       spkane/quantum-game:latest *:80->8080/tcp

docker -H 172.17.4.1 service ps quantum
# Shows which node each replica runs on
```

### Step 6: Test the Routing Mesh

Open a browser to **any** of the three node IPs:

- `http://172.17.4.1/`
- `http://172.17.4.2/`
- `http://172.17.4.3/`
    

All three work! Swarm's routing mesh routes to a healthy container regardless of which node you hit.

### Step 7: Scale the Service

bash

```bash
docker -H 172.17.4.1 service scale --detach=false quantum=4

# Verify distribution
docker -H 172.17.4.1 service ps quantum
# Note: Swarm may place multiple replicas on one node if it optimizes for replica count over spread
```

### Step 8: Rolling Update (Zero-Downtime)

bash

```bash
docker -H 172.17.4.1 service update \
  --update-delay 10s \
  --update-failure-action rollback \
  --update-monitor 5s \
  --update-order start-first \
  --update-parallelism 1 \
  --detach=false \
  --image spkane/quantum-game:latest-plus \
  quantum
```

**Key flags explained:**

Table

|Flag|Purpose|
|:--|:--|
|`--update-delay 10s`|Wait 10s between updating each replica|
|`--update-order start-first`|Start new container BEFORE stopping old (N+1, zero downtime)|
|`--update-failure-action rollback`|If health check fails, auto-rollback|
|`--update-parallelism 1`|Update one replica at a time|

### Step 9: Manual Rollback

bash

```bash
# If something goes wrong, roll back to previous version
docker -H 172.17.4.1 service rollback quantum
# Swarm remembers the previous spec — no need to track versions manually
```

### Step 10: Stack Deployment (Multi-Service)

bash

```bash
# Clone the demo repo
git clone https://github.com/spkane/rocketchat-hubot-demo.git --config core.autocrlf=input
cd rocketchat-hubot-demo/stack

# Deploy the full stack
docker -H 172.17.4.1 stack deploy --compose-file docker-compose-stack.yaml rocketchat

# Verify
docker -H 172.17.4.1 stack ls
docker -H 172.17.4.1 service ls

# Teardown when done
docker -H 172.17.4.1 stack rm rocketchat
```

### Step 11: Node Maintenance (Drain & Restore)

bash

```bash
# Check current distribution
docker -H 172.17.4.1 service ps -f "desired-state=running" quantum

# Drain node 3 for maintenance
docker -H 172.17.4.1 node update --availability drain ip-172-17-4-3

# Verify containers migrated
docker -H 172.17.4.1 service ps -f "desired-state=running" quantum

# Bring node back online
docker -H 172.17.4.1 node update --availability active ip-172-17-4-3
# Note: Containers won't auto-rebalance! New deployments will spread evenly.
```

### Step 12: Cleanup

bash

```bash
docker -H 172.17.4.1 service rm quantum
docker -H 172.17.4.1 network rm default-net
docker -H 172.17.4.1 node rm --force ip-172-17-4-3  # Remove worker
docker -H 172.17.4.1 node rm --force ip-172-17-4-2  # Remove worker
docker -H 172.17.4.1 swarm leave --force             # Tear down manager
```

---

## 10.1.4 Production Relevance Map

Table

|Swarm Concept|Production Relevance|
|:--|:--|
|Manager quorum|**Odd number of managers** (1, 3, 5) — Raft needs majority. 2 managers is worse than 1!|
|Worker scaling|Add workers dynamically — `docker swarm join` with worker token|
|Routing mesh|Built-in L4 load balancing — no HAProxy/Nginx required for basic cases|
|Overlay network|Secure, encrypted VXLAN between nodes — containers talk by service name|
|Service replicas|Horizontal scaling — `docker service scale web=10`|
|Rolling updates|Zero-downtime deployments — configurable parallelism and health checks|
|Auto-rollback|Safety net — failed updates revert automatically|
|Stack deploy|Infrastructure-as-code — Compose files versioned in Git|
|Node drain|Maintenance windows — evacuate containers before patching hosts|
|Secrets/Configs|Native secret management — better than env vars (covered in Chapter 13)|

---

## 10.1.5 Kubernetes Bridge Layer

Table

|Swarm|Kubernetes|Notes|
|:--|:--|:--|
|`docker service create`|`kubectl create deployment`|Both declare desired state|
|`docker service scale`|`kubectl scale deployment`|Horizontal scaling|
|`docker service update`|`kubectl set image` / `kubectl rollout`|Rolling update|
|`docker service rollback`|`kubectl rollout undo`|Revert to previous revision|
|`docker stack deploy`|`kubectl apply -f`|Declarative multi-service deployment|
|Overlay network|CNI (Calico, Flannel, etc.)|K8s network is pluggable|
|Routing mesh|Service + Ingress|K8s has more flexible ingress options|
|`docker node ls`|`kubectl get nodes`|Cluster node management|
|`docker node drain`|`kubectl drain`|Maintenance mode|
|Service name DNS|CoreDNS|K8s uses DNS for service discovery|
|Secret/Config|Secret/ConfigMap|Native secret management|

---

## 10.1.6 Interview Questions

### Junior

1. **Q: What's the difference between `docker run` and `docker service create`?** **A:** `docker run` creates a single container on one host. `docker service create` declares a desired state (replicas, ports, network) that Swarm maintains across the cluster.
    
2. **Q: Why should you use an odd number of Swarm managers?** **A:** Managers use Raft consensus, which requires a majority. With 2 managers, losing 1 means losing quorum (50% is not a majority). With 3, you can lose 1 and maintain quorum (2/3 is a majority).
    
3. **Q: What is the routing mesh?** **A:** A built-in load balancer that runs on every node. You can access a published port on any node, and Swarm routes to a healthy container — even if that container is on a different node.
    

### Intermediate

4. **Q: What's the difference between `stop-first` and `start-first` update order?** **A:** `stop-first` (default) stops the old container before starting the new one — requires N-1 capacity during update. `start-first` starts the new container before stopping the old — requires N+1 capacity but provides zero downtime.
    
5. **Q: How does Swarm handle container failures?** **A:** The reconciler continuously compares desired state (service definition) to actual state (running containers). If a container exits or a node goes down, Swarm starts replacement containers on healthy nodes to match the desired replica count.
    
6. **Q: Why don't containers automatically rebalance when a drained node returns?** **A:** Swarm only rebalances on new deployments or updates, not on node state changes. This prevents unnecessary churn. You can force rebalancing by triggering a service update with `--force`.
    

### Advanced

7. **Q: How would you secure a Swarm cluster in production?** **A:**
    
    - Enable auto-lock managers (`--autolock`) to encrypt Raft logs
        
    - Use TLS for all node communication (default in modern Docker)
        
    - Rotate join tokens regularly (`docker swarm join-token --rotate`)
        
    - Use overlay network encryption (`--opt encrypted`)
        
    - Run secrets instead of env vars
        
    - Restrict manager nodes (don't run workloads on managers)
        
    - Firewall ports 2377, 7946, 4789
        
8. **Q: When would you choose Swarm over Kubernetes?** **A:** Swarm is simpler to set up and operate, has a gentler learning curve, and is sufficient for many mid-scale deployments. Choose K8s when you need: custom scheduling, complex networking policies, advanced auto-scaling (HPA/VPA), extensive ecosystem (Helm, operators), or multi-cloud portability. Many orgs start with Swarm and migrate to K8s as complexity grows.
    

---

## 10.1.7 Troubleshooting Scenario

**Scenario**: You scaled a service to 4 replicas on 3 nodes, but `docker service ps` shows two replicas on the same node. A node fails, and you lose 50% capacity.

**Diagnosis**:

bash

```bash
# Check current distribution
docker service ps myapp

# Check node resources
docker node inspect --pretty node-1

# The issue: Swarm prioritizes meeting replica count over spread
```

**Solutions**:

1. **Placement constraints** — spread across availability zones:
    
    bash
    
    ```bash
    docker service create \
      --constraint 'node.labels.zone==a' \
      --replicas 3 \
      myapp
    ```
    
2. **Placement preferences** — soft spread (best effort):
    
    bash
    
    ```bash
    docker service create \
      --placement-pref 'spread=node.labels.zone' \
      myapp
    ```
    
3. **Replica count awareness** — don't scale beyond node count if host resilience matters:
    
    - 3 nodes → max 3 replicas for 1:1 mapping
        
    - Or accept N:1 and ensure nodes are large enough
        

4. **Force rebalance** after drain/restore:
    
    bash
    
    ```bash
    docker service update --force myapp
    ```
    

---

## 10.1.8 Flashcards

Table

|Q|A|
|:--|:--|
|What port does Swarm use for cluster management?|2377|
|What is Raft?|Consensus algorithm used by Swarm managers to agree on cluster state|
|What is a Swarm "service"?|Declarative specification of desired container state (image, replicas, ports, network)|
|What does `--publish published=80,target=8080` do?|Maps port 80 on the routing mesh to port 8080 in the container|
|What is an overlay network?|Multi-host network using VXLAN tunnels between nodes|
|What happens during `docker service rollback`?|Reverts to the previous service definition stored in Swarm|
|What is the difference between a worker and manager token?|Worker token joins as worker (no Raft). Manager token joins as manager (participates in consensus)|
|Why use `docker stack deploy` instead of multiple `service create`?|Atomic multi-service deployment from a versioned Compose file|
|What does `--availability drain` do?|Evacuates all containers from a node and prevents new ones from scheduling|
|Do containers auto-rebalance when a drained node returns?|No — only new deployments or updates trigger rebalancing|

---