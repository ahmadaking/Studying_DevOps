# [Q1] 
عاوز ازاكر aws  
عشان بدور على شغل devops 
https://www.youtube.com/watch?v=7HKot-brXFE
https://www.youtube.com/watch?v=c3Cn4xYfxJY

ابدا بايه؟


البداية الصح عشان تدخل مجال الـ DevOps وتفهم AWS من الصفر هي **كورس الـ Cloud Practitioner (CLF-C02)** الموجود في أول رابط (`7HKot-brXFE`).

الفيديو ده بيقدّمه Andrew Brown (وهو من أفضل محاضري التكنولوجيا)، ومدته حوالي 13 ساعة، وهيعطيك "رؤية شاملة من فوق" (Bird’s-eye view) لكل خدمات السحابة والأساسيات المهمة جدًا اللي لازم أي مهندس DevOps يبدأ بيها قبل ما يتعمق في التفاصيل التقنية المعقدة.

### خطة البداية والخطوات العملية:

1. **الخطوة الأولى (ابدأ هنا):**
    
    - افتح فيديو **AWS Certified Cloud Practitioner** وشاهد المحاضرات والـ Labs العملية البسيطة (خصوصًا إنشاء حساب AWS، إدارة الحسابات، والأمان مثل الـ MFA).
        
    - مش محتاج تكون خبير برمجة في المرحلة دي؛ الهدف هو فهم المصطلحات والخدمات الأساسية (Compute, Storage, Networking, Databases).
        
2. **الخطوة الثانية (بعد الانتهاء من الـ Cloud Practitioner):**
    
    - بعد ما تقفل أساسيات الـ Cloud Practitioner وتفهم الصورة الكبيرة، المفروض تتجه للشهادة التالية والمهمة جدًا للـ DevOps وهي **AWS Certified Solutions Architect – Associate**، وبعدها تركز على مسار الـ **DevOps Engineer (SysOps / Developer)**.
        
3. **الرابط الثاني (`c3Cn4xYfxJY`):**
    
    - بعد ما تاخد فكرة عامة من الكورس الأول، تقدر تستخدم الكورس أو الفيديوهات التانية دي للتعمق في خدمات التشغيل والأتمتة لاحقًا.
        

**باختصار:** ابدأ حاليًا بمشاهدة وفهم محتوى فيديو **Cloud Practitioner** وتطبيق العملي بتاعه جنباً إلى جنب. بالتوفيق في رحلتك!


---
---

إليك المحتوى التفصيلي لكلا الفيديوهين (الكورس الأول الأساسي والكورس الثاني العملي المتقدم) لتكون على بينة من كل ما ستدرسه في رحلتك نحو الـ DevOps:

### 1. الفيديو الأول: AWS Certified Cloud Practitioner (CLF-C02)

