Tags: `#kubernetes` `#storage` `#annotations` `#devop`

```
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get storageclasses.storage.k8s.io standard -o yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  annotations:
    kubectl.kubernetes.io/last-applied-configuration: |
      {
      "apiVersion":"storage.k8s.io/v1",
      "kind":"StorageClass",
      "metadata":{"annotations":{"storageclass.kubernetes.io/is-default-class":"true"},
                  "labels":{"addonmanager.kubernetes.io/mode":"EnsureExists"},
                  "name":"standard"},
      "provisioner":"k8s.io/minikube-hostpath"
      }
    storageclass.kubernetes.io/is-default-class: "true"
  creationTimestamp: "2026-09-14T14:08:44Z"
  labels:
    addonmanager.kubernetes.io/mode: EnsureExists
  name: standard
  resourceVersion: "336"
  uid: 115ee3fc-4ac6-40b8-9228-c717df1ce809
provisioner: k8s.io/minikube-hostpath
reclaimPolicy: Delete
volumeBindingMode: Immediate
```


فهمنى كل سطر 
واشرحلى ايه هيا الannotations
وايه استخداماتها ازاى وازاى اكتبها


هشرحلك الـ YAML ده سطر بسطر، وبعدها نفهم الـ Annotations: هي إيه، وإيه استخداماتها، وإزاي تكتبها بنفسك في Kubernetes.

# 1. شرح الـ StorageClass كاملة

أنت نفذت الأمر:

```
kubectl get storageclasses.storage.k8s.io standard -o yaml
```

معناه: اعرض الـ Resource من نوع `StorageClass`، اللي اسمها `standard`، بصيغة YAML.

والـ `storageclasses.storage.k8s.io` هو الاسم الكامل للـ Resource، والجزء `storage.k8s.io` هو الـ API Group الخاص بها.

## أولًا: تعريف الـ Resource

```
apiVersion: storage.k8s.io/v1
kind: StorageClass
```

- `apiVersion: storage.k8s.io/v1`: بيحدد الـ API Group والنسخة اللي Kubernetes بيستخدمها للتعامل مع الـ StorageClass.
    
- `kind: StorageClass`: بيحدد نوع الـ Resource.
    

## ثانيًا: الـ Metadata

```
metadata:
```

الـ `metadata` بتحتوي على بيانات تعريفية عن الـ Resource، زي الاسم والـ Labels والـ Annotations.

### 1. الـ Annotations

```
annotations:
  kubectl.kubernetes.io/last-applied-configuration: |
    {
      "apiVersion":"storage.k8s.io/v1",
      "kind":"StorageClass",
      "metadata":{"annotations":{"storageclass.kubernetes.io/is-default-class":"true"},
                  "labels":{"addonmanager.kubernetes.io/mode":"EnsureExists"},
                  "name":"standard"},
      "provisioner":"k8s.io/minikube-hostpath"
    }
  storageclass.kubernetes.io/is-default-class: "true"
```

عندك هنا اتنين Annotations، وكل واحدة ليها وظيفة مختلفة.

الأولى: `kubectl.kubernetes.io/last-applied-configuration`

دي بيستخدمها `kubectl apply` في أسلوب Client-side Apply. بتحتفظ بآخر Configuration تم تطبيقها، علشان `kubectl` يقدر يقارن التعديلات المطلوبة بالحالة الحالية للـ Resource.

الرمز `|` في YAML معناه إن القيمة اللي بعده نص متعدد الأسطر (Multiline String). في المثال بتاعك، النص ده عبارة عن JSON.

عادةً مش بتحتاج تكتب الـ Annotation دي بنفسك؛ `kubectl apply` بيديرها تلقائيًا في أسلوب Client-side Apply.

الثانية: `storageclass.kubernetes.io/is-default-class: "true"`

دي بتحدد إن الـ StorageClass دي هي الـ Default StorageClass.

يعني لو أنشأت PVC من غير ما تحدد `storageClassName`، Kubernetes ممكن يستخدم الـ StorageClass الافتراضية دي لتوفير التخزين ديناميكيًا.

لاحظ إن القيمة `"true"` مكتوبة كنص بين علامات تنصيص، لأن الـ Annotations بتخزن قيمًا نصية.

