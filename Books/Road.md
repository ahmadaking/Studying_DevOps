خلينا نعملها كأنها **Reading Roadmap** لمسارك من DevOps Engineer إلى Senior Cloud / Infrastructure Engineer.

هشرح لك الكتب الستة اللي ذكرناها، مش بس موضوع كل كتاب، لكن كمان:

- هتستفيد منه بإيه؟
    
- تقرأه في أي مرحلة؟
    
- إيه الفصول اللي تستحق القراءة؟
    
- إيه اللي ممكن تتخطاه؟
    
- هل تقرأه كاملًا ولا تستخدمه كمرجع؟
    

والأهم: مش عايزك تضيع سنة في قراءة كتب متشابهة بدل ما تطور مشروع AWS SAA بتاعك.

# **أولًا: خريطة الكتب وترتيبها**

![](Attachment/IMG-20261206090456953.png)

# **1. Amazon Web Services in Action – Third Edition**

![](Attachment/IMG-20261206090519463.png)

### **الكتاب بيتكلم عن إيه؟**

ده كتاب شامل لتعلم AWS من منظور عملي.

مش مجرد قاموس لخدمات AWS، لكنه بيحاول يعلمك إزاي تبني وتشغل Application على AWS، وتربط الخدمات ببعضها.

مثلًا بدل ما يشرح EC2 فقط، بيوريك إزاي تستخدم EC2 مع Load Balancer وDatabase وNetworking لبناء تطبيق حقيقي.

### **أهم الموضوعات**

|الجزء|الموضوع|
|---|---|
|Getting Started|AWS fundamentals وطرق التعامل مع AWS|
|Compute & Networking|EC2 وVPC وSecurity Groups|
|Infrastructure Automation|AWS CLI وSDK وCloudFormation|
|Storage|S3 وEBS وEFS|
|Databases|RDS وDynamoDB وElastiCache|
|Application Services|Lambda وخدمات التطبيقات|
|Containers|تشغيل التطبيقات باستخدام Containers|
|Operations|Monitoring وAutomation وCost Management|

الفهرس الرسمي يغطي هذه الموضوعات، ومن ضمنها فصول منفصلة لـ EC2 وIAM وVPC وS3 وRDS وDynamoDB.

O'Reilly Media+1

### **ماذا تقرأ؟**

اقرأ بتركيز

- Chapter 1: What is Amazon Web Services?
    
- Chapter 3: Using Virtual Machines – EC2
    
- Chapter 4: Programming Your Infrastructure
    
- Chapter 5: Securing Your System
    
- Chapter 6: Automating Operational Tasks with Lambda
    
- Chapter 7: S3
    
- Chapter 8: EBS
    
- Chapter 9: EFS
    
- Chapter 10: RDS
    
- Chapter 11: ElastiCache and MemoryDB
    
- Chapter 12: DynamoDB
    

**اقرأ أيضًا:** الأجزاء المتعلقة بالـ Networking وLoad Balancing وContainers والـ Monitoring.

### **ماذا تتخطى؟**

- تفاصيل SDK الخاصة بلغات برمجة لا تستخدمها.
    
- الأمثلة التي تعتمد على Java أو Node.js إذا لم تكن مرتبطة بهدفك.
    
- تفاصيل إنشاء AWS Account التي أصبحت روتينية بالنسبة لك.
    
- أي Console walkthrough قديم إذا اختلفت الواجهة؛ ركز على المفهوم.
    

### **متى تقرأه؟**

**المرحلة الأولى، بالتوازي مع AWS SAA Blueprint.**

مش مطلوب تخلصه بالكامل قبل البدء في Terraform. كلما بنيت Lab، ارجع للفصل المرتبط بالخدمة.

# **2. AWS Cookbook**


![](Attachments/file-20261206091028776.png)

### **الكتاب بيتكلم عن إيه؟**

ده مختلف عن الكتاب الأول.

AWS Cookbook عبارة عن مجموعة Recipes.

