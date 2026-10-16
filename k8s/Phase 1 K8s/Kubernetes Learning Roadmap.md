# Kubernetes Learning Roadmap

## Goal: Senior DevOps / SRE Job Readiness

### الهدف الرئيسي

الهدف من هذا المسار ليس دراسة Kubernetes بشكل أكاديمي فقط، وليس الحصول على CKA فقط.

الهدف الأساسي هو:

> **الوصول إلى مستوى عملي وفكري يؤهلني للعمل كـ Senior DevOps / SRE / Platform Engineer في بيئات Cloud-Native وEnterprise، مع القدرة على تصميم وتشغيل واستكشاف أخطاء Kubernetes environments.**

لذلك ترتيب الدراسة سيكون مبنيًا على:

1. فهم Kubernetes Architecture.
    
2. القدرة على تشغيل وإدارة Workloads.
    
3. فهم Networking وStorage وScheduling.
    
4. Troubleshooting عملي قوي.
    
5. Security وObservability.
    
6. ربط Kubernetes مع CI/CD وCloud وTerraform وDocker وGitOps.
    
7. الاستعداد لأسئلة Senior DevOps / Architecture interviews.
    
8. بعد بناء الأساس العملي، التعمق في Kubernetes internals.
    




```
Kubernetes — Senior DevOps / SRE Roadmap
│
├── 1. Kubernetes Fundamentals ⭐⭐⭐
│   │
│   ├── Kubernetes Architecture ⭐⭐⭐
│   │   ├── Kubernetes Control Plane
│   │   ├── kube-apiserver
│   │   ├── etcd
│   │   ├── kube-scheduler
│   │   ├── kube-controller-manager
│   │   ├── kubelet
│   │   ├── kube-proxy
│   │   ├── Container Runtime
│   │   ├── Kubernetes API
│   │   ├── Desired State vs Actual State
│   │   └── Reconciliation Concept
│   │
│   ├── Core Objects ⭐⭐⭐
│   │   ├── Pod
│   │   ├── ReplicaSet
│   │   ├── Deployment
│   │   ├── Service
│   │   ├── Namespace
│   │   ├── Labels
│   │   ├── Selectors
│   │   ├── ConfigMap
│   │   └── Secret
│   │
│   ├── Workloads ⭐⭐⭐
│   │   ├── Deployment
│   │   ├── ReplicaSet
│   │   ├── StatefulSet
│   │   ├── DaemonSet
│   │   ├── Job
│   │   └── CronJob
│   │
│   ├── Networking ⭐⭐⭐⭐⭐
│   │   ├── Kubernetes Networking Model
│   │   ├── Pod Networking
│   │   ├── Node-to-Pod Communication
│   │   ├── Pod-to-Pod Communication
│   │   ├── CNI Concept
│   │   ├── Service
│   │   ├── ClusterIP
│   │   ├── NodePort
│   │   ├── LoadBalancer
│   │   ├── ExternalName
│   │   ├── kube-proxy
│   │   ├── Service Discovery
│   │   ├── CoreDNS
│   │   ├── Kubernetes DNS
│   │   ├── Ingress
│   │   ├── Ingress Controller
│   │   └── NetworkPolicy
│   │
│   ├── Storage ⭐⭐⭐
│   │   ├── Volumes
│   │   ├── emptyDir
│   │   ├── PersistentVolume (PV)
│   │   ├── PersistentVolumeClaim (PVC)
│   │   ├── StorageClass
│   │   ├── Dynamic Provisioning
│   │   ├── Static Provisioning
│   │   └── CSI Concept
│   │
│   ├── Scheduling ⭐⭐⭐⭐
│   │   ├── kube-scheduler
│   │   ├── Scheduling Lifecycle
│   │   ├── Resource Requests
│   │   ├── Resource Limits
│   │   ├── QoS Classes
│   │   ├── nodeSelector
│   │   ├── Node Labels
│   │   ├── Node Affinity
│   │   ├── Pod Affinity
│   │   ├── Pod Anti-Affinity
│   │   ├── Taints
│   │   └── Tolerations
│   │
│   ├── Configuration ⭐⭐⭐
│   │   ├── ConfigMap
│   │   ├── Secret
│   │   ├── Environment Variables
│   │   ├── Config Files
│   │   └── Configuration Injection
│   │
│   ├── Security ⭐⭐⭐⭐
│   │   ├── Authentication
│   │   ├── Authorization
│   │   ├── ServiceAccount
│   │   ├── RBAC
│   │   ├── Role
│   │   ├── ClusterRole
│   │   ├── RoleBinding
│   │   ├── ClusterRoleBinding
│   │   ├── SecurityContext
│   │   ├── runAsUser
│   │   ├── runAsNonRoot
│   │   ├── Linux Capabilities
│   │   ├── Privilege Escalation
│   │   └── NetworkPolicy
│   │
│   └── Application Health ⭐⭐⭐
│       ├── Liveness Probe
│       ├── Readiness Probe
│       ├── Startup Probe
│       ├── Container Restart Behavior
│       └── HPA
│
│
├── 2. Kubernetes Observability ⭐⭐⭐⭐
│   │
│   ├── Logs
│   │   ├── kubectl logs
│   │   ├── Multi-container Pod logs
│   │   └── Previous container logs
│   │
│   ├── Events
│   │   ├── kubectl get events
│   │   └── Event-driven troubleshooting
│   │
│   ├── Metrics
│   │   ├── kubectl top
│   │   ├── CPU
│   │   ├── Memory
│   │   └── Resource utilization
│   │
│   └── Health & Monitoring
│       ├── Application Health
│       ├── Node Health
│       ├── Pod Health
│       └── Basic Monitoring Architecture
│
│
├── 3. Kubernetes Administration ⭐⭐⭐⭐
│   │
│   ├── Cluster Administration
│   │   ├── Control Plane
│   │   ├── Worker Nodes
│   │   ├── kubelet
│   │   ├── Container Runtime
│   │   ├── kubeconfig
│   │   └── Certificates
│   │
│   ├── Node Management
│   │   ├── Node Lifecycle
│   │   ├── cordon
│   │   ├── drain
│   │   ├── uncordon
│   │   ├── Node NotReady
│   │   └── kubelet Troubleshooting
│   │
│   ├── Cluster Maintenance
│   │   ├── Cluster Health
│   │   ├── Component Health
│   │   ├── Resource Capacity
│   │   └── Maintenance Operations
│   │
│   ├── Kubernetes Upgrade
│   │   ├── Version Compatibility
│   │   ├── Control Plane Upgrade
│   │   ├── Worker Node Upgrade
│   │   ├── kubeadm
│   │   └── Upgrade Strategy
│   │
│   └── Backup & Restore
│       ├── etcd Backup
│       ├── etcd Restore
│       ├── Cluster State
│       ├── Application Data
│       └── Disaster Recovery
│
│
├── 4. Kubernetes Troubleshooting ⭐⭐⭐⭐⭐
│   │
│   ├── General Troubleshooting
│   │   ├── kubectl get
│   │   ├── kubectl describe
│   │   ├── kubectl logs
│   │   ├── kubectl exec
│   │   ├── kubectl get events
│   │   └── kubectl explain
│   │
│   ├── Pod Troubleshooting
│   │   ├── Pending
│   │   ├── CrashLoopBackOff
│   │   ├── ImagePullBackOff
│   │   ├── ErrImagePull
│   │   ├── OOMKilled
│   │   └── ContainerCreating
│   │
│   ├── Deployment Troubleshooting
│   │   ├── Failed Rollout
│   │   ├── Replica Mismatch
│   │   ├── Failed Update
│   │   ├── Rollback
│   │   └── Revision Problems
│   │
│   ├── Networking Troubleshooting
│   │   ├── Service has no Endpoints
│   │   ├── Selector Mismatch
│   │   ├── DNS Failure
│   │   ├── Pod-to-Pod Failure
│   │   ├── Pod-to-Service Failure
│   │   ├── Ingress Failure
│   │   ├── NodePort Failure
│   │   ├── LoadBalancer Failure
│   │   └── NetworkPolicy Blocking Traffic
│   │
│   ├── Storage Troubleshooting
│   │   ├── PVC Pending
│   │   ├── PV Problems
│   │   ├── Mount Failures
│   │   ├── StorageClass Problems
│   │   ├── Permission Problems
│   │   └── CSI Problems
│   │
│   ├── Scheduling Troubleshooting
│   │   ├── Insufficient CPU
│   │   ├── Insufficient Memory
│   │   ├── nodeSelector Mismatch
│   │   ├── Affinity Mismatch
│   │   ├── Taint / Toleration Problems
│   │   └── Node NotReady
│   │
│   └── Application Troubleshooting
│       ├── DNS
│       ├── Load Balancer
│       ├── Ingress
│       ├── Service
│       ├── Pod
│       ├── Container
│       ├── Application
│       └── Database
│
│
├── 5. Production Kubernetes Architecture ⭐⭐⭐⭐⭐
│   │
│   ├── High Availability
│   │   ├── HA Control Plane
│   │   ├── Multiple Worker Nodes
│   │   └── Failure Domains
│   │
│   ├── Multi-AZ Architecture
│   │
│   ├── Load Balancing
│   │
│   ├── Ingress Architecture
│   │
│   ├── Networking Architecture
│   │
│   ├── Storage Architecture
│   │
│   ├── Security Architecture
│   │
│   ├── Observability Architecture
│   │
│   ├── Capacity Planning
│   │
│   ├── Disaster Recovery
│   │
│   ├── Backup Strategy
│   │
│   └── Production Design Scenarios
│
│
├── 6. Kubernetes + DevOps Toolchain ⭐⭐⭐⭐⭐
│   │
│   ├── Kubernetes + Docker
│   │   ├── Container Images
│   │   ├── Dockerfile
│   │   ├── Multi-stage Builds
│   │   ├── Image Optimization
│   │   ├── Container Security
│   │   └── Container Registry
│   │
│   ├── Kubernetes + CI/CD
│   │   ├── Git
│   │   ├── Jenkins
│   │   ├── GitHub Actions
│   │   ├── Build
│   │   ├── Test
│   │   ├── Docker Image
│   │   ├── Registry
│   │   ├── Deployment
│   │   └── Rollback
│   │
│   ├── Kubernetes + Terraform
│   │   ├── Infrastructure as Code
│   │   ├── Terraform State
│   │   ├── Remote State
│   │   ├── Modules
│   │   ├── Dependencies
│   │   └── Drift
│   │
│   └── Kubernetes + GitOps
│       ├── GitOps Principles
│       ├── Argo CD
│       ├── Desired State
│       ├── Sync
│       ├── Drift Detection
│       ├── Rollback
│       └── Environment Promotion
│
│
├── 7. Kubernetes + Cloud ⭐⭐⭐⭐⭐
│   │
│   ├── AWS Fundamentals
│   │   ├── VPC
│   │   ├── Subnets
│   │   ├── Route Tables
│   │   ├── Internet Gateway
│   │   ├── NAT Gateway
│   │   ├── Security Groups
│   │   ├── IAM
│   │   ├── EC2
│   │   ├── Load Balancers
│   │   ├── ECR
│   │   ├── S3
│   │   └── CloudWatch
│   │
│   └── EKS
│       ├── EKS Architecture
│       ├── Control Plane
│       ├── Worker Nodes
│       ├── Networking
│       ├── IAM Integration
│       ├── Load Balancers
│       └── EKS Troubleshooting
│
│
├── 8. CKA Preparation ⭐⭐⭐⭐
│   │
│   ├── kubectl Speed
│   │
│   ├── Imperative Commands
│   │
│   ├── YAML Manipulation
│   │
│   ├── Resource Creation
│   │
│   ├── Cluster Operations
│   │
│   ├── Node Operations
│   │
│   ├── Timed Labs
│   │
│   ├── Troubleshooting Labs
│   │
│   └── Mock Exams
│
│
├── 9. Senior DevOps Interview Preparation ⭐⭐⭐⭐⭐
│   │
│   ├── Kubernetes Architecture Questions
│   │
│   ├── Networking Scenarios
│   │
│   ├── Storage Scenarios
│   │
│   ├── Scheduling Scenarios
│   │
│   ├── Security Scenarios
│   │
│   ├── Troubleshooting Scenarios
│   │
│   ├── Production Architecture
│   │
│   ├── CI/CD Architecture
│   │
│   ├── Cloud Architecture
│   │
│   ├── Trade-offs & Design Decisions
│   │
│   └── Full Mock Interviews
│
│
└── 10. Advanced Kubernetes Internals
    │
    ├── Controllers
    │   ├── Controller Pattern
    │   ├── Reconciliation Loop
    │   ├── Desired State
    │   └── Actual State
    │
    ├── Kubernetes API Internals
    │   ├── API Server
    │   ├── Authentication
    │   ├── Authorization
    │   ├── Admission
    │   └── API Objects
    │
    ├── Informers
    │   ├── Watch
    │   ├── Informer
    │   ├── SharedInformer
    │   └── Local Cache
    │
    ├── Workqueues
    │   ├── Event Processing
    │   ├── Retry
    │   ├── Rate Limiting
    │   └── Controller Workflows
    │
    ├── CRD
    │   ├── Custom Resource Definition
    │   ├── Custom Resource
    │   └── Kubernetes API Extension
    │
    ├── Operators
    │   ├── Operator Pattern
    │   ├── Controller + CRD
    │   └── Domain-specific Automation
    │
    ├── client-go
    │   ├── Kubernetes API Client
    │   ├── Informers
    │   ├── Controllers
    │   └── Workqueues
    │
    ├── Custom Controllers
    │   ├── Watch
    │   ├── Reconcile
    │   ├── Desired State
    │   └── Actual State
    │
    ├── Kubernetes Source Code
    │   ├── API Server
    │   ├── Scheduler
    │   ├── Controller Manager
    │   ├── Kubelet
    │   └── kube-proxy
    │
    └── Distributed Systems
        ├── Consensus
        ├── Leader Election
        ├── Replication
        ├── Failure Detection
        ├── Eventual Consistency
        ├── Control Loops
        ├── Distributed State
        └── Availability / Partition Trade-offs
```

