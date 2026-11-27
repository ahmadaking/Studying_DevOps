# Cloud Architecture 
 L7 Titles and Subtitles
☁ 2:12:13  Cloud Architecture
2:12:13  Cloud Architecture Terminologies
2:14:00  High Availability
2:15:02  High Scalability
2:15:43  High Elasticity
2:16:34  Fault Tolerance
2:17:20  High Durability
2:17:58  Business Continuity Plan
2:19:07  Disaster Recovery Options
2:21:44  RTO Visualized
2:23:20  RPO Visualized
2:24:46  Architectural Diagram Example
2:31:56  High Availability - Follow Along

## Cloud Architecture [02:12:10]

### Key Architectural Principles
* **Design for Failure:** Build resilient, self-healing systems assuming components will fail.
* **Decouple Components:** Use queues/microservices so failure in one service doesn't crash the system.
* **Elasticity vs. Scalability:**
  * *Scalability:* Capacity to grow and handle increased traffic.
  * *Elasticity:* Capacity to expand AND shrink automatically according to load.
### Disaster Recovery (DR) Strategies
* **Backup & Restore:** Lowest cost, highest RTO/RPO (slowest recovery).
* **Pilot Light:** Core infrastructure runs continuously; scale out after disaster.
* **Warm Standby:** Scaled-down version of full environment running continuously.
* **Multi-Site Active-Active:** Zero downtime, highest cost; full workload active across multiple regions.


## Cloud Architecture Terminologies
![IMG-20260730151319303](English_Content/Attachment/IMG-20260730151319303.png)

![IMG-20260730163432753](English_Content/Attachment/IMG-20260730163432753.png)

### أولاً: الفرق بين الـ Roles

- **Solutions Architect:**
   الشخص اللي بيصمم حل تقني متكامل باستخدام أكتر من نظام أو مكون، عن طريق البحث، التوثيق (Documentation)، والتجربة.
    
- **Cloud Architect:**
   نوع متخصص من الـ Solutions Architect تركيزه الأساسي يكون على بناء الحلول باستخدام خدمات الكلاود (Cloud Services).
    

### ثانياً: المصطلحات المعمارية (المحددة بالسهم الأحمر)

الـ Cloud Architect لازم يوازن بين المصطلحات دي في تصميمه حسب متطلبات البيزنس:

- **Availability (التوافرية):** قدرة النظام على البقاء متاحاً وشغالاً للمستخدمين باستمرار. مثال شائع هو **High Availability (HA)** إنك تقلل نقاط الفشل الفردية (Single Points of Failure) بحيث لو مكون وقع، النظام يفضل شغال.

- **Scalability (القابلية للتوسع):** قدرة النظام على النمو والزيادة بسرعة أو بدون عوائق لما الحمل (Traffic/Load) يزيد—سواء بتكبير الموارد الحالية (**Vertical Scaling**) أو إضافة نسخ/عقد أكتر (**Horizontal Scaling**).

- **Elasticity (المرونة التلقائية):** قدرة النظام على **التوسع والانكماش تلقائياً** صعوداً وهبوطاً حسب الطلب الفعلي في اللحظة (مثلاً يزيد وقت الذروة ويقل وقت الهدوء لتوفير الموارد). _(ملاحظة عملية: الـ Scalability بتصف القدرة على النمو عموماً، بينما الـ Elasticity بتركز على التكيف الديناميكي السريع مع تغير الحمل)._

- **Fault Tolerance (تحمل الأعطال):** قدرة النظام على الاستمرار في العمل بدون انقطاع أو فقدان للبيانات حتى لو حصل عطل في جزء معين، وده غالباً بيتحقق بوجود تكرار فوري (Redundancy) ونسخ احتياطية نشطة.

- **Disaster Recovery (التعافي من الكوارث):**
 القدرة على استعادة النظام والبيانات والعمل بعد حدوث مشكلة كبيرة أو كارثة، وده مرتبط بمفهوم 
	**Durability** (حفظ البيانات بدون فقدان على المدى الطويل) وتحديد أهداف مثل 
	**RTO** (أقصى وقت مسموح للرجوع للخدمة) و 
	**RPO** (أقصى كمية بيانات ممكن يحصل فيها فقدان).

### ثالثاً: العوامل التجارية (المحددة بالقوس الأحمر تحت)

أي تصميم معماري لازم يراعي البعد التجاري (Business Factors) قبل التنفيذ:

- **Security (الأمان):**
   مدى أمان الحل وحماية البيانات والوصول والصلاحيات والامتثال للمعايير المطلوبة.
    
- **Cost (التكلفة):**
   إجمالي تكلفة التشغيل والصيانة، وهل الحل مناسب لميزانية المشروع وقيمته التجارية ولا هيكون مكلف زيادة عن اللزوم.

## High Availability

![IMG-20260730163543851](English_Content/Attachment/IMG-20260730163543851.png)


الصورة تشرح مفهوم **High Availability (التوافرية العالية)** وكيف يحققه **Elastic Load Balancer** بتوزيع الأحمال عبر عدة **Availability Zones (مناطق توافر)**، مع سهم أحمر يشير إلى نقطة تفرع الترافيك من الـ Load Balancer نحو السيرفرات في AZ 1 وAZ 2 وAZ 3.

### الفكرة الأساسية لـ High Availability

الهدف الأساسي هو استمرار الخدمة للمستخدمين دون توقف عبر:

- **Eliminating Single Points of Failure:**
   عدم الاعتماد على سيرفر واحد أو مركز بيانات واحد، بحيث لا يؤدي تعطل عنصر واحد إلى سقوط النظام بالكامل.
    
- **Maintaining Performance:**
   ضمان بقاء الأداء ضمن مستوى مقبول حتى أثناء الأعطال أو ارتفاع الحمل.
    

### دور الـ Elastic Load Balancer والسهم الأحمر

- **مسار الترافيك في الرسم:** الترافيك يبدأ من **Route 53 (أيقونة 53)** كـ DNS، ثم يتجه إلى **Elastic Load Balancer**، ومن عند **السهم الأحمر** يتفرع ليوزع الحمل على السيرفرات الموزعة في **AZ 1** و**AZ 2** و**AZ 3**.
    
- **توزيع الحمل (Load Distribution):** يوزع الطلبات بالتساوي قدر الإمكان بين السيرفرات في نفس المنطقة أو عبر مناطق مختلفة.
    
