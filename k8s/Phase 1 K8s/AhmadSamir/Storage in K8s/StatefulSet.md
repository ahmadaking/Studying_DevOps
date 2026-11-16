بص، قبل ما نبدأ Lab الـ `StatefulSet`، خلينا نفهم المشكلة اللي Kubernetes بيحاول يحلها من خلاله، وليه مش كل التطبيقات ينفع نشغّلها باستخدام `Deployment` عادي.

## 1. يعني إيه StatefulSet؟

الـ StatefulSet هو Kubernetes workload controller بيستخدم لتشغيل وإدارة التطبيقات اللي محتاجة كل نسخة منها تحتفظ بهوية ثابتة وتخزين مرتبط بيها.

أمثلة على التطبيقات دي:

- قواعد البيانات زي MongoDB وPostgreSQL.
    
- الأنظمة الموزعة زي Kafka وZooKeeper.
    
- التطبيقات اللي كل Instance فيها ليها دور أو هوية معروفة داخل الـ Cluster.
    

الفكرة الأساسية: كل نسخة من التطبيق لها هوية مستقرة وتخزين خاص بيها، حتى لو الـ Pod نفسها اتوقفت واتعملت من جديد.

## 2. المشكلة مع Deployment

خلينا نفترض إن عندك تطبيق MongoDB محتاج تشغّل منه 3 نسخ.

لو استخدمت `Deployment`:

Deployment: mongodb

3 Replicas

Pod A

اسم متغير

Pod B

اسم متغير

Pod C

اسم متغير

الـ Deployment بيتعامل مع النسخ كـ Replicas متكافئة، ومش بيضمن إن نسخة معينة تفضل بنفس الاسم أو الهوية.

لو Pod وقعت، Kubernetes ممكن ينشئ بديلًا باسم مختلف. وده طبيعي جدًا في التطبيقات الـ Stateless، زي Web servers، لأن أي نسخة تقدر تخدم أي Request.

لكن تخيّل إن كل نسخة MongoDB عضو في Replica Set، وكل عضو له بياناته وإعداداته وهويته داخل المجموعة. هنا محتاجين طريقة أوضح للحفاظ على هوية كل نسخة.

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-17 at 11.08.24 PM.png]]

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-17 at 11.09.33 PM.png]]


![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-17 at 11.10.50 PM.png]]

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-17 at 11.13.05 PM.png]]

![[Screenshot 2026-10-17 at 11.13.58 PM.png]]

![[Screenshot 2026-10-17 at 11.14.12 PM.png]]


## 3. StatefulSet بيحل المشكلة إزاي؟

StatefulSet: mongodb

3 Replicas

mongodb-0

PVC: data-0

mongodb-1

PVC: data-1

mongodb-2

PVC: data-2

كل Pod لها اسم ثابت وPVC مستقلة مرتبطة بها، بشرط إعداد التخزين باستخدام الآلية المناسبة.

الـ StatefulSet بيوفر لنا ثلاث خصائص مهمة:

### أ. Stable Identity — هوية ثابتة

الـ Pods بتاخد أسماء متوقعة ومرتبطة بترتيبها:

- `mongodb-0`
    
- `mongodb-1`
    
- `mongodb-2`
    

لو `mongodb-1` اتمسحت، الـ StatefulSet يحاول إنشاء Pod بديلة بنفس الاسم `mongodb-1`، بدل ما يختار اسمًا عشوائيًا جديدًا.

ملحوظة: ثبات الاسم لا يعني إن الـ Pod القديمة نفسها رجعت؛ دي Pod جديدة بهوية Kubernetes نفسها.

### ب. Stable Storage — تخزين مرتبط بكل نسخة

هنا بنستخدم خاصية اسمها `volumeClaimTemplates`.

بدل ما كل الـ Pods تشترك في PVC واحدة، Kubernetes ينشئ PVC منفصلة لكل نسخة، وفقًا للقالب المحدد.

مثلًا:

