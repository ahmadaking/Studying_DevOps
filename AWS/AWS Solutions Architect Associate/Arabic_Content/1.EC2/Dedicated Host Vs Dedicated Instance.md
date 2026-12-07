الفرق بين **Dedicated Host** و **Dedicated Instance** في AWS EC2 هو: مين اللي بيتحكم في تخصيص الـ Physical Server، وهل عندك رؤية وتحكم في الـ Hardware نفسه ولا لأ.

الاتنين بيضمنوا إن الـ EC2 Instances بتاعتك تشتغل على Hardware مخصص لحسابك (Single-Tenant Hardware)، بدل مشاركة نفس الـ Physical Server مع عملاء AWS آخرين.

لكن مستوى التحكم مختلف تمامًا.

## **1. Dedicated Host**
*Hardware-level control*

![](Attachments/file-20261128225250081.png)

AWS بتخصص لك Physical Server بالكامل.

يعني أنت بتستأجر السيرفر الفيزيائي نفسه، وتقدر تتحكم في توزيع الـ EC2 Instances عليه.

**المميزات:**

- معرفة عدد الـ Physical Cores والـ Sockets.
    
- التحكم في مكان تشغيل الـ Instances على مستوى الـ Host.
    
- معرفة الـ Host ID.
    
- الاستفادة من Existing Server-Bound Software Licenses مثل بعض تراخيص Windows Server وSQL Server حسب شروط الترخيص.
    
- التحكم في Host Affinity وHost Placement.
    

**Use Case:**

شركة عندها Software License مرتبط بعدد الـ Physical CPU Sockets أو Cores، وعايزة تلتزم بشروط الترخيص.

Dedicated Host هو الاختيار المناسب.

## **2. Dedicated Instance**

*Instance-level isolation*
![](Attachments/file-20261128225315218.png)

هنا AWS بتضمن إن الـ EC2 Instances بتاعتك تشتغل على Hardware مخصص لحسابك، لكن AWS هي اللي بتدير توزيعها على الـ Physical Servers.

**المميزات:**

- Hardware مخصص لحسابك.
    
- مفيش مشاركة للـ Hardware مع Instances تابعة لحسابات AWS أخرى.
    
- AWS بتدير الـ Physical Infrastructure.
    
- مش محتاج تتحكم في توزيع الـ Instances على مستوى الـ Host.
    

**Use Case:**

شركة عندها متطلبات Compliance بتفرض عدم مشاركة الـ Physical Hardware مع عملاء آخرين، لكنها مش محتاجة تعرف تفاصيل الـ Physical Server أو تتحكم فيه.

Dedicated Instance مناسب.

## **المقارنة المباشرة**

|Feature|Dedicated Host|Dedicated Instance|
|---|---|---|
|Physical Server|مخصص لك بالكامل|Hardware مخصص لحسابك|
|Hardware Visibility|نعم|لا|
|Control over placement|نعم|لا|
|Socket / Core visibility|نعم|لا|
|License management|يدعم BYOL حسب الترخيص|محدود|
|AWS manages placement|لا، عندك تحكم أكبر|نعم|
|Cost model|Host-based|Instance-based|

## **مثال يثبت الفرق**

تخيل إن AWS عندها Data Center فيه Physical Server:

**Dedicated Host**

Your Physical Server

**EC2-1**

**EC2-2**

أنت عندك رؤية وتحكم أكبر في الـ Physical Host وتوزيع الـ Instances عليه.

**Dedicated Instance**

AWS-managed Hardware

**EC2-1**

**EC2-2**

AWS هي اللي بتختار الـ Physical Host، وممكن Instances تانية من نفس حسابك تشارك نفس الـ Host.

## **أهم نقطة في امتحان AWS SAA**

احفظ السيناريوهات دي:

- محتاج Physical Server مخصص + تعرف عدد الـ Sockets والـ Cores + تتحكم في Placement → **Dedicated Host**.
    
- محتاج Hardware مخصص لأسباب Compliance أو Isolation ومش مهتم بتفاصيل الـ Physical Server → **Dedicated Instance**.
    
- محتاج تشغل تراخيص Software مرتبطة بالـ Physical Server → غالبًا **Dedicated Host**.
    

**ملحوظة مهمة:** Dedicated Host وDedicated Instance مش بديل عن Multi-AZ أو Spread Placement Groups؛ دول بيتعاملوا مع نوع تخصيص الـ Hardware، مش ضمان توزيع التطبيق ضد أعطال الـ Availability Zone.

**الخلاصة للحفظ:**

- Dedicated Host = I control the physical server.
    
- Dedicated Instance = AWS controls the physical server, I get hardware isolation.