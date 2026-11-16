
## Lab 5 — اختبار `Retain` و`Delete`

### 1. أنشئ PVC تجريبية بسياسة `Retain`

اعمل ملف `retain-pvc.yaml`:

```
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: retain-lab-pvc
spec:
  storageClassName: standard
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

طبّقها:

```
kubectl apply -f retain-pvc.yaml
kubectl get pvc retain-lab-pvc
kubectl get pv
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f retain-pvc.yaml 
persistentvolumeclaim/retain-lab-pvc created


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pvc retain-lab-pvc 
NAME             STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
retain-lab-pvc   Bound    pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            standard       <unset>                 9s


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                         STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            Delete           Bound    default/dynamic-storage-pvc   standard       <unset>                          25m
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            Delete           Bound    default/retain-lab-pvc        standard       <unset>                          11s
storage-lab-pv                             1Gi        RWO            Retain           Bound    default/storage-lab-pvc       manual         <unset>                          73m

```


لما تبقى `Bound`، اعرف اسم الـ PV الجديد:

```
kubectl get pvc retain-lab-pvc \
  -o jsonpath='{.spec.volumeName}{"\n"}'
```


```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pvc retain-lab-pvc \
  -o jsonpath='{.spec.volumeName}{"\n"}'
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
```


### 2. غيّر سياسة الـ PV الجديد إلى `Retain`

استبدل `PV_NAME` باسم الـ PV اللي ظهر عندك:

```
kubectl patch pv PV_NAME \
  -p '{"spec":{"persistentVolumeReclaimPolicy":"Retain"}}'
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl patch pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be \                                             
  -p '{"spec":{"persistentVolumeReclaimPolicy":"Retain"}}'
persistentvolume/pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be patched
```

وتأكد:

```
kubectl get pv PV_NAME
```

لازم تشوف `Retain` في عمود `RECLAIM POLICY`.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                    STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            Retain           Bound    default/retain-lab-pvc   standard       <unset>                          2m17s
```
### 3. اكتب بيانات داخل الـ Volume

اعمل ملف `retain-pod.yaml`:

```
apiVersion: v1
kind: Pod
metadata:
  name: retain-lab-pod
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
        claimName: retain-lab-pvc
```

ثم نفّذ:

```
kubectl apply -f retain-pod.yaml
kubectl get pod retain-lab-pod
```

بعد ما يبقى `Running`:

```
kubectl exec retain-lab-pod -- sh -c \
  'echo "retain-policy-test" > /data/test.txt'

kubectl exec retain-lab-pod -- cat /data/test.txt
```

### 4. احذف الـ Pod والـ PVC

بعد ما تتأكد إن الملف اتكتب، نفّذ:

```
kubectl delete pod retain-lab-pod
kubectl delete pvc retain-lab-pvc
kubectl get pv
```

المتوقع إن الـ PV يتحول إلى `Released` بدل ما يُحذف، لأن سياسته `Retain`.

خد بالك: `Retain` مش معناها إن الـ PVC القديمة تفضل قابلة للاستخدام بعد حذفها؛ معناها إن Kubernetes يحتفظ بمورد التخزين والبيانات بدل حذفهما تلقائيًا. وإعادة استخدام الـ PV بعد كده تحتاج خطوات تنظيف وإعادة تجهيز.

