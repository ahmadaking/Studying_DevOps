# Process Models - Plan-driven, RAD, Prototyping & Incremental Delivery

إليك تلخيص تفصيلي للحلقة المرفقة (والتي تتناول نماذج عمليات تطوير البرمجيات **Software Process Models** بدءاً من مراجعة المراحل وتقسيم الفئات حتى **Waterfall** و **Prototyping** و **Incremental Delivery**)، مع الالتزام بعدم ترقيم العناوين الرئيسية أو الفرعية واستخدام الأقواس المربعة المفردة للروابط الخارجية [00:00](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=0), [01:24](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=84), [53:10](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=3190).

- [Source:](https://www.youtube.com/watch?v=SXkaI-Ciu2g&list=PLAowHBw9BCw7nXmpoevaOhk6kGmB9MQC5&index=3)
    

## الفكرة العامة ومظلة نماذج العمليات البرمجية

تؤكد المحاضرة أن أي عملية برمجية (**Software Process**) تمر بالأنشطة الأساسية المعروفة (مثل المتطلبات، والتصميم، والتنفيذ، والاختبار)، ولكن الفارق الجوهري بين نموذج وآخر يكمن في **كيفية ترتيب هذه الأنشطة وتكرارها** (هل تمضي بالتتابع واحدة تلو الأخرى، أم تتداخل وتعمل بشكل متوازٍ أو تدريجي) [00:00](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=0), [00:58](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=58), [01:33](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=93).

وقد تم عرض خريطة أو مظلة تجمع الفئات الأساسية لطرق بناء وتطوير البرمجيات كما وردت في الشرح [01:04](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=64), [01:53](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=113), [04:08](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=248):
![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-25_00-19-46.png]]


###  **Plan-driven Models:**
   فئة قائمة على التخطيط المسبق، والمثال الرئيسي المشروح لها في هذه الحلقة هو **Waterfall Model** [02:03](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=123), [05:44](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=344), [08:06](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=486).
خلينا نشرح **Plan-Driven Development Model**، وده مفهوم أساسي في Software Engineering، ومرتبط بالنماذج اللي اتكلمنا عنها: Waterfall وV-Model وSpiral.

أولًا، تصحيح بسيط للاسم: اسمه **Plan-Driven Model** مش Planed-Driven.

#### **يعني إيه Plan-Driven Model؟**

هو أسلوب لإدارة وتطوير مشاريع البرمجيات بيكون فيه التخطيط (Planning) هو الأساس قبل البدء في التنفيذ.

بمعنى إننا قبل ما نبدأ نكتب كود، بنحاول نحدد مسبقًا:

- إيه المطلوب من النظام؟
- إيه نطاق المشروع (Scope)؟
- هننفذ المشروع إزاي؟
- مين مسؤول عن كل مهمة؟
- هنحتاج وقت وميزانية قد إيه؟
- إزاي هنختبر النظام؟
- إيه المخاطر المحتملة؟

**الفكرة الأساسية: بنخطط للمشروع بصورة منظمة ومفصلة، وبعدها ننفذ وفقًا للخطة.**

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_01-31-05.png]]

#### **مراحل Plan-Driven Development**

تخيل إن شركة طلبت منك بناء نظام بنكي.
هنمشي في مراحل منظمة:

1. **Requirements Engineering**
    تحديد احتياجات العميل وكتابة المتطلبات في وثيقة SRS.
    
2. **Project Planning**
    تحديد الجدول الزمني والميزانية والموارد وتوزيع المسؤوليات.
    
3. **System & Software Design**
    تصميم معمارية النظام وقواعد البيانات والـAPIs.
    
4. **Implementation**
    كتابة الكود وتنفيذ المكونات.
    
5. **Testing & Verification**
    اختبار النظام ومراجعة مطابقته للمواصفات.
    
6. **Deployment & Delivery**
    إطلاق النظام وتسليمه للعميل.
    
7. **Maintenance**
    معالجة المشاكل والتحديثات بعد الإطلاق.


