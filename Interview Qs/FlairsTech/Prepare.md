
# FlairsTech — Senior DevOps Engineer Interview Preparation

> **Goal:** Prepare for a Senior DevOps technical interview with strong, structured answers.
>
> **Important:** This is an interview preparation guide, not a claim that you have production experience with every technology listed.

---

# 1. Job Requirements Breakdown

## Main technologies

| Area | Job requirement | Preparation priority |
|---|---|---|
| CI/CD | Azure DevOps, Pipelines, Repos, Artifacts | Critical |
| Containers | Docker, Kubernetes | Critical |
| Cloud | Microsoft Azure, AWS, OCI, GCP | High |
| IaC | Terraform | Critical |
| Operating Systems | Linux | Critical |
| Automation | Bash, Python | High |
| Security | DevSecOps | High |
| Observability | Monitoring, Logging, Alerting | High |
| Architecture | Scalability, Reliability, HA, DR | Critical |

## Important distinction

- **Azure DevOps** is a software delivery and lifecycle platform.
- **Microsoft Azure** is a cloud computing platform.

Knowing GitHub Actions does not automatically mean you have Azure DevOps experience.

Knowing Kubernetes locally does not mean you have three years of Kubernetes production experience.

Be precise when describing your experience.

---

# 2. How to Answer Technical Interview Questions

A Senior Engineer is expected to explain not only what a technology does, but why and when to use it.

## Recommended answer structure

1. **Definition:** What is the technology or problem?
2. **Purpose:** Why do we use it?
3. **Architecture:** How does it work?
4. **Implementation:** How would you implement it?
5. **Trade-offs:** What are the alternatives and disadvantages?
6. **Troubleshooting:** How would you diagnose a failure?
7. **Production considerations:** Security, reliability, monitoring, cost.

## Example: How would you troubleshoot a failing deployment?

A good answer:

1. Check the deployment pipeline logs.
2. Identify the failed stage.
3. Check whether the failure is related to build, test, image creation, registry access, deployment, or application startup.
4. Verify credentials and permissions.
5. Check environment variables and configuration.
6. Inspect container logs and health checks.
7. Check infrastructure and network connectivity.
8. Roll back if the deployment affects production.
9. Identify the root cause and add preventive controls.

Avoid answers such as:

"I would check the logs and fix the problem."

Explain which logs, what you are looking for, and what you would do next.

---

# 3. Linux Interview Questions

## Fundamentals

### Q1. What happens when you execute a Linux command?

A shell receives the command, parses it, resolves the executable, creates a process when needed, and executes the program.

For external commands, the shell commonly uses `fork()` or an equivalent process-creation mechanism followed by `exec()`.

### Q2. What is the difference between a process and a thread?

- A process has its own virtual address space and resources.
- Threads belong to a process and share its address space.
- Threads are generally lighter than processes.
- A failure in one thread can affect the whole process.

### Q3. What is the difference between `fork()` and `exec()`?

- `fork()` creates a child process.
- `exec()` replaces the current process image with another program.
- A common pattern is `fork()` followed by `exec()`.

### Q4. How do you investigate high CPU usage?

```bash
top
htop
ps aux --sort=-%cpu | head
pidstat 1
```

Investigate:

- Which process consumes CPU?
- Is the usage constant or temporary?
- Is it user CPU or system CPU?
- Is there excessive context switching?
- Is the application stuck in a loop?
- Is the workload expected?

### Q5. How do you investigate high memory usage?

```bash
free -h
top
ps aux --sort=-%mem | head
vmstat 1
```

Check:

- Memory consumption by process.
- Available memory.
- Swap usage.
- OOM killer events.
- Memory leaks.
- Container memory limits.

### Q6. What happens when a Linux process receives SIGTERM?

SIGTERM requests graceful termination.

The application can handle it, perform cleanup, close connections, and exit.

SIGKILL cannot be caught or ignored and terminates the process immediately.

### Q7. What is the difference between a hard link and a symbolic link?

- A hard link points to the same inode.
- A symbolic link contains a path to another file.
- A symbolic link can point across filesystems.
- A hard link generally cannot cross filesystem boundaries.

### Q8. How do you troubleshoot disk space issues?

```bash
df -h
du -xhd 1 /var
find /var/log -type f -size +100M
lsof +L1
```