- **الفحوصات الصحية والتحويل التلقائي (Health Checks & Failover):** عندما يصبح سيرفر أو مركز بيانات غير متاح أو غير سليم (**Unhealthy**)، يتوقف الـ Load Balancer عن إرسال الترافيك إليه ويوجهه فقط إلى المراكز والسيرفرات السليمة والمتاحة.
    
    

### أهمية توزيع العمل على عدة Availability Zones

- **Multi-AZ Deployment:** تشغيل التطبيقات عبر أكثر من Availability Zone (كل AZ تمثل مركز بيانات أو مجموعة مراكز معزولة نسبياً في الطاقة والشبكة ضمن نفس Region) يحمي الخدمة من أعطال مستوى الـ AZ.
    
- **Resilience During Outages:** حتى لو تعطلت منطقة أو منطقتان (1 أو 2 AZs)، تبقى الخدمة متاحة للمستخدمين عبر المناطق المتبقية السليمة.
    
    image_d56da2.jpg
    

### ملاحظة معمارية عملية

تحقيق High Availability على مستوى الـ Compute والـ Load Balancer لا يكفي وحده؛ يجب أن تكون **قاعدة البيانات (Database)** و**التخزين (Storage)** ومشاركة **الجلسات/الحالة (Session/State)** متوافقة مع تعدد المناطق حتى لا يصبح التخزين نقطة فشل واحدة عند حدوث Failover.


## High Scalability

![IMG-20260730163642015](English_Content/Attachment/IMG-20260730163642015.png)

## High Elasticity

![IMG-20260730163735454](English_Content/Attachment/IMG-20260730163735454.png)


## Fault Tolerance

![IMG-20260730163835720](English_Content/Attachment/IMG-20260730163835720.png)



## High Durability

![IMG-20260730163919722](English_Content/Attachment/IMG-20260730163919722.png)

## Business Continuity Plan


![IMG-20260730164108805](English_Content/Attachment/IMG-20260730164108805.png)

تنتقل بنا هذه الشريحة إلى أحد أهم المفاهيم في إدارة الأنظمة، الهندسة المعمارية (Architecture)، والتعافي من الكوارث (Disaster Recovery): 
**خطة استمرارية الأعمال (Business Continuity Plan - BCP)** والعمودين الأساسيين لها: **RPO** و **RTO**.

بصفتك مهندساً، هذان المفهومان هما اللذان يحددان **معمارية السحابة التي ستصممها** و**حجم التكلفة (Cost)** التي ستدفعها الشركة!

### 🧠الشرح العميق: BCP والمفهومان الأساسيان

> **خطة استمرارية الأعمال (BCP):**

هي الوثيقة والإستراتيجية الشاملة التي توضح كيف ستستمر المؤسسة في العمل والتعافي عند وقوع **انقطاع غير مخطط له في الخدمات (unplanned disruption)** مثل: تعطل مركز بيانات كامل، هجوم فدية (Ransomware)، أو انقطاع في الشبكة.

ولقياس نجاح هذه الخطة، نعتمد على محوري الزمن التاليين:

> 🟢 1. هدف نقطة التعافي (Recovery Point Objective - RPO)

- **المفهوم الهندسي:** هو **الحد الأقصى المسموح به لخسارة البيانات**، ويُقاس بالزمن بالرجوع إلى الخلف من لحظة وقوع الكارثة.
- **السؤال المباشر:** _"ما هي كمية البيانات التي يمكنك تحمّل خسارتها؟"_ (How much data are you willing to lose?)
    

> **مثال عملي:**

نفترض أنك تعمل على قاعدة بيانات، وتقوم بعمل أخذ نسخ احتياطية (Backups) **كل 4 ساعات** (مثلاً الساعة 12:00، 4:00، 8:00).

- لو وقعت الكارثة وانفجر السيرفر الساعة **7:59 مساءً**:
- آخر نسخة محفوظة لديك هي نسخة الساعة **4:00 مساءً**.
- البيانات التيُ كتبت بين الساعة 4:00 و7:59 **ضاعت تماماً** (3 ساعات و59 دقيقة من البيانات).
- إذا كان الـ RPO المحدد للشركة هو **ساعة واحدة فقط**، فهذه الكارثة تُعتبر **فشلاً في الامتثال للـ BCP**!
    

>[!tip] 💡 **القاعدة المعمارية:**
> 
> كلما قَلّ الـ RPO (مثلاً تريد RPO = 0 أو ثوانٍ معدودة)، احتجت لآليات **مزامنة بيانات لحظية (Synchronous Replication)** مثل Amazon Aurora Global Database، مما **يرفع التكلفة بشكل كبير**.

> 🔵 2. هدف زمن التعافي (Recovery Time Objective - RTO)

- **المفهوم الهندسي:** هو **الحد الأقصى المسموح به لتوقف الخدمة (Downtime)** بعد وقوع الكارثة حتى العودة للعمل الطبيعي، دون تكبد خسائر مالية أو تشغيلية فادحة.
    
- **السؤال المباشر:** _"ما هي مدة التوقف التي يمكنك تحمّلها؟"_ (How much time are you willing to go down?)
    

. **مثال عملي:**

وقع الانقطاع الساعة **2:00 ظهراً**.

- فريق العمل بدأ إصلاح العطل أو تحويل الـ Traffic إلى السيرفر البديل، وتصليح السيرفرات واستعادة النظام اكتملت الساعة **2:30 ظهراً**.
- زمن التوقف الفعلي (Downtime) كان **30 دقيقة**.
- إذا كان الـ RTO المستهدف للشركة هو **15 دقيقة**، فهذا يعني أن عملية الاستعادة كانت بطيئة وتجاوزت الـ RTO المسموح به!
    

>[!tip] 💡 **القاعدة المعمارية:**
> 
> كلما قَلّ الـ RTO (تريد عودة الخدمة في ثوانٍ)، احتجت إلى أنظمة **Failover تلقائية وموارد تعمل بنظام Active-Active**، بينما لو كان الـ RTO كبيراً (24 ساعة مثلاً)، يمكنك الاعتماد على استعادة النسخ الاحتياطية يدوياً (Backup & Restore).

### 📊 الرسم البياني الموضّح بالشريحة (Timeline View)

![IMG-20260730164528114](English_Content/Attachment/IMG-20260730164528114.png)

>[!warning] 🎯 2. أمثلة وتطبيقات بأسلوب امتحانات AWS