يعني عندك مشكلة معينة وتريد حلها، فتفتح الوصفة المتعلقة بها وتنفذ الخطوات.

مثلًا:

- إزاي أطبق Least Privilege على IAM؟
    
- إزاي أستخدم SSM بدل SSH؟
    
- إزاي أختبر IAM Policies؟
    
- إزاي أتحقق من Network Connectivity؟
    
- إزاي أقفل S3 Bucket بشكل آمن؟
    
- إزاي أعمل Autoscaling لخدمة Containers؟
    

الكتاب مقسم إلى 9 فصول: Security, Networking, Storage, Databases, Serverless, Containers, Big Data, AI/ML, Account Management.

Google Books+1

### **ماذا تقرأ؟**

أولوية عالية

|الفصل|قراءتك|
|---|---|
|1. Security|اقرأه بالكامل تقريبًا|
|2. Networking|اقرأه بالكامل تقريبًا|
|3. Storage|انتقائيًا|
|4. Databases|انتقائيًا|
|5. Serverless|اقرأ المهم|
|6. Containers|اقرأه بالكامل تقريبًا|
|7. Big Data|تخطاه حاليًا|
|8. AI/ML|تخطاه حاليًا|
|9. Account Management|اقرأ المهم|

### **لماذا أريدك أن تقرأ Security وNetworking؟**

لأن DevOps Engineer مش كفاية يعرف يعمل Deployment.

لازم يفهم:

- IAM Policies وRoles.
    
- Permissions Boundaries.
    
- KMS Encryption.
    
- Secrets Management.
    
- VPC Routing.
    
- Network Troubleshooting.
    
- Security Groups وNACLs.
    
- Private Connectivity.
    

دي معرفة هتفرق معاك في Production وTechnical Interviews.

### **ماذا تتخطى؟**

- Big Data وAI/ML في المرحلة الحالية.
    
- Recipes المرتبطة بخدمات مش ضمن مسارك.
    
- الأوامر القديمة التي لها بديل أحدث.
    
- أي إعدادات أمنية لا تتوافق مع AWS Documentation الحالية.
    

### **متى تقرأه؟**

المرحلة الأولى والثانية، لكن لا تقرأه من البداية للنهاية.

استخدمه عندما تحتاج تنفيذ مهمة محددة، واعتبره كتابًا مساعدًا للكتاب الأول.

# **3. Terraform: Up and Running – Third Edition**

![](Attachments/file-20261206091153842.png)

### **الكتاب بيتكلم عن إيه؟**

ده مش كتاب لتعليم HCL Syntax فقط.

هو بيشرح إزاي تستخدم Terraform لبناء Infrastructure قابلة لإعادة الاستخدام، والاختبار، والعمل الجماعي.

وده مهم جدًا لأن الفرق بين شخص يعرف يكتب Terraform وشخص يعرف يدير Terraform في Production كبير.

### **أهم الموضوعات**

- Terraform Architecture.
    
- Providers وResources وData Sources.
    
- Terraform State.
    
- Remote Backends وState Locking.
    
- Modules.
    
- Multiple Environments.
    
- Multiple Providers and AWS Accounts.
    
- Production-Grade Terraform.
    
- Testing.
    
- CI/CD.
    
- Team Workflows.
    
- Secrets Management.
    

### **ماذا تقرأ؟**

أنصحك بقراءة معظم الكتاب

|الفصل|الأولوية|
|---|---|
|1. Why Terraform|اقرأه|
|2. Getting Started with Terraform|اقرأه|
|3. How to Manage Terraform State|اقرأه بتركيز شديد|
|4. Reusable Infrastructure with Modules|اقرأه|
|5. Terraform Tips and Tricks|اقرأه|
|6. Handling Secrets|اقرأه|
|7. Working with Multiple Providers|اقرأه|
|8. Production-Grade Terraform Code|اقرأه بتركيز شديد|
|9. How to Test Terraform Code|اقرأه|
|10. How to Use Terraform as a Team|اقرأه|

