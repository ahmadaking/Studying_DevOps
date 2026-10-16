
# Pre
انا دخلت short list 

فى الوظيفة دى

**Sr. DevOps Engineer**

## About this Role
 We are seeking an experienced DevOps professional to join an agile team delivering Continuous Integration and Continuous Delivery (CI/CD) solutions. In this role, you will collaborate closely with Solution Architects and Engineering teams to design, implement, integrate, migrate, and optimise cloud-native platforms and infrastructure. The successful candidate will play a key role in Kubernetes, Docker and API platform implementations, support application availability across UNIX and Windows environments, and contribute to technical innovation through proof-of-concepts, automation and continuous improvement initiatives.
 
## What you’ll do
 Evaluate business requirements and provide recommendations on application and platform design.
 Analyse design specifications and validate technical solutions with development stakeholders.
 Collaborate with Solution Architects and Engineering teams to assess new technologies and functionalities, ensuring alignment with business objectives.
 Implement, integrate and support Kubernetes, Docker and APIGEE environments.
 Take ownership of platform migrations and upgrades to new releases.
 Partner with Engineering Leads to plan and execute proof-of-concept initiatives.
 Communicate solution designs and implementation approaches to both technical and non-technical stakeholders.
 Maintain and enhance technical documentation, knowledge repositories and operational procedures.
 Ensure high availability and operational stability of applications and hosted servers across UNIX and Windows platforms.
 Troubleshoot and resolve infrastructure, application and database-related issues.
 Perform technical analysis and incident resolution activities for service requests and production issues.
 Utilise team tools, documentation and knowledge bases to support operational excellence.
 Work with external vendors where required to resolve complex technical challenges.
 
## Who you are
- Bachelor’s degree in Computer Science, Engineering or a related discipline.
 - Experience delivering projects across multiple technical domains with varying levels of complexity.
 - Strong stakeholder management skills with the ability to communicate effectively across organisational and technical boundaries.
 - Ability to understand business requirements and translate them into practical technical solutions.
 - Demonstrated commitment to process improvement, automation and innovation.
 - Strong analytical and troubleshooting capabilities.High attention to detail and commitment to quality.
 - Flexible, proactive and collaborative approach to work.

## Technical Skills & Qualifications

- Proven experience designing end-to-end CI/CD pipelines using tools such as Git, Jenkins and Ansible.
- Experience with Infrastructure as Code technologies, preferably Terraform.
- Hands-on experience with containerisation technologies including Kubernetes and Docker.
- Practical experience with at least one cloud provider such as GCP, AWS or Azure.
- Strong understanding of Linux/UNIX administration.
- Good knowledge of networking concepts including VPC, VPN, TCP/IP, routing, load balancing, DNS and proxy technologies.
- Experience with Jira, Confluence and GitHub.
- Understanding of microservices architecture.
- Experience with Nexus and SonarQube is highly desirable.
- AWS experience is advantageous.
- Knowledge of SSO and enterprise connectivity technologies.
- Software or web development experience is beneficial.
- Experience with Remedy is advantageous.
- ITIL Foundation certification is beneficial.
- Strong understanding of cloud infrastructure, particularly GCP and AWS.
- Good knowledge of DevOps toolchains including Ansible, GitHub and Chef.



## Not a perfect fit?
 Concerned you may not meet every requirement? Vodafone is committed to creating an inclusive workplace where everyone can thrive. If you are excited about this role but your experience does not align exactly with every aspect of the job description, you are encouraged to apply. You may be the right candidate for this or another opportunity, and the recruitment team will support you in exploring where your skills fit best.
 What’s in it for you
 Opportunity to work on modern cloud and containerisation technologies within a large-scale global environment.
 Exposure to end-to-end DevOps practices, CI/CD transformation and platform engineering initiatives.
 Collaboration with cross-functional engineering, architecture and operations teams across international markets.
 Opportunities to contribute to technology innovation, automation and proof-of-concept projects.
 Experience supporting mission-critical applications and large-scale infrastructure platforms.
 
