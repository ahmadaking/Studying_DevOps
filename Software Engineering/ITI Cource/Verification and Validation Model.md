# **Verification and Validation Model**

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_01-05-56.png]]

بص، الـ **V-Model (Verification and Validation Model)** من أهم نماذج تطوير البرمجيات والأنظمة، ومرتبط ارتباطًا وثيقًا جدًا بالـ Requirements Engineering.

ولو فهمت الـ Spiral Model، فالـ V-Model هيضيف لك زاوية تفكير مختلفة تمامًا.

الفرق الأساسي:

- **Spiral Model:** بيركز على إدارة المخاطر Risk Management خلال دورات التطوير.
    
- **V-Model:** بيركز على ربط كل مرحلة من مراحل التصميم والتطوير بمرحلة اختبار مقابلة ليها.
    

يعني بدل ما نخلص تطوير النظام كله وبعدين نبدأ نفكر هنختبره إزاي، إحنا من البداية بنحدد إزاي هنتأكد إن كل جزء اتبنى صح.

## **يعني إيه V-Model؟**

اسمه V-Model لأن شكل مراحل التطوير والاختبار بيكون شبه حرف V.
![[Studying_DevOps/Software Engineering/ITI Cource/attachments/img-2026-11-26_01-07-09.png]]


الجانب الشمال بيمثل مراحل التحليل والتصميم (Verification).
القاع بيمثل مرحلة التنفيذ (Coding / Implementation).
الجانب اليمين بيمثل مراحل الاختبار والتحقق (Validation).

**الفكرة الأساسية:** كل مرحلة على الشمال بيكون ليها مرحلة اختبار مقابلة على اليمين.
## ** نفهم شكل حرف V**

خلينا نقسمه لثلاث مناطق:

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.08.26 AM.png]]

فيه أربع مراحل تطوير أساسية، وأمام كل واحدة مرحلة اختبار مقابلة ليها.

## **مراحل V-Model بالتفصيل**

**أولًا: الجانب الشمال – Verification**

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.09.53 AM.png]]

**ثانيًا: منتصف حرف V – Implementation**

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.10.57 AM.png]]

**ثالثًا: الجانب اليمين – Validation**

هنا بنبدأ نختبر النظام، لكن مش اختبار واحد شامل؛ عندنا مستويات مختلفة.

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.11.21 AM.png]]


## **أهم نقطة: العلاقة بين كل مرحلة واختبارها**

احفظ الجدول ده لأنه جوهر الـV-Model:

|مرحلة التطوير|مرحلة الاختبار المقابلة|
|---|---|
|User Requirements|Acceptance Testing|
|System Requirements|System Testing|
|Architecture Design|Integration Testing|
|Detailed Design|Unit Testing|

يعني مثلًا لما بنكتب System Requirements، مش بنستنى لما نخلص البرمجة عشان نفكر هنختبرها إزاي.
من البداية بنحدد معايير نجاح اختبار الـSystem Testing.
**وده معناه إن Test Planning بيبدأ بدري جدًا، بالتوازي مع مراحل التصميم والتحليل.**

## **مثال عملي: بناء نظام مستشفى**

تخيل إن مستشفى طلبت منك بناء Hospital Management System.

**المشروع: Hospital Management System**
*نظام إدارة المرضى والحجوزات والفواتير.*
**1. User Requirements**

المستشفى عايزة نظام يسمح بحجز المواعيد وإدارة ملفات المرضى والفواتير.

**2. System Requirements**

- تسجيل بيانات المرضى.
- إدارة مواعيد الأطباء.
- التحكم في صلاحيات المستخدمين.
- حماية البيانات الطبية.
    

**3. Architecture Design**

- Patient Service.
- Appointment Service.
- Billing Service.
- PostgreSQL Database.
- Authentication Service.
    
**4. Detailed Design**
تحديد APIs، والـDatabase Schema، وقواعد التحقق من البيانات.

**5. Implementation**
المطورون ينفذون الخدمات والواجهات.

**6. Unit Testing**
هل دالة تسجيل المريض تعمل بشكل صحيح؟

**7. Integration Testing**
هل خدمة الحجز تتواصل مع خدمة بيانات الأطباء؟

**8. System Testing**
هل النظام كله يحقق متطلبات الأداء والأمان؟