الفصول 3 و8 و9 و10 تحديدًا مهمة جدًا لمستواك المستهدف.

O'Reilly Media+2

### **ماذا تتخطى؟**

- أي مقارنة مطولة بأدوات لا تستخدمها.
    
- تفاصيل Terragrunt المتقدمة إذا لم تكن تحتاجها الآن.
    
- بعض الأمثلة التي تعتمد على Kubernetes قبل أن تصل إلى مرحلة Kubernetes في مشروعك.
    

لا تتخطى موضوع State لمجرد أنك تستخدم S3 Backend حاليًا؛ افهم آلية إدارة الـ State نفسها.

### **متى تقرأه؟**

**المرحلة الثانية، وهي مرتبطة مباشرة بشغلك الحالي.**

وأقترح تقرأه بالتوازي مع Labs الموجودة في:

```
AWS-SAA-Examples/
└── Terraform_scripts/
```

مثلًا عندما تصل لفصل State، طبّق ما تتعلمه على الـ S3 Backend الخاص بك.

ملاحظة: الإصدار الثالث من 2022، وما زال مفيدًا جدًا في المفاهيم والـ Workflows، لكن راجع وثائق Terraform الحالية عند اختلاف الأوامر أو تفاصيل الـ Provider.

# **4. AWS for Solutions Architects – Second Edition**

![](Attachments/file-20261206091502407.png)

### **الكتاب بيتكلم عن إيه؟**

ده كتاب مختلف في طريقة التفكير.

الكتب السابقة بتساعدك تعرف الخدمات وتنفذها.

أما الكتاب ده فبيحاول ينقلك من سؤال:

"إزاي أعمل EC2 Instance؟"

إلى سؤال:

"هل EC2 هو الاختيار الصحيح أصلًا للمشكلة دي؟"

وده جوهر Architecture.

### **أهم الموضوعات التي تبحث عنها فيه**

1. AWS Principles and Characteristics.
    
2. Compute Architecture.
    
3. Networking Architecture.
    
4. Storage Architecture.
    
5. Database Architecture.
    
6. Security Architecture.
    
7. High Availability.
    
8. Scalability.
    
9. Disaster Recovery.
    
10. Cost Optimization.
    
11. Migration.
    
12. Well-Architected Design.
    

### **ماذا تقرأ؟**

اقرأ الأجزاء الأساسية

ركز على الأجزاء الخاصة بـ:

- Cloud Principles.
    
- Compute Services.
    
- Networking.
    
- Storage.
    
- Database Selection.
    
- Security.
    
- High Availability and Fault Tolerance.
    
- Monitoring and Operations.
    
- Cost Optimization.
    
- Migration and Modernization.
    

### **ماذا تتخطى؟**

- الفصول التي تتعمق في تفاصيل خدمات لا تحتاجها حاليًا.
    
- الأجزاء التي تركز على سيناريوهات Enterprise ضخمة قبل فهم الأساسيات.
    
- تكرار AWS Fundamentals التي أصبحت تعرفها من الكتاب الأول.
    

لا تتخطى موضوعات الاختيار بين الخدمات والـ Trade-offs؛ دي أهم قيمة في الكتاب.

### **متى تقرأه؟**

**المرحلة الثالثة.**

بعد ما تكون بنيت عدة Architectures باستخدام AWS وTerraform.

ليه؟ لأنك لو قرأته قبل ما تنفذ أي شيء، ممكن تحفظ أسماء خدمات كثيرة من غير ما تفهم المشاكل التي تحلها.

# **5. Infrastructure as Code – Third Edition**

![](Attachments/file-20261206091612355.png)


### **الكتاب بيتكلم عن إيه؟**

ده في رأيي من أهم الكتب في القائمة لتطويرك من DevOps Engineer إلى Infrastructure Engineer.

الكتاب مش مرتبط بـ Terraform فقط.

هو بيشرح Infrastructure Engineering باعتبارها Software Engineering.

يعني:

- إزاي تصمم Infrastructure Code؟
    
- إزاي تقسمها إلى Components؟
    