## What’s in it for you
 Advanced cloud platform engineering across GCP, AWS and enterprise environments.
 Modern DevOps methodologies, automation practices and Infrastructure as Code frameworks.
 Enterprise Kubernetes and container orchestration at scale.Platform migration, release management and upgrade strategies.
 Stakeholder management, technical consulting and solution design communication skills.
 Operational excellence, incident management and service reliability practices.
 VOIS Equal Opportunity Employer Commitment
 Vodafone recognises and celebrates the value of diversity in building a workforce that reflects the customers and communities it serves. No form of discrimination is tolerated. This includes, but is not limited to, discrimination based on race, colour, age, veteran status, gender, pregnancy, maternity or parental status, ethnicity, disability, religion or belief, political affiliation, trade union membership, nationality, citizenship, indigenous status, medical condition, HIV status, neurodiversity, social origin, cultural background, marital or civil partnership status, or socio-economic background.
 
## Join Us
 At Vodafone, we’re working hard to build a better future. A more connected, inclusive and sustainable world. As a dynamic global community, it's our human spirit, together with technology, that empowers us to achieve this.
 We challenge and innovate in order to connect people, businesses, and communities across the world. Delighting our customers and earning their loyalty drive us, and we experiment, learn fast and get it done, together.
 With us, you can be truly be yourself and belong, share inspiration, embrace new opportunities, thrive, and make a real difference.

---
---
# Map Schedule

اقتراح الخطة

**Day 1:** Kubernetes fundamentals
**Day 2:** AWS fundamentals المطلوبة للـJD
**Day 3:** CI/CD + Jenkins + Ansible + Terraform
**Day 4:** Networking + Linux + troubleshooting
**Day 5:** Kubernetes scenarios + production questions
**Day 6:** أسئلة Senior/architecture + behavioral
**Day 7:** Mock interview كامل للـVOIS


---
---

## الخطة العامة

هنمشي **أداة بأداة**، لكن كل أداة هنتعلمها على 4 مستويات:

1. **Fundamentals** — الأداة بتعمل إيه وليه.
2. **Architecture** — إزاي بتشتغل من جوه وإزاي بتتصل بباقي الـstack.
3. **Production** — إزاي تستخدمها في بيئة Enterprise حقيقية.
4. **Interview / Senior thinking** — إيه اللي Senior المفروض يعرفه، وإزاي يفكر في المشاكل والـtrade-offs.

والأهم: مش هنتعامل مع الأدوات كجزر منفصلة.

هنبني في دماغك الصورة دي:

```
                         ┌──────────────────────┐
                         │     Stakeholders     │
                         └──────────┬───────────┘
                                    │
                         Business Requirements
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │ Solution Architecture│
                         └──────────┬───────────┘
                                    │
                ┌───────────────────┼───────────────────┐
                │                   │                   │
                ▼                   ▼                   ▼
           Cloud / AWS          Kubernetes          Networking
                │                   │                   │
                └─────────────┬─────┴───────────────────┘
                              │
                              ▼
                     Application Platform
                              │
              ┌───────────────┼────────────────┐
              │               │                │
              ▼               ▼                ▼
           Docker           APIGEE          Databases
              │               │                │
              └───────────────┼────────────────┘
                              │
                              ▼
                    CI/CD + Automation
                              │
              ┌───────────────┼────────────────┐
              ▼               ▼                ▼
            Git            Jenkins          Ansible
                              │
                              ▼
                          Terraform
                              │
                              ▼
                     Observability / Ops
```

---

# الخطة الكاملة

## Phase 0 — Senior DevOps Mental Model

**قبل Kubernetes نفسه.**

مش هنقضي وقت طويل فيها، لكن عايزك تفهم:

- DevOps vs SRE vs Platform Engineering
- Infrastructure vs Platform
- Application vs Infrastructure responsibilities
- Immutable infrastructure
- Infrastructure as Code
- Configuration management
- CI vs CD
- Continuous Delivery vs Continuous Deployment
- High Availability
- Scalability
- Reliability
- Disaster Recovery
- RTO / RPO
- Stateless vs Stateful
- Horizontal vs Vertical scaling
- Single point of failure
- Blast radius
- Observability
- Automation

