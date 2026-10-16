

# Phase 0 — Senior DevOps Mental Model

DevOps vs SRE vs Platform Engineering
Infrastructure vs Platform
Application vs Infrastructure responsibilities
Immutable infrastructure
Infrastructure as Code
Configuration management
CI vs CD
Continuous Delivery vs Continuous Deployment
High Availability
Scalability
Reliability
Disaster Recovery
RTO / RPO
Stateless vs Stateful
Horizontal vs Vertical scaling
Single point of failure
Blast radius
Observability
Automation
سؤال Senior أساسي:
"You have a production application. How would you design the platform to run it?"
عايزك بعد الخطة تكون قادر تبدأ الإجابة من:
requirements → architecture → infrastructure → deployment → networking → security → observability → operations.


اشرحلى دول بالتفاصيل

  

Phase 0 — Senior DevOps Mental Model

  

DevOps vs SRE vs Platform Engineering

Infrastructure vs Platform

Application vs Infrastructure responsibilities

Immutable infrastructure

Infrastructure as Code

Configuration management

CI vs CD

Continuous Delivery vs Continuous Deployment

High Availability

Scalability

Reliability

Disaster Recovery

RTO / RPO

Stateless vs Stateful

Horizontal vs Vertical scaling

Single point of failure

Blast radius

Observability

Automation

سؤال Senior أساسي:

"You have a production application. How would you design the platform to run it?"

عايزك بعد الخطة تكون قادر تبدأ الإجابة من:

requirements → architecture → infrastructure → deployment → networking → security → observability → operations.

هذا الدليل يمثل اللبنة الأساسية لليوميات والتفكير المعماري لمهندس الـ **Senior DevOps / Platform Architect**. يركز على الانتقال من مجرد تنفيذ الأوامر إلى فهم فلسفة الأنظمة الموزعة وتصميم البنى التحتية القابلة للتوسع والصمود.

## الجزء الأول: مفاهيم النموذج الذهني (Mental Model)

### 1. الأدوار ونماذج العمل (Operating Models)

- **DevOps vs SRE vs Platform Engineering:**
    
    - **DevOps:** ثقافة وفلسفة تهدف لإزالة الفواصل بين التطوير (Dev) والعمليات (Ops). تهدف لتسريع الدورة البرمجية مع الحفاظ على الجودة.
        
    - **SRE (Site Reliability Engineering):** تطبيق عملي هندسي لفلسفة DevOps (تطبيق المبدأ الشهير: `class SRE implements DevOps`). تركز على جعل الأنظمة موثوقة وقابلة للتوسع باستخدام كود برمجي بدلاً من العمل اليدوي، وتدار عبر مؤشرات وأهداف الخدمة (SLIs/SLOs) وميزانية الأخطاء (Error Budgets).
        
    - **Platform Engineering:** النموذج الحديث في الشركات الكبرى. يركز على بناء "منصة داخلية للمطورين" (Internal Developer Platform - IDP) توفر مسارات جاهزة وآمنة (Golden Paths)، بحيث يتمكن المطور من نشر وتطوير تطبيق بمبدأ الخدمة الذاتية (Self-Service) دون الحاجة للانتظار أو إزعاج فريق البنية التحتية.
        
- **Infrastructure vs Platform:**
    
    - **Infrastructure:** الموارد الخام للبنية التحتية مثل الخوادم (VMs)، الشبكات (VPCs)، قواعد البيانات، والموزعات (Load Balancers).
        
    - **Platform:** طبقة التجريد (Abstraction) التي تبنى فوق البنية التحتية لتسهيل حياة المطور (مثل Kubernetes، شبكات الخدمات Service Mesh، أدوات الـ CI/CD، وأنظمة المراقبة).
        
- **Application vs Infrastructure Responsibilities:**
    
    - **مسؤولية تطبيق (Application):** كتابة الكود البرمجي، منطق العمل (Business Logic)، تحسين استعلامات قواعد البيانات، استخراج المتركس (Application Metrics)، واختبارات الوحدة (Unit Testing).
        
    - **مسؤولية بنية تحتية (Infrastructure):** توفير بيئة التشغيل (Runtime)، بيئة الشبكات والتأمين، التوسع التلقائي (Auto-scaling)، إدارة الأسرار (Secrets)، والتأكد من استمرارية الخدمة (Uptime & High Availability).
        

### 2. فلسفات البنية التحتية والأتمتة

