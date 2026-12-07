. خلّينا نعمل لك مرجع عملي ترجع له كل مرة تشتغل فيها على AWS من GitHub Codespaces، سواء من AWS Console أو AWS CLI.

هنقسم الأوامر حسب دورة العمل الحقيقية لمهندس DevOps:

1. تسجيل الدخول وإدارة الهوية.
    
2. فحص الحساب والصلاحيات.
    
3. اختيار Region وProfile.
    
4. التعامل مع موارد AWS.
    
5. إدارة الجلسات والأمان.
    
6. معرفة إمتى تستخدم Console وإمتى تستخدم CLI.
    

# **1. تسجيل الدخول – IAM Identity Center / SSO**

دي أهم مجموعة أوامر عندك حاليًا.

|الأمر|الوظيفة|
|---|---|
|`aws configure sso`|إعداد SSO لأول مرة وإنشاء Profile|
|`aws sso login --profile aws-saa`|تسجيل الدخول إلى AWS من المتصفح|
|`aws sso logout`|إنهاء جلسات SSO المخزنة محليًا|
|`aws configure list`|عرض إعدادات AWS CLI الحالية|
|`aws configure list-profiles`|عرض جميع Profiles الموجودة|

**الأوامر الأساسية التي ستستخدمها باستمرار:**

أول مرة فقط:

```
aws configure sso
```

تسجيل الدخول في بداية جلسة العمل أو عند انتهاء صلاحية الجلسة:

```
aws sso login --profile aws-saa
```

تسجيل الخروج:

```
aws sso logout
```

عرض الـ Profiles:

```
aws configure list-profiles
```

**معلومة مهمة**

`aws configure sso` إعداد لمرة واحدة، أما `aws sso login` فهو لتسجيل الدخول وتجديد جلسة المصادقة عند الحاجة.

لا تحتاج إلى إعادة إعداد SSO كل مرة تفتح فيها Codespace.

# **2. إدارة Profile وRegion**

أنت عندك حاليًا:

- Profile: `aws-saa`
    
- Region: `us-east-1`
    

## **جعل Profile افتراضيًا**

```
export AWS_PROFILE=aws-saa
```

يحدد الـ Profile الذي سيستخدمه AWS CLI تلقائيًا بدل كتابة `--profile` في كل أمر.

لجعله افتراضيًا في Bash بشكل دائم:

```
echo 'export AWS_PROFILE=aws-saa' >> ~/.bashrc
source ~/.bashrc
```

## **تحديد Region**

```
export AWS_DEFAULT_REGION=us-east-1
```

يجعل المنطقة الافتراضية هي Northern Virginia.

تقدر تغيّرها مثلًا إلى:

```
export AWS_DEFAULT_REGION=eu-west-1
```

## **معرفة الإعدادات**

```
aws configure list
```

يعرض مصدر كل إعداد: هل هو من Environment Variables أم ملف الإعدادات أم SSO.

# **3. التأكد من هويتك وصلاحياتك**

دي أوامر لازم تكون عارفها كويس؛ لأن أي مهندس AWS لازم يعرف هو شغال على أنهي Account وبأي Identity.

### **معرفة الحساب والهوية الحالية**

```
aws sts get-caller-identity
```

يعرض:

- Account ID.
    
- User ID.
    
- ARN للهوية الحالية.
    

### **فحص الـ Profile المحدد**

```
aws sts get-caller-identity --profile aws-saa
```

### **معرفة الـ Region الحالية**

```
aws configure get region
```

### **فحص صلاحية تنفيذ عملية معينة**

مفيش أمر عام يعرض كل الصلاحيات الفعلية بشكل مضمون؛ لأن الصلاحيات قد تتأثر بالـ IAM Policies وSCPs وResource Policies وغيرها.

لكن تقدر تختبر عمليات محددة، مثل:

```
aws ec2 describe-regions
```

ده يختبر إمكانية قراءة قائمة المناطق المتاحة.

# **4. التعامل مع AWS Console**

الـ Console هو واجهة AWS الرسومية، ودي أهم الأماكن اللي محتاج تعرفها.