>[!Note] دي دورة مبسطة شائعة، وليست ترتيبًا إلزاميًا لكل Plan-Driven Project؛ بعض الأنشطة مثل إدارة المخاطر والاختبار بتستمر خلال مراحل متعددة.

#### **هل Plan-Driven هو نفسه Waterfall؟**

لا، ودي نقطة مهمة جدًا.

**Plan-Driven هو أسلوب أو فلسفة لإدارة عملية التطوير، بينما Waterfall هو Software Development Life Cycle Model.**



بعض النماذج اللي ممكن تكون Plan-Driven:
- **Waterfall Model**
- **V-Model**
- **Spiral Model**

#### **مثال عملي من عالم DevOps والـCloud**

خلينا نفترض إن عندك مشروع لبناء Cloud Infrastructure لجهة حكومية.

الجهة عندها متطلبات:

- استضافة البيانات داخل السعودية.
    
- Availability بنسبة 99.95%.
- Disaster Recovery.
- تشفير البيانات.
- دعم 10,000 مستخدم.

في منهج Plan-Driven هتعمل الآتي:

|المرحلة|المخرج (Deliverable)|
|---|---|
|Requirements|Infrastructure Requirements|
|Planning|Project Plan & Schedule|
|Architecture|High-Level Design|
|Detailed Design|Network & Infrastructure Design|
|Implementation|IaC & CI/CD Pipelines|
|Testing|Performance & Security Test Reports|
|Delivery|Production Infrastructure|
|Maintenance|Operations & SLA Reports|

وهنا هتلاقي إن شغلك كـDevOps Engineer جزء من مشروع هندسي أكبر، مش مجرد كتابة Terraform أو تشغيل Kubernetes.

#### **مميزات وعيوب Plan-Driven**

**المميزات**
- وضوح المسؤوليات.
- سهولة متابعة الميزانية.
- توثيق قوي.
- مناسب للعقود والمشاريع الحكومية.
- سهولة المراجعة والتدقيق.
    

**العيوب**

- التغيير قد يكون مكلفًا.
- التخطيط قد يستغرق وقتًا طويلًا.
- احتمال بناء شيء لا يحتاجه العميل.
- Feedback قد يتأخر.
    

#### **إمتى نستخدمه؟**

بيكون مناسبًا غالبًا لما:
- متطلبات المشروع واضحة ومستقرة نسبيًا.
- المشروع عليه التزامات تعاقدية.
- فيه اشتراطات قانونية وتنظيمية.
- النظام حساس ويحتاج توثيقًا واعتمادات.
- تكلفة التغيير بعد التنفيذ مرتفعة.
    
زي أنظمة الطيران، والبنوك، والجهات الحكومية، وبعض الأنظمة الطبية والصناعية.

#### **اربط المفاهيم الثلاثة ببعض**

عايزك تخرج من الجزء ده فاهم إننا بنتكلم عن مستويات مختلفة:

|المفهوم|السؤال اللي بيجاوب عنه|
|---|---|
|Plan-Driven|إزاي ندير ونخطط عملية التطوير؟|
|Waterfall|إزاي ننظم مراحل التطوير؟|
|V-Model|إزاي نربط التطوير بالاختبار؟|
|Spiral|إزاي ندير المخاطر خلال دورات التطوير؟|
|Agile|إزاي نتكيف مع التغييرات ونسلم بصورة متكررة؟|

ملاحظة: Plan-Driven وAgile اتجاهان في إدارة وتطوير البرمجيات، بينما Waterfall وV-Model وSpiral نماذج لدورة حياة التطوير. مش كل المصطلحات دي في نفس المستوى التصنيفي.

----
### **Rapid Application Development (RAD) / Incremental:**
   فئة تركز على التطوير السريع والتدريجي وتنقسم إلى مسارين:
   -  التطوير التطوري (**Evolutionary Development**) ومثاله **Prototyping Model**،
   - التطوير التزايدي (**Incremental Development**) ومثاله **Incremental Delivery Model** [02:22](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=142), [04:15](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=255), [21:08](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1268).
    