### ترتيبنا الفعلي في المذاكرة

مش هنمشي على الـ Tree من أولها لآخرها بشكل أعمى. **المسار التنفيذي الحالي** هو:

```
L1 Architecture                  ✅ DONE
       ↓
L2 Pod                           ✅ DONE
       ↓
L3 ReplicaSet + Deployment       ✅ DONE
       ↓
L4 Service + Service Discovery   ← NEXT
       ↓
L5 Namespace + Labels/Selectors
       ↓
L6 ConfigMap + Secrets
       ↓
L7 Kubernetes Networking
       ↓
L8 Service Types
       ↓
L9 CoreDNS
       ↓
L10 Ingress
       ↓
Storage
       ↓
Workloads
       ↓
Scheduling
       ↓
Security
       ↓
Observability
       ↓
Troubleshooting
       ↓
Administration
       ↓
Production Architecture
       ↓
CI/CD + Docker + Terraform + AWS
       ↓
GitOps / Argo CD
       ↓
Senior Interview
       ↓
CKA Labs
       ↓
Advanced Internals
```

والنقطة المهمة: **Troubleshooting مش هنأجله تمامًا لآخر الخطة**. كلما أخذنا Object جديد، هنعمل له troubleshooting scenarios صغيرة، ثم في المرحلة الخاصة بالتشخيص نجمع كل ده في سيناريوهات end-to-end.

