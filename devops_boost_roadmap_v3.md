# 🗺️ خارطة طريق DevOps Boost — النسخة 3.0
### منهج OSSU كأساس CS + مسار DevOps متخصص + تعلم موازي أسبوعي

---

## فلسفة الخطة

معظم خطط DevOps تقول "تعلم Docker → Kubernetes → AWS". هذه الخطة تختلف على ثلاثة محاور:

**١. طبقة CS نظرية** من OSSU تحت كل أداة — حتى تفهم *لماذا* وليس فقط *كيف*.

**٢. تعلم موازي (Interleaving)** — كل أسبوع يسير فيه موضوعان أو ثلاثة معاً، بشرط أن يكمّل أحدهما الآخر ولا يعتمد عليه. هذا يُسرّع التعلم ويمنع الملل.

**٣. مخرج ملموس كل أسبوع** — لا تنتهي الأسبوع بدون شيء تضعه على GitHub. التعلم بالبناء أسرع 3x من القراءة فقط.

> **القاعدة الذهبية للتوازي:** وازِن دائماً بين موضوع *نظري/قراءة* وموضوع *عملي/أدوات*. لا توازي موضوعين يعتمد أحدهما على الآخر.

---

## الكتب المعتمدة في الخطة

| الكتاب                                                       | الاستخدام    | الحالة          |
| ------------------------------------------------------------ | ------------ | --------------- |
| **Docker: Up & Running** — Kane & Matthias                   | الكتلة A + B | ✅ Ch.1-4 منتهية |
| **Computer Networking: A Top-Down Approach** — Kurose & Ross | الكتلة A     | 🔜 لم يبدأ      |
| **The Missing Semester** — MIT                               | الكتلة A     | 🔜 لم يبدأ      |
| **OS: Three Easy Pieces (OSTEP)** — مختارات                  | الكتلة A     | 🔜 لم يبدأ      |

> **ملاحظة مهمة:** Docker: Up & Running Ch.1-4 منتهية — نبدأ من Ch.5 مباشرة ونوازيه مع Top-Down Networking. هذا التوليف مثالي لأن كل مفهوم في Top-Down ستجده حياً في Docker في نفس الأسبوع.

---

## نظرة عامة — الكتل الأربع

| الكتلة | المحتوى | المدة |
|--------|---------|-------|
| 🔷 A | Foundation — OSSU + Docker Ch.5-11 + Networking | 4 أسابيع |
| 🔶 B | Core Tools — Docker Advanced, Jenkins, GitLab, MySQL, Redis | 5 أسابيع |
| 🔹 C | Orchestration & Cloud — K8s, AWS, Azure, Monitoring | 5 أسابيع |
| 🔸 D | Security + Portfolio | 3 أسابيع |
| | **الإجمالي** | **~17 أسبوع** |

---

## 🔷 الكتلة A — Foundation
> **4 أسابيع · 12-15 ساعة/أسبوع**

### لماذا Docker + Top-Down معاً تحديداً؟

Docker يستخدم كل مفاهيم Networking في الواقع الفعلي:

| ما ستتعلمه في Top-Down | أين تراه حياً في Docker |
|---|---|
| HTTP و DNS | كيف `docker pull` يجد الـ image على Registry |
| TCP ports | `docker run -p 8080:80` — ما الذي يحدث بالضبط |
| IP و Subnets | كل network في Docker لها subnet خاصة |
| Routing | كيف container يتكلم مع container في network مختلفة |
| NAT | كيف الـ port mapping يعمل من host للـ container |

> ستقرأ النظرية في Top-Down صباحاً وترى نفس المفهوم حياً في Docker مساءً.

---

### توزيع أيام الأسبوع — الكتلة A

| اليوم | الموضوع الأول | الموضوع الثاني |
|-------|--------------|----------------|
| السبت | Docker: Up & Running — فصل جديد | تطبيق عملي فوري |
| الأحد | Top-Down Networking — قراءة | Wireshark Lab |
| الاثنين | Missing Semester — شابتر جديد + تمارين | Linux CLI تطبيق |
| الثلاثاء | OSTEP — فصل مختار | — |
| الأربعاء | Top-Down — مراجعة + ربط بما رأيته في Docker | — |
| الخميس | مشروع الأسبوع — بناء وتوثيق | — |
| الجمعة | راحة أو مراجعة خفيفة | — |

---

### الأسبوع 1

**Docker (Ch.5-6):** Working with Containers بعمق + Image Distribution والـ Registry
**Top-Down (Ch.1 + Ch.2 بداية):** نظرة عامة + Application Layer — HTTP كيف يعمل
**Missing Semester:** Shell Tools, Scripting, Data Wrangling
**OSTEP:** Ch.4-6 — Processes

**الرابط بين Docker و Networking هذا الأسبوع:**
`docker pull` هو HTTP request لـ Registry — افتح Wireshark وأنت تعمل pull وشاهد الـ HTTP traffic بعينك.