نفّذ لحد الخطوة الرابعة، وابعتلي ناتج `kubectl get pv`. بعدها هنفهم إزاي نستعيد الـ Volume المحتفظ بيه، وليه الـ PV ممكن يفضل `Released` حتى بعد حذف الـ PVC.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f retain-pod.yaml 
pod/retain-lab-pod created

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pod retain-lab-pod 
NAME             READY   STATUS    RESTARTS   AGE
retain-lab-pod   1/1     Running   0          7s


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec retain-lab-pod -- sh -c \
  'echo "retain-policy-test" > /data/test.txt'


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec retain-lab-pod -- cat /data/test.txt
retain-policy-test


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl delete pod retain-lab-pod 
pod "retain-lab-pod" deleted from default namespace


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl delete pvc retain-lab-pvc 
persistentvolumeclaim "retain-lab-pvc" deleted from default namespace

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS     CLAIM                         STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            Delete           Bound      default/dynamic-storage-pvc   standard       <unset>                          30m
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            Retain           Released   default/retain-lab-pvc        standard       <unset>                          4m51s
storage-lab-pv                             1Gi        RWO            Retain           Bound      default/storage-lab-pvc       manual         <unset>                          78m
```


ممتاز جدًا. التجربة نجحت بالضبط زي ما توقعنا، والنتيجة دي مهمة لأنها بتوضح الفرق بين حذف الـ PVC وحذف البيانات نفسها.

عندك دلوقتي:

```
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi   Retain   Released
```

## 1. ليه الـ PV بقت `Released`؟

لأنك نفذت الخطوات دي بالترتيب:

1. أنشأت PVC، والـ Dynamic Provisioner جهّز PV تلقائيًا.
    
2. غيّرت `persistentVolumeReclaimPolicy` إلى `Retain`.
    
3. كتبت `retain-policy-test` داخل الـ Volume.
    
4. حذفت الـ Pod ثم الـ PVC.
    
5. Kubernetes احتفظ بالـ PV بدل ما يحذفها، لكن الـ PV لسه مرتبطة بمطالبة PVC القديمة في بياناتها.
    

الفرق بين الحالات:

|الحالة|معناها|
|---|---|
|`Available`|الـ PV جاهزة للربط بطلب جديد.|
|`Bound`|الـ PV مرتبطة بـ PVC.|
|`Released`|الـ PVC السابقة اتحذفت، لكن الـ PV لسه محتفظة بمرجع المطالبة القديمة.|
|`Failed`|حصلت مشكلة أثناء معالجة الـ Volume.|

مهم: حالة `Released` لا تعني أن البيانات فُقدت، لكنها لا تضمن وحدها أن البيانات سليمة أو أن استعادة الـ Volume جاهزة للاستخدام.

## 2. نتحقق هل البيانات لسه موجودة

بما إن الـ PV عندك مبنية على `k8s.io/minikube-hostpath`، نحتاج نعرف مسار التخزين الفعلي قبل أي محاولة لاستعادته.

نفّذ:

```
kubectl describe pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
Name:            pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
Labels:          <none>
Annotations:     hostPathProvisionerIdentity: b8415579-7350-43a7-b161-d0e51e335994
                 pv.kubernetes.io/provisioned-by: k8s.io/minikube-hostpath
Finalizers:      [kubernetes.io/pv-protection]
StorageClass:    standard
Status:          Released
Claim:           default/retain-lab-pvc
Reclaim Policy:  Retain
Access Modes:    RWO
VolumeMode:      Filesystem
Capacity:        1Gi
Node Affinity:   <none>
Message:         
Source:
    Type:          HostPath (bare host directory volume)
    Path:          /tmp/hostpath-provisioner/default/retain-lab-pvc
    HostPathType:  
Events:            <none>
```


ودوّر على قسم `Source`، أو نفّذ:

```
kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be -o yaml
```

عايزين نعرف هل المصدر `hostPath`، وإيه المسار المسجل فيه.

ما تحذفش الـ PV وما تعملش `patch` إضافي دلوقتي؛ لأننا عايزين نستعيد التخزين نفسه ونختبر البيانات، مش مجرد نخلي الحالة `Available`.

## 3. الدرس الأهم

- `Delete` و`Retain` هما سياستا تعامل مع الـ PV بعد حذف الـ PVC.
    
- `Retain` بيحتفظ بمورد التخزين، لكنه مش آلية Backup.
    
- الـ PV اللي حالتها `Released` مش بتُربط تلقائيًا بأي PVC جديدة لمجرد إنها تطلب نفس السعة والـ StorageClass.
    
- في بيئة حقيقية، لازم يكون عندك Backup واختبار Restore، لأن الاحتفاظ بالـ Volume وحده مش ضمان كافي لاسترجاع البيانات.
    

ابعتلي ناتج `kubectl describe pv ...`، والخطوة الجاية هنستكشف مسار البيانات ونستعيد الـ Volume بطريقة صحيحة.


ممتاز. كده وصلنا لتفصيلة مهمة جدًا في فهم الـ Storage Backend.

من ناتج `describe pv` عندك، عرفنا إن الـ Volume ده بيستخدم:

```
Provisioner: k8s.io/minikube-hostpath
Source:      HostPath
Path:        /tmp/hostpath-provisioner/default/retain-lab-pvc
Policy:      Retain
Status:      Released
```

## المسار ده موجود فين بالضبط؟

المسار `/tmp/hostpath-provisioner/default/retain-lab-pvc` موجود على الـ Minikube Node، مش بالضرورة على Ubuntu host نفسه.

وده فرق مهم: لو Minikube شغال باستخدام Docker driver، فالـ Node غالبًا عبارة عن Container، وبالتالي المسار ده موجود داخل بيئة الـ Node.

هنفحص الملف من المكان الصحيح قبل ما نحاول استعادة الـ PV.

## 1. افحص الـ Backend من داخل Minikube

نفّذ:

```
minikube ssh -- \
  'sudo ls -la /tmp/hostpath-provisioner/default/retain-lab-pvc'