خلينا نشرح الاتنين، لأن فيه علاقة بينهم، لكن مهم تعرف إن **Rapid Application Development (RAD)** و**Incremental Development** مش نفس الحاجة.

الاتنين بيحاولوا يتجنبوا مشكلة إننا نقضي وقت طويل في التخطيط والتطوير قبل ما العميل يشوف أي نتيجة.

لكن كل واحد بيحقق ده بطريقة مختلفة:

- **RAD:**
   بيركز على سرعة التطوير، استخدام النماذج الأولية (Prototypes)، ومشاركة العميل باستمرار.
- **Incremental:**
   بيركز على تقسيم النظام إلى أجزاء (Increments)، وتسليم كل جزء شغال بصورة تدريجية.



3. **فئات ونماذج إضافية ومشاريع بحثية:**
   أشارت المحاضرة إلى ظهور فئات أحدث مرتبطة بإعادة الاستخدام (**Reuse-oriented**)، إضافة إلى مظلة **Agile** (مثل **Scrum**، و **Kanban**، و **Lean**، و **Extreme Programming**)، كما كُلّف الطلاب بالبحث والمقارنة حول نموذجين إضافيين هما **Spiral Model** و **V-Model** وتحديد تصنيفهما ومميزاتهما وعيوبهما ومخططهما [02:50](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=170), [04:25](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=265), [04:42](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=282).
    
---
---

## نموذج الشلال والتطوير المعتمد على التخطيط (Waterfall Model)

يندرج **Waterfall Model** تحت مظلة **Plan-driven**، حيث تُنفّذ المراحل خطوة تلو الأخرى بشكل متتابع من الأعلى إلى الأسفل (**Top-down / Sequential**)، ولا يُنتقل إلى المرحلة التالية إلا بعد اكتمال المرحلة السابقة بالكامل [08:06](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=486), [08:20](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=500), [13:04](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=784).

- **الاستخدام المناسب:**
   يُستخدم غالباً في الأنظمة الكبيرة أو ذات البيانات الحساسة (**Sensitive Data**)، مثل الأنظمة العسكرية أو الطبية، التي تتطلب تخطيطاً وتحليلاً معمقاً وطويلاً قبل البدء بالتنفيذ لتقليل الأخطاء قدر الإمكان [09:38](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=578), [14:46](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=886), [15:07](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=907).
    
- **التحديات والمخاطر:**
   يتميز بصعوبة استيعاب التغييرات (**Difficulty in accommodating change**) بعد بدء المراحل اللاحقة، كما أن أي قصور أو خطأ في مرحلة التحليل (**Analysis**) قد يترتب عليه إعادة هيكلة أو تعديل واسع ومكلف في المراحل التالية، بالإضافة إلى قلة التفاعل المباشر مع المستخدم بعد مرحلة المتطلبات حتى التسليم النهائي [10:30](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=630), [12:17](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=737), [13:23](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=803).
    
>[!Note]
> "الخطورة بتاعة Plan-driven methodologies عموما واللي منها Waterfall إن لو حصل مشكلة في Analysis أو ما عرفتش تحلل كويس أو بطريقة صحيحة 100% فإنت بالتالي هعيد الـ Structure كله بتاع السيستم" [10:55](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=655)

### التعامل مع التغيير والتطوير السريع (RAD)

لمواجهة صعوبة التكيف مع التغيير (**Coping with Change**) وتقليل تكلفة إعادة العمل (**Rework**)، أشارت المحاضرة إلى نهجين رئيسيين:![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.46.43 AM.png]]
- **Change Anticipation**
   (توقع التغيير مبكراً قبل حدوثه عبر تصور ونموذج أولي لأخذ موافقة المستخدم)، 
- **Change Tolerance**
   (السماح بتغييرات تدريجية محدودة عبر تقسيم العمل إلى أجزاء أصغر) [15:57](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=957), [16:06](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=966), [18:16](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1096).

وتتميز نماذج **Rapid Application Development (RAD)** عموماً بما يلي [21:08](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1268), [21:25](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1285):