**📦 مخرج نهاية الأسبوع:**
- سكريبت Bash لـ network diagnostic: يفحص الاتصال بـ `ping` و `curl`، يعرض الـ active ports بـ `ss`، يكتب النتيجة في log file بـ timestamp
- Wireshark screenshot موثق يوضح الـ HTTP request أثناء `docker pull`
- كل ذلك في GitHub repo مع README يشرح ماذا يفعل كل جزء

---

### الأسبوع 2

**Docker (Ch.7-8):** Dockerfile best practices + Building Images بكفاءة (layers, cache, multi-stage)
**Top-Down (Ch.2 إكمال):** DNS كيف يعمل بالتفصيل + CDN + FTP
**Missing Semester:** Vim, Git internals, SSH, tmux
**OSTEP:** Ch.13-16 — Address Spaces, Memory API, Address Translation

**الرابط بين Docker و Networking هذا الأسبوع:**
عندما تكتب `FROM ubuntu` في Dockerfile — DNS يحوّل اسم الـ registry لـ IP.
شغّل `dig registry-1.docker.io` وافهم ما يحدث خطوة بخطوة.

**📦 مخرج نهاية الأسبوع:**
- Dockerfile لتطبيق Flask أو Node بـ multi-stage build يخفض الحجم +50%
- ملف `~/.vimrc` احترافي + dotfiles repo على GitHub
- ملف markdown بكلماتك أنت يشرح رحلة `docker pull` كاملة: من الأمر حتى وصول الـ image — DNS، HTTP، Registry، Layers

---

### الأسبوع 3 ⭐ — أسبوع الذهب

**Docker (Ch.9):** Docker Networking كاملاً — bridge, host, overlay, none, macvlan
**Top-Down (Ch.3):** Transport Layer — TCP, UDP, الـ 3-way handshake، ports، sockets
**Missing Semester:** Command-line Environment, Debugging, Profiling
**OSTEP:** Ch.36-40 — I/O, File Systems, Files & Directories

**الرابط بين Docker و Networking هذا الأسبوع:**
هذا الأسبوع Docker Networking **هو** Networking بالمعنى الحرفي:
- bridge network = virtual switch
- كل container له IP من subnet حقيقي
- الـ port mapping (`-p 8080:80`) هو NAT يعتمد على TCP
- `docker network inspect` يعطيك subnet وgateway حقيقيين

**📦 مخرج نهاية الأسبوع:**
مشروع موثق على GitHub يُنشئ 3 Docker networks مختلفة (bridge, host, custom) ويثبت بـ Wireshark:
- TCP 3-way handshake بين container وcontainer
- الفرق الفعلي بين bridge وhost networking على مستوى الـ packets
- كيف الـ port mapping يعمل — مع diagram رسمته بـ Excalidraw

---

### الأسبوع 4

**Docker (Ch.10-11):** Volumes كاملاً + Docker Compose بعمق
**Top-Down (Ch.4-5):** Network Layer — IP, Routing, Subnets, DHCP, NAT
**Missing Semester:** Metaprogramming (Make, CI), Security
**OSTEP:** مراجعة + Ch.53 Intro to Security

**الرابط بين Docker و Networking هذا الأسبوع:**
`docker-compose` ينشئ تلقائياً network بـ subnet خاص — افتح `docker network inspect` وستجد IP range بالضبط كما تعلمته في Ch.4.
الـ service discovery بالاسم (مثلاً `db` بدل IP) هو DNS داخلي يديره Docker.

**📦 مخرج نهاية الأسبوع:**
- `docker-compose.yml` يشغّل تطبيق + MySQL + Redis في networks **منفصلة** (app network وdb network منعزلة عن الخارج)
- `Makefile` يبني ويختبر ويوثق المشروع بأمر واحد
- diagram بـ Excalidraw يوضح: الـ subnets، الـ routing بين الـ services، وكيف الـ NAT يعمل في docker-compose
- رفع كل dotfiles (vim, bash, tmux) في repo منظم

---

## 🔶 الكتلة B — Core Tools
> **5 أسابيع · 12-15 ساعة/أسبوع**

> هذه الكتلة مباشرة من متطلبات إعلانات الوظائف — كل أسبوع يضيف layer فوق السابق.
> Docker foundations مغطاة في الكتلة A — نركز هنا على Advanced + الأدوات الجديدة.

### توزيع أيام الأسبوع — الكتلة B

| اليوم | الموضوع |
|-------|---------|
| السبت + الاثنين | Docker Advanced + Jenkins |
| الأحد + الثلاثاء | GitLab CI |
| الأربعاء + الخميس | MySQL + Redis Admin |
| الجمعة | مشروع الأسبوع — يربط الثلاثة معاً |

---

