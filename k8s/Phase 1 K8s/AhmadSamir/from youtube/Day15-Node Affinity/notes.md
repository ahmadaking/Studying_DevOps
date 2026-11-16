![[Screenshot 2026-11-13 at 9.06.00 PM.png]]
# 1. Taints and Tolerations limitations that led to Affinity

سؤالك مهم؛ لأن فهم العلاقة بين Taints & Tolerations و Node Affinity هو اللي هيخليك تفهم ليه Kubernetes عنده أكتر من آلية للتحكم في الـ Scheduling.

خلينا نفهم الأول: إيه اللي Taints & Tolerations مش قادرين يعملوه، وليه بنحتاج Affinity؟

## 1. حدود Taints & Tolerations

الـ Taints & Tolerations ممتازة في منع Pods معينة من الدخول إلى Nodes معينة، لكن عندها 3 قيود أساسية:

### القيد الأول: لا تضمن مكان تشغيل الـ Pod

افترض إن عندك Node مخصصة للـ GPU:

```
kubectl taint nodes worker-1 gpu=true:NoSchedule
```

وعندك Pod عندها:

```
tolerations:
  - key: gpu
    operator: Equal
    value: "true"
    effect: NoSchedule
```

الـ Pod كده مسموح لها تشتغل على `worker-1`، لكن Kubernetes مش ملزم يختارها.

ممكن يشغلها على `worker-2` أو أي Node تانية مناسبة.

المشكلة: Toleration بتسمح بالتواجد، لكنها لا تختار المكان.

### القيد الثاني: لا تستطيع التعبير عن شروط اختيار معقدة

افترض إنك عايز Pod تشتغل على Node تحقق الشروط التالية:

- تكون من نوع SSD.
    
- يكون عندها CPU architecture من نوع AMD64.
    
- تكون موجودة في Availability Zone معينة.
    
- تكون مخصصة لتطبيقات Production.
    

الـ Taints & Tolerations مش مصممة للتعبير عن النوع ده من شروط الاختيار المركبة.

### القيد الثالث: لا توفر تفضيلات وأولويات للاختيار

افترض إنك عندك Node A وNode B:

- الأفضل تشغيل الـ Pod على A.
    
- لو A مش متاحة، شغّلها على B.
    

الـ Taints & Tolerations مش بتوفر مفهوم Preference أو Prioritization بالشكل ده.

## 2. هنا ظهر دور Node Affinity

الـ Node Affinity بتديك تحكم أكثر تطورًا في اختيار الـ Nodes اللي الـ Pod تشتغل عليها.

عندك نوعان أساسيان:

|النوع|الوظيفة|
|---|---|
|`requiredDuringSchedulingIgnoredDuringExecution`|شرط إلزامي؛ لازم يتحقق عشان الـ Pod تتجدول.|
|`preferredDuringSchedulingIgnoredDuringExecution`|تفضيل؛ الـ Scheduler يحاول يحققه، لكن ممكن يختار Node أخرى.|

### مثال 1: Required

عايز الـ Pod تشتغل فقط على Nodes عليها:

```
gpu: "true"
```

استخدم:

```
apiVersion: v1
kind: Pod
metadata:
  name: nginx
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
          - matchExpressions:
              - key: gpu
                operator: In
                values:
                  - "true"

  containers:
    - name: nginx
      image: nginx
```

هنا أنت بتقول للـ Scheduler:

> لازم تختار Node عليها Label اسمها gpu وقيمتها true، وإلا متشغلش الـ Pod.

### مثال 2: Preferred

عايز الـ Pod تفضل Nodes الموجودة في Zone A، لكن لو مش متاحة ممكن تشتغل في Zone B.

```
affinity:
  nodeAffinity:
    preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 100
        preference:
          matchExpressions:
            - key: topology.kubernetes.io/zone
              operator: In
              values:
                - zone-a
```

هنا الـ Scheduler بيدي أولوية للـ Nodes الموجودة في `zone-a`، لكنه مش ملزم بيها.

