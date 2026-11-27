 Management and Development Tools [02:35:32]
 Interaction Methods
* **AWS Management Console:** Web-based Graphical User Interface (GUI).
* **AWS CLI (Command Line Interface):** Terminal interface for infrastructure commands.
* **AWS SDKs:** Programming libraries for interacting with AWS services via code.
 Infrastructure as Code (IaC)
* **AWS CloudFormation:** Provision resources programmatically via JSON/YAML templates.
* **AWS Cloud Development Kit (CDK):** Model infrastructure using familiar code (TypeScript, Python, etc.).

# Management and Development Tools
☁ 2:35:33  Management and Development Tools
2:35:33  AWS API
2:37:30  AWS API - Follow Along
2:41:51  AWS Management Console
2:42:41  AWS Management Console - Follow Along
2:45:21  Service Console
2:46:23  Service Console - Follow Along
2:49:27  AWS Account ID
2:55:00  AWS Tools for PowerShell
2:56:08  AWS Tools for PowerShell - Follow Along
3:01:14  Amazon Resource Names (ARN)
3:03:10  ARN - Follow Along
3:05:29  AWS CLI
3:07:16  AWS CLI - Follow Along
3:19:42  AWS SDK
3:20:26  AWS SDK - Follow Along
3:35:27  AWS CloudShell
3:36:40  Infrastructure as Code (IaC)
3:38:09  CloudFormation
3:39:05  CloudFormation - Follow Along
3:48:26  Cloud Development Kit (CDK)
3:50:39  AWS Toolkit for VSCode
3:51:48  Access Key
3:54:11  Access Key - Follow Along
3:58:26  AWS Documentation
3:59:31  AWS Documentation - Follow Along

## AWS API

![](Attachment/IMG-20261126092940147.png)

الصورة تشرح كيف تتعامل مع **AWS Application Programming Interface (API)** وتفاصيل طلب **HTTPS** الفعلي الذي يُرسل إلى خدمة من خدمات AWS مع توضيح للعلامات الحمراء.


###  ما هو الـ API وكيف يعمل مع AWS؟

- **Application Programming Interface (API):**
   طبقة برمجية تتيح لتطبيقين أو خدمتين التواصل مع بعضهما البعض، وأشهر صورها هي طلبات **HTTP/S**.
    
- **AWS API:**
   واجهة برمجية تعتمد على **HTTPS**، ويمكنك اختبارها أو إرسال طلباتها بأدوات مثل **Postman** (المشار إليها بالسهم الأحمر العلوي وأيقونة Postman) أو عبر **AWS CLI** و**SDKs**.
    
- **Service Endpoint:**
   لكل خدمة في AWS نقطة نهاية (**Endpoint**) خاصة بها تستقبل الطلبات، وتظهر في المثال كـ `monitoring.us-east-1.amazonaws.com` (الخاصة بـ CloudWatch في منطقة `us-east-1`).


###  تحليل مثال طلب HTTPS (المشار إليه بالسهم الأحمر الأوسط)

يوضح المربع الرمادي شكل طلب HTTP خام يحدد العملية والوجهة والبيانات المرسلة:

- **السطر الأول (`GET / HTTP/1.1`):** نوع الطلب HTTP method والإصدار.
    
- **`host: monitoring.us-east-1.amazonaws.com`:**
   يحدد الـ Service Endpoint والمنطقة (**Region**) التي يذهب إليها الطلب.
    
- **`x-amz-target: GraniteServiceVersion20100801.GetMetricData`:**
   يحدد العملية المطلوبة داخل الخدمة (هنا جلب بيانات المقاييس `GetMetricData`).
    
- **`x-amz-date: 20180112T092034Z`:**
   طابع زمني (**Timestamp**) بصيغة ISO 8601 UTC؛ وجوده ضروري لمنع هجمات إعادة الإرسال (**Replay Attacks**) ولحساب التوقيع الأمني بدقة.
    
- **`Content-Type` و `Accept`:**
   يحددان أن صيغة البيانات المرسلة والمقبولة هي `application/json`.
    