- إزاي تمنع تكرار الكود؟
    
- إزاي تبني Reusable Infrastructure؟
    
- إزاي تختبر Infrastructure؟
    
- إزاي تعمل Delivery Pipelines؟
    
- إزاي تدير تغييرات Infrastructure بأمان؟
    
- إزاي تحقق Governance وSecurity وCost Control؟
    

الإصدار الثالث صدر في 2025، ويتكون من ثلاثة أجزاء: Foundations وDesign وDelivery.

O'Reilly Media+1

### **ماذا تقرأ؟**

أنصحك بقراءة معظم الكتاب

|الفصل|الأولوية|
|---|---|
|1. What Is Infrastructure as Code?|اقرأه|
|2. Principles of Cloud Infrastructure|اقرأه|
|3. Infrastructure Platforms|اقرأه|
|4. IaC Tools and Languages|اقرأه|
|5. Design Principles for IaC|اقرأه بتركيز|
|6. Infrastructure Components|اقرأه|
|7. Designing Deployable Infrastructure Stacks|اقرأه|
|8. Configuring Infrastructure Stack Instances|اقرأه|
|9. Integrating Infrastructure Stacks|اقرأه|
|10. Infrastructure Code Libraries|اقرأه|
|11–13. Infrastructure Design|انتقائيًا|
|14–16. Delivery Workflows and Pipelines|اقرأها|
|17–18. Infrastructure Testing|اقرأها|
|19–20. Deploying and Changing Infrastructure|اقرأهما|
|21. Governance|اقرأه|

### **ماذا تتخطى؟**

- التفاصيل الخاصة بأدوات غير Terraform إذا أصبحت متكررة بالنسبة لك.
    
- بعض أمثلة Physical Infrastructure وLegacy Datacenters، اقرأ المفاهيم فقط.
    
- أي Implementation Details لأدوات لا تستخدمها.
    

**لكن لا تتخطى Design وTesting وDelivery.**

### **متى تقرأه؟**

المرحلة الثالثة، بعد أن تكون متمكنًا من Terraform الأساسي.

وده الكتاب اللي هيساعدك تفهم إزاي تحول مجموعة ملفات `.tf` إلى Infrastructure Codebase منظمة وقابلة للتوسع والعمل الجماعي.

# **6. Engineering Resilient Systems on AWS**

![](Attachments/file-20261206091633799.png)

### **الكتاب بيتكلم عن إيه؟**

ده كتاب مختلف عن الخمسة السابقين.

هو مش هدفه يعلمك AWS Services؛ هدفه يعلمك إزاي تصمم وتشغل نظام يقدر يتحمل المشاكل.

تخيل عندك Production Application:

- Database تعطلت.
    
- Availability Zone حصل فيها مشكلة.
    
- API بقت بطيئة.
    
- Queue تراكمت فيها Messages.
    
- External Service توقفت.
    
- Deployment جديد تسبب في مشكلة.
    
- Region بالكامل أصبحت غير متاحة.
    

إزاي النظام يتعامل مع الحالات دي؟

ده موضوع الكتاب.

### **أهم المفاهيم**

- Reliability وResilience.
    
- Failure Management.
    
- Observability.
    
- Fault Injection.
    
- Chaos Engineering.
    
- Continuous Testing.
    
- High Availability.
    
- Disaster Recovery.
    
- Multi-Region Architecture.
    
- Failover and Switchover.
    
- Backup and Recovery.
    
- CI/CD and Automation.
    

الكتاب يستخدم تطبيقًا عمليًا مبنيًا على Microservices، ويعرض سيناريوهات لإدخال الأعطال واختبار التعافي منها.

O'Reilly Media+2

### **ماذا تقرأ؟**

الأجزاء الأهم لك

- Chapter 1: Introduction.
    
- Chapter 3: Frontend Web Application.
    
- الفصول الخاصة بالـ Backend APIs والـ Database.
    
- Chapter 7: When Recovery Is Required.
    