## 3. مقارنة الأدوات الثلاثة

Taints

Repel

بتمنع Pods غير المناسبة من الدخول إلى Node.

Tolerations

Permit

بتسمح للـ Pod بالتواجد على Node عليها Taint مطابق.

Node Affinity

Attract / Select

بتحدد الـ Nodes التي تناسب الـ Pod، سواء بشرط إلزامي أو تفضيل.

|المقارنة|Taints & Tolerations|Node Affinity|
|---|---|---|
|منع Pod من Node|نعم|لا، ليس هذا دورها|
|السماح بتجاوز Taint|نعم|لا|
|اختيار Node بناءً على Labels|لا|نعم|
|شروط متعددة ومعقدة|محدود|نعم|
|تفضيل Node على أخرى|لا|نعم|
|إجبار Pod على مجموعة Nodes|لا|نعم، باستخدام Required|

## 4. هل يمكن استخدام الاثنين معًا؟

نعم، وده من أهم الاستخدامات العملية.

تخيّل عندك Infrastructure فيها Nodes مخصصة لتطبيقات Machine Learning.

عايز تحقق شرطين:

1. الـ Pod تشتغل فقط على Nodes عليها `gpu=true`.
    
2. الـ Pod تكون مسموح لها بتجاوز الـ Taint الموجود على هذه الـ Nodes.
    

هتستخدم:

- Node Affinity لاختيار الـ Nodes.
    
- Toleration للسماح بالتواجد عليها.
    

وده بيحقق فصل واضح بين مسؤولية اختيار المكان ومسؤولية السماح بالتواجد فيه.

## 5. الخلاصة اللي محتاج تثبتها

السبب الأساسي لوجود Node Affinity مش إن Taints & Tolerations اتلغت أو إنها غير كافية تمامًا، لكن لأن كل أداة بتحل مشكلة مختلفة:

- Taints & Tolerations: مين مسموح له يدخل؟
    
- Node Affinity: أنهي Nodes مناسبة للـ Pod؟
    
- Preferred Affinity: أنهي Nodes أفضل من غيرها؟
    

ومعلومة مهمة للـ CKA: كلمة `IgnoredDuringExecution` معناها إن لو الـ Label اتغيرت بعد ما الـ Pod اشتغلت، الـ Node Affinity دي مش هتطرد الـ Pod تلقائيًا من الـ Node.


---
---
---


# 2.  Kubernetes Scheduling (Node Affinity per Scheduling Profile - Inter-Pod Affinity & Anti-Affinity)

النص ده بيتكلم عن موضوعين متقدمين في Kubernetes Scheduling:

1. Node Affinity per Scheduling Profile: إزاي تخلي Scheduler Profile معين يفرض شروط إضافية على الـ Nodes اللي يقدر يشغّل عليها Pods.
    
2. Inter-Pod Affinity & Anti-Affinity: إزاي تتحكم في مكان تشغيل Pod بناءً على أماكن وجود Pods أخرى، بدلًا من الاعتماد على Labels الخاصة بالـ Nodes.
    

خلينا نفهم كل موضوع بمثال عملي.

## أولًا: Node Affinity per Scheduling Profile

### 1. يعني إيه Scheduling Profile؟

في Kubernetes، الـ Scheduler هو المسؤول عن اختيار الـ Node المناسبة لتشغيل كل Pod.

ممكن يكون عندك أكثر من Scheduler Profile، وكل Profile له إعدادات وقواعد مختلفة لاختيار الـ Nodes.

تخيّل عندك Infrastructure فيها:

- Nodes مخصصة لتطبيقات عادية.
    
- Nodes مخصصة لتطبيقات Machine Learning.
    
- Nodes مخصصة لتطبيقات High Performance.
    

ممكن تعمل أكثر من Scheduling Profile بحيث كل Profile يكون له قواعد جدولة مختلفة.

### 2. نفهم المثال الموجود في الوثائق

