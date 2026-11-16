## Lab 6 — `Immediate` vs `WaitForFirstConsumer`

### 1. راجع الـ StorageClass الحالية

إنت عندك بالفعل:

```
standard
  PROVISIONER:        k8s.io/minikube-hostpath
  VOLUMEBINDINGMODE:  Immediate
```

مع `Immediate`، Kubernetes بيبدأ عملية توفير وربط التخزين بمجرد إنشاء الـ PVC، من غير ما يستنى الـ Pod المستهلك يتحدد مكان تشغيله.

أما `WaitForFirstConsumer`، فبيأجل عملية الـ provisioning والـ binding لحد ما يتحدد الـ Pod اللي هيستخدم التخزين، بحيث يقدر Kubernetes يراعي متطلبات الجدولة.

### 2. أنشئ StorageClass جديدة للتجربة

اعمل ملف `wffc-storageclass.yaml`:

```
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: wffc-lab
provisioner: k8s.io/minikube-hostpath
reclaimPolicy: Delete
volumeBindingMode: WaitForFirstConsumer
```

طبّقها:

```
kubectl apply -f wffc-storageclass.yaml
kubectl get storageclass wffc-lab -o yaml
```


```bash
puppexuser@platform-devs-servers:~/k8s/storage$ touch wffc-storageclass.yaml
puppexuser@platform-devs-servers:~/k8s/storage$ vim wffc-storageclass.yaml
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f wffc-storageclass.yaml
storageclass.storage.k8s.io/wffc-lab created


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get storageclass wffc-lab -o yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  annotations:
    kubectl.kubernetes.io/last-applied-configuration: |
      {"apiVersion":"storage.k8s.io/v1","kind":"StorageClass","metadata":{"annotations":{},"name":"wffc-lab"},"provisioner":"k8s.io/minikube-hostpath","reclaimPolicy":"Delete","volumeBindingMode":"WaitForFirstConsumer"}
  creationTimestamp: "2026-10-16T21:52:43Z"
  name: wffc-lab
  resourceVersion: "2506724"
  uid: bf91580f-4c17-4a6d-8efb-c4e961e7dfc0
provisioner: k8s.io/minikube-hostpath
reclaimPolicy: Delete
volumeBindingMode: WaitForFirstConsumer
```
مهم: إحنا أنشأنا StorageClass إضافية، وماغيّرنـاش الـ Default StorageClass الموجودة عندك.


```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get storageclasses.storage.k8s.io 
NAME                 PROVISIONER                RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   k8s.io/minikube-hostpath   Delete          Immediate              false                  32d
wffc-lab             k8s.io/minikube-hostpath   Delete          WaitForFirstConsumer   false                  15h
```
### 3. أنشئ PVC من غير Pod

اعمل ملف `wffc-pvc.yaml`:

```
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: wffc-lab-pvc
spec:
  storageClassName: wffc-lab
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

ثم نفّذ:

```
kubectl apply -f wffc-pvc.yaml
kubectl get pvc wffc-lab-pvc
kubectl describe pvc wffc-lab-pvc
```

المتوقع مع دعم الـ Provisioner للـ delayed binding إن حالة الـ PVC تفضل `Pending`، وتلاقي Event يشير إلى إنها مستنية الـ consumer.

لو فضلت `Pending`، ده طبيعي في التجربة دي؛ ما تحاولش تصلحها يدويًا.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ touch wffc-pvc.yaml
puppexuser@platform-devs-servers:~/k8s/storage$ vim wffc-pvc.yaml 
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f wffc-pvc.yaml
persistentvolumeclaim/wffc-lab-pvc created


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pvc wffc-lab-pvc 
NAME           STATUS    VOLUME   CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
wffc-lab-pvc   Pending                                      wffc-lab       <unset>                 12s



puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pvc wffc-lab-pvc 
Name:          wffc-lab-pvc
Namespace:     default
StorageClass:  wffc-lab
Status:        Pending
Volume:        
Labels:        <none>
Annotations:   <none>
Finalizers:    [kubernetes.io/pvc-protection]
Capacity:      
Access Modes:  
VolumeMode:    Filesystem
Used By:       <none>
Events:
  Type    Reason                Age                From                         Message
  ----    ------                ----               ----                         -------
  Normal  WaitForFirstConsumer  10s (x3 over 30s)  persistentvolume-controller  waiting for first consumer to be created before binding
```