إليك كيف يأتي هذا المفهوم في امتحانات **AWS Certified Cloud Practitioner** و **Solutions Architect**:

>[!WARNING] **السؤال الأول: (مستوى Cloud Practitioner)**
**An e-commerce business requires that in the event of a system failure, no more than 15 minutes of transactional data should be lost. Which business continuity metric describes this requirement?**
>- **A)** Recovery Time Objective (RTO)
>- **B)** Recovery Point Objective (RPO)
>- **C)** Service Level Agreement (SLA)
>- **D)** Mean Time Between Failures (MTBF)
    

> 💡 **الإجابة الصحيحة:** **(B) Recovery Point Objective (RPO)**
> 
> **السبب:** السؤال يتحدث عن **خسارة البيانات بالزمن (data loss)** $\rightarrow$ هذا هو RPO مباشرة.

>[!WARNING] **السؤال الثاني: (مستوى Solutions Architect - سيناريو معمارية)**
**A company is designing a disaster recovery strategy for a critical application. The application must be back online within 10 minutes after an outage occurs, and the company can tolerate a maximum data loss of up to 5 minutes.**
>
>**How should the Solutions Architect define the RTO and RPO for this strategy?**
>- **A)** RTO = 5 minutes, RPO = 10 minutes   
>- **B)** RTO = 10 minutes, RPO = 5 minutes
>- **C)** RTO = 15 minutes, RPO = 0 minutes
>- **D)** RTO = 0 minutes, RPO = 15 minutes
    

> 💡 **الإجابة الصحيحة:** **(B) RTO = 10 minutes, RPO = 5 minutes**
> 
> **السبب:**
> 
> - العودة للعمل خلال 10 دقائق (Back online = Downtime) $\rightarrow$ **RTO = 10 minutes**
>     
> - الحد الأقصى لخسارة البيانات هو 5 دقائق (Data loss) $\rightarrow$ **RPO = 5 minutes**
>     

>[!tip] 🔑 الخلاصة الذهبية للفرق بينهما في الامتحان:
>- **RPO** = **Data Loss** (البيانات والنسخ الاحتياطي - نظرة للخلف $\leftarrow$).    
>- **RTO** = **Downtime** (زمن التوقف والتعافي - نظرة للأمام $\rightarrow$).

## Disaster Recovery Options

![IMG-20260730164919619](English_Content/Attachment/IMG-20260730164919619.png)

هذه الشريحة هي **الربط المباشر والشديد الأهمية** بين المفهومين اللذين شرحناهما للتو (RPO و RTO) وبين **التكلفة المالية والمعمارية (Cost vs. Time)** في AWS.

القاعدة الذهبية هنا: **كلما أردت RPO و RTO أقرب للصفر، كلما قفزت التكلفة بشكل خطي أو أسي.**

### 🧠 المقايضة الأساسية (The Trade-Off)

المخطط يعرض **الخيارات الأربعة الأساسية للتعافي من الكوارث (Disaster Recovery Options)** مُرتبة من الأرخص/الأبطأ إلى الأغلى/الأسرع.

### 🛠️ 2. تفكيك الاستراتيجيات الأربع بعمق معمارياً

#### 1️⃣ النسخ الاحتياطي والاستعادة (Backup & Restore)

- **الفكرة:** تأخذ نسخاً احتياطية دورية للبيانات (Snapshots / S3 Backups) وتخزنها في Region آخر. لا توجد أي بنيات تحتية شغالّة (Running) في المنطقة الاحتياطية.
    
- **عند وقوع الكارثة:** تقوم بإنشاء سيرفرات EC2 وقواعد بيانات جديدة من الصفر، ثم تقوم بتهيئتها وتحميل النسخ الاحتياطية عليها.
- **الأداء:** RPO/RTO يقاس بـ **ساعات (Hours)**.
- **التكلفة:** **Low (الأرخص إطلاقاً)** — لأنك تدفع فقط مقابل تخزين البيانات (Storage).
    

#### 2️⃣ شعلة التوجيه (Pilot Light)

- **المفهوم:** مستوحى من شعلة السخان الصغير الذي يظل مشتعلاً طوال الوقت حتى يُشعل الفرن كاملاً عند الحاجة.

- **الفكرة:** **البيانات الأساسية فقط** (Core Data / Databases) يتم مزامنتها باستمرار إلى الـ Region الآخر وتكون شغالّة باستمرار. بينما سيرفرات التطبيق (App Tier) تكون مجهزة على شكل **AMIs أو CloudFormation templates ولكنها مُطفأة**.
    
- **عند وقوع الكارثة:** تقوم بتشغيل سيرفرات التطبيق وعمل Scale out لها وتوجيه الـ Traffic لقاعدة البيانات الجاهزة.
    
- **الأداء:** RPO/RTO في حدود **عشرات الدقائق (~10mins)**.
    
- **التكلفة:** **منخفضة إلى متوسطة** — تدفع مقابل قاعدة بيانات صغيرة شغالّة باستمرار لتلقي التحديثات + storage.
    

#### 3️⃣ الاستعداد الدافئ (Warm Standby)

- **الفكرة:** نسخة مصغرة كاملة من النظام (Scaled-down copy) تعمل بشكل مستمر في الـ Region الثاني.
    
- **طريقة العمل:** هناك سيرفرات EC2 تعمل بالفعل، وقاعدة بيانات تعمل، ولكن بعدد أقل (مثلاً سيرفر واحد بدل 10). النظام جاهز لاستقبال حركة المرور فوراً، وتستخدم **Auto Scaling Group** لزيادة الموارد (Scale up) بسرعة عند تحويل حركة المرور إليه.
    
- **عند وقوع الكارثة:** تقوم ببساطة بتوسيع البيئة (Scale up) وتغيير الـ DNS عبر Route 53.
    
- **الأداء:** RPO/RTO يقاس بـ **دقائق معدودة (Minutes)**.
    
- **التكلفة:** **عالية نسبياً** — لأن هناك موارد حاسوبية (EC2) وقواعد بيانات تعمل 24/7 حتى لو بحجم مصغر.
    

#### 4️⃣ متعدد المواقع - نشط/نشط (Multi-Site Active/Active)

- **الفكرة:** النظام يعمل بكامل قوته (Full Capacity / Scaled up) في **منطقتين (Regions) أو أكثر بنفس الوقت**.
    
