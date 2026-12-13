>[!Need]
>The application running on an EC2 instance needs read-only access to a specific S3 bucket.

بص، أهم حاجة عايزك تفهمها إنك لما تستلم Requirement زيه

أنت المفروض تترجم الجملة دي إلى مجموعة قرارات AWS، وبعدها تحوّل كل قرار إلى Terraform Resource.

خلينا نفكّها واحدة واحدة.

# **1. افهم المطلوب قبل ما تكتب كود**

الجملة بتقول إن:

- عندك Application.
    
- الـ Application شغالة على EC2.
    
- محتاجة تتعامل مع S3.
    
- محتاجة Read-only access.
    
- الوصول مطلوب على Bucket محددة.
    

إذن عندك 3 أسئلة لازم تجاوب عليها:

|السؤال|الإجابة|
|---|---|
|مين محتاج الصلاحيات؟|Application|
|هتستخدم الصلاحيات إزاي؟|من خلال EC2|
|محتاجة تعمل إيه؟|Read objects from S3|

ومن هنا نبدأ نصمم الـ IAM.

# **2. افهم الـ 3 أجزاء الأساسية**


![](Attachments/Screenshot%202026-12-13%20at%201.29.59%20AM.png)

كل جزء ليه مسؤولية مختلفة:

### **A. IAM Policy — التطبيق مسموح لها تعمل إيه؟**

دي بتحدد الـ Permissions.

مثلاً:

- `s3:GetObject` → قراءة Object.
    
- `s3:ListBucket` → عرض قائمة الملفات داخل Bucket.
    
- `s3:PutObject` → رفع Object.
    
- `s3:DeleteObject` → حذف Object.
    

في حالتنا، المطلوب Read-only، فهنختار أول اتنين حسب احتياج التطبيق.

### **B. IAM Role — مين مسموح له يستخدم الصلاحيات؟**

الـ Role عبارة عن Identity مؤقتة بتاخدها خدمة أو جهة موثوقة.

لكن لازم نحدد مين يقدر يعمل Assume للـ Role.

وده دور الـ Trust Policy.

في حالتنا:

```
principals {
  type        = "Service"
  identifiers = ["ec2.amazonaws.com"]
}

actions = ["sts:AssumeRole"]
```

المعنى:

السماح لخدمة EC2 إنها تعمل Assume للـ Role.

لاحظ إن ده مش معناه إن كل EC2 في حسابك تقدر تستخدمه تلقائيًا؛ لازم يكون الـ Role مرتبط بالـ Instance عن طريق Instance Profile.

### **C. Instance Profile — إزاي EC2 تستخدم الـ Role؟**

دي الوسيلة اللي AWS بتستخدمها عشان تربط الـ IAM Role بالـ EC2 Instance.

وبالتالي التطبيق اللي شغال داخل EC2 يقدر يحصل على Temporary Credentials تلقائيًا.

# **3. ترجم الـ Requirement إلى Terraform**

دلوقتي هنمشي بنفس ترتيب التفكير اللي هتستخدمه في أي سؤال مشابه.

## **Step 1 — تحديد الصلاحيات المطلوبة**

Requirement:

The application needs to read objects from a specific S3 bucket.

نترجمها:

```
actions = [
  "s3:GetObject"
]
```

ولو التطبيق محتاج يعرض أسماء الملفات:

```
actions = [
  "s3:GetObject",
  "s3:ListBucket"
]
```

لكن فيه نقطة مهمة: كل Action ليها نوع Resource مناسب.

|Action|Resource ARN|
|---|---|
|`s3:GetObject`|`arn:aws:s3:::bucket-name/*`|
|`s3:ListBucket`|`arn:aws:s3:::bucket-name`|
|`s3:PutObject`|`arn:aws:s3:::bucket-name/*`|
|`s3:DeleteObject`|`arn:aws:s3:::bucket-name/*`|

## **Step 2 — كتابة Permissions Policy**

هنستخدم `aws_iam_policy_document` لبناء JSON Policy.

```
data "aws_iam_policy_document" "s3_read" {
  statement {
    sid    = "AllowReadS3Objects"
    effect = "Allow"

    actions = [
      "s3:GetObject"
    ]

    resources = [
      "arn:aws:s3:::expert-devops-directive-tf-state-euc1/*"
    ]
  }

  statement {
    sid    = "AllowListS3Bucket"
    effect = "Allow"

    actions = [
      "s3:ListBucket"
    ]

    resources = [
      "arn:aws:s3:::expert-devops-directive-tf-state-euc1"
    ]
  }
}
```

ليه عملنا Statement منفصلة؟

لأن `GetObject` بتتعامل مع Objects، بينما `ListBucket` بتتعامل مع الـ Bucket نفسها.

## **Step 3 — إنشاء IAM Policy**

بعد ما جهزنا محتوى الـ Policy، ننشئها فعليًا على AWS:

```
resource "aws_iam_policy" "s3_read_policy" {
  name        = "ExpertS3ReadOnly"
  description = "Allow application to read objects from S3"

  policy = data.aws_iam_policy_document.s3_read.json
}
```

افتكر:

- `aws_iam_policy_document` = بيبني محتوى الـ Policy.
    
- `aws_iam_policy` = بينشئ الـ Policy على AWS.
    

## **Step 4 — إنشاء Trust Policy**

نسأل نفسنا: مين هيستخدم الـ Role؟

الإجابة: EC2.

إذن:

```
data "aws_iam_policy_document" "ec2_trust" {
  statement {
    effect = "Allow"

    principals {
      type        = "Service"
      identifiers = ["ec2.amazonaws.com"]
    }

    actions = ["sts:AssumeRole"]
  }
}
```

## **Step 5 — إنشاء IAM Role**

```
resource "aws_iam_role" "app_role" {
  name               = "application-s3-read-role"
  assume_role_policy = data.aws_iam_policy_document.ec2_trust.json
}
```

خد بالك:

هنا استخدمنا `assume_role_policy` مش `policy`.

لأن الـ Role محتاج يعرف مين مسموح له يستخدمه، مش الصلاحيات اللي هيديها للمستخدم.

## **Step 6 — ربط Permissions Policy بالـ Role**

```
resource "aws_iam_role_policy_attachment" "app_s3_read" {
  role       = aws_iam_role.app_role.name
  policy_arn = aws_iam_policy.s3_read_policy.arn
}
```

كده الـ Role بقى عنده صلاحيات S3 المحددة.

## **Step 7 — إنشاء Instance Profile**

```
resource "aws_iam_instance_profile" "app_profile" {
  name = "application-instance-profile"
  role = aws_iam_role.app_role.name
}
```

## **Step 8 — ربط الـ Profile بالـ EC2**

داخل `aws_instance`:

```
resource "aws_instance" "app_server" {
  ami           = var.ami_id
  instance_type = "t3.micro"
  subnet_id     = var.subnet_id

  iam_instance_profile = aws_iam_instance_profile.app_profile.name
}
```

كده التطبيق تقدر تستخدم الصلاحيات من خلال الـ EC2.

# **4. إزاي تفكر في أي IAM Requirement مستقبلًا؟**

احفظ التسلسل الذهني ده:

1. **Identify the Principal**
    
    مين محتاج الصلاحيات؟ EC2, Lambda, ECS, User؟
    
2. **Identify Required Actions**
    
    محتاج يعمل إيه؟ Read, Write, Delete, List؟
    
3. **Identify Resources**
    
    على إيه تحديدًا؟ Bucket, Object, Database؟
    
4. **Create Permissions Policy**
    
    اكتب الـ Actions والـ Resources.
    
5. **Define Trust Relationship**
    
    مين مسموح له يستخدم الـ Role؟
    
6. **Attach Policy to Role**
    
    اربط الصلاحيات بالـ Role.
    
7. **Deliver Role to Workload**
    
    Instance Profile مع EC2، أو Service Configuration مع Lambda وغيرها.
    

# **5. الفرق بين** `aws_iam_policy_attachment` **و**`aws_iam_role_policy_attachment`

بما إنك سألت عن الفرق قبل كده، خلينا نثبته:

|Resource|الاستخدام|
|---|---|
|`aws_iam_policy_attachment`|ربط Policy بمجموعة من Roles أو Users أو Groups|
|`aws_iam_role_policy_attachment`|ربط Policy بـ Role محدد|
|`aws_iam_user_policy_attachment`|ربط Policy بـ User محدد|
|`aws_iam_group_policy_attachment`|ربط Policy بـ Group محددة|

في السيناريو بتاعنا استخدمنا `aws_iam_role_policy_attachment` لأننا بنربط Policy بالـ Role الخاص بالتطبيق.

# **6. اختبر فهمك بنفسك**

عايزك تطبق نفس طريقة التفكير على Requirement جديدة، من غير ما أكتب لك الحل.

Practical Exercise

**Requirement**

An application running on an EC2 instance needs to:

1. Read objects from a specific S3 bucket.
    
2. Upload objects to the same bucket.
    
3. List the bucket contents.
    
4. It must NOT be allowed to delete objects.
    

**السؤال الأول:** إيه الـ IAM Actions اللي هتحتاجها؟

1. اختار الـ Actions المطلوبة:

s3:GetObject

s3:PutObject

s3:ListBucket

s3:DeleteObject

**2. بالنسبة لـ** `s3:ListBucket`**، تختار أنهي ARN؟**

`arn:aws:s3:::my-bucket`

`arn:aws:s3:::my-bucket/*`

**3. مين الـ Principal اللي هيعمل Assume للـ Role؟**

EC2 Service

S3 Service

IAM User

راجع إجاباتي

**الهدف من التمرين:** مش إنك تحفظ Terraform Resources، لكن إنك تتعلم تقرأ الـ Requirement وتستخرج منه IAM Design، وبعدها تترجمه لكود.