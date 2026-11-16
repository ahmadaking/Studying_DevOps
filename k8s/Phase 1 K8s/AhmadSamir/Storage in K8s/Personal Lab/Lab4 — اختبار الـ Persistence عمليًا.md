## Lab 4 — اختبار الـ Persistence عمليًا

دلوقتي هنختبر سؤال مهم في أي مقابلة DevOps:

لو حذفنا الـ Pod وأنشأنا واحدًا جديدًا بيستخدم نفس الـ PVC، هل البيانات هتفضل موجودة؟

### الخطوة 1: احذف الـ Pod فقط

```
kubectl delete pod dynamic-storage-lab
```

لاحظ إننا بنحذف الـ Pod، مش الـ PVC.

### الخطوة 2: أنشئ الـ Pod مرة تانية

```
kubectl apply -f dynamic-pod.yaml
kubectl get pod dynamic-storage-lab -w
```

استنى لحد ما الحالة تبقى `Running`، وبعدها أوقف المراقبة بـ `Ctrl+C`.

### الخطوة 3: اقرأ الملف القديم

```
kubectl exec dynamic-storage-lab -- cat /data/test.txt
```

المفروض تلاقي:

```
created-by-dynamic-provisioning
```

لو الملف موجود، يبقى أثبتنا إن البيانات استمرت بعد حذف الـ Pod وإعادة إنشائه، لأن الـ PVC ما زالت مربوطة بنفس الـ PV.

### الخطوة 4: تحقّق إن الـ PV نفسه ما اتغيرش

```
kubectl get pvc dynamic-storage-pvc
kubectl get pv
```

قارن اسم الـ PV بالاسم القديم:

```
pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e
```

المفروض يفضل هو نفسه.

## التحدي التالي: ماذا يحدث عند حذف الـ PVC؟

ما تنفّذش الحذف ده دلوقتي؛ لأن الـ StorageClass عندك تستخدم `Delete`، وحذف الـ PVC قد يؤدي إلى حذف الـ PV الديناميكي والبيانات المرتبطة به.

عايزين نثبت الأول إن البيانات استمرت بعد حذف الـ Pod.

نفّذ الخطوات من 1 إلى 4 وابعتلي النتيجة. بعدها هنجرب دورة حياة التخزين وسياسات `Retain` و`Delete`، مع الحفاظ على بياناتنا المهمة.


```bash
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pods
NAME                                  READY   STATUS    RESTARTS   AGE
dynamic-storage-lab                   1/1     Running   0          9m15s
mongo-express-7646df995f-lqj4h        1/1     Running   0          25d
mongodb-deployment-7b7d5884bb-lh4kz   1/1     Running   0          25d
storage-lab                           1/1     Running   0          125m
storage-persistent-lab                1/1     Running   0          25m


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl delete pod dynamic-storage-lab 
pod "dynamic-storage-lab" deleted from default namespace

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl apply -f dynamic-pod.yaml 
pod/dynamic-storage-lab created

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pod dynamic-storage-lab -w
NAME                  READY   STATUS    RESTARTS   AGE
dynamic-storage-lab   1/1     Running   0          9s
^C



puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec dynamic-storage-lab -- cat '/data
/test.txt'
created-by-dynamic-provisioning



puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pvc dynamic-storage-pvc 
NAME                  STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
dynamic-storage-pvc   Bound    pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            standard       <unset>                 21m


puppexuser@platform-devs-servers:~/k8s/storage$ kubectl get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                         STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e   1Gi        RWO            Delete           Bound    default/dynamic-storage-pvc   standard       <unset>                          21m
storage-lab-pv                             1Gi        RWO            Retain           Bound    default/storage-lab-pvc       manual         <unset>  
```

## الخطوة التالية: نفهم دورة حياة التخزين

عندك حاليًا نوعان من الـ PV:

|PV|طريقة الإنشاء|Reclaim Policy|
|---|---|---|
|`pvc-5221462d-2327-4ef1-b9c5-50eafbc9196e`|Dynamic|`Delete`|
|`storage-lab-pv`|Static|`Retain`|

هنختبر دلوقتي الفرق بين `Delete` و`Retain`، لكن قبلها هنجهّز تجربة مستقلة عشان ما نخاطرش ببياناتك أو بأي تطبيق شغال عندك.