- **طريقة العمل:** حركة المرور (Traffic) تُوزع بين المنطقتين باستمرار بواسطة Route 53. البيانات تتزامن لحظياً (Real-time continuous replication) بين المنطقتين (مثل استخدام Amazon Aurora Global Database).
    
- **عند وقوع الكارثة:** إذا انهارت منطقة كاملة، المستخدم لن يشعر بأي شيء! الـ Traffic يذهب تلقائياً للمنطقة الثانية الشغالة بالفعل.
    
- **الأداء:** RPO/RTO هو **لحظي / الوقت الفعلي (Real-time / Near Zero)**.
    
- **التكلفة:** **High ( الأغلى إطلاقاً)** — لأنك تدفع تكلفة تشغيل بنيتين تحتيين كاملتين بشكل مزدوج.
    

>[!warning] 📊 جدول مقارنة سريع لأسئلة الامتحان (Exam Matrix)

|**الاستراتيجية**|**RPO / RTO**|**حالة الموارد في الـ DR Region**|**التكلفة**|
|---|---|---|---|
|**Backup & Restore**|Hours|لا شيء يعمل (Data Backups فقط)|$|
|**Pilot Light**|~10 Mins|قاعدة البيانات فقط تعمل|$$|
|**Warm Standby**|Mins|بيئة كاملة بحجم مصغر (Scaled-down)|$$$|
|**Multi-Site (Active/Active)**|Real-time|بيئة كاملة بحجم كامل (Scaled-up) وتستقبل Traffic|$$$$|

>[!Question] 🎯 3. تطبيقات ومواضع أسئلة الامتحانات

>[!question] **السؤال الأول: (مستوى Solutions Architect)**
>**A company has a business-critical database. The company's Disaster Recovery policy requires an RTO of less than 15 minutes and an RPO of a few minutes. Cost is a secondary concern, but the company does not want to run full capacity in a secondary region continuously.**
>
> **Which Disaster Recovery strategy should the architect recommend?**
> - **A)** Backup and Restore
> - **B)** Pilot Light
> - **C)** Warm Standby
> - **D)** Multi-Site Active/Active
    

> 💡 **الإجابة الصحيحة:** **(C) Warm Standby**
> 
> **السبب:**
> 
> - يطلب RTO بالدقائق (أقل من 15 دقيقة).
>     
> - يشترط **عدم تشغيل السعة الكاملة (does not want to run full capacity)**، مما يستبعد Multi-Site.
>     
> - الخيار المثالي الذي يعمل بسعة مصغرة وجاهز في دقائق هو **Warm Standby**.
>     

>[!question] **السؤال الثاني: (مستوى Cloud Practitioner)**
>
**A company wants to implement the most cost-effective Disaster Recovery strategy on AWS. The application can tolerate several hours of downtime during a disaster.**
>
>**Which DR strategy fits this requirement?**
> - **A)** Multi-Site Active/Active
> - **B)** Warm Standby
> - **C)** Pilot Light
> - **D)** Backup and Restore
    

> 💡 **الإجابة الصحيحة:** **(D) Backup and Restore**
> 
> **السبب:** الكلمات المفتاحية هي **Most cost-effective** (الأقل تكلفة) و **Tolerate several hours** (تحمل عدة ساعات من التوقف) $\rightarrow$ هذا ينطبق تماماً على **Backup & Restore**.


## RTO Visualized
![IMG-20260730173530088](English_Content/Attachment/IMG-20260730173530088.png)
هذه الشريحة تُعتبر من **أذكى وأهم المنحنيات الاقتصادية والهندسية (Cost-Benefit Analysis)** في عالم الـ Cloud Architecture والـ Disaster Recovery!

الهدف منها ليس فقط تعريف **RTO (Recovery Time Objective)**، بل الإجابة على السؤال المعماري الصعب: **كيف تختار الشركة استراتيجية التعافي المناسبة لها مالياً وهندسياً؟**

### 🧠 تفكيك المنحنى الهندسي (Graph Analysis)

لدينا محوران رئيسيان ومستقيمان متقاطعان:

#### 📐 المحاور:

1. **المحور الأفقي ($X$-axis):** `Length of Service Interruption` $\rightarrow$ مدة انقطاع الخدمة (كلما اتجهنا يميناً، زاد زمن التوقف).
    
2. **المحور الرأسي ($Y$-axis):** `Cost and Complexity` $\rightarrow$ التكلفة المالية والتعقيد الهندسي.
    

#### 📉 2. المنحنيان المتعاكسان:

> 🔵 المنحنى الأزرق: تكلفة التعافي (`Recovery Cost`)

يمثل التكلفة التي تدفعها لتبني استراتيجيات التعافي:
- **إذا أردت زمن توقف شبه صفر (Real-time):**
   تحتاج استراتيجيات معقدة جداً مثل **Multi-Site Active/Active** $\rightarrow$ فتكون التكلفة والتعقيد في قمة المنحنى الأزرق (مرتفعة جداً).
- **إذا تقبلت زمن توقف طويل (عدة ساعات):**
   تستخدم استراتيجيات بسيطة مثل **Backup & Restore** $\rightarrow$ فتهبط التكلفة إلى أسفل المنحنى الأزرق (منخفضة جداً).
    

> 🔴 المنحنى الأحمر: تكلفة تأثير خروج الخدمة (`Cost of Business Impact`)

يمثل الخسائر المالية وتضرر سمعة الشركة بسبب توقف الخدمة:
- **إذا كان زمن الانقطاع قصيراً جداً:**
   تكون الخسائر التشغيلية ضئيلة (أسفل المنحنى الأحمر).
- **كلما طال زمن الانقطاع:**
   تتضاعف الخسائر المادية (شرط جزائي، توقف المبيعات، غضب العملاء) وتتجه التكلفة إلى أعلى المنحنى الأحمر بشكل أسي.
    

### 🎯 3. النقطة الذهبية للتعافي (The Optimal RTO Point)

لاحظ الدائرتين الحمراوين الموضحتين على الرسم:
1. **تقاطع المنحنيين (Intersection Point):**
    هذه هي نقطة التوازن المالي الهندسية (Sweet Spot). عندها تكون **تكلفة الاستراتيجية المساوية لتكلفة خسائر التوقف**.
    
2. **خط الـ RTO العمودي (Orange Dashed Line):**
    تحدده المؤسسة (`defined by the organization`). يمثل **أقصى تأخير مقبول**، ويتقاطع مع خط التكلفة المسموح بها (`Acceptable Recovery Cost`).
    

