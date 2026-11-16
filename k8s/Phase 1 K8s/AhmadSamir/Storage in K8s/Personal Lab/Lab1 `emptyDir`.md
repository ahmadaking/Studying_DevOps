تمام. خلينا نتعلم Kubernetes Storage عمليًا على الـ Minikube اللي عندك على Ubuntu، وهنمشي كأننا بنجهز بيئة شغل حقيقية، مش مجرد أوامر تحفظها.

هنعمل Labs متدرجة، وكل Lab هنفهم فيها إيه اللي بيحصل جوه Kubernetes، ونجرب بإيدينا ونختبر النتيجة.

## خطة التدريب العملي

Lab 1 — Ephemeral Storage

نجرب `emptyDir` ونشوف البيانات بتعيش قد إيه، وإيه اللي بيحصل لما الـ Pod يتعاد إنشاؤه.

نبدأ هنا

Lab 2 — PV وPVC

نفصل طلب التطبيق للتخزين عن مورد التخزين نفسه، ونجرب ربطهم.

Lab 3 — StorageClass وDynamic Provisioning

نخلي Kubernetes ينشئ التخزين تلقائيًا، ونتتبع الـ Provisioner والـ Backend.

Lab 4 — Persistence واختبارات الفشل

نحذف الـ Pod ونعيد إنشاءه، ونختبر استمرار البيانات وسياسات الاحتفاظ بالتخزين.

Lab 5 — Troubleshooting

نعالج أخطاء زي `Pending PVC` و`FailedMount` و`Multi-Attach`، ونفهم رسائل الأحداث.

## Lab 1: نبدأ بـ `emptyDir`

الهدف إنك تلاحظ الفرق بين عمر الـ Container، وعمر الـ Pod، وعمر البيانات.

### الخطوة الأولى: تأكد إن Minikube شغال

نفّذ على Ubuntu:

```
minikube status
kubectl get nodes
kubectl get storageclass
```

الأوامر دي هتوضح لنا:

- هل الـ Cluster شغال والـ Node حالته `Ready`؟
    
- إيه الـ StorageClass المتاحة افتراضيًا؟
    
- هل فيه StorageClass عليها علامة `(default)`؟
    

### الخطوة الثانية: أنشئ Pod فيه مساحة تخزين مؤقتة

أنشئ ملف باسم `emptydir-pod.yaml`:

```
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

طبّقه وتأكد من حالته:

```
kubectl apply -f emptydir-pod.yaml
kubectl get pod storage-lab -w
```

لما الحالة تبقى `Running`، افتح Terminal تاني أو أوقف أمر المراقبة بـ `Ctrl+C`.

### الخطوة الثالثة: اكتب بيانات جوه الـ Volume

```
kubectl exec storage-lab -- sh -c \
  'echo "hello-kubernetes-storage" > /data/test.txt'

kubectl exec storage-lab -- cat /data/test.txt
```

المفروض تشوف:

```
hello-kubernetes-storage
```

كده التطبيق كتب ملف داخل الـ Volume، مش مجرد ملف داخل مسار عشوائي في الـ Container.

### الخطوة الرابعة: اختبر هل البيانات بتعيش بعد إعادة تشغيل الـ Container

في حالتنا الحالية، إعادة تشغيل الـ Container داخل نفس الـ Pod لا يفترض أن تحذف بيانات `emptyDir`؛ لأن الـ Volume مرتبط بعمر الـ Pod، مش بعمر الـ Container.

لكن لو حذفنا الـ Pod وأنشأنا Pod جديدًا، فالـ `emptyDir` القديم لن يستمر.

مهم: متنفّذش الحذف لسه؛ خلينا نتأكد الأول إن الخطوات السابقة اشتغلت عندك.

## دورك دلوقتي

نفّذ الخطوة الأولى والتانية والتالتة، وابعتلي ناتج الأوامر دي:

```
kubectl get nodes
kubectl get storageclass
kubectl get pod storage-lab
kubectl exec storage-lab -- cat /data/test.txt
```

لو ظهر Error، ابعته زي ما هو. هنحلّه مع بعض قبل ما نكمل؛ وبعدها هنعمل اختبار حذف الـ Pod ونقارن النتيجة، ثم ننتقل إلى `PV` و`PVC`.

```
puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec storage-lab -- sh -c \
  'echo "hello-kubernetes-storage" > /data/test.txt'

puppexuser@platform-devs-servers:~/k8s/storage$ kubectl exec storage-lab -- cat /data/test.txt
hello-kubernetes-storage
```

ممتاز 👌 كده أول تجربة نجحت. دلوقتي خلينا نثبت عمليًا إننا فاهمين الفرق بين الـ Container filesystem والـ Volume.

## Lab 1 — اختبار عمر الـ `emptyDir`

إنت كتبت الملف:

```
/data/test.txt
└── hello-kubernetes-storage
```

والملف موجود داخل الـ `emptyDir` المركّب على المسار `/data`.

### الخطوة 1: اعرف الـ Container ID

نفّذ:

```
kubectl get pod storage-lab -o wide
kubectl describe pod storage-lab
```

مش محتاج تبعتلي الناتج دلوقتي؛ الهدف إنك تشوف حالة الـ Pod والـ Volume في وصفه.

### الخطوة 2: احذف الـ Container وأعد تشغيله بطريقة Kubernetes

بدل ما نحذف الـ Pod، هنخلّي Kubernetes يعيد تشغيل الـ Container نفسه. نقدر نعمل ده عن طريق قتل العملية الرئيسية داخل الـ Container:

```
kubectl exec storage-lab -- sh -c 'kill 1'
```

بعدها راقب إعادة التشغيل:

```
kubectl get pod storage-lab -w
```

استنى لحد ما يرجع `Running`، ثم أوقف المراقبة بـ `Ctrl+C` ونفّذ:

```
kubectl exec storage-lab -- cat /data/test.txt
```

المتوقع: الملف يفضل موجودًا، لأن الـ `emptyDir` بيعيش طوال عمر الـ Pod، حتى لو الـ Container اتعمله restart.

لو أمر `kill 1` ما أدّاش النتيجة المتوقعة، ابعتلي الخطأ بدل ما تحاول تحذف الـ Pod.

### السؤال اللي عايزك تجاوب عليه

لو عملنا:

```
kubectl delete pod storage-lab
```

وبعدها أنشأنا Pod جديدًا بنفس ملف `emptydir-pod.yaml`، هل الملف القديم هيفضل موجودًا، ولا هيتعمل `emptyDir` جديد وفاضي؟

فكّر فيها الأول، وبعدها نفّذ اختبار الـ Container restart وقولي النتيجة.



----
----
----