```
apiVersion: kubescheduler.config.k8s.io/v1
kind: KubeSchedulerConfiguration

profiles:
  - schedulerName: default-scheduler

  - schedulerName: foo-scheduler
    pluginConfig:
      - name: NodeAffinity
        args:
          addedAffinity:
            requiredDuringSchedulingIgnoredDuringExecution:
              nodeSelectorTerms:
              - matchExpressions:
                - key: scheduler-profile
                  operator: In
                  values:
                  - foo
```

الجزء المهم هنا:

```
schedulerName: foo-scheduler
```

ده اسم الـ Scheduling Profile.

والجزء ده:

```
addedAffinity:
  requiredDuringSchedulingIgnoredDuringExecution:
```

معناه إن الـ Scheduler Profile ده هيفرض شرط Node Affinity إضافي على كل Pod تستخدمه.

والشرط هو:

```
key: scheduler-profile
operator: In
values:
  - foo
```

يعني الـ Node لازم يكون عليها Label بالشكل ده:

```
scheduler-profile=foo
```

### 3. إزاي الـ Pod تستخدم الـ Profile ده؟

مثال Pod:

```
apiVersion: v1
kind: Pod
metadata:
  name: nginx
spec:
  schedulerName: foo-scheduler
  containers:
    - name: nginx
      image: nginx
```

لاحظ:

```
schedulerName: foo-scheduler
```

الـ Pod بتطلب من Kubernetes استخدام `foo-scheduler`.

بالتالي الـ Scheduler هيفرض عليها شرطين:

1. الـ `addedAffinity` الموجودة في إعدادات الـ Scheduler.
    
2. الـ Node Affinity الموجودة داخل الـ Pod نفسها، لو موجودة.
    

يعني لازم الشرطين يتحققوا مع بعض.

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/from youtube/Day15-Node Affinity/Screenshot 2026-11-13 at 8.33.55 PM.png]]
### 4. نقطة مهمة في النص

الوثائق بتقول:

> Since the addedAffinity is not visible to end users, its behavior might be unexpected to them.

يعني إيه؟

المطور اللي كتب الـ Pod ممكن يشوف:

```
schedulerName: foo-scheduler
```

ومش هيشوف شرط `scheduler-profile=foo` داخل ملف الـ Pod.

لأن الشرط موجود في إعدادات الـ Scheduler نفسه، مش في الـ Pod.

فلو الـ Pod فضلت Pending، ممكن المطور يستغرب السبب.

عشان كده لازم تستخدم Labels واضحة ومرتبطة باسم الـ Profile.

ملحوظة: الـ Scheduling Profiles دي إعدادات على مستوى الـ kube-scheduler، وليست مجرد إعدادات تقدر تضيفها داخل Pod YAML. لازم تكون مهيأة في إعدادات الـ Scheduler نفسه.

---

## ثانيًا: Inter-Pod Affinity and Anti-Affinity

ده موضوع مختلف تمامًا، ومهم جدًا تفهم الفرق بينه وبين Node Affinity.

### 1. الفرق الأساسي

في Node Affinity، بنختار الـ Node بناءً على Labels موجودة على الـ Node نفسها.

أما Inter-Pod Affinity، فبنختار الـ Node بناءً على Labels موجودة على Pods أخرى شغالة عليها.

مثال:

عندك تطبيق مكوّن من خدمتين:

- Frontend
    
- Backend
    

وعايز الـ Frontend تشتغل في نفس الـ Zone اللي فيها الـ Backend؛ لأن التواصل بينهم كثيف.

هنا مش بتسأل:

> هل الـ Node عليها Label معينة؟

لكن بتسأل:

> هل الـ Node دي موجود عليها Backend Pod بالفعل؟

وده هو مفهوم Inter-Pod Affinity.

### 2. أنواع Inter-Pod Affinity

عندك نوعين:

|النوع|معناه|
|---|---|
|`podAffinity`|أريد تشغيل الـ Pod بالقرب من Pods أخرى تطابق شروطًا معينة.|
|`podAntiAffinity`|أريد تشغيل الـ Pod بعيدًا عن Pods أخرى تطابق شروطًا معينة.|

