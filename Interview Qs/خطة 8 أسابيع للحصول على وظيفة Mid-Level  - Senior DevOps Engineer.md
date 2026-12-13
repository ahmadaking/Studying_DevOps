# **خطة 8 أسابيع للحصول على وظيفة Mid-Level / Senior DevOps Engineer**

بناءً على اختياراتك، هنغيّر شكل الخطة عن الخطة الدراسية التقليدية.

**الهدف الأول: الحصول على وظيفة في شركة قوية بأسرع وقت ممكن.**

والهدف الثاني: تطوير مستواك الهندسي بحيث تكون مؤهلاً لمسؤوليات Senior DevOps Engineer، مش مجرد اجتياز مقابلة.

هنتعامل مع الـ 7 ساعات اليومية باعتبارها وقت عمل وتطوير مهني، مش 7 ساعات مشاهدة كورسات.

## **1. توزيع الساعات اليومية**

![](Attachments/Screenshot%202026-12-11%20at%204.14.41%20PM.png)

ملاحظة: البحث عن الوظائف يشمل التقديم، متابعة الـ Recruiters، التواصل المهني، وتحضير الـ CV والـ LinkedIn. مش مجرد تصفح إعلانات.

## **2. شكل اليوم الدراسي**

|النشاط|المدة|المطلوب|
|---|---|---|
|Job Search|90 دقيقة|تقديم وتواصل ومتابعة|
|Interview Preparation|30 دقيقة|أسئلة تقنية وسيناريوهات|
|Core Technical Study|150 دقيقة|موضوع أساسي|
|Hands-on Practice|90 دقيقة|Labs وتطبيق|
|Engineering Fundamentals|30 دقيقة|قراءة وفهم|
|Job Search Follow-up|30 دقيقة|متابعة وتحديث التقديمات|
|**الإجمالي**|**7 ساعات**||

الأفضل تقسيمها إلى 3 فترات، مع فواصل بينها، بدل الجلوس 7 ساعات متواصلة.

**قاعدة مهمة:** لو عندك Technical Interview خلال الأسبوع، المقابلة تأخذ أولوية على القراءة النظرية.

# **3. الخطة الأسبوعية لمدة 8 أسابيع**

هنقسمها إلى أربع مراحل. كل أسبوع له مخرجات عملية، مش مجرد قائمة موضوعات تنتهي منها.

## **المرحلة الأولى: رفع جاهزيتك الوظيفية (الأسبوع 1–2)**

الأولوية القصوى

### **الأسبوع الأول — Linux, Networking & Troubleshooting**

|اليوم|المذاكرة الأساسية|التطبيق العملي|
|---|---|---|
|1|Linux Processes & Threads|تحليل Processes باستخدام `ps`, `top`, `pstree`|
|2|Memory, CPU, Disk & I/O|محاكاة مشاكل Resource Consumption|
|3|systemd, journald, Signals|تحليل Service فاشلة وإصلاحها|
|4|TCP/IP, DNS, Routing|استخدام `ss`, `ip`, `dig`, `curl`|
|5|HTTP, TLS, Reverse Proxy|تشخيص مشاكل Nginx وTLS|
|6|Linux & Networking Troubleshooting|سيناريوهات Production متكاملة|

**المخرجات المطلوبة:**

- ملف Linux Troubleshooting Cheat Sheet.
    
- ملف Networking Cheat Sheet.
    
- حل 10 سيناريوهات Troubleshooting.
    
- تحضير 3 قصص من خبرتك العملية باستخدام STAR Method.
    

### **الأسبوع الثاني — Docker, CI/CD & Deployment**

|اليوم|المذاكرة الأساسية|التطبيق العملي|
|---|---|---|
|1|Docker Architecture & Internals|تحليل Container Lifecycle|
|2|Docker Networking & Storage|تطبيق Networks وVolumes|
|3|Dockerfile Optimization & Security|تحسين Flask Dockerfile|
|4|Docker Compose & Swarm|تشغيل Application Stack|
|5|GitHub Actions & CI/CD|بناء Pipeline متكامل|
|6|Deployment Troubleshooting|حل سيناريوهات فشل Deployment|

**المخرجات المطلوبة:**

- Pipeline يقوم بـ Testing وBuilding وPushing.
    
- Docker Images محسنة.
    
- Deployment Documentation.
    
- القدرة على شرح CI/CD Architecture من البداية للنهاية.
    

