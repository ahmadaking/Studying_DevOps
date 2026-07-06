# خارطة الطريق — النسخة 5.0

### من مشغّل أدوات إلى مهندس SRE حقيقي

---

> **الهدف القريب:** دور DevOps أقوى خلال 4 أشهر  
> **الهدف البعيد:** مهندس SRE / Infrastructure بفهم عميق لا مجرد أدوات  
> **المدة الإجمالية:** 16 أسبوعاً × 11-15 ساعة/أسبوع

---

## فلسفة الخطة — ثلاثة مبادئ لا تُكسر

**١. كل مفهوم نظري = تطبيق عملي فوري**  
اقرأ عن DNS صباحاً، شغّل `dig` و`Wireshark` مساءً على نفس المفهوم. النظرية المنفصلة عن الممارسة تتبخر خلال أسبوعين.

**٢. لكل مشكلة: 20 دقيقة تفكير ذاتي قبل سؤال الـ AI**  
اكتب فرضيتك. جرّب. ثم استخدم الـ AI للتحقق فقط. هذه العادة وحدها — إذا التزمت بها يومياً — ستبنيك مهندساً مختلفاً خلال سنة.

**٣. لا أسبوع بدون output على GitHub**  
قِس تقدمك بالمخرجات لا بالساعات. repo فارغ في نهاية الأسبوع = لم يحدث شيء.

---

## الخريطة المفاهيمية — لماذا يوجد كل مكون

افهم هذا الإطار قبل أن تبدأ أي أسبوع. كل أداة لها سبب وجود ومشكلة تحلّها:

|المكون|لماذا يوجد؟|ماذا يحل؟|
|---|---|---|
|**Linux / OS**|البرمجيات تحتاج بيئة للعيش واستهلاك موارد|عزل العمليات، إدارة الذاكرة والـ I/O|
|**Networking**|الأنظمة الحديثة لا تعمل بمعزل|توصيل الطلبات بأمان وسرعة، توزيع الأحمال|
|**Containers**|مشكلة "يعمل على جهازي" بسبب اختلاف البيئات|تعبئة التطبيق مع اعتماداته في وحدة واحدة|
|**CI/CD**|التسليم اليدوي بطيء ومعرّض لخطأ بشري|تحويل الكود لمنتج آلي موثوق ومتكرر|
|**IaC / Terraform**|إنشاء السيرفرات بالـ Console غير قابل للتكرار|جعل البنية التحتية قابلة للإصدار كالكود|
|**Kubernetes**|إدارة 1000 حاوية يدوياً مستحيلة|أتمتة الجدولة، التوسع، والشفاء الذاتي|
|**Observability**|الأنظمة الموزعة معتمة — لا يمكن إصلاح ما لا تراه|رؤية الحالة الداخلية عبر metrics وlogs وtraces|
|**Security**|كل ربط بالعالم الخارجي = نقطة اختراق|ينسج في كل طبقة، ليس طبقة نهائية|

---

## عادة أسبوعية ثابتة — طوال الـ 16 أسبوعاً

**تحليل postmortem واحد كل أسبوع**

اقرأ حادثة حقيقية من:

- [Google SRE Book — Appendix](https://sre.google/books/)
- [Cloudflare Blog — Incidents](https://blog.cloudflare.com/tag/outage/)
- [Stripe Engineering Blog](https://stripe.com/blog/engineering)

اسأل عن كل حادثة: ما الذي فشل؟ لماذا؟ ما القرار الذي اتُّخذ؟ ماذا كنت ستفعل أنت؟



### عادة الـ Postmortem الأسبوعية — هل تستحق؟

هذه مختلفة عن الكتب — وفائدتها حقيقية لكن لسبب واحد محدد:

**في المقابلات يُسأل كثيراً:** "أخبرني عن مشكلة production واجهتها وكيف حللتها."

أنت عملت في production حقيقي — لكن تجربتك محدودة ببيئة Odoo على DigitalOcean. قراءة postmortem حقيقي من Cloudflare أو Stripe تعطيك:

- مفردات للحديث عن الأعطال بشكل احترافي
- أنماط تفكير منهجية عند التشخيص
- أمثلة حقيقية تستطيع الإشارة إليها في المقابلة

**لكن — 15 دقيقة أسبوعياً كافية تماماً.** ليست عادة يومية ولا كتباً كاملة.

---

### التوصية النهائية

|المورد|القرار|
|---|---|
|SRE Book كاملاً|❌ لا — بعد إنهاء الخطة بسنة|
|SRE Book Appendix (postmortems فقط)|✅ 15 دقيقة أسبوعياً|
|The SRE Workbook|❌ احذفه من الخطة|
|Building Secure & Reliable Systems|❌ احذفه من الخطة|
|Cloudflare/Stripe incidents|✅ أفضل من SRE Book لمستواك الحالي|


---

## الكتلة A — الأساس الهندسي الحقيقي

> **أسابيع 1-4 | الهدف: فهم لماذا — لا فقط كيف**

### الأسبوع 1 — Linux من الداخل

**المفهوم الجوهري:** الحاويات والعمليات لا تعيش في فراغ — تعيش في kernel.

||المحتوى|
|---|---|
|**النظري**|Processes, memory management, I/O, cgroups, namespaces|
|**العملي**|`strace`, `perf`, `/proc`, `lsof`, `ss`, `dmesg`|
|**التحدي**|خذ آخر مشكلة إنتاجية حللتها بالـ AI — حلّها الآن بنفسك من `/proc` و`man pages`|

**المخرج:** سكريبت Bash يُشخّص مشكلة حقيقية (استهلاك ذاكرة، process مجمّد، port محتل) ويكتب النتائج في log مُنظَّم.

**المصادر:**

- UNIX/Linux System Administration Handbook — فصول الـ processes والـ networking فقط
- `man` pages مباشرةً
- KodeKloud: Linux Basics

---

### الأسبوع 2 — Networking العملي

**المفهوم الجوهري:** كل request في تطبيقك يسلك طريقاً من 7 طبقات — عدم فهمها = عمى عند الأعطال.

||المحتوى|
|---|---|
|**النظري**|DNS resolution, TCP 3-way handshake, TLS, HTTP/1.1 vs HTTP/2|
|**العملي**|`curl -v`, `dig`, `tcpdump`, `Wireshark`, `ss`, `traceroute`|
|**التحدي**|شغّل `Wireshark` وأنت تفتح موقع Odoo الخاص بك — ارسم الـ request رحلة كاملة|

**المخرج:** ملف markdown يشرح بكلامك أنت رحلة `docker pull` كاملة: من الأمر حتى وصول الـ image — DNS، HTTP، TLS، Registry، Layers.

**المصادر:**

- [High Performance Browser Networking](https://hpbn.co/) — مجاني، الأفضل عملياً
- DigitalOcean Docs: "Understanding Nginx HTTP Proxying"
- مقال: "What happens when you type google.com" (النسخة التقنية)

> **ملاحظة مهمة:** لا تقرأ Computer Networking: A Top-Down Approach كاملاً — 70% منه للـ network engineers لا لـ DevOps. الفصول 1-3 فقط إذا أردت نظرية إضافية.

---

### الأسبوع 3 — Docker من الداخل

**المفهوم الجوهري:** الحاوية ليست VM — هي مجرد process معزولة بـ namespaces وcgroups.

||المحتوى|
|---|---|
|**النظري**|Linux namespaces, cgroups, union filesystem, image layers|
|**العملي**|Dockerfile (multi-stage), Docker networks, volumes, `docker-compose`|
|**الربط**|كل network في Docker لها subnet حقيقي — شغّل `docker network inspect` وابحث عن الـ IP range|

**المخرج:** تطبيق Odoo مُعبَّأ بالكامل بـ `docker-compose` مع شبكتين منفصلتين:

- `frontend-network`: Nginx + Odoo
- `backend-network`: Odoo + Postgres فقط

مع Wireshark screenshot يثبت عزل الشبكتين وdiagram بـ Excalidraw يشرح الـ routing.

**المصادر:**

- Docker Deep Dive — Nigel Poulton (الفصول 1-8)
- Docker Official Docs: Networking + Storage
- KodeKloud: Docker for Beginners

---

### الأسبوع 4 — أول CI/CD Pipeline حقيقي

**المفهوم الجوهري:** "البنية كمنتج" — أي كود يُدفع يجب أن يُبنى ويُوزَّع تلقائياً.

||المحتوى|
|---|---|
|**النظري**|Build artifacts, pipeline stages, secrets management في CI|
|**العملي**|GitHub Actions: triggers, jobs, steps, matrix builds|
|**التحدي**|اكتب الـ YAML يدوياً بدون نسخ — افهم كل سطر|

**المخرج:** GitHub Actions workflow يعمل عند كل `push`:

1. يبني صورة Docker للتطبيق
2. يُشغّل test بسيط
3. يرفع الصورة لـ Docker Hub بـ tag صحيح

**المصادر:**

- GitHub Actions Documentation: "Understanding GitHub Actions"
- TechWorld with Nana: GitHub Actions Tutorial

---

## الكتلة B — السحابة والبنية التحتية ككود

> **أسابيع 5-8 | الهدف: من ClickOps إلى Infrastructure as Code حقيقي**

> **يبدأ من الأسبوع 6:** ساعة واحدة أسبوعياً لـ system design — سيناريو واحد من Grokking + كتابة design doc بنفسك.

---

### الأسبوع 5 — AWS Networking أساسيات

**المفهوم الجوهري:** السحابة ليست سحراً — هي سيرفرات في مكان آخر تُدار بـ APIs.

||المحتوى|
|---|---|
|**النظري**|VPC, Subnets (public/private), Internet Gateway, NAT, Security Groups, IAM|
|**العملي**|إنشاء كل شيء يدوياً في الـ Console أولاً — افهم قبل أن تؤتمت|
|**التحدي**|ارسم diagram يشرح لماذا تضع الـ DB في private subnet لا public|

**المخرج:** تطبيقك يعمل على EC2 داخل VPC مع Public/Private Subnets. ملف README يشرح كل قرار شبكي اتخذته.

**المصادر:**

- Adrian Cantrill: AWS SAA — أجزاء VPC وIAM (الأفضل للفهم العميق)
- KodeKloud: AWS Basics

---

### الأسبوع 6 — Terraform

**المفهوم الجوهري:** ما بُني بالـ Console لا يمكن مراجعته ولا تكراره ولا التراجع عنه.

||المحتوى|
|---|---|
|**النظري**|State management, providers, resources, modules, remote backend (S3)|
|**العملي**|احذف ما فعلته في الأسبوع 5 وأعد بناءه بـ Terraform كاملاً|
|**التحدي**|استخدم `variables.tf` + `outputs.tf` + `modules/` من اليوم الأول|

**المخرج:** Terraform code ينشئ:

- VPC + Subnets + Security Groups
- EC2 instance
- RDS PostgreSQL (بدل Postgres على EC2)

مع Remote backend على S3 وملف `README.md` يشرح تشغيل المشروع من الصفر.

**المصادر:**

- Terraform: Up & Running — Yevgeniy Brikman (الفصول 1-4)
- HashiCorp Learn: Terraform Tutorials

---

### الأسبوع 7 — CI/CD إلى AWS

**المفهوم الجوهري:** من دفع الكود إلى تحديث السيرفر السحابي — حلقة التغذية الكاملة.

||المحتوى|
|---|---|
|**النظري**|AWS ECR, IAM roles for GitHub Actions, deployment strategies|
|**العملي**|GitHub Actions: build → Trivy scan → push to ECR → SSH deploy to EC2|
|**الأمان**|Trivy يفحص الصورة — الـ pipeline يفشل عند وجود CRITICAL vulnerability|

**المخرج:** Pipeline كامل:

```
git push
  → build Docker image (multi-stage)
  → Trivy scan → fail if CRITICAL
  → push to AWS ECR
  → deploy to EC2 (pull + restart)
```

**المصادر:**

- GitHub Actions Docs: "Deploying to AWS"
- Trivy Documentation

---

### الأسبوع 8 — مشروع كتلة B الجامع

**الهدف:** repo GitHub احترافي كامل قابل للعرض في المقابلة.

**المشروع:**

```
Infrastructure (Terraform):
├── VPC + Public/Private Subnets
├── Security Groups (least privilege)
├── EC2 (app server)
└── RDS PostgreSQL (private subnet)

CI/CD (GitHub Actions):
├── Build Docker image (multi-stage)
├── Trivy security scan
├── Push to AWS ECR
└── SSH deploy to EC2

Documentation:
├── Architecture diagram (Excalidraw)
├── README: كل قرار هندسي + لماذا
└── Runbook: تشغيل المشروع من الصفر في 10 أوامر
```

---

## الكتلة C — Kubernetes والـ Observability

> **أسابيع 9-12 | الهدف: تشغيل وإصلاح أنظمة حقيقية على K8s**

---

### الأسبوع 9 — Kubernetes الأساسيات

**المفهوم الجوهري:** K8s هو نظام تشغيل لمجموعة سيرفرات — يدير دورة حياة التطبيقات.

||المحتوى|
|---|---|
|**النظري**|K8s architecture: API server, scheduler, etcd, kubelet, kube-proxy|
|**العملي**|`kubectl`, Pods, Deployments, Services, Minikube محلياً|
|**القاعدة**|اقرأ K8s docs من زاوية "لماذا صمّموه هكذا" — لا فقط "كيف أستخدمه"|

**المخرج:** Odoo + Postgres يعملان على Minikube مع:

- Deployment للتطبيق
- ClusterIP Service للـ Postgres
- NodePort Service للوصول الخارجي

**المصادر:**

- Kubernetes: Up and Running (الفصول 1-5)
- KodeKloud: Kubernetes for Beginners
- Killercoda: K8s Scenarios

---

### الأسبوع 10 — K8s Production Debugging

**المفهوم الجوهري:** K8s لا يخبرك صراحةً لماذا فشل — أنت من يجب أن يسأل بالطريقة الصحيحة.

||المحتوى|
|---|---|
|**النظري**|Resource limits, QoS classes, eviction, network policies|
|**العملي**|ConfigMaps, Secrets, PV/PVC, Ingress Controller (Nginx)|
|**التحدي**|ابنِ lab لكل سيناريو فشل واحذ بنفسك: OOMKilled / CrashLoopBackOff / ImagePullBackOff|

**المخرج:** repo يحتوي على 5 سيناريوهات K8s failure موثّقة مع:

- كيف تظهر المشكلة
- أوامر التشخيص المستخدمة
- الحل الصحيح ولماذا

**المصادر:**

- Kubernetes Official Docs: "Tasks — Configure Pods and Containers"
- Killercoda: K8s Troubleshooting Scenarios

---

### الأسبوع 11 — EKS + Helm + ArgoCD

**المفهوم الجوهري:** GitOps = المستودع هو مصدر الحقيقة الوحيد للبنية التحتية.

||المحتوى|
|---|---|
|**النظري**|Managed K8s benefits, Helm chart structure, GitOps pattern|
|**العملي**|EKS cluster بـ Terraform، Helm chart خاص بالتطبيق، ArgoCD يراقب الـ repo|
|**التحدي**|الـ pipeline لا ينشر مباشرةً — يُحدّث الـ Helm chart فقط، وArgoCD يلتقط التغيير|

**المخرج:** GitOps flow كامل:

```
git push code
  → GitHub Actions: build + scan + push to ECR
  → GitHub Actions: update Helm chart values (image tag)
  → ArgoCD detects change → deploys to EKS automatically
```

**المصادر:**

- Adrian Cantrill: EKS Course (أو AWS EKS Workshop المجاني)
- ArgoCD Official Documentation
- TechWorld with Nana: Helm Tutorial + ArgoCD Tutorial

---

### الأسبوع 12 — Observability كاملاً

**المفهوم الجوهري:** Metrics تخبرك ماذا حدث. Logs تخبرك لماذا. Traces تخبرك أين.

||المحتوى|
|---|---|
|**النظري**|The three pillars: metrics, logs, traces — متى تستخدم كل منها|
|**العملي**|Prometheus + Grafana + Loki (بـ Helm على EKS)، HPA للتوسع التلقائي|
|**التحدي**|اصنع alert تنبّهك قبل أن يشتكي المستخدم|

**المخرج:** Observability stack كامل على EKS:

- Prometheus يجمع metrics من كل الـ Pods
- Grafana dashboard: CPU/RAM/HTTP requests/Error rate/Latency
- Loki يجمع logs مركزياً مع LogQL queries
- Alert rule: تنبيه عند تجاوز Memory 80% لأكثر من 5 دقائق
- HPA: يتوسع تلقائياً عند ارتفاع الـ load

**المصادر:**

- Prometheus: Up & Running (الفصول 1-4)
- TechWorld with Nana: Prometheus + Grafana Tutorial

---

## الكتلة D — الأمان + المشروع التتويجي + المقابلات

> **أسابيع 13-16 | الهدف: portfolio قابل للعرض + استعداد كامل للتوظيف**

---

### الأسبوع 13 — DevSecOps أساسيات

**المفهوم الجوهري:** الأمان ينسج في كل طبقة — لا يُضاف في النهاية.

||المحتوى|
|---|---|
|**النظري**|Shift-left security, CVE severity levels, least privilege principle|
|**العملي**|Trivy في CI، K8s RBAC، AWS IAM best practices|
|**التحدي**|الـ pipeline يرفض أي image فيها CRITICAL vulnerability — لا استثناءات|

**المخرج:** Security gates في الـ pipeline:

```
build
  → SAST scan
  → Docker build
  → Trivy scan → FAIL if CRITICAL CVE found
  → push to registry (only if all passed)
  → deploy
```

مع K8s RBAC يمنع التطبيق من حذف Pods أخرى أو الوصول لـ namespaces أخرى.

**المصادر:**

- Trivy Documentation
- AWS IAM Best Practices
- Kubernetes RBAC Documentation

---

### الأسبوع 14 — إعداد المقابلات

**المفهوم الجوهري:** المقابلة لا تقيس ما تعرفه — تقيس كيف تفكر تحت الضغط.

||المحتوى|
|---|---|
|**النظري**|System design principles: scalability, reliability, tradeoffs|
|**العملي**|3 سيناريوهات system design كاملة مكتوبة كـ design docs|
|**التحدي**|لكل قرار في الـ design doc اسأل: "لماذا هذا وليس البديل؟"|

**سيناريوهات مقترحة:**

- "صمّم CI/CD pipeline لفريق مكوّن من 50 مطوراً"
- "صمّم نظام backup وrecovery لقاعدة بيانات 500GB"
- "صمّم observability stack لتطبيق يخدم مليون مستخدم"

**لغة المقابلة — من خارطة Architect:**

|لا تقل|قل بدلاً من ذلك|
|---|---|
|"أنا أعرف Docker"|"أصمم أنظمة stateless تتوسع أفقياً باستخدام الحاويات، وأستخدم K8s لضمان الصمود عند الفشل"|
|"أنا أعرف Terraform"|"أتجنب الـ ClickOps وأضمن أن البنية التحتية قابلة للتدقيق وإعادة البناء بأمر واحد"|
|"أنا أعرف Prometheus"|"أبني جهازاً عصبياً للنظام يتيح لي رؤية الحالة الداخلية قبل أن يشتكي المستخدم"|

**المصادر:**

- Grokking the System Design Interview
- Google SRE Book — فصول SLO/SLI/Error Budgets

---

### الأسبوعان 15-16 — المشروع التتويجي

**الهدف:** هذا ما تحمله للمقابلة وتشرحه بثقة. لا يهم أن التطبيق Odoo — يهم البنية التحتية.

```
┌─────────────────────────────────────────────────────┐
│              FULL DEVOPS PIPELINE V4.0              │
│                                                     │
│  Developer pushes code                              │
│         │                                           │
│         ▼                                           │
│  GitHub Actions:                                    │
│   ├── Multi-stage Docker build                      │
│   ├── Trivy security scan (fail on CRITICAL)        │
│   ├── Push to AWS ECR                               │
│   └── Update Helm chart (image tag only)            │
│         │                                           │
│         ▼                                           │
│  ArgoCD detects change → deploys to EKS             │
│         │                                           │
│         ▼                                           │
│  AWS EKS Cluster (Terraform):                       │
│   ├── App Deployment + HPA (auto-scaling)           │
│   ├── RDS PostgreSQL (private subnet)               │
│   ├── Ingress (nginx) + TLS                         │
│   ├── K8s RBAC + Network Policies                   │
│   └── Helm chart مخصص                              │
│         │                                           │
│         ▼                                           │
│  Observability:                                     │
│   ├── Prometheus (metrics + alerts)                 │
│   ├── Grafana (dashboards)                          │
│   └── Loki + Promtail (centralized logs)            │
│                                                     │
│  Infrastructure: Terraform (VPC + EKS + RDS)        │
└─────────────────────────────────────────────────────┘
```

**ما يجب توثيقه في الـ README:**

- Architecture diagram بـ Excalidraw
- شرح كل قرار تقني: لماذا ArgoCD؟ لماذا Loki؟ لماذا RDS وليس Postgres على K8s؟
- خطوات تشغيل المشروع من الصفر في أقل من 10 أوامر
- Security measures المطبقة وكيف تحمي النظام
- Lessons learned — ما الذي كان صعباً وكيف حللته

---

## ملخص المخرجات الأسبوعية

|الأسبوع|الكتلة|المخرج الملموس على GitHub|
|---|---|---|
|1|A|سكريبت diagnostic لـ Linux + حل مشكلة إنتاجية بدون AI|
|2|A|شرح رحلة docker pull كاملة + Wireshark screenshot|
|3|A|docker-compose بشبكتين معزولتين + Excalidraw diagram|
|4|A|GitHub Actions pipeline: build + test + push|
|5|B|VPC + EC2 يدوي + README يشرح كل قرار شبكي|
|6|B|نفس البنية بالكامل بـ Terraform + Remote backend|
|7|B|Pipeline كامل: build → scan → push ECR → deploy|
|8|B|**مشروع B الجامع:** Terraform + CI/CD + Architecture diagram|
|9|C|Odoo على Minikube مع Deployment + Services|
|10|C|5 سيناريوهات K8s failure مع diagnosis وحلول موثّقة|
|11|C|GitOps flow كامل: GitHub Actions → ArgoCD → EKS|
|12|C|Observability stack: Prometheus + Grafana + Loki + HPA|
|13|D|Pipeline بـ security gates + K8s RBAC|
|14|D|3 design docs لسيناريوهات system design|
|15-16|D|**المشروع التتويجي الكامل**|

---

## تحليل تغطية متطلبات وظائف Mid DevOps

|المطلوب في إعلانات الوظائف|الكتلة|مستوى التغطية|
|---|---|---|
|Linux Advanced|A|عميق — من الداخل|
|Docker & Kubernetes|A + C|متقدم|
|Helm Charts|C|كامل|
|AWS Cloud|B + C|كامل|
|GitHub Actions / CI/CD|A + B|متقدم|
|Terraform / IaC|B|كامل|
|Monitoring & Observability|C|كامل|
|Security / DevSecOps|D|أساسيات محترفة|
|System Design|B + D|كافٍ للمقابلات|
|Networking Internals|A|عملي وعميق|

---

## الشهادات المقترحة بعد إنهاء الخطة

**الترتيب حسب ROI في سوق مصر:**

1. **CKA** — Certified Kubernetes Administrator (الأهم والأكثر طلباً)
2. **AWS Solutions Architect Associate** — يُثبت فهم السحابة
3. **Terraform Associate** — HashiCorp (سريع ومفيد)

---

## المصادر الأساسية — مرجع سريع

### الكتب (مرتّبة حسب الأولوية)

|الكتاب|متى تقرأه|ملاحظة|
|---|---|---|
|UNIX/Linux System Administration Handbook|الكتلة A|فصول مختارة فقط|
|Terraform: Up & Running|الكتلة B|الفصول 1-4 كافية|
|Kubernetes: Up and Running|الكتلة C|الفصول 1-5 كبداية|
|Prometheus: Up & Running|الكتلة C|الفصول 1-4|
|Google SRE Book|طوال الخطة|مجاني على sre.google|
|Grokking System Design|من الأسبوع 6|سيناريو واحد أسبوعياً|
|High Performance Browser Networking|الكتلة A|مجاني على hpbn.co|

### ما لا تقرأه في الـ 4 أشهر

|الكتاب|السبب|
|---|---|
|Computer Networking: Top-Down Approach|70% منه لـ network engineers — ROI منخفض جداً|
|Linux Kernel Development|لكاتبي الـ drivers — لا صلة بهدفك|
|CSAPP + OS Concepts|ممتازان لكن للسنة 2+ بعد بناء أساس عملي|

### منصات التدريب

- [KodeKloud](https://kodekloud.com/) — الأفضل للـ hands-on labs
- [Killercoda](https://killercoda.com/) — سيناريوهات تفاعلية مجانية
- [HashiCorp Learn](https://developer.hashicorp.com/terraform/tutorials) — Terraform مجاني
- [Missing Semester MIT](https://missing.csail.mit.edu/) — Shell وGit من الداخل — مجاني

---

## تقدير الوقت الواقعي

|الأفق الزمني|مستوى المهندس الذي يمكن الوصول إليه|
|---|---|
|**4 أشهر منضبطة**|DevOps يفهم ما يفعله، يحل مشاكل الإنتاج بتفكيره، يتحدث بلغة SRE في المقابلات|
|**سنة كاملة**|SRE حقيقي يفهم tradeoffs، يصمم أنظمة موثوقة، يقود incident response|
|**3 سنوات**|Staff Engineer يفكر من المبادئ الأولى، يصمم من الصفر، لا يحتاج يسأل أحداً|

---

## القاعدة الذهبية — تكررها كل أسبوع

> **كل مفهوم نظري = تطبيق عملي فوري + postmortem حقيقي تحلله + output على GitHub**
> 
> لا نظرية بدون ممارسة. لا ممارسة بدون فهم. لا أسبوع بدون مخرج.

---

_النسخة 4.0 — مايو 2026_  
_مبنية على: خارطة Claude + خارطة Senior DevOps Architect + خارطة OSSU 3.0_  
_مُحسَّنة لـ: مهندس DevOps عملي، 11-15 ساعة/أسبوع، هدف توظيف + نمو عميق_