- **تداخل الأنشطة:**
   تكون أنشطة العملية البرمجية متداخلة (**Interleaved**) بدلاً من أن تكون مفصولة كلياً بالتوالي الصارم [21:42](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1302), [21:50](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1310).
    
- **التسليم عبر إصدارات:**
   يُبنى النظام ويُقدّم في صورة إصدارات (**Versions**) متتابعة بدلاً من إخراجه دفعة واحدة في النهاية [22:00](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1320), [22:16](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1336).
    
- **تفاعل وثيق مع المستخدم:**
   يرتبط المطورون والمستخدمون بعلاقة تفاعلية مستمرة لمراجعة التصورات والتعديلات ومواكبة المتطلبات [28:53](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1733), [29:19](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1759), [40:25](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2425).
![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.46.43 AM.png]]
---
---

## Rapid Application Model
*(RAD as answer to copy with change)*

### **Rapid Application Development (RAD)**
![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.52.18 AM.png]]

#### **إيه RAD؟**

هو نموذج لتطوير البرمجيات هدفه إنتاج التطبيقات بسرعة، من خلال التطوير السريع والنماذج الأولية والتفاعل المستمر مع العميل.

بدل ما تقضي شهور في كتابة وثائق وتصميم كل تفاصيل النظام، بتعمل نموذج أولي بسرعة، تعرضه على العميل، تاخد ملاحظاته، وتعدّل عليه.

**الفكرة الأساسية: Build quickly → Get Feedback → Improve.**
![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_01-53-12.png]]


في التقسيم اللي بتدرسه، عندنا فرعين رئيسيين:

1. Incremental Models.
2. Evolutionary Models.
#### **مراحل RAD**

في النموذج الكلاسيكي المرتبط بـ James Martin، فيه أربع مراحل أساسية:

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.53.56 AM.png]]


#### **مثال عملي على RAD**

تخيل إن شركة طلبت منك بناء نظام لإدارة الموظفين (HR System).

بدل ما تقعد 3 شهور تصمم النظام بالكامل:

 **الطريقة التقليدية**
تصميم شامل ← تطوير شامل ← اختبار ← تسليم
 
 **طريقة RAD**:
1. تعمل Prototype لشاشة تسجيل الموظفين خلال أيام.
2. تعرضها على HR Manager وتأخذ ملاحظاته.
3. تعدل التصميم وتبني وظائف التسجيل الفعلية.
4. تكرر العملية مع الحضور والإجازات والمرتبات.
5. تختبر النظام وتجهزه للإطلاق.

>[!Note]
>لاحظ إن العميل هنا مش مجرد شخص بيسلمك المتطلبات في البداية؛ هو مشارك معاك طول عملية التطوير.


---
### **Evolutionary Models**

#### **الفكرة الأساسية**

هنا بنبدأ بنسخة أولية من النظام، وبعد كده نفضل نطورها ونحسنها بناءً على Feedback المستخدم.
الفرق المهم إننا مش بالضرورة نكون عارفين كل المتطلبات من البداية.

**Requirements evolve as the system evolves.**
![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_02-10-07.png]]

في Evolutionary Models فيه أكثر من أسلوب، وأهم مثالين لدراستهم:

- Evolutionary Prototyping.
- Spiral Model.

#### نموذج النماذج الأولية ( **Evolutionary Prototyping**)

بنبدأ بـ Prototype بسيط، ونعرضه على المستخدم، ونطور نفس النموذج تدريجيًا حتى يتحول إلى النظام النهائي.
![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_02-11-29.png]]

ينتمي **Prototyping Model** إلى التطوير التطوري (**Evolutionary Development**) ضمن **RAD**، ويقوم على بناء نموذج أولي مصغر يوضح تصوراً عاماً للنظام ككل ومزاياه الأساسية لعرضه على المستخدم والحصول على موافقته وتغذيته الراجعة مبكراً [02:22](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=142), [23:16](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1396), [24:55](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1495).