Check:

- Large files.
- Log growth.
- Deleted files still held open by processes.
- Docker images and unused volumes.
- Application temporary files.
- Filesystem inodes.

### Q9. What is the difference between `systemctl` and `journalctl`?

- `systemctl` manages systemd services.
- `journalctl` reads logs collected by systemd-journald.

```bash
systemctl status nginx
journalctl -u nginx
journalctl -u nginx -f
```

### Q10. What is load average?

Load average represents the average number of tasks that are runnable or waiting in uninterruptible sleep over time.

It is not simply CPU utilization.

Interpret it in relation to the number of CPU cores.

---

# 4. Networking Interview Questions

## Q1. Explain what happens when you open a website.

A typical sequence:

1. Browser checks its cache.
2. DNS resolves the hostname.
3. Client establishes a TCP connection.
4. TLS handshake happens for HTTPS.
5. HTTP request is sent.
6. Server or load balancer processes the request.
7. Application returns an HTTP response.
8. Browser renders the response.

## Q2. What is the difference between TCP and UDP?

| TCP | UDP |
|---|---|
| Connection-oriented | Connectionless |
| Reliable delivery | No built-in delivery guarantee |
| Ordered stream | Datagram-based |
| Flow control | No TCP-style flow control |
| More protocol overhead | Lower protocol overhead |

Examples:

- TCP: HTTPS, SSH, PostgreSQL.
- UDP: DNS commonly, VoIP, real-time streaming.

## Q3. What is DNS?

DNS translates domain names into records such as IP addresses.

Important record types:

- A: IPv4 address.
- AAAA: IPv6 address.
- CNAME: Alias.
- MX: Mail exchange.
- TXT: Text records.
- NS: Authoritative nameservers.
- PTR: Reverse DNS.

## Q4. How do you troubleshoot DNS resolution?

```bash
dig example.com
nslookup example.com
getent hosts example.com
cat /etc/resolv.conf
```

Check:

- DNS server reachability.
- Record correctness.
- TTL and caching.
- Search domains.
- Network policies and firewall rules.

## Q5. What is the difference between HTTP 502, 503, and 504?

- **502 Bad Gateway:** Proxy received an invalid response from upstream.
- **503 Service Unavailable:** Service is unavailable or overloaded.
- **504 Gateway Timeout:** Proxy did not receive an upstream response in time.

## Q6. What is the difference between a reverse proxy and a load balancer?

A reverse proxy receives client requests and forwards them to backend services.

A load balancer distributes traffic across multiple backend targets.

A reverse proxy can also act as a load balancer.

## Q7. What is TLS termination?

TLS termination means decrypting HTTPS traffic at an endpoint such as a load balancer or reverse proxy.

The connection from the load balancer to the backend may use HTTP or HTTPS depending on the security architecture.

---

# 5. Git and CI/CD

## Q1. What is CI/CD?

- Continuous Integration: Frequently integrate code and validate it automatically.
- Continuous Delivery: Keep software ready for release.
- Continuous Deployment: Automatically deploy validated changes to production.

## Q2. What are the common stages of a CI/CD pipeline?

```text
Source
  |
  v
Build
  |
  v
Unit Tests
  |
  v
Static Code Analysis
  |
  v
Security Scanning
  |
  v
Package / Docker Build
  |
  v
Artifact or Image Registry
  |
  v
Deploy to Test
  |
  v
Integration Tests
  |
  v
Approval (if required)
  |
  v
Production Deployment
  |
  v
Monitoring and Validation
```

## Q3. What is the difference between an artifact and a Docker image?

An artifact is a packaged output of a build.

A Docker image is a container image containing an application and its runtime filesystem.

A Docker image can be stored in a container registry and used as a deployment artifact.

## Q4. How do you secure a CI/CD pipeline?

- Use short-lived credentials where possible.
- Avoid hardcoded secrets.
- Apply least privilege.
- Protect production branches.
- Require approvals for sensitive deployments.
- Scan dependencies and container images.
- Scan Infrastructure as Code.
- Pin critical actions and dependencies.
- Restrict access to pipeline agents.
- Audit pipeline changes.

## Q5. What is a deployment strategy?

Common strategies:

### Rolling deployment

Gradually replace old instances with new ones.