---

# Phase 1 — Kubernetes Fundamentals

## L1 — Kubernetes Architecture ⭐⭐⭐

- Kubernetes architecture
    
- Control Plane
    
- kube-apiserver
    
- etcd
    
- kube-scheduler
    
- kube-controller-manager
    
- kubelet
    
- kube-proxy
    
- Container Runtime
    
- Declarative configuration
    
- Desired State vs Actual State
    
- Controllers / Reconciliation concept
    

### الهدف

فهم:

```text
kubectl
   ↓
kube-apiserver
   ↓
Cluster State
   ↓
Controllers / Scheduler
   ↓
Nodes
   ↓
Pods
   ↓
Containers
```

**Status: DONE**

---

# L2 — Pod ⭐⭐⭐

- Pod concept
    
- Pod lifecycle
    
- Containers inside a Pod
    
- Shared network namespace
    
- localhost between containers
    
- Pod IP
    
- Ephemeral nature of Pods
    
- `kubectl get`
    
- `kubectl describe`
    
- `kubectl logs`
    
- `kubectl exec`
    
- Pod troubleshooting basics
    

### Mental Model

```text
Pod
├── Container
├── Container
├── Shared Network Namespace
├── Shared Volumes
└── Pod IP
```

**Status: DONE**

---

# L3 — Deployment + ReplicaSet ⭐⭐⭐