- **Immutable Infrastructure (البنية التحتية غير القابلة للتعديل):**
    
    - عدم تعديل الخوادم أو الحاويات بعد تشغيلها في بيئة الإنتاج نهائياً (إلغاء أفكار مثل `SSH` و `apt-get upgrade` على سيرفر يعمل).
        
    - **الأسلوب:** عند وجود تحديث، يتم بناء صورة جديدة بالكامل (AMI أو Container Image) واستبدال القديمة بها.
        
    - **الفائدة:** القضاء على مشكلة التباين البيئي (Configuration Drift) وضمان إمكانية إعادة التكرار والتأكد من نتائج الاختبارات.
        
- **Infrastructure as Code - IaC (البنية التحتية ككود):**
    
    - إدارة وتعريف البنية التحتية باستخدام ملفات برمجية قابلة للقراءة ومحفوظة في نظام إدارة النسخ (Git)، بدلاً من إعدادها يدوياً من خلال لوحة التحكم (Console).
        
    - **الأدوات:** Terraform, OpenTofu, Pulumi.
        
- **Configuration Management (إدارة الإعدادات):**
    
    - أتمتة تهيئة الخوادم وإدارة الحزم والملفات الداخلية ونظام التشغيل بعد إنشائه.
        
    - **الأدوات:** Ansible, Chef, Puppet. (في العالم الحديث القائم على الحاويات و Kubernetes، قل الاعتماد عليها لصالح الصور الجاهزة Immutable Images و ConfigMaps/Helm).
        

### 3. خطوط التجميع والتسليم (Pipelines)

- **CI vs CD:**
    
    - **CI (Continuous Integration):** الدمج المستمر لكود المطورين في المستودع الرئيسي عدة مرات يومياً، مع تشغيل آلي للبناء (Build) والاختبارات (Automated Tests) لضمان عدم كسر التطبيق.
        
    - **CD (Continuous Delivery / Deployment):** أتمتة مرحلة ما بعد الـ CI ونقل الكود المصنوع إلى البيئات المختلفة.
        
- **Continuous Delivery vs Continuous Deployment:**
    
    - **Continuous Delivery (التسليم المستمر):** التغييرات تُختبر وتُجهز تلقائياً لتكون صالحة للانطلاق للإنتاج في أي لحظة، ولكن قرار النشر الفعلي للإنتاج (Production Release) يتطلب **موافقة يدوية** (Manual Approval).
        
    - **Continuous Deployment (النشر المستمر):** كل تغيير يمر من الاختبارات التلقائية يذهب **فوراً وبشكل آلي بالكامل** إلى بيئة الإنتاج دون أي تدخل بشري.
        

### 4. الاعتمادية والمرونة (Resilience & Scalability)

- **High Availability - HA (التوافر العالي):**
    
    - تصميم النظام ليعمل دون انقطاع لفترات طويلة جداً (مثلاً 99.99% Uptime) من خلال توزيع المكونات وإلغاء نقاط الفشل الفردية، بحيث إذا تعطل عنصر لا تتأثر الخدمة الكلية.
        
- **Scalability (القابلية للتوسع):**
    
    - قدرة النظام على التعامل مع زيادة حجم العمل أو زيارات المستخدمين (Workload) عن طريق إضافة موارد بنية تحتية بسلاسة.
        
- **Reliability (الموثوقية):**
    
    - احتمالية أن يؤدي النظام الوظيفة المطلوبة منه بنجاح وبدون أخطاء خلال فترة زمنية محددة وتحت ظروف معينة.
        
- **Disaster Recovery - DR (التعافي من الكوارث):**
    
    - الخطة والعمليات التقنية المستخدمة لإعادة تشغيل النظام وبياناته في حال حدوث كارثة كبرى (مثل انهيار مركز بيانات بالكامل أو خطأ بشرى أدى لمسح البيانات).
        
- **RTO / RPO:**
    
    - **RTO (Recovery Time Objective):** أقصى زمن مسموح به لتوقف الخدمة (كم من الوقت تستغرق لاستعادة النظام بعد الكارثة؟).
        
    - **RPO (Recovery Point Objective):** أقصى قدر مسموح به من فقدان البيانات يقاس بالزمن (كم حجم البيانات التي يمكن تحمل فقدانها منذ آخر نسخة احتياطية؟).
        

### 5. أنماط التصميم والتشغيل (Design Patterns & Day-2)

- **Stateless vs Stateful:**
    
    - **Stateless:** التطبيق لا يحتفظ بأي جلسات أو بيانات على أقراصه المحلية (Local Disks). كل طلب عشوائي يمكن معالجته بواسطة أي نسخة من التطبيق. (سهل التوسع والاستبدال).
        
    - **Stateful:** التطبيق يعتمد على التخزين المحلي أو حفظ الحالة (مثل قواعد البيانات PostgreSQL، Redis). يحتاج استراتيجيات معقدة للنسخ الاحتياطي والمزامنة والتوسع.
        