- Chapter 8: Real-Time Market Data Analytics.
    
- Chapter 9: Reliable News Feed Ingestion and Search APIs.
    
- Chapter 11: Putting It All Together.
    

### **ماذا تتخطى؟**

- Chapter 2: تفاصيل إعداد بيئة التطوير التي لا تحتاجها.
    
- تفاصيل Vue.js وFrontend Development.
    
- تفاصيل Trading Business Domain التي لا تضيف قيمة لمسارك.
    
- تفاصيل AWS CDK إذا كنت ستنفذ الحل باستخدام Terraform.
    

**ملحوظة مهمة:** الكتاب يستخدم AWS CDK في تطبيقاته العملية، مش Terraform. اقرأه لفهم تصميم الأنظمة والـ Failure Scenarios، وليس لتعلم Terraform.

Engineering Resilient Systems on AWS [Book]+1

### **متى تقرأه؟**

المرحلة الرابعة، بعد ما تكون فاهم:

- AWS Networking.
    
- Compute and Storage.
    
- Database.
    
- Terraform.
    
- Monitoring.
    
- CI/CD.
    

ده الكتاب اللي هيساعدك تنتقل ناحية SRE وReliability Engineering.

# **ثانيًا: إيه العلاقة بين الكتب؟ وهل فيها تكرار؟**

دي نقطة مهمة جدًا؛ لأنك لو قرأت الكتب كلها بنفس الطريقة هتلاقي نفسك بتقرأ نفس شرح EC2 وVPC وS3 أكثر من مرة.

شوف الفرق:

|الكتاب|السؤال الذي يجيب عنه|
|---|---|
|AWS in Action|إزاي أستخدم AWS؟|
|AWS Cookbook|إزاي أحل مشكلة عملية محددة؟|
|Terraform: Up and Running|إزاي أدير Infrastructure باستخدام Terraform؟|
|AWS for Solutions Architects|إزاي أختار Architecture مناسبة؟|
|Infrastructure as Code|إزاي أبني وأدير Infrastructure Codebase احترافية؟|
|Engineering Resilient Systems|إزاي أخلي النظام يتحمل الأعطال ويتعافى؟|

الكتب الثلاثة الأولى تركز أكثر على التنفيذ، والكتابان الرابع والخامس على التصميم والهندسة، والأخير على التشغيل والاعتمادية.

# **ثالثًا: خطة القراءة العملية المقترحة**

أنا مش عايزك توقف مشروع AWS SAA عشان تقرأ الكتب. الأفضل إن القراءة تكون مرتبطة بالـ Labs.

## **Roadmap مقترحة**

بافتراض تخصيص 10–15 ساعة أسبوعيًا للمذاكرة والمشروع معًا

**Phase 1 – AWS Fundamentals & Practical Skills**

ابدأ الآن

Amazon Web Services in Action + AWS Cookbook

- اقرأ الفصول المرتبطة بالـ Labs.
    
- طبق باستخدام AWS CLI.
    
- وثّق Architecture وSecurity Decisions.
    
    المدة التقريبية: 4–6 أسابيع، بالتوازي مع المشروع.
    

**Phase 2 – Terraform Engineering**

Terraform: Up and Running

- State وRemote Backend.
    
- Modules.
    
- Environments.
    
- Testing.
    
- CI/CD.
    
    المدة التقريبية: 4–6 أسابيع.
    

**Phase 3 – Architecture & IaC Design**

AWS for Solutions Architects + Infrastructure as Code

- Architecture Decisions.
    
- High Availability.
    
- Reusable Components.
    
- Testing and Governance.
    
    المدة التقريبية: 6–8 أسابيع.
    

**Phase 4 – Reliability Engineering**

Engineering Resilient Systems on AWS

- Failure Scenarios.
    
- Observability.
    
- Recovery.
    
- Chaos Engineering.
    
    المدة التقريبية: 3–4 أسابيع.
    

المدد دي تقديرية وليست مواعيد إلزامية، وممكن بعض المراحل تتداخل.