### 4. أنشئ Pod يستخدم الـ PVC

اعمل ملف `wffc-pod.yaml`:

```
apiVersion: v1
kind: Pod
metadata:
  name: wffc-lab-pod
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
```

طبّقه وراقب الحالتين:

```
kubectl apply -f wffc-pod.yaml
kubectl get pod wffc-lab-pod -w
```

في Terminal تاني:

```
kubectl get pvc wffc-lab-pvc -w
```



> [!problem]


```bash
puppexuser@platform-devs-servers:~/k8s/storage$ touch wffc-pod.yaml
puppexuser@platform-devs-servers:~/k8s/storage$ vim wffc-pod.yaml
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f wffc-pod.yaml 
pod/wffc-lab-pod created
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pod wffc-lab-pod -w
NAME           READY   STATUS    RESTARTS   AGE
wffc-lab-pod   0/1     Pending   0          13s
^C
```

```bash
puppexuser@platform-devs-servers:~$ kubectl get pvc wffc-lab-pvc -w
NAME           STATUS    VOLUME   CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
wffc-lab-pvc   Pending                                      wffc-lab       <unset>                 2m22s

```

> [!answer]

تمام، اللي حصل ده مهم جدًا في اللاب، ومش معناه إنك كتبت الـ YAML غلط بالضرورة.

قبل إنشاء الـ Pod، الـ PVC كان `Pending`، وده السلوك المتوقع مع `WaitForFirstConsumer`: Kubernetes بيأجّل ربط الـ PVC بالـ PV لحد ما يكون فيه Pod بيستخدمه ويتحدد له Node مناسب.

لكن بعد إنشاء `wffc-lab-pod`، فضل هو كمان `Pending`. دلوقتي محتاجين نعرف هل المشكلة في الـ StorageClass والـ provisioner، ولا في جدولة الـ Pod أو تحميل الـ image. ما نحذفش أي موارد ولا نغيّر الإعدادات قبل ما نعرف السبب من الـ Events.

## الخطوة التالية: هات الـ Events

نفّذ الأوامر دي بالترتيب وابعتلي الناتج:

```
kubectl describe pvc wffc-lab-pvc
```

وبعده:

```
kubectl describe pod wffc-lab-pod
```

فيه احتمال مهم لازم نتحقق منه: الـ Minikube provisioner الافتراضي `k8s.io/minikube-hostpath` ممكن ما يدعمش سيناريو `WaitForFirstConsumer` بشكل صحيح بسبب صلاحيات الوصول لمعلومات الـ Nodes. فيه حالة موثقة ظهر فيها الخطأ:

`cannot get resource "nodes" ... is forbidden`

وده احتمال، مش تشخيص نهائي لحالتك لحد ما نشوف الـ Events.


لو ظهر الخطأ ده، هنصلح اللاب أو نستخدم provisioner مناسب يدعم الـ delayed binding، بدل ما نغيّر الـ StorageClass عشوائيًا. ولو ظهر سبب مختلف، هنتعامل معاه حسب الناتج.

ما تحذفش الـ PVC أو الـ Pod دلوقتي. ابعتلي ناتج الأمرين، ونحدد الخطوة اللي بعدها.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pvc wffc-lab-pvc
Name:          wffc-lab-pvc
Namespace:     default
StorageClass:  wffc-lab
Status:        Pending
Volume:        
Labels:        <none>
Annotations:   volume.beta.kubernetes.io/storage-provisioner: k8s.io/minikube-hostpath
               volume.kubernetes.io/selected-node: minikube
               volume.kubernetes.io/storage-provisioner: k8s.io/minikube-hostpath