## **المرحلة الثانية: Kubernetes & Production Engineering (الأسبوع 3–4)**

### **الأسبوع الثالث — Kubernetes Fundamentals**

|اليوم|الموضوع|التطبيق|
|---|---|---|
|1|Kubernetes Architecture|فهم Control Plane وWorker Nodes|
|2|Pods, Deployments, ReplicaSets|Deployment لتطبيق Flask|
|3|Services & Networking|ClusterIP وNodePort|
|4|ConfigMaps & Secrets|External Configuration|
|5|Probes & Resource Management|Liveness, Readiness, Limits|
|6|StatefulSets & Persistent Volumes|PostgreSQL Stateful Deployment|

**المخرجات:**

- نشر Flask + PostgreSQL على Kubernetes.
    
- إعداد Health Checks.
    
- فهم Kubernetes Networking.
    
- القدرة على تفسير Deployment failures.
    

### **الأسبوع الرابع — Kubernetes Troubleshooting & Observability**

|اليوم|الموضوع|التطبيق|
|---|---|---|
|1|Scheduling & Resource Management|Pod Scheduling failures|
|2|RBAC & Security|Service Accounts وRoles|
|3|Ingress & Helm|نشر التطبيق باستخدام Helm|
|4|Prometheus|Metrics Collection|
|5|Grafana & Alerting|Dashboards وAlerts|
|6|Troubleshooting Scenarios|CrashLoopBackOff وPending Pods وNetwork failures|

**المخرجات:**

- Helm Chart بسيط.
    
- Prometheus/Grafana Dashboard.
    
- 10 Kubernetes Troubleshooting Scenarios.
    
- توثيق Deployment Architecture.
    

مهم: أنت مش مطالب تبقى Kubernetes Expert خلال أسبوعين. المطلوب إنك تنتقل من معرفة الـ Resources إلى القدرة على تشغيل تطبيق وتشخيص مشاكله.

## **المرحلة الثالثة: Cloud Engineering & Infrastructure as Code (الأسبوع 5–6)**

### **الأسبوع الخامس — AWS Solutions Architecture**

استمر في AWS-SAA-Examples، لكن ركز على فهم العلاقات بين الخدمات بدل حفظ تعريفات الخدمات.

|اليوم|الموضوع|التطبيق|
|---|---|---|
|1|IAM & Security|Policies وRoles|
|2|VPC & Networking|Subnets وRoute Tables|
|3|EC2 & Security Groups|Launch وTroubleshooting|
|4|ALB & Auto Scaling|High Availability Architecture|
|5|S3 & RDS|Storage وDatabase Design|
|6|CloudWatch & Well-Architected|Monitoring وArchitecture Review|

**المخرجات:**

- رسم Architecture Diagram.
    
- شرح تصميم Multi-AZ.
    
- فهم الفرق بين Public وPrivate Subnets.
    
- 10 AWS Architecture Interview Questions.
    
- إنهاء المشكلات المفتوحة في مشروع AWS الحالي دون تدمير مواردك الموجودة.
    

### **الأسبوع السادس — Terraform & Ansible**

|اليوم|الموضوع|التطبيق|
|---|---|---|
|1|Terraform State & Backend|Remote State وLocking|
|2|Terraform Modules|بناء Reusable Module|
|3|Terraform Dependencies & Lifecycle|إدارة Dependencies|
|4|Terraform CI/CD|Plan وApply Pipeline|
|5|Ansible Inventory & Playbooks|إعداد Linux Servers|
|6|Ansible Roles & Idempotency|Configuration Automation|

**المخرجات:**

- Terraform Module قابل لإعادة الاستخدام.
    
- Ansible Playbook لإعداد Server.
    
- Pipeline لتنفيذ Terraform.
    
- توثيق Infrastructure Lifecycle.
    

ملاحظة مهمة: لا تجعل Terraform وAnsible مشروعين منفصلين؛ وضح كيف تستخدم Terraform لتوفير Infrastructure وAnsible لإعداد أنظمة التشغيل والتطبيقات.

## **المرحلة الرابعة: Engineering Depth & Interview Readiness (الأسبوع 7–8)**

### **الأسبوع السابع — Software Engineering & Database Fundamentals**