### Blue-Green deployment

Maintain two environments and switch traffic from the old environment to the new one.

### Canary deployment

Release to a small percentage of traffic before increasing exposure.

### Recreate deployment

Stop the old version and deploy the new version.

## Q6. How do you implement rollback?

A robust rollback strategy requires:

- Versioned artifacts.
- Previous known-good deployment.
- Database migration compatibility.
- Health checks.
- Deployment history.
- Automated or documented rollback procedures.

A database schema change may not be safely reversible. Prefer backward-compatible migrations.

## Q7. What is the difference between GitHub Actions and Azure DevOps?

Both provide CI/CD capabilities.

| Capability | GitHub Actions | Azure DevOps |
|---|---|---|
| CI/CD | Workflows | Pipelines |
| Source control | GitHub repositories | Azure Repos |
| Artifacts | Packages and artifacts | Azure Artifacts |
| Work tracking | GitHub Issues/Projects | Azure Boards |
| Execution | Runners | Agents |
| Secrets | Repository/environment secrets | Variable groups/secure files |

Concepts are transferable, but implementation details differ.

---

# 6. Azure DevOps Interview Preparation

> This section is especially important because Azure DevOps is listed as mandatory in the job description.

## Q1. What is Azure DevOps?

Azure DevOps is a Microsoft platform that provides tools for planning, source control, build automation, testing, package management, and delivery.

Its main services include:

- Azure Boards.
- Azure Repos.
- Azure Pipelines.
- Azure Test Plans.
- Azure Artifacts.

## Q2. What is Azure Pipelines?

Azure Pipelines automates build, test, and deployment workflows.

It supports YAML pipelines and classic pipelines.

## Q3. What is an agent?

An agent executes pipeline jobs.

Types include:

- Microsoft-hosted agents.
- Self-hosted agents.

A self-hosted agent gives more control over the execution environment but requires maintenance and security hardening.

## Q4. What is a service connection?

A service connection allows Azure Pipelines to authenticate to an external service such as Azure, AWS, or Kubernetes.

Use secure authentication and least privilege.

## Q5. What is a variable group?

A variable group stores variables that can be shared across pipelines.

Sensitive values should be stored as secrets or managed through a secure secret store.

## Q6. What are pipeline artifacts?

Artifacts are files produced by a pipeline and made available to later stages or other pipelines.

## Q7. What is a multi-stage pipeline?

A pipeline divided into stages such as:

```text
Build
  |
  v
Test
  |
  v
Deploy to Dev
  |
  v
Deploy to Staging
  |
  v
Production Approval
  |
  v
Deploy to Production
```

## Q8. What is the difference between a job and a stage?

- A stage is a logical division of a pipeline.
- A job is a set of steps executed by an agent or server.

## Q9. How do you protect production deployments?

- Branch policies.
- Environment approvals.
- Restricted service connections.
- Least-privilege permissions.
- Protected secrets.
- Deployment checks.
- Audit logs.

## Q10. How would you migrate from GitHub Actions to Azure Pipelines?

1. Identify current workflows.
2. Map triggers and events.
3. Map jobs and steps.
4. Map secrets and variables.
5. Map runners to agents.
6. Map artifacts and registries.
7. Configure service connections.
8. Rebuild approvals and environments.
9. Test in a non-production environment.
10. Compare results before switching production traffic.

---

# 7. Docker Interview Questions

## Q1. What is the difference between an image and a container?

An image is an immutable template.

A container is a running or stopped instance created from an image.

## Q2. What are Docker layers?

Docker images are built from layers.

Each Dockerfile instruction may create a layer, and the build cache can reuse unchanged layers.

## Q3. How do you reduce Docker image size?

- Use small trusted base images.
- Use multi-stage builds.
- Avoid unnecessary packages.
- Use `.dockerignore`.
- Combine operations carefully.
- Remove package manager caches.
- Avoid copying development files.
- Use non-root users.

## Q4. Why should containers run as non-root?

To reduce the impact of a container compromise and follow least privilege.

## Q5. What is the difference between CMD and ENTRYPOINT?

- ENTRYPOINT defines the main executable.
- CMD provides default arguments or a default command.
- CMD can be overridden more easily at runtime.

## Q6. How do you troubleshoot a container?