### الأسبوع 5 — Docker Advanced + GitLab CI Intro + MySQL Basics

**Docker:** Container security، Resource limits (CPU/Memory)، Private Registry، Image optimization
**GitLab CI:** أول `.gitlab-ci.yml`، فهم pipelines و stages، Runners، Variables
**MySQL:** التثبيت، إنشاء databases/users، أوامر أساسية، backup بـ `mysqldump`

**📦 مخرج نهاية الأسبوع:**
- Docker image محسّنة: قبل وبعد التحسين مع مقارنة الحجم والـ layers
- `.gitlab-ci.yml` يبني الـ Docker image تلقائياً عند كل push ويرفعها للـ registry
- سكريبت bash يعمل `mysqldump` ويحفظ الـ backup بـ timestamp في مجلد منظم

---

### الأسبوع 6 — Jenkins + GitLab CI Advanced + Redis Basics

**Jenkins:** التثبيت بـ Docker، Declarative Pipeline، Jenkinsfile، Blue Ocean UI
**GitLab CI:** Artifacts، Cache، Environments، Multi-stage pipeline
**Redis:** data structures (String, Hash, List, Set, Sorted Set)، persistence modes (RDB vs AOF)، redis-cli

**📦 مخرج نهاية الأسبوع:**
- Jenkinsfile يبني الـ image ويرفعها على Docker Hub مع notification
- GitLab pipeline متكامل: build → test → push to registry
- Redis CLI session موثق يوضح الفرق بين RDB وAOF مع توصية متى تستخدم كلاً منهما

---

### الأسبوع 7 — Jenkins Advanced + GitLab CI Full + MySQL Replication

**Jenkins:** Shared Libraries، Multi-branch pipelines، Agents (Docker agents)
**GitLab CI:** deploy stage، Review Apps، Protected environments، Secrets management
**MySQL:** Master-Slave Replication إعداد كامل، binary logs، replication monitoring، slow query log

**📦 مخرج نهاية الأسبوع:**
- Jenkins Shared Library بها دوال مشتركة (buildDocker، pushToRegistry، runTests)
- GitLab pipeline كامل: build → SAST → push → deploy إلى staging
- MySQL Replication setup بـ docker-compose (master + slave) مع README + failover test موثق

---

### الأسبوع 8 — Jenkins + GitLab ربط مع Docker + Redis High Availability + Systemd

**Jenkins + GitLab:** ربط الاثنين في workflow واحد، متى تستخدم أيهما، migration بينهما
**Redis:** Redis Sentinel (HA)، Redis Cluster، Eviction Policies، Monitoring بـ redis-cli INFO
**Linux:** systemd services، journalctl، cgroups، namespace isolation

**📦 مخرج نهاية الأسبوع:**
- مستند مقارنة عملي: Jenkins vs GitLab CI — متى تختار كل منهما (من تجربتك الفعلية)
- Redis Sentinel setup بـ docker-compose (1 master + 2 replicas + 3 sentinels) مع failover test
- systemd service file يشغل تطبيقاً تلقائياً عند boot مع restart policy وlogging لـ journald

---

### الأسبوع 9 — Terraform + المشروع الجامع لكتلة B

**Terraform:** Providers، Resources، State، Variables، Modules، Remote backend (S3)
**مراجعة وتوحيد:** ربط كل ما تعلمته في كتلة B في مشروع واحد متكامل

**📦 مخرج نهاية الأسبوع — المشروع الجامع لكتلة B:**
```
Terraform يُنشئ على AWS:
└── VPC + Subnets + Security Groups
      └── EC2 instance يثبت تلقائياً (user-data):
            ├── Docker + docker-compose
            ├── MySQL Master
            └── Redis Standalone

GitLab CI Pipeline:
└── push code
      ├── build Docker image (multi-stage)
      ├── run tests
      ├── push to GitLab Registry
      └── deploy بـ docker-compose على الـ EC2

Jenkins (اختياري): نفس الـ pipeline كـ alternative
```
- كل الكود في GitLab repo منظم بـ folders واضحة
- README كامل بـ architecture diagram + خطوات التشغيل من الصفر

---

## 🔹 الكتلة C — Orchestration & Cloud
> **5 أسابيع · 12-15 ساعة/أسبوع**

### توزيع أيام الأسبوع — الكتلة C

| اليوم | الموضوع |
|-------|---------|
| السبت + الاثنين | Kubernetes |
| الأحد + الثلاثاء | AWS + Azure |
| الأربعاء + الخميس | Monitoring (Prometheus + Grafana + Loki) |
| الجمعة | مشروع الأسبوع |

---

### الأسبوع 10 — K8s Basics + AWS Core + Prometheus Intro

**Kubernetes:** Architecture، Pods، Deployments، Services، kubectl أساسيات، minikube
**AWS:** EC2, VPC, Subnets, Security Groups, S3, IAM, CloudWatch
**Prometheus:** التثبيت، Metrics types (Counter, Gauge, Histogram)، Node Exporter

