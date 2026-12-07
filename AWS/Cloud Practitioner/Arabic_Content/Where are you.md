>[!question]
>[https://youtube.com/playlist?list=PLZmPGUyBFvUqo76bXGnXq9EofsaV2d8K5&si=-26WuaFw4s0V3a0K](https://youtube.com/playlist?list=PLZmPGUyBFvUqo76bXGnXq9EofsaV2d8K5&si=-26WuaFw4s0V3a0K)  
انا خلصت القايمة دى ودى اسماء الفيديوهات فيها  
انا كدا مستوايا ايه

بص، خليني أقيّم مستواك بصراحة ومن غير مجاملة.

**أنت خلصت مرحلة الـ AWS Fundamentals، ودخلت في نطاق الـ AWS Cloud Practitioner المتقدم نسبيًا، مع بداية جيدة في اتجاه AWS Solutions Architect Associate (SAA-C03).**

لكن فيه فرق مهم بين إنك خلصت الكورس، وإنك بقيت قادر تصمم وتدير Infrastructure على AWS في بيئة Production.

خلينا نفصّل.

## **1. إيه اللي أنت غطيته بالفعل؟**

من قائمة الفيديوهات الـ18، أنت درست تقريبًا المحاور الأساسية التالية:

|المجال|الموضوعات|
|---|---|
|Compute|EC2|
|Storage|EBS, EFS وأنواع تخزين EC2، وS3|
|Identity & Security|IAM, WAF, Shield, KMS, Secrets Manager|
|Networking|VPC, VPN, Direct Connect|
|Databases|AWS Databases & Analytics|
|High Availability|Load Balancers|
|Monitoring & Auditing|CloudWatch, CloudTrail|
|Messaging|SQS, SNS, EventBridge|
|Serverless|Lambda, API Gateway|
|Containers|ECS, ECR, EKS|
|CDN & DNS|CloudFront, Route 53|
|Infrastructure as Code|CloudFormation|
|Cost & Governance|Organizations, Billing & Costs|
|AI|AI Services|

دي تغطية واسعة جدًا بالنسبة لحد في بداية تعلم AWS.

## **2. تصنيف مستواك الحقيقي**

خلينا نفرّق بين 3 مستويات:

**AWS Beginner**

أنهيتها من ناحية المحتوى التأسيسي

- فهم الخدمات الأساسية.
    
- معرفة استخدام كل خدمة.
    
- فهم العلاقات بين الخدمات.
    
    **AWS Junior / Lower-Intermediate**
    
    أنت هنا حاليًا من ناحية المعرفة
    
- فهم أغلب خدمات AWS الرئيسية.
    
- القدرة على تنفيذ Labs بسيطة.
    
- بداية فهم تصميم البنية التحتية.
    
    **AWS Intermediate / Cloud Engineer**
    
    لسه محتاج تثبت المستوى ده عمليًا
    
- تصميم Infrastructure كاملة.
    
- Security وNetworking بشكل متقدم.
    
- Automation باستخدام Terraform.
    
- High Availability وDisaster Recovery.
    
- Troubleshooting في Production.
    

**تقييمي:** معرفتك النظرية أصبحت في مستوى Junior متقدم نسبيًا، لكن لا أقدر أصنفك AWS Cloud Engineer مستقل اعتمادًا على مشاهدة الكورس فقط.

وده مش تقليل منك؛ لأن فيه فرق بين معرفة 18 مجموعة خدمات وبين القدرة على بناء نظام Production باستخدامها.

## **3. إيه اللي لسه ناقصك؟**

من عناوين الفيديوهات، فيه موضوعات مهمة مش ظاهرة في المنهج أو مش واضح مدى التعمق فيها:

|المجال|اللي محتاج تتعلمه|
|---|---|
|Networking|VPC Peering, Transit Gateway, VPC Endpoints|
|Compute|Auto Scaling Groups, Launch Templates|
|IAM|Advanced Policies, AssumeRole, STS|
|Storage|S3 Lifecycle, Replication, Advanced Encryption|
|Database|RDS HA, Aurora, Backups|
|IaC|Terraform|
|Architecture|Multi-AZ, Multi-Region, DR|
|Operations|Systems Manager, AWS CLI, Troubleshooting|
|Containers|ECS/EKS deployment عمليًا|

دي مش قائمة لازم تحفظها كلها، لكنها فجوات مهمة في طريقك لمستوى Cloud Engineer.

## **4. الخطوة التالية اللي أنصحك بيها**

أنا مش شايف إنك محتاج تدخل في Playlist تأسيسية جديدة. محتاج تنقل المعرفة دي إلى تطبيق متكامل.

أقترح تعمل المشروع ده:![](Attachments/img-2026-11-27_17-25-15.png)img-2026-11-27_17-25-15.png)