```bash
docker ps -a
docker logs <container>
docker inspect <container>
docker stats
docker exec -it <container> sh
```

Check:

- Exit code.
- Logs.
- Entrypoint and command.
- Environment variables.
- Mounted volumes.
- Network connectivity.
- Resource limits.
- Health checks.

---

# 8. Kubernetes Interview Questions

## Architecture

### Q1. What are the main Kubernetes control plane components?

- kube-apiserver.
- etcd.
- kube-scheduler.
- kube-controller-manager.
- cloud-controller-manager, when applicable.

### Q2. What runs on worker nodes?

- kubelet.
- kube-proxy, depending on networking implementation.
- Container runtime.
- CNI networking components.

### Q3. What is a Pod?

The smallest deployable unit in Kubernetes.

A Pod can contain one or more containers that share network and storage resources.

### Q4. What is a Deployment?

A Deployment manages ReplicaSets and provides declarative updates for stateless workloads.

### Q5. What is a Service?

A Service provides a stable network endpoint for a group of Pods.

Types include:

- ClusterIP.
- NodePort.
- LoadBalancer.
- ExternalName.

### Q6. What is Ingress?

Ingress defines HTTP and HTTPS routing rules to services.

An Ingress controller is required to implement those rules.

### Q7. What is the difference between ConfigMap and Secret?

- ConfigMap stores non-sensitive configuration.
- Secret stores sensitive configuration data.

Kubernetes Secrets are not automatically secure merely because they are called Secrets. Enable encryption at rest, restrict RBAC, and use external secret-management solutions where appropriate.

### Q8. What are readiness, liveness, and startup probes?

- Readiness: Determines whether the Pod should receive traffic.
- Liveness: Determines whether the container should be restarted.
- Startup: Gives slow-starting applications additional time before other probes begin.

### Q9. What are requests and limits?

- Requests influence scheduling.
- Limits constrain resource usage.

CPU limits can cause throttling.

Memory limit violations can result in OOMKilled containers.

### Q10. What is HPA?

Horizontal Pod Autoscaler adjusts workload replicas based on metrics such as CPU or memory utilization, or custom metrics.

### Q11. What is RBAC?

Role-Based Access Control manages permissions through:

- Role.
- ClusterRole.
- RoleBinding.
- ClusterRoleBinding.

Follow least privilege.

### Q12. What is a StatefulSet?

A controller for workloads requiring stable identities and often persistent storage.

Examples include databases and distributed stateful systems.

### Q13. What is a DaemonSet?

Ensures that a Pod runs on selected nodes.

Common uses include logging agents, monitoring agents, and networking components.

---

# 9. Kubernetes Troubleshooting Scenarios

## Scenario 1: Pod is in CrashLoopBackOff

Investigate:

```bash
kubectl get pods -n <namespace>
kubectl describe pod <pod> -n <namespace>
kubectl logs <pod> -n <namespace>
kubectl logs <pod> --previous -n <namespace>
```

Possible causes:

- Application startup failure.
- Incorrect environment variables.
- Missing configuration.
- Failed dependencies.
- Permission problems.
- Incorrect command or arguments.
- Liveness probe failures.
- OOMKilled.

Do not immediately increase restart limits or disable probes without understanding the root cause.

## Scenario 2: Pod is Pending

Check:

```bash
kubectl describe pod <pod>
kubectl get nodes
kubectl get events --sort-by=.metadata.creationTimestamp
```

Possible causes:

- Insufficient CPU or memory.
- Node selectors.
- Taints and tolerations.
- PersistentVolume binding problems.
- Scheduling constraints.
- Unavailable nodes.

## Scenario 3: Pod is Running but application is unreachable

Check:

1. Container process and listening port.
2. Pod IP and port.
3. Service selector.
4. Service endpoints or EndpointSlices.
5. Network policies.
6. Ingress configuration.
7. DNS resolution.
8. Load balancer health checks.
9. Firewall and routing.

Useful commands:

```bash
kubectl get svc -A
kubectl get endpoints -A
kubectl get endpointslices -A
kubectl describe ingress -A
kubectl get networkpolicies -A
```

## Scenario 4: Deployment rollout is stuck

```bash
kubectl rollout status deployment/<name>
kubectl rollout history deployment/<name>
kubectl describe deployment <name>
kubectl get replicasets
```