### سؤال Senior أساسي:

> "You have a production application. How would you design the platform to run it?"

عايزك بعد الخطة تكون قادر تبدأ الإجابة من:

**requirements → architecture → infrastructure → deployment → networking → security → observability → operations.**


---

# Phase 1 — Kubernetes ⭐⭐⭐⭐⭐

وده هيكون أول وأكبر جزء.

مش هنعمله كـCKA course.

هنعمله كـ**Senior DevOps interview preparation**.

## 1. Kubernetes fundamentals

نفهم:

- Why Kubernetes?
- Containers vs Pods
- Cluster
- Control Plane
- Worker Nodes
- API Server
- etcd
- Scheduler
- Controller Manager
- kubelet
- kube-proxy
- Container Runtime

والـflow الأساسي:

```
kubectl
   │
   ▼
API Server
   │
   ├──► Authentication
   ├──► Authorization
   ├──► Admission
   │
   ▼
etcd
   │
   ▼
Controllers
   │
   ▼
Scheduler
   │
   ▼
kubelet
   │
   ▼
Container Runtime
   │
   ▼
Pod
```

مش بس تحفظ الأسماء.

لازم تفهم:

> **What happens when I run `kubectl apply -f deployment.yaml`?**

وده سؤال Senior ممتاز.

---

# 2. Kubernetes Objects

هنمشي واحد واحد:

### Pod

- lifecycle
- restart behavior
- networking
- volumes
- multiple containers
- sidecar pattern

### Deployment

- ReplicaSet
- rolling updates
- rollback
- revision history
- rollout strategy

### ReplicaSet

ليه موجود؟

وليه غالبًا أنت مش بتتعامل معاه مباشرة؟

### StatefulSet

- Stateful workloads
- stable identity
- persistent storage
- ordering

### DaemonSet

مثلاً:

```
Every node:
   node-exporter
   log-agent
   security-agent
```

### Job / CronJob

Batch workloads.

---

# 3. Kubernetes Networking ⭐⭐⭐⭐⭐

دي من أهم الحاجات للمقابلة.

هنفهم:

```
Pod
 │
 │ Pod IP
 ▼
Service
 │
 ├── ClusterIP
 ├── NodePort
 └── LoadBalancer
```

ثم:

- Service discovery
- CoreDNS
- kube-proxy
- CNI
- Pod-to-Pod communication
- Pod-to-Service
- Service-to-Service
- External-to-Service
- Ingress

ثم:

### Ingress

نفهم الفرق بين:

```
Internet
   ↓
Load Balancer
   ↓
Ingress Controller
   ↓
Service
   ↓
Pods
```

وهنربطها بعدين بالـAWS.

---

# 4. Kubernetes Storage

نفهم:

- emptyDir
- hostPath
- PersistentVolume
- PersistentVolumeClaim
- StorageClass
- dynamic provisioning
- CSI
- StatefulSet + storage

والسؤال المهم:

> What happens to my data if the Pod dies?

---

# 5. Configuration & Secrets

- ConfigMap
- Secret
- Environment variables
- mounted configuration
- secret management
- Kubernetes Secret limitations
- external secret systems

وهنا هندخل على:

**Enterprise security mindset.**

---

# 6. Scheduling

دي نقطة بتفرق Junior عن Senior.

نفهم:

- requests
- limits
- QoS classes
- nodeSelector
- node affinity
- pod affinity
- pod anti-affinity
- taints
- tolerations

مثال:

> "I don't want two replicas of the same application on the same node."

إزاي تعملها؟

---

# 7. Health & Reliability

مهمة جدًا:

- Liveness probe
- Readiness probe
- Startup probe

والفرق بينهم.

مثلاً:

```
Startup
   ↓
Application starts
   ↓
Readiness
   ↓
Traffic allowed
   ↓
Liveness
   ↓
Restart if unhealthy
```

ونربطها بالـzero-downtime deployment.

---

# 8. Kubernetes Deployment Strategies

هنفهم:

### Rolling Update

### Recreate

### Blue/Green

### Canary

### Rollback

