تمام، ندخل على Lab 2 — PersistentVolume (PV) وPersistentVolumeClaim (PVC). هنا هنبدأ نفهم إزاي نخلي البيانات تعيش بعد حذف الـ Pod.

## 1. الفكرة اللي هنجربها

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Personal Lab/Screenshot 2026-10-16 at 10.50.13 PM.png]]

في الـ Lab ده هنستخدم `hostPath` داخل Minikube عشان نجهّز PV ثابتًا يدويًا. ده مناسب للتعلّم، لكنه مش اختيار مناسب عادةً لتخزين Production موزّع.

## 2. أنشئ الـ PersistentVolume

أولًا، هنجهّز مجلد داخل الـ Node بتاع Minikube:

```
minikube ssh -- 'sudo mkdir -p /mnt/data/storage-lab'
minikube ssh -- 'sudo chmod 777 /mnt/data/storage-lab'
```

أنشئ ملف `pv.yaml`:

```
apiVersion: v1
kind: PersistentVolume
metadata:
  name: storage-lab-pv
spec:
  capacity:
    storage: 1Gi
  volumeMode: Filesystem
  accessModes:
    - ReadWriteOnce
  persistentVolumeReclaimPolicy: Retain
  storageClassName: manual
  hostPath:
    path: /mnt/data/storage-lab
    type: Directory
```

طبّقه وافحصه:

```
kubectl apply -f pv.yaml
kubectl get pv
kubectl describe pv storage-lab-pv
```

المتوقع إن حالة الـ PV تكون `Available`.


```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f PersistentVolume.yaml 
persistentvolume/storage-lab-pv created
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv
NAME             CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS      CLAIM   STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
storage-lab-pv   1Gi        RWO            Retain           Available           manual         <unset>                          8s
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pv storage-lab-pv 
Name:            storage-lab-pv
Labels:          <none>
Annotations:     <none>
Finalizers:      [kubernetes.io/pv-protection]
StorageClass:    manual
Status:          Available
Claim:           
Reclaim Policy:  Retain
Access Modes:    RWO
VolumeMode:      Filesystem
Capacity:        1Gi
Node Affinity:   <none>
Message:         
Source:
    Type:          HostPath (bare host directory volume)
    Path:          /mnt/data/storage-lab
    HostPathType:  
Events:            <none>
```



## 3. أنشئ الـ PersistentVolumeClaim

أنشئ ملف `pvc.yaml`:

```
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: storage-lab-pvc
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: manual
  resources:
    requests:
      storage: 1Gi
```

ثم:

```
kubectl apply -f pvc.yaml
kubectl get pv,pvc
```

المفروض تلاقي:

- `storage-lab-pv` حالته `Bound`.
- `storage-lab-pvc` حالته `Bound`.
    
لاحظ إننا كتبنا `storageClassName: manual` في الـ PV والـ PVC.

هنا `manual` مجرد اسم بنستخدمه للربط بينهما، ومش لازم يكون فيه StorageClass فعلية بهذا الاسم؛ لأننا بنعمل Static Provisioning، مش Dynamic Provisioning.

لو مفيش StorageClass اسمها `manual`، ومفيش PV مناسبة، غالبًا هتلاقي الـ PVC في `Pending`.

| الإعداد في PVC               | سلوك Kubernetes                      |
| ---------------------------- | ------------------------------------ |
| `storageClassName: manual`   | يطلب Class محددة اسمها `manual`      |
| `storageClassName: standard` | يطلب Class اسمها `standard` تحديدًا  |
| عدم كتابة `storageClassName` | ممكن يستخدم الـ Default StorageClass |
| `storageClassName: ""`       | يطلب عدم استخدام أي StorageClass     |

ليه؟ لأن الـ PVC طلب `1Gi` باستخدام `StorageClass` اسمها `manual`، والـ PV عنده السعة ونوع الوصول المناسبين.

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f PersistentVolumeClaim.yaml 
persistentvolumeclaim/storage-lab-pvc created

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv,pvc
NAME                              CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                     STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
persistentvolume/storage-lab-pv   1Gi        RWO            Retain           Bound    default/storage-lab-pvc   manual         <unset>                          8m3s