Check:

- Image pull failures.
- Readiness probe failures.
- Scheduling problems.
- Resource limits.
- Application startup.
- Configuration differences.

Rollback if appropriate:

```bash
kubectl rollout undo deployment/<name>
```

## Scenario 5: Application is slow

Investigate:

- CPU throttling.
- Memory pressure.
- Database latency.
- Network latency.
- Connection pool exhaustion.
- Downstream dependencies.
- Request queueing.
- Autoscaling behavior.

Use metrics, logs, and traces together.

---

# 10. Terraform Interview Questions

## Q1. What is Infrastructure as Code?

Managing infrastructure through declarative or imperative code rather than manual configuration.

Benefits:

- Repeatability.
- Version control.
- Reviewability.
- Automation.
- Consistency.
- Auditing.

## Q2. What is Terraform state?

State maps Terraform configuration to real infrastructure objects and stores metadata needed to manage them.

## Q3. Why use remote state?

- Shared team access.
- Centralized state.
- Better collaboration.
- Backend-supported locking.
- Backup and recovery capabilities.

## Q4. What is state locking?

Locking prevents concurrent operations from modifying the same state simultaneously.

## Q5. What is the difference between a resource and a data source?

- Resource: Terraform manages the lifecycle of an object.
- Data source: Terraform reads information about an existing object.

## Q6. What is a Terraform module?

A reusable collection of Terraform configuration.

Modules improve consistency and reduce duplication.

## Q7. What is terraform plan?

It previews proposed infrastructure changes.

## Q8. What is terraform apply?

It executes the approved changes.

## Q9. What is infrastructure drift?

Drift occurs when actual infrastructure differs from the expected configuration or state.

## Q10. How do you import existing infrastructure?

```bash
terraform import <resource_address> <resource_id>
```

Import associates an existing object with a Terraform resource address.

You still need configuration that correctly represents the imported resource.

## Q11. What is the difference between count and for_each?

- `count` uses numeric indices.
- `for_each` uses stable keys from a map or set.

`for_each` is often preferable when managing distinct objects with stable identities.

## Q12. How do you manage secrets in Terraform?

- Avoid hardcoding secrets.
- Use secure secret stores.
- Restrict state access.
- Encrypt remote state.
- Use sensitive variables and outputs where appropriate.
- Understand that `sensitive = true` hides output but does not automatically remove the value from state.

## Q13. What is a provider?

A provider is a plugin that allows Terraform to interact with an external platform or service.

Examples: AWS, Azure, Kubernetes.

---

# 11. AWS and Cloud Architecture Questions

## Q1. What is a VPC?

A logically isolated network in AWS.

It contains subnets, route tables, gateways, and network controls.

## Q2. What is the difference between public and private subnets?

A public subnet has a route to an Internet Gateway.

A private subnet does not have a direct route to an Internet Gateway.

Private workloads may access the internet through NAT when configured.

## Q3. What is the difference between Security Groups and Network ACLs?

| Security Group | Network ACL |
|---|---|
| Stateful | Stateless |
| Applied to network interfaces/resources | Applied at subnet level |
| Allow rules | Allow and deny rules |
| Return traffic automatically allowed | Return traffic must be explicitly allowed |

## Q4. What is an Application Load Balancer?

A Layer 7 load balancer that routes HTTP and HTTPS traffic using rules such as host and path.

## Q5. What is Auto Scaling?

Automatically adjusts the number of compute instances based on configured policies and metrics.

## Q6. What is High Availability?

Designing a system to remain operational despite failures.

Examples:

- Multiple Availability Zones.
- Load balancing.
- Health checks.
- Redundant components.
- Automated recovery.

## Q7. What is Disaster Recovery?

A strategy for restoring services after a major failure.

Important concepts:

- RTO: Recovery Time Objective.
- RPO: Recovery Point Objective.
- Backups.
- Replication.
- Failover.
- Recovery testing.

## Q8. What is the shared responsibility model?

The cloud provider is responsible for security of the cloud, while customers are responsible for security in the cloud.

The exact responsibilities vary by service.

## Q9. How do you secure an AWS workload?

