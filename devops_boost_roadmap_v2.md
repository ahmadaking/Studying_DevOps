# 🗺️ خارطة طريق DevOps Boost — النسخة الكاملة
### منهج OSSU كأساس CS + مسار DevOps متخصص + تعلم موازي أسبوعي

---

## فلسفة الخطة

معظم خطط DevOps تقول "تعلم Docker → Kubernetes → AWS". هذه الخطة تختلف على ثلاثة محاور:

**١. طبقة CS نظرية** من OSSU تحت كل أداة — حتى تفهم *لماذا* وليس فقط *كيف*.

**٢. تعلم موازي (Interleaving)** — كل أسبوع يسير فيه موضوعان أو ثلاثة معاً، بشرط أن يكمّل أحدهما الآخر ولا يعتمد عليه. هذا يُسرّع التعلم ويمنع الملل.

**٣. مخرج ملموس كل أسبوع** — لا تنتهي الأسبوع بدون شيء تضعه على GitHub. التعلم بالبناء أسرع 3x من القراءة فقط.

> **القاعدة الذهبية للتوازي:** وازِن دائماً بين موضوع *نظري/قراءة* وموضوع *عملي/أدوات*. لا توازي موضوعين يعتمد أحدهما على الآخر.

---

## نظرة عامة — الكتل الأربع

| الكتلة | المحتوى | المدة |
|--------|---------|-------|
| 🔷 A | Foundation — OSSU + Linux | 4 أسابيع |
| 🔶 B | Core Tools — Docker, Jenkins, GitLab, MySQL, Redis | 5 أسابيع |
| 🔹 C | Orchestration & Cloud — K8s, AWS, Azure, Monitoring | 5 أسابيع |
| 🔸 D | Security + Portfolio | 3 أسابيع |
| | **الإجمالي** | **~17 أسبوع** |

---

## 🔷 الكتلة A — Foundation
> **4 أسابيع · 12-15 ساعة/أسبوع**

### توزيع أيام الأسبوع (ثابت للكتلة كلها)

| اليوم | الموضوع الأول | الموضوع الثاني |
|-------|--------------|----------------|
| السبت | The Missing Semester — شابتر جديد | — |
| الأحد | Computer Networking — قراءة | Wireshark Lab |
| الاثنين | Missing Semester — تمارين الشابتر | Linux CLI تطبيق |
| الثلاثاء | OSTEP — فصل مختار | — |
| الأربعاء | Networking — مراجعة + رسم diagram | — |
| الخميس | مشروع الأسبوع — بناء وتوثيق | — |
| الجمعة | راحة أو مراجعة خفيفة | — |

> 💡 **لماذا هذا التوليف يعمل؟** CLI من Missing Semester تُستخدم مباشرة في تطبيقات Networking. كل واحد يقوّي الآخر يومياً.

---

### الأسبوع 1

**المواضيع:**
- Missing Semester: Shell Tools, Scripting, Data Wrangling
- Networking: Ch.1 — Computer Networks and the Internet
- OSTEP: Ch.4-6 — Processes

**📦 مخرج نهاية الأسبوع:**
سكريبت Bash يقوم بـ:
- فحص اتصال الإنترنت بـ `ping` و `curl`
- عرض الـ active ports بـ `ss` أو `netstat`
- كتابة النتيجة في log file بـ timestamp
- رفعه على GitHub مع README يشرح ماذا يفعل

---

### الأسبوع 2

**المواضيع:**
- Missing Semester: Vim, Git internals, SSH, tmux
- Networking: Ch.2 — Application Layer (HTTP, DNS, FTP)
- OSTEP: Ch.13-16 — Address Spaces, Memory API, Address Translation

**📦 مخرج نهاية الأسبوع:**
- ملف `~/.vimrc` احترافي موثّق في GitHub (dotfiles repo)
- سكريبت يعمل DNS lookup لقائمة domains ويقارن response times
- ملف markdown يشرح كيف يعمل HTTP request من المتصفح حتى يصل للـ server (بكلماتك أنت)

---

### الأسبوع 3

**المواضيع:**
- Missing Semester: Command-line Environment, Debugging, Profiling
- Networking: Ch.3 — Transport Layer (TCP, UDP)
- OSTEP: Ch.36-40 — I/O, File Systems, Files & Directories