وبعدين:

**Kubernetes + CI/CD**

---

# 9. Kubernetes Security

على مستوى المقابلة:

- RBAC
- ServiceAccount
- namespaces
- securityContext
- capabilities
- Pod Security
- NetworkPolicy
- Secrets
- image security
- least privilege

مش هدفنا نطلع Security Engineer.

لكن لازم تكون قادر تناقش:

> "How would you secure a production Kubernetes cluster?"

---

# 10. Kubernetes Troubleshooting ⭐⭐⭐⭐⭐

دي هتكون من أهم أجزاء تحضيرك.

مثلاً:

```
Pod → CrashLoopBackOff
```

هنعمل methodology:

```
kubectl get pods
        ↓
kubectl describe pod
        ↓
kubectl logs
        ↓
kubectl logs --previous
        ↓
Events
        ↓
Container
        ↓
Application
```

ونفس الشيء:

- Pending
- ImagePullBackOff
- CrashLoopBackOff
- OOMKilled
- readiness failure
- DNS failure
- Service not reachable
- Ingress 502
- Node NotReady
- high CPU
- high memory
- storage problems

**الهدف إنك ما تبقاش حافظ commands؛ تبقى عندك troubleshooting methodology.**

---

# Phase 2 — Docker

بعد Kubernetes هنرجع Docker من منظور Production.

لأن Kubernetes بدون Docker/container fundamentals هيبقى حفظ.

هنغطي:

- Image
- Container
- Registry
- Dockerfile
- layers
- caching
- multi-stage builds
- networking
- volumes
- container lifecycle
- resource limits
- logging
- security
- root vs non-root
- image optimization
- image scanning

ونربط:

```
Dockerfile
    ↓
Docker Image
    ↓
Registry
    ↓
Kubernetes
    ↓
Pod
```

وده هيستفيد جدًا من مشروع **Customer Portal** اللي شغال عليه بالفعل.

---

# Phase 3 — CI/CD ⭐⭐⭐⭐⭐

الـJD واضح جدًا إنه مهتم بالـCI/CD.

هنبني Pipeline Enterprise:

```
Developer
   ↓
Git
   ↓
Pull Request
   ↓
Build
   ↓
Unit Tests
   ↓
SonarQube
   ↓
Security Scan
   ↓
Docker Build
   ↓
Push Registry
   ↓
Deploy
   ↓
Kubernetes
   ↓
Smoke Tests
   ↓
Production
```

## Jenkins

نفهم:

- Controller / Agent
- Pipeline
- Declarative Pipeline
- Jenkinsfile
- Credentials
- Agents
- Artifacts
- Plugins
- Webhooks
- Shared Libraries
- Parallel stages
- approvals
- deployment strategies

والأهم:

> Why Jenkins instead of GitHub Actions?

مش إجابة:

> "Jenkins is popular."

عايزين **trade-offs**.

---

# Phase 4 — Ansible

هنفهم Ansible كـConfiguration Management / Automation.

- Inventory
- Playbook
- Task
- Module
- Role
- Variables
- Templates
- Handlers
- Idempotency
- Vault
- Dynamic inventory

ثم السؤال:

> Terraform ولا Ansible؟

الإجابة المعمارية:

```
Terraform
    ↓
Infrastructure

Ansible
    ↓
Configuration / Software / OS
```

مع exceptions وtrade-offs.

---

# Phase 5 — Terraform ⭐⭐⭐⭐⭐

ده مهم جدًا للـJD.

هنبني:

```
Terraform
    ↓
Provider
    ↓
Resources
    ↓
Cloud Infrastructure
```

نفهم:

- providers
- resources
- variables
- outputs
- modules
- state
- remote state
- locking
- plan
- apply
- destroy
- drift
- dependency graph
- workspaces
- secrets
- state security

ثم:

> How would you structure Terraform for a large organization?

ودي Senior question.

---

# Phase 6 — Cloud: AWS

مش هنعمل AWS certification course.

هنركز على **الـAWS knowledge التي تخدم الـJD**.

## Core

