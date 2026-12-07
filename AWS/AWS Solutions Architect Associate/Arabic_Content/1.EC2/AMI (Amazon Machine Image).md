# **AMI (Amazon Machine Image)**

الـ **AMI (Amazon Machine Image)** في AWS هي عبارة عن Template أو Image جاهزة بتستخدمها علشان تعمل Launch لـ EC2 Instance.

بمعنى أبسط: اعتبرها نسخة جاهزة من السيرفر فيها نظام التشغيل والإعدادات والبرامج اللي محتاجها، وAWS بتستخدمها علشان تنشئ منها EC2 Instances.

## **1. الـ AMI بتحتوي على إيه؟**

![](Attachments/file-20261129164753717.png)


[notes.kodekloud.com](https://notes.kodekloud.com/docs/AWS-Certified-Developer-Associate/AWS-Fundamentals/EC2-Basics/page?utm_source=chatgpt.com)

الـ AMI بتحدد مجموعة من المكونات:

1. **Operating System:** زي Amazon Linux أو Ubuntu أو Windows Server.
    
2. **Root Volume Template:** الـ EBS Snapshot اللي فيه نظام التشغيل والبيانات الأساسية.
    
3. **Launch Permissions:** مين مسموح له يستخدم الـ AMI.
    
4. **Block Device Mapping:** تحديد الـ EBS Volumes والـ Instance Store Volumes اللي هتكون مرتبطة بالـ EC2.
    

ملحوظة: الـ AMI مش بالضرورة تحتوي على كل الـ Data Volumes بتاعت السيرفر؛ هي بتحدد الـ Volumes المرتبطة بعملية التشغيل.

## **2. إزاي بنستخدم AMI؟**

تخيل إنك عملت EC2 Instance واشتغلت عليها:

- Ubuntu 24.04
    
- Nginx
    
- Docker
    
- Monitoring Agent
    
- Security Configuration
    

بدل ما تكرر كل الإعدادات دي كل مرة، ممكن تعمل Create Image من الـ Instance.


![](Attachments/file-20261129164807809.png)


بعد كده تقدر تستخدم نفس الـ AMI لعمل 10 EC2 Instances بنفس الـ Base Configuration.

وده مفيد جدًا في:

- Auto Scaling Groups.
    
- Standardized Server Deployments.
    
- Disaster Recovery.
    
- Creating identical environments.
    

## **3. أنواع AMI**

|Type|Description|
|---|---|
|AWS Provided AMI|صور رسمية من AWS|
|AWS Marketplace AMI|صور من Vendors مثل Software جاهز|
|Community AMI|صور منشورة من المجتمع|
|Custom AMI|صورة أنت أنشأتها بنفسك|

## **4. AMI vs EBS Snapshot**

دي نقطة مهمة جدًا في AWS SAA.

|AMI|EBS Snapshot|
|---|---|
|Template لإنشاء EC2|Backup لبيانات EBS Volume|
|تحتوي على إعدادات تشغيل الـ Instance|تحفظ حالة الـ Volume عند أخذ Snapshot|
|ممكن تشمل أكثر من Volume|تخص Volume محدد|
|تستخدم في Launch EC2|تستخدم في إنشاء أو استعادة Volumes|

**العلاقة بينهم:** الـ AMI غالبًا بتعتمد على EBS Snapshots لتوفير محتوى الـ Root Volume والـ Additional EBS Volumes.

## **5. AMI Lifecycle**


![](Attachments/Screenshot%202026-11-29%20at%204.48.33%20PM.png)