**📦 مخرج نهاية الأسبوع:**
- سكريبت Bash يراقب process معين، ويعيد تشغيله تلقائياً إذا مات (simple process watchdog)
- Wireshark capture يوضح TCP 3-way handshake مع شرح مكتوب

---

### الأسبوع 4

**المواضيع:**
- Missing Semester: Metaprogramming (Make, CI), Security
- Networking: Ch.4-5 — Network Layer, Link Layer (IP, Routing, ARP)
- OSTEP: مراجعة + Ch.53 Intro Security

**📦 مخرج نهاية الأسبوع:**
- `Makefile` بسيط يبني ويختبر ويوثق مشروعاً صغيراً
- مخطط رسمته بيدك (draw.io أو Excalidraw) يوضح رحلة packet من جهازك حتى google.com
- رفع كل dotfiles (vim, bash, tmux config) في repo منظم

---

## 🔶 الكتلة B — Core Tools
> **5 أسابيع · 12-15 ساعة/أسبوع**

> هذه الكتلة مباشرة من متطلبات إعلانات الوظائف — كل أسبوع يضيف layer فوق السابق.

### توزيع أيام الأسبوع (ثابت للكتلة كلها)

| اليوم | الموضوع |
|-------|---------|
| السبت + الاثنين | Docker |
| الأحد + الثلاثاء | Jenkins + GitLab CI |
| الأربعاء + الخميس | MySQL + Redis Admin |
| الجمعة | مشروع الأسبوع — يربط الثلاثة معاً |

---

### الأسبوع 5 — Docker Foundations + GitLab Intro + MySQL Basics

**Docker:** Images, Layers, Dockerfile best practices, docker run flags
**GitLab CI:** إنشاء account، أول `.gitlab-ci.yml`، فهم pipelines و stages
**MySQL:** التثبيت، إنشاء databases/users، أوامر أساسية، backup بـ `mysqldump`

**📦 مخرج نهاية الأسبوع:**
- Dockerfile لتطبيق Python/Node بسيط (مثلاً Flask "Hello World")
- `.gitlab-ci.yml` يبني الـ Docker image تلقائياً عند كل push
- سكريبت bash يعمل `mysqldump` للـ database ويحفظ الـ backup بـ timestamp

---

### الأسبوع 6 — Docker Networking/Volumes + Jenkins + Redis Basics

**Docker:** Networks (bridge, host, overlay)، Volumes، docker-compose
**Jenkins:** التثبيت بـ Docker، أول Declarative Pipeline، Jenkinsfile
**Redis:** التثبيت، data structures (String, Hash, List, Set)، persistence modes (RDB vs AOF)

**📦 مخرج نهاية الأسبوع:**
- `docker-compose.yml` يشغّل: تطبيق ويب + MySQL + Redis معاً بـ أمر واحد
- Jenkinsfile يبني الـ image ويرفعها على Docker Hub
- Redis CLI session موثق يوضح الفرق بين RDB و AOF مع متى تستخدم كل منهما

---

### الأسبوع 7 — Docker Advanced + GitLab CI Advanced + MySQL Replication

**Docker:** Multi-stage builds، Container security، Registry private، Resource limits
**GitLab CI:** Variables، Artifacts، Cache، Environments، deploy stage
**MySQL:** Master-Slave Replication إعداد كامل، binary logs، replication monitoring

**📦 مخرج نهاية الأسبوع:**
- Dockerfile بـ multi-stage build يخفض حجم الـ image بأكثر من 50%
- GitLab pipeline كامل: build → test → security scan → push to registry → deploy
- MySQL Replication setup بـ docker-compose (master + slave) مع README يشرح الخطوات

---

### الأسبوع 8 — Jenkins Advanced + Redis High Availability + Linux Systemd

**Jenkins:** Shared Libraries، Multi-branch pipelines، Agents، Blue Ocean
**Redis:** Redis Sentinel (HA)، Redis Cluster، Eviction Policies، Monitoring بـ redis-cli INFO
**Linux:** systemd services، journalctl، cgroups، namespace isolation