### A. Pod Affinity — التجميع مع Pods أخرى

تخيّل عندك Backend Pods، وعايز Frontend Pod تكون في نفس الـ Zone الموجودة فيها Backend.

مثال:

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/from youtube/Day15-Node Affinity/Pasted image 20261113203638.png]]

الـ Frontend ممكن تستخدم:

```
affinity:
  podAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            app: backend
        topologyKey: topology.kubernetes.io/zone
```

نفهم الأجزاء:

- `podAffinity`: عايز الـ Pod تتجمع مع Pods أخرى.
    
- `labelSelector`: دور على Pods عليها `app=backend`.
    
- `topologyKey`: حدد نطاق التجميع باستخدام الـ Zone.
    

بالتالي الـ Scheduler يبحث عن Nodes في Zone تحتوي بالفعل على Backend Pod مطابقة.

### B. Pod Anti-Affinity — الفصل عن Pods أخرى

تخيّل عندك 3 نسخ من تطبيق Nginx.

مش عايز الثلاث نسخ يشتغلوا على نفس الـ Node؛ لأن لو الـ Node وقعت هتخسر كل النسخ.

[The Power of Spreading: Kubernetes Pod Anti-Affinity Sample Use Cases and Demo](https://images.openai.com/static-rsc-4/E-k7ylyhKnhm-CL3KPO0m46gK012BAGBY74R0fSepgjDLIfz6Qo9cOyAvs0YharFF90ElmB11OeciGhQ2JBy2XOaphx2ZSwm_YQpTMwm1Z7Ap1uweELIqCYTJhEXsUJNSFsmqGvhfS_esQZB4sugsR4ecCTBOW7C-YqiulsMkho?purpose=inline)

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/from youtube/Day15-Node Affinity/Pasted image 20261113203740.png]]

ممكن تستخدم:

```
affinity:
  podAntiAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            app: nginx
        topologyKey: kubernetes.io/hostname
```

معناه:

> لا تشغّل الـ Pod على Node موجود عليها Pod أخرى تحمل Label `app=nginx`.

هنا `topologyKey` هي:

```
kubernetes.io/hostname
```

يعني نطاق الفصل هو الـ Node نفسها.

النتيجة: Kubernetes يحاول توزيع نسخ Nginx بحيث لا تجتمع نسختان على نفس الـ Node.

### 3. يعني إيه Topology Domain وTopology Key؟

دي من أهم النقاط في الجزء ده.

الـ Topology Domain هو النطاق أو المستوى الجغرافي/المنطقي اللي عايز تعمل داخله التجميع أو الفصل.

أمثلة:

|`topologyKey`|نطاق التأثير|
|---|---|
|`kubernetes.io/hostname`|نفس الـ Node أو Nodes مختلفة|
|`topology.kubernetes.io/zone`|نفس الـ Availability Zone أو Zones مختلفة|
|`topology.kubernetes.io/region`|نفس الـ Region أو Regions مختلفة|

مثلاً:

لو استخدمت:

```
topologyKey: kubernetes.io/hostname
```

فأنت بتقول: قارن أماكن الـ Pods على مستوى الـ Node.

لكن لو استخدمت:

```
topologyKey: topology.kubernetes.io/zone
```

فأنت بتقول: قارن أماكن الـ Pods على مستوى الـ Availability Zone.

مثال عملي:

عندك 3 Nodes:
![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/from youtube/Day15-Node Affinity/Screenshot 2026-11-13 at 8.38.19 PM.png]]

- مع `topologyKey: kubernetes.io/hostname`، الـ Pod ممكن تتجمع مع Backend على نفس الـ Node.
    
- مع `topologyKey: topology.kubernetes.io/zone`، الـ Pod ممكن تشتغل على أي Node داخل Zone A أو Zone B التي تحتوي على Backend مطابقة، حسب شروط الـ Affinity.
    

### 4. الفرق بين Required وPreferred في Pod Affinity

نفس الفكرة الموجودة في Node Affinity:

|النوع|السلوك|
|---|---|
|`requiredDuringSchedulingIgnoredDuringExecution`|شرط إلزامي. لو لم يتحقق، الـ Pod لن تتجدول.|
|`preferredDuringSchedulingIgnoredDuringExecution`|تفضيل. الـ Scheduler يحاول تحقيقه، لكن ممكن يختار مكانًا آخر.|

مثلاً:

- Required Pod Affinity: لازم أكون في نفس الـ Zone مع Backend.
    
- Preferred Pod Affinity: أفضل أكون في نفس الـ Zone مع Backend، لكن لو مش ممكن، شغّلني في مكان آخر.
    

## 5. ما هي قيود Inter-Pod Affinity؟

الوثائق بتوضح نقطتين مهمتين:

أولًا: الأداء Performance

Inter-Pod Affinity وAnti-Affinity تحتاج من الـ Scheduler يفحص علاقات بين Pods وNodes، وده ممكن يبطّأ عملية الجدولة في Clusters الكبيرة.

لذلك Kubernetes لا ينصح باستخدامها في Clusters أكبر من عدة مئات من الـ Nodes، إلا لو فيه سبب واضح وقياسات أداء تدعم استخدامها.

ثانيًا: Consistent Node Labels

لو استخدمت:

```
topologyKey: kubernetes.io/hostname
```

لازم الـ Nodes يكون عليها الـ Label ده بشكل متسق.

لو بعض الـ Nodes مفيهاش الـ Label، ممكن تحصل نتائج غير متوقعة في تطبيق قواعد Pod Anti-Affinity.

----

### 6. ملاحظة الـ DaemonSet في الوثائق

الـ DaemonSet مختلف شوية عن باقي الـ Workloads.

الـ DaemonSet Controller هو المسؤول عن إنشاء Pods على الـ Nodes المستهدفة.

الـ Controller ده لا يدعم Scheduling Profiles، وبالتالي الـ Pods الخاصة به تستخدم الـ Default Scheduler.

لكن يظل الـ Scheduler يحترم قواعد `nodeAffinity` الموجودة في إعدادات الـ DaemonSet.

يعني لا تفترض إن مجرد كتابة:

```
schedulerName: foo-scheduler
```

داخل إعدادات DaemonSet سيجعلها تستخدم Profile مخصصًا؛ الـ DaemonSet Controller لا يدعم هذه الآلية.

---

## 7. الخريطة النهائية للمفاهيم

دي أهم مقارنة محتاج تكون فاهمها قبل CKA:

|الأداة|بتعتمد على إيه؟|بتستخدمها إمتى؟|
|---|---|---|
|Node Selector|Labels على Nodes|اختيار Nodes بشرط بسيط|
|Node Affinity|Labels على Nodes|اختيار Nodes بشروط إلزامية أو تفضيلية|
|Taints|خصائص على Nodes|منع Pods غير المناسبة من الدخول|
|Tolerations|إعدادات داخل Pod|السماح بتجاوز Taints|
|Pod Affinity|Labels على Pods أخرى|تجميع Pods مع بعضها|
|Pod Anti-Affinity|Labels على Pods أخرى|فصل Pods عن بعضها|

أهم فرق لازم يثبت عندك:

- Node Affinity تسأل: هل الـ Node تحمل الـ Labels المناسبة؟
    
- Pod Affinity تسأل: هل توجد Pods أخرى تحمل الـ Labels المناسبة في نطاق الـ Topology المطلوب؟
    
- Pod Anti-Affinity تسأل: هل توجد Pods أخرى لا أريد أن أكون معها في نفس نطاق الـ Topology؟
    

## اختبر فهمك

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/from youtube/Day15-Node Affinity/Screenshot 2026-11-13 at 8.54.47 PM.png]]


أنصحك تركز في اللاب القادم على `podAntiAffinity`؛ لأنه من أكثر المفاهيم اللي بتوضح الفرق بين اختيار الـ Node بناءً على خصائصها، واختيارها بناءً على الـ Pods الموجودة عليها بالفعل.