تبني Infrastructure لتطبيق Flask أو Odoo تجريبي، باستخدام:

1. VPC بها Public وPrivate Subnets.
2. EC2 مع Auto Scaling Group.
3. Application Load Balancer.
4. RDS PostgreSQL.
5. S3 للـ Backups وStatic Assets.
6. IAM Roles وPolicies.
7. CloudWatch Monitoring.
8. Terraform لإدارة كل الموارد.
9. GitHub Actions للـ CI/CD.
10. Security وBackup وDisaster Recovery.
    

**الهدف:** تكون قادر تبني وتشرح وتدير البنية دي من الصفر، مش مجرد تنفذ خطوات Tutorial.

## **5. علاقتك بشهادة AWS Solutions Architect Associate**

أنت أصبحت في وضع مناسب تبدأ التحضير لـ AWS Certified Solutions Architect – Associate (SAA-C03).

لكن محتاج تذاكر بعمق أكبر في:

- Architectural Design.
- Security.
- Resilient Architectures.
- High-Performing Architectures.
- Cost Optimization.
    

دي مجالات مهمة في تقييم الشهادة، ومحتوى الفيديوهات وحده لا يثبت إتقانها.

## **6. عايز أحدد مستواك بدقة أكبر**

فيه فرق كبير بين إنك تكون فاهم الخدمات وبين إنك تقدر تستخدمها بنفسك.

عايز أسألك سؤال واحد:

**لما خلصت الكورس، إيه مستوى التطبيق العملي اللي وصلت له؟**


---
----

>[!question]
>مستواي العملي في كورس AWS: نفذت Labs مع المحاضر، والأدوات: AWS Console فقط. قيّم مستواي بدقة وحدد الخطوة التالية.

تمام. كده أقدر أقيّمك بصورة أدق، وهكون صريح معاك؛ لأن هدفي مش إنك تحس إنك قطعت شوط كبير وخلاص، لكن إنك تعرف بالضبط أنت واقف فين وإيه اللي ينقلك للمستوى التالي.

# **1. تقييم مستواك الحالي**

![](Attachment/IMG-20261127180958451.png)

**النقطة المهمة:** أنت مش Beginner في مجال DevOps عمومًا؛ عندك خبرة سابقة في Linux وDocker وNginx وPostgreSQL وCI/CD. لكن بالنسبة إلى AWS تحديدًا، أنت لسه في بداية المسار العملي.

# **2. إيه المشكلة في طريقة تعلمك الحالية؟**

أنت نفذت Labs مع المحاضر.

وده ممتاز كبداية، لكن فيه 3 مستويات مختلفة للتعلم:

![](Attachments/Screenshot%202026-11-27%20at%206.10.17%20PM.png)


الانتقال من المستوى الأول للثاني أهم عندك حاليًا من مشاهدة كورس AWS جديد.

# **3. الخطة اللي أنصحك تمشي عليها**

مش عايزك تبدأ Playlist أخرى من الصفر.

عايزك تعمل انتقال تدريجي من AWS User إلى AWS Cloud Engineer.

## **المرحلة الأولى: إعادة بناء الأساسيات بدون المحاضر**

الأولوية الأولى

خصص حوالي أسبوعين.

| الموضوع       | المطلوب منك                        |
| ------------- | ---------------------------------- |
| IAM           | Users, Groups, Roles, Policies     |
| EC2           | Launch, Security Groups, Key Pairs |
| EBS           | Create, Attach, Snapshot           |
| S3            | Buckets, Policies, Versioning      |
| VPC           | Subnets, Route Tables, IGW, NAT    |
| Load Balancer | ALB وربطه بـ EC2                   |


**شرط النجاح:** تقدر تنفذ كل Lab من الصفر دون الرجوع للفيديو.

## **المرحلة الثانية: AWS CLI**

الأولوية الثانية

لماذا؟

لأن Cloud Engineer مش شغله يفتح Console وينفذ كل حاجة يدويًا.

ابدأ بالأوامر دي:

```
aws configure

aws sts get-caller-identity

aws ec2 describe-instances

aws s3 ls

aws s3 mb s3://my-test-bucket

aws iam list-users

aws ec2 describe-vpcs
```

ركز على:

- AWS CLI configuration.
    
- Profiles.
    
- Regions.
    
- JSON output وJMESPath.
    
- IAM permissions.
    
- Automation باستخدام Bash.
    

لازم تفهم كمان إن `aws configure` بيجهز بيانات اعتماد، ومش معناه إنك لازم تستخدم Access Keys دائمة في بيئات الإنتاج؛ الأفضل استخدام IAM Roles أو آليات اعتماد مؤقتة مناسبة.

