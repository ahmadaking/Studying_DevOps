تمام، ننتقل للـ Lab الثالث. المرة دي هنجرّب حاجة مهمة جدًا في الشغل الحقيقي: Dynamic Provisioning باستخدام StorageClass.

في الـ Lab اللي فات، إنت أنشأت الـ PV بنفسك، وبعدها أنشأت الـ PVC. لكن في الشغل، غالبًا مش عايزين نجهّز كل `PersistentVolume` يدويًا؛ عايزين Kubernetes يجهّز التخزين تلقائيًا لما التطبيق يطلبه.

## Lab 3 — Dynamic Provisioning

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Personal Lab/Screenshot 2026-10-16 at 11.31.40 PM.png]]

الفكرة الأساسية: الـ `StorageClass` مش هي التخزين نفسه؛ هي بتحدد طريقة توفيره. والـ Provisioner أو الـ CSI Driver هو اللي ينفذ عملية توفير التخزين حسب النوع المستخدم.

## 1. اكتشف الـ StorageClass الموجودة عندك

نفّذ:

```
kubectl get storageclass
kubectl get pvc
kubectl get pv
```

في Minikube غالبًا هتلاقي StorageClass اسمها `standard` وعليها علامة `(default)`، لكن خلينا نعتمد على الناتج الفعلي عندك.

لو ظهرت `standard` كـ default، نكمل بالخطوات التالية.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get storageclasses.storage.k8s.io 
NAME                 PROVISIONER                RECLAIMPOLICY   VOLUMEBINDINGMODE   ALLOWVOLUMEEXPANSION   AGE
standard (default)   k8s.io/minikube-hostpath   Delete          Immediate           false                  32d



puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pvc
NAME              STATUS   VOLUME           CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
storage-lab-pvc   Bound    storage-lab-pv   1Gi        RWO            manual         <unset>                 37m



puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv
NAME             CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                     STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
storage-lab-pv   1Gi        RWO            Retain           Bound    default/storage-lab-pvc   manual         <unset>   
```

## 2. أنشئ PVC من غير ما تنشئ PV بنفسك

اعمل ملف `dynamic-pvc.yaml`:

```
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: dynamic-storage-pvc
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

لاحظ إننا ما كتبناش `storageClassName`؛ ده بيخلّي Kubernetes يستخدم الـ Default StorageClass، لو موجودة ومضبوطة بشكل صحيح.


لو مفيش StorageClass اسمها `manual`، ومفيش PV مناسبة، غالبًا هتلاقي الـ PVC في `Pending`.

طبّق الملف:

```
kubectl apply -f dynamic-pvc.yaml
kubectl get pvc dynamic-storage-pvc
kubectl get pv
```

المفروض الـ PVC تتحول إلى `Bound`، ويظهر PV جديد اتعمل تلقائيًا.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ vim dynamic-pvc.yaml
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f dynamic-pvc.yaml 
persistentvolumeclaim/dynamic-storage-pvc created



puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pvc dynamic-storage-pvc 
NAME                  STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
dynamic-storage-pvc   Bound    pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            standard       <unset>                 8s



puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                         STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            Delete           Bound    default/dynamic-storage-pvc   standard       <unset>                          16s
storage-lab-pv                             1Gi        RWO            Retain           Bound    default/storage-lab-pvc       manual         <unset>                          47m
```

## 3. افهم مين أنشأ التخزين

نفّذ:

```
kubectl describe pvc dynamic-storage-pvc
kubectl get storageclass standard -o yaml
kubectl get pv -o wide
```

ركّز على الحاجات دي:

- `StorageClass`: نوع التخزين وطريقة توفيره.
- `Provisioner`: المكوّن المسؤول عن توفير التخزين.
- `Volume`: الـ PV اللي اتربط بالـ PVC.
- `Events`: الأحداث اللي بتوضح مراحل إنشاء وربط التخزين.
    

في Minikube، الـ Provisioner بيستخدم آلية تخزين محلية خاصة بالبيئة التجريبية؛ ده مش معناه إننا أنشأنا AWS EBS أو تخزينًا موزعًا.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pvc dynamic-storage-pvc 
Name:          dynamic-storage-pvc
Namespace:     default
StorageClass:  standard
Status:        Bound
Volume:        pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e
Labels:        <none>
Annotations:   pv.kubernetes.io/bind-completed: yes
               pv.kubernetes.io/bound-by-controller: yes
               volume.beta.kubernetes.io/storage-provisioner: k8s.io/minikube-hostpath
               volume.kubernetes.io/storage-provisioner: k8s.io/minikube-hostpath
Finalizers:    [kubernetes.io/pvc-protection]
Capacity:      1Gi
Access Modes:  RWO
VolumeMode:    Filesystem
Used By:       <none>
Conditions:
  Type     Status  LastProbeTime                     LastTransitionTime                Reason           Message
  ----     ------  -----------------                 ------------------                ------           -------
  Unused   True    Mon, 01 Jan 0001 00:00:00 +0000   Fri, 16 Oct 2026 20:34:59 +0000   NoPodsUsingPVC   No pods are currently referencing this PVC

Events:
  Type    Reason                 Age    From                                                                    Message
  ----    ------                 ----   ----                                                                    -------
  Normal  ExternalProvisioning   2m15s  persistentvolume-controller                                             Waiting for a volume to be created either by the external provisioner 'k8s.io/minikube-hostpath' or manually by the system administrator. If volume creation is delayed, please verify that the provisioner is running and correctly registered.
  Normal  Provisioning           2m15s  k8s.io/minikube-hostpath_minikube_81be38d8-4d13-40b4-a8ef-6690b002e5e7  External provisioner is provisioning volume for claim "default/dynamic-storage-pvc"
  Normal  ProvisioningSucceeded  2m15s  k8s.io/minikube-hostpath_minikube_81be38d8-4d13-40b4-a8ef-6690b002e5e7  Successfully provisioned volume pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get storageclasses.storage.k8s.io standard -o yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  annotations:
    kubectl.kubernetes.io/last-applied-configuration: |
      {"apiVersion":"storage.k8s.io/v1","kind":"StorageClass","metadata":{"annotations":{"storageclass.kubernetes.io/is-default-class":"true"},"labels":{"addonmanager.kubernetes.io/mode":"EnsureExists"},"name":"standard"},"provisioner":"k8s.io/minikube-hostpath"}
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

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv -o wide
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                         STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE     VOLUMEMODE
pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            Delete           Bound    default/dynamic-storage-pvc   standard       <unset>                          4m28s   Filesystem
storage-lab-pv                             1Gi        RWO            Retain           Bound    default/storage-lab-pvc       manual         <unset>                          52m     Filesystem
```

## 4. استخدم التخزين داخل Pod

اعمل ملف `dynamic-pod.yaml`:

```
apiVersion: v1
kind: Pod
metadata:
  name: dynamic-storage-lab
spec:
  containers:
    - name: app
      image: busybox:1.36
      command: ["sh", "-c", "sleep 36000"]
      volumeMounts:
        - name: app-data
          mountPath: /data
  volumes:
    - name: app-data
      persistentVolumeClaim:
        claimName: dynamic-storage-pvc
```

طبّقه واختبر الكتابة:

```
kubectl apply -f dynamic-pod.yaml
kubectl get pod dynamic-storage-lab
```

بعد ما الحالة تبقى `Running`:

```
kubectl exec dynamic-storage-lab -- sh -c \
  'echo "created-by-dynamic-provisioning" > /data/test.txt'

kubectl exec dynamic-storage-lab -- cat /data/test.txt
```

المفروض تشوف:

```
created-by-dynamic-provisioning
```

## 5. التحدي بتاعك

قبل ما نكمل، نفّذ أول 3 أوامر فقط:

```
kubectl get storageclass
kubectl get pvc
kubectl get pv
```

وابعتلي الناتج.

عايزين نتأكد إن الـ StorageClass الافتراضية موجودة، وإن الـ PVC الجديدة اتربطت فعلًا بالـ PV قبل ما نختبر استمرار البيانات. لو الـ PVC فضلت `Pending`، هنشخّص السبب بدل ما نفترض إن كل حاجة شغالة.


### نقطة مهمة في الـ StorageClass عندك

الـ StorageClass الافتراضية عندك هي:

```
NAME:                 standard
PROVISIONER:          k8s.io/minikube-hostpath
RECLAIMPOLICY:        Delete
VOLUMEBINDINGMODE:    Immediate
ALLOWVOLUMEEXPANSION: false
```

ده معناه إن التخزين هنا معمول باستخدام آلية `hostPath` الخاصة بـ Minikube، مش CSI Driver لتخزين سحابي زي AWS EBS.

وخد بالك من نقطتين:

- `Delete`: لو حذفت الـ PVC، فالـ PV الديناميكي المرتبط بيها هيُحذف وفقًا لسياسة الـ reclaim، والبيانات المرتبطة به ممكن تُحذف كمان.
    
- `Immediate`: محاولة تجهيز وربط التخزين بتحصل بمجرد إنشاء الـ PVC، مش بالضرورة عند جدولة الـ Pod.
    

أما الـ PV اليدوي عندك `storage-lab-pv` فسياسة الاحتفاظ بتاعته `Retain`، وده مختلف عن الـ PV الديناميكي.