---
---
---

# 3.طريقة عمل Kubernetes Scheduler مع Pod Affinity وPod Anti-Affinity.

الجزء ده بيشرح نقطة دقيقة جدًا في طريقة عمل Kubernetes Scheduler مع Pod Affinity وPod Anti-Affinity.

أهم فكرة فيه: الـ Scheduler لما يقرر يشغّل Pod جديدة، بيهتم بالقواعد الإلزامية والتفضيلية الخاصة بالـ Pod الجديدة، لكنه لا يأخذ القواعد التفضيلية للـ Pods الموجودة بالفعل في الاعتبار.

خلينا نفهمها بمثال.

## 1. Hard Constraints — شروط إلزامية (Filtering)

عندك مثلًا Pod جديدة اسمها `frontend`، وعندك Pods موجودة بالفعل اسمها `backend`.

إنت عايز الـ Frontend تشتغل في نفس الـ Zone اللي فيها Backend.

تكتب:

```
affinity:
  podAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            app: backend
        topologyKey: topology.kubernetes.io/zone
```

كلمة `required` معناها إن ده شرط إجباري.

الـ Scheduler هيعمل Filtering للـ Nodes:


![[Screenshot 2026-11-13 at 9.00.43 PM.png]]

الـ Scheduler مش هيختار Node B حتى لو مواردها أفضل.

Hard Constraint = إما تحقق الشرط أو لا يتم Scheduling.

ونفس الفكرة تنطبق على `podAntiAffinity.required`: لو الـ Node تخالف شرط الفصل عن Pod موجودة، يتم استبعادها.

---
## 2. Soft Constraints — شروط تفضيلية (Scoring)

هنا الوضع مختلف.

بدل ما تقول للـ Scheduler:

> لازم تشغّلني في نفس الـ Zone مع Backend.

بتقوله:

> يفضّل تشغّلني في نفس الـ Zone مع Backend، لكن لو مش متاح اختار مكان تاني.

مثال:

```
affinity:
  podAffinity:
    preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 100
        podAffinityTerm:
          labelSelector:
            matchLabels:
              app: backend
          topologyKey: topology.kubernetes.io/zone
```

الـ Scheduler هنا مش هيستبعد Node لمجرد إنها لا تحقق الشرط.

بدلًا من ذلك، هيحسب Scores للـ Nodes، ويعطي أولوية للـ Nodes اللي تحقق التفضيل.


![[Screenshot 2026-11-13 at 9.02.10 PM.png]]


الأرقام للتوضيح فقط وليست نتائج فعلية من Kubernetes.

الـ Scheduler يفضّل Node A، لكن ممكن يختار Node B لو ظروف الجدولة الأخرى أدت لذلك.

ونفس الفكرة تنطبق على `podAntiAffinity.preferred`: يفضّل Nodes التي لا توجد عليها Pods مطابقة.

## 3. أهم نقطة: Ignored Fields

دي غالبًا أصعب نقطة في النص.

الوثائق بتقول إن الـ Scheduler لا يأخذ في الاعتبار الـ Preferred Affinity وPreferred Anti-Affinity الخاصة بالـ Pods الموجودة بالفعل عند جدولة Pod جديدة.

خلينا نفهمها بسيناريو.

عندك Pod موجودة اسمها `backend`، وفي مواصفاتها:

```
affinity:
  podAffinity:
    preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 100
        podAffinityTerm:
          labelSelector:
            matchLabels:
              app: frontend
          topologyKey: topology.kubernetes.io/zone
```

معنى الكلام ده:

> أنا، الـ Backend، أفضل أكون في نفس الـ Zone مع Frontend.

دلوقتي هتنشئ Pod جديدة اسمها `frontend`.

هل الـ Scheduler هيقرأ التفضيل الموجود داخل الـ Backend ويقول: خليني أضع الـ Frontend في نفس الـ Zone عشان الـ Backend تفضل ده؟

لا.