[What is an IAM Identity Center Delegated administrator account and how to configure it](https://images.openai.com/static-rsc-4/AqkEht14iUCSeTCfqFcIDWiEFqySheaLoAjTdF0yQpEMA-6mVD_MUaUx8QOHiiU1cUWafZWcOPt2p7C8kO9P4KT803UA9LLqa_iVsiKTZ3_TUxV4KuoXy_mVPn8P8f7f_NObPvG5XbqpHN3EBXB7xDZApOKRzfj4LSZvDiImsNk?purpose=inline)

**IAM Identity Center**

إدارة المستخدمين، Groups، Permission Sets، وربط المستخدمين بحسابات AWS.

Console → IAM Identity Center

[AWS in Action: Securely Set Up AWS Free Tier Account in 2025 | by MB20261 | Medium](https://images.openai.com/static-rsc-4/LgV_3hoYyPa554Y0i9DjWtKpemDmbQgqz3zWetayxF-ADyKtLsWvbkaAjhyV3mnx9AjMcYQJxLdAqszXLTiR3Pkzt175Y4-a7eV_5_lvr8FRmU1VZvZTgcPCWfp-zR0DQBuksvcI1frEysB8sNghWOY8ffrx01pa3kb9pB4Rguw?purpose=inline)

**IAM**

إدارة Users وRoles وPolicies الخاصة بالموارد والصلاحيات داخل الحساب.

Console → IAM

[Launching Your First EC2 Web Server on AWS | by Bentsiwa | Jan, 2026 | Medium](https://images.openai.com/static-rsc-4/YRW75yq3GflhJ6j4LinKor2kCtFKCH6L14U3iHUwyRzN9zpgjUCCrp0I7Awo_Q_476xXOmnDPzmOwfic1U1QROJAPafDx5vbGUQcsGi8iITXgBQ3AUF_kptyyHiV3M6EYLyrapYanBGrwwkTZ7Tc23_YQq1Z_jLN70vRMPID4kE?purpose=inline)

**EC2**

إنشاء وإدارة Virtual Machines، Security Groups، Key Pairs، وVolumes.

Console → EC2

[How to Create an S3 Bucket in AWS Using Terraform · Mike Vu](https://images.openai.com/static-rsc-4/jZqDUzzQUb10BhmSmtsIq4JkYLqCJFNxVTICjssDZoJFY4UTiPDOR9kbdllzsXxTG9DfBsjEngZcm9zdtQS33Fp8F25T6nuDKr_LqN-p5UG54-qjVyCmOEEZXPRy91IGtmB0XIYNQdbMe0xpjXRAqfw6KklmYkIlFYMYf7ZEo_8?purpose=inline)

**S3**

إنشاء Buckets وإدارة الملفات والصلاحيات وVersioning.

Console → S3

[What is AWS VPC Resource Map? | The AWS Way](https://images.openai.com/static-rsc-4/my3r68LyfXJl3gaY9TDg2ES6hJI6kEBct75nhLEqdNkmt4qoGiNcfn_aQrTM54NboLN849ynlIF4J1O_tTgucHS6oA4zcL7TUkNeypYofnx_3xJVFnwlI133hdzly1SRes5aPOVwPkxKwGD-zL17Y0DA--dzWAHuomU-JoOJJ1c?purpose=inline)

**VPC**

إدارة الشبكات، Subnets، Route Tables، Internet Gateways وNAT Gateways.

Console → VPC


**نصيحة:** راجع اسم الحساب والـ Region أعلى يمين AWS Console قبل تنفيذ أي عملية، خصوصًا إنشاء الموارد.


# **5. أوامر AWS CLI الأكثر استخدامًا**

دي الأوامر اللي هتحتاجها في Labs الخاصة بـ SAA-C03.

## **A. EC2**

|الأمر|الوظيفة|
|---|---|
|`aws ec2 describe-instances`|عرض الـ EC2 Instances|
|`aws ec2 describe-images`|عرض AMIs|
|`aws ec2 describe-security-groups`|عرض Security Groups|
|`aws ec2 describe-vpcs`|عرض VPCs|
|`aws ec2 describe-subnets`|عرض Subnets|
|`aws ec2 describe-volumes`|عرض EBS Volumes|
|`aws ec2 describe-regions`|عرض AWS Regions|

مثال:

```
aws ec2 describe-instances --output table
```

عرض الـ Instances في جدول.

## **B. S3**

|الأمر|الوظيفة|
|---|---|
|`aws s3 ls`|عرض Buckets|
|`aws s3 mb s3://my-bucket-name`|إنشاء Bucket|
|`aws s3 rb s3://my-bucket-name`|حذف Bucket فارغ|
|`aws s3 cp file.txt s3://my-bucket-name/`|رفع ملف|
|`aws s3 cp s3://my-bucket-name/file.txt .`|تنزيل ملف|
|`aws s3 sync ./data s3://my-bucket-name/data/`|مزامنة مجلد مع Bucket|

مثال:

```
aws s3 ls
```

## **C. Lambda**

```
aws lambda list-functions
```

عرض Lambda Functions.

```
aws lambda get-function --function-name my-function
```

عرض تفاصيل Function.

```
aws lambda invoke \
  --function-name my-function \
  response.json
```

تشغيل Lambda وحفظ نتيجة الاستدعاء في `response.json`.

## **D. RDS**

```
aws rds describe-db-instances
```

عرض قواعد بيانات RDS.

```
aws rds describe-db-snapshots
```

عرض Database Snapshots.

## **E. CloudFormation**

```
aws cloudformation list-stacks
```

عرض الـ Stacks.

```
aws cloudformation describe-stacks
```

عرض تفاصيل الـ Stacks.

# **6. التحكم في شكل النتائج**

دي ميزة مهمة جدًا في AWS CLI.

### **JSON**

```
aws ec2 describe-instances --output json
```

مناسب للبرمجة والتعامل مع البيانات.

### **Table**

```
aws ec2 describe-instances --output table
```

مناسب للقراءة البشرية.

### **Text**

```
aws ec2 describe-instances --output text
```

مناسب للـ Scripts وبعض عمليات معالجة النصوص.

### **Query**

مثلًا، عايز تعرض أسماء الـ EC2 Instances فقط:

```
aws ec2 describe-instances \
  --query "Reservations[].Instances[].InstanceId" \
  --output table
```

هنا بنستخدم JMESPath لاستخراج البيانات المطلوبة من JSON.

# **7. أوامر المساعدة واكتشاف الأوامر**

مش مطلوب تحفظ كل AWS CLI Commands.

```
aws help
```

يعرض دليل AWS CLI بالكامل.

```
aws ec2 help
```

يعرض أوامر خدمة EC2.

```
aws s3 help
```

يعرض أوامر خدمة S3.

```
aws ec2 describe-instances help
```

يعرض تفاصيل استخدام أمر معين.

ولمعرفة إصدار AWS CLI:

```
aws --version
```

# **8. CloudShell مقابل Codespaces**

فيه نقطة مهمة: AWS CloudShell أداة مختلفة عن GitHub Codespaces.

![](Attachments/file-20261128191209473.png)
***AWS CloudShell**
Terminal داخل AWS Console، ويستخدم بيانات اعتماد جلسة Console.*

![](Attachments/file-20261128191238257.png)
***GitHub Codespaces**

بيئة تطوير مستقلة تستخدم AWS CLI وSSO Profile الذي أعددناه.*

في Codespaces استخدم:

```
aws sts get-caller-identity
```

وفي CloudShell تقدر تستخدم نفس الأمر، لكن الهوية المستخدمة تكون مرتبطة بجلسة Console في CloudShell.

# **9. مرجعك اليومي المختصر**

احفظ الأوامر دي؛ دي أهم مجموعة تحتاجها في بداية أي جلسة عمل.

**AWS Daily Workflow**

Cheat Sheet

```
# 1. Set default profile
export AWS_PROFILE=aws-saa

# 2. Login using IAM Identity Center
aws sso login --profile aws-saa

# 3. Verify identity
aws sts get-caller-identity

# 4. Check configuration
aws configure list

# 5. Check available regions
aws ec2 describe-regions --output table

# 6. List S3 buckets
aws s3 ls

# 7. List EC2 instances
aws ec2 describe-instances --output table

# 8. Logout from SSO
aws sso logout
```

Copy all commands

ملاحظة: مش لازم تعمل `aws sso login` كل مرة؛ لو جلسة SSO ما زالت صالحة، تقدر تستخدمها مباشرة. و`aws sso logout` بيسجل خروجك من جلسات SSO المخزنة محليًا، فمش محتاج تنفذه بعد كل أمر.