|اليوم|الموضوع|التطبيق|
|---|---|---|
|1|API & Client-Server Architecture|رسم Application Flow|
|2|Monolith vs Microservices|مقارنة Architecture|
|3|Sync vs Async Communication|فهم Message Queues|
|4|Database Transactions & ACID|تجارب PostgreSQL|
|5|Indexes, Locks & Isolation|تحليل SQL Queries|
|6|Replication & Backup/Recovery|PostgreSQL Backup & Restore|

**المخرجات:**

- فهم دورة حياة Request داخل التطبيق.
    
- فهم العلاقة بين Application وDatabase.
    
- القدرة على تشخيص Database Performance Issues.
    
- فهم تأثير Database Design على Infrastructure.
    

### **الأسبوع الثامن — Distributed Systems & System Design**

|اليوم|الموضوع|التطبيق|
|---|---|---|
|1|DDIA: Replication|شرح Leader/Follower|
|2|DDIA: Partitioning|فهم Sharding|
|3|Consistency & Distributed Failures|تحليل سيناريوهات|
|4|System Design: Scalability|تصميم Scalable Application|
|5|Availability, Caching & Load Balancing|Architecture Exercise|
|6|Full Technical Mock Interviews|محاكاة مقابلات Mid/Senior|

**المخرجات:**

- تصميم Application Architecture.
    
- شرح Replication وPartitioning.
    
- فهم Availability وFault Tolerance.
    
- إجراء مقابلتين تجريبيتين كاملتين.
    

بالنسبة لـ OSTEP، استمر في قراءته بمعدل جلستين أسبوعياً عندما تسمح المقابلات، لكن لا تجعله يعطل أولويات التوظيف خلال الأسابيع الثمانية.

---
# **4. نظام التقديم على الوظائف**

ده جزء أساسي من الخطة، ومش نشاط جانبي.

**المستهدف أسبوعياً**

![](Attachments/Screenshot%202026-12-11%20at%204.15.37%20PM.png)

### **الوظائف التي تستهدفها**

رتب البحث بالشكل التالي:

1. Mid-Level DevOps Engineer.
    
2. DevOps Engineer.
    
3. Cloud DevOps Engineer.
    
4. Infrastructure Engineer.
    
5. Platform Engineer (Junior/Mid أو حسب المتطلبات).
    
6. Senior DevOps Engineer عندما تكون مسؤوليات الوظيفة قريبة من خبرتك.
    

لا تستبعد وظيفة Senior بسبب عدد سنوات الخبرة المكتوب فقط، لكن لا تدّعي خبرة Kubernetes أو AWS Production غير موجودة عندك.

### **مصادر البحث**

- [LinkedIn Jobs](https://www.linkedin.com/jobs/?utm_source=chatgpt.com)
    
- [Wuzzuf](https://www.wuzzuf.net/?utm_source=chatgpt.com)
    
- [Bayt](https://www.bayt.com/?utm_source=chatgpt.com)
    
- [Wellfound](https://wellfound.com/jobs?utm_source=chatgpt.com)
    
- [Remote OK](https://remoteok.com/?utm_source=chatgpt.com)
    

ركز على الشركات التي لديها Engineering Teams حقيقية، Code Review، Infrastructure Ownership، CI/CD، Monitoring، وعمليات Production منظمة.

# **5. إزاي تستخدم مشاريعك الحالية بدل ما تبدأ من الصفر؟**

أنا مش عايزك تفتح مشروع جديد كل أسبوع. عندك بالفعل مشروعين مهمين، والأفضل تستثمر فيهم.

**Customer-Portal**

مشروع Software Deployment & Operations
![](Attachments/file-20261211161622499.png)

تخدمه لإثبات خبرتك في:

- Docker & Docker Compose.
    
- Docker Swarm.
    
- GitHub Actions.
    
- Nginx.
    
- PostgreSQL & Redis.
    
- Prometheus & Grafana.
    
- Deployment & Troubleshooting.
    

**المطلوب:** تحسين Documentation وإضافة سيناريوهات تشغيل وفشل واستعادة، وإظهار قراراتك الهندسية.

Repository: [Customer-Portal](https://github.com/ahmadaking/Customer-Portal?utm_source=chatgpt.com)

**AWS-SAA-Examples**

Cloud Infrastructure & IaC Portfolio

![](Attachments/file-20261211161659668.png)

استخدمه لإثبات خبرتك في:

- AWS Architecture.
    
- VPC & Networking.
    
- IAM.
    
- EC2 & Load Balancing.
    
- Terraform.
    
- State Management.
    
- Infrastructure Documentation.
    
- Cost Awareness.
    

**المطلوب:** إكمال الـ Labs المهمة وتنظيف الـ State والـ Documentation وتوثيق القرارات.

مش لازم تحول Customer-Portal إلى Kubernetes فوراً. الأول أثبت إنك فاهم Docker وSwarm والـ Production Deployment، وبعدها اعمل Kubernetes deployment كامتداد مستقل لو الوقت يسمح.

# **6. نظام متابعة أسبوعي**

عايزك تتعامل مع المذاكرة كأنها Engineering Project له KPIs.

استخدم الجدول التالي في نهاية كل أسبوع:

![](Attachments/Screenshot%202026-12-11%20at%204.17.24%20PM.png)

خلي بالك إن ده مؤشر للالتزام، مش مقياس لجودة التعلم. ممكن تكون قدمت 15 وظيفة لكن كلها غير مناسبة، وده مش نجاح.

## **7. مراجعة الخطة حسب نتائج التوظيف**

مش هنمشي في الخطة بشكل أعمى لمدة شهرين.

|النتيجة|التعديل|
|---|---|
|لا توجد ردود على التقديمات|راجع CV وملاءمة الوظائف|
|Recruiter Interviews فقط|حسّن عرض خبرتك والتفاوض|
|Technical Interviews مع رسوب|حوّل نقاط الضعف إلى أولويات|
|مقابلات Kubernetes متكررة|زوّد وقت Kubernetes|
|مقابلات AWS متكررة|زوّد وقت AWS|
|وصلت إلى Final Interviews|خفّض القراءة وزوّد التحضير والمراجعة|

بعد أول أسبوعين، نراجع النتائج ونعدل توزيع الوقت.

# **8. أول 48 ساعة: تبدأ بإيه؟**

بدل ما تقضي أول يوم في تنظيم Notion أو مشاهدة كورسات، ابدأ بالتنفيذ:

**اليوم الأول**

1. راجع الـ CV وحدّثه بناءً على خبرتك الحقيقية.
    
2. جهّز قائمة بـ 20 شركة مستهدفة.
    
3. قدم على 2–3 وظائف مناسبة.
    
4. راجع Linux Processes وMemory.
    
5. نفّذ Troubleshooting Lab.
    
6. سجّل إجاباتك عن 5 أسئلة Linux Interview.
    

**اليوم الثاني**

1. تواصل مع 3 Recruiters.
    
2. قدم على 2–3 وظائف أخرى.
    
3. راجع TCP/IP وDNS وHTTP.
    
4. نفّذ Networking Troubleshooting Lab.
    
5. راجع Docker Architecture.
    
6. حضّر قصة عملية عن مشكلة Production واجهتها وحلّيتها.
    

# **9. قواعد مهمة لتنفيذ الخطة**

فيه نقطة حسابية للتنظيم: 7 ساعات × 6 أيام = **42 ساعة أسبوعياً**. أنصحك بستة أيام عمل ويوم راحة، أو مراجعة خفيفة اختيارية. مش عايزك تحرق نفسك في أول أسبوعين.

والأهم:

- لا توقف التقديم عشان تخلص Kubernetes.
    
- لا تبدأ كورس AWS جديد وأنت بالفعل بتدرس AWS SAA.
    
- لا تقرأ DDIA على حساب الاستعداد لمقابلة قريبة.
    
- لا تضف تقنية للـ CV لمجرد إنك درست أساسياتها.
    
- كل أسبوع لازم يكون عندك دليل عملي على التطور.
    

## **ترتيب المذاكرة النهائي الذي أريدك الالتزام به**

![](Attachments/Screenshot%202026-12-11%20at%204.18.09%20PM.png)

**آخر نصيحة:** لا تجعل نجاحك في الشهرين القادمين مرتبطاً بعدد الكتب أو الكورسات التي أنهيتها. اربطه بعدد المقابلات التي وصلت إليها، والمشاكل التي أصبحت قادراً على حلها، والمشاريع التي تستطيع شرح قراراتها الهندسية بثقة.

هدفنا مش إنك تبقى DevOps Engineer حافظ Kubernetes وAWS؛ هدفنا إنك تبقى Engineer شركة قوية تقدر تسلمه Infrastructure وProduction Systems وتثق في قراراته.

وده المسار اللي أريدك تمشي فيه.