**📦 مخرج نهاية الأسبوع:**
- تطبيق مُنشر على minikube بـ Deployment + Service + port-forward يعمل
- VPC على AWS بـ Terraform: public + private subnets + Internet Gateway + NAT Gateway
- Prometheus يسحب metrics من Node Exporter مع أول PromQL queries

---

### الأسبوع 11 — K8s Networking + Azure Intro + Grafana

**Kubernetes:** Ingress, ConfigMaps, Secrets, Namespaces, Resource Limits, LimitRanges
**Azure:** Azure fundamentals، Resource Groups، Virtual Networks، AKS overview، Azure CLI
**Grafana:** Dashboards، PromQL queries، Alert rules، Notification channels (Email/Slack)

**📦 مخرج نهاية الأسبوع:**
- Ingress Controller (nginx) يوجّه traffic لـ 3 services مختلفة بـ domain paths (`/api`, `/app`, `/admin`)
- Grafana dashboard يعرض: CPU، Memory، HTTP requests rate، Error rate، Latency
- Alert rule يُرسل notification عند تجاوز CPU 80% لأكثر من 5 دقائق

---

### الأسبوع 12 — Helm + AWS EKS + Loki Logging

**Kubernetes:** Helm charts، إنشاء chart من الصفر، Helm repositories، Helm hooks، Helmfile
**AWS:** EKS cluster إنشاء بـ Terraform، managed node groups، AWS Load Balancer Controller
**Loki:** Loki + Promtail + Grafana stack، LogQL queries، Log-based alerts

**📦 مخرج نهاية الأسبوع:**
- Helm chart كامل لتطبيقك: values.yaml قابل للتخصيص، templates، NOTES.txt، Chart.yaml
- EKS cluster بـ Terraform مع managed node group وIAM roles
- Loki stack مُثبّت على K8s يجمع logs من كل الـ pods مع LogQL dashboard في Grafana

---

### الأسبوع 13 — K8s Advanced + MySQL/Redis على K8s + Multi-cloud

**Kubernetes:** StatefulSets، PersistentVolumes + PVCs، RBAC، Network Policies، HPA (Auto-scaling)
**Databases on K8s:** MySQL StatefulSet + PVC + headless service، Redis على K8s بـ Helm (bitnami/redis)
**Multi-cloud:** مقارنة عملية AWS vs Azure: networking، pricing، managed services

**📦 مخرج نهاية الأسبوع:**
- MySQL StatefulSet بـ 3 replicas + PVC + headless service يعمل على K8s
- Redis Sentinel على K8s بـ Helm chart (bitnami) مع failover test
- مستند مقارنة عملي: "متى تختار AWS vs Azure" مع جدول use cases من تجربتك

---

### الأسبوع 14 — ArgoCD + Full Observability + Cloud Cost

**ArgoCD:** GitOps pattern، App of Apps، Sync policies، Rollbacks، ApplicationSets
**Observability:** ربط Prometheus + Grafana + Loki + Alertmanager في stack واحد متكامل
**Cloud:** Cost optimization، Reserved instances، Spot instances، Resource tagging

**📦 مخرج نهاية الأسبوع — المشروع الجامع لكتلة C:**
```
EKS Cluster (Terraform) يحتوي:
├── تطبيق مُنشر بـ ArgoCD (GitOps من GitLab)
├── MySQL StatefulSet + Redis Sentinel (Helm)
├── Ingress (nginx) + TLS (cert-manager)
├── HPA: يتوسع تلقائياً عند load
├── Observability Stack:
│     ├── Prometheus (metrics + alerts)
│     ├── Grafana (dashboards)
│     └── Loki + Promtail (centralized logs)
└── RBAC + Network Policies
```
- كل التغييرات تمر بـ GitLab CI → ArgoCD (GitOps flow كامل)
- README + Architecture diagram واضح

---

## 🔸 الكتلة D — Security + Portfolio
> **3 أسابيع · 12-15 ساعة/أسبوع**

---

### الأسبوع 15 — DevSecOps: Pipeline Security

**المحتوى:**
- Trivy: image scanning في GitLab CI (fail on CRITICAL)
- Snyk: dependency scanning تلقائي
- SonarQube: SAST مدمج في pipeline
- Secret detection: GitLab built-in + gitleaks

**📦 مخرج نهاية الأسبوع:**
GitLab CI pipeline بـ security gates كاملة:
```
build
  → SAST (SonarQube)
  → Dependency Scan (Snyk)
  → Docker build
  → Image Scan (Trivy) ──► fail إذا وُجدت CRITICAL CVE
  → push to registry
  → deploy (فقط إذا نجح كل ما سبق)
```

---

### الأسبوع 16 — DevSecOps: Runtime Security + Secrets Management