- ReplicaSet
- Deployment
- Desired replicas
- Self-healing
- Scaling
- Rolling Updates
- Rollback
- Revision history
- `maxUnavailable`
- `maxSurge`
    

### Mental Model

```text
Deployment
      ↓
ReplicaSet
      ↓
Pods
      ↓
Containers
```

Important distinction:

```text
Deployment
    = manages application versions / rollouts

ReplicaSet
    = maintains desired number of Pods

Scheduler
    = decides which Node should run a Pod

kubelet
    = makes the Pod actually run on the Node
```

**Status: DONE**

---

# L4 — Service + Service Discovery ⭐⭐⭐

- Why Services exist
    
- Pod IP instability
    
- Service abstraction
    
- Labels / Selectors
    
- Service → Pods relationship
    
- Stable virtual endpoint
    
- Endpoints / EndpointSlices concept
    
- Basic service discovery
    

### Core Problem

```text
Pod A
Pod B
Pod C

IPs can change
      ↓
Clients should NOT depend on Pod IPs
      ↓
Service
      ↓
Stable access to Pods
```

**Next Lesson**

---

# L5 — Namespace + Labels + Selectors ⭐⭐⭐

- Namespaces
    
- Labels
    
- Selectors
    
- Resource organization
    
- Environment separation
    
- Team/application separation
    
- How Kubernetes controllers use selectors
    

---

# L6 — ConfigMap + Secrets ⭐⭐⭐

- Configuration separation
    
- ConfigMap
    
- Secret
    
- Environment variables
    
- Mounted configuration
    
- Secret limitations
    
- Secret vs external secret management
    
- Production considerations
    

---

# Phase 2 — Kubernetes Networking

# L7 — Kubernetes Networking Fundamentals ⭐⭐⭐

- Pod networking model
    
- Pod-to-Pod communication
    
- Node-to-Pod communication
    
- Cluster networking
    
- CNI concept
    
- Network namespace
    
- Basic routing concepts
    

---

# L8 — Service Types ⭐⭐⭐

- ClusterIP
    
- NodePort
    
- LoadBalancer
    
- ExternalName
    
- Service traffic flow
    
- kube-proxy concept
    
- Service load balancing
    

---

