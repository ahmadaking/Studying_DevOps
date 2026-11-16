# 1. Mount vs Binding

في شرح الـ Storage في Kubernetes، كلمتا Mount و Binding مرتبطين ببعض، لكن كل واحدة لها معنى مختلف. والفرق بيظهر بوضوح لما نفهم العلاقة بين الـ `PersistentVolume (PV)` والـ `PersistentVolumeClaim (PVC)` والـ `Pod`.

## 1. معنى Mount vs Binding

### Binding — ربط موردين ببعض

بنستخدم المصطلح ده لما الـ Kubernetes يربط الـ PVC بالـ PV المناسب، بحيث الـ PVC يحصل على مساحة التخزين اللي طلبها.

مثال: عندك PVC طالب مساحة 10 GiB، وKubernetes لقى PV مناسب سعته 20 GiB، فيعمل Binding بينهم.

السؤال هنا: أنهي Storage Resource هيتخصص للـ Claim ده؟

### Mount — إتاحة التخزين داخل الـ Container

بعد ما الـ Pod يستخدم الـ PVC، يقوم الـ kubelet بتجهيز التخزين وتركيبه في المكان المحدد داخل الـ Container، مثل `/var/lib/postgresql/data`.

السؤال هنا: التخزين هيظهر للـ Application فين داخل الـ Container؟

## 2. الصورة الكاملة في Kubernetes


![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-16 at 7.58.36 PM.png]]


خلي بالك: الـ Binding مش معناه إن البيانات اتعمل لها Mount بالفعل داخل الـ Container؛ كل مرحلة ليها وظيفة مختلفة.

## 3. مثال عملي

افترض إنك بتشغّل PostgreSQL على Kubernetes.

الـ PVC بيطلب مساحة تخزين:

```
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgres-data
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

والـ Pod بيستخدم الـ PVC عن طريق `volumeMounts`:

```
spec:
  containers:
    - name: postgres
      image: postgres:16
      volumeMounts:
        - name: data
          mountPath: /var/lib/postgresql/data
  volumes:
    - name: data
      persistentVolumeClaim:
        claimName: postgres-data