### 2. تاريخ الإنشاء

```
creationTimestamp: "2026-09-14T14:08:44Z"
```

ده وقت إنشاء الـ Resource بتوقيت UTC. Kubernetes بيضيفه تلقائيًا، ومش بتكتبه في ملف الـ Manifest عند الإنشاء.

### 3. الـ Labels

```
labels:
  addonmanager.kubernetes.io/mode: EnsureExists
```

دي Label مرتبطة بآلية إدارة الـ Add-ons في Minikube.

القيمة `EnsureExists` بتشير إلى إن الـ Add-on Manager المفروض يحافظ على وجود الـ Resource.

الفرق بين الـ Labels والـ Annotations:

|Labels|Annotations|
|---|---|
|لتصنيف الموارد وتنظيمها|لإضافة معلومات وصفية أو إعدادات إضافية|
|ممكن تستخدمها في Label Selectors|مش مخصصة للاستخدام في Label Selectors|
|مثال: `app: nginx`|مثال: `description: "Storage for lab"`|

### 4. اسم الـ Resource

```
name: standard
```

ده اسم الـ StorageClass. تقدر تشير إليها داخل الـ PVC باستخدام:

```
spec:
  storageClassName: standard
```

### 5. رقم إصدار الـ Resource

```
resourceVersion: "336"
```

ده رقم إصدار داخلي للحالة المحفوظة للـ Resource، بيستخدمه Kubernetes في تتبع التعديلات والتعامل مع التزامن.

مش رقم إصدار الـ StorageClass نفسها، ومش محتاج تكتبه في الـ Manifest.

### 6. الـ UID

```
uid: 115ee3fc-4ac6-40b8-9228-c717df1ce809
```

ده معرّف فريد للـ Resource داخل الـ Cluster.

حتى لو حذفت StorageClass وأنشأت واحدة جديدة بنفس الاسم، هيكون لها UID جديد.

# 2. شرح إعدادات الـ StorageClass

## `provisioner`

```
provisioner: k8s.io/minikube-hostpath
```

ده بيحدد الـ Provisioner المسؤول عن توفير التخزين.

في بيئتك، Minikube بيستخدم Provisioner مبني على `hostPath`، مناسب للتجارب المحلية.

الـ Provisioner بيتيح إنشاء التخزين المطلوب ديناميكيًا لما تتوفر PVC مناسبة، بدل ما تحتاج تنشئ كل PV يدويًا.

أمثلة على آليات التخزين في بيئات أخرى: AWS EBS، وAzure Disk، وأنظمة التخزين الشبكية المختلفة.

## `reclaimPolicy`

```
reclaimPolicy: Delete
```

بتحدد إيه اللي يحصل للتخزين المرتبط بالـ PV بعد ما الـ Claim تتحذف ويتحرر الـ Volume.

- `Delete`: يحاول الـ Provisioner حذف مورد التخزين الفعلي، حسب قدراته.
    
- `Retain`: يحتفظ بالتخزين، ويحتاج غالبًا إلى تدخل يدوي لإدارته أو إعادة استخدامه.
    

في بيئة Production، لازم تختار السياسة بناءً على أهمية البيانات وسياسة الاحتفاظ والنسخ الاحتياطي.

## `volumeBindingMode`

```
volumeBindingMode: Immediate
```

معناها إن Kubernetes يبدأ الـ Provisioning أو الـ Binding بمجرد إنشاء الـ PVC، من غير انتظار إنشاء Pod مستهلك لها.

فيه اختيار آخر:

```
volumeBindingMode: WaitForFirstConsumer
```

وده بيأخر عملية الـ Provisioning أو الـ Binding لحد ما يتم إنشاء Pod تستخدم الـ PVC، وده بيساعد في اختيار التخزين المناسب لمكان تشغيل الـ Pod، خصوصًا مع التخزين المرتبط بـ Nodes أو Availability Zones معينة.

# 3. إيه هي الـ Annotations بالتحديد؟

الـ Annotations هي Key-Value Pairs بتخزن بيانات وصفية إضافية عن Kubernetes Resources.

يعني عندك Resource، زي Pod أو PVC أو StorageClass، وعاوز تضيف لها معلومات تقدر أدواتك أو الـ Controllers تقرأها.