# L9 — Kubernetes DNS / CoreDNS ⭐⭐⭐

- Service DNS
    
- Pod DNS
    
- Namespace-aware DNS
    
- CoreDNS
    
- Service discovery through DNS
    
- DNS troubleshooting
    

---

# L10 — Ingress ⭐⭐⭐

- Ingress concept
    
- Ingress Controller
    
- HTTP/HTTPS routing
    
- Host-based routing
    
- Path-based routing
    
- TLS termination
    
- Nginx Ingress concept
    
- Ingress troubleshooting
    

---

# Phase 3 — Kubernetes Storage

# L11 — Volumes ⭐⭐⭐

- Container filesystem
    
- Pod volumes
    
- `emptyDir`
    
- Persistent storage concept
    
- Volume lifecycle
    

---

# L12 — PersistentVolume / PersistentVolumeClaim ⭐⭐⭐

- PV
    
- PVC
    
- Binding
    
- Access Modes
    
- Storage lifecycle
    
- Dynamic vs static provisioning
    

Mental model:

```text
Application
    ↓
PVC
    ↓
PV
    ↓
Storage
```

---

# L13 — StorageClass ⭐⭐⭐

- Dynamic provisioning
    
- StorageClass
    
- CSI concept
    
- Cloud storage integration
    
- Storage troubleshooting
    

---

# Phase 4 — Workloads & Scheduling

# L14 — Jobs / CronJobs ⭐⭐⭐

- Jobs
    
- Completion
    
- Parallelism
    
- CronJobs
    
- Scheduled workloads
    
- Failure handling
    

---

# L15 — DaemonSet ⭐⭐⭐

- DaemonSet concept
    
- One Pod per Node
    
- Logging agents
    
- Monitoring agents
    
- Node-level workloads
    

---

# L16 — StatefulSet ⭐⭐⭐

- Stateful workloads
    
- Stable identity
    
- Stable network identity
    
- Persistent storage
    
- Ordered deployment
    
- StatefulSet vs Deployment
    

---

# L17 — Scheduling ⭐⭐⭐

- Scheduler
    
- Scheduling lifecycle
    
- Node resources
    
- Scheduling constraints
    
- Pending Pods
    
- Why a Pod cannot be scheduled
    

---

# L18 — Requests / Limits / QoS ⭐⭐⭐

- CPU requests
    
- Memory requests
    
- CPU limits
    
- Memory limits
    
- QoS classes
    
- OOMKilled
    
- Resource pressure
    
- Scheduling impact
    

---

# L19 — nodeSelector ⭐⭐⭐

- Basic node selection
    
- Node labels
    
- Workload placement
    

---

# L20 — Affinity / Anti-Affinity ⭐⭐⭐

- Node affinity
    
- Pod affinity
    
- Pod anti-affinity
    
- Required vs preferred rules
    
- Production placement scenarios
    

---

# L21 — Taints / Tolerations ⭐⭐⭐

- Taints
    
- Tolerations
    
- Dedicated nodes
    
- Scheduling exclusions
    
- Production use cases
    

---

# Phase 5 — Application Health & Security

# L22 — Probes ⭐⭐⭐

- Liveness Probe
    
- Readiness Probe
    
- Startup Probe
    
- Health checking
    
- Traffic removal through readiness
    
- Restart behavior through liveness
    

Important Senior concept:

```text
Liveness
    = Should Kubernetes restart the container?

Readiness
    = Should the Service send traffic to this Pod?

Startup
    = Has the application finished starting?
```

---

# L23 — HPA ⭐⭐⭐

- Horizontal Pod Autoscaler
    
- CPU / Memory scaling
    
- Metrics
    
- Scaling behavior
    
- HPA troubleshooting
    

---

# L24 — Resource Management ⭐⭐⭐

- Resource requests
    
- Resource limits
    
- QoS
    
- Resource pressure
    
- Capacity planning
    
- Overcommitment
    

---

# L25 — ServiceAccounts ⭐⭐⭐

- Service identity
    
- Pod identity
    
- ServiceAccount usage
    
- Authentication to Kubernetes API
    

---

# L26 — RBAC ⭐⭐⭐⭐

- Role
    
- ClusterRole
    
- RoleBinding
    
- ClusterRoleBinding
    
- Least privilege
    
- Authentication vs Authorization
    

Mental model:

```text
Who?
 ↓
ServiceAccount / User
 ↓
What?
 ↓
Role
 ↓
Binding
 ↓
What is allowed?
```

---

# L27 — SecurityContext ⭐⭐⭐

- runAsUser
    
- runAsNonRoot
    
- Capabilities
    
- Privilege escalation
    
- Filesystem permissions
    
- Container security
    

---

# L28 — NetworkPolicy ⭐⭐⭐

- NetworkPolicy
    
- Ingress rules
    
- Egress rules
    
- Default deny
    
- Pod isolation
    