|Pod|PVC المرتبطة بها|
|---|---|
|`mongodb-0`|`data-mongodb-0`|
|`mongodb-1`|`data-mongodb-1`|
|`mongodb-2`|`data-mongodb-2`|

لو `mongodb-1` اتمسحت واتعملت من جديد، Kubernetes يقدر يعيد ربطها بنفس الـ PVC، وبالتالي تستعيد الوصول لبياناتها القديمة إذا كان التخزين نفسه ما زال موجودًا وسليمًا.

وده مش معناه إن الـ StatefulSet بيعمل Backup؛ هو بيساعد في الحفاظ على ارتباط الـ Pod بالتخزين، أما الاحتفاظ الفعلي بالبيانات فيعتمد على الـ Volume والـ PVC وسياسات التخزين.

### ج. Ordered Deployment and Scaling — ترتيب الإنشاء والتوسّع

افتراضيًا، الـ StatefulSet ينشئ النسخ بالترتيب:

`mongodb-0` ← `mongodb-1` ← `mongodb-2`

وعند تقليل عدد النسخ، بيحذفها بترتيب عكسي افتراضيًا.

ده مفيد لبعض الأنظمة الموزعة اللي محتاجة ترتيبًا واضحًا أثناء بدء التشغيل أو الإيقاف. لكن يمكن تغيير سلوك الترتيب بإعدادات مثل `podManagementPolicy`.

## 4. مقارنة Deployment وStatefulSet

|الخاصية|Deployment|StatefulSet|
|---|---|---|
|أسماء الـ Pods|غير ثابتة|ثابتة ومتوقعة|
|هوية كل Replica|النسخ متكافئة غالبًا|لكل نسخة هوية مميزة|
|التخزين|يمكن استخدام PVC مشتركة أو منفصلة حسب التصميم|يدعم PVC مستقلة لكل Replica باستخدام `volumeClaimTemplates`|
|ترتيب إنشاء النسخ|لا يضمن ترتيبًا معينًا افتراضيًا|ترتيب افتراضي متسلسل|
|أمثلة|Web servers وAPI|قواعد البيانات والأنظمة الموزعة|

## 5. هل StatefulSet معناه إن التطبيق بقى High Availability؟

لا. ودي نقطة مهمة جدًا لمهندس DevOps.

لو شغّلت PostgreSQL في StatefulSet بثلاث Replicas، ده وحده مش معناه إن عندك قاعدة بيانات واحدة متاحة بثلاث نسخ متزامنة.

لازم التطبيق نفسه يدعم آلية replication وelection أو failover، مع إعدادات الشبكة والتخزين المناسبة. الـ StatefulSet بيدير دورة حياة الـ Pods وهويتها وتخزينها، لكنه مش بديلًا عن آليات التكرار والتعافي الخاصة بقاعدة البيانات.

كمان الـ StatefulSet غالبًا بيستخدم مع `Headless Service` لتوفير DNS ثابت لكل Pod، مثل `mongodb-0.mongodb-headless`، بشرط إعداد الـ Service والـ namespace بشكل صحيح.

## الخلاصة

احفظ العلاقة دي:

- `Deployment` مناسب لما تكون النسخ متكافئة، ومش محتاج هوية مستقرة لكل نسخة.
    
- `StatefulSet` مناسب لما كل نسخة تحتاج هوية ثابتة وتخزينًا مرتبطًا بها.
    
- `PersistentVolume` و`PersistentVolumeClaim` مسؤولان عن توفير التخزين وربطه.
    
- `Service` مسؤول عن الوصول الشبكي إلى التطبيق، و`Headless Service` ممكن يوفّر اكتشافًا مباشرًا لكل Pod.
    
- StatefulSet لا يضمن وحده سلامة البيانات أو Database Replication أو High Availability.
    

في اللاب القادم، هننشئ StatefulSet صغيرة ونراقب أسماء الـ Pods والـ PVCs، وبعدها نحذف Pod واحدة ونشوف بنفسنا إيه اللي بيحصل لهويتها وتخزينها.