- **آلية العمل:**
   يبدأ بأخذ نظرة عامة على النظام وتحديد المتطلبات الأولية، ثم بناء نموذج أولي (**Prototype**) واختباره وعرضه على المستخدم للحصول على **Approval**، ثم إعادة تحسين وتطوير النموذج عبر دورات (**Iterations**) بناءً على ملاحظات المستخدم حتى الوصول إلى النسخة المعتمدة وبناء النظام الفعلي [26:03](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1563), [29:57](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1797), [31:01](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1861).
    
- **Throw-away Prototype مقابل الاستمرار:**
   يمكن أن يكون النموذج الأولي نموذجاً مؤقتاً يُستبعد بعد توضيح المتطلبات وأخذ الموافقة للعمل بعدها بالأدوات والبيئة الفعلية (**Throw-away Prototype**)، أو يتم تطويره وتوسيعه تدريجياً وصولاً للنظام النهائي [25:33](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1533), [32:58](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1978), [34:10](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2050).
    
- **المزايا:**
   يقلل سوء الفهم بين الفريق والعميل، ويحسّن قابلية الاستخدام (**Usability**) وملاءمة النظام لاحتياجات المستخدم، ويساعد في اكتشاف المشكلات وتعديلها مبكراً بتكلفة أقل من إعادة بناء نظام كامل بعد التنفيذ [31:46](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1906), [32:10](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1930), [32:28](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=1948).

مثال: نظام حجز مواعيد مستشفى.

**Iteration 1:**

- شاشة تسجيل الدخول.
    
- شاشة حجز موعد بسيطة.
    

العميل يجرب النظام ويكتشف إن طريقة اختيار الطبيب غير واضحة.

**Iteration 2:**

- تحسين واجهة اختيار الطبيب.
    
- إضافة عرض التخصصات.
    

العميل يجرب مرة أخرى ويطلب عرض المواعيد المتاحة.

**Iteration 3:**

- إضافة التقويم.
    
- عرض المواعيد المتاحة.
    
- تأكيد الحجز.
    

وهكذا لحد ما النموذج يتطور إلى النظام المطلوب.

---

#### **Throwaway Prototyping**

مهم تعرف الفرق بينه وبين Evolutionary Prototyping:

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_02-12-47.png|431]]

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_02-12-58.png|452]]

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 2.13.20 AM.png]]

----

#### **Spiral Model**

ده نموذج تكراري (Iterative) قائم على إدارة المخاطر (Risk-Driven).

بيجمع بين التطوير التدريجي وتحليل المخاطر في كل دورة.


---

### نموذج التسليم التزايدي (Incremental Delivery Model)

ينتمي **Incremental Delivery Model** إلى **Incremental Development** ضمن **RAD**، ويعتمد على تقسيم النظام إلى أجزاء أو أنظمة فرعية (**Subsystems / Increments**) يمكن تقسيمها وترتيبها حسب الأولوية (**Priority**) [02:32](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=152), [34:22](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2062), [36:34](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2194).
كلمة Incremental معناها إضافة تدريجية.

بنقسم النظام الكبير إلى أجزاء (Increments)، وكل جزء بيضيف مجموعة وظائف جديدة للنظام.

يعني بدل ما نبني النظام كله مرة واحدة، بنبني نسخة أولى، وبعدها نزود عليها وظائف جديدة في كل إصدار.

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_02-03-12.png]]



#### خطوات التنفيذ والدمج في النموذج التزايدي

- **التقسيم والأولوية:** 
  بعد أخذ نظرة عامة على النظام وتحديد إمكانية تقسيمه إلى أجزاء مستقلة نسبياً، تُرتّب الأجزاء حسب أولوية العميل أو حاجة العمل للبدء بالأكثر أهمية أولاً [36:18](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2178), [36:34](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2194), [36:41](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2201).
    