- Microservices security
    

---

# Phase 6 — Observability

# L29 — Kubernetes Observability ⭐⭐⭐

- Logs
    
- Events
    
- Metrics
    
- Health
    
- Resource usage
    
- Application vs infrastructure observability
    

---

# L30 — Logs / Events / Metrics ⭐⭐⭐⭐

Essential commands:

```bash
kubectl logs
kubectl describe
kubectl get events
kubectl top
kubectl get pods
kubectl get nodes
```

Understand how to move from:

```text
Symptom
   ↓
Evidence
   ↓
Hypothesis
   ↓
Test
   ↓
Root Cause
   ↓
Fix
```

---

# Phase 7 — Kubernetes Troubleshooting

## L31 — General Troubleshooting ⭐⭐⭐⭐⭐

This is one of the highest-priority areas.

Learn to troubleshoot:

- Pod not starting
    
- CrashLoopBackOff
    
- ImagePullBackOff
    
- Pending Pods
    
- Failed deployments
    
- Replica mismatch
    
- Readiness failures
    
- Liveness failures
    
- ConfigMap problems
    
- Secret problems
    
- Permission problems
    

---

# L32 — Networking Troubleshooting ⭐⭐⭐⭐⭐

- Service has no endpoints
    
- Selector mismatch
    
- DNS failure
    
- Pod cannot reach Service
    
- Pod cannot reach another Pod
    
- Ingress failure
    
- NetworkPolicy blocking traffic
    
- NodePort problems
    
- LoadBalancer problems
    

---

# L33 — Storage Troubleshooting ⭐⭐⭐⭐

- PVC Pending
    
- PV problems
    
- Mount failures
    
- StorageClass problems
    
- Permission problems
    
- CSI problems
    

---

# L34 — Scheduling Troubleshooting ⭐⭐⭐⭐⭐

- Pod Pending
    
- Insufficient CPU
    
- Insufficient Memory
    
- nodeSelector mismatch
    
- Affinity mismatch
    
- Taints / Tolerations
    
- Node NotReady
    

---

# L35 — Application Troubleshooting ⭐⭐⭐⭐⭐

End-to-end troubleshooting:

```text
User
 ↓
DNS
 ↓
Load Balancer
 ↓
Ingress
 ↓
Service
 ↓
Pod
 ↓
Container
 ↓
Application
 ↓
Database
```

The goal is to identify **where the failure actually occurs**, rather than randomly restarting Pods.

---

# Phase 8 — Kubernetes Administration

# L36 — Cluster Administration ⭐⭐⭐⭐

- Cluster components
    
- Control Plane
    
- Nodes
    
- kubelet
    
- Certificates
    
- kubeconfig
    
- Cluster configuration
    
- Basic cluster maintenance
    

---

# L37 — Node Management ⭐⭐⭐⭐

- cordon
    
- drain
    
- uncordon
    
- Node lifecycle
    
- Node NotReady
    
- kubelet troubleshooting
    
- Container runtime troubleshooting
    

---

# L38 — Kubernetes Upgrade ⭐⭐⭐

- Version compatibility
    
- Control Plane upgrade
    
- Worker upgrade
    
- kubeadm concepts
    
- Upgrade risks
    
- Rollback considerations
    

---

# L39 — Backup / Restore ⭐⭐⭐⭐

- etcd backup
    
- etcd restore
    
- Cluster state
    
- Application data vs cluster state
    
- Disaster Recovery concepts
    

---

# Phase 9 — Senior DevOps / Production Kubernetes

This phase is **critical for the actual Senior DevOps job target**.

CKA knowledge alone is not enough for a Senior DevOps interview.

# L40 — Production Kubernetes Architecture ⭐⭐⭐⭐⭐

- HA Control Plane
    
- Worker nodes
    
- Multi-AZ architecture
    
- Load Balancers
    
- Ingress
    
- Networking
    
- Storage
    
- Security
    
- Observability
    
- Disaster Recovery
    
- Capacity planning
    

Learn to answer:

> "Design a production Kubernetes platform for this application."

---

# L41 — Kubernetes + CI/CD ⭐⭐⭐⭐⭐

- Git
    
- Jenkins
    
- GitHub Actions
    
- Build
    
- Test
    
- Image
    
- Registry
    
- Deployment
    
- Rollback
    

Typical flow:

```text
Git
 ↓
CI
 ↓
Build
 ↓
Test
 ↓
Docker Image
 ↓
Registry
 ↓
Deployment
 ↓
Kubernetes
 ↓
Service
 ↓
Users
```

---

# L42 — Kubernetes + Docker ⭐⭐⭐⭐

- Container lifecycle
    
- Docker images
    
- Image optimization
    
- Multi-stage builds
    
- Registry
    
- Security
    
- Kubernetes container runtime relationship
    

---

# L43 — Kubernetes + Terraform ⭐⭐⭐⭐⭐

