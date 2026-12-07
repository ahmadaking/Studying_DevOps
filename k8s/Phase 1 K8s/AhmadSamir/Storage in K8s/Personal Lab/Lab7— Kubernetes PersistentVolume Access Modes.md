

يلا بينا. هنبدأ Lab 7 — Kubernetes PersistentVolume Access Modes، وهنطبّق عمليًا بدل ما نحفظ التعريفات بس.

## هدف اللاب

هنفهم الفرق بين `RWO` و`ROX` و`RWX`، والأهم: هل الـ Access Mode بيحدد عدد الـ Pods، ولا طريقة إتاحة الـ Volume؟

RWO — ReadWriteOnce

الـ Volume يمكن تركيبه للقراءة والكتابة من خلال Node واحدة في نفس الوقت. ده لا يعني بالضرورة Pod واحدة؛ ممكن أكثر من Pod على نفس الـ Node تستخدمه، حسب الـ driver وطريقة التركيب.

ROX — ReadOnlyMany

يمكن تركيب الـ Volume للقراءة من عدة Nodes في نفس الوقت، بشرط أن الـ storage driver يدعم ذلك.

RWX — ReadWriteMany

يمكن تركيب الـ Volume للقراءة والكتابة من عدة Nodes في نفس الوقت، بشرط دعم الـ storage backend والـ driver.

مهم: الـ Access Modes مش آلية حماية للبيانات أو بديل عن صلاحيات الملفات، ومش كل Storage Provider بيدعم كل الأوضاع.

## الخطوة الأولى: نفحص دعم بيئتنا

إحنا شغالين على Minikube باستخدام `k8s.io/minikube-hostpath`، فلازم نعرف إمكانيات الـ StorageClass قبل ما نختار تجربة RWX أو ROX.

نفّذ الأوامر دي:

```
kubectl get storageclass
```

```
kubectl get pv
```

```
kubectl get pvc
```

```bash
puppexuser@platform-devs-servers:~$ kubectl get storageclass
NAME                 PROVISIONER                RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   k8s.io/minikube-hostpath   Delete          Immediate              false                  33d
wffc-lab             k8s.io/minikube-hostpath   Delete          WaitForFirstConsumer   false                  21h


puppexuser@platform-devs-servers:~$ kubectl get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                         STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-10a50136-1c16-4ed1-9c8c-e6b49bbd0244   1Gi        RWO            Delete           Bound    default/wffc-lab-pvc          wffc-lab       <unset>                          5h31m
pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            Delete           Bound    default/dynamic-storage-pvc   standard       <unset>                          22h
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            Retain           Bound    default/recovery-pvc          standard       <unset>                          22h
storage-lab-pv                             1Gi        RWO            Retain           Bound    default/storage-lab-pvc       manual         <unset>                          23h


puppexuser@platform-devs-servers:~$ kubectl get pvc
NAME                  STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
dynamic-storage-pvc   Bound    pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            standard       <unset>                 22h
recovery-pvc          Bound    pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            standard       <unset>                 21h
storage-lab-pvc       Bound    storage-lab-pv                             1Gi        RWO            manual         <unset>                 23h
wffc-lab-pvc          Bound    pvc-10a50136-1c16-4ed1-9c8c-e6b49bbd0244   1Gi        RWO            wffc-lab       <unset>                 5h59m
```

تمام، المخرجات وضّحت إن كل الـ Volumes الموجودة عندك حاليًا `RWO`، وإن الـ provisioner هو `k8s.io/minikube-hostpath`.

وده مهم لأن تغيير `accessModes` في الـ YAML إلى `RWX` مش معناه إن الـ storage backend أصبح يدعم مشاركة التخزين بين الـ Nodes. هنختبر المفهوم من غير ما نلمس الـ PVCs الحالية.

## Lab 7 — الجزء الأول: هل RWO معناها Pod واحدة فقط؟

هنستخدم الـ PVC الموجودة `wffc-lab-pvc`، ونشوف هل ممكن Pod ثانية على نفس الـ Node تستخدمها في نفس الوقت. مش هنحذف الـ PVC ولا نغيّر إعداداتها.