**9. Acceptance Testing**
هل موظفو المستشفى والأطباء راضون عن النظام ويستطيعون تنفيذ مهامهم؟

لاحظ هنا إن كل اختبار بيرجع لمرحلة سابقة، وده اللي بيدي النموذج شكله حرف V.

## **Verification vs Validation**

دي من أهم النقاط في Requirements Engineering.

|Verification|Validation|
|---|---|
|هل بنبني المنتج صح؟|هل بنبني المنتج الصحيح؟|
|مراجعة المواصفات والتصميم|التأكد من تحقيق احتياجات المستخدم|
|Reviews وInspections|Acceptance Testing وغيرها|
|هل التنفيذ مطابق للتصميم؟|هل المنتج بيحل المشكلة المطلوبة؟|

مثال:
العميل طلب نظام يحجز موعدًا في أقل من 3 خطوات.
- Verification: هل المطور نفذ الـ3 خطوات طبقًا للمواصفات؟
- Validation: هل الخطوات دي فعلًا مناسبة للمستخدم وبتحل مشكلة الحجز؟


## **مميزات وعيوب V-Model**
![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.15.31 AM.png]]

## **فين بنستخدم V-Model في الواقع؟**

مناسب جدًا في المشاريع اللي فيها متطلبات واضحة، ودرجة عالية من الاعتمادية، وتكلفة الخطأ فيها كبيرة.

![[Studying_DevOps/Software Engineering/ITI Cource/attachments/Screenshot 2026-11-26 at 1.16.40 AM.png]]


## **مقارنة Spiral Model مع V-Model**

دي مقارنة مهمة جدًا في دراستك:

|المقارنة|Spiral|V-Model|
|---|---|---|
|الفكرة الأساسية|Risk Management|Verification & Validation|
|طريقة التطوير|Iterative|مراحل مترابطة|
|إدارة المخاطر|محور النموذج|ليست محور النموذج|
|الاختبارات|ضمن كل دورة|مخطط لها ومقابلة لمراحل التصميم|
|التغييرات|مرن نسبيًا|أقل مرونة|
|الأنسب|مشاريع كبيرة عالية المخاطر|مشاريع ذات متطلبات واضحة وحساسة|

ملاحظة مهمة: الـV-Model مش معناه إن الاختبار بيبدأ بعد انتهاء التطوير؛ بالعكس، تخطيط الاختبار بيبدأ أثناء تحليل وتصميم النظام.


## **علاقته بالـ Requirements Engineering**

هنا عايزك تربط اللي بتدرسه ببعضه.
الـRequirements Engineering بيديك الأدوات اللازمة لتحديد المتطلبات وإدارتها.
والـV-Model بيديك إطارًا لربط المتطلبات بمراحل التصميم والتنفيذ والاختبار.

من أهم المفاهيم المرتبطة بيه:
**Requirements Traceability Matrix (RTM)**
دي وثيقة بتربط كل Requirement بالتصميم المرتبط بيه والاختبارات اللي بتتحقق منه.

مثال:

|Requirement ID|Requirement|Test Case|
|---|---|---|
|REQ-001|User Login|TC-001|
|REQ-002|Transfer Money|TC-002|
|REQ-003|Role-Based Access|TC-003|

لو عندك 200 Requirement، تقدر تعرف كل متطلب اتنفذ واتختبر إزاي، وهل فيه متطلبات مفيش اختبار بيغطيها.
وده مهم جدًا في الأنظمة الكبيرة.


## **مصادر تكمّل بيها**

- ISO/IEC/IEEE 15288: معيار مهم لدورة حياة الأنظمة.
- ISO/IEC/IEEE 12207: معيار دورة حياة البرمجيات.
- NASA Systems Engineering Handbook: [دليل NASA المجاني لهندسة الأنظمة](https://www.nasa.gov/reference/systems-engineering-handbook/?utm_source=chatgpt.com).
    

**نصيحتي ليك:** متحفظش شكل حرف V وخلاص. حاول تفهم العلاقة بين Requirements وDesign وTesting وTraceability.

لما تستوعب العلاقة دي، هتبدأ تفهم إزاي المؤسسات الكبيرة بتبني أنظمة معقدة وبتضمن إنها تحقق المطلوب، وده جوهر الـSystems Engineering.