NAME                                    STATUS   VOLUME           CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
persistentvolumeclaim/storage-lab-pvc   Bound    storage-lab-pv   1Gi        RWO            manual         <unset>                 11s


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pvc
Name:          storage-lab-pvc
Namespace:     default
StorageClass:  manual
Status:        Bound
Volume:        storage-lab-pv
Labels:        <none>
Annotations:   pv.kubernetes.io/bind-completed: yes
               pv.kubernetes.io/bound-by-controller: yes
Finalizers:    [kubernetes.io/pvc-protection]
Capacity:      1Gi
Access Modes:  RWO
VolumeMode:    Filesystem
Used By:       <none>
Conditions:
  Type     Status  LastProbeTime                     LastTransitionTime                Reason           Message
  ----     ------  -----------------                 ------------------                ------           -------
  Unused   True    Mon, 01 Jan 0001 00:00:00 +0000   Fri, 16 Oct 2026 19:55:15 +0000   NoPodsUsingPVC   No pods are currently referencing this PVC

Events:    <none>


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pv
Name:            storage-lab-pv
Labels:          <none>
Annotations:     pv.kubernetes.io/bound-by-controller: yes
Finalizers:      [kubernetes.io/pv-protection]
StorageClass:    manual
Status:          Bound
Claim:           default/storage-lab-pvc
Reclaim Policy:  Retain
Access Modes:    RWO
VolumeMode:      Filesystem
Capacity:        1Gi
Node Affinity:   <none>
Message:         
Source:
    Type:          HostPath (bare host directory volume)
    Path:          /mnt/data/storage-lab
    HostPathType:  
Events:            <none>
```


## 4. وصّل الـ PVC بالـ Pod

الوضع قبل التوصيل
```bash
puppexuser@platform-devs-servers:~/k8s/storage$ cat emptydir-pod.yaml 
apiVersion: v1
kind: Pod
metadata:
  name: storage-lab
spec:
  containers:
    - name: app
      image: busybox:1.36
      command: ["sh", "-c", "sleep 36000"]
      volumeMounts:
        - name: lab-storage
          mountPath: /data

  volumes:
    - name: lab-storage
      emptyDir: {}
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pod
NAME                                  READY   STATUS    RESTARTS   AGE
mongo-express-7646df995f-lqj4h        1/1     Running   0          25d
mongodb-deployment-7b7d5884bb-lh4kz   1/1     Running   0          25d
storage-lab                           1/1     Running   0          68m
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pod storage-lab 
Name:             storage-lab
Namespace:        default
Priority:         0
Service Account:  default
Node:             minikube/192.168.49.2
Start Time:       Fri, 16 Oct 2026 18:49:03 +0000
Labels:           <none>
Annotations:      <none>
Status:           Running
IP:               10.244.0.37
IPs:
  IP:  10.244.0.37