**المحتوى:**
- Falco: runtime threat detection على K8s مع custom rules
- OPA/Gatekeeper: policy enforcement (لا root، لا latest tag)
- HashiCorp Vault أو AWS Secrets Manager: إدارة الـ secrets
- K8s RBAC: least privilege principle تطبيق عملي

**📦 مخرج نهاية الأسبوع:**
- Falco مُثبت بـ rules مخصصة تُنبّه عند: تشغيل shell داخل container، كتابة ملفات في `/etc`
- Vault يوفر DB credentials للتطبيق بدون أي hardcoded secret في الكود
- OPA policy ترفض أي Pod يشتغل بصلاحية root أو يستخدم `latest` tag

---

### الأسبوع 17 — المشروع التتويجي النهائي

**📦 المشروع الجامع الكامل:**
```
┌──────────────────────────────────────────────────────┐
│               FULL DEVOPS PIPELINE                    │
│                                                      │
│  Developer pushes code to GitLab                     │
│         │                                            │
│         ▼                                            │
│  GitLab CI Pipeline:                                 │
│   ├─ Unit Tests                                      │
│   ├─ SAST (SonarQube)                                │
│   ├─ Dependency Scan (Snyk)                          │
│   ├─ Docker Build (multi-stage)                      │
│   ├─ Image Scan (Trivy) ──► fail if CRITICAL         │
│   └─ Push to GitLab Registry                         │
│         │                                            │
│         ▼                                            │
│  ArgoCD detects change → deploys to EKS              │
│         │                                            │
│         ▼                                            │
│  AWS EKS Cluster (Terraform):                        │
│   ├─ App Deployment (Helm chart) + HPA               │
│   ├─ MySQL StatefulSet + Replication                 │
│   ├─ Redis Sentinel (HA)                             │
│   ├─ Ingress (nginx) + TLS (cert-manager)            │
│   ├─ RBAC + Network Policies + OPA                   │
│   ├─ Falco (runtime security)                        │
│   └─ Vault (secrets management)                      │
│         │                                            │
│         ▼                                            │
│  Observability:                                      │
│   ├─ Prometheus + Grafana (metrics + alerts)         │
│   └─ Loki + Promtail (centralized logs)              │
│                                                      │
│  Infrastructure: Terraform (AWS + Azure)             │
└──────────────────────────────────────────────────────┘
```

**ما يجب توثيقه في الـ README:**
- Architecture diagram بـ Excalidraw أو draw.io
- شرح كل قرار تقني (لماذا ArgoCD؟ لماذا Loki؟ لماذا Sentinel وليس Cluster؟)
- خطوات الـ deployment الكاملة من الصفر في أقل من 10 أوامر
- Security measures المطبقة وكيف تحمي الـ cluster
- Lessons learned — ما الذي كان صعباً وكيف حللته

---

## ملخص المخرجات الأسبوعية الكاملة

| الأسبوع | الكتلة | المخرج الملموس |
|---------|--------|---------------|
| 1 | A | Network diagnostic script + Wireshark HTTP analysis أثناء docker pull |
| 2 | A | Multi-stage Dockerfile + Dotfiles repo + شرح رحلة docker pull كاملة |
| 3 | A | Docker Networks مقارنة موثقة بـ Wireshark + TCP handshake diagram |
| 4 | A | docker-compose بـ isolated networks + Makefile + IP routing diagram |
| 5 | B | Docker image محسّنة + GitLab pipeline + MySQL backup script |
| 6 | B | Jenkinsfile + GitLab multi-stage pipeline + Redis RDB vs AOF comparison |
| 7 | B | Jenkins Shared Library + GitLab deploy pipeline + MySQL Replication setup |
| 8 | B | Jenkins vs GitLab comparison doc + Redis Sentinel + systemd service |
| 9 | B | 🏆 **مشروع B:** App على AWS بـ Terraform + GitLab CI كاملة |
| 10 | C | K8s Deployment على minikube + AWS VPC بـ Terraform + Prometheus |
| 11 | C | Ingress multi-path + Grafana dashboards + Alert rules |
| 12 | C | Helm chart كامل + EKS cluster + Loki stack |
| 13 | C | MySQL/Redis على K8s + AWS vs Azure comparison |
| 14 | C | 🏆 **مشروع C:** EKS + ArgoCD + Full Observability |
| 15 | D | GitLab CI بـ security gates كاملة (Trivy + Snyk + SonarQube) |
| 16 | D | Falco + Vault + OPA policies على K8s |
| 17 | D | 🏆 **المشروع التتويجي النهائي** |

---

## تحليل تغطية متطلبات وظائف Mid DevOps — مصر