- IAM least privilege.
- Network segmentation.
- Encryption at rest and in transit.
- Secrets Manager or Parameter Store.
- CloudTrail auditing.
- Security monitoring.
- Vulnerability management.
- Backup and recovery.
- Patch management.

## Q10. How do you optimize cloud costs?

- Right-size resources.
- Remove unused resources.
- Use autoscaling.
- Select suitable storage classes.
- Review data transfer costs.
- Use Savings Plans or Reserved Instances when justified.
- Monitor budgets and cost anomalies.

---

# 12. DevSecOps Interview Questions

## Q1. What is DevSecOps?

Integrating security practices into the software delivery lifecycle.

## Q2. What is SAST?

Static Application Security Testing analyzes source code without executing the application.

## Q3. What is DAST?

Dynamic Application Security Testing tests a running application from the outside.

## Q4. What is dependency scanning?

Identifies known vulnerabilities in third-party libraries and packages.

## Q5. What is container image scanning?

Checks container images for vulnerable operating-system packages, libraries, and configuration issues.

Example tools:

- Trivy.
- Grype.
- Clair.

## Q6. How do you secure Kubernetes?

- RBAC least privilege.
- Network Policies.
- Pod Security Standards.
- Image scanning.
- Secrets management.
- Admission controls.
- API server security.
- Audit logging.
- Runtime monitoring.
- Regular upgrades.

## Q7. What is the difference between authentication and authorization?

- Authentication verifies identity.
- Authorization determines what an identity is allowed to do.

---

# 13. Monitoring, Logging, and Observability

## Q1. What is the difference between monitoring and observability?

Monitoring tracks known conditions and alerts.

Observability helps understand internal system behavior from emitted telemetry.

## Q2. What are the three pillars of observability?

- Metrics.
- Logs.
- Traces.

## Q3. What is Prometheus?

A monitoring and alerting toolkit that collects time-series metrics, commonly through a pull model.

## Q4. What is Grafana?

A visualization and dashboard platform that can query Prometheus and other data sources.

## Q5. What is an alert?

A notification generated when a condition or threshold indicates an operational issue.

Good alerts should be actionable and tied to user impact.

## Q6. What is an SLI?

Service Level Indicator: a quantitative measurement of service behavior.

Example: successful request ratio.

## Q7. What is an SLO?

Service Level Objective: a target for an SLI.

Example: 99.9% successful requests over a defined period.

## Q8. What is an SLA?

Service Level Agreement: a formal agreement that may include service commitments and consequences.

---

# 14. Senior-Level System Design Scenarios

## Scenario 1: Design a highly available web application

A possible architecture:

```text
Users
  |
  v
DNS
  |
  v
Load Balancer
  |
  v
Application Layer
(Multiple Availability Zones)
  |
  +------> Cache
  |
  +------> Database
  |
  +------> Object Storage
```

Discuss:

- Availability Zones.
- Load balancing.
- Autoscaling.
- Database replication.
- Backups.
- Caching.
- Security groups.
- Secrets.
- Monitoring.
- Deployment strategy.
- Recovery objectives.
- Cost.

## Scenario 2: Design a secure CI/CD platform

Discuss:

- Source control and branch protection.
- Build agents.
- Isolated execution.
- Secrets management.
- Artifact storage.
- Dependency scanning.
- Image scanning.
- IaC scanning.
- Approval gates.
- Deployment permissions.
- Audit logs.

## Scenario 3: Production application suddenly becomes unavailable

Use this sequence:

1. Determine scope and user impact.
2. Check alerts and recent deployments.
3. Check infrastructure health.
4. Check application health.
5. Check dependencies.
6. Check network and DNS.
7. Mitigate the incident.
8. Restore service.
9. Validate recovery.
10. Conduct a post-incident review.

## Scenario 4: A deployment causes database errors

Discuss:

- Application and schema compatibility.
- Migration ordering.
- Backward-compatible changes.
- Connection pool behavior.
- Transaction failures.
- Rollback strategy.
- Data integrity.
- Recovery and validation.

## Scenario 5: Cloud costs suddenly increase

Discuss:

- Cost Explorer or equivalent.
- Resource inventory.
- Data transfer.
- Autoscaling changes.
- Unexpected workloads.
- Storage growth.
- Logging volume.
- Idle resources.
- Budget alerts.
- Preventive policies.

---