مثلًا:

```
metadata:
  annotations:
    description: "Storage for development"
    owner: "devops-team"
    ticket: "OPS-123"
```

هنا عندك 3 Annotations:

- `description`: وصف الـ Resource.
    
- `owner`: الفريق المسؤول عنها.
    
- `ticket`: رقم التذكرة المرتبطة بها.
    

المفاتيح دي مجرد أمثلة؛ Kubernetes مش هيغير سلوك التخزين بناءً عليها تلقائيًا. لازم أداة أو Controller تكون مبرمجة على قراءتها واستخدامها.

## إيه استخداماتها في الشغل الحقيقي؟

1. تخزين معلومات تشغيلية: مثل اسم الفريق المسؤول أو رابط التوثيق.
    
2. التكامل مع الأدوات: بعض Controllers وأدوات الـ Ingress والـ Service Mesh بتستخدم Annotations لتفعيل إعدادات معينة.
    
3. إدارة الـ Resources: أدوات الـ Automation ممكن تقرأ Annotations لتحدد طريقة تعاملها مع مورد معين.
    
4. إعدادات متخصصة: زي الـ Annotation اللي عندك لتحديد الـ Default StorageClass.
    

مش كل Annotation بتغير سلوك Kubernetes؛ تأثيرها بيتحدد حسب المفتاح والجهة اللي بتقرأه.

# 4. إزاي تكتب Annotations بنفسك؟

## الطريقة الأولى: داخل ملف YAML

ده مثال على StorageClass تجريبية:

```
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: manual-demo
  annotations:
    description: "Storage class for a Kubernetes lab"
    owner: "devops-team"
provisioner: k8s.io/minikube-hostpath
reclaimPolicy: Delete
volumeBindingMode: Immediate
```

احفظه في ملف اسمه `manual-demo.yaml`.

وبعدين نفّذ:

```
kubectl apply -f manual-demo.yaml
```

وتأكد من الـ Annotations:

```
kubectl get storageclass manual-demo -o yaml
```

ملحوظة: المثال بيفترض إن الـ Provisioner متاح في بيئتك. لو هدفك تجربة الـ Annotations فقط، الأفضل تضيف Annotation إلى Resource موجودة بدل إنشاء StorageClass إضافية.

## الطريقة الثانية: باستخدام `kubectl annotate`

تقدر تضيف Annotation إلى StorageClass موجودة من غير تعديل ملف YAML:

```
kubectl annotate storageclass standard \
  purpose="Kubernetes storage lab"
```

اعرض النتيجة:

```
kubectl get storageclass standard -o yaml
```

لحذف الـ Annotation:

```
kubectl annotate storageclass standard purpose-
```

ولو عاوز تغير قيمة Annotation موجودة، استخدم `--overwrite`:

```
kubectl annotate storageclass standard \
  purpose="Production storage" --overwrite
```

دي أمثلة عملية تقدر تجربها على الـ StorageClass الحالية.

# 5. ملخص سريع للمراجعة في Obsidian

|الحقل|الوظيفة|
|---|---|
|`apiVersion`|تحديد مجموعة الـ API والنسخة|
|`kind`|تحديد نوع الـ Resource|
|`metadata.name`|اسم الـ Resource|
|`metadata.labels`|تصنيف الموارد واستخدام Selectors|
|`metadata.annotations`|بيانات وصفية إضافية|
|`creationTimestamp`|وقت إنشاء المورد|
|`resourceVersion`|إصدار الحالة المحفوظة|
|`uid`|معرّف فريد للمورد|
|`provisioner`|آلية توفير التخزين|
|`reclaimPolicy`|سياسة التعامل مع التخزين بعد تحريره|
|`volumeBindingMode`|توقيت الـ Binding أو الـ Provisioning|

أهم 3 نقاط تفتكرهم:

- الـ `Labels` للتصنيف والاختيار باستخدام Selectors.
    
- الـ `Annotations` للمعلومات الإضافية والتكامل مع الأدوات.
    
- الـ `StorageClass` بتحدد طريقة توفير التخزين، والـ PVC بتطلب التخزين اللي التطبيق محتاجه.