Finalizers:    [kubernetes.io/pvc-protection]
Capacity:      
Access Modes:  
VolumeMode:    Filesystem
Used By:       wffc-lab-pod
Events:
  Type     Reason                Age                    From                                                                    Message
  ----     ------                ----                   ----                                                                    -------
  Normal   WaitForFirstConsumer  5m58s (x8 over 7m33s)  persistentvolume-controller                                             waiting for first consumer to be created before binding
  Warning  ProvisioningFailed    2m6s (x5 over 5m51s)   k8s.io/minikube-hostpath_minikube_81be38d8-4d13-40b4-a8ef-6690b002e5e7  failed to get target node: nodes "minikube" is forbidden: User "system:serviceaccount:kube-system:storage-provisioner" cannot get resource "nodes" in API group "" at the cluster scope
  Normal   ExternalProvisioning  103s (x18 over 5m51s)  persistentvolume-controller                                             Waiting for a volume to be created either by the external provisioner 'k8s.io/minikube-hostpath' or manually by the system administrator. If volume creation is delayed, please verify that the provisioner is running and correctly registered.
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pod wffc-lab-pod
Name:               wffc-lab-pod
Namespace:          default
Priority:           0
Service Account:    default
Node:               <none>
Labels:             <none>
Annotations:        <none>
Status:             Pending
IP:                 
IPs:                <none>
NominatedNodeName:  minikube
Containers:
  app:
    Image:      busybox:1.36
    Port:       <none>
    Host Port:  <none>
    Command:
      sh
      -c
      sleep 36000
    Environment:  <none>
    Mounts:
      /data from data (rw)
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-s4vhf (ro)
Volumes:
  data:
    Type:       PersistentVolumeClaim (a reference to a PersistentVolumeClaim in the same namespace)
    ClaimName:  wffc-lab-pvc
    ReadOnly:   false
  kube-api-access-s4vhf:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:                      <none>
```

ممتاز، كده وصلنا للسبب الحقيقي، وده مثال عملي مهم في Kubernetes troubleshooting.

## 1. تشخيص المشكلة

الـ PVC وضّح الخطأ الأساسي:

```
ProvisioningFailed:
failed to get target node: nodes "minikube" is forbidden

User "system:serviceaccount:kube-system:storage-provisioner"
cannot get resource "nodes"
```

يعني إيه؟

- الـ `WaitForFirstConsumer` اشتغل بالفعل؛ والدليل ظهور `volume.kubernetes.io/selected-node: minikube`.
    
- الـ Scheduler اختار الـ Node `minikube` مبدئيًا للـ Pod.
    
- الـ `minikube-hostpath` provisioner حاول يقرأ بيانات الـ Node لإنشاء الـ Volume، لكن Kubernetes رفض بسبب صلاحيات RBAC.
    
- إنشاء الـ Volume فشل، وبالتالي الـ PVC فضلت `Pending` والـ Pod ما اشتغلتش.
    

إذًا المشكلة مش في الـ YAML اللي كتبته، لكن في الصلاحيات بين الـ provisioner والـ Kubernetes API.

## 2. نتحقق من صلاحيات الـ ServiceAccount

نفّذ الأمر ده:

```
kubectl auth can-i get nodes \
  --as=system:serviceaccount:kube-system:storage-provisioner
```

المتوقع في حالتك:

```
no
```

وبعده نفّذ:

```
kubectl get clusterrole,clusterrolebinding | grep -i storage
```

ابعتلي الناتج من الأمرين.

## 3. ليه مش هنعمل `cluster-admin` وخلاص؟

لأن ده هيمنح الـ ServiceAccount صلاحيات واسعة جدًا وغير ضرورية. الأفضل نحدد الـ RBAC الناقص ونعالج أقل صلاحية لازمة، أو نستخدم StorageClass/Provisioner مناسبًا للـ delayed binding.

هدفنا مش بس نخلي الـ Pod تشتغل؛ هدفنا نفهم دورة العمل:

`Pod Scheduling → Selected Node → Volume Provisioning → PVC Bound → Pod Running`

ملاحظة: بما إن عندك Node واحدة في Minikube، فاللاب بيوضح توقيت الـ Binding ومشكلة الصلاحيات، لكنه مش هيُظهر فائدة اختيار مكان الـ Volume بين Nodes متعددة.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl auth can-i get nodes \
  --as=system:serviceaccount:kube-system:storage-provisioner
Warning: resource 'nodes' is not namespace scoped

no
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get clusterrole,clusterrolebinding | grep -i storage
clusterrole.rbac.authorization.k8s.io/system:controller:storage-version-migrator-controller                   2026-09-14T14:08:40Z
clusterrolebinding.rbac.authorization.k8s.io/storage-provisioner                                                     ClusterRole/system:persistent-volume-provisioner                                    32d
clusterrolebinding.rbac.authorization.k8s.io/system:controller:storage-version-migrator-controller                   ClusterRole/system:controller:storage-version-migrator-controller                   32d
```