# **رابعًا: إيه المطلوب منك بعد كل كتاب؟**

دي أهم نقطة. مش عايزك تقيس تقدمك بعدد الصفحات.

عايزك تخرج من كل كتاب بمخرجات هندسية:

|الكتاب|المخرج العملي|
|---|---|
|AWS in Action|Architecture فيها EC2 أو ECS وVPC وDatabase وStorage|
|AWS Cookbook|مجموعة Recipes موثقة لحلول Security وNetworking|
|Terraform: Up and Running|Terraform Project منظم باستخدام Modules وRemote State وTesting|
|AWS for Solutions Architects|Architecture Diagrams وADRs تشرح قرارات التصميم|
|Infrastructure as Code|Infrastructure Repository منظم وقابل للاختبار والتوسع|
|Engineering Resilient Systems|Failure Scenarios وRecovery Tests وObservability|

مثلًا، بعد ما تدرس High Availability، مش كفاية تعرف تعريفها.

المفروض تقدر تجيب عن الأسئلة دي:

1. إيه الـ Single Point of Failure في تصميمك؟
    
2. إيه اللي هيحصل لو Availability Zone تعطلت؟
    
3. هل عندك Backup؟ وهل جربت Restore؟
    
4. إيه الـ RTO وRPO المناسبين؟
    
5. إزاي هتعرف إن الخدمة فشلت؟
    
6. إزاي هتمنع Failure في خدمة من الانتشار لباقي النظام؟
    

# **خامسًا: إيه اللي أشتريه أو أبدأ به؟**

مش عايزك تشتري الستة مرة واحدة.

## **ترتيب الأولوية النهائي**

**1. Terraform: Up and Running**

ابدأ به مع مشروعك

**2. Amazon Web Services in Action**

مرجع AWS الأساسي

**3. Infrastructure as Code**

استثمار هندسي مهم

**4. AWS for Solutions Architects**

Architecture

**5. AWS Cookbook**

مرجع حسب الحاجة

**6. Engineering Resilient Systems**

لاحقًا

**رأيي الشخصي:** لا تبدأ الستة معًا. ابدأ بـ Terraform: Up and Running وAWS in Action، واستخدم AWS Cookbook كمرجع عند الحاجة. وبعد ما تنجز قدرًا محترمًا من AWS SAA Blueprint، انتقل للكتابين المعماريين.

وأهم حاجة: لا تجعل قراءة هذه الكتب بديلًا عن دراسة Computer Systems وLinux وNetworking وDistributed Systems. دي الأساسات اللي هتفرق فعلًا في مستواك كـ Infrastructure Engineer.

## **روابط الفهارس الرسمية**

- [Amazon Web Services in Action – Contents](https://www.oreilly.com/library/view/amazon-web-services/9781633439160/Text/toc.htm?utm_source=chatgpt.com)
    
- [AWS Cookbook – Contents](https://www.oreilly.com/library/view/aws-cookbook/9781492092599/titlepage01.html?utm_source=chatgpt.com)
    
- [Terraform: Up and Running – Contents](https://www.oreilly.com/library/view/terraform-up-and/9781098116736/?utm_source=chatgpt.com)
    
- [AWS for Solutions Architects – Contents](https://www.oreilly.com/library/view/aws-for-solutions/9781803238951/?utm_source=chatgpt.com)
    
- [Infrastructure as Code – Third Edition Outline](https://infrastructure-as-code.com/book/?utm_source=chatgpt.com)
    
- [Engineering Resilient Systems on AWS – Contents](https://www.oreilly.com/library/view/engineering-resilient-systems/9781098162412/?utm_source=chatgpt.com)
    

**الخلاصة:** الهدف من الستة مش إنك تبقى حافظ خدمات AWS. الهدف إنك تقدر تستلم System، تفهم متطلباته، تصمم Infrastructure، تنفذها بـ IaC، تؤمّنها، تراقبها، وتتعامل مع أعطالها. ده المستوى الهندسي اللي عايزين نبني عليه.