- **Horizontal vs Vertical Scaling:**
    
    - **Horizontal Scaling (Scale Out/In):** زيادة أو تقليل **عدد الخوادم أو الـ Pods** (مثل الانتقال من 2 Pods إلى 10 Pods). وهو الخيار المفضل في الأنظمة الموزعة.
        
    - **Vertical Scaling (Scale Up/Down):** زيادة أو تقليل **حجم الموارد (CPU/RAM)** لخادم واحد قائم. له حدود فيزيائية ويتطلب أحياناً إعادة تشغيل.
        
- **Single Point of Failure - SPOF (نقطة الفشل الفردية):**
    
    - أي مكون داخل النظام إذا تعطل سيؤدي لتوقف النظام بالكامل (مثل وجود قاعدة بيانات واحدة بدون Master-Replica، أو Load Balancer واحد).
        
- **Blast Radius (نطاق التأثير / التدمير):**
    
    - حجم الضرر أو النطاق المتأثر داخل المنظومة عند حدوث عطل أو انتشار كود سيئ. هدغ المهندس المعماري دائماً هو **تقليل الـ Blast Radius** عبر الفصل (Isolation)، واستخدام Multi-Region/Multi-AZ، وتقنيات Canary Deployments.
        
- **Observability (القابلية للملاحظة):**
    
    - مدى قدرتك على فهم الحالة الداخلية للنظام بناءً على المخرجات الخارجية التي يقدمها. تعتمد على الأركان الثلاثة: **Metrics, Logs, Traces**.
        
- **Automation (الأتمتة):**
    
    - تحويل الممارسات والعمليات اليدوية التكرارية (Toil) إلى عمليات برمجية تعمل دون تدخل بشري لتقليل الأخطاء البشرية وتسريع الأداء.
        

## الجزء الثاني: إجابة السؤال المعماري في المقابلات

### ❓ السؤال:

> **"You have a production application. How would you design the platform to run it?"**

إليك الإطار المنهجي (Framework) المقسم للبدء بالإجابة كمهندس Senior/Architect:

```
Requirements ──> Architecture ──> Infrastructure ──> Deployment
                                                          │
Operations <── Observability <── Security <── Networking ─┘
```

### 1. Requirements (جمع المتطلبات والقيود)

لا أبدأ بالتصميم مباشرة؛ بل أطرح الأسئلة التالية لتحديد المعالم:

- **المتطلبات الوظيفية وغير الوظيفية:** ما هو نوع التطبيق (Stateless API, Microservices, Event-driven)؟
    
- **حجم الترافيك ومعدل النمو:** ما هو الـ RPS (Requests Per Second) المتوقع؟
    
- **أهداف الاعتمادية:** ما هي الـ SLOs والـ SLA المطلوبة (مثلاً 99.99%)؟
    > **SLA** (Service Level Agreement) is an external legal contract with a customer that defines service standards and penalties for failure
    > **SLO** (Service Level Objective) is an internal goal set by engineering teams to measure and ensure they meet that contract.

> **Key Differences:** 
> - **SLA (Service Level Agreement):**
> 	- Customer-facing legal contract.
> 	- Includes business consequences, refunds, or service credits if breached.
> 	- Example: "The service will have 99.0% uptime or you get a refund."
> - **SLO (Service Level Objective):**
> 	- Internal target for tech and product teams.
> 	- Stricter than an SLA to create a safety buffer before customers notice.
> 	- Example: "Our internal target is 99.9% uptime."
> - **SLI (Service Level Indicator):**
> 	- The actual raw metric measured in real time (e.g., current error rate or latency).

	

- **التعافي:** ما هي قيود الـ RTO و الـ RPO؟
    
- **الامتثال (Compliance):** هل يخضع التطبيق لمعايير مثل [General Data Protection Regulation] GDPR  أو PCI-DSS؟
    

### 2. Architecture (التصميم المعماري العام)

- فصل المكونات ذات الحالة (Stateful) عن المكونات عديمة الحالة (Stateless).
- حزم التطبيق داخل **Containers (OCI Compliance)** لتسهيل نقله وتشغيله.
- استخدام نظام **Container Orchestration** (مثل EKS / GKE) لإدارة دورة حياة الحاويات والتوسع التلقائي.
    

### 3. Infrastructure (البنية التحتية والبيئة)