```

إيه اللي بيحصل؟

1. Provisioning: لو مطلوب، Kubernetes ينشئ Storage Volume مناسب، مثلًا عن طريق StorageClass وCSI driver.
    
2. Binding: الـ PVC يرتبط بالـ PV المناسب.
    
3. Mounting: لما الـ Pod يتجهز على الـ Node، يتم تجهيز التخزين وعرضه داخل الـ Container في المسار المحدد.
    

ملحوظة: الـ Provisioning مش لازم يحصل دائمًا؛ ممكن يكون الـ PV موجودًا مسبقًا.

## 4. الفرق في سطر واحد

|المصطلح|العلاقة أو العملية|مثال|
|---|---|---|
|Binding|PVC ↔ PV|تخصيص Volume للـ Claim|
|Mount|Volume → Container filesystem|إظهار البيانات داخل `/data`|

قاعدة سهلة للحفظ:

- Binding = Which storage? أنهي تخزين هيتربط بالطلب؟
    
- Mount = Where inside the container? التخزين هيظهر فين داخل الـ Container؟
    

ومتخلطش بين `volumeMounts`، وهي خاصية في تعريف الـ Container، وبين `Volume Binding`، وهي علاقة بين موارد التخزين في Kubernetes.


----

# 2. Provisioning

في Kubernetes، مصطلح Provisioning معناه: تجهيز أو إنشاء مورد التخزين المطلوب عشان يكون جاهز للاستخدام.
خلّينا نربطه بالـ Storage اللي بنتكلم عنه.
## 1. مثال عملي
افترض إنك عايز تشغّل PostgreSQL على Kubernetes، ومحتاج مساحة تخزين دائمة حجمها 10 GiB.
بدل ما تنشئ الـ Storage يدويًا، ممكن تطلبه عن طريق `PersistentVolumeClaim (PVC)`.
الـ Kubernetes يقدر ينشئ لك Storage Volume جديد تلقائيًا عن طريق الـ `StorageClass` والـ CSI driver المناسب.

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-16 at 7.59.53 PM.png]]


ده تسلسل توضيحي شائع، لكن بعض الخطوات ممكن تحصل بترتيب مختلف أو تتداخل حسب إعدادات الـ StorageClass والـ CSI driver.

## 2. فيه نوعان من Provisioning

|النوع|معناه|مثال|
|---|---|---|
|Static Provisioning|مسؤول النظام بيجهز الـ Storage والـ PV مسبقًا|بتنشئ PV بنفسك قبل ما التطبيق يطلب التخزين|
|Dynamic Provisioning|Kubernetes يطلب إنشاء Storage تلقائيًا عند الحاجة|PVC جديد يؤدي إلى إنشاء Disk جديد على Cloud Provider|

### Static Provisioning

أنت كـ DevOps Engineer بتجهز الـ PersistentVolume بنفسك، وبعدها التطبيق يطلب مساحة تخزين عن طريق PVC.

### Dynamic Provisioning

أنت بتجهز `StorageClass` مرة واحدة، وبعدها كل ما تطبيق يطلب Storage مناسب، Kubernetes يقدر ينشئ Volume جديد تلقائيًا، بشرط توافر الـ Provisioner والإعدادات الصحيحة.

## 3. اربط المصطلحات الأربعة ببعض

- Provisioning: إنشاء أو تجهيز التخزين.
- Binding: ربط الـ PVC بالـ PV.
- Mounting: إتاحة التخزين داخل الـ Container.
- Scheduling: تحديد الـ Node اللي هيشتغل عليه الـ Pod.
    
مهم للإنترفيو: لو اتسألت عن Dynamic Provisioning، اشرح إنه بيسمح بتوفير التخزين عند الطلب بدل إنشاء كل PersistentVolume يدويًا مسبقًا. ومش شرط إنك تنشئ الـ Disk يدويًا؛ ده بيتحدد حسب الـ StorageClass والـ CSI driver المستخدمين.


---

# 3. `CSI`

`CSI` اختصار لـ Container Storage Interface.

تخيل إن Kubernetes محتاج يتعامل مع أنواع مختلفة من التخزين:

- AWS EBS
    
- Azure Disk
    
- Google Persistent Disk
    
- NFS أو أنظمة تخزين مؤسسية
    

بدل ما يكون Kubernetes محتاج كود خاص لكل Storage Provider، الـ CSI بيوفر Interface قياسي يسمح للـ Storage Driver بتنفيذ العمليات المطلوبة.


![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Screenshot 2026-10-16 at 8.11.45 PM.png]]

الـ CSI Driver ممكن يحتوي على مكونات بتتعامل مع الـ Control Plane ومكونات بتشتغل على الـ Nodes. مش كل Driver بيدعم كل العمليات؛ الدعم بيعتمد على الـ Driver والـ Storage Backend.

# 4. Storage Backend

مصطلح Storage Backend بالعربي يعني نظام التخزين الفعلي الذي يتم حفظ البيانات عليه.

في Kubernetes، هو النظام اللي بيخزن البيانات فعلًا، واللي Kubernetes بيتعامل معاه عن طريق الـ Storage Driver أو الـ CSI Driver.

### أمثلة على Storage Backends

|Storage Backend|معناه|
|---|---|
|Local Disk / SSD|قرص فعلي على السيرفر|
|AWS EBS|قرص تخزين افتراضي على AWS|
|Azure Disk|قرص تخزين على Azure|
|NFS Server|نظام ملفات شبكي مشترك|
|Ceph|نظام تخزين موزع|
|SAN|شبكة مخصصة لتوفير التخزين للسيرفرات|

### الفرق بين المصطلحات

- Storage Backend: فين البيانات بتتخزن فعليًا؟
- CSI Driver: إزاي Kubernetes يتعامل مع نظام التخزين ده؟
- StorageClass: إيه نوع التخزين المطلوب وإزاي يتم توفيره؟
- PV: مورد التخزين الذي يمثله Kubernetes.
- PVC: طلب التطبيق للتخزين.
    

مثال تحفظه للإنترفيو: لو بتستخدم AWS EBS، فالـ EBS هو الـ Storage Backend، والـ EBS CSI Driver هو الوسيط اللي بيسمح لـ Kubernetes بإنشاء الأقراص وإرفاقها بالـ Nodes واستخدامها، حسب إعدادات الـ Cluster.