- **`Content-Encoding` و `Content-Length` و `Connection`:**
   يوضحان ترميز محتوى AWS (`amz-1.0`)، وحجم الجسم (`45` بايت)، وإبقاء الاتصال مفتوحاً (`keep-alive`).
    

###  التفويض والتوقيع الأمني (المشار إليه بالسهم الأحمر السفلي)

- **Signed Request:**
   لا يكفي إرسال الطلب؛ يجب توقيعه تشفيرياً باستخدام خوارزمية **AWS Signature Version 4** (`AWS4-HMAC-SHA256`) عبر هيدر **`Authorization`** لإثبات هوية المرسل وسلامة الطلب دون تسريب المفتاح السري (**Secret Access Key**) في الشبكة.
    
- **التوكن المؤقت (Temporary Credentials / Token):**
   عند استخدام بيانات اعتماد مؤقتة (مثل **STS** أو **IAM Roles**)، يتم الحصول على توكن أو بيانات مؤقتة وتضمينها ضمن عملية المصادقة والتوقيع للوصول الآمن إلى الموارد.

![](Attachment/IMG-20261126093641546.png)

تشرح هذه الشريحة أن التعامل المباشر بإرسال طلبات **HTTP** خام إلى **AWS API** نادر عملياً، ويفضل الاعتماد على أدوات المطورين (**Developer Tools**) التي تمر جميعها عبر نفس طبقة الـ **API** للوصول إلى خدمات **AWS**.

- المصدر المرجعي: [ExamPro - CLF-C01](https://www.exampro.co/clf-c01)
    

###  الفكرة الأساسية في الشريحة

نادراً ما يرسل المستخدمون أو المطورون طلبات **HTTP** مباشرة إلى **AWS API** يدوياً، لأن كتابة الهيدرز وتجهيز التوقيع الأمني يدوياً لكل طلب أمر مرهق وعرضة للخطأ. بدلاً من ذلك، تسهل **Developer Tools** عملية التفاعل وتبني فوق **AWS API** مباشرة.

### طرق التفاعل مع AWS API الموضحة في الرسم

تتجه الأسهم الحمراء في المخطط من مختلف طرق الوصول نحو أيقونة **API** ومنها إلى **AWS**:

- **HTTP Request:**
   التفاعل المباشر مع **AWS API** عبر إرسال طلبات **HTTP** مباشرة.
    
- **AWS Management Console:**
   واجهة ويب مرئية بنمط **WYSIWYG** (ما تراه هو ما تحصل عليه) لإدارة الموارد عبر المتصفح.
    
- **AWS SDK:**
   التفاعل مع الـ **API** برمجياً باستخدام لغة البرمجة المفضلة لديك (مثل Python أو JavaScript أو Go).
    
- **AWS CLI:**
   التفاعل مع الـ **API** عبر سطر الأوامر أو برنامج **Terminal / Shell** لأتمتة المهام والسكربتات.
    

### متى نختار كل أداة عملياً؟

- **AWS Management Console:**
   مناسبة للاستكشاف السريع، التجربة الأولية، أو المراجعة البصرية في المراحل المبكرة.
    
- **AWS CLI:**
   مثالية للعمل اليومي من الطرفية، كتابة سكربتات الشيل، وأتمتة العمليات السريعة.
    
- **AWS SDK:**
   الخيار الأساسي عندما تكون التطبيقات أو الخدمات البرمجية نفسها هي التي تنشئ أو تعدل أو تقرأ موارد **AWS** ديناميكياً.

## AWS API - Follow Along



## AWS Management Console

## AWS Management Console - Follow Along

## Service Console

## Service Console - Follow Along

## AWS Account ID

## AWS Tools for PowerShell

## AWS Tools for PowerShell - Follow Along

## Amazon Resource Names (ARN)

## ARN - Follow Along

## AWS CLI

## AWS CLI - Follow Along

## AWS SDK

## AWS SDK - Follow Along

## AWS CloudShell

## Infrastructure as Code (IaC)

## CloudFormation

## CloudFormation - Follow Along

## Cloud Development Kit (CDK)

## AWS Toolkit for VSCode

## Access Key

## Access Key - Follow Along

## AWS Documentation

## AWS Documentation - Follow Along


----
----
---