# 15. Behavioral and Leadership Questions

Use the STAR method:

- Situation.
- Task.
- Action.
- Result.

## Questions to prepare

1. Tell me about yourself.
2. Describe a production incident you handled.
3. Tell me about a difficult technical problem.
4. Describe a pipeline you designed.
5. Tell me about an automation that saved time.
6. How do you prioritize multiple incidents?
7. How do you handle disagreements with developers?
8. How do you introduce a new technology?
9. How do you review infrastructure changes?
10. How do you mentor junior engineers?
11. Tell me about a mistake you made.
12. How do you handle pressure during an outage?

## Example: Tell me about yourself

Suggested structure:

1. Engineering and technical background.
2. Your DevOps experience.
3. Main technologies you have worked with.
4. Examples of ownership.
5. What kind of role you are looking for.

Do not recite every technology from your CV.

## Example answer template

"I have a background in engineering and have been working in DevOps and infrastructure automation. My work has involved Linux-based environments, CI/CD pipelines, Docker deployments, Nginx, PostgreSQL, monitoring, and automation using Bash and Python.

I have also been developing my cloud and Infrastructure as Code skills through AWS and Terraform projects.

I enjoy working across the delivery lifecycle, from understanding application requirements and designing deployment workflows to troubleshooting production issues and improving reliability.

I am now looking for a role where I can take greater ownership of infrastructure, automation, and platform reliability."

Adapt this answer to your actual experience and be ready to explain every claim.

---

# 16. How to Present Your Experience Honestly

This is especially important for Kubernetes and Azure.

## Kubernetes

If your experience is primarily local labs and study:

Say:

"I have hands-on experience deploying and troubleshooting Kubernetes workloads in local environments, and I understand the core architecture and operational concepts. I have not yet owned a large production Kubernetes environment."

Do not say:

"I have three years of production Kubernetes experience."

## Microsoft Azure

If you have not operated Azure in production:

Say:

"My strongest cloud exposure is in AWS. I understand the cloud infrastructure concepts and have been studying Azure DevOps and its pipeline model. I would be transparent that I have not yet operated Azure infrastructure in production."

## Azure DevOps

If you have GitHub Actions experience:

Say:

"I have practical CI/CD experience with GitHub Actions. The pipeline concepts—stages, jobs, agents, artifacts, secrets, approvals, and deployment environments—are transferable to Azure Pipelines, although I would need to become familiar with the platform-specific implementation."

## AWS

Explain what you have actually built, operated, or troubleshot.

Separate:

- Production experience.
- Lab experience.
- Portfolio projects.
- Theoretical knowledge.

---

# 17. Questions to Ask the Interviewer

These questions help establish what the job actually involves.

## Technical ownership

1. Is this role supporting FlairsTech's internal infrastructure or a specific client?
2. What infrastructure and cloud platforms are currently in production?
3. Are Kubernetes clusters already running in production?
4. What is the current CI/CD platform?
5. What are the main responsibilities of the Senior DevOps Engineer?

## Team and delivery

6. How large is the DevOps team?
7. Who would I report to?
8. Is there a dedicated Platform Engineering team?
9. How are infrastructure changes reviewed and approved?
10. What is the on-call or incident-response model?

## Expectations

11. What would success look like in the first 90 days?
12. What are the biggest infrastructure challenges today?
13. How much architecture ownership does this role have?
14. Is the role mainly implementation, operations, or architecture?

## Saudi travel

15. How long does each Saudi Arabia trip usually last?
16. Are flights, accommodation, and travel expenses covered?
17. Is travel planned in advance?

## The most important question

"Could you walk me through the current infrastructure architecture and explain what the Senior DevOps Engineer will actually own and be responsible for?"

---

# 18. Practical Mock Interview Scenarios

Practice answering these without reading prepared answers.

## CI/CD

1. A pipeline passes locally but fails on the build agent. How do you investigate?
2. A production deployment fails after the new version is released. What do you do?
3. How would you implement approval gates?
4. How would you prevent secrets from leaking in pipeline logs?
5. How would you design a reusable pipeline for multiple applications?

## Kubernetes

6. A Pod is CrashLoopBackOff. What do you check?
7. A Service has no endpoints. What could be wrong?
8. Pods cannot communicate across nodes. How do you investigate?
9. A node becomes NotReady. What do you check?
10. How would you perform a zero-downtime deployment?