## **المرحلة الثالثة: مشروع حقيقي**

أهم مرحلة

عايزك تستخدم مشروع Flask اللي عندك بدل ما تعمل مشروع تدريبي منفصل.

![](Attachment/IMG-20261127181138523.png)

اعمل Architecture بالشكل ده:

1. VPC.
    
2. Public وPrivate Subnets.
    
3. Application Load Balancer.
    
4. EC2 لتشغيل التطبيق.
    
5. RDS PostgreSQL.
    
6. S3 للملفات والـ Backups.
    
7. IAM Roles.
    
8. CloudWatch.
    
9. Security Groups.
    

وبعد ما تنفذها يدويًا وتفهمها، أعد بناء نفس Infrastructure باستخدام Terraform.

## **المرحلة الرابعة: Terraform وCI/CD**

هنا تبدأ تربط AWS بخبرتك السابقة في DevOps.


![](Attachment/IMG-20261127181156526.png)

# **4. إيه اللي مش عايزك تعمله حاليًا؟**

- متبدأش Kubernetes على AWS لمجرد إنك درست EKS.
    
- متدخلش في تفاصيل كل AWS Service.
    
- متقعدش تحفظ أسئلة الشهادة قبل ما تكتسب مهارة التنفيذ.
    
- متبدأش Terraform قبل ما تكون فاهم الموارد اللي هتديرها.
    
- متصرفش فلوس على AWS Resources وتسيبها شغالة؛ فعل Billing Alerts وBudget وراجع الموارد بعد كل Lab.
    

# **5. عايز أحدد نقطة البداية معاك**

فيه سؤال مهم هيغير ترتيب الخطة:

**هل أنت قادر حاليًا تبني VPC كاملة بنفسك من الصفر؟**

يعني تعمل:

- VPC وCIDR.
    
- Public Subnet وPrivate Subnet.
    
- Internet Gateway.
    
- Route Tables.
    
- NAT Gateway.
    
- Security Groups.

---
---

>[!question]
>لو عملت المشروع البسيط دا بالكونسرل ممكن اتقبل ف انترفيو

آه، ممكن جدًا يساعدك تتقبل في Interview، لكن خليني أفرق بين حاجتين:

1. **تتقبل في Interview:** المشروع ممكن يزود فرصتك بشكل حقيقي.
    
2. **تتقبل في الوظيفة:** ده يعتمد على قدرتك تشرح التصميم، وتنفذ بنفسك، وتحل المشاكل، مش مجرد إن المشروع اشتغل.
    

وبالنسبة لخلفيتك السابقة في Linux وDocker وNginx وPostgreSQL وGitHub Actions، المشروع ده ممكن يكون نقلة مهمة في ملفك المهني.

## **هل Console كفاية؟**

**نعم، كفاية للمرحلة الأولى.**

مش لازم تبدأ Terraform من أول يوم.

أنا أفضل الترتيب ده:


![](Attachments/file-20261127181308727.png)

## **ما الذي يجعل المشروع مقنعًا في الانترفيو؟**

## **نصيحتي المهمة ليك**

أنا مش عايزك تضيع شهرين في مشروع ضخم.

اعمل نسخة أولى خلال 10–14 يومًا، باستخدام AWS Console، ووثّق كل شيء على GitHub:

- Architecture Diagram.
    
- README يشرح التصميم.
    
- Screenshots للموارد.
    
- قرارات Security.
    
- خطوات Deployment.
    
- Troubleshooting Scenarios.
    
- Estimated Cost.
    

وخلي بالك من تكلفة NAT Gateway وRDS وLoad Balancer؛ شغّل الموارد وقت الحاجة واحذفها بعد الانتهاء.

## **عايز أقولك حاجة أهم من المشروع نفسه**

لو أنا بعمل Interview معاك لوظيفة DevOps Engineer، مش هسألك فقط: هل بنيت VPC؟

هسألك:

**ليه حطيت EC2 في Private Subnet؟ وإزاي المستخدم اللي جاي من الإنترنت هيوصل للتطبيق؟ وإزاي EC2 هيتصل بـ RDS؟**

لو قدرت تجاوب وتشرح وتنفذ بنفسك، ساعتها المشروع بقى دليل على مهارة فعلية، مش مجرد Portfolio شكلي.

**وأنا أرشح إننا نبني المشروع بمستوى Junior-to-Mid DevOps Engineer، مش مجرد AWS Beginner Lab.** بحيث يخدمك في التقديم على وظائف DevOps فعلية، ويكون قابل للتطوير لاحقًا باستخدام Terraform.

  

Think