```

وبعدين اقرأ الملف مباشرة:

```
minikube ssh -- \
  'sudo cat /tmp/hostpath-provisioner/default/retain-lab-pvc/test.txt'
```

المتوقع إنك تلاقي:

```
retain-policy-test
```

لو ظهر الملف، يبقى أثبتنا إن البيانات ما زالت موجودة في مسار التخزين بعد حذف الـ PVC.

## 2. استكشف الـ PV والـ PVC القديمة

نفّذ:

```
kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be \
  -o jsonpath='{.spec.claimRef}{"\n"}'
```

هتلاحظ إن الـ PV ما زالت تحتفظ بمرجع الـ PVC القديمة `retain-lab-pvc`.

وده أحد أسباب إن Kubernetes ما بيعتبرهاش `Available` تلقائيًا.

## 3. استعادة الـ Volume

مش هنغيّر حالة الـ PV يدويًا قبل ما نتأكد إن الملف موجود. بعد التأكد، هنجهّز PVC جديدة ونربطها بالـ PV الموجودة باستخدام `volumeName`، مع معالجة مرجع الـ Claim القديم بالطريقة المناسبة.

ابدأ بأمري الفحص في الخطوة الأولى وابعتلي الناتج. مش هنحذف الـ PV أو نلمس مسار البيانات؛ هدفنا نتعلم الاستعادة عمليًا ونحافظ على البيانات الموجودة.


```bash
puppexuser@platform-devs-servers:~/k8s/storage$ minikube ssh --  'sudo ls -la /tmp/hostpath-provisioner/default/retain-lab-pvc'
total 12
drwxrwxrwx 2 root root 4096 Oct 16 21:04 .
drwxr-xr-x 4 root root 4096 Oct 16 21:00 ..
-rw-r--r-- 1 root root   19 Oct 16 21:04 test.txt


puppexuser@platform-devs-servers:~/k8s/storage$ minikube ssh -- \
  'sudo cat /tmp/hostpath-provisioner/default/retain-lab-pvc/test.txt'
retain-policy-test


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be \
  -o jsonpath='{.spec.claimRef}{"\n"}'
{"apiVersion":"v1","kind":"PersistentVolumeClaim","name":"retain-lab-pvc","namespace":"default","resourceVersion":"2503855","uid":"c19035aa-03f5-453b-b873-c94d0e8fd4be"}

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv 
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS     CLAIM                         STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            Delete           Bound      default/dynamic-storage-pvc   standard       <unset>                          66m
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            Retain           Released   default/retain-lab-pvc        standard       <unset>                          40m
storage-lab-pv                             1Gi        RWO            Retain           Bound      default/storage-lab-pvc       manual         <unset>                          114m
```



ده سيناريو واقعي في عمليات استعادة التخزين: وجود البيانات وحده مش كفاية؛ لازم كمان نعيد ربط الـ Volume بطريقة صحيحة.

## الخطوة التالية: استعادة الـ PV نفسها

هنستخدم نفس الـ PV الموجودة، وننشئ PVC جديدة باسم مختلف، ونربطها صراحةً بالـ PV باستخدام `volumeName`.

قبل الربط، لازم نزيل `claimRef` القديمة من الـ PV، لكن فقط بعد التأكد إن الـ PVC القديمة اتحذفت فعلًا، وده تحقق عندك بالفعل. هننفذ ده على الـ Volume التجريبية فقط.

### 1. امسح مرجع الـ PVC القديمة

نفّذ الأمر ده على الـ PV التجريبية فقط:

```
kubectl patch pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be \
  --type=merge \
  -p '{"spec":{"claimRef":null}}'
```

وبعدين تحقق:

```
kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
```

المفروض الحالة تبقى `Available`، وسياسة الاحتفاظ تفضل `Retain`.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS     CLAIM                    STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            Retain           Released   default/retain-lab-pvc   standard       <unset>                          42m

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl patch pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be \
  --type=merge \
  -p '{"spec":{"claimRef":null}}'
persistentvolume/pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be patched

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS      CLAIM   STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            Retain           Available           standard       <unset>                          42m
```

### 2. أنشئ PVC جديدة واربطها بالـ PV القديمة

اعمل ملف `recovery-pvc.yaml`:

```
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: recovery-pvc
spec:
  volumeName: pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
  storageClassName: standard
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

طبّقه:

```
kubectl apply -f recovery-pvc.yaml
kubectl get pvc recovery-pvc
kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ touch recovery-pvc.yaml
puppexuser@platform-devs-servers:~/k8s/storage$ vim recovery-pvc.yaml 
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f recovery-pvc.yaml 
persistentvolumeclaim/recovery-pvc created


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pvc recovery-pvc
NAME           STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
recovery-pvc   Bound    pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            standard       <unset>                 7s


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                  STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-c19035aa-03f5-453b-b873-c94d0e8fd4be   1Gi        RWO            Retain           Bound    default/recovery-pvc   standard       <unset>                          45m
```

المفروض الـ PVC الجديدة تبقى `Bound`، والـ PV ترجع `Bound` لكن مع المطالبة الجديدة.

### 3. اختبر استعادة البيانات

اعمل ملف `recovery-pod.yaml`:

```
apiVersion: v1
kind: Pod
metadata:
  name: recovery-pod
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
        claimName: recovery-pvc
```

ثم:

```
kubectl apply -f recovery-pod.yaml
kubectl get pod recovery-pod
```

بعد ما الحالة تبقى `Running`:

```
kubectl exec recovery-pod -- cat /data/test.txt
```

النتيجة المتوقعة:

```
retain-policy-test
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ touch recovery-pod.yaml
puppexuser@platform-devs-servers:~/k8s/storage$ vim recovery-pod.yaml 
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f recovery-pod.yaml
pod/recovery-pod created


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pod recovery-pod
NAME           READY   STATUS    RESTARTS   AGE
recovery-pod   1/1     Running   0          4s


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec recovery-pod -- cat /data/test.txt
retain-policy-test
```


لو ظهرت، يبقى نجحت في استعادة الـ Volume وإعادة ربطها بـ PVC جديدة من غير ما تفقد البيانات.

نفّذ الخطوات بالترتيب، ولو الـ PV ما رجعتش `Available` أو الـ PVC فضلت `Pending`، ابعتلي ناتج `kubectl describe pv` و`kubectl describe pvc recovery-pvc` قبل أي تعديل إضافي.


## إيه اللي أتقنته لحد دلوقتي؟

`emptyDir`

فهمت إن البيانات مرتبطة بعمر الـ Pod، مش بعمر الـ Container.

Static Provisioning

أنشأت PV يدويًا وربطتها بـ PVC.

Dynamic Provisioning

أنشأت PVC وتركت Kubernetes يوفّر PV تلقائيًا.

Reclaim Policies

اختبرت `Delete` و`Retain` عمليًا.

Recovery

استعدت البيانات باستخدام PV موجودة وPVC جديدة.

## الخطوة التالية: StorageClass وVolume Binding

قبل ما نروح للـ CSI وطرق التخزين السحابية، خلينا نختبر مفهومين مهمين:

- `volumeBindingMode: Immediate`
- `volumeBindingMode: WaitForFirstConsumer`
    

الفرق بينهم بيأثر على توقيت تجهيز وربط التخزين، وعلاقته بجدولة الـ Pod ومكان تشغيله.

لكن عندي سؤال واحد قبل ما نبدأ: الـ Minikube عندك شغال باستخدام Docker driver ولا VirtualBox؟

نفّذ:

```
minikube profile list
```

وابعتلي الناتج. ده هيساعدنا نختار تجربة مناسبة لبيئتك، خصوصًا لما نبدأ نتعامل مع الـ Node والـ Storage Backend.





```bash
puppexuser@platform-devs-servers:~/k8s/storage$ minikube profile list
┌──────────┬────────┬────────────┬──────────────┬─────────┬────────┬───────┬────────────────┬────────────────────┐
│ PROFILE  │ DRIVER │  RUNTIME   │      IP      │ VERSION │ STATUS │ NODES │ ACTIVE PROFILE │ ACTIVE KUBECONTEXT │
├──────────┼────────┼────────────┼──────────────┼─────────┼────────┼───────┼────────────────┼────────────────────┤
│ minikube │ docker │ containerd │ 192.168.49.2 │ v1.37.0 │ OK     │ 1     │ *              │ *                  │
└──────────┴────────┴────────────┴──────────────┴─────────┴────────┴───────┴────────────────┴────────────────────┘
```

تمام، كده عرفنا تفاصيل بيئتك:

- Driver: Docker
- Container Runtime: containerd
- Kubernetes: v1.37.0
- Nodes: واحدة فقط
- Minikube IP: `192.168.49.2`
    

وده مهم لأن الـ Minikube Node عندك عبارة عن Container، والـ `hostPath` اللي شفناه قبل كده موجود داخل بيئة الـ Node، مش بالضرورة في نفس المسار على Ubuntu host.

هنكمل بتجربة `Immediate` مقابل `WaitForFirstConsumer`، وهنشوف إزاي توقيت إنشاء وربط التخزين بيتأثر بجدولة الـ Pod.