الـ Scheduler في قرار جدولة الـ Frontend الجديدة بيقيّم قواعد الـ Affinity/Anti-Affinity الموجودة في الـ Frontend نفسها، وليس التفضيلات الموجودة في الـ Backend.

بمعنى آخر:

- الـ Pod الجديدة تقول: أنا أفضل أكون جنب Backend → يؤخذ في الاعتبار.
    
- الـ Pod الموجودة تقول: أنا أفضل أكون جنب Frontend → لا يؤخذ في الاعتبار عند جدولة Frontend الجديدة.
    

لكن خد بالك: الـ Required rules الخاصة بالـ Pods الموجودة ممكن تؤثر على جدولة الـ Pods الجديدة، خصوصًا قواعد الـ Pod Anti-Affinity الإلزامية.

## 4. جدول يلخص الموضوع

|القاعدة|هل تؤثر في جدولة Pod جديدة؟|
|---|---|
|New Pod: Required Pod Affinity|نعم، شرط إلزامي|
|New Pod: Required Pod Anti-Affinity|نعم، شرط إلزامي|
|New Pod: Preferred Pod Affinity|نعم، في Scoring|
|New Pod: Preferred Pod Anti-Affinity|نعم، في Scoring|
|Existing Pod: Preferred Pod Affinity|لا|
|Existing Pod: Preferred Pod Anti-Affinity|لا|
|Existing Pod: Required Pod Anti-Affinity|نعم، قد تمنع الجدولة|

## 5. اختبر فهمك

عندك Pod موجودة اسمها `backend`، وعندها:

```
podAntiAffinity:
  preferredDuringSchedulingIgnoredDuringExecution:
    - weight: 100
      podAffinityTerm:
        labelSelector:
          matchLabels:
            app: frontend
        topologyKey: kubernetes.io/hostname
```

![[Screenshot 2026-11-13 at 9.06.33 PM.png]]

>[!Question]
>يعنى هيتجاهل الpreffered ولن يتجاهل الrequired for existing pods?

بالضبط، لكن خلّي بالك من نقطة مهمة:

لما الـ Scheduler بيحاول يحدد Node للـ New Pod:

|قواعد الـ Existing Pods|هل تؤثر على الـ New Pod؟|
|---|---|
|`preferredDuringScheduling...` في `podAffinity`|لا، يتم تجاهلها|
|`preferredDuringScheduling...` في `podAntiAffinity`|لا، يتم تجاهلها|
|`requiredDuringScheduling...` في `podAntiAffinity`|نعم، تُطبّق كـ Hard Constraint|
|`requiredDuringScheduling...` في `podAffinity`|لا تفترض أنها تُطبّق تلقائيًا كقيد عكسي؛ القاعدة الأساسية هي تقييم قواعد الـ Pod الجديد، مع مراعاة قيود الـ required anti-affinity الموجودة|

مثال:

عندك Pod موجود عليه:

```
podAntiAffinity:
  preferredDuringSchedulingIgnoredDuringExecution:
  - weight: 100
    podAffinityTerm:
      labelSelector:
        matchLabels:
          app: frontend
      topologyKey: kubernetes.io/hostname
```

ده معناه إن الـ Pod الموجود يفضّل عدم وجود `frontend` على نفس الـ Node.

لكن لما تيجي تعمل Scheduling لـ Pod جديد اسمه `frontend`، الـ Scheduler مش هياخد الـ preferred rule بتاعة الـ Pod القديم في الاعتبار.

أما لو القاعدة عند الـ Pod القديم `required` في `podAntiAffinity`، فهي قيد إلزامي يمنع وضع الـ Pod الجديد في نفس الـ topology domain إذا كان مطابقًا للـ selector.

الخلاصة: Existing Pods' `preferred` rules تُتجاهل، بينما `required` في `podAntiAffinity` يمكن أن تمنع جدولة الـ New Pod.


---
---
---

# Namespace

الـ Namespace في Kubernetes هو طريقة لتقسيم الـ Cluster إلى مساحات عمل منطقية (Logical Isolation)، بحيث تقدر تنظم الموارد وتفصلها عن بعضها دون الحاجة إلى إنشاء Cluster منفصل لكل مشروع أو بيئة.