### 1. تأكد من حالة الـ Pod الحالية

نفّذ:

```
kubectl get pod wffc-lab-pod -o wide
```


```bash
puppexuser@platform-devs-servers:~$ kubectl get pod wffc-lab-pod -o wide
NAME           READY   STATUS    RESTARTS   AGE     IP            NODE       NOMINATED NODE   READINESS GATES
wffc-lab-pod   1/1     Running   0          5h58m   10.244.0.44   minikube   <none>           <none>
```
### 2. أنشئ Pod ثانية تستخدم نفس الـ PVC

من نفس مجلد `~/k8s/storage`، أنشئ ملفًا جديدًا:

```
cat > rwo-second-pod.yaml <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: rwo-second-pod
spec:
  containers:
    - name: app
      image: busybox:1.36
      command: ["sh", "-c", "sleep 36000"]
      volumeMounts:
        - name: data
          mountPath: /data
  volumes:
    - name: data
      persistentVolumeClaim:
        claimName: wffc-lab-pvc
EOF
```

طبّقه:

```
kubectl apply -f rwo-second-pod.yaml
```

ثم افحص الـ Pods:

```
kubectl get pods -o wide
```


```bash
puppexuser@platform-devs-servers:~$ kubectl get pods -o wide
NAME                                  READY   STATUS    RESTARTS       AGE     IP            NODE       NOMINATED NODE   READINESS GATES
dynamic-storage-lab                   1/1     Running   2 (136m ago)   22h     10.244.0.41   minikube   <none>           <none>
mongo-express-7646df995f-lqj4h        1/1     Running   0              26d     10.244.0.36   minikube   <none>           <none>
mongodb-deployment-7b7d5884bb-lh4kz   1/1     Running   0              26d     10.244.0.33   minikube   <none>           <none>
recovery-pod                          1/1     Running   2 (84m ago)    21h     10.244.0.43   minikube   <none>           <none>
rwo-second-pod                        1/1     Running   0              4s      10.244.0.45   minikube   <none>           <none>
storage-persistent-lab                1/1     Running   22 (42m ago)   22h     10.244.0.39   minikube   <none>           <none>
wffc-lab-pod                          1/1     Running   0              5h59m   10.244.0.44   minikube   <none>  
```

لو الـ Pod الثانية اشتغلت، اختبر الوصول لنفس الملف من خلالها:

```
kubectl exec rwo-second-pod -- cat /data/test.txt
```

```bash
puppexuser@platform-devs-servers:~$ kubectl exec rwo-second-pod -- cat /data/test.txt
wait-for-first-consumer-works
```

الملف ممكن يكون موجودًا لو كنت كتبته في الاختبار السابق؛ لو مش موجود، هننشئه في الخطوة التالية.

ابعتلي ناتج `kubectl get pods -o wide`، وهل الـ Pod الثانية وصلت لحالة `Running` أم لا.

الهدف من الجزء ده هو اختبار إن `RWO` لا تعني تلقائيًا «Pod واحدة فقط»، مع الانتباه إن Minikube عندك فيه Node واحدة، وبالتالي التجربة لا تختبر المشاركة بين Nodes مختلفة.

ممتاز جدًا. التجربة نجحت، ودي أهم نتيجة في الجزء الأول من اللاب.

## 1. إيه اللي أثبتناه؟

الـ Pod الأولى `wffc-lab-pod` والـ Pod الثانية `rwo-second-pod` شغالين في نفس الوقت، والاتنين بيستخدموا نفس الـ PVC: `wffc-lab-pvc`.

من الناتج:

```
rwo-second-pod   1/1   Running   ...   minikube
wffc-lab-pod     1/1   Running   ...   minikube
```

ومن قراءة الملف:

```
wait-for-first-consumer-works
```

ثبتنا إن الـ Pod الثانية قدرت تقرأ بيانات كتبتها التجربة السابقة من خلال نفس الـ Volume.

الاستنتاج: `ReadWriteOnce (RWO)` مش معناها إن الـ Volume متاح لـ Pod واحدة فقط. معناها إن الـ Volume يمكن تركيبه للقراءة والكتابة من خلال Node واحدة في نفس الوقت. وفي بيئتنا، الـ Podين على نفس الـ Node، `minikube`، فالتجربة متوافقة مع `RWO`.