- Regions
- Availability Zones
- VPC
- Subnets
- Route Tables
- Internet Gateway
- NAT Gateway
- Security Groups
- NACLs
- IAM

ثم:

- EC2
- Load Balancer
- Auto Scaling
- S3
- RDS
- CloudWatch
- ECR
- ECS/EKS

خصوصًا:

### VPC architecture

```
                    Internet
                       │
                       ▼
                Internet Gateway
                       │
              ┌────────┴────────┐
              │                 │
        Public Subnet      Public Subnet
              │                 │
             ALB               NAT
              │                 │
              └───────┬─────────┘
                      │
                Private Subnets
                      │
                ┌─────┴─────┐
                │           │
              App          DB
```

وده مهم جدًا للمقابلة.

---

# Phase 7 — GCP

الـJD ذكر GCP بوضوح.

مش هنغرق فيها.

هنفهم mapping:

```
AWS              GCP

VPC          →   VPC
EC2          →   Compute Engine
S3           →   Cloud Storage
EKS          →   GKE
IAM          →   IAM
CloudWatch   →   Cloud Monitoring
ECR          →   Artifact Registry
```

والهدف:

**Cloud-agnostic thinking.**

Senior DevOps مش AWS button pusher.

---

# Phase 8 — Networking ⭐⭐⭐⭐⭐

دي من أهم نقاط الـJD.

هنراجع:

### TCP/IP

- TCP vs UDP
- 3-way handshake
- ports
- sockets

### DNS

```
Client
 ↓
DNS
 ↓
IP
 ↓
Load Balancer
```

- A
- AAAA
- CNAME
- TTL
- recursive resolver
- authoritative DNS

### HTTP/HTTPS

- HTTP methods
- status codes
- headers
- TLS
- certificates

### Load Balancing

- L4
- L7
- reverse proxy
- health checks
- algorithms

### Routing

- default gateway
- routes
- NAT
- CIDR
- private/public IP

### VPN

- site-to-site
- client VPN
- enterprise connectivity

### Proxy

- forward proxy
- reverse proxy

وهنا هنربط بخبرتك الحالية في **Nginx**.

---

# Phase 9 — Linux / UNIX ⭐⭐⭐⭐

بما إنك عندك production Linux experience بالفعل، مش هبدأ معاك من:

```
ls
cd
pwd
```

هنركز على Senior troubleshooting.

- processes
- systemd
- memory
- CPU
- I/O
- filesystem
- networking
- logs
- permissions
- users/groups
- signals
- sockets
- ports
- DNS
- disk
- load average

ونستخدم:

```
top
htop
ps
ss
lsof
vmstat
iostat
df
du
journalctl
systemctl
strace
tcpdump
curl
dig
```

والأهم:

**كيف تفكر في incident.**

---

# Phase 10 — API Platform / APIGEE ⭐⭐⭐⭐

ودي نقطة أنا شايفها مهمة جدًا في الوظيفة دي.

لأنهم ذكروا:

> Kubernetes, Docker and API platform implementations

و:

> APIGEE

هنفهم:

```
Client
   ↓
API Gateway / APIGEE
   ↓
Authentication
   ↓
Rate Limiting
   ↓
Routing
   ↓
Backend
   ↓
Kubernetes Service
   ↓
Pod
```

ونفهم:

- API Gateway
- API proxy
- policies
- authentication
- authorization
- OAuth
- rate limiting
- quotas
- traffic management
- API lifecycle
- monitoring
- analytics

مش مطلوب تبقى APIGEE specialist غالبًا.

لكن مطلوب تفهم **API platform architecture**.

---

# Phase 11 — Nexus + SonarQube

هنا هنفهم دورهم داخل الـpipeline:

```
Git
 ↓
Jenkins
 ↓
Build
 ↓
SonarQube
 ↓
Artifact
 ↓
Nexus
 ↓
Deployment
```

### SonarQube

Code quality / static analysis.

### Nexus

Artifact repository.

وهنا هنفرق بين:

- source repository
- artifact repository
- container registry

---

# Phase 12 — Microservices

الـJD بيقول صراحة:

> Understanding of microservices architecture

هنفهم:

- service boundaries
- service discovery
- API gateway
- synchronous vs asynchronous
- REST
- messaging
- distributed transactions
- retries
- timeouts
- circuit breakers
- eventual consistency
- observability

والأهم:

**ليه Kubernetes مفيد جدًا مع microservices؟**

---

# Phase 13 — Enterprise / Architecture ⭐⭐⭐⭐⭐

دي المرحلة اللي هتحول التحضير من **Mid-level** إلى **Senior**.

هنحل scenarios.

مثلاً:

### Scenario 1

> Design a highly available Kubernetes platform for a banking application.

### Scenario 2

> Your application receives 10x traffic suddenly. What happens?

### Scenario 3

> A production deployment causes 30% errors. What do you do?

### Scenario 4

> How would you migrate a legacy application to Kubernetes?

### Scenario 5

> How would you migrate infrastructure from one cloud to another?

### Scenario 6

> How do you achieve zero-downtime deployment?

### Scenario 7

> How do you secure CI/CD?

### Scenario 8

> How would you design disaster recovery?

### Scenario 9

> Kubernetes cluster is healthy but application is unavailable. How do you investigate?

### Scenario 10

> Developers want production access. How do you handle it?

---

# Phase 14 — Senior Behavioral / Stakeholder Management

الـJD عنده تركيز واضح على:

> Stakeholder management

> Solution Architects

> Engineering Leads

> Technical and non-technical stakeholders

فهنجهز:

### STAR stories

من خبرتك الحقيقية، مثل:

- Production incident
- Automation
- Backup problem
- Performance issue
- Migration
- Security improvement
- CI/CD improvement
- Infrastructure redesign
- Difficult stakeholder
- Failure / mistake
- Technical decision

والأهم:

**مش هخليك تحفظ HR answers.**

هنطلع من خبرتك أنت قصص حقيقية.

---

# Phase 15 — Final Mock Interview

هنعمل Mock كامل كأننا VOIS.

### Round 1 — Technical fundamentals

20–30 سؤال.

### Round 2 — Kubernetes

Scenarios + troubleshooting.

### Round 3 — Cloud

AWS/GCP.

### Round 4 — CI/CD

Jenkins/Ansible/Terraform.

### Round 5 — Networking/Linux

Troubleshooting.

### Round 6 — Architecture

System/platform design.

### Round 7 — Behavioral

Senior stakeholder questions.

وفي الآخر أديك:

```
Kubernetes       8/10
AWS              6/10
Networking       8/10
Linux            9/10
CI/CD            7/10
Terraform        6/10
Architecture     7/10
Communication    8/10
```

ونعرف أين نركز قبل المقابلة.

---

# لكن الأهم: ترتيب المذاكرة

أنا **مش** عايز نمشي بالترتيب التقليدي:

> Kubernetes → Docker → Jenkins → Terraform → AWS...

لأن ده ممكن يخليك تعرف tools كتير لكن ماتعرفش تربطهم.

هنمشي كده:

```
                    SENIOR DEVOPS
                          │
             ┌────────────┴────────────┐
             │                         │
        PLATFORM                  DELIVERY
             │                         │
       Kubernetes                  CI/CD
             │                         │
          Docker              Jenkins/Ansible
             │                         │
        Networking             Terraform
             │                         │
        Cloud AWS/GCP          Git/Nexus
             │                         │
          Security              SonarQube
             │                         │
             └────────────┬────────────┘
                          │
                   OPERATIONS
                          │
              Linux / Monitoring
                          │
                   Troubleshooting
                          │
                     Architecture
```

---

# ترتيب الأدوات التي سأشرحها لك

وبما إنك قلت:

> **هندا باداة**

فأنا أقترح نمشي بالترتيب ده:

|#|Topic|Priority|
|---|---|---|
|**1**|Kubernetes|🔴 Critical|
|**2**|Docker|🔴 Critical|
|**3**|AWS|🔴 Critical|
|**4**|Networking|🔴 Critical|
|**5**|Jenkins / CI/CD|🔴 Critical|
|**6**|Terraform|🔴 Critical|
|**7**|Ansible|🟠 High|
|**8**|Linux/UNIX|🟠 High|
|**9**|APIGEE / API Platform|🟠 High|
|**10**|Microservices|🟠 High|
|**11**|Nexus / SonarQube|🟡 Medium|
|**12**|GCP|🟡 Medium|
|**13**|Security|🟠 High|
|**14**|Architecture|🔴 Critical|
|**15**|Behavioral|🔴 Critical|

**لكن Kubernetes هنأخده بأكبر عمق.**

---

# شكل درس Kubernetes نفسه

لما نبدأ Kubernetes، مش هقولك:

> Pod هو أصغر وحدة deployable في Kubernetes...

ونمشي حفظ.

كل موضوع هيكون بالشكل ده:

### 1. المشكلة

**ليه Kubernetes احتاج يعمل كده؟**

### 2. Concept

إيه الفكرة؟

### 3. Architecture

إيه اللي بيحصل جوه؟

### 4. YAML

مثال حقيقي.

### 5. Hands-on

أوامر فعلية.

### 6. Production

إزاي يستخدم في شركة كبيرة؟

### 7. Failure scenarios

إيه اللي ممكن يكسر؟

### 8. Troubleshooting

إزاي تكتشف المشكلة؟

### 9. Senior questions

أسئلة المقابلة.

### 10. Architecture decisions

**ليه أستخدم A بدل B؟**

---

## مثال

مش هشرح لك Deployment كده فقط:

> Deployment manages ReplicaSets.

لكن هنبدأ من المشكلة:

```
I have 10 application instances.

One dies.

Who creates another one?
```

ثم:

```
Deployment
     ↓
ReplicaSet
     ↓
Pods
```

وبعدين:

> Why not manage Pods directly?

وبعدين:

> What happens during an update?

وبعدين:

```
v1
 ↓
v2

Pod v1 ──┐
Pod v1 ──┤
          ├── Rolling Update
Pod v2 ──┤
Pod v2 ──┘
```

وبعدين:

> What if v2 is broken?

ثم rollback.

ثم:

> How do you make this zero-downtime?

ثم readiness probes.

ثم:

> How would you implement Canary?

وهكذا.

**ده المستوى اللي عايزه لك.**

---

# ونقطة مهمة جدًا بخصوص الـSenior

أنا مش عايزك تدخل المقابلة وتقول:

> "I know Kubernetes."

أنا عايزك تقدر تقول:

> "Given these requirements, I would choose this architecture because..."

وده الفرق الحقيقي.

مثلاً لو سألوك:

> **Why Kubernetes?**

إجابة Junior:

> "Because it orchestrates containers."

إجابة أقوى:

> "Kubernetes provides a declarative control plane for scheduling and managing containerized workloads, while giving us mechanisms for service discovery, self-healing, rolling deployments, scaling and workload isolation. Whether we should use it, however, depends on operational complexity, team maturity and workload requirements."

**دي عقلية Senior.**

---

# وبالمناسبة: أنت عندك ميزة مهمة

أنت أصلًا عندك production experience في:

- Linux
- Nginx
- PostgreSQL
- Docker
- GitHub Actions
- cloud infrastructure
- backups
- monitoring
- production troubleshooting
- automation

فإحنا **مش بنبدأ من الصفر**.

المشكلة الأساسية عندك بالنسبة للـJD هي إننا محتاجين نعمل:

```
Your current experience
        +
Kubernetes
        +
Cloud
        +
Terraform
        +
Enterprise CI/CD
        +
Architecture
        ↓
Senior DevOps profile
```

وعشان كده أنا شايف إن **أول حاجة نبدأ بها فعلًا هي Kubernetes**، لكن هنربطه من البداية بـDocker + Networking + Cloud + CI/CD، بدل ما نتعلمه isolated.

**والـKubernetes portion نفسه أقترح نقسمه إلى حوالي 10 دروس متتابعة**، من architecture والـcontrol plane لحد troubleshooting وproduction architecture، وبعد كل 2–3 دروس أديك مجموعة أسئلة interview ونختبر فهمك قبل ما نكمل.