تخيله كأن عندك مبنى واحد، لكن مقسّم إلى شقق مستقلة. كل شقة فيها مواردها الخاصة، لكنها كلها داخل نفس المبنى.

## 1. مثال عملي

افترض إن عندك Cluster عليه تطبيق Odoo، وعايز تشغّل بيئتين:

- Production
    
- Staging
    

بدل ما تخلط كل الـ Pods والـ Services مع بعضها، تعمل Namespace لكل بيئة:

![[Screenshot 2026-11-14 at 10.07.28 PM.png]]

## 2. إيه الموارد اللي ممكن تكون داخل Namespace؟

معظم الموارد اليومية مثل:

- Pods
    
- Deployments
    
- Services
    
- ConfigMaps
    
- Secrets
    
- PersistentVolumeClaims
    
- Jobs وCronJobs
    

لكن فيه موارد على مستوى الـ Cluster بالكامل، لا تنتمي إلى Namespace معين، مثل:

- Nodes
    
- PersistentVolumes
    
- StorageClasses
    
- Namespaces نفسها
    
- ClusterRoles
    

## 3. التعامل مع Namespace من خلال kubectl

عرض كل الـ Namespaces:

```
kubectl get namespaces
```

اختصارها:

```
kubectl get ns
```

إنشاء Namespace:

```
kubectl create namespace production
```

تشغيل Pod داخل Namespace معين:

```
kubectl run nginx \
  --image=nginx \
  --namespace=production
```

أو في YAML:

```
apiVersion: v1
kind: Pod
metadata:
  name: nginx
  namespace: production
spec:
  containers:
    - name: nginx
      image: nginx
```

عرض Pods في Namespace معين:

```
kubectl get pods -n production
```

عرض Pods في كل الـ Namespaces:

```
kubectl get pods -A
```

## 4. هل الـ Namespaces تعزل الموارد عن بعضها تمامًا؟

لا، ودي نقطة مهمة جدًا.

الـ Namespace يوفر Logical Separation، لكنه ليس عزلًا أمنيًا كاملًا تلقائيًا.

مثلًا:

- Pod في `production` لا يظهر ضمن `kubectl get pods -n staging`.
    
- لكن الاتصال الشبكي بين Pods في الـ Namespaceين ممكن افتراضيًا.
    
- تقدر تستخدم `NetworkPolicy` للتحكم في الاتصال.
    
- تقدر تستخدم `RBAC` لتحديد من يستطيع الوصول إلى موارد كل Namespace.
    
- تقدر تستخدم `ResourceQuota` لتحديد استهلاك الموارد لكل Namespace.
    

## 5. علاقته بالـ Pod Affinity اللي كنا بندرسها

لما تكتب:

```
podAffinity:
  requiredDuringSchedulingIgnoredDuringExecution:
  - labelSelector:
      matchLabels:
        security: S1
    topologyKey: topology.kubernetes.io/zone
```

فالـ Kubernetes يبحث افتراضيًا عن Pods تحمل `security=S1` داخل نفس Namespace.

لكن لو كتبت:

```
namespaces:
  - production
```

هيبحث داخل Namespace اسمه `production` بدلًا من الـ Namespace الخاص بالـ Pod الجديد.

خلاصة مهمة للـ CKA:

|المفهوم|وظيفته|
|---|---|
|Cluster|مجموعة موارد Kubernetes|
|Node|ماكينة تشغّل الـ Pods|
|Namespace|تقسيم منطقي للموارد داخل Cluster|
|Pod|أصغر وحدة تشغيلية في Kubernetes|
|Label|وسيلة لتصنيف الموارد واختيارها|

نصيحتي: اتعلم الـ Namespace مع `RBAC` و`ResourceQuota` و`NetworkPolicy`؛ لأن الأربعة مع بعض بيوضحوا إزاي تعمل فصل حقيقي بين بيئات Production وStaging داخل نفس الـ Cluster.