لكن التجربة دي ما تثبتش إن نفس الـ Volume يقدر يُستخدم للكتابة من Nodes مختلفة في نفس الوقت.

---

## 2. الجزء التالي: نفهم الفرق بين RWO وRWX عمليًا

قبل ما نجرب `RWX`، خلينا نفحص الـ PV اللي اتخصص للـ PVC:

```
kubectl get pv pvc-10a50136-1c16-4ed1-9c8c-e6b49bbd0244 \
  -o yaml
```


```bash
puppexuser@platform-devs-servers:~$ kubectl get pv pvc-10a50136-1c16-4ed1-9c8c-e6b49bbd0244 \
  -o yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  annotations:
    hostPathProvisionerIdentity: b8415579-7350-43a7-b161-d0e51e335994
    pv.kubernetes.io/provisioned-by: k8s.io/minikube-hostpath
  creationTimestamp: "2026-10-17T13:38:16Z"
  finalizers:
  - kubernetes.io/pv-protection
  name: pvc-10a50136-1c16-4ed1-9c8c-e6b49bbd0244
  resourceVersion: "2557903"
  uid: 4aaa26df-ca75-4163-bfd2-fb425566d5b2
spec:
  accessModes:
  - ReadWriteOnce
  capacity:
    storage: 1Gi
  claimRef:
    apiVersion: v1
    kind: PersistentVolumeClaim
    name: wffc-lab-pvc
    namespace: default
    resourceVersion: "2556459"
    uid: 10a50136-1c16-4ed1-9c8c-e6b49bbd0244
  hostPath:
    path: /tmp/hostpath-provisioner/default/wffc-lab-pvc
    type: ""
  persistentVolumeReclaimPolicy: Delete
  storageClassName: wffc-lab
  volumeMode: Filesystem
status:
  lastPhaseTransitionTime: "2026-10-17T13:38:16Z"
  phase: Bound
```

ركز في الجزء ده من الناتج:

```
spec:
  accessModes:
    - ReadWriteOnce
  hostPath:
    path: ...
```

الـ `hostPath` هنا مهم: التخزين موجود في مسار داخل الـ Minikube Node، والـ provisioner الحالي مش نظام تخزين شبكي متعدد الـ Nodes.




تمام، كده عرفنا تفاصيل التخزين الفعلي، وده يخلينا نفرّق بين الـ Access Mode المكتوب في Kubernetes وبين إمكانيات الـ Storage Backend نفسه.

## 1. نفهم الـ PV اللي عندك

أهم أجزاء المخرجات:

```
spec:
  accessModes:
    - ReadWriteOnce
  hostPath:
    path: /tmp/hostpath-provisioner/default/wffc-lab-pvc
  persistentVolumeReclaimPolicy: Delete
```

- `ReadWriteOnce`: الـ Volume متاح للقراءة والكتابة من خلال Node واحدة في الوقت نفسه.
    
- `hostPath`: البيانات موجودة في مسار على نظام الملفات الخاص بالـ Node. وبما إن Minikube عندك بيستخدم Docker Driver، فالمسار ده داخل بيئة الـ Minikube Node، مش بالضرورة على Ubuntu host مباشرة.
    
- `Delete`: لو اتحذفت الـ PVC، فالـ reclaim policy بتسمح للـ provisioner بحذف الـ PV والتخزين المرتبط به. عشان كده مش هنستخدم الـ PVC دي في تجارب الحذف.
    

## 2. ليه مش هنحوّل الـ PVC دي إلى RWX؟

لأن تعديل `accessModes` في الـ PVC مش بيحوّل `hostPath` إلى تخزين شبكي مشترك. وحتى لو أنشأنا PV جديدًا وكتبنا فيه `ReadWriteMany`، لازم نتحقق إن نوع الـ Volume والـ driver يدعموا السلوك ده فعلًا.

في بيئتك الحالية، عندنا Node واحدة؛ وبالتالي مش هنقدر نثبت المشاركة بين Nodes مختلفة بمجرد تشغيل Podين على نفس الـ Node.

