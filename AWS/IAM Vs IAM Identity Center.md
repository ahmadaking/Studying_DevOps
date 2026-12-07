الاتنين مسؤولين عن إدارة الوصول، لكن كل واحد بيحل مشكلة مختلفة.

خلّيني أشرح لك الفرق من منظور مهندس DevOps.

# **IAM – Identity and Access Management**

![](Attachments/file-20261128174036541.png)

**IAM مسؤول عن إدارة الهويات والصلاحيات داخل AWS Account.**

يعني: مين مسموح له يعمل إيه على موارد AWS؟

أهم مكوناته:

|Component|الوظيفة|
|---|---|
|IAM Users|هويات لمستخدمين أو تطبيقات|
|IAM Groups|تجميع المستخدمين|
|IAM Roles|صلاحيات مؤقتة تُمنح لهوية أو خدمة|
|IAM Policies|تحديد الصلاحيات المسموحة أو الممنوعة|

مثال:

عندك IAM User اسمه `AhmadExpert`، وعايز تسمح له بإدارة EC2 فقط.

تربط به Policy تسمح بـ:

```
{
  "Effect": "Allow",
  "Action": "ec2:*",
  "Resource": "*"
}
```

ده مثال تعليمي واسع الصلاحية، وليس إعدادًا موصى به للإنتاج.

# **IAM Identity Center**

![](Attachments/file-20261128174108343.png)

**Identity Center**
 مسؤول عن إدارة دخول الأشخاص إلى حسابات AWS المختلفة والتطبيقات المرتبطة به.

تخيله بوابة دخول مركزية للشركة أو الفريق.

أهم مكوناته:

|Component|الوظيفة|
|---|---|
|Users|هويات الأشخاص|
|Groups|تجميع الأشخاص|
|Permission Sets|تحديد صلاحياتهم في الحسابات|
|AWS Accounts|الحسابات التي يمكنهم الوصول إليها|
|Applications|التطبيقات التي يمكنهم تسجيل الدخول إليها|

مثال:

عندك 3 AWS Accounts:

- Development
    
- Staging
    
- Production
    

وعندك مهندس اسمه `Ahmadidentity`.

تقدر تمنحه:

|AWS Account|Permission Set|
|---|---|
|Development|AdministratorAccess|
|Staging|PowerUserAccess|
|Production|ReadOnlyAccess|

بنفس المستخدم، ومن غير ما تنشئ IAM User منفصل في كل حساب.

# **الفرق المعماري بين الاثنين**

![](Attachments/Screenshot%202026-11-28%20at%205.41.56%20PM.png)


معلومة مهمة: Identity Center لا يستبدل IAM. هو يستخدم IAM Roles وPolicies خلف الكواليس لتنفيذ الصلاحيات داخل الحسابات.

# **4. أستخدم أنهي واحد؟**

|السيناريو|الاختيار|
|---|---|
|شخص واحد يتعلم AWS على حساب شخصي|Identity Center خيار ممتاز|
|شركة لديها عدة AWS Accounts|Identity Center|
|إعطاء EC2 صلاحية الوصول إلى S3|IAM Role|
|إعطاء Lambda صلاحية الوصول إلى DynamoDB|IAM Role|
|تطبيق يحتاج صلاحيات AWS|IAM Role أو آلية credentials مناسبة|
|إدارة صلاحيات موارد AWS|IAM Policies|

# **5. نطبّق ده على حسابك**

أنت عندك حاليًا:

- IAM User: `AhmadExpert`
    
- Identity Center User: `Ahmadidentity`
    
- AWS Account: حسابك الشخصي.
    
- CLI Profile: `aws-saa`
    
- Role ظهر في جلسة CLI: `AccountFullAccessRole`
    

أنا أرشح إننا نعتمد على Identity Center لتسجيل دخولك الشخصي، ونستخدم IAM Roles لصلاحيات الخدمات، ونبتعد عن Access Keys طويلة الأجل.

**والنقطة المهمة:** مش محتاج تغيّر `Ahmadidentity` إلى `AhmadExpert`؛ الاسم مجرد Username، والاتنين هويتين منفصلتين.

لو فهمت الفرق ده، يبقى أنت بدأت تستوعب جزء مهم من AWS Security Architecture، مش مجرد حفظ أسماء خدمات.