- Infrastructure as Code
    
- Terraform
    
- Cloud infrastructure
    
- Kubernetes infrastructure
    
- Modules
    
- State
    
- Remote state
    
- Dependencies
    
- Drift
    

---

# L44 — Kubernetes + AWS ⭐⭐⭐⭐⭐

Focus on the AWS concepts required for Senior DevOps roles:

- VPC
    
- Subnets
    
- Route Tables
    
- Internet Gateway
    
- NAT Gateway
    
- Security Groups
    
- IAM
    
- EC2
    
- Load Balancers
    
- ECR
    
- S3
    
- CloudWatch
    
- EKS
    

Understand:

```text
AWS Infrastructure
        ↓
EKS
        ↓
Kubernetes
        ↓
Applications
```

---

# L45 — Kubernetes + GitOps / Argo CD ⭐⭐⭐⭐

- GitOps
    
- Desired state
    
- Argo CD
    
- Declarative deployments
    
- Drift detection
    
- Sync
    
- Rollback
    
- Environment promotion
    

---

# Phase 10 — CKA-Oriented Operational Skills

CKA preparation is treated as a **practical validation of Kubernetes administration skills**, not as the ultimate goal.

# L46 — kubectl Speed ⭐⭐⭐⭐⭐

Become fast with:

```bash
kubectl get
kubectl describe
kubectl logs
kubectl exec
kubectl apply
kubectl delete
kubectl edit
kubectl explain
kubectl scale
kubectl rollout
kubectl label
kubectl annotate
kubectl cordon
kubectl drain
kubectl taint
```

---

# L47 — Imperative Commands ⭐⭐⭐⭐

Be able to create and modify resources quickly from the CLI.

Goal:

> Reduce dependence on writing YAML from scratch during operational tasks.

---

# L48 — YAML Manipulation ⭐⭐⭐⭐

Become comfortable reading and modifying:

- Pod
    
- Deployment
    
- Service
    
- ConfigMap
    
- Secret
    
- PVC
    
- Job
    
- CronJob
    
- DaemonSet
    
- RBAC
    

---

# L49 — Timed Labs ⭐⭐⭐⭐⭐

Practice under time pressure.

Labs should include:

- Deployment failures
    
- Networking failures
    
- Storage failures
    
- Scheduling failures
    
- Node failures
    
- RBAC failures
    
- Configuration failures
    

---

# L50 — Full Troubleshooting Labs ⭐⭐⭐⭐⭐

Each lab should follow:

```text
Observe
  ↓
Collect evidence
  ↓
Identify failure domain
  ↓
Form hypothesis
  ↓
Test
  ↓
Fix
  ↓
Verify
```

---

# Phase 11 — Senior Interview Preparation

This phase runs **in parallel with the advanced Kubernetes phases**.

The objective is not merely:

> "What is a Deployment?"

but:

> "Why would you choose Deployment over StatefulSet in this architecture?"

Questions should cover:

## Architecture

- Design a production Kubernetes platform.
    
- How does Kubernetes achieve self-healing?
    
- What happens after `kubectl apply`?
    
- What happens when a Pod dies?
    
- What happens when a Node dies?
    
- How does scheduling work?
    

## Networking

- How does a request reach a Pod?
    
- Why do we need a Service?
    
- ClusterIP vs NodePort vs LoadBalancer?
    
- How does Kubernetes DNS work?
    
- How does Ingress work?
    
- Why would a Service have no endpoints?
    

## Storage

- PV vs PVC?
    
- Why is a PVC Pending?
    
- StatefulSet storage?
    
- What happens when a Pod moves to another Node?
    

## Reliability

- Readiness vs Liveness?
    
- Rolling update vs Blue/Green?
    
- How do you rollback?
    
- How would you design HA?
    

## Security

- RBAC?
    
- ServiceAccount?
    
- Secrets?
    
- SecurityContext?
    
- NetworkPolicy?
    
- Least privilege?
    

## Operations

- CrashLoopBackOff?
    
- ImagePullBackOff?
    
- Pending Pod?
    
- Node NotReady?
    
- DNS failure?
    
- Application is reachable internally but not externally?
    

## DevOps

- Kubernetes + Jenkins
    
- Kubernetes + Terraform
    
- Kubernetes + AWS
    
- Kubernetes + GitOps
    
- Kubernetes + Argo CD
    

---

# Phase 12 — Advanced Kubernetes Internals

**This phase comes after becoming operationally strong.**

It is intended to move from:

```text
Kubernetes User / Administrator
```

toward:

```text
Kubernetes Engineer / Platform Engineer
```

# L51 — Controllers & Reconciliation

- Controllers
    
- Desired State
    
- Actual State
    
- Reconciliation loop
    
- Controller patterns
    

---

# L52 — Kubernetes API Internals

- kube-apiserver
    
- API objects
    