## 3. الخطوة التالية: اختبار الفرق بين Access Mode وVolume Source

خلينا نعرض أنواع الـ Volume Sources اللي Kubernetes بيدعمها من الـ API، وبعدها نختار مثالًا مناسبًا:

```
kubectl explain persistentvolume.spec
```

ثم:

```
kubectl explain persistentvolume.spec.nfs
```

الأمر الثاني هيعرض مواصفات مصدر تخزين `NFS`، وهو مثال شائع على تخزين يمكن مشاركته بين عدة Nodes عند إعداد الخادم والـ network والـ permissions بشكل صحيح.


ممتاز. المخرجات دي بتوصلنا لفكرة مهمة جدًا: الـ Access Mode حاجة، ونوع التخزين الفعلي حاجة تانية.

## 1. إيه اللي اتعلمناه من `kubectl explain`؟

من مخرجاتك:

```
hostPath
  This is useful for single-node development and testing only!
```

الـ `hostPath` مناسب للتجارب والـ development، لكنه مش حل تخزين مشترك بين Nodes في Cluster متعدد العقد.

وفي المقابل:

```
nfs
  nfs represents an NFS mount on the host
```

الـ NFS بيسمح لأكثر من Node بالوصول إلى نفس مساحة التخزين، لو الـ NFS server والـ export والـ network والـ permissions متظبطين صح.

قارن بين المفهومين:

|المفهوم|بيحدد إيه؟|
|---|---|
|`accessModes`|نمط الوصول المطلوب للتخزين، مثل RWO أو RWX|
|`hostPath` / `nfs` / `csi`|مصدر التخزين وكيفية توفيره|
|`StorageClass`|إعدادات وآلية توفير التخزين ديناميكيًا|
|`PVC`|طلب المستخدم للتخزين بالمواصفات المطلوبة|

## 2. مثال: إزاي RWX بتشتغل باستخدام NFS؟

![IMG-20261017222455636](../../../../../../Attachment/IMG-20261017222455636.png)



الـ Podين بيشوفوا نفس الملفات؛ لو Pod A كتبت ملفًا على الـ NFS، تقدر Pod B تقرأه من نفس الـ export، بشرط إعداد التخزين وصلاحياته بشكل صحيح.

لكن فيه نقطتين مهمتين:

- `RWX` لا يوفّر وحده تنسيقًا بين الكتابات المتزامنة؛ التطبيق مسؤول عن التعامل مع تعارضات الكتابة.
    
- وجود `ReadWriteMany` في YAML لا يحوّل أي Storage Backend إلى NFS أو يجعله يدعم المشاركة تلقائيًا.
    

## 3. نعمل إيه في اللاب الحالي؟

أقترح نكمل بتجربة NFS حقيقية على Minikube، بدل ما ننشئ PV بـ `RWX` ونفترض إن التخزين بيدعمها.

لكن قبل ما نثبت أي حاجة، خلينا نفحص نظام التشغيل داخل الـ Node ونتأكد من الأدوات المتاحة.

نفّذ:

```
minikube ssh -- 'cat /etc/os-release'
```

وبعده:

```
minikube ssh -- 'command -v mount.nfs || true'
```

```bash
puppexuser@platform-devs-servers:~$ minikube ssh -- 'cat /etc/os-release'
PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
NAME="Debian GNU/Linux"
VERSION_ID="12"
VERSION="12 (bookworm)"
VERSION_CODENAME=bookworm
ID=debian
HOME_URL="https://www.debian.org/"
SUPPORT_URL="https://www.debian.org/support"
BUG_REPORT_URL="https://bugs.debian.org/"
puppexuser@platform-devs-servers:~$ minikube ssh -- 'command -v mount.nfs || true'
puppexuser@platform-devs-servers:~$ 
```

تمام. النتيجة بتقول إن الـ Minikube Node شغالة بـ Debian 12، لكن أداة `mount.nfs` مش موجودة حاليًا.

ده مش معناه إن Kubernetes نفسه مش بيدعم NFS؛ معناه إننا لسه ما تحققناش من وجود المتطلبات اللازمة لتركيب NFS داخل الـ Node.