| المطلوب في الإعلانات | الكتلة | الأسبوع | مستوى التغطية |
|---|---|---|---|
| Docker & Kubernetes | A + C | 1-4 + 10-14 | ✅ متقدم |
| Helm Charts | C | 12 | ✅ كامل |
| AWS Cloud | B + C | 9-14 | ✅ كامل |
| Azure Cloud | C | 11-14 | ✅ أساسيات |
| Jenkins (must) | B | 6-9 | ✅ متقدم |
| GitLab CI (must) | B | 5-9 | ✅ متقدم |
| MySQL Admin | B | 5-9 | ✅ كامل |
| Redis Admin | B | 6-9 | ✅ كامل |
| Linux Advanced | A + B | 1-9 | ✅ كامل |
| Monitoring & Observability | C | 10-14 | ✅ كامل |
| Security / DevSecOps | D | 15-16 | ✅ كامل |
| Terraform / IaC | B + C | 9-14 | ✅ كامل |

---

## المهارات المكتسبة من OSSU

| المقرر | الفائدة المباشرة لـ DevOps |
|--------|--------------------------|
| The Missing Semester (MIT) | Shell scripting عميق، Git internals، SSH mastery، tmux |
| Computer Networking: Top-Down | فهم TCP/IP، DNS، HTTP — ترى كل هذا حياً في Docker وK8s |
| OS: Three Easy Pieces (مختارات) | لماذا الـ Containers تعمل هكذا، process isolation، file systems |

---

## الشهادات المقترحة بعد إنهاء الخطة

1. **CKA** — Certified Kubernetes Administrator (الأهم للسوق المصري)
2. **AWS Solutions Architect Associate**
3. **Terraform Associate** — HashiCorp
4. **GitLab Certified CI/CD Associate** — مجاني وسريع
5. **CKS** — Certified Kubernetes Security Specialist (بعد CKA)

---

## الموارد الأساسية