- **دورة كل جزء:**
  يُنفّذ لكل جزء (**Increment**) أنشطته (تحليل، تصميم، تنفيذ، اختبار) ثم يُتحقق منه (**Validate**) ويُسلّم أو يُدمج (**Integrate**) مع الأجزاء السابقة حتى يكتمل النظام النهائي (**System Complete**) [37:56](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2276), [41:44](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2504), [42:03](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2523).
    
**مثال عملي**

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 2.03.58 AM.png|165]]

كل Increment بيكون جزءًا متكاملًا قابلًا للتشغيل، وبيتم دمجه مع الأجزاء السابقة.

#### **إيه اللي بيحصل داخل كل Increment؟**

كل Increment بيمر بمجموعة أنشطة:

1. Requirements Analysis.
2. Design.
3. Implementation.
4. Testing.
5. Integration.
6. Delivery.
    

يعني كل جزء بيمثل دورة تطوير صغيرة.

#### **مميزات Incremental Model**
- العميل بيستلم أجزاء شغالة مبكرًا.
- إمكانية تحديد أولويات الوظائف.
- اكتشاف الأخطاء مبكرًا.
- توزيع التطوير على مراحل.
- تقليل مخاطر انتظار المنتج بالكامل قبل التسليم.
#### **عيوبه**
- محتاج تصميم معماري جيد من البداية.
- ممكن تظهر مشاكل Integration.
- التعديلات الكبيرة في المعمارية قد تكون مكلفة.
- لازم نحافظ على توافق الأجزاء مع بعضها.

## الفروق والملاحظات الختامية في المحاضرة

- **Iteration Vs Increment:**
   أوضحت المحاضرة أن **Iteration** تشير إلى طبيعة تكرار دورات العمل والأنشطة، بينما **Increment** تشير إلى الناتج أو الجزء أو الإصدار الملموس الذي يخرج من الدورة ويُضاف أو يُسلّم [48:11](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2891), [48:52](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2932), [49:15](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2955).
    
- **الفرق الجوهري بين Prototyping و Incremental Delivery:**
   يركز **Prototyping** على عرض تصور شامل للنظام ومزاياه لأخذ الموافقة وتوضيح المتطلبات ولا يُطرح أجزاء منه كإنتاج مستقل قبل اكتماله، بينما يقسّم **Incremental Delivery** النظام إلى أجزاء/أنظمة فرعية يمكن تطوير كل جزء واختباره وتشغيله أو دمجه تدريجياً، مع مراعاة أن بعض الأنظمة قد لا تقبل التقسيم أو قد تتحفظ بعض الإدارات على عدم رؤية النظام كاملاً في البداية [37:41](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2261), [45:14](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=2714), [56:33](https://www.youtube.com/watch?v=SXkaI-Ciu2g&t=3393).



![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 2.18.10 AM.png]]

ملحوظة أكاديمية: دي خريطة تنظيمية مبسطة للمذاكرة وفق التقسيم اللي ذكرته من المحاضرة. التصنيفات الأكاديمية تختلف؛ Spiral مثلًا يُصنف عادةً كنموذج مستقل قائم على المخاطر، وليس بالضرورة فرعًا من RAD.


## **اربط الكلام بشغلك في DevOps**

خلينا نفترض إنك بتبني Customer Portal باستخدام Flask وPostgreSQL وRedis.

ممكن تطبق Incremental Development بالشكل ده:

|الإصدار|الوظائف|
|---|---|
|V1|Authentication|
|V2|Customer Management|
|V3|Redis Caching|
|V4|Monitoring|
|V5|Reporting|

ومع كل إصدار:

- GitHub Actions يعمل CI.
    
- Automated Tests تتحقق من الوظائف.
    
- Docker يبني Image جديدة.
    
- CD ينشر الإصدار.
    
- Prometheus وGrafana يتابعوا الأداء.
    

أما Evolutionary Prototyping، فممكن تبدأ بواجهة Customer Portal بسيطة، تعرضها على المستخدمين، وتفضل تحسن نفس المنتج حسب ملاحظاتهم.

أما Spiral، فقبل كل دورة كبيرة تحلل مخاطر مثل أمن بيانات العملاء، وفقدان البيانات، والأداء.