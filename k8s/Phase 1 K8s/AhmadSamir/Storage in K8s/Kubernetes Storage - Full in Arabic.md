# شرح Kubernetes Storage من الصفر للاحتراف

هشرح لك الـ Storage في Kubernetes بطريقة مناسبة لشغل الـ DevOps والإنترفيو، مع أمثلة عملية وملفات YAML، ونربط المصطلحات ببعض بدل ما تحفظ كل مصطلح لوحده.

أهم فكرة لازم تبدأ بيها: الـ Container مش مكان مناسب لتخزين البيانات اللي لازم تفضل موجودة بعد ما الـ Pod يتوقف أو يتعمله replacement. عشان كده Kubernetes بيوفر آليات مختلفة لتخزين البيانات، من الملفات المؤقتة لحد الـ Persistent Storage المتصل بأقراص فعلية أو Cloud Storage.

## 1. خريطة أنواع الـ Storage في Kubernetes

### 1. Ephemeral Storage

تخزين مؤقت مرتبط بعمر الـ Pod أو الـ Container

- `emptyDir`
    
- Container writable layer
    
- `configMap` و`secret` كـ volumes للملفات والإعدادات
    

### 2. Persistent Storage

تخزين للبيانات اللي محتاجين نحافظ عليها

- `PersistentVolume (PV)`
    
- `PersistentVolumeClaim (PVC)`
    
- `StorageClass`
    
- Static وDynamic Provisioning
    

### 3. Storage Backends وDrivers

المكان الفعلي أو النظام اللي بيخزن البيانات

- Local disk
    
- Cloud block storage
    
- Network file systems مثل NFS
    
- CSI drivers
    

كمان فيه مفاهيم بتحدد إزاي التخزين يتستخدم: `volumeMounts` و`Access Modes` و`Reclaim Policy` و`Volume Snapshots`.

## 2. يعني إيه Volume أصلًا؟

الـ Volume هو وسيلة لإتاحة مساحة تخزين للـ Containers داخل الـ Pod.

تخيل عندك PostgreSQL Container بيخزن قاعدة البيانات في المسار:

`/var/lib/postgresql/data`

لو البيانات موجودة في الـ Container writable layer فقط، ممكن تفقدها لما الـ Container يتدمر ويتعمل واحد جديد. لكن لو المسار مربوط بـ Persistent Volume، البيانات ممكن تفضل موجودة حتى بعد استبدال الـ Pod، حسب نوع التخزين وإعداداته.

في Kubernetes، تعريف الـ Volume بيكون على مستوى الـ Pod، وبعدها بتحدد كل Container هيشوفه فين باستخدام `volumeMounts`.

مثال بسيط:

```
apiVersion: v1
kind: Pod
metadata:
  name: storage-demo
spec:
  containers:
    - name: app
      image: nginx
      volumeMounts:
        - name: app-data
          mountPath: /usr/share/nginx/html
  volumes:
    - name: app-data
      emptyDir: {}
```

هنا:

- `volumes`: تعريف الـ Volume واسمه ومصدر التخزين.
    
- `volumeMounts`: المكان اللي الـ Container هيشوف فيه التخزين.
    
- `emptyDir`: نوع تخزين مؤقت بيتم إنشاؤه للـ Pod.
    

خلي بالك: `mountPath` مش هو مكان التخزين الفعلي بالضرورة؛ هو المسار اللي بيظهر للـ Container.

## 3. أنواع الـ Volumes بالتفصيل

### 3.1 `emptyDir` — تخزين مؤقت

بيتم إنشاء Directory فاضي لما الـ Pod يتعمله creation، وتقدر الـ Containers الموجودة في نفس الـ Pod تشاركه.

أشهر الاستخدامات:
	- مشاركة ملفات بين Application وSidecar.
	- تخزين ملفات مؤقتة ونتائج معالجة.
	- Cache أو Scratch space.
    

مثال:

```
volumes:
  - name: temporary-data
    emptyDir: {}
```

ممكن تكتب بيانات في المسار اللي عملت له Mount، وتفضل موجودة حتى لو الـ Container عمل Restart، طالما الـ Pod نفسه لسه موجود. لكن لما الـ Pod يتدمر ويتعمل Pod جديد، الـ `emptyDir` القديم بيتحذف.