>[!tip] 💡 **الخلاصة المعمارية:**
> 
> اختيار استراتيجية التعافي ليس اختياراً تكنولوجياً فقط، بل هو **قرار مالي**. إذا كانت دقيقة التوقف تكلف متجرك الإلكتروني 100,000$، ستستثمر في **Multi-Site Active/Active**. أما إذا كانت مدونتك الشخصية توقفت لمدة يوم ولن تخسر شيئاً، فـ **Backup & Restore** كافٍ تماماً.

>[!Warning] 📝 4. أمثلة وتطبيقات بأسلوب امتحانات AWS

إليك سؤالين بأسلوب امتحانات **AWS Certified Cloud Practitioner (CLF-C02)** و **AWS Certified Solutions Architect - Associate (SAA-C03)**:

>[!question] **السؤال الأول: (مستوى Cloud Practitioner)**
>
**A company is evaluating Disaster Recovery options for its core application. The company wants to balance the high cost of cloud resources against the financial impact of potential downtime.**
>
**According to Disaster Recovery best practices, what determines the Recovery Time Objective (RTO)?**
>
> - **A)** The maximum amount of continuous data loss the company can tolerate.   
> - **B)** The acceptable time window during which the service can be unavailable without causing unacceptable business impact.
> - **C)** The time required by AWS Support to restore a backed-up Amazon EC2 instance.   
> - **D)** The total time it takes to replicate data between two AWS Regions using AWS Direct Connect.
    

> 💡 **الإجابة الصحيحة:** **(B)**
> 
> **السبب:** هذا هو التعريف النصي في الشريحة: الـ RTO يحدد نافذة الوقت المقبولة التي يمكن أن تكون الخدمة فيها غير متاحة (`unavailable`) دون أن تتسبب في أثر مالي فادح للشركة (`unacceptable business impact`).

>[!question] **السؤال الثاني: (مستوى Solutions Architect - سيناريو تجاري)**
>
**A financial company runs a high-volume trading platform. Every minute of system downtime costs the company approximately $500,000 in lost trades and compliance penalties. The Solution Architect needs to recommend a Disaster Recovery strategy.**
>
**Based on the tradeoff between Recovery Cost and Cost of Business Impact, which DR option should be selected?**
>
>- **A)** Backup and Restore, because it provides the lowest recovery infrastructure cost.
 >   
>- **B)** Pilot Light, because it replicates data continuously with minimal compute cost.
 >   
>- **C)** Multi-Site Active/Active, because the high business impact cost justifies the high recovery cost for a near-zero RTO.
 >   
>- **D)** Warm Standby, because it reduces the RTO to several hours while keeping compute costs half.
    

> 💡 **الإجابة الصحيحة:** **(C) Multi-Site Active/Active**
> 
> **السبب:** بما أن تكلفة تأثير خروج الخدمة (`Cost of Business Impact`) خيالية ($500,000/دقيقة)، فإن المنحنى الأحمر يرتفع فوراً بشكل مرعب. هذا يُبرر تقاطعه عند أعلى تكلفة تعافي في المنحنى الأزرق لتحقيق **Near-Zero RTO**.

>[!warning] 🔑 Cheat Sheet للامتحان:
> - **RTO** $\rightarrow$ متعلق بـ **Downtime / Service Interruption** (زمن الانقطاع).
 >   
>- **اختيار الـ DR Strategy** $\rightarrow$ هو موازنة بين **Recovery Cost** (المنحنى الأزرق) و **Business Impact Cost** (المنحنى الأحمر).

## RPO Visualized

![IMG-20260730173720789](English_Content/Attachment/IMG-20260730173720789.png)

تكتمل الصورة الآن! هذه الشريحة هي التوأم المباشر للشريحة السابقة، ولكنها تُركز هذه المرة على **RPO (Recovery Point Objective)** وخسارة البيانات بدلاً من زمن التوقف (RTO).

المفهوم يتشابه في المعادلة الاقتصادية، لكنه يختلف جذرياً في **التقنيات المستخدمة بداخل AWS** (تزامن البيانات وآليات النسخ الاحتياطي).

### 🧠 تفكيك الرسم البياني الخاص بـ RPO

#### 📐 المحاور المتغيرة:

1. **المحور الأفقي ($X$-axis):** `Data Loss before Service Interruption` $\rightarrow$ مقدار البيانات المفقودة قبل انقطاع الخدمة (يقاس بالزمن: ثوانٍ، دقائق، أو ساعات للخلف).
    
2. **المحور الرأسي ($Y$-axis):** `Cost and Complexity` $\rightarrow$ التكلفة والتعقيد المعماري.
    

#### 📉 تحليل المنحنيين في حالة البيانات:

> 🔵 المنحنى الأزرق: تكلفة آليات حماية البيانات (`Recovery Cost`)

- **إذا أردت RPO مساوٍ للصفر (Zero Data Loss):** تحتاج تقنيات **المزامنة اللحظية المستمرة (Synchronous Continuous Replication)**. البيانات تُكتب في مكانين في نفس اللحظة قبل أن يحصل التطبيق على تأكيد النجاح $\rightarrow$ وهذا يرفع التكلفة والتعقيد والـ Latency لمستويات قياسية (أعلى المنحنى).
    
- **إذا تقبلت خسارة بيانات لعدة ساعات:** تكفيك **النسخ الاحتياطية الدورية (Periodic Snapshots / Backups)** كل 12 أو 24 ساعة $\rightarrow$ فتكون التكلفة منخفضة جداً (أسفل المنحنى).
    

> 🔴 المنحنى الأحمر: خسائر تضرر البيانات (`Cost of Business Impact`)

- **إذا فقدت بيانات بضع ثوانٍ:** الأثر المالي يكون ضئيلاً ويمكن إعادة إدخالها يدوياً.
- **كلما اتسعت الفجوة وفقدت بيانات ساعات أو أيام:** تتضاعف الخسائر (فقدان معاملات مالية للمستخدمين، مشاكل تدقيق ومحاسبة قانونية) وتتجه التكلفة إلى الأعلى بشكل أسي.
    

### 🎯 النقطة الذهبية والفرق بين RTO و RPO في الرسم

إذا لاحظت منحنى RPO ستجد فيه **هبوطاً حاداً (Cliff)** بين `Multi-Site` و `Warm Standby / Pilot Light`:

![IMG-20260730174529062](English_Content/Attachment/IMG-20260730174529062.png)


- الانتقال من **Async (غير متزامن)** إلى **Sync (متزامن لحظي)** هو القفزة الأكبر في التكلفة والتعقيد في معمارية قواعد البيانات!
    

>[!warning] 📝 أمثلة وتطبيقات بأسلوب امتحانات AWS

>[!question] **السؤال الأول: (مستوى Cloud Practitioner)**
>
**A financial application processes credit card transactions and cannot tolerate losing any transaction data in the event of an outage. What metric specifies this acceptable limit of data loss?**
>
>- **A)** Recovery Time Objective (RTO)
 >   
>- **B)** Recovery Point Objective (RPO)
 >   
>- **C)** Maximum Tolerable Downtime (MTD)
 >   
>- **D)** Service Level Objective (SLO)
    

> 💡 **الإجابة الصحيحة:** **(B) Recovery Point Objective (RPO)**
> 
> **السبب:** السؤال يدور بالكامل حول **خسارة البيانات (data loss)** $\rightarrow$ المقياس الخاص بذلك دائماً هو **RPO**.

>[!question] **السؤال الثاني: (مستوى Solutions Architect - سيناريو هندسي)**
>
**A Solution Architect is designing a disaster recovery architecture for a PostgreSQL database on Amazon RDS. The business requires an RPO of less than 5 minutes and an RTO of under 15 minutes, while keeping costs as low as possible.**
>
**Which combination of strategy and configuration satisfies these requirements?**
>
>- **A)** Use **Backup & Restore** by taking automated EBS snapshots every 24 hours.
 >   
>- **B)** Deploy **RDS Multi-AZ** with a read replica in a secondary AWS Region using **Pilot Light**.
 >   
>- **C)** Deploy a **Multi-Site Active/Active** cross-region setup with Aurora Global Database.
 >   
>- **D)** Export database dumps to Amazon S3 every hour using AWS Lambda.
    

> 💡 **الإجابة الصحيحة:** **(B)**
> 
> **السبب:**
> 
> - RPO أقل من 5 دقائق يعني أننا نحتاج **Replication مستمر غير متزامن** (RDS Cross-Region Read Replica تحقق RPO بالثواني/الدقائق).
>     
> - RTO أقل من 15 دقيقة يعني إمكانية ترقية الـ Read Replica إلى Primary عند الكارثة (**Pilot Light**).
>     
> - الخيار (C) مبالغ فيه مالياً، والخياران (A) و (D) يفشلان في تحقيق RPO الـ 5 دقائق.
>     

>[!Tip] 🔑 المقارنة النهائية الشاملة للامتحان (The Ultimate DR Cheat Sheet)

| **المفهوم** | **المقياس الأساسي**                   | **السؤال الذهبي**                           | **التقنية المساعدة في AWS**             |
| ----------- | ------------------------------------- | ------------------------------------------- | --------------------------------------- |
| **RPO**     | **Data Loss** (حجم البيانات المفقودة) | _كم دقيقة/ساعة بيانات أستطيع تحمّل ضياعها؟_ | Replication / Snapshots / AWS Backup    |
| **RTO**     | **Downtime** (زمن التوقف والتعافي)    | _كم دقيقة/ساعة يستغرق النظام للعودة للعمل؟_ | Route 53 Failover / Auto Scaling / AMIs |
## Architectural Diagram Example

![IMG-20260730175004247](English_Content/Attachment/IMG-20260730175004247.png)

