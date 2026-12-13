# AWS Solutions Architect + Terraform — Integrated Study Roadmap

## 1. الهدف من الخطة

**الهدف الأساسي:** الانتقال من معرفة خدمات AWS وتنفيذ Terraform Examples إلى القدرة على تصميم وبناء وإدارة AWS Infrastructure بطريقة احترافية.

الخطة تجمع بين أربعة مسارات متكاملة:

1. **AWS Architecture:** فهم الخدمات، مكوناتها، العلاقات بينها، وقرارات التصميم.
    
2. **Terraform Engineering:** كتابة Infrastructure as Code وإدارة دورة حياة الموارد.
    
3. **Practical Labs:** تنفيذ مشاريع حقيقية باستخدام Terraform وAWS CLI.
    
4. **Architecture Evaluation:** تقييم الحلول من حيث Security وReliability وPerformance وCost.
    

### المصادر الأساسية

|المصدر|الاستخدام|
|---|---|
|[Terraform Full Course – Piyush Sachdeva](https://github.com/piyushsachdeva/Terraform-Full-Course-Aws)|المسار الأساسي لتعلم Terraform|
|[AWS Solutions Architect Associate Notes](https://github.com/ahmadaking/aws-solutions-architect-associate-notes)|المرجع الأساسي لفهم AWS Services|
|[AWS SAA-C03 Guides](https://github.com/ahmadaking/aws-saa-c03-guides)|المقارنات وExam Scenarios والمراجعة|
|[AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/framework.html)|تقييم جودة التصميم المعماري|
|[AWS Documentation](https://docs.aws.amazon.com/)|المرجع الرسمي للتفاصيل والتطبيق|

### مستوى البداية

- تم إنجاز Day 1 إلى Day 6 من كورس Terraform.
    
- استكمال الكورس يبدأ من Video 7.
    
- توجد معرفة سابقة بأساسيات VPC وSubnets وRoute Tables وSecurity Groups وIAM وEC2 وS3.
    
- يوجد AWS Infrastructure بالفعل سيتم استكشافها باستخدام Data Sources بدلًا من إعادة إنشائها.
    

### المدة المقترحة

|العنصر|القيمة|
|---|---|
|المدة|14 أسبوعًا|
|ساعات الدراسة|10–12 ساعة أسبوعيًا|
|إجمالي الوقت|140–168 ساعة|
|نقطة البداية|Terraform Day 7|
|الهدف النهائي|AWS Architecture + Terraform Engineering + Practical Portfolio|

> هذه الخطة مرحلة تأسيس وتطبيق مكثفة، وليست وحدها ضمانًا للوصول إلى مستوى Professional Architect؛ المستوى الاحترافي يحتاج أيضًا إلى خبرة تشغيلية ومشروعات وتقييم قرارات تصميم معقدة.

---

# 2. نظام الدراسة الأسبوعي

## توزيع الوقت

|النشاط|الوقت الأسبوعي|
|---|---|
|فيديوهات وفهم المفاهيم|2–3 ساعات|
|قراءة AWS وTerraform Documentation|1–2 ساعة|
|التطبيق باستخدام Terraform وAWS CLI|5–6 ساعات|
|التوثيق والمراجعة|1 ساعة|

## توزيع الجهد بين المسارات

|المسار|النسبة|
|---|---|
|AWS Concepts & Services|40%|
|Terraform & Infrastructure as Code|35%|
|Architecture & Practical Labs|25%|

## طريقة دراسة كل AWS Service

لكل خدمة، اتبع الخطوات التالية:

1. **Repository 1:** ادرس الخدمة لفهمها بشكل متعمق.
    
2. **Repository 2:** راجع المقارنات والاختيارات المعمارية المتعلقة بها.
    
3. **AWS Documentation:** راجع التفاصيل الرسمية عند الحاجة.
    
4. **AWS CLI:** استكشف الخدمة والموارد الموجودة بالفعل.
    
5. **Terraform:** أنشئ موارد تجريبية أو اقرأ الموارد الموجودة باستخدام Data Sources.
    
6. **Architecture Diagram:** ارسم العلاقات ومسار الـ Traffic.
    
7. **Well-Architected Review:** قيّم الحل من حيث الأمان والتوافر والأداء والتكلفة.
    
8. **Documentation:** وثّق ما تعلمته وقراراتك الهندسية.
    

## أسئلة يجب الإجابة عنها عند دراسة أي خدمة

- What is it? ما الخدمة؟
    
- Why do we need it? ما المشكلة التي تحلها؟
    
- How does it work? كيف تعمل؟
    
- Core Components: ما مكوناتها؟
    
- Networking: كيف تتصل بالخدمات الأخرى؟
    
- Security: كيف يتم التحكم في الوصول؟
    
- High Availability: كيف تتعامل مع الأعطال؟
    
- Scalability: كيف تتعامل مع زيادة الحمل؟
    
- Monitoring: كيف نراقبها؟
    
- Cost: ما العوامل المؤثرة في تكلفتها؟
    
- Terraform: كيف ننشئها ونديرها؟
    
- AWS CLI: كيف نستكشفها ونحل مشاكلها؟
    

---

# 3. AWS Services Study Sequence

هذا هو الترتيب الأساسي لدراسة خدمات AWS. استخدمه كمرجع موحد أثناء قراءة المستودعين وتنفيذ التطبيقات العملية.

|الترتيب|AWS Topic|Repository 1|Repository 2|Terraform|
|---|---|---|---|---|
|1|IAM|IAM & AWS CLI + IAM Advanced|IAM Guide|IAM Resources|
|2|EC2|EC2 All Levels|EC2 Guide|EC2 + EBS|
|3|VPC|VPC|VPC Guide|VPC + Subnets + Routing|
|4|Load Balancing|Load Balancer|ELB Guide|ALB + Target Groups|
|5|Auto Scaling|Auto Scaling Groups|Scaling Guide|Launch Template + ASG|
|6|S3|S3 All Levels|S3 Guide|S3 Resources|
|7|Storage|AWS Storage Extras|Storage Guide|EBS/EFS/S3|
|8|Route 53|Route 53|DNS Guide|Route 53 Resources|
|9|Databases|RDS + Aurora + Databases|RDS & Aurora|RDS + DynamoDB|
|10|Messaging|Integration & Message|Messaging Guide|SQS/SNS/EventBridge|
|11|Containers|ECS/EKS/Fargate/ECR|Container Guides|ECS/EKS|
|12|Serverless|Serverless|Serverless Guides|Lambda + API Gateway|
|13|Security|Security & Encryption|Security Guides|KMS + IAM + WAF|
|14|Monitoring|Monitoring and Audit|Monitoring Guide|CloudWatch + CloudTrail|
|15|DR & Migration|Disaster Recovery & Migrations|Architecture Scenarios|DR Infrastructure|

**ملاحظات على الجدول:**

- Repository 1 هو المصدر الأساسي للفهم.
    
- Repository 2 يستخدم بعده للمقارنة وفهم الاختيارات المعمارية.
    
- Terraform column يحدد التطبيق العملي المطلوب، وليس بالضرورة فيديو الكورس الذي ستدرسه في نفس الأسبوع.
    
- بعض الموضوعات مثل Route 53 وDynamoDB وWAF وEFS تحتاج تطبيقات مستقلة حتى لو لم تكن مغطاة بالتفصيل في كورس Terraform.
    
- عند وجود اختلاف بين محتوى المستودعات والـ AWS Documentation الحالية، اعتمد على الوثائق الرسمية في تفاصيل التنفيذ.
    

---

# 4. المرحلة الأولى — Terraform Core Concepts

**المدة: الأسبوع 1–3**

تم إنجاز Day 1–6 بالفعل؛ لذلك لن نعيدها من البداية. نراجعها عند الحاجة ونبدأ من Video 7.

## الأسبوع الأول — Type Constraints & Meta-Arguments

**Terraform Course:**

- Video 7: Type Constraints
    
- Video 8: Meta-Arguments
    

### Type Constraints

ادرس:

- Primitive Types:
    
    - string
        
    - number
        
    - bool
        
- Collection Types:
    
    - list
        
    - set
        
    - map
        
- Structural Types:
    
    - object
        
    - tuple
        
- Optional Attributes
    
- Type Conversion
    
- Complex Variables
    

### التطبيق

أنشئ Variables تمثل إعدادات VPC:

- VPC CIDR.
    
- Availability Zones.
    
- Public Subnets.
    
- Private Subnets.
    
- Tags.
    
- Network Configuration.
    

استخدم object وmap وlist وset بدلًا من تعريف كل قيمة بشكل منفصل.

### Meta-Arguments

ادرس:

- count
    
- for_each
    
- depends_on
    
- provider
    
- lifecycle
    
- for expressions
    
- Conditional Expressions
    
- Splat Expressions
    

### التطبيق

أنشئ:

- 2 Public Subnets.
    
- 2 Private Subnets.
    
- أكثر من Security Group باستخدام for_each.
    
- مجموعة EC2 Instances باستخدام count أو for_each.
    

افهم الفرق بين count وfor_each ومتى تستخدم كل واحد.

### المخرجات

- فهم Type Constraints.
    
- فهم الفرق بين list وset وmap.
    
- استخدام count وfor_each.
    
- بناء Outputs باستخدام for expressions.
    
- كتابة Configuration من الصفر.
    

## الأسبوع الثاني — Lifecycle, Dynamic Blocks & Functions

**Terraform Course:**

- Video 9: Lifecycle Meta-Arguments
    
- Video 10: Dynamic Blocks and Expressions
    
- Video 11: Functions
    
- Video 12: Functions Continued
    

### Lifecycle

ادرس:

- create_before_destroy
    
- prevent_destroy
    
- ignore_changes
    
- replace_triggered_by
    
- preconditions
    
- postconditions
    

افهم تأثير كل اختيار على Terraform Plan ودورة حياة الموارد.

### التطبيق

- أنشئ EC2 Resource.
    
- غيّر إعدادًا يؤدي إلى Resource Replacement.
    
- افهم التغيير في Plan.
    
- جرّب create_before_destroy في Lab آمن.
    
- افهم لماذا prevent_destroy ليس بديلًا عن Backup.
    

### Dynamic Blocks

ادرس:

- Dynamic Blocks.
    
- Nested Blocks.
    
- Conditional Expressions.
    
- Splat Expressions.
    
- For Expressions.
    

**التطبيق:** أنشئ Security Group يحتوي على Rules متعددة من Variable واحدة باستخدام Dynamic Block.

### Terraform Functions

ركّز على:

- lookup
    
- merge
    
- concat
    
- flatten
    
- distinct
    
- compact
    
- length
    
- contains
    
- keys
    
- values
    
- zipmap
    
- element
    
- cidrsubnet
    
- cidrhost
    
- file
    
- templatefile
    
- jsonencode
    
- jsondecode
    
- try
    
- can
    

**التطبيق:** أنشئ VPC Configuration تقرأ Subnet Definitions من Variables وتستخدم cidrsubnet لحساب CIDRs ثم تولّد Outputs منظمة.

### المخرجات

- فهم Lifecycle.
    
- استخدام Dynamic Blocks.
    
- معرفة Terraform Functions الأساسية.
    
- فهم CIDR Functions.
    
- قراءة Expressions معقدة.
    

## الأسبوع الثالث — Data Sources & Review

**Terraform Course:**

- Video 13: Data Sources
    

### Data Sources

ادرس:

- الفرق بين Resource وData Source.
    
- قراءة Infrastructure موجودة.
    
- Filters.
    
- for_each مع Data Sources.
    
- Data Dependencies.
    
- استخدام Outputs من Data Sources.
    

### التطبيق العملي

استخدم الـ VPC الموجودة بالفعل في AWS، ولا تنشئ VPC جديدة.

استخرج:

- VPC Metadata.
    
- Subnets وMetadata لكل Subnet.
    
- Route Tables.
    
- Route Table Associations.
    
- Network ACL IDs.
    
- Security Groups.
    
- Internet Gateway.
    
- NAT Gateways.
    
- VPC Endpoints.
    
- EC2 Instances.
    
- Network Interfaces.
    

استخدم AWS CLI عندما لا يوفر Terraform Data Source التفاصيل أو العلاقات المطلوبة.

**مهم:** Data Sources تقرأ البنية الموجودة، ولا تجعل Terraform مسؤولًا عن إدارتها.

### مراجعة Day 1–6

- Day 1: Terraform Workflow وIaC.
    
- Day 2: Providers وVersion Constraints.
    
- Day 3: VPC وS3.
    
- Day 4: State وRemote Backend.
    
- Day 5: Variables وOutputs وLocals.
    
- Day 6: File Structure.
    

### المخرجات

- فهم الفرق بين Data وResource وImport.
    
- قراءة Infrastructure موجودة.
    
- بناء Outputs منظمة للـ VPC.
    
- فهم Dependencies بين Data Sources.
    

---

# 5. المرحلة الثانية — AWS Core Services

**المدة: الأسبوع 4–8**

في هذه المرحلة سنبدأ ربط خدمات AWS بالترتيب المعتمد في جدول AWS Services Study Sequence، مع الاستمرار في كورس Terraform.

## الأسبوع الرابع — IAM + EC2 + S3 + CloudFront

**Terraform Course:**

- Video 14: Static Website Hosting.
    

### AWS Topics

#### IAM

ادرس:

- IAM Users.
    
- IAM Groups.
    
- IAM Roles.
    
- IAM Policies.
    
- Managed Policies.
    
- Inline Policies.
    
- Trust Policies.
    
- Permission Policies.
    
- AssumeRole.
    
- STS.
    
- Temporary Credentials.
    
- Instance Profiles.
    
- Service Roles.
    
- Cross-Account Access.
    
- Least Privilege.
    
- Policy Evaluation Logic.
    
- Explicit Deny vs Allow.
    

#### EC2

ادرس:

- AMI.
    
- Instance Types.
    
- Instance Lifecycle.
    
- User Data.
    
- Metadata.
    
- EBS.
    
- EBS Snapshots.
    
- Instance Store.
    
- Elastic IP.
    
- Placement Groups.
    
- Dedicated Host vs Dedicated Instance.
    
- Instance Profiles.
    
- Systems Manager Session Manager.
    

#### S3

ادرس:

- Buckets وObjects.
    
- Bucket Policies.
    
- IAM Policies.
    
- ACLs.
    
- Block Public Access.
    
- Versioning.
    
- Encryption.
    
- Lifecycle Rules.
    
- Replication.
    
- Storage Classes.
    
- Static Website Hosting.
    
- Presigned URLs.
    

#### CloudFront

ادرس:

- CDN.
    
- Edge Locations.
    
- Origin.
    
- Origin Access Control.
    
- Cache Behaviors.
    
- TTL.
    
- Cache Invalidation.
    
- HTTPS Certificates.
    
- CloudFront مع S3.
    

### Terraform Topics

- IAM Resources.
    
- aws_instance.
    
- EBS Resources.
    
- aws_s3_bucket.
    
- aws_s3_bucket_versioning.
    
- aws_s3_bucket_public_access_block.
    
- aws_s3_bucket_server_side_encryption_configuration.
    
- aws_s3_bucket_policy.
    
- aws_cloudfront_distribution.
    
- aws_cloudfront_origin_access_control.
    

### التطبيق العملي

1. أنشئ IAM Role يسمح لـ EC2 بالوصول إلى S3 Bucket محددة فقط.
    
2. اختبر الوصول المسموح والمرفوض.
    
3. أنشئ EC2 تجريبية باستخدام Terraform.
    
4. أنشئ S3 Private Bucket.
    
5. أنشئ CloudFront Distribution.
    
6. استخدم Origin Access Control.
    
7. فعّل HTTPS.
    
8. اجعل Bucket Policy تسمح بالوصول من CloudFront فقط.
    

### أسئلة مهمة

- ما الفرق بين IAM Role وIAM User؟
    
- ما الفرق بين Trust Policy وPermission Policy؟
    
- لماذا لا نحتاج إلى جعل S3 Public؟
    
- ما الفرق بين S3 Website Endpoint وS3 REST Endpoint؟
    
- كيف يصل المستخدم إلى المحتوى؟
    
- كيف يتم تحديث المحتوى بعد تغييره؟
    

### المخرجات

- IAM Architecture.
    
- EC2 Configuration.
    
- Static Website Architecture.
    
- Terraform Configuration.
    
- AWS CLI Commands.
    
- Cost Analysis.
    

## الأسبوع الخامس — VPC Networking & VPC Peering

**Terraform Course:**

- Video 15: VPC and Peering.
    

### AWS Topics

#### VPC

- CIDR.
    
- Subnets.
    
- Availability Zones.
    
- Route Tables.
    
- Main Route Table.
    
- Internet Gateway.
    
- NAT Gateway.
    
- Egress-only Internet Gateway.
    
- Security Groups.
    
- Network ACLs.
    
- Elastic IP.
    
- VPC Endpoints.
    
- VPC Flow Logs.
    

#### Networking

- Public vs Private Subnets.
    
- Routing.
    
- Source/Destination Checks.
    
- IPv4 vs IPv6.
    
- DNS Resolution.
    
- DNS Hostnames.
    
- Stateful vs Stateless Filtering.
    
- Traffic Flow.
    

#### VPC Peering

- Peering Connections.
    
- Route Table Configuration.
    
- CIDR Overlap.
    
- Cross-Region Peering.
    
- Transitive Routing Limitation.
    

### Terraform Topics

- VPC Resources.
    
- Subnet Resources.
    
- Route Tables.
    
- Routes.
    
- Associations.
    
- Security Groups.
    
- NACLs.
    
- VPC Peering.
    
- Dynamic Blocks.
    
- cidrsubnet().
    

### التطبيق العملي

أنشئ Architecture مكونة من:

- VPC A.
    
- VPC B.
    
- Public Subnet في كل VPC.
    
- Private Subnet في كل VPC.
    
- Internet Gateway.
    
- NAT Gateway عند الحاجة.
    
- VPC Peering.
    
- Routes بين الشبكتين.
    

اختبر الاتصال باستخدام EC2 أو وسائل اختبار مناسبة.

### أسئلة مهمة

- لماذا نحتاج Public وPrivate Subnets؟
    
- هل وجود Public IP يجعل الـ Subnet Public؟
    
- ما الفرق بين Security Group وNACL؟
    
- ما الذي يجعل Subnet Public فعليًا؟
    
- لماذا لا يدعم VPC Peering Transitive Routing؟
    
- متى نستخدم Transit Gateway بدلًا من Peering؟
    
- ما الفرق بين NAT Gateway وInternet Gateway؟
    

### المخرجات

- VPC Architecture Diagram.
    
- Route Tables واضحة.
    
- اختبار الاتصال بين الشبكتين.
    
- توثيق Traffic Flow.
    
- Cost Analysis.
    

## الأسبوع السادس — Load Balancing + Auto Scaling

**Terraform Course:**

- Video 24: High Availability / Scalable Infrastructure.
    

### AWS Topics

#### Load Balancing

- Application Load Balancer.
    
- Network Load Balancer.
    
- Target Groups.
    
- Listeners.
    
- Listener Rules.
    
- Health Checks.
    
- Cross-Zone Load Balancing.
    

#### Auto Scaling

- Launch Templates.
    
- Auto Scaling Groups.
    
- Desired Capacity.
    
- Minimum / Maximum Capacity.
    
- Scaling Policies.
    
- Health Checks.
    
- Availability Zones.
    

### Terraform Topics

- aws_launch_template.
    
- aws_autoscaling_group.
    
- aws_autoscaling_policy.
    
- aws_lb.
    
- aws_lb_listener.
    
- aws_lb_target_group.
    
- aws_lb_target_group_attachment.
    

### التطبيق العملي

أنشئ Web Application Architecture:

- VPC.
    
- Public Subnets.
    
- Private Subnets.
    
- Application Load Balancer.
    
- Target Group.
    
- Launch Template.
    
- Auto Scaling Group.
    
- EC2 Instances في أكثر من AZ.
    
- Security Groups مقيدة.
    

اختبر Health Checks وغيّر Desired Capacity لملاحظة سلوك Auto Scaling.

### أسئلة مهمة

- كيف يصل الطلب إلى EC2 من الإنترنت؟
    
- ما الفرق بين ALB وNLB؟
    
- كيف يقرر ALB أن Instance غير سليمة؟
    
- ما الفرق بين Launch Template وAMI؟
    
- ما الفرق بين Desired وMinimum وMaximum Capacity؟
    
- ماذا يحدث عند فشل Availability Zone؟
    
- كيف نقلل تكلفة EC2 مع الحفاظ على التوافر؟
    

### المخرجات

- High Availability Architecture.
    
- اختبار Load Balancer.
    
- اختبار Auto Scaling.
    
- شرح مسار الطلب.
    
- Cost Analysis.
    

## الأسبوع السابع — Storage + Route 53 + Databases

**مصادر AWS:**

- Repository 1: AWS Storage Extras, Route 53, RDS, Aurora, Databases.
    
- Repository 2: Storage Guide, DNS Guide, RDS & Aurora.
    

### AWS Topics

#### Storage

- EBS.
    
- EFS.
    
- S3 Storage Classes.
    
- Snapshots.
    
- Backup.
    
- Replication.
    
- Storage Lifecycle.
    

#### Route 53

- Hosted Zones.
    
- DNS Records.
    
- Routing Policies.
    
- Simple Routing.
    
- Weighted Routing.
    
- Latency-based Routing.
    
- Failover Routing.
    
- Geolocation Routing.
    
- Health Checks.
    

#### Databases

- RDS.
    
- Aurora.
    
- DynamoDB.
    
- DB Subnet Groups.
    
- Multi-AZ.
    
- Read Replicas.
    
- Automated Backups.
    
- Manual Snapshots.
    
- Encryption.
    
- Parameter Groups.
    
- Option Groups.
    
- Security Groups.
    
- Public Accessibility.
    
- RDS Proxy.
    

### Terraform Topics

- EBS Resources.
    
- EFS Resources.
    
- S3 Resources.
    
- Route 53 Resources.
    
- aws_db_instance.
    
- aws_db_subnet_group.
    
- DynamoDB Resources.
    

### التطبيق العملي

1. أنشئ EBS Volume واربطه بـ EC2.
    
2. ادرس EFS واختلافه عن EBS.
    
3. أنشئ Route 53 Record في Hosted Zone تجريبية إذا كان لديك Domain مناسب.
    
4. أنشئ RDS في Private Subnets.
    
5. فعّل Encryption وBackup Configuration.
    
6. ادرس DynamoDB ونفّذ Table تجريبية عند الحاجة.
    

### أسئلة مهمة

- ما الفرق بين EBS وEFS وS3؟
    
- متى نستخدم S3 Glacier؟
    
- ما الفرق بين RDS وAurora وDynamoDB؟
    
- ما الفرق بين Multi-AZ وRead Replica؟
    
- لماذا لا يجب وضع RDS في Public Subnet؟
    
- ما الفرق بين Route 53 Routing Policies؟
    

### المخرجات

- Storage Comparison.
    
- DNS Architecture.
    
- RDS Architecture.
    
- Terraform Configuration.
    
- Cost Analysis.
    

## الأسبوع الثامن — Lambda + Messaging + Elastic Beanstalk

**Terraform Course:**

- Video 17: AWS Web Apps / Elastic Beanstalk.
    
- Video 18: AWS Lambda.
    
- Video 19: Terraform Provisioners.
    

### AWS Topics

#### Messaging & Integration

- SQS.
    
- SNS.
    
- Kinesis.
    
- EventBridge.
    
- Queues.
    
- Topics.
    
- Subscriptions.
    
- Event Sources.
    
- Dead Letter Queues.
    
- Message Retention.
    
- Visibility Timeout.
    

#### Lambda

- Function.
    
- Runtime.
    
- Handler.
    
- Execution Role.
    
- Environment Variables.
    
- Memory.
    
- Timeout.
    
- Concurrency.
    
- Triggers.
    
- Event Sources.
    
- CloudWatch Logs.
    
- Dead Letter Queues.
    
- VPC Integration.
    

#### Elastic Beanstalk

- Application.
    
- Environment.
    
- Platform.
    
- Application Versions.
    
- Configuration.
    
- Deployment Policies.
    
- Health Monitoring.
    

### Terraform Topics

- aws_lambda_function.
    
- aws_lambda_permission.
    
- IAM Roles.
    
- IAM Policies.
    
- archive_file.
    
- SQS Resources.
    
- SNS Resources.
    
- EventBridge Resources.
    
- Provisioners:
    
    - local-exec
        
    - remote-exec
        
    - file
        

### التطبيق العملي

أنشئ Event-driven Architecture بسيطة:

- S3 أو EventBridge كمصدر Event.
    
- Lambda Function لمعالجة الحدث.
    
- SQS أو SNS حسب السيناريو.
    
- CloudWatch Logs.
    
- Dead Letter Queue عند الحاجة.
    

افهم:

- كيف تستدعي خدمة أخرى؟
    
- ما الصلاحيات المطلوبة؟
    
- أين تظهر Logs؟
    
- ماذا يحدث عند فشل التنفيذ؟
    
- متى نستخدم SQS بدلًا من SNS أو EventBridge؟
    

**بالنسبة إلى Provisioners:** افهم استخدامها ومحدوديتها، ولماذا لا ينبغي أن تكون البديل الافتراضي عن Terraform Resources أو Configuration Management Tools مثل Ansible.

### المخرجات

- Lambda Function.
    
- Messaging Architecture.
    
- IAM Execution Role.
    
- CloudWatch Logs.
    
- توثيق Event Flow.
    
- مقارنة بين Lambda وEC2 وElastic Beanstalk.
    

---

# 6. المرحلة الثالثة — Advanced AWS & Terraform

**المدة: الأسبوع 9–11**

## الأسبوع التاسع — Containers + EKS + Terraform Modules

**Terraform Course:**

- Video 20: EKS Cluster.
    

### AWS Topics

ادرس:

- ECS.
    
- EKS.
    
- Fargate.
    
- ECR.
    
- EKS Control Plane.
    
- Managed Node Groups.
    
- Worker Nodes.
    
- Cluster Networking.
    
- VPC CNI.
    
- IAM Roles for Service Accounts.
    
- EKS Access Management.
    
- Cluster Endpoint.
    
- EKS Security Groups.
    
- ECR Integration.
    
- Secrets Manager.
    
- CloudWatch Integration.
    

### Kubernetes Topics

راجع:

- Cluster Architecture.
    
- API Server.
    
- Scheduler.
    
- Controller Manager.
    
- kubelet.
    
- Pods.
    
- Deployments.
    
- Services.
    
- ConfigMaps.
    
- Secrets.
    
- Ingress.
    
- Storage Classes.
    
- HPA.
    

### Terraform Topics

- Module Structure.
    
- Module Inputs.
    
- Module Outputs.
    
- Module Sources.
    
- Module Versioning.
    
- Reusable Modules.
    
- Module Composition.
    
- Dependencies between Modules.
    

### التطبيق العملي

أنشئ EKS Architecture باستخدام Terraform:

- VPC.
    
- Private/Public Subnets.
    
- EKS Cluster.
    
- Managed Node Group.
    
- IAM Roles.
    
- Security Groups.
    
- ECR Repository.
    

ثم:

- أنشئ Deployment.
    
- أنشئ Service.
    
- اختبر الاتصال.
    
- راقب Cluster وNodes.
    

### تنبيه التكلفة

EKS ليس مناسبًا للتشغيل المستمر لمجرد التدريب. راجع تكلفة Cluster وEC2 وNAT Gateway وLoad Balancers، وشغّله عند الحاجة فقط.

### المخرجات

- EKS Architecture Diagram.
    
- Terraform Modules منظمة.
    
- نشر تطبيق بسيط.
    
- توثيق IAM وNetworking.
    
- خطة تنظيف للموارد.
    

## الأسبوع العاشر — Security + Monitoring + Governance

**Terraform Course:**

- Video 21: AWS Policy and Governance.
    
- Video 23: AWS Monitoring.
    

### AWS Topics

#### Security

- KMS.
    
- Encryption.
    
- Secrets Manager.
    
- WAF.
    
- IAM Advanced.
    
- Security Policies.
    
- Access Control.
    
- Least Privilege.
    

#### Monitoring

- CloudWatch Metrics.
    
- CloudWatch Logs.
    
- CloudWatch Alarms.
    
- SNS Topics.
    
- Notifications.
    
- Log Groups.
    
- Log Streams.
    
- Metric Filters.
    
- Dashboards.
    
- EventBridge.
    

#### Governance & Audit

- AWS Organizations.
    
- Service Control Policies.
    
- AWS Config.
    
- Resource Inventory.
    
- AWS CloudTrail.
    
- Compliance Rules.
    

### Terraform Topics

- KMS Resources.
    
- IAM Resources.
    
- WAF Resources.
    
- aws_cloudwatch_metric_alarm.
    
- aws_cloudwatch_log_group.
    
- aws_sns_topic.
    
- aws_sns_topic_subscription.
    
- aws_cloudtrail.
    
- aws_config_configuration_recorder.
    

### التطبيق العملي

1. أنشئ KMS Key تجريبية.
    
2. استخدم Encryption مع مورد مناسب.
    
3. أنشئ CloudWatch Alarm عند تجاوز Metric محدد.
    
4. أرسل Notification باستخدام SNS.
    
5. ادرس CloudTrail لتتبع API Activity.
    
6. ادرس AWS Config لمتابعة Configuration Changes والامتثال.
    

### أسئلة مهمة

- ما الفرق بين CloudTrail وCloudWatch؟
    
- ما الفرق بين AWS Config وCloudTrail؟
    
- ما الفرق بين Encryption at Rest وEncryption in Transit؟
    
- ما دور KMS؟
    
- كيف نطبق Least Privilege؟
    
- كيف نراقب Database Performance؟
    
- كيف نكتشف تغييرات غير متوقعة في Infrastructure؟
    

### المخرجات

- Security Architecture.
    
- CloudWatch Alarm.
    
- SNS Notification.
    
- Audit Configuration.
    
- Governance Overview.
    

## الأسبوع الحادي عشر — Terraform Import, State & Existing Infrastructure

**Terraform Course:**

- Video 25: Terraform Import.
    

هذه الوحدة مهمة جدًا للتعامل مع Infrastructure موجودة بالفعل.

### Terraform Topics

- Terraform Import.
    
- Import Blocks.
    
- terraform import.
    
- terraform state.
    
- terraform state list.
    
- terraform state show.
    
- terraform state mv.
    
- terraform state rm.
    
- terraform state pull.
    
- terraform state push.
    
- Importing Existing Infrastructure.
    
- State Reconciliation.
    
- Drift Detection.
    
- Terraform Refresh Behavior.
    

### AWS Topics

- AWS Config.
    
- Resource Inventory.
    
- Resource Relationships.
    
- AWS Resource Explorer.
    
- AWS CLI Describe APIs.
    

### التطبيق العملي

اختر Resource تجريبية موجودة بالفعل في AWS:

1. اكتشف بياناتها باستخدام AWS CLI.
    
2. اكتب Terraform Configuration مطابقة لها.
    
3. نفّذ Import في Lab منفصل.
    
4. نفّذ terraform plan.
    
5. عالج الاختلافات بين Configuration والواقع.
    
6. استمر حتى تصل إلى Plan لا يقترح تغييرات غير مقصودة.
    

### الفرق بين الطرق المختلفة

|الطريقة|وظيفتها|
|---|---|
|Data Source|قراءة Resource موجودة|
|Import|إدخال Resource إلى Terraform State|
|Resource|تعريف وإدارة Resource|
|State|ربط Terraform Configuration بالموارد الفعلية|

**تحذير:** لا تستخدم terraform destroy أو terraform state rm على Infrastructure الحالية لمجرد التجربة. اعمل في Lab منفصل وخذ Backup للـ State قبل أي تعديل حساس.

### المخرجات

- Import لمورد تجريبي.
    
- فهم State Management.
    
- اكتشاف Drift.
    
- توثيق خطوات Import.
    
- معرفة متى نستخدم Data Source بدلًا من Import.
    

---

# 7. المرحلة الرابعة — Production-Oriented Terraform

**المدة: الأسبوع 12–14**

## الأسبوع الثاني عشر — Terraform Cloud & Workspaces

**Terraform Course:**

- Video 26.
    

ادرس:

- Terraform Cloud.
    
- Workspaces.
    
- Remote Execution.
    
- Remote State.
    
- Variables.
    
- Environment Variables.
    
- Workspace Variables.
    
- State Management.
    
- Team Collaboration.
    
- Run Tasks.
    
- Policy as Code.
    
- Cost Estimation.
    

### التطبيق العملي

أنشئ بيئتين:

- Development.
    
- Production.
    

افهم كيف تفصل State بين البيئات، وكيف تدير Variables لكل بيئة.

**مهم:** لا تعتمد على Workspaces وحدها كحل كامل لعزل البيئات في كل تصميم. افهم أيضًا متى تحتاج إلى مجلدات مستقلة وState منفصلة وAccounts مستقلة.

## الأسبوع الثالث عشر — Terraform CI/CD

**Terraform Course:**

- Video 27.
    

### Topics

- Terraform CI/CD.
    
- GitHub Actions.
    
- Terraform Format.
    
- Terraform Validate.
    
- Terraform Plan.
    
- Terraform Apply.
    
- Remote Backend.
    
- State Locking.
    
- Secrets Management.
    
- Environment Protection.
    
- Approval Gates.
    
- Plan Review.
    
- Drift Detection.
    

### التطبيق العملي

أنشئ GitHub Actions Workflow يقوم بالآتي:

1. Checkout.
    
2. Terraform Setup.
    
3. terraform fmt -check.
    
4. terraform init.
    
5. terraform validate.
    
6. terraform plan.
    
7. مراجعة Plan.
    
8. Apply بعد موافقة مناسبة.
    

### Security

- لا تضع AWS Access Keys داخل ملفات Terraform.
    
- استخدم OIDC مع GitHub Actions عند إعداد AWS Authentication.
    
- طبّق Least Privilege.
    
- لا تحفظ State أو Plan Files في Git.
    
- احمِ Backend وState من الوصول غير المصرح به.
    

### المخرجات

- GitHub Actions Pipeline.
    
- Automated Validation.
    
- Plan Review.
    
- Controlled Apply.
    
- توثيق Authentication Flow.
    

## الأسبوع الرابع عشر — 3-Tier Architecture + GitOps + DR Review

**Terraform Course:**

- Video 28: 3-Tier Architecture.
    
- Video 29: GitOps with Terraform.
    
- Video 0: Drift Detection.
    

### 3-Tier Architecture

#### Web Tier

- Application Load Balancer.
    
- Public Subnets.
    
- Web Servers أو Ingress.
    

#### Application Tier

- Private Subnets.
    
- Application Servers.
    
- Auto Scaling.
    
- Internal Communication.
    

#### Database Tier

- Private Database Subnets.
    
- RDS.
    
- Database Security Groups.
    
- Backups.
    
- Encryption.
    

### التطبيق العملي

أنشئ 3-Tier Architecture باستخدام Terraform:

- VPC.
    
- Public Subnets.
    
- Private Application Subnets.
    
- Private Database Subnets.
    
- Application Load Balancer.
    
- Auto Scaling Group.
    
- RDS.
    
- IAM Roles.
    
- Security Groups.
    
- Monitoring.
    

### GitOps

ادرس:

- GitOps Principles.
    
- Desired State.
    
- Reconciliation.
    
- Argo CD.
    
- Git Repositories.
    
- Application Deployment.
    
- Terraform vs Argo CD.
    
- Infrastructure Provisioning vs Application Delivery.
    

افهم أن Terraform مسؤول عن Infrastructure، بينما Argo CD يركز على مزامنة حالة التطبيقات داخل Kubernetes.

### Drift Detection

ادرس:

- Infrastructure Drift.
    
- Terraform Plan.
    
- Scheduled Plan.
    
- Terraform Cloud Drift Detection.
    
- Alerting.
    
- Remediation.
    

### DR & Migration Review

ارجع إلى:

- Repository 1: Disaster Recovery & Migrations.
    
- Repository 2: Architecture Scenarios.
    

ادرس:

- Backup & Restore.
    
- Pilot Light.
    
- Warm Standby.
    
- Multi-Site.
    
- RTO.
    
- RPO.
    
- Migration Strategies.
    
- High Availability vs Disaster Recovery.
    

### المخرجات

- 3-Tier Architecture Diagram.
    
- Terraform Modules.
    
- GitOps Workflow.
    
- Drift Detection Documentation.
    
- DR Strategy.
    
- Final Architecture Review.
    

---

# 8. AWS Well-Architected Framework

استخدم Well-Architected Framework طوال الخطة، وليس في نهايتها فقط.

المحاور الستة:

1. Operational Excellence.
    
2. Security.
    
3. Reliability.
    
4. Performance Efficiency.
    
5. Cost Optimization.
    
6. Sustainability.
    

مع كل Architecture تنفذها، اسأل:

|Pillar|أسئلة التقييم|
|---|---|
|Operational Excellence|هل يمكن تشغيل النظام ومراقبته وتحديثه بسهولة؟|
|Security|هل الوصول محدود؟ وهل البيانات محمية؟|
|Reliability|هل النظام يتحمل الأعطال؟|
|Performance Efficiency|هل الموارد مناسبة للحمل؟|
|Cost Optimization|هل توجد موارد أو تكاليف غير ضرورية؟|
|Sustainability|هل يتم استخدام الموارد بكفاءة؟|

المصادر:

- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/framework.html)
    
- [AWS Architecture Center](https://aws.amazon.com/architecture/)
    
- [AWS Solutions Library](https://aws.amazon.com/solutions/)
    

---

# 9. المشاريع النهائية

بعد إتمام الكورس، نفّذ مشروعين متكاملين.

## Project 1 — AWS Infrastructure Foundation

**الهدف:** بناء Foundation قابلة لإعادة الاستخدام.

### المكونات

- VPC.
    
- Public / Private Subnets.
    
- Route Tables.
    
- Internet Gateway.
    
- NAT Gateway حسب الحاجة.
    
- Security Groups.
    
- VPC Endpoints.
    
- IAM Roles.
    
- S3 Remote Backend.
    
- State Locking.
    
- CloudWatch.
    
- Tags and Cost Controls.
    

### المطلوب

- Terraform Modules.
    
- Variables وOutputs.
    
- Environment Separation.
    
- Architecture Diagram.
    
- README.
    
- Cost Estimate.
    
- Security Review.
    

## Project 2 — Highly Available Web Application

**الهدف:** بناء تطبيق على AWS باستخدام Architecture واقعية.

### المكونات

- VPC.
    
- Application Load Balancer.
    
- EC2 Auto Scaling Group أو EKS.
    
- Private Application Layer.
    
- RDS.
    
- IAM Roles.
    
- S3.
    
- CloudWatch.
    
- SNS.
    
- CI/CD باستخدام GitHub Actions.
    

### المطلوب

- نشر التطبيق.
    
- اختبار Health Checks.
    
- اختبار التوسع.
    
- اختبار الاتصال بقاعدة البيانات.
    
- مراقبة Metrics وLogs.
    
- مراجعة Security.
    
- توثيق التكلفة.
    
- اختبار Recovery.
    

---

# 10. AWS Services Mastery Checklist

|AWS Service|المطلوب|
|---|---|
|VPC|Networking, Routing, Subnets, Connectivity|
|EC2|Instances, AMIs, EBS, Placement, Metadata|
|S3|Storage, Security, Lifecycle, Replication|
|IAM|Roles, Policies, STS, Trust Relationships|
|ELB|ALB, NLB, Listeners, Target Groups|
|Auto Scaling|Launch Templates, Scaling Policies|
|CloudFront|CDN, Caching, OAC|
|Lambda|Events, Execution Roles, Monitoring|
|RDS|Multi-AZ, Replicas, Backup, Security|
|EKS|Control Plane, Nodes, Networking, IAM|
|ECS|Tasks, Services, Clusters|
|CloudWatch|Metrics, Logs, Alarms|
|CloudTrail|API Activity and Audit|
|AWS Config|Configuration History and Compliance|
|SNS|Notifications|
|SQS|Message Queues|
|Route 53|DNS, Routing Policies, Health Checks|
|ECR|Container Image Registry|
|Secrets Manager|Secret Storage and Rotation|
|VPC Endpoints|Private Connectivity to AWS Services|
|KMS|Encryption Key Management|
|WAF|Web Application Protection|
|DynamoDB|NoSQL Database|
|EFS|Shared File Storage|

---

# 11. Documentation Structure

استخدم هيكلًا مستقلًا للتوثيق أو ادمج الملاحظات داخل مشروعك الحالي.

```
AWS-Terraform-Study/
├── README.md
├── notes/
│   ├── terraform/
│   │   ├── core-concepts.md
│   │   ├── state-management.md
│   │   ├── expressions.md
│   │   ├── data-sources.md
│   │   └── modules.md
│   └── aws/
│       ├── iam.md
│       ├── compute.md
│       ├── networking.md
│       ├── load-balancing.md
│       ├── storage.md
│       ├── databases.md
│       ├── messaging.md
│       ├── containers.md
│       ├── serverless.md
│       ├── security.md
│       ├── monitoring.md
│       └── disaster-recovery.md
├── labs/
│   ├── 01-iam/
│   ├── 02-ec2/
│   ├── 03-vpc/
│   ├── 04-alb-asg/
│   ├── 05-s3-cloudfront/
│   ├── 06-storage-route53/
│   ├── 07-rds/
│   ├── 08-messaging/
│   ├── 09-lambda/
│   ├── 10-eks/
│   ├── 11-security-monitoring/
│   └── 12-import-drift/
├── projects/
│   ├── infrastructure-foundation/
│   └── highly-available-web-app/
└── diagrams/
```

## قالب توثيق كل AWS Service

```
# Service Name

## 1. Overview
What is this service?

## 2. Problem It Solves
Why do we need it?

## 3. Core Components
List and explain its components.

## 4. Architecture
Explain how it works.

## 5. Networking
Explain connectivity and traffic flow.

## 6. Security
Explain IAM, encryption and access control.

## 7. High Availability
How does it handle failures?

## 8. Scalability
How does it scale?

## 9. Monitoring
How do we observe and troubleshoot it?

## 10. Cost
What are the main cost drivers?

## 11. Terraform Implementation
Code examples and explanations.

## 12. AWS CLI
Commands to inspect and troubleshoot.

## 13. Common Problems
Errors and troubleshooting.

## 14. Well-Architected Review
Evaluate the design against relevant pillars.

## 15. References
Official AWS documentation.
```

---

# 12. قواعد مهمة أثناء التطبيق

## AWS Cost Safety

- استخدم AWS Budgets وBilling Alerts.
    
- راجع أسعار الخدمات قبل إنشائها.
    
- لا تفترض أن كل الخدمات مجانية ضمن Free Tier.
    
- تجنب تشغيل NAT Gateway وEKS وRDS دون حاجة.
    
- راجع موارد EC2 وEBS وElastic IP وLoad Balancers بعد كل Lab.
    
- لا تستخدم terraform destroy على مشروع يحتوي على موارد حقيقية تريد الاحتفاظ بها.
    
- افصل Labs عن Infrastructure الموجودة بالفعل.
    
- لا تنفّذ Apply قبل مراجعة Terraform Plan.
    
- نظّف الموارد التجريبية بعد الانتهاء، بعد التأكد من أنها غير مطلوبة.
    

## Terraform Engineering

- استخدم Provider Version Constraints.
    
- استخدم Remote Backend.
    
- احمِ Terraform State.
    
- لا تحفظ Secrets داخل Git.
    
- استخدم terraform fmt.
    
- استخدم terraform validate.
    
- راجع كل Plan.
    
- استخدم Modules عندما يكون هناك سبب لإعادة الاستخدام.
    
- لا تستخدم depends_on إلا عند وجود Dependency حقيقية لا يستطيع Terraform اكتشافها.
    
- افهم Resource Lifecycle قبل أي تغيير قد يؤدي إلى Replacement أو Deletion.
    
- احتفظ بنسخة احتياطية من State قبل العمليات الحساسة.
    

---

# 13. متابعة التقدم الأسبوعي

|الأسبوع|Terraform Course|AWS Focus|الحالة|
|---|---|---|---|
|1|Video 7–8|مراجعة IAM وEC2/VPC Concepts|Not Started|
|2|Video 9–12|تطبيقات Terraform Expressions وNetworking|Not Started|
|3|Video 13|استكشاف AWS Infrastructure باستخدام Data Sources|Not Started|
|4|Video 14|IAM + EC2 + S3 + CloudFront|Not Started|
|5|Video 15|VPC + Networking + Peering|Not Started|
|6|Video 24|Load Balancing + Auto Scaling|Not Started|
|7|—|Storage + Route 53 + Databases|Not Started|
|8|Video 17–19|Messaging + Lambda + Elastic Beanstalk|Not Started|
|9|Video 20|ECS + EKS + Terraform Modules|Not Started|
|10|Video 21 + 23|Security + Monitoring + Governance|Not Started|
|11|Video 25|Import + State + Drift|Not Started|
|12|Video 26|Terraform Cloud + Workspaces|Not Started|
|13|Video 27|Terraform CI/CD|Not Started|
|14|Video 28–29 + 0|3-Tier + GitOps + DR Review|Not Started|

**الحالات الممكنة:**

- Not Started
    
- In Progress
    
- Completed
    
- Needs Revision
    

## معيار إنهاء أي أسبوع

لا تعتبر الأسبوع Completed لمجرد مشاهدة الفيديوهات.

يجب أن تكون قادرًا على:

- شرح المفاهيم بدون الرجوع للمصدر.
    
- كتابة Configuration بنفسك.
    
- قراءة Terraform Plan وفهم التغييرات.
    
- تعديل المثال بدلًا من نسخه.
    
- اكتشاف الأخطاء وحلها.
    
- توثيق Architecture والقرارات.
    
- شرح Security وAvailability وCost الخاصة بالتطبيق.
    

---

# 14. معيار النجاح النهائي

## AWS Architecture

- تصميم VPC من الصفر.
    
- فهم Route Tables وTraffic Flow.
    
- تصميم Public وPrivate Subnets.
    
- بناء High Availability Architecture.
    
- اختيار خدمة AWS المناسبة لمشكلة محددة.
    
- فهم IAM Policies وتحديد الصلاحيات المطلوبة.
    
- بناء Monitoring وAlerting.
    
- تحليل التكلفة والمفاضلة بين الحلول.
    
- شرح Architecture كاملة لشخص آخر.
    
- تحديد RTO وRPO واختيار DR Strategy مناسبة.
    

## Terraform

- كتابة Configuration من الصفر.
    
- استخدام Variables وLocals وOutputs.
    
- التعامل مع Complex Types.
    
- استخدام for_each وcount وDynamic Blocks.
    
- فهم State وRemote Backend وLocking.
    
- استخدام Data Sources لاستكشاف البنية الموجودة.
    
- عمل Import لموارد موجودة.
    
- اكتشاف Drift.
    
- كتابة Modules قابلة لإعادة الاستخدام.
    
- بناء CI/CD Pipeline.
    
- قراءة Terraform Plan والتنبؤ بنتيجة Apply.
    

## Portfolio

- AWS Infrastructure Foundation.
    
- Highly Available Web Application.
    
- Architecture Diagrams.
    
- Documentation.
    
- Cost Analysis.
    
- Security Review.
    
- GitHub Actions Pipeline.
    

---

# 15. الخلاصة — طريقة تنفيذ الخطة

لا تتعامل مع الخطة باعتبارها سباقًا لإنهاء 30 فيديو أو إنهاء Repository كامل.

استخدم كل مصدر في الدور المحدد له:

|المصدر|دوره|
|---|---|
|Terraform Course|تعلم Terraform بالتسلسل|
|AWS Notes Repository|فهم AWS Services بالتفصيل|
|AWS Guides Repository|المقارنة واتخاذ القرار وحل Exam Scenarios|
|AWS Documentation|التحقق من التفاصيل الرسمية|
|AWS CLI|استكشاف الموارد الحقيقية|
|Terraform Labs|تنفيذ وإدارة Infrastructure|
|Architecture Diagrams|فهم العلاقات ومسارات الاتصال|
|Well-Architected Framework|تقييم جودة التصميم|

**القاعدة الأساسية:**

لكل AWS Topic:

`Learn → Compare → Explore → Implement → Test → Evaluate → Document`

**المعيار الحقيقي للتقدم:**

إذا أغلقت الفيديوهات والمراجع وبدأت مشروعًا جديدًا، هل تستطيع فهم المتطلبات، واختيار الخدمات، وتصميم Architecture، وكتابة Terraform Configuration، وشرح قراراتك، واختبار الأمان والتوافر والتكلفة؟

إذا أصبحت قادرًا على ذلك بشكل مستقل، فأنت تحقق الهدف الحقيقي من الخطة.