## Terraform

11. Two engineers run Terraform apply simultaneously. What can happen?
12. Someone changes infrastructure manually. How do you detect drift?
13. How do you structure Terraform modules across environments?
14. How do you manage secrets and remote state?
15. How would you import existing infrastructure?

## AWS and Cloud

16. An application in a private subnet cannot reach the internet. What do you check?
17. An ALB returns 503. What are the possible causes?
18. How would you design a multi-AZ application?
19. How would you recover from an Availability Zone failure?
20. How would you investigate a sudden increase in cloud costs?

## Linux and Networking

21. A server has high load average but low CPU utilization. What could explain it?
22. A service is running but not accepting connections. How do you investigate?
23. DNS works from one server but not another. Why?
24. Disk usage is full but `du` does not explain it. What do you check?
25. How do you investigate intermittent network latency?

## Security and Observability

26. How would you integrate vulnerability scanning into CI/CD?
27. How do you secure Kubernetes Secrets?
28. How would you monitor application availability?
29. How do you distinguish application failure from infrastructure failure?
30. How do you reduce alert fatigue?

---

# 19. Recommended Study Resources

## Main question banks

### DevOps Exercises
https://github.com/bregman-arie/devops-exercises

Broad coverage of DevOps topics, including Linux, networking, Docker, Kubernetes, Terraform, cloud, and SRE.

### DevOps and Cloud Scenario-Based Interview Questions
https://github.com/Techikrish/devops-cloud-interview-scenarios

Scenario-oriented questions for troubleshooting and operational reasoning.

### DevOps Interview Questions
https://github.com/NotHarshhaa/DevOps-Interview-Questions

A broad collection of questions across DevOps technologies and practices.

### AWS Interview Questions
https://github.com/Devinterview-io/aws-interview-questions

AWS-focused interview preparation.

## Supporting references

### The Book of Secret Knowledge
https://github.com/trimstray/the-book-of-secret-knowledge

Tools, commands, and technical references for systems and network administration.

### Kubernetes Zero to Hero
https://github.com/iam-veeramalla/Kubernetes-Zero-to-Hero

Practical Kubernetes examples and exercises.

### DevOps Mock Interview
https://www.youtube.com/watch?v=y8wOjnv9wlc

A video resource for practicing verbal interview answers.

---

# 20. Final Preparation Checklist

## Technical

- [ ] Explain Linux process and memory troubleshooting.
- [ ] Explain DNS, TCP, TLS, HTTP, and load balancing.
- [ ] Explain CI/CD stages and deployment strategies.
- [ ] Explain Docker images, layers, and container troubleshooting.
- [ ] Explain Kubernetes architecture.
- [ ] Troubleshoot CrashLoopBackOff and Pending Pods.
- [ ] Explain Terraform state, locking, modules, and drift.
- [ ] Explain AWS VPC, subnets, IAM, ALB, and HA.
- [ ] Explain DevSecOps pipeline controls.
- [ ] Explain metrics, logs, traces, SLI, SLO, and SLA.
- [ ] Understand Azure Pipelines terminology and YAML structure.

## Experience

- [ ] Prepare one production incident story.
- [ ] Prepare one CI/CD implementation story.
- [ ] Prepare one automation story.
- [ ] Prepare one infrastructure design story.
- [ ] Prepare one difficult troubleshooting story.
- [ ] Clearly distinguish production work from labs.

## Interview

- [ ] Prepare a 60–90 second introduction.
- [ ] Practice answers out loud.
- [ ] Prepare questions for the interviewer.
- [ ] Understand the job's actual ownership and responsibilities.
- [ ] Be ready to discuss Saudi travel requirements.

---

# 21. A Simple Answer Quality Checklist

Before finishing any technical answer, ask yourself:

- Did I explain the underlying concept?
- Did I explain why it matters?
- Did I describe how it works?
- Did I provide a practical example?
- Did I mention trade-offs?
- Did I explain troubleshooting?
- Did I consider security and reliability?
- Did I distinguish actual experience from theoretical knowledge?

**The goal is not to memorize 200 answers. The goal is to demonstrate structured technical thinking, operational judgment, and honest ownership.**