[CLF-C01 — Architectural diagram example ](https://www.youtube.com/watch?v=qhw95WvSQfQ)

هذا الدرس من دروس دورة **ExamPro (AWS Cloud Practitioner CLF-C02)** يهدف إلى **تجميع كل خدمات AWS التي درستها مفردة في لوحة معمارية واحدة شاطئة ومكتملة**؛ لرؤية كيف تتفاعل الخدمات مع بعضها لتشغيل تطبيق ويب متكامل، عالي التوافر (High Availability)، وقابل للتوسع (Scalability)، وآمن (Secure).

سأنشئ لك تفكيكاً عميقاً وشاملاً لمكونات هذا الرسم المعماري الشائع (**Multi-Tier Web Application Architecture**)، وكيف ينساب الطلب (Traffic Flow) خطوة بخطوة.

### 🧭 رحلة الطلب (End-to-End Request Flow)

![](Attachment/IMG-20261126091652362.png)

تخيل مستخدماً يفتح متجرك أو تطبيقك من متصفح جهازه:

![IMG-20260730180434670](English_Content/Attachment/IMG-20260730180434670.png)


### 🏗️ تفكيك طبقات الرسم المعماري (Layer-by-Layer)

#### 🔴 الطبقة الأولى: الواجهة الخارجية (Edge & Content Delivery)

- **Amazon Route 53:**
    
    - **دورها:** خادم الـ DNS الذكي. عند كتابة `example.com` تحول اسم الدومين إلى عنوان IP الخاص بموزع الأحمال أو الـ CDN.
        
- **Amazon CloudFront:**
    
    - **دورها:** شبكة توصيل المحتوى (CDN) الموزعة عالمياً على سيرفرات قريبة من المستخدمين (Edge Locations).
        
    - **الفائدة:** تقوم بكاشينج (Caching) للصور والملفات الثابتة بدلاً من إجهاد السيرفرات الرئيسية.
        
- **Amazon S3:**
    
    - **دورها:** التخزين السحابي للملفات الثابتة (Static Assets) التي يخدمها CloudFront مباشرة.
        

#### 🔵 الطبقة الثانية: الشبكة والعزل (VPC & Subnets)

- **Amazon VPC (Virtual Private Cloud):**
    
    - **دورها:** الجدار الشبكي الخيالي الذي يعزل بنيتك التحتية عن باقي مستخدمي السحابة.
        
- **المناطق المتاحة (Multi-AZ Deployment):**
    
    - يتم تقسيم الـ VPC عبر **مقصورتين فيزيائيتين منفصلتين (AZ1 & AZ2)** لضمان تحمّل الأعطال (Fault Tolerance). إذا احترق مركز بيانات AZ1، يستمر التطبيق عبر AZ2.
        
- **تقسيم الـ Subnets:**
    
    - **Public Subnets (شبكات عامة):**
       تحتوي فقط على مكونات تتصل بالإنترنت مباشرة مثل **Application Load Balancer (ALB)** و **Internet Gateway (IGW)**.
        
    - **Private Subnets (شبكات خاصة):**
       تضم السيرفرات والتطبيقات (**EC2**) التي لا يجب أن يراها الإنترنت الخارجي.
        

#### 🟢 الطبقة الثالثة: الحوسبة وتوزيع الأحمال (Compute & Load Balancing)

- **Application Load Balancer (ALB):**
    
    - **دوره:** استلام طلبات الـ HTTP/HTTPS من الإنترنت وتوزيعها بالتساوي على سيرفرات الـ EC2 المتعددة عبر الـ AZs.
        
- **Auto Scaling Group (ASG):**
    
    - **دورها:** إدارة سيرفرات الـ EC2 ديناميكياً. إذا زاد عدد الزوار تقوم بإنشاء سيرفرات جديدة تلقائياً (**Scale Out**)، وإذا قل الطلب تقوم بإطفائها (**Scale In**).
        

#### 🟡 الطبقة الرابعة: البيانات والتخزين (Database Tier)

- **Amazon RDS (Relational Database Service) - Multi-AZ:**
    
    - **دورها:** قاعدة البيانات الرئيسية للتطبيق (مثل MySQL أو PostgreSQL).
        
    - **طريقة عملها عالي التوافر:**
        
        - توجد قاعدة البيانات الأساسية (**Primary DB**) في AZ1.
        - توجد نسخة احتياطية صامتة (**Standby DB**) في AZ2 تتلقى التحديثات لحظياً (**Synchronous Replication**). 
        - إذا انهارت الـ Primary DB، تحول AWS الاتصال تلقائياً إلى الـ Standby خلال ثوانٍ بدون تدخل بشري (**Automated Failover**).
            

#### 🛡️ الطبقة الخامسة: الأمان والحماية (Security & Governance)

- **Security Groups:**
    
    - جدران حماية برمجية (Stateful Virtual Firewalls).
    - **قاعدة الأمان الذهبية (Least Privilege):**
        - الـ ALB يقبل Traffic على المنفذ 80/443 من الإنترنت.
        - سيرفرات الـ EC2 لا تقبل Traffic **إلا من الـ ALB فقط**.
        - قواعد البيانات لا تقبل Traffic **إلا من سيرفرات الـ EC2 فقط**.
            
- **AWS IAM:**
    - إدارة الهويات والأذونات للتحكم فيمن يمكنه التعديل على هذه الخدمات.
        

### 🎯 3. أهم مبادئ AWS المعمارية المطبقة في هذا الرسم (Well-Architected Framework)

1. **Design for Failure (التصميم لمواجهة الأعطال):**
    
    - استخدام منطقتين منفصلتين (Multi-AZ) لكل المكونات (ALB, EC2, RDS).
        
2. **Decoupling / Loose Coupling (فك الارتباط):**
    
    - الـ ALB يفصل العميل عن السيرفرات؛ لو تعطل سيرفر EC2 يقوم الـ ALB بتحويل الحركة لسيرفر آخر دون أن يشعر المستخدم.
        
3. **Elasticity (المرونة):**
    
    - الـ Auto Scaling Group يتوسع ويتقلص حسب الحاجة دون إهدار للمال.
        
4. **Defense in Depth (الدفاع متعدد الطبقات):**
    
    - حماية على مستوى الـ Edge (CloudFront/WAF)، على مستوى الشبكة (VPC/Subnets)، وعلى مستوى السيرفر (Security Groups).
        

>[!warning] 📝 كيف يأتيك هذا الدرس في الامتحان؟

>[!question]- **سؤال التوافر العالي:** _"شركة تريد تشغيل قاعدة بيانات مع ضمان العودة الفورية في حال حدوث عطل في الـ Data Center؟"_
    
    $\rightarrow$ **Amazon RDS Multi-AZ Deployment**.
    
>[!question] - **سؤال حماية السيرفرات:** _"أين يجب وضع سيرفرات التطبيق (Application Servers) لضمان عدم وصول الإنترنت المباشر لها؟"_
    
    $\rightarrow$ في **Private Subnets** خلف **Application Load Balancer** في الـ Public Subnet.
    
>[!question] **سؤال المحتوى الثابت:** _"كيف تقرر معمارية السحابة تقليل العبء على سيرفرات EC2 وتسريع تقديم الصور والملفات للعملاء حول العالم؟"_
    
    $\rightarrow$ استخدام **Amazon S3 مع Amazon CloudFront**.

## High Availability - Follow Along

![IMG-20260730180524829](English_Content/Attachment/IMG-20260730180524829.png)


[CLF-C01 — HA Follow Along](https://www.youtube.com/watch?v=Z8Xo9sIlC4M)

هذا الدرس يتناول موضوعاً يُعتبر **المرجع الأول والأهم لكل مهندس معمارية سحابية (Solutions Architect)** في AWS: **إطار عمل الهندسة المعمارية الجيدة (AWS Well-Architected Framework)**.

الهدف من هذا الدرس هو تزويدك بمعايير تقييم الأنظمة للسؤال: _"هل النظام الذي صممته على AWS مصمم بأفضل طريقة ممكنة، أم أنه مليء بالأخطاء والثغرات؟"_

### 🏛️ الركائز الست لإطار عمل AWS (The 6 Pillars)

يقوم إطار العمل على **6 ركائز أساسية**. في الامتحانات، سيعطيك سيناريو معين ويسألك: _"أي ركيزة من ركائز إطار العمل تم تطبيقها هنا؟"_

#### 1️⃣ التميز التشغيلي (Operational Excellence)

- **المفهوم:** القدرة على تشغيل الأنظمة ومراقبتها، وتحسين العمليات اليومية باستمرار لتوفير قيمة للأعمال.
    
- **الأفكار والتقنيات المفتاحية:**
    - **الأتمتة وتطبيق Infrastructure as Code (IaC):** تنفيذ التغييرات كأكواد برمجية (مثل AWS CloudFormation أو Terraform) بدلاً من التعديل اليدوي.
    - **تتبع الأعطال:** إجراء مراجعات post-mortem وتوقع الفشل قبل حدوثه.
    
- **خدمات AWS المرتبطة:**
   CloudWatch, CloudTrail, AWS Config, CloudFormation.
    

#### 2️⃣ الأمان (Security)

- **المفهوم:** حماية البيانات والأنظمة والأصول، مع تقييم المخاطر وتحديد استراتيجيات التخفيف منها.
    
- **الأفكار والتقنيات المفتاحية:**
    
    - **مبدأ أقل صلاحية (Principle of Least Privilege):** عدم إعطاء أي شخص أو خدمة صلاحية لا تحتاجها.
    - **التشفير (Encryption):** تشفير البيانات في حالة السكون (At Rest) وفي حالة النقل (In Transit).
    - **التتبع والمراقبة:** تسجيل كل حركة تحدث داخل الحساب.
        
- **خدمات AWS المرتبطة:** IAM, AWS KMS, AWS WAF, GuardDuty, Security Hub.
    

#### 3️⃣ الاعتمادية والتوافر (Reliability)

- **المفهوم:** قدرة النظام على التعافي من الأعطال البرمجية أو البنيوية، والتوسع تلقائياً لتلبية الطلب ومنع الانقطاع.
    
- **الأفكار والتقنيات المفتاحية:**
    
    - **التصميم المباشر لمواجهة الفشل (Design for Failure):** التوزيع على مناطق متعددة (Multi-AZ).
    - **التعافي التلقائي (Automated Recovery):** استبدال المكونات المعطوبة تلقائياً دون تدخل بشري.

- **خدمات AWS المرتبطة:** Auto Scaling, ELB (Load Balancers), Route 53, AWS Backup.
    

#### 4️⃣ كفاءة الأداء (Performance Efficiency)

- **المفهوم:** استخدام الموارد الحاسوبية بشكل كفء لتلبية متطلبات النظام، والحفاظ على هذه الكفاءة مع تغير التكنولوجيا والطلب.
    
- **الأفكار والتقنيات المفتاحية:**
    
    - **اختيار الموارد المناسبة (Right-sizing):** اختيار نوع السيرفر وقاعدة البيانات المناسبة لطبيعة العمل.
    - **التوزيع العالمي واستخدام الكاش (Caching & Global Distribution):** تقليل زمن الاستجابة (Latency) عن طريق تقريب المحتوى من المستخدم.
        
- **خدمات AWS المرتبطة:** CloudFront, ElastiCache, Lambda (Serverless), Global Accelerator.
    

#### 5️⃣ تحسين التكلفة (Cost Optimization)

- **المفهوم:** تشغيل الأنظمة بأقل تكلفة ممكنة وتجنب الإهدار المالي للموارد غير المستغلة.
    
- **الأفكار والتقنيات المفتاحية:**
    - **الدفع مقابل الاستخدام الفعلي (Pay-as-you-go).**
    - **إيقاف الموارد غير المستعملة (Decommission unattached resources).**
    - **استخدام نماذج التسعير المناسبة:** مثل Reserved Instances أو Spot Instances لتقليل التكاليف.
        
- **خدمات AWS المرتبطة:** AWS Cost Explorer, Budgets, Compute Optimizer, Savings Plans.
    

#### 6️⃣ الاستدامة (Sustainability)

- **المفهوم:** تقليل الأثر البيئي واستهلاك الطاقة الناتج عن تشغيل أحمال العمل السحابية (Environmental Impact).
    
- **الأفكار والتقنيات المفتاحية:**
    - **تقليل الهدر وتقليص البصمة الكربونية:** تعظيم الاستفادة من الموارد (Maximizing Utilization) لاستغلال الحد الأقصى من السيرفرات بدلاً من تركها تعمل فارغة.
    - **استخدام المعالجات الموفرة للطاقة:** مثل معالجات AWS Graviton المعتمدة على معمارية ARM.
        
- **خدمات AWS المرتبطة:** Customer Carbon Footprint Tool, AWS Graviton Processors.
    

### 🛠️ أداة التقييم: AWS Well-Architected Tool

داخل لوحة تحكم AWS توجد خدمة مجانية تسمى **AWS Well-Architected Tool**:

- تتيح لك الإجابة على مجموعة من الأسئلة المعيارية حول نظامك.
    
- تخرج لك بتقرير يحدد **المخاطر العالية (High Risks - HRIs)** و**المخاطر المتوسطة (Medium Risks)** في تصميمك، مع توصيات بكيفية إصلاحها.
    

>[!warning] 📝 أمثلة من الامتحان (Exam Scenarios)

>[!question] **السؤال الأول: (مستوى Cloud Practitioner)**
>
**A company is replacing its physical servers with AWS CloudFormation templates to automate infrastructure deployment and changes. Which pillar of the AWS Well-Architected Framework does this action represent?**
>
>- **A)** Security
 >   
>- **B)** Operational Excellence
 >   