Containers:
  app:
    Container ID:  containerd://15c9fc25ec87187543b2a14c476948fccbbbd034333c9a2f793efe316f75ccb8
    Image:         busybox:1.36
    Image ID:      docker.io/library/busybox@sha256:73aaf090f3d85aa34ee199857f03fa3a95c8ede2ffd4cc2cdb5b94e566b11662
    Port:          <none>
    Host Port:     <none>
    Command:
      sh
      -c
      sleep 36000
    State:          Running
      Started:      Fri, 16 Oct 2026 18:49:06 +0000
    Ready:          True
    Restart Count:  0
    Environment:    <none>
    Mounts:
      /data from lab-storage (rw)
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-4xnfc (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True 
  Initialized                 True 
  Ready                       True 
  ContainersReady             True 
  PodScheduled                True 
Volumes:
  lab-storage:
    Type:       EmptyDir (a temporary directory that shares a pod's lifetime)
    Medium:     
    SizeLimit:  <unset>
  kube-api-access-4xnfc:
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

أنشئ ملف `pvc-pod.yaml`:

```
apiVersion: v1
kind: Pod
metadata:
  name: storage-persistent-lab
spec:
  containers:
    - name: app
      image: busybox:1.36
      command: ["sh", "-c", "sleep 36000"]
      volumeMounts:
        - name: persistent-storage
          mountPath: /data
  volumes:
    - name: persistent-storage
      persistentVolumeClaim:
        claimName: storage-lab-pvc
```

طبّقه واكتب ملفًا:

```
kubectl apply -f pvc-pod.yaml
kubectl get pod storage-persistent-lab
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pod storage-persistent-lab 
NAME                     READY   STATUS    RESTARTS   AGE
storage-persistent-lab   1/1     Running   0          18s
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl describe pod storage-persistent-lab 
Name:             storage-persistent-lab
Namespace:        default
Priority:         0
Service Account:  default
Node:             minikube/192.168.49.2
Start Time:       Fri, 16 Oct 2026 20:07:58 +0000
Labels:           <none>
Annotations:      <none>
Status:           Running
IP:               10.244.0.38
IPs:
  IP:  10.244.0.38
Containers:
  app:
    Container ID:  containerd://6a47f92613afcb7c3931d4b4a32d6e93317a967d7dce7d4c1202ca309708e655
    Image:         busybox:1.36
    Image ID:      docker.io/library/busybox@sha256:73aaf090f3d85aa34ee199857f03fa3a95c8ede2ffd4cc2cdb5b94e566b11662
    Port:          <none>
    Host Port:     <none>
    Command:
      sh
      -c
      sleep 3600
    State:          Running
      Started:      Fri, 16 Oct 2026 20:07:59 +0000
    Ready:          True
    Restart Count:  0
    Environment:    <none>
    Mounts:
      /data from persistent-storage (rw)
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-7cjrf (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True 
  Initialized                 True 
  Ready                       True 
  ContainersReady             True 
  PodScheduled                True 
Volumes:
  persistent-storage:
    Type:       PersistentVolumeClaim (a reference to a PersistentVolumeClaim in the same namespace)
    ClaimName:  storage-lab-pvc
    ReadOnly:   false
  kube-api-access-7cjrf:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type    Reason     Age    From               Message
  ----    ------     ----   ----               -------
  Normal  Scheduled  3m59s  default-scheduler  Successfully assigned default/storage-persistent-lab to minikube
  Normal  Pulled     3m59s  kubelet            spec.containers{app}: Container image "busybox:1.36" already present on machine and can be accessed by the pod
  Normal  Created    3m59s  kubelet            spec.containers{app}: Container created
  Normal  Started    3m59s  kubelet            spec.containers{app}: Container started
```


لما الحالة تبقى `Running`:

```
kubectl exec storage-persistent-lab -- sh -c \
  'echo "persistent-data-survives-pod" > /data/test.txt'

kubectl exec storage-persistent-lab -- cat /data/test.txt
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec storage-persistent-lab -- sh -c '
echo "persistent-data-survives-pod" > /data/test.txt'
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec storage-persistent-lab -- cat /data/test.txt
persistent-data-survives-pod
```

## 5. الاختبار الأهم: احذف الـ Pod

احذف الـ Pod فقط، وسيب الـ PV والـ PVC موجودين:

```
kubectl delete pod storage-persistent-lab
kubectl apply -f pvc-pod.yaml
```

استنى لحد ما يرجع `Running`، ثم:

```
kubectl exec storage-persistent-lab -- cat /data/test.txt
```

المفروض تظهر:

```
persistent-data-survives-pod
```

```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl delete pod storage-persistent-lab 
pod "storage-persistent-lab" deleted from default namespace


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f pvc-pod.yaml 
pod/storage-persistent-lab created


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pod storage-persistent-lab -w
NAME                     READY   STATUS    RESTARTS   AGE
storage-persistent-lab   1/1     Running   0          12s
^C

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec storage-persistent-lab -- cat /data/test.txt
persistent-data-survives-pod
```

وده الفرق الأساسي عن `emptyDir`: البيانات هنا محفوظة في مسار الـ Node الذي يشير إليه الـ PV، والـ Pod الجديد بيرجع يستخدم نفس التخزين.

ملحوظة مهمة: `Retain` معناها إن حذف الـ PVC لا يحذف البيانات تلقائيًا. والـ PV ممكن يتحول لحالة `Released` بدل `Available` بعد حذف الـ PVC؛ إعادة استخدامه تتطلب خطوات إضافية.