**📦 مخرج نهاية الأسبوع:**
- Jenkins Shared Library بها دوال مشتركة (مثلاً: buildDocker، pushToRegistry، notifySlack)
- Redis Sentinel setup بـ docker-compose (1 master + 2 replicas + 3 sentinels) مع failover test موثق
- systemd service file يشغل تطبيقاً تلقائياً عند boot مع restart policy

---

### الأسبوع 9 — Terraform + ربط كل الكتلة B

**Terraform:** Providers، Resources، State، Variables، Modules، Remote backend (S3)
**مراجعة وتوحيد:** ربط كل ما تعلمته في كتلة B في مشروع واحد متكامل

**📦 مخرج نهاية الأسبوع:**
**المشروع الجامع لكتلة B:**
```
Terraform يُنشئ:
└── EC2 instance على AWS
      │
      └── يثبت تلقائياً (user-data):
            ├── Docker + docker-compose
            ├── MySQL (master)
            └── Redis (standalone)

GitLab CI Pipeline:
└── push code
      ├── build Docker image
      ├── run tests
      └── deploy بـ docker-compose على الـ EC2
```
- كل الكود في GitLab repo منظم
- README كامل بخطوات التشغيل من الصفر

---

## 🔹 الكتلة C — Orchestration & Cloud
> **5 أسابيع · 12-15 ساعة/أسبوع**

### توزيع أيام الأسبوع

| اليوم | الموضوع |
|-------|---------|
| السبت + الاثنين | Kubernetes |
| الأحد + الثلاثاء | AWS + Azure |
| الأربعاء + الخميس | Monitoring (Prometheus + Grafana + Loki) |
| الجمعة | مشروع الأسبوع |

---

### الأسبوع 10 — K8s Basics + AWS Core + Prometheus Intro

**Kubernetes:** Architecture، Pods، Deployments، Services، kubectl أساسيات
**AWS:** EC2, VPC, Subnets, Security Groups, S3, IAM
**Prometheus:** التثبيت، Metrics types، أول dashboard

**📦 مخرج نهاية الأسبوع:**
- تطبيق مُنشر على local cluster (minikube) بـ Deployment + Service
- VPC على AWS بـ Terraform: public + private subnets + Internet Gateway + NAT
- Prometheus يسحب metrics من Node Exporter ويعرضها

---

### الأسبوع 11 — K8s Networking + Azure Intro + Grafana

**Kubernetes:** Ingress, ConfigMaps, Secrets, Namespaces, Resource Limits
**Azure:** Azure fundamentals، Resource Groups، AKS overview، Azure CLI
**Grafana:** Dashboards، PromQL queries، Alert rules، Notification channels

**📦 مخرج نهاية الأسبوع:**
- Ingress Controller (nginx) يوجّه traffic لـ 3 services مختلفة بـ domain paths
- Grafana dashboard كامل يعرض: CPU، Memory، HTTP requests، Error rate
- Alert rule يُرسل notification عند تجاوز CPU 80%

---

### الأسبوع 12 — Helm + AWS EKS + Loki Logging

**Kubernetes:** Helm charts، إنشاء chart من الصفر، Helm repositories، Helm hooks
**AWS:** EKS cluster إنشاء، node groups، AWS Load Balancer Controller
**Loki:** Loki + Promtail + Grafana stack، LogQL queries، Log-based alerts

**📦 مخرج نهاية الأسبوع:**
- Helm chart كامل لتطبيقك (values.yaml، templates، NOTES.txt)
- EKS cluster بـ Terraform مع managed node group
- Loki stack مُثبّت على K8s يجمع logs من كل الـ pods مع dashboard في Grafana

---

### الأسبوع 13 — K8s Advanced + MySQL/Redis على K8s + Multi-cloud

**Kubernetes:** StatefulSets، PersistentVolumes، RBAC، Network Policies، HPA
**Databases on K8s:** MySQL StatefulSet + PVC، Redis على K8s بـ Helm (bitnami/redis)
**Multi-cloud:** مقارنة عملية AWS vs Azure للـ use cases الشائعة

**📦 مخرج نهاية الأسبوع:**
- MySQL StatefulSet بـ 3 replicas + PVC + headless service على K8s
- Redis Sentinel على K8s بـ Helm chart (bitnami)
- مستند مقارنة: "متى تختار AWS vs Azure" بناءً على تجربتك العملية

---