>- **C)** Performance Efficiency
 >   
>- **D)** Cost Optimization
    

> 💡 **الإجابة الصحيحة:** **(B) Operational Excellence**
> 
> **السبب:** أتمتة البنية التحتية واستخدام الكود (Infrastructure as Code) لإدارة العمليات والتغييرات يُعد تطبيقا مباشر لركيزة **Operational Excellence**.

>[!question] **السؤال الثاني: (مستوى Solutions Architect)**
>
**A company wants to migrate an application to AWS and run it on Amazon EC2. The company needs to minimize energy consumption and reduce the carbon footprint of its workloads. Which pillar of the AWS Well-Architected Framework addresses this requirement?**
>
>- **A)** Reliability
>    
>- **B)** Cost Optimization
>    
>- **C)** Sustainability
 >   
>- **D)** Operational Excellence
    

> 💡 **الإجابة الصحيحة:** **(C) Sustainability**
> 
> **السبب:** تقليل استهلاك الطاقة والأثر البيئي (Carbon footprint) هما المحور الرئيسي لركيزة **Sustainability**.

>[!Tip] 🔑 Cheat Sheet سريع لربط الكلمات المفتاحية بالركائز:

| **الكلمة المفتاحية في السؤال**                      | **الركيزة المناسبة (Pillar)** |
| --------------------------------------------------- | ----------------------------- |
| Automation, IaC, Operations, Monitoring             | **Operational Excellence**    |
| Encryption, Least Privilege, Compliance, IAM        | **Security**                  |
| Recovery, Multi-AZ, High Availability, Auto-healing | **Reliability**               |
| Latency, Caching, Global, Right-sizing              | **Performance Efficiency**    |
| Right-pricing, Reserved Instances, Unused resources | **Cost Optimization**         |
| Carbon footprint, Energy consumption, Environmental | **Sustainability**            |

---
---
---