### الكتب
- **Docker: Up & Running** — Kane & Matthias *(قيد الدراسة)*
- **Computer Networking: A Top-Down Approach** — Kurose & Ross *(قيد الدراسة)*
- **OS: Three Easy Pieces** — [pages.cs.wisc.edu/~remzi/OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) — مجاني
- **Site Reliability Engineering** — Google — مجاني على [sre.google/books](https://sre.google/books/)
- **The DevOps Handbook** — Gene Kim

### منصات تدريب عملي
- [KodeKloud](https://kodekloud.com/) — أفضل منصة للـ hands-on labs
- [Killercoda](https://killercoda.com/) — سيناريوهات تفاعلية مجانية
- [Play with Kubernetes](https://labs.play-with-k8s.com/) — مجاني في المتصفح
- [HashiCorp Learn](https://developer.hashicorp.com/terraform/tutorials) — Terraform مجاني
- [Missing Semester MIT](https://missing.csail.mit.edu/) — مجاني كاملاً

### المراجع التقنية
- [GitLab CI/CD Docs](https://docs.gitlab.com/ee/ci/)
- [Jenkins Documentation](https://www.jenkins.io/doc/)
- [Kubernetes Docs](https://kubernetes.io/docs/)
- [Prometheus Docs](https://prometheus.io/docs/)

---

## نصائح للتطبيق

**قِس تقدمك بالـ output لا بالساعات.** كل أسبوع لازم ينتهي بشيء على GitHub.

**جلستان بساعتين أفضل من جلسة واحدة بأربع ساعات** — الـ Interleaving يفشل مع الجلسات الطويلة المتفرقة.

**أسبوع مراجعة كل شهر** — لا موضوع جديد، فقط تعمّق فيما سبق وبناء شيء أكبر.

**وثّق كل شيء في README** — المُوظِّف يحكم على مشروعك من الـ README قبل أن يرى الكود.

---

*النسخة 3.0 — مايو 2026*
*مبنية على: OSSU + Docker: Up & Running + Top-Down Networking + تحليل سوق العمل المصري*


------
----
----

# الحكم النهائي: لا تقرأ أيًّا منهما. كلاهما فخٌّ يهدر نافذتك الزمنية.

سأقارن الكتابين وفق معاييرك الخمسة بدقة، ثم أعطيك البديل الأسرع.

---

## ١. القيمة العملية لمقابلات DevOps على مستوى mid-level

### **Computer Networking: A Top-Down Approach (Kurose & Ross)**

هذا كتاب **أكاديمي جامعي** بطول ~٧٣٠ صفحة. يبدأ من طبقة التطبيق (HTTP, DNS) وينزل حتى الطبقة الفيزيائية. نعم، الفصول ١–٣ تغطي DNS وHTTP وTCP/UDP، وهي تُجيب سؤال "ماذا يحدث عند كتابة google.com؟" لكنها تُجيبه بعمق أكاديمي يتجاوز حاجة مقابلة DevOps.

المشكلة: سؤال المقابلة لا يريد منك حساب checksum لـ UDP أو شرح Go-Back-N protocol أو تحليل TCP congestion window mathematically. يريد أن تشرح:

- DNS resolution flow (recursive vs iterative)
    
- TCP 3-way handshake
    
- HTTP/1.1 vs HTTP/2 vs HTTPS (TLS handshake)
    
- Reverse proxy vs Load balancer
    
- كيف Nginx يُدير connections
    

الكتاب يعطيك النظريات، لكنه **لا يربطها بـ Nginx أو Docker networking أو Kubernetes ingress**.

### **Network Programmability and Automation (Edelman, Lowe, Oswalt)**

هذا الكتاب عملي أكثر، لكنه **مُوجَّه لمهندسي الشبكات التقليديين** (Network Engineers) الذين يُريدون أتمتة routers/switches باستخدام Python, Ansible, NETCONF, YANG, Cisco APIs.

محتواه: Cisco IOS, Arista EOS, NETCONF, RESTCONF, gNMI, YANG data models. هذه أدوات **لإدارة أجهزة شبكة فعلية**، وليست ما تحتاجه أنت كـ DevOps يُدير Odoo على DigitalOcean.

**الحصيلة:** الكتاب الأول يُعطيك نظريات عميقة لا تحتاجها. الكتاب الثاني يُعطيك أدوات لمهنة مختلفة (Network Engineer وليس DevOps Engineer).

---

## ٢. عائد الوقت (ROI) — ١٥ ساعة/أسبوع × ٤ أشهر = ٢٤٠ ساعة فقط

### Top-Down Approach = **فخٌّ زمني مُؤكَّد**

- الفصول الإلزامية فقط (١، ٢، ٣، جزء من ٤، ٦) = ~٤٠٠ صفحة.
    
- بسرعة قراءةٍ جادة مع تطبيق Wireshark labs = ٦٠–٨٠ ساعة.
    
- النتيجة: ستُجيب أسئلة النظريات لكنك ستبقى ضعيفًا في **أدواتك** (Kubernetes, Terraform, AWS) التي أدّت لفشلك في المقابلة السابقة.
    

### Network Programmability and Automation = **إحباط مُتوقَّع**

- ستكتشف بعد ٥–٦ ساعات أن ٥٠٪ من الكتاب يتحدث عن Cisco/Arista APIs.
    
- الأجزاء المفيدة (Linux networking, Python, REST APIs, Ansible) هي أشياء **تعرفها فعليًا أو يمكن تعلمها من docs في ساعات**.
    

---

## ٣. صلة عملك اليومي — ما النظريات التي تفتقرها فعليًا؟

أنت تُعدّ Nginx reverse proxy وPostgreSQL يوميًا. هذا يعني أنك **تطبّق الشبكات عمليًا** دون أن تُسمّيها:

- Reverse proxy = طبقة تطبيق (HTTP routing, load balancing)
    
- SSL certificates = TLS/encryption
    
- PostgreSQL connection pooling = TCP connections management
    
- systemd services = process binding على ports
    

**ما تفتقره ليس "نظريات الشبكات" بل:**

- **فهم أعمق لكيفية عمل Load Balancing algorithms** (round-robin, least-conn, health checks)
    
- **Docker networking** (bridge, host, overlay) — لم تتجاوز الفصول ١–٤
    
- **Kubernetes networking model** (pods, services, ingress, CNI) = صفر
    
- **Cloud networking** (AWS VPC, subnets, security groups, NAT) = صفر
    

كتاب Top-Down **لا يغطي أيًا من هذه** باستثناء نظريات HTTP/DNS/TCP العامة.

---

## ٤. خارطة الطريق — إذا اضطررت لاختيار أحدهما

### إذا اضطررت لقراءة Top-Down Approach:

**إلزامي (٣٠ ساعة):**

- الفصل ١ (باستثناء ١.٧ التاريخ): مقدمة في Layers, Delay, Packet switching
    
- الفصل ٢ كامل: HTTP, DNS (الأهم), Cookies, Caching, CDN
    
- الفصل ٣: TCP/UDP فقط (٣.١–٣.٥، ٣.٧). **تخطَّ ٣.٤ Reliable Data Transfer بالكامل** (Go-Back-N, Selective Repeat) — نظريات أكاديمية لا تُسأل في مقابلات DevOps.
    
- الفصل ٦.٧ فقط: "A Day in the Life of a Web Page Request" — يُلخّص كل شيء.
    

**تخطَّه بالكامل:**

- الفصل ٤ (Network Layer Data Plane) — IP addressing مفيد لكن يمكن تعلمه في ٣٠ دقيقة من مقال.
    
- الفصل ٥ (Control Plane — BGP, OSPF) — للمهندسين الذين يُديرون routers.
    
- الفصل ٦ (Link Layer) — Ethernet, CRC, MAC addresses. لا قيمة لمقابلة DevOps.
    
- الفصل ٧ (Wireless) — لا قيمة.
    
- الفصل ٨ (Security) — اقرأ عن TLS/HTTPS من docs عملية بدلاً من نظريات التشفير.
    

### إذا اضطررت لقراءة Network Programmability and Automation:

**إلزامي (١٥ ساعة):**

- الفصول المرتبطة بـ Linux, Python, REST APIs, JSON/YAML
    
- جزء Ansible basics
    

**تخطَّه:**

- كل ما يتعلق بـ Cisco IOS, NETCONF, YANG, gNMI — غير ذي صلة بعملك.
    

---

## ٥. الحكم الصادق — لا تقرأ أيًّا منهما

### لماذا Top-Down Approach هو **خسارة لوقتك:**

- ٨٠٠ صفحة لشرح ما يمكن تعلمه من ٣–٤ مصادر مركزة في ١٥ ساعة.
    
- فشلك في المقابلة كان بسبب **ضعف الأدوات** (tooling)، لا بسبب عدم معرفتك لـ TCP congestion control algorithm.
    

### لماذا Network Programmability and Automation هو **خسارة لوقتك:**

- كتاب لـ **Network Engineers** يُريدون أتمتة switches/routers، وليس لـ DevOps يُدير تطبيقات على DigitalOcean.
    

---

## البديل الأسرع والأذكى (خطة ٢٤٠ ساعة)

### المرحلة ١: شبكات التطبيقات العملية (٣٠ ساعة — ٢ أسابيع)

بدلاً من الكتاب الأكاديمي، استخدم هذه المصادر المُركَّزة:

1. **"High Performance Browser Networking" (Ilya Grigorik)** — مجاني online. يغطي DNS, TCP, TLS, HTTP/2, WebSocket بعمق عملي.
    
2. **DigitalOcean docs**: "Understanding Nginx HTTP Proxying, Load Balancing, Buffering, and Caching"
    
3. **مقال واحد مُعمَّق**: "What happens when you type google.com" (النسخة التقنية المتوسطة، ليس الأكاديمية)
    

### المرحلة ٢: Docker & Kubernetes Networking (٤٥ ساعة — ٣ أسابيع)

- Docker Networking docs: bridge, host, overlay, port mapping
    
- **"Kubernetes Networking Explained"** (مقالات أو كورس قصير)
    
- **"The Kubernetes Book"** (Nigel Poulton) — أقصر بكثير من Top-Down وذو صلة مباشرة.
    

### المرحلة ٣: Cloud Networking Basics (٣٠ ساعة — ٢ أسابيع)

- AWS VPC fundamentals (مقالات AWS الرسمية أو كورس short)
    
- Security Groups vs NACLs
    
- NAT Gateway, Load Balancers (ALB/NLB)
    

### المرحلة ٤: Terraform + CI/CD Deep Dive (٤٥ ساعة — ٣ أسابيع)

- Terraform: Up & Running (Yevgeniy Brikman) — كتاب عملي مباشر.
    
- GitHub Actions advanced patterns (reusable workflows, matrix builds, deployment to DO)
    

### المرحلة ٥: System Design Interview Prep (٦٠ ساعة — ٤ أسابيع)

- **"System Design Interview" (Alex Xu)** — الفصول ذات الصلة بـ Load Balancing, Caching, Database Replication.
    
- تمرين على سيناريوهات: "Design a URL shortener", "Design a CI/CD pipeline"
    

### المرحلة ٦: Mock Interviews + Review (٣٠ ساعة — ٢ أسابيع)

---

## الخلاصة النهائية

> **لا تفتح Top-Down Approach. لا تشتري Network Programmability and Automation.**

أنت في **حالة طوارئ تعليمية** (٤ أشهر حاسمة). كل ساعة يجب أن تُقربك من:

1. أدوات تفتقرها (K8s, Terraform, AWS)
    
2. إجابات مقابلة عملية (HTTP/DNS/TCP/Load Balancing) — وليست نظريات
    
3. مشاريع يمكن عرضها (portfolio)
    

الكتاب الأكاديمي يُمكن قراءته **بعد** أن تُنجز المقابلات وتستقر في وظيفتك الجديدة. أما الآن، فهو **تسويف مُقنَّع**.

**البديل الوحيد المقبول:** إذا كان لديك ١٠ ساعات فقط للشبكات قبل مقابلة، اقرأ فصول ١–٣ من Top-Down Approach (مع تخطي الأقسام الأكاديمية الثقيلة)، ثم انتهِ. لكن حتى هذه ١٠ ساعات أفضل استثمارها في **High Performance Browser Networking** (مجاني) + **Nginx docs** + **Docker/Kubernetes networking docs**.

 ![](https://kimi-web-img.moonshot.cn/prod-data/icon-cache-img/solutionsreview.com)![](https://kimi-web-img.moonshot.cn/prod-data/icon-cache-img/www.oreilly.com) ![](https://kimi-web-img.moonshot.cn/prod-data/icon-cache-img/qige.io)