### الأسبوع 14 — ArgoCD + Full Observability Stack + Cloud Cost

**ArgoCD:** GitOps pattern، App of Apps، Sync policies، Rollbacks
**Observability:** ربط Prometheus + Grafana + Loki + Alertmanager في stack واحد
**Cloud:** Cost optimization basics، Reserved instances، Spot instances

**📦 مخرج نهاية الأسبوع:**
**المشروع الجامع لكتلة C:**
```
EKS Cluster (Terraform) يحتوي:
├── تطبيق مُنشر بـ ArgoCD (GitOps)
├── MySQL StatefulSet + Redis (Helm)
├── Ingress (nginx) + TLS
├── Observability Stack:
│     ├── Prometheus (metrics)
│     ├── Grafana (dashboards + alerts)
│     └── Loki (logs)
└── RBAC + Network Policies
```
- كل التغييرات تمر بـ GitLab CI → ArgoCD
- README كامل + Architecture diagram

---

## 🔸 الكتلة D — Security + Portfolio
> **3 أسابيع · 12-15 ساعة/أسبوع**

---

### الأسبوع 15 — DevSecOps: Pipeline Security

**المحتوى:**
- Trivy: image scanning في GitLab CI (fail on CRITICAL)
- Snyk: dependency scanning
- SonarQube: SAST في pipeline
- Secret detection: GitLab built-in + gitleaks

**📦 مخرج نهاية الأسبوع:**
- GitLab CI pipeline بـ security gates كاملة:
  ```
  build → SAST (SonarQube) → Dependency Scan (Snyk)
       → Docker build → Image Scan (Trivy) → push
  ```
- Pipeline يرفض تلقائياً أي image بها CRITICAL vulnerability

---

### الأسبوع 16 — DevSecOps: Runtime Security + Secrets Management

**المحتوى:**
- Falco: runtime threat detection على K8s
- OPA/Gatekeeper: policy enforcement
- HashiCorp Vault: secrets management (أو AWS Secrets Manager)
- K8s RBAC: least privilege principle تطبيق عملي

**📦 مخرج نهاية الأسبوع:**
- Falco مُثبت على K8s مع rules مخصصة تُنبّه عند:
  - تشغيل shell داخل container
  - كتابة ملفات في `/etc`
- Vault يوفر DB credentials للتطبيق بدون hardcoded secrets
- OPA policy ترفض أي Pod يشتغل بصلاحية root

---

### الأسبوع 17 — المشروع التتويجي

**📦 المشروع الجامع النهائي:**

```
┌─────────────────────────────────────────────────────┐
│                   FULL DEVOPS PIPELINE               │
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
│   ├─ App Deployment (Helm chart)                     │
│   ├─ MySQL StatefulSet + Replication                 │
│   ├─ Redis Sentinel (HA)                             │
│   ├─ Ingress (nginx) + TLS (cert-manager)            │
│   ├─ RBAC + Network Policies                         │
│   ├─ Falco (runtime security)                        │
│   └─ Vault (secrets management)                      │
│         │                                            │
│         ▼                                            │
│  Observability:                                      │
│   ├─ Prometheus + Grafana (metrics + alerts)         │
│   └─ Loki + Promtail (centralized logs)              │
│                                                      │
│  Infrastructure: Terraform (AWS + Azure)             │
└─────────────────────────────────────────────────────┘
```

**ما يجب توثيقه في الـ README:**
- Architecture diagram (draw.io أو Excalidraw)
- شرح كل قرار تقني (لماذا ArgoCD؟ لماذا Loki؟ لماذا Sentinel؟)
- خطوات الـ deployment من الصفر في أقل من 10 أوامر
- Security measures المطبقة وكيف تحمي الـ cluster
- Lessons learned

---

## ملخص المخرجات الأسبوعية