ممكن كمان تستخدم الذاكرة بدل القرص:

```
volumes:
  - name: memory-cache
    emptyDir:
      medium: Memory
      sizeLimit: 256Mi
```

في الحالة دي بيستخدم `tmpfs`، والبيانات بتستهلك ذاكرة الـ Node، مش مجرد مساحة Disk عادية.

### 3.2 `hostPath` — استخدام مسار من الـ Node

بيخلي الـ Pod يشوف ملف أو Directory موجود على الـ Worker Node نفسه.

```
volumes:
  - name: node-logs
    hostPath:
      path: /var/log
      type: Directory
```

لو الـ Container عمل Mount للـ Volume ده على `/host-logs`، هيقدر يشوف ملفات `/var/log` من الـ Node.

المخاطر:

- لو الـ Pod اتنقل لـ Node تانية، ممكن يلاقي مسار مختلف أو بيانات مختلفة.
    
- ممكن يدي الـ Container صلاحية وصول لملفات حساسة على الـ Host.
    
- البيانات مش محمية من فشل الـ Node.
    

عشان كده `hostPath` مفيد في بعض أدوات الـ Node monitoring والـ logging، لكنه مش الاختيار الطبيعي لتخزين بيانات PostgreSQL في Cluster إنتاجي متعدد الـ Nodes. توثيق Kubernetes نفسه بيحذر من الاعتماد عليه كحل تخزين عام.

### 3.3 `ConfigMap` Volume — ملفات الإعدادات

لو عندك إعدادات Application في ملفات، ممكن تحقنها داخل الـ Container باستخدام ConfigMap.

```
volumes:
  - name: app-config
    configMap:
      name: app-settings
```

وتعمل لها Mount:

```
volumeMounts:
  - name: app-config
    mountPath: /etc/app-config
    readOnly: true
```

الملفات الموجودة في الـ ConfigMap هتظهر داخل `/etc/app-config`.

استخدمه لإعدادات غير سرية، زي ملفات config أو إعدادات logging. مش لتخزين قاعدة بيانات أو بيانات المستخدمين.

### 3.4 `Secret` Volume — الملفات الحساسة

نفس الفكرة، لكن لبيانات حساسة نسبيًا، زي شهادات TLS أو ملفات credentials.

```
volumes:
  - name: tls-certs
    secret:
      secretName: app-tls
```

وتقدر تعرض الملفات داخل Container باستخدام `volumeMounts`.

ملحوظة أمنية: Kubernetes Secrets مش بالضرورة تكون مشفرة في etcd بشكل افتراضي؛ لازم تراجع إعدادات encryption at rest والصلاحيات، وماتعتبرش مجرد استخدام `Secret` ضمانًا كافيًا لحماية البيانات.

### 3.5 `projected` Volume

النوع ده بيسمح لك تجمع مصادر مختلفة داخل Volume واحد، زي:

- ConfigMap
    
- Secret
    
- Downward API
    
- ServiceAccount token
    

مفيد لما التطبيق محتاج يشوف الإعدادات والـ credentials والـ metadata في مكان واحد.

كل الأنواع السابقة واستخداماتها موضحة في [توثيق Kubernetes الرسمي للـ Volumes](https://kubernetes.io/docs/concepts/storage/volumes/?utm_source=chatgpt.com).

## 4. Persistent Storage: أهم جزء في الـ Production

خلينا نفترض إنك بتشغّل PostgreSQL أو Odoo على Kubernetes. قاعدة البيانات محتاجة بياناتها تفضل موجودة حتى لو الـ Pod اتدمر واتعمل واحد جديد.

هنا بيظهر عندنا 3 موارد أساسية:
![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-16 at 8.23.38 PM.png]]

الـ PV والـ PVC بيفصلوا بين تفاصيل توفير التخزين وبين احتياج التطبيق له.

### 4.1 يعني إيه PV؟

الـ PV مورد في Kubernetes بيمثل Storage Volume.

في حالة Static Provisioning، ممكن مسؤول النظام يعرّف PV بنفسه:

```
apiVersion: v1
kind: PersistentVolume
metadata:
  name: postgres-pv
spec:
  capacity:
    storage: 10Gi
  accessModes:
    - ReadWriteOnce
  persistentVolumeReclaimPolicy: Retain
  storageClassName: manual
  hostPath:
    path: /mnt/postgres-data
```

ده مثال تعليمي فقط، باستخدام `hostPath`. مش إعداد موصى به لقاعدة بيانات Production متعددة الـ Nodes.

لاحظ إن `10Gi` هنا سعة معلنة في تعريف الـ PV، ومش ضمان إن المساحة الفعلية متاحة أو إن Kubernetes عمل لها Provisioning.

### 4.2 يعني إيه PVC؟

الـ PVC هو طلب تخزين. التطبيق بيطلب مواصفات، وKubernetes بيحاول يلاقي Volume يناسبها.

```
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgres-pvc
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: manual
  resources:
    requests:
      storage: 10Gi
```

لو فيه PV متوافق مع الـ Claim، ممكن يحصل Binding بينهم. من أهم شروط التوافق السعة المطلوبة، والـ Access Modes، والـ StorageClass، وأي قيود أخرى تنطبق على المورد.

### 4.3 يعني إيه StorageClass؟

الـ StorageClass بتوصف فئة التخزين وطريقة توفيره. مثلًا، ممكن يكون عندك:

- تخزين SSD سريع لقواعد البيانات.
    
- تخزين أرخص للبيانات الأقل استخدامًا.
    
- تخزين شبكي مشترك يدعم الوصول من عدة Nodes.
    

مثال توضيحي:

```
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast-storage
provisioner: example.csi.storage.vendor
reclaimPolicy: Retain
allowVolumeExpansion: true
volumeBindingMode: WaitForFirstConsumer
```

`example.csi.storage.vendor` مجرد اسم افتراضي؛ لازم تستبدله باسم CSI driver حقيقي متثبت ومتوافق مع الـ Cluster.

الـ StorageClass مش هو القرص نفسه؛ هو وصف لكيفية توفير التخزين.

![](https://www.google.com/s2/favicons?domain=https://kubernetes.io&sz=32)

Kubernetes

## 5. Static vs Dynamic Provisioning

الفرق بينهم أساسي جدًا.

### Static Provisioning

1. مسؤول النظام يجهز التخزين ويعرّف PV.
    
2. الـ Application ينشئ PVC.
    
3. Kubernetes يربط الـ PVC بالـ PV المناسب.
    

مناسب لما التخزين مجهز مسبقًا وتحتاج تتحكم في موارده يدويًا.

### Dynamic Provisioning

1. مسؤول النظام يجهز StorageClass ويدعمها Provisioner.
    
2. الـ Application ينشئ PVC.
    
3. الـ Provisioner ينشئ Storage Volume تلقائيًا عند الحاجة.
    
4. يتوفر PV ويرتبط بالـ PVC، وفقًا لسياسة الـ StorageClass وطريقة الـ Binding.
    

شائع في الـ Cloud والـ Clusters اللي بتوفر التخزين عند الطلب.

مثال: على Cloud Provider، الـ CSI driver ممكن يطلب إنشاء Disk جديد، وبعدها Kubernetes يجهزه للاستخدام مع الـ Pod.

لكن لو مفيش StorageClass مناسبة أو مفيش Provisioner شغال، مجرد إنشاء PVC مش معناه إن Disk هيتعمل تلقائيًا.

![](https://www.google.com/s2/favicons?domain=https://kubernetes.io&sz=32)

Kubernetes

+1

## 6. CSI — إزاي Kubernetes يتعامل مع أنظمة التخزين المختلفة؟

`CSI` اختصار لـ Container Storage Interface.

تخيل إن Kubernetes محتاج يتعامل مع أنواع مختلفة من التخزين:

- AWS EBS
    
- Azure Disk
    
- Google Persistent Disk
    
- NFS أو أنظمة تخزين مؤسسية
    

بدل ما يكون Kubernetes محتاج كود خاص لكل Storage Provider، الـ CSI بيوفر Interface قياسي يسمح للـ Storage Driver بتنفيذ العمليات المطلوبة.


![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-16 at 8.25.05 PM.png]]

الـ CSI Driver ممكن يحتوي على مكونات بتتعامل مع الـ Control Plane ومكونات بتشتغل على الـ Nodes. مش كل Driver بيدعم كل العمليات؛ الدعم بيعتمد على الـ Driver والـ Storage Backend.

![](https://www.google.com/s2/favicons?domain=https://kubernetes.io&sz=32)

Kubernetes

+1

## 7. Access Modes — مين يقدر يستخدم الـ Volume وإزاي؟

الـ Access Modes بتحدد طريقة الوصول اللي بيعلن عنها الـ Volume، وبتساعد Kubernetes في اختيار PV مناسب للـ PVC.

|الاختصار|الاسم|المعنى|
|---|---|---|
|RWO|`ReadWriteOnce`|يمكن تركيبه للقراءة والكتابة من خلال Node واحدة في الوقت نفسه|
|ROX|`ReadOnlyMany`|يمكن تركيبه للقراءة فقط من عدة Nodes|
|RWX|`ReadWriteMany`|يمكن تركيبه للقراءة والكتابة من عدة Nodes|
|RWOP|`ReadWriteOncePod`|يتيح القراءة والكتابة من خلال Pod واحدة فقط|

نقطة مهمة جدًا: `ReadWriteOnce` مش معناه Pod واحدة بالضرورة؛ ممكن أكثر من Pod على نفس الـ Node يستخدموا الـ Volume، حسب باقي القيود. لو محتاج ضمان إن Pod واحدة فقط هي اللي تستخدم الـ Volume، بص على `ReadWriteOncePod` إذا كان مدعومًا.

كمان الـ Access Modes مش ضمانًا عامًا إن التخزين هيمنع كل أشكال الكتابة المخالفة؛ الـ Storage Backend والـ Driver هما اللي بيحددوا الإمكانيات الفعلية.

![](https://www.google.com/s2/favicons?domain=https://kubernetes.io&sz=32)

Kubernetes

### تختار أنهي نوع؟

- قاعدة بيانات على Disk خاص بـ Node واحدة: غالبًا `RWO` لو مدعوم.
    
- عدة Web Pods محتاجة ملفات مشتركة عبر Nodes: ممكن تحتاج `RWX` وتخزين شبكي يدعمه.
    
- محتاج Volume مقصور على Pod واحدة: افحص `RWOP` ودعم الـ Driver.
    

مش كل Storage Provider بيدعم كل Access Mode.

## 8. `volumeMode`: Filesystem ولا Block؟

فيه مفهوم مختلف عن Access Modes اسمه `volumeMode`.

- `Filesystem`: التخزين بيتقدم كـ Filesystem، وده الاستخدام الشائع لملفات التطبيقات وقواعد البيانات.
    
- `Block`: التخزين بيتقدم كـ Raw Block Device بدون Filesystem جاهز.
    

مثال:

```
spec:
  volumeMode: Filesystem
```

لو اخترت `Block`، التطبيق لازم يعرف يتعامل مع الـ Block Device بنفسه. مش مجرد Directory تقدر تحط فيه ملفات. لازم الـ Storage Backend والـ Driver يدعموا الطريقة المطلوبة.

![](https://www.google.com/s2/favicons?domain=https://kubernetes.io&sz=32)

Kubernetes

## 9. Reclaim Policy — إيه اللي يحصل لما نحذف الـ PVC؟

دي من أخطر النقاط في Production؛ لأن القرار ممكن يؤثر على البيانات.

|Policy|السلوك العام|
|---|---|
|`Retain`|يحتفظ بالـ PV والبيانات الأساسية، وتحتاج تتعامل مع إعادة استخدام التخزين يدويًا|
|`Delete`|يحذف الـ PV والـ Storage الفعلي المرتبط به، إذا كان الـ Provisioner يدعم الحذف|
|`Recycle`|آلية قديمة لإفراغ البيانات، ومهجورة عمليًا لصالح حلول أخرى|

الـ `Delete` هو الافتراضي في StorageClass لو ما حددتش `reclaimPolicy`؛ أما الـ PV الموجود مسبقًا فله السياسة الخاصة به. وسياسة `Retain` لا تعني أن البيانات محمية من فشل القرص أو من الحذف اليدوي.

![](https://www.google.com/s2/favicons?domain=https://kubernetes.io&sz=32)

Kubernetes

+1

مثال:

```
persistentVolumeReclaimPolicy: Retain
```

في قواعد البيانات المهمة، لازم تفهم سياسة الحذف قبل حذف PVC. وافتكر إن الـ Snapshot والـ Backup مش نفس الشيء، وإن الاحتفاظ بالقرص وحده مش استراتيجية Backup كاملة.

## 10. Volume Expansion — تكبير مساحة التخزين

افترض إن PostgreSQL بدأ بـ 10 GiB، وبعد فترة المساحة قربت تخلص، وعايز تكبرها إلى 20 GiB.

الـ StorageClass لازم تسمح بالـ Expansion:

```
allowVolumeExpansion: true
```

وبعدها ممكن تعدّل الـ PVC ليطلب مساحة أكبر:

```
spec:
  resources:
    requests:
      storage: 20Gi
```

لو الـ Driver والـ Backend بيدعموا التوسعة، Kubernetes ممكن ينسق تكبير الـ Volume والـ Filesystem عند الحاجة.

نقطتان مهمتان:

- التوسعة المدعومة هنا هي زيادة الحجم، مش تصغيره.
    
- تغيير حجم PVC مش ضمان إن كل التطبيقات والـ Filesystems هتتعامل مع التغيير فورًا أو بنفس الطريقة؛ راجع دعم الـ Driver وحالة الـ PVC.
    
    ![](https://www.google.com/s2/favicons?domain=https://kubernetes.io&sz=32)
    
    Kubernetes
    

## 11. Snapshots وCloning

### Volume Snapshot

الـ Snapshot بيمثل حالة من بيانات الـ Volume في وقت معين، إذا كان الـ Storage Backend والـ CSI Driver يدعمان ذلك.

المكونات الرئيسية:

- `VolumeSnapshotClass`: إعدادات إنشاء الـ Snapshots.
    
- `VolumeSnapshot`: طلب Snapshot.
    
- `VolumeSnapshotContent`: المورد اللي بيمثل الـ Snapshot الفعلي.
    

تقدر تستخدم Snapshot لإنشاء PVC جديد يحتوي على بيانات من اللقطة، أو لاسترجاع البيانات وفقًا لقدرات التخزين.

![](https://www.google.com/s2/favicons?domain=https://kubernetes-csi.github.io&sz=32)

Kubernetes CSI Developer Documentation

+1

### Volume Cloning

تقدر في الأنظمة المدعومة تنشئ PVC جديد من PVC موجود، بدل ما تبدأ ببيانات فارغة.

ده مفيد مثلًا لعمل بيئة اختبار من نسخة قاعدة بيانات. لكن الـ Cloning مش بديل عن استراتيجية Backup، ولا يعني بالضرورة إن النسخة مستقلة بالكامل عن المصدر على مستوى التخزين الفعلي.

## 12. Ephemeral Volumes المتقدمة

غير `emptyDir`، Kubernetes بيدعم أنواعًا مؤقتة أخرى، منها:

- Generic ephemeral volumes: بتستخدم `volumeClaimTemplate` داخل تعريف الـ Pod لإنشاء PVC مرتبط بعمره.
    
- CSI ephemeral volumes: بتعرّف Volume مباشرة داخل الـ Pod، لو الـ CSI Driver بيدعم النمط ده.
    

الفرق إن الـ Generic Ephemeral Volume بيستخدم آلية PVC وStorageClass، فممكن يستفيد من إمكانيات التخزين الديناميكي، حسب الـ Driver. أما CSI Ephemeral Volume فبيكون مخصصًا للاستخدام المؤقت اللي يدعمه الـ Driver.

![](https://www.google.com/s2/favicons?domain=https://kubernetes-csi.github.io&sz=32)

Kubernetes CSI Developer Documentation

+1

مثال مبسط للـ Generic Ephemeral Volume:

```
volumes:
  - name: scratch
    ephemeral:
      volumeClaimTemplate:
        spec:
          accessModes:
            - ReadWriteOnce
          storageClassName: fast-storage
          resources:
            requests:
              storage: 1Gi
```

ده مفيد لمساحة مؤقتة لكل Pod، لكنه مش مناسب لو هدفك الاحتفاظ ببيانات قاعدة البيانات بعد حذف الـ Pod والـ PVC المرتبط بعمره.

## 13. Storage مع StatefulSet

لما تشغّل تطبيق Stateful زي PostgreSQL أو Kafka، غالبًا محتاج كل Replica يكون لها Storage مستقل وهوية مستقرة.

هنا بيظهر `StatefulSet` مع `volumeClaimTemplates`.

مثال:

```
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: postgres
spec:
  serviceName: postgres
  replicas: 2
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      containers:
        - name: postgres
          image: postgres:16
          volumeMounts:
            - name: data
              mountPath: /var/lib/postgresql/data
  volumeClaimTemplates:
    - metadata:
        name: data
      spec:
        accessModes:
          - ReadWriteOnce
        storageClassName: fast-storage
        resources:
          requests:
            storage: 10Gi
```

ده مثال لتوضيح الـ Storage فقط، وليس إعداد PostgreSQL Production كاملًا.

لو عندك `replicas: 2`، هيتم إنشاء PVC مستقل لكل Replica، بأسماء مرتبطة باسم الـ StatefulSet ورقم الـ Pod، مثل:

- `data-postgres-0`
    
- `data-postgres-1`
    

ده بيساعد كل Replica يكون لها تخزين مستقل، لكنه مش بيعمل Replication للبيانات بين قواعد البيانات تلقائيًا. لازم التطبيق نفسه يوفّر آلية الـ Replication والـ High Availability المطلوبة.

كمان حذف الـ Pod عادةً لا يعني حذف PVC المرتبط به؛ لكن لازم تراجع سياسة الاحتفاظ بالـ PVC عند حذف أو تقليل حجم الـ StatefulSet، حسب إعدادات وإصدار Kubernetes.

## 14. مصطلحات إضافية لازم تعرفها

|المصطلح|وظيفته|
|---|---|
|`volumeMounts`|تحديد مكان ظهور الـ Volume داخل الـ Container|
|`mountPath`|المسار داخل الـ Container|
|`subPath`|تركيب جزء محدد من الـ Volume بدل تركيب محتواه بالكامل|
|`mountPropagation`|التحكم في انتشار عمليات الـ Mount بين الـ Host والـ Container في الحالات المدعومة|
|`volumeBindingMode`|تحديد توقيت ربط التخزين، مثل `Immediate` أو `WaitForFirstConsumer`|
|`topology`|قيود مرتبطة بمكان التخزين والـ Nodes والمناطق الجغرافية|
|`Storage Capacity Tracking`|معلومات عن سعة التخزين المتاحة لبعض الـ CSI Drivers|

أهم نقطة هنا هي `WaitForFirstConsumer`: بدل ما يتم اختيار التخزين قبل معرفة مكان الـ Pod، ممكن يتم تأجيل الـ Binding أو الـ Provisioning حتى يحدد Kubernetes الـ Node المناسبة، مع مراعاة قيود الـ Scheduling والـ Storage Topology. ده مهم مع Local Volumes وبعض أنواع Cloud Disks.

![](https://www.google.com/s2/favicons?domain=https://kubernetes.io&sz=32)

Kubernetes

+1

## 15. إزاي تعمل Troubleshooting لمشاكل Storage؟

باعتبارك DevOps Engineer، دي أوامر لازم تكون قادر تستخدمها.

### الحالة الأولى: PVC في حالة Pending

اعرض الـ PVCs:

```
kubectl get pvc -A
kubectl describe pvc postgres-data
```

افحص الـ StorageClasses والـ PVs:

```
kubectl get storageclass
kubectl get pv
```

أسباب محتملة:

- مفيش PV مناسب للـ Claim.
    
- مفيش Default StorageClass أو إن الـ StorageClass المطلوبة غير موجودة.
    
- الـ CSI Provisioner فيه مشكلة.
    
- مفيش سعة أو موارد تخزين متاحة.
    
- الـ `WaitForFirstConsumer` مأخر الـ Binding لحين وجود Pod مناسبة.
    

### الحالة الثانية: Pod مش قادر يعمل Mount

```
kubectl describe pod postgres-0
kubectl get events --sort-by=.metadata.creationTimestamp
```

دور على رسائل زي `FailedMount` أو `FailedAttachVolume`.

الأسباب المحتملة:

- الـ CSI Driver أو الـ Node plugin فيه مشكلة.
    
- الـ Volume مش متاح على الـ Node المختارة.
    
- فيه تعارض مع Access Mode أو Volume attachment.
    
- إعدادات الـ Filesystem أو صلاحيات الوصول غير مناسبة.
    

### الحالة الثالثة: المساحة قربت تخلص

```
kubectl exec -it postgres-0 -- df -h
kubectl get pvc
kubectl describe pvc data-postgres-0
```

افحص المساحة داخل الـ Container، وحالة الـ PVC، ودعم التوسعة في الـ StorageClass والـ Backend.

## 16. تطبيق عملي تقترح تنفذه بنفسك

أنصحك تعمل Lab صغير على Minikube أو أي Kubernetes Cluster عندك.

![[Screenshot 2026-10-16 at 8.29.27 PM.png]]

ملحوظة: الـ StorageClass والـ CSI capabilities بتختلف من Cluster للتاني. قبل تنفيذ أمثلة الـ Persistent Storage، افحص بيئتك بدل ما تفترض وجود Driver معين.

## 17. ملخص الإنترفيو: أهم 10 أسئلة

1. ما الفرق بين Volume وPV وPVC؟
   Volume هو التخزين الذي يستخدمه الـ Pod، وPV مورد التخزين في الـ Cluster، وPVC طلب للحصول على التخزين.

2. ما الفرق بين Static وDynamic Provisioning؟
   في Static يتم تجهيز الـ PV مسبقًا؛ في Dynamic ينشئ الـ Provisioner التخزين عند الطلب.

3. ما الفرق بين Binding وMounting؟
   Binding يربط PVC بـ PV، وMounting يتيح الـ Volume في مسار داخل الـ Container.

4. هل emptyDir يحتفظ بالبيانات بعد حذف الـ Pod؟
   لا؛ يتم حذف الـ emptyDir عند إزالة الـ Pod، لكنه يبقى عبر إعادة تشغيل الـ Container ما دام الـ Pod موجودًا.

5. هل ReadWriteOnce يسمح بـ Pod واحدة فقط؟
   لا، معناه الوصول للقراءة والكتابة من Node واحدة. ReadWriteOncePod هو النمط المخصص لقصر الاستخدام على Pod واحدة عند دعمه.

6. ما دور StorageClass؟
   تحدد فئة التخزين وإعدادات الـ Provisioner وسياسة الاحتفاظ وإمكانيات مثل التوسعة.

7. ما هو CSI؟
   واجهة قياسية لدمج Kubernetes مع Storage Drivers وأنظمة التخزين الخارجية.

8. ما الفرق بين Retain وDelete؟
   Retain يحتفظ بالتخزين لتتعامل معه يدويًا؛ Delete يطلب حذف الموارد المرتبطة وفق دعم الـ Provisioner.

9. هل StatefulSet يعمل Database Replication تلقائيًا؟
   لا؛ هو يوفر هوية مستقرة وتخزينًا مرتبطًا بكل Replica، لكن الـ Replication مسؤولية التطبيق.

10. لماذا يظل PVC في Pending؟
    قد لا يوجد PV متوافق أو StorageClass أو Provisioner سليم، أو قد يكون الربط مؤجلًا حتى جدولة الـ Pod.


## مصادر رسمية للمذاكرة

- [Kubernetes Volumes](https://kubernetes.io/docs/concepts/storage/volumes/?utm_source=chatgpt.com)
- [Persistent Volumes and Claims](https://kubernetes.io/docs/concepts/storage/persistent-volumes/?utm_source=chatgpt.com)
- [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/?utm_source=chatgpt.com)
- [Volume Snapshots](https://kubernetes.io/docs/concepts/storage/volume-snapshots/?utm_source=chatgpt.com)
    

ترتيب المذاكرة اللي أنصحك بيه: افهم `emptyDir` و`volumeMounts` أولًا، وبعدها أتقن PV/PVC وStorageClass والـ Provisioning والـ Binding، ثم Access Modes وReclaim Policies وCSI. بعد كده انتقل إلى StatefulSets والـ Snapshots والـ Troubleshooting؛ ده هيبني عندك فهم عملي بدل ما تكون مجرد حافظ أسماء الموارد.