تمام، النتائج أكدت إن المشكلة في صلاحيات الـ RBAC، وعندنا معلومة إضافية مهمة:

- الـ ServiceAccount `storage-provisioner` لا يملك صلاحية `get nodes`.
    
- فيه بالفعل `ClusterRoleBinding` اسمه `storage-provisioner` بيربطه بالـ `ClusterRole/system:persistent-volume-provisioner`، لكن الربط الحالي مش كافي لحالة الـ provisioner دي.
    

بدل ما نمنحه `cluster-admin`، خلينا نعرف الصلاحيات الموجودة حاليًا ونحدد أقل تعديل مطلوب.

## الخطوة التالية

نفّذ الأمرين دول:

```
kubectl describe clusterrole system:persistent-volume-provisioner
```

```
kubectl describe clusterrolebinding storage-provisioner
```

الأول هيعرض الـ permissions الممنوحة، والثاني هيعرض الـ ServiceAccount المرتبط بالـ Role.

ابعتلي الناتج، وبعدها نقرر هل نحتاج تعديل RBAC محدودًا أم الأفضل تغيير طريقة تنفيذ اللاب. مش هنغيّر صلاحيات الكلاستر قبل ما نتأكد من السبب والتعديل المناسب.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe clusterrole system:persistent-volume-provisioner
Name:         system:persistent-volume-provisioner
Labels:       kubernetes.io/bootstrapping=rbac-defaults
Annotations:  rbac.authorization.kubernetes.io/autoupdate: true
PolicyRule:
  Resources                      Non-Resource URLs  Resource Names  Verbs
  ---------                      -----------------  --------------  -----
  persistentvolumes              []                 []              [create delete get list watch]
  events.events.k8s.io           []                 []              [create patch update]
  persistentvolumeclaims         []                 []              [get list update watch]
  storageclasses.storage.k8s.io  []                 []              [get list watch]
  events                         []                 []              [watch create patch update]


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe clusterrolebinding storage-provisioner
Name:         storage-provisioner
Labels:       addonmanager.kubernetes.io/mode=EnsureExists
Annotations:  <none>
Role:
  Kind:  ClusterRole
  Name:  system:persistent-volume-provisioner
Subjects:
  Kind            Name                 Namespace
  ----            ----                 ---------
  ServiceAccount  storage-provisioner  kube-system