| الأسبوع | المخرج الملموس |
|---------|---------------|
| 1 | سكريبت network diagnostic bash |
| 2 | Dotfiles repo + DNS comparison script |
| 3 | Process watchdog script + Wireshark analysis |
| 4 | Makefile + Network packet diagram |
| 5 | Dockerfile + GitLab pipeline + MySQL backup script |
| 6 | docker-compose (app+MySQL+Redis) + Jenkinsfile |
| 7 | Multi-stage Docker + Full GitLab pipeline + MySQL Replication |
| 8 | Jenkins Shared Library + Redis Sentinel + systemd service |
| 9 | **🏆 مشروع B:** App على AWS بـ Terraform + GitLab CI |
| 10 | K8s Deployment + AWS VPC بـ Terraform + Prometheus |
| 11 | Ingress routing + Grafana dashboards + Alerts |
| 12 | Helm chart + EKS cluster + Loki stack |
| 13 | MySQL/Redis على K8s + AWS vs Azure comparison doc |
| 14 | **🏆 مشروع C:** Full EKS stack بـ GitOps + Observability |
| 15 | GitLab CI بـ security gates كاملة |
| 16 | Falco + Vault + OPA policies |
| 17 | **🏆 المشروع التتويجي النهائي** |

---

## المهارات المكتسبة من OSSU

| المقرر | الفائدة المباشرة لـ DevOps |
|--------|--------------------------|
| The Missing Semester | Shell scripting عميق، Git internals، SSH mastery، tmux |
| Computer Networking | فهم TCP/IP، DNS، HTTP — أساس كل cloud networking |
| OS: Three Easy Pieces | لماذا الـ Containers تعمل هكذا، process isolation، file systems |

---

## تحليل متطلبات الوظائف Mid-Level DevOps (مصر)

بناءً على إعلانات حقيقية، هذه الخطة تغطي:

| المطلوب | الكتلة | الأسبوع |
|---------|--------|---------|
| Docker & Kubernetes | B + C | 5-14 |
| Helm Charts | C | 12 |
| AWS + Azure + Oracle Cloud | C | 10-14 |
| Jenkins (must) | B | 6-8 |
| GitLab CI (must) | B | 5-9 |
| MySQL Admin | B | 5-9 |
| Redis Admin | B | 6-9 |
| Linux Advanced | A + B | 1-9 |
| Monitoring & Observability | C | 10-14 |
| Security / DevSecOps | D | 15-16 |

---

## الشهادات المقترحة (بعد إنهاء الخطة)

1. **CKA** — Certified Kubernetes Administrator (الأهم للسوق المصري)
2. **AWS Solutions Architect Associate**
3. **Terraform Associate** — HashiCorp
4. **GitLab Certified CI/CD Associate** — مجاني وسريع
5. **CKS** — Certified Kubernetes Security Specialist (بعد CKA)

---

## موارد أساسية

### كتب
- **"The DevOps Handbook"** — Gene Kim — فلسفة وثقافة DevOps
- **"Site Reliability Engineering"** — Google — مجاني على [sre.google/books](https://sre.google/books/)
- **"Kubernetes in Action"** — Marko Luksa
- **OSTEP** — [pages.cs.wisc.edu/~remzi/OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) — مجاني

### منصات تدريب عملي
- [KodeKloud](https://kodekloud.com/) — أفضل منصة للـ hands-on labs
- [Killercoda](https://killercoda.com/) — سيناريوهات تفاعلية مجانية
- [Play with Kubernetes](https://labs.play-with-k8s.com/) — مجاني في المتصفح
- [HashiCorp Learn](https://developer.hashicorp.com/terraform/tutorials) — Terraform مجاني

### الـ CI/CD المحددة
- [Missing Semester MIT](https://missing.csail.mit.edu/)
- [GitLab CI/CD Docs](https://docs.gitlab.com/ee/ci/)
- [Jenkins Documentation](https://www.jenkins.io/doc/)

---

## نصائح للتطبيق

**قِس تقدمك بالـ output لا بالساعات.** كل أسبوع لازم ينتهي بشيء على GitHub.

**جلستان بساعتين أفضل من جلسة واحدة بأربع ساعات** — الـ Interleaving يفشل مع الجلسات الطويلة المتفرقة.

**أسبوع مراجعة كل شهر** — لا موضوع جديد، فقط تعمّق وبناء شيء أكبر مما سبق.

**وثّق كل شيء بالعربية أولاً ثم بالإنجليزية** — الفهم الحقيقي يظهر حين تشرح بلغتك.

---

*النسخة 2.0 — مايو 2026 · مبنية على OSSU + تحليل سوق العمل المصري (Mid DevOps Engineer)*