- **Cloud Provider & IaC:** كتابة البنية التحتية بالكامل باستخدام **Terraform/OpenTofu**.
    
- **التوزيع الجغرافي:** الاعتماد على **Multi-AZ (Availability Zones)** على الأقل لتجنب الـ SPOF،
   أو **Multi-Region** إذا كان RTO/RPO يقترب من الصفر.
    
- **الموارد:**
    
    - **Compute:** Kubernetes Worker Nodes (مع استراتيجية المزيج بين On-Demand و Spot Instances للحد من التكلفة).
        
    - **Database:** خدمة مُدارات (Managed Database) مثل Amazon RDS Multi-AZ مع Read Replicas.
        
    - **Caching:** Managed Redis Cluster لتخفيف الضغط عن قاعدة البيانات.
        

### 4. Deployment (طريقة التسليم والنشر)

- **CI/CD Pipeline:** 
  استخدام أداة مثل GitHub Actions أو GitLab CI لبناء الـ Container Images واختبارها وفحصها أمنياً (Security Scanning).
    
- **GitOps:** 
  استخدام **ArgoCD** أو **FluxCD** للقيام بعملية النشر داخل الـ Cluster عبر مزامنة الحالة الموجودة في Git.
    
- **استراتيجية النشر (Deployment Strategy):** 
  تطبيق استراتيجيات **Canary Deployments** أو **Blue/Green** لضمان اختبار النسخة الجديدة على نسبة قيلة من الترافيك أولاً وتقليل الـ Blast Radius.
    

### 5. Networking (إدارة الشبكات والمسارات)

- **المستوى الخارجي:**
    
    - إدارة الـ DNS عبر Route53 أو Cloudflare مع شريط حماية CDN و WAF.
        
    - استخدام Load Balancer (ALB / Ingress Controller) لإدارة الـ TLS Termination وتوجيه الترافيك.
        
- **المستوى الداخلي:**
    
    - عزل الشبكات عبر **VPC Subnets** (Public للـ Load Balancers و Private للـ Worker Nodes و Isolated للـ Databases).
        
    - استخدام **CNI حديث** داخل كوبرنيتيس (مثل Cilium) لإدارة الشبكات ورفع الكفاءة وتطبيق سياسات الأمن الشبكي (Network Policies).
        

### 6. Security (التأمين الشامل - DevSecOps)

- **Zero Trust Architecture:** عدم تثبيت الثقة في أي مكون داخلي.
    
- **إدارة الهويات:** استخدام **IAM Roles for Service Accounts (IRSA)** لإعطاء أقل صلاحيات ممكنة (Principle of Least Privilege).
    
- **إدارة الأسرار:** تخزين وتوزيع المفاتيح عبر أداة متخصصة مثل **HashiCorp Vault** أو AWS Secrets Manager بدلاً من وضعها كـ Hardcoded.
    
- **الأمن السيبراني:** تفعيل WAF لحماية الواجهة، وفحص الصور (Image Scanning via Trivy)، وتشفير البيانات أثناء الانتقال (In-Transit via mTLS) وأثناء التخزين (At-Rest via KMS).
    

### 7. Observability (المراقبة والرصد)

- **المتركس (Metrics):** استخدام Prometheus + Grafana لمراقبة موارد النظام وتطبيق أهداف الخدمة (SLOs).
    
- **اللوجات (Logs):** تجميع اللوجات بشكل مركزي عبر Vector/Fluentbit إلى Elasticsearch أو Loki.
    
- **التتبع (Traces):** تفعيل OpenTelemetry + Jaeger/Datadog لتتبع مسار الطلب عبر الخدمات المختلفة (Distributed Tracing).
    
- **التنبيهات (Alerting):** ربط PagerDuty / Opsgenie لإشعار الفنيين عند انتهاك الـ SLOs فقط بدلاً من إرسال تنبيهات عشوائية (Alert Fatigue).
    

### 8. Operations (العمليات اليومية - Day-2 Operations)

- **التوسع التلقائي (Auto-scaling):** تفعيل HPA (Horizontal Pod Autoscaler) على مستوى الـ Pods، و KEDA أو Cluster Autoscaler / Karpenter على مستوى الخوادم.
    
- **النسخ الاحتياطي (Backup & DR):** أتمتة النسخ الاحتياطي لقواعد البيانات مع عمل اختبار دوري لاختبار عملية الاستعادة (Restore Testing).
    
- **إدارة التكاليف (FinOps):** استخدام أدوات مثل Kubecost لتتبع استهلاك الموارد وتحديد الهدر.