- Authentication
    
- Authorization
    
- Admission
    
- API lifecycle
    

---

# L53 — Informers

- Watch
    
- Informer
    
- SharedInformer
    
- Cache
    
- Event-driven controllers
    

---

# L54 — Workqueues

- WorkQueue
    
- Event processing
    
- Retry
    
- Rate limiting
    
- Controller architecture
    

---

# L55 — Operators

- Operator pattern
    
- Domain-specific automation
    
- Controllers + CRDs
    

---

# L56 — CRDs

- Custom Resource Definitions
    
- Custom Resources
    
- API extensions
    
- Declarative APIs
    

---

# L57 — client-go

- Kubernetes Go client
    
- API interaction
    
- Informers
    
- Controllers
    
- Workqueues
    

---

# L58 — Custom Controllers

Build a controller that:

```text
Watch Resource
      ↓
Detect Desired State
      ↓
Compare Actual State
      ↓
Take Action
      ↓
Reconcile
```

---

# L59 — Kubernetes Source Code

Study selected components:

- API Server
    
- Scheduler
    
- Controller Manager
    
- Kubelet
    
- kube-proxy
    

The goal is **understanding architecture and implementation trade-offs**, not reading the entire Kubernetes source tree.

---

# L60 — Distributed Systems Internals

Connect Kubernetes to broader distributed-systems concepts:

- Consensus
    
- Leader election
    
- Replication
    
- Failure detection
    
- Eventual consistency
    
- Control loops
    
- Distributed state
    
- Availability
    
- Partition tolerance
    
- CAP-related trade-offs
    

---

# Final Learning Model

The complete journey is:

```text
Kubernetes Fundamentals
        ↓
Core Objects
        ↓
Networking
        ↓
Storage
        ↓
Scheduling
        ↓
Security
        ↓
Observability
        ↓
Troubleshooting
        ↓
Cluster Administration
        ↓
Production Architecture
        ↓
CI/CD + Docker + Terraform + AWS
        ↓
GitOps / Argo CD
        ↓
Senior DevOps Interview
        ↓
CKA-Level Operational Skills
        ↓
Advanced Kubernetes Internals
        ↓
Controllers / Operators / CRDs
        ↓
client-go
        ↓
Kubernetes Source Code
        ↓
Distributed Systems
```

# Priority Model

Not every topic has the same priority for the current career goal.

### 🔴 Highest Priority — Job Readiness

```text
Kubernetes Architecture
Pods
Deployments
Services
Networking
Ingress
Storage
Scheduling
Requests / Limits
Probes
RBAC
Troubleshooting
AWS
Docker
CI/CD
Terraform
Production Architecture
```

### 🟠 High Priority — Senior Level

```text
HPA
NetworkPolicy
Observability
Node Management
Cluster Administration
HA
Disaster Recovery
GitOps
Argo CD
EKS
```

### 🟡 Important — CKA / Operational Depth

```text
kubectl speed
Imperative commands
YAML manipulation
Cluster upgrades
etcd backup / restore
Timed troubleshooting
```

### 🟢 Advanced — After Job Readiness

```text
Informers
Workqueues
client-go
CRDs
Operators
Custom Controllers
Kubernetes source code
Distributed Systems internals
```

---

# Definition of Success

The course is considered successful when I can do all of the following:

### 1. Explain Kubernetes

Not by memorizing definitions, but by explaining:

> **What happens inside Kubernetes when I deploy an application?**

### 2. Operate Kubernetes

I can deploy, scale, expose, configure, secure and troubleshoot workloads.

### 3. Troubleshoot Kubernetes

Given a broken application, I can systematically identify the failure without guessing.

### 4. Design Kubernetes

I can discuss production architecture and explain engineering trade-offs.

### 5. Integrate Kubernetes

I can connect Kubernetes with:

```text
Git
CI/CD
Docker
Registry
Terraform
AWS
Monitoring
GitOps
Argo CD
```

### 6. Pass Senior DevOps Interviews

I can answer scenario-based questions such as:

> "The application was working and suddenly became unavailable. Walk me through your troubleshooting process."

rather than only answering:

> "What is a Pod?"

### 7. Understand Kubernetes Internals

After the operational foundation is strong, I can understand why Kubernetes works internally:

```text
API
 ↓
Controllers
 ↓
Informers
 ↓
Workqueues
 ↓
Reconciliation
 ↓
Desired State
 ↓
Actual State
```

---

# Guiding Principle

> **First become employable. Then become operationally strong. Then become an expert.**

We will therefore avoid spending weeks on Kubernetes internals before mastering the skills that are actually tested in Senior DevOps jobs.

The immediate objective is:

```text
Learn
 ↓
Lab
 ↓
Troubleshoot
 ↓
Explain
 ↓
Interview
 ↓
Get the Senior DevOps Job
```

Then we continue deeper into Kubernetes internals.