- **رابط الفيديو:** [https://www.youtube.com/watch?v=7HKot-brXFE](https://www.youtube.com/watch?v=7HKot-brXFE)
    
- **الهدف:** بناء أساس قوي وفهم شامل (Bird’s-eye view) لمفاهيم السحابة وخدمات أمازون الأساسية.
    

**أبرز المحاور والمواضيع المغطاة:**

- **مقدمة الحوسبة السحابة (Cloud Concepts):** تاريخ AWS، مزايا الانتقال للسحابة، ونماذج نشر السحابة (Public, Private, Hybrid Cloud).
    
- **إدارة الحسابات والأمان (Security & Compliance):**
    
    - كيفية تأمين الحساب الرئيسي وتفعيل المصادقة الثنائية (MFA).
        
    - إدارة الهوية والصلاحيات عبر خدمة IAM (Users, Groups, Roles).
        
    - مقارنة بين الأدوات الأمنية مثل AWS Artifact (لتقارير الامتثال والالتزام) وAmazon Inspector (لفحص الثغرات في خوادم EC2).
        
- **خدمات الأساسيات والتخزين والحوسبة (Core Technologies & Services):**
    
    - **الحوسبة (Compute):** الخوادم الافتراضية EC2 وأنواعها، وخيارات الدفع (On-Demand, Spot, Reserved).
        
    - **التخزين (Storage):** التخزين الكائنى S3، والتخزين المرتبط بالخوادم EBS، ونظام الملفات المشترك EFS.
        
    - **قواعد البيانات (Databases):** الفرق بين قواعد البيانات العلائقية (RDS) وغير العلائقية (DynamoDB).
        
- **الشبكات وموازنة الأحمال (Networking & Load Balancing):**
    
    - فهم أساسيات شبكات الـ VPC والمناطق (Regions & Availability Zones).
        
    - شرح مفصل لأنواع موازنات الأحمال (Elastic Load Balancers):
        
        - **ALB (Application Load Balancer):** للطبقة السابعة (HTTP/HTTPS) ومميزات التوجيه الذكي.
            
        - **NLB (Network Load Balancer):** للطبقتين الثالثة والرابعة (TCP/UDP) للسرعات العالية والأداء الفائق.
            
        - **GWLB (Gateway Load Balancer)** و **CLB (Classic Load Balancer)**.
            
- **الفواتير والدعم الفني (Billing, Pricing & Support):** استراتيجيات إدارة التكاليف، وضع منبهات الفواتير (Billing Alarms)، وخطط الدعم المختلفة في AWS.
    

### 2. الفيديو الثاني: AWS Certified Solutions Architect Associate (SAA-C03)

- **رابط الفيديو:** [https://www.youtube.com/watch?v=c3Cn4xYfxJY](https://www.youtube.com/watch?v=c3Cn4xYfxJY)
    
- **الهدف:** الانتقال من مرحلة الفهم النظري إلى مرحلة التصميم العملي والاحترافي للبنية التحتية، وهو مفتاحك الأساسي لفهم هندسة النظم المطلوبة في وظائف الـ DevOps.
    

**أبرز المحاور والمواضيع المغطاة:**

- **تصميم بنيات عالية التوفر وقابلة للتوسع (Resilient Architectures):**
    
    - كيفية بناء أنظمة لا تتوقف عن العمل وتتحمل الأعطال (Fault Tolerance) باستخدام Auto Scaling Groups.
        
    - توزيع الأحمال بشكل صحيح عبر عدة مراكز بيانات (Multi-AZ deployments).
        
- **الشبكات المتقدمة وتصميم الـ VPC (Advanced Networking):**
    
    - بناء شبكة افتراضية خاصة (VPC) من الصفر بالكامل.
        
    - إعداد الـ Public Subnets و Private Subnets، وربطها بـ Internet Gateways و NAT Gateways.
        
    - ضبط جداول التوجيه (Route Tables) وتأمين الشبكة باستخدام Network ACLs و Security Groups.
        
- **استراتيجيات التخزين وقواعد البيانات المتقدمة:**
    
    - إدارة دورة حياة الملفات على S3 (Lifecycle Policies) وحمايتها.
        
    - إعداد قواعد بيانات عالية الأداء وقابلة للتوسع مثل Amazon Aurora و RDS Multi-AZ.
        
    - استخدام التخزين المؤقت (Caching) عبر خدمات مثل Amazon ElastiCache (Redis / Memcached) لتسريع التطبيقات.
        
- **الأتمتة والبنية ككود (Automation & Infrastructure as Code - IaC):**
    
    - مقدمة في أتمتة نشر الموارد باستخدام AWS CloudFormation.
        
    - دمج التطبيقات وتشغيلها عبر حاويات Docker و Kubernetes (ECS / EKS).
        
- **التعافي من الكوارث وإدارة التكاليف (Disaster Recovery & Cost Optimization):**
    
    - تصميم خطط النسخ الاحتياطي والتعافي من الكوارث (Backup & Recovery, Warm Standby, Pilot Light).
        
    - تحليل التكاليف وتحسين استخدام الموارد لتقليل الهدر المالي في البنية التحتية.