```

ممتاز. كده فهمنا المشكلة بدقة، وفيه نقطة مهمة لمهندس DevOps: وجود `ClusterRoleBinding` لا يعني إن الـ ServiceAccount عنده كل الصلاحيات اللي يحتاجها؛ الصلاحيات الفعلية بتتحدد من الـ Rules الموجودة في الـ ClusterRole.

الـ Role الحالي بيسمح بإنشاء وإدارة الـ PVs وقراءة الـ PVCs والـ StorageClasses، لكنه لا يسمح بقراءة الـ Nodes. وده متوافق مع الخطأ اللي ظهر في الـ Events.

خلينا نفهم دلالة المخرجات نفسها، لأن هنا فيه فرق مهم بين اكتشاف المشكلة، وإصلاح الصلاحية، والتأكد إن المشكلة اتحلت بالكامل.

## 1. إيه اللي أثبتته المخرجات الأصلية؟

من الأمر:

```
kubectl describe clusterrole system:persistent-volume-provisioner
```

ظهر إن الصلاحيات الممنوحة للـ Role تشمل:

```
persistentvolumes              [create delete get list watch]
persistentvolumeclaims         [get list update watch]
storageclasses.storage.k8s.io  [get list watch]
```

لكن مفيش Rule للـ `nodes`.

ده معناه إن الـ Role بيسمح للـ provisioner بإدارة الـ PersistentVolumes وقراءة الـ PVCs والـ StorageClasses، لكنه مش بيمنحه صلاحية قراءة الـ Nodes.

ومن الأمر:

```
kubectl describe clusterrolebinding storage-provisioner
```

عرفنا إن الـ Binding بيربط الـ Role ده بالـ ServiceAccount:

```
ServiceAccount  storage-provisioner  kube-system
```

إذن الـ Binding موجود بالفعل، لكن الـ Role المرتبط به لا يحتوي على الصلاحية المطلوبة.

وده يفسر خطأ الـ PVC:

```
cannot get resource "nodes"
```

الخطأ هنا دليل مباشر على إن العملية المطلوبة مرفوضة بسبب الصلاحيات، مش مجرد تخمين بناءً على الـ YAML.



## الخطوة التالية: نضيف أقل صلاحية لازمة

في اللاب ده، الـ provisioner محتاج `get` على الـ Nodes. هنضيف Role منفصل ومحدود بدل تعديل الـ ClusterRole الافتراضي `system:persistent-volume-provisioner`.

أنشئ الملف:

```
cat > wffc-node-reader-rbac.yaml <<'EOF'
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: wffc-storage-node-reader
rules:
  - apiGroups: [""]
    resources: ["nodes"]
    verbs: ["get"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: wffc-storage-node-reader
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: wffc-storage-node-reader
subjects:
  - kind: ServiceAccount
    name: storage-provisioner
    namespace: kube-system
EOF
```

قبل تطبيق الملف: لاحظ إن ده تعديل على صلاحيات الكلاستر، وهيمنح الـ `storage-provisioner` صلاحية قراءة تفاصيل أي Node بالاسم. ده أضيق من `cluster-admin`، لكنه تعديل على بيئة Minikube نفسها، مش مجرد إعداد محلي للـ Pod.

طبّقه على بيئة اللاب:

```
kubectl apply -f wffc-node-reader-rbac.yaml
```

وتأكد من الصلاحية:

```
kubectl auth can-i get nodes \
  --as=system:serviceaccount:kube-system:storage-provisioner
```

المفروض النتيجة تكون:

```
yes
```

بعدها افحص الموارد الحالية:

```
kubectl get pvc wffc-lab-pvc
kubectl get pod wffc-lab-pod
kubectl get events --sort-by=.lastTimestamp | tail -15
```

ابعتلي الناتج. هنشوف هل الـ provisioner هيعيد المحاولة تلقائيًا ويحوّل الـ PVC إلى `Bound`، ولا فيه عائق إضافي محتاج معالجة.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f wffc-node-reader-rbac.yaml
clusterrole.rbac.authorization.k8s.io/wffc-storage-node-reader created
clusterrolebinding.rbac.authorization.k8s.io/wffc-storage-node-reader created
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl auth can-i get nodes \
  --as=system:serviceaccount:kube-system:storage-provisioner
Warning: resource 'nodes' is not namespace scoped
yes


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pvc wffc-lab-pvc
NAME           STATUS    VOLUME   CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
wffc-lab-pvc   Pending                                      wffc-lab       <unset>                 23m


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pod wffc-lab-pod
NAME           READY   STATUS    RESTARTS   AGE
wffc-lab-pod   0/1     Pending   0          21m


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get events --sort-by=.lastTimestamp | tail -15
LAST SEEN   TYPE      REASON                 OBJECT                               MESSAGE
11m         Warning   FailedScheduling       pod/wffc-lab-pod                     running PreBind plugin "VolumeBinding": binding volumes: context deadline exceeded
90s         Warning   FailedScheduling       pod/wffc-lab-pod                     running PreBind plugin "VolumeBinding": binding volumes: context deadline exceeded
21m         Normal    WaitForFirstConsumer   persistentvolumeclaim/wffc-lab-pvc   waiting for first consumer to be created before binding
5m47s       Warning   ProvisioningFailed     persistentvolumeclaim/wffc-lab-pvc   failed to get target node: nodes "minikube" is forbidden: User "system:serviceaccount:kube-system:storage-provisioner" cannot get resource "nodes" in API group "" at the cluster scope
4m45s       Normal    Pulled                 pod/storage-persistent-lab           Container image "busybox:1.36" already present on machine and can be accessed by the pod
4m45s       Normal    Created                pod/storage-persistent-lab           Container created
4m45s       Normal    Started                pod/storage-persistent-lab           Container started
3m9s        Normal    ExternalProvisioning   persistentvolumeclaim/wffc-lab-pvc   Waiting for a volume to be created either by the external provisioner 'k8s.io/minikube-hostpath' or manually by the system administrator. If volume creation is delayed, please verify that the provisioner is running and correctly registered.
```

## 2. إيه اللي أثبتته المخرجات الجديدة؟

بعد ما أنشأنا الـ ClusterRole والـ ClusterRoleBinding الإضافيين، نفّذت:

```
kubectl auth can-i get nodes \
  --as=system:serviceaccount:kube-system:storage-provisioner
```

والنتيجة:

```
yes
```

ده يثبت إن Kubernetes RBAC دلوقتي بيسمح للهوية دي بعملية `get nodes`.

لكن لاحظ إن النتيجة دي لا تثبت إن الـ provisioner نجح بالفعل في إنشاء الـ Volume؛ هي بتختبر الصلاحية فقط.

أما:

```
wffc-lab-pvc   Pending
wffc-lab-pod   Pending
```

فده معناه إن المشكلة لسه ما اتحلتش بالكامل من منظور الـ workload.

وفي الـ Events عندنا:

```
ProvisioningFailed ... nodes "minikube" is forbidden
```

و:

```
FailedScheduling ... VolumeBinding: binding volumes:
context deadline exceeded
```

الرسالة الأولى ممكن تكون من محاولة سابقة قبل تعديل الصلاحيات؛ لازم نفحص الـ Events الجديدة عشان نعرف هل الخطأ اختفى. والرسالة الثانية معناها إن عملية ربط الـ Volume ما اكتملتش في الوقت المتاح للمحاولة.

## 3. نتحقق من حالة الـ provisioner بعد التعديل

نفّذ الأوامر دي:

```bash
puppexuser@platform-devs-servers:~$ kubectl describe pvc wffc-lab-pvc
Name:          wffc-lab-pvc
Namespace:     default
StorageClass:  wffc-lab
Status:        Bound
Volume:        pvc-10a50136-1c16-4ed1-9c8c-e6b49bbd0244
Labels:        <none>
Annotations:   pv.kubernetes.io/bind-completed: yes
               pv.kubernetes.io/bound-by-controller: yes
               volume.beta.kubernetes.io/storage-provisioner: k8s.io/minikube-hostpath
               volume.kubernetes.io/selected-node: minikube
               volume.kubernetes.io/storage-provisioner: k8s.io/minikube-hostpath
Finalizers:    [kubernetes.io/pvc-protection]
Capacity:      1Gi
Access Modes:  RWO
VolumeMode:    Filesystem
Used By:       wffc-lab-pod
Conditions:
  Type     Status  LastProbeTime                     LastTransitionTime                Reason        Message
  ----     ------  -----------------                 ------------------                ------        -------
  Unused   False   Mon, 01 Jan 0001 00:00:00 +0000   Sat, 17 Oct 2026 13:38:16 +0000   PodUsingPVC   A pod is currently referencing this PVC
Events:    <none>
```

ثم:

```
puppexuser@platform-devs-servers:~$ kubectl get pods -n kube-system | grep storage-provisioner
storage-provisioner                1/1     Running   2 (32d ago)   33d
```

لو ظهر Pod للـ provisioner، هات الـ Logs بتاعته:

```
puppexuser@platform-devs-servers:~$ kubectl logs -n kube-system \
  -l addonmanager.kubernetes.io/mode=EnsureExists \
  --tail=50
No resources found in kube-system namespace.
```


```bash
puppexuser@platform-devs-servers:~$ kubectl get pod wffc-lab-pod -o wide
NAME           READY   STATUS    RESTARTS   AGE     IP            NODE       NOMINATED NODE   READINESS GATES
wffc-lab-pod   1/1     Running   0          5h54m   10.244.0.44   minikube   <none>           <none>
```

لو الأمر الأخير لم يُرجع Logs للـ provisioner، ما تقلقش؛ ابعتلي ناتج الأمر الثاني، وهنستخدم اسم الـ Pod الفعلي للوصول للـ Logs.

الخلاصة التعليمية: وجود `ClusterRoleBinding` يربط هويةً بـ `ClusterRole`، لكنه لا يضيف صلاحيات غير موجودة في قواعد الـ Role. وإضافة الصلاحية المطلوبة خطوة أولى؛ لازم بعدها نتحقق من الـ provisioning والـ binding الفعليين، مش نكتفي بنتيجة `yes`.





----








بعد ما الـ Pod يبقى `Running` والـ PVC تبقى `Bound`، اكتب ملفًا للتأكد من استخدام التخزين:

```
kubectl exec wffc-lab-pod -- sh -c \
  'echo "wait-for-first-consumer-works" > /data/test.txt'

kubectl exec wffc-lab-pod -- cat /data/test.txt
```


```bash
puppexuser@platform-devs-servers:~$ kubectl exec wffc-lab-pod -- cat /data/test.txt
wait-for-first-consumer-works
```
### 5. ابعتلي نتائج التجربة

نفّذ الأمرين دول بعد إنشاء الـ PVC وقبل إنشاء الـ Pod:

```
kubectl get pvc wffc-lab-pvc
kubectl describe pvc wffc-lab-pvc
```

وبعد إنشاء الـ Pod:

```
kubectl get pod wffc-lab-pod
kubectl get pvc wffc-lab-pvc
kubectl get pv
```

هنقارن النتائج مع بعض. وبما إن الـ Cluster عندك فيه Node واحدة فقط، التجربة هتوضح توقيت الـ binding، لكن مش هتثبت وحدها ميزة اختيار الـ Node الأنسب؛ دي بتبان بشكل أوضح في Cluster متعدد الـ Nodes.


تمام، كده أنهينا Lab 6: `Immediate` vs `WaitForFirstConsumer` بنجاح، وعالجنا مشكلة حقيقية في Kubernetes RBAC أثناء التنفيذ.

## ملخص اللاب 6

|المفهوم|اللي اتعلمناه عمليًا|
|---|---|
|`Immediate`|الـ provisioning والـ binding بيبدأوا بمجرد إنشاء الـ PVC.|
|`WaitForFirstConsumer`|تأجيل الـ binding والـ provisioning لحد ما يكون فيه Pod مستهلك للتخزين، ويتحدد الـ Node المناسب.|
|`ServiceAccount`|الهوية اللي بيستخدمها الـ provisioner للتعامل مع Kubernetes API.|
|`ClusterRole`|بيحدد العمليات والموارد المسموح للهوية تتعامل معاها.|
|`ClusterRoleBinding`|بيربط الـ `ClusterRole` بهوية على مستوى الكلاستر.|
|`kubectl auth can-i`|أداة للتحقق من صلاحية عملية معينة.|
|`PVC Bound`|تأكيد إن الـ PVC اتربطت بـ PV، لكنه مش ضمان إن التطبيق شغال.|

أهم مشكلة حلّيناها: الـ `storage-provisioner` كان يفتقد صلاحية `get nodes`، فأضفنا `ClusterRole` و`ClusterRoleBinding` منفصلين بصلاحية محدودة بدل منحه `cluster-admin`.