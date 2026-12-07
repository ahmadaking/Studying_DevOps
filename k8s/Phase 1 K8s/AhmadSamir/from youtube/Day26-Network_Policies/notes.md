# Termenlogies
## **CNI**
**Container Network Interface**
هو معيار (Specification) بيحدد إزاي الـ Container Runtime يتعامل مع Network Plugins لتوصيل الـ Containers بالشبكة.

### **في Kubernetes بيعمل إيه؟**

الـ CNI مسؤول عن مهام الشبكة الأساسية الخاصة بالـ Pods، مثل:

- إنشاء Network Interface للـ Pod.
    
- تخصيص IP Address للـ Pod.
    
- توصيل الـ Pod بالـ Network.
    
- إعداد الاتصال بين الـ Pods عبر الـ Nodes.

**أمثلة على CNI Plugins**

![IMG-20261121214912838](../../../../../../Attachment/IMG-20261121214912838.png)

### **مثال عملي**

لما تنشئ Pod:

```
kubectl run nginx --image=nginx
```

بيحصل تقريبًا الآتي:

1. Kubernetes Scheduler يختار الـ Node.
    
2. Kubelet يطلب من Container Runtime إنشاء الـ Pod Sandbox.
    
3. الـ Runtime يستدعي CNI Plugin لإعداد شبكة الـ Pod.
    
4. الـ CNI يجهز Network Interface ويخصص IP للـ Pod.
    
5. الـ Pod يصبح قادرًا على التواصل عبر الشبكة.
    
## Types of `CNI` provider

في Kubernetes، فيه مجموعة من **CNI Providers (Container Network Interface Plugins)**، وكل واحد له طريقة مختلفة في توفير Pod Networking والـ Network Security والـ Routing.

خلينا نقسم أشهر الأنواع حسب طريقة عملها، وده هيساعدك تفهم الاختلافات بدل ما تحفظ أسماء بس.

## **1. أشهر CNI Providers**

![Project Calico (@projectcalico) on X](https://images.openai.com/static-rsc-4/Hnhex3ew2xmojxDpJsCEkTMbjvtF25ZgY-dX28zee8H4822qRi0r4-3--iKR4a7I7WeKKHp7hNg_DEli1rWpcsPAAJsdeYvY43hYqJAOsvYn-hQfKO6RVmB-EO6boGAK7M8_pwNGenbFbhE1NodBCm7P-pGHaYltxy6vi7dZi_Q?purpose=inline)

**1.** **Calico**

- يستخدم BGP أو VXLAN أو IP-in-IP حسب الإعداد.
- يدعم NetworkPolicy.
- مناسب للـ Production والـ Large Clusters.
- لا يعتمد بالضرورة على Overlay Network.
    

![ECR Public Gallery](https://images.openai.com/static-rsc-4/lEiX0gT0w-ob1xwsdCs4H2R0qH1-oR8eOLfJEvviTw_u1vhnQSC50w0jTTQPgcH9tOqf2L070lcmCUupiA257LsG3h90-Z6f6y2UB3sTV9agMmAeRkvTlUu0HiQwZ2cgy6nYT4xIiRiCWqA4njRQgYkKFI1kiqd9V0o7PqZQtbY?purpose=inline)

**2.** **Cilium**

- يعتمد على eBPF.
- يدعم NetworkPolicy وميزات متقدمة للـ Security.
- يوفر Observability من خلال Hubble.
- مناسب للأنظمة الحديثة والـ Cloud Native.
    

![GitHub - flannel-io/flannel: flannel is a network fabric for containers, designed for Kubernetes · GitHub](https://images.openai.com/static-rsc-4/wGsSmB5ZoQ8TMnQ--VC7921wbwMn6cMeDJJgZy4Y38stctuj8wOEYzsCc2T06DbPIMJy9p01mqcJaAQSZV0M6lLIT6fjAalgnvxlETyAVP1AaZbiDStKZXIUgumBfs8MQ-j1sqjGzoSLI76oDe6TPF_qsTbo0IbHjDooPAzpXnY?purpose=inline)

**3.** **Flannel**

- بسيط وسهل الإعداد.
- يوفر Pod-to-Pod Networking بين Nodes.
- يستخدم VXLAN أو Backends أخرى.
- لا يوفر NetworkPolicy بنفسه.
    

![Weave | Kubernetes指南](https://images.openai.com/static-rsc-4/K9m3BzB3F6JyJGydriQfyBHjpIJ7X5kvzG_ySxYAvkIMYD4Em1A4LdVPKrU4qVbumhxMWbsmn71EmA-ztGO8ND1_xnWDiwOZh-jdtEj0KBzaLGQ3qpybDuXR-tdn_ZTaJSM0G-0mNq7cEHtqXe1jRzLBK-PUJGuErbIGilFqQZM?purpose=inline)

**4.** **Weave Net**

- يوفر Networking بين Pods.
- يدعم NetworkPolicy.   
- كان شائعًا في Kubernetes Labs.
- مشروعه أصبح Archived، فلا تعتبره اختيارًا حديثًا للـ Production.
    

![CNI Amazon VPC - Amazon EKS](https://images.openai.com/static-rsc-4/tfU1DnEP0FcL90SdGnJBK9gIKLhQZdVFBQa5RFH4VimYxX8kiLfJXgj0gVoSSjvf6rl-AUfyoYOlz13k1svAdrtLIW6ILiv43TZ-BIjggWQp1Yg_zrPGGU4xky0dUnMIBnCQrAjAMSbohJchcU4Y7TopmPzio5xxrKVbrzN5JEk?purpose=inline)

**5.** **AWS VPC CNI**

- يستخدم في Amazon EKS.
- يمنح Pods عناوين IP من شبكة VPC.
- يدمج Kubernetes Networking مع AWS VPC Networking.
    

![](https://images.openai.com/static-rsc-4/_oOC3y9QbZExpQoa-6-BcEhNhCqS5WfPNO4YGHam7Pa0lCdIKVTqaUQzwF61EZKnemiAph26mMOTDVS2tW66aDvWDHyzQBfPXv4tYUDyz9B_Gc7USp8FnKwm-qXs7bGSMXkI4w4lUsgGiKcq2Ju4OyzI7_09Zz9b32_Tc8StR74?purpose=inline)

**6.** **Azure CNI**

- يستخدم في Azure Kubernetes Service (AKS).
- يربط Pod Networking بشبكات Azure.
- له أكثر من وضع تشغيل حسب طريقة تخصيص IPs.
    

![Understanding Multus in Kubernetes: How It Is Invoked and How Multiple Networks Really Get Created | by subhash kumar singh | Medium](https://images.openai.com/static-rsc-4/yJIhsWCm1QI_jsN9O4nG9PumtbXlBwkEQQ6EhJ_--GGN-sR2n8NJ13QmiMAa2rln9k7tUkpMZR9SenT333oInd768aSAWXTuXFi5V9lAhkHu2u0WYGyJAgCjqwKvolPvUhZi-vDEDZoO8nuBCjuPO9TXY2jqjzbcAk8sHhVQHP0?purpose=inline)

**7.** **Multus CNI**

- يسمح للـ Pod باستخدام أكثر من Network Interface.
- غالبًا يعمل مع CNI Plugins أخرى.
- مفيد في NFV وTelecom والأنظمة التي تحتاج شبكات متعددة.
    

## **2. مقارنة سريعة**

|Provider|Network Model|NetworkPolicy|
|---|---|---|
|Calico|BGP / VXLAN / IP-in-IP|نعم|
|Cilium|eBPF|نعم|
|Flannel|VXLAN وغيرها|لا، ليس بمفرده|
|Weave Net|Overlay|نعم|
|AWS VPC CNI|AWS VPC|يعتمد على إعدادات الإضافة|
|Azure CNI|Azure VNet|حسب وضع التشغيل والإضافة|
|Multus|Multiple Interfaces|يعتمد على الـ Plugins المرفقة|

## **3. الفرق بين Overlay وUnderlay Networking**

دي نقطة مهمة لفهم بعض الـ CNI Providers.

**Overlay Networking**

![IMG-20261121221217511](../../../../../../Attachment/IMG-20261121221217511.png)

الـ Pod Traffic بيتغلف داخل Packets جديدة باستخدام تقنية زي VXLAN، وبيتنقل عبر الشبكة الأساسية.

أمثلة: Flannel VXLAN، Calico VXLAN.


**Underlay Networking**

![IMG-20261121221256379](../../../../../../Attachment/IMG-20261121221256379.png)

الـ Pod IPs بتكون قابلة للتوجيه عبر الشبكة الأساسية مباشرة، باستخدام Routing مثل BGP، من غير الحاجة إلى VXLAN Encapsulation.

مثال: Calico مع BGP.

## **إيه المطلوب منك في CKA؟**

مش مطلوب تحفظ كل التفاصيل الداخلية لكل Provider. ركّز على النقاط دي:

1. تعرف إن Kubernetes محتاج CNI Plugin لتوفير Pod Networking.
2. تعرف أشهر Providers: Calico, Flannel, Cilium.
3. تفهم إن مش كل CNI يدعم NetworkPolicy.
4. تفهم الفرق بين Overlay وUnderlay.
5. تعرف إن اختيار CNI بيؤثر على طريقة Networking والـ Security داخل Cluster.

**نقطة مهمة:** CNI هو Interface/Specification، أما Calico وCilium وFlannel فهي Implementations أو Plugins بتنفذ الوظائف دي.

وبالنسبة للـ Lab بتاعك باستخدام `kind`، تقدر تتدرب على Calico أو Cilium بدل الاكتفاء بالـ Default CNI، لكن خليك حذر من تغيير CNI في Cluster قائم؛ الأفضل تعمل Cluster جديد للتجربة.

---

### **CNI vs CRI vs CSI**

دي اختصارات مهمة جدًا في Kubernetes:

|الاختصار|Full Name|المسؤولية|
|---|---|---|
|CNI|Container Network Interface|Networking|
|CRI|Container Runtime Interface|Container Runtime|
|CSI|Container Storage Interface|Storage|

**احفظها للـ CKA:**

- CNI = Network
- CRI = Runtime
- CSI = Storage
    
يعني Kubernetes بيستخدمهم للتعامل مع الـ Networking والـ Containers والـ Storage من خلال Plugins.

## Ingress Vs Egress
في Kubernetes والشبكات عمومًا، **Ingress و Egress** بيحددوا اتجاه حركة الـ Network Traffic.

- **Ingress = Incoming Traffic**: الترافيك الداخل إلى الـ Pod أو Network.
- **Egress = Outgoing Traffic**: الترافيك الخارج من الـ Pod أو Network.

في Kubernetes، الـ NetworkPolicy افتراضيًا لا تمنع أي Traffic لمجرد وجودها.

لكن بمجرد تطبيق NetworkPolicy على Pod واختيارها في `podSelector`:

- لو `policyTypes: [Ingress]`، يتم عزل Ingress لهذا الـ Pod.
    
- لو `policyTypes: [Egress]`، يتم عزل Egress لهذا الـ Pod.
    
- لو الاثنين، يتم عزل الاتجاهين.



## **NetworkPolicy**

**NetworkPolicy** في Kubernetes هي عبارة عن مجموعة قواعد بتتحكم في حركة الشبكة (Network Traffic) المسموح بها بين الـ Pods أو بينها وبين مصادر ووجهات خارجية.

بمعنى أبسط: هي الـ **Firewall rules على مستوى الـ Pods**.

---
---
---

# Diff between `namespace`, `context` and `cluster`

الفرق بين **Namespace** و **Context** في Kubernetes إن كل واحد بيحل مشكلة مختلفة تمامًا.

- **Namespace:**
   بيقسّم الـ resources داخل نفس Kubernetes Cluster.
- **Context:**
   بيحدد أنت بتتعامل مع أنهي Cluster، وبأي User، وداخل أنهي Namespace افتراضيًا.

---

- **Cluster (العُنقود):**
   في Kubernetes هو مجموعة من الأجهزة (Machines/Nodes) بتشتغل مع بعض لتشغيل وإدارة التطبيقات والـ Workloads، وبتعمل كوحدة واحدة متكاملة.

ويتكوّن من جزأين أساسيين:

1. **Control Plane:**
    مسؤول عن إدارة الـ Cluster واتخاذ القرارات، زي جدولة الـ Pods ومراقبة الحالة المطلوبة.

2. **Worker Nodes:**
    الأجهزة اللي بتشغّل التطبيقات فعليًا داخل الـ Pods.
    

**مثال:** عندك 3 أجهزة:
- جهاز لإدارة الـ Cluster (Control Plane).
- جهاز لتشغيل التطبيقات (Worker).
- جهاز آخر لتشغيل التطبيقات (Worker).
    

الأجهزة الثلاثة مع بعض بتكوّن Kubernetes Cluster واحد.

**تعريف مختصر للحفظ:**
الـ Cluster هو مجموعة من الـ Nodes المترابطة التي تعمل معًا لتوفير بيئة موحدة لتشغيل وإدارة التطبيقات باستخدام Kubernetes.

---
## **1. Namespace**

الـ Namespace هو وسيلة لتنظيم وعزل الـ Kubernetes resources منطقيًا داخل نفس الـ Cluster.

تخيل عندك Cluster واحد عليه بيئتين:

![645](../../../../../../Attachment/IMG-20261124145414008.png)

لاحظ إن ممكن يكون عندك نفس اسم الـ Deployment أو Pod في أكثر من Namespace بدون تعارض.

**أوامر مهمة:**

```
kubectl get namespaces

kubectl create namespace np-lab

kubectl get pods -n np-lab

kubectl get pods -A
```

الـ Namespace لا ينشئ Cluster جديدًا، ولا يمثل حدًا أمنيًا كاملًا بمفرده؛ العزل الأمني يحتاج إعدادات مثل RBAC وNetworkPolicy.

## **2. Context**

الـ Context موجود في ملف `kubeconfig`، وبيحدد مجموعة الإعدادات اللي `kubectl` هيستخدمها عند تنفيذ الأوامر.

كل Context بيتكون من 3 عناصر:

![IMG-20261124145445723](../../../../../../Attachment/IMG-20261124145445723.png)

مثال: ممكن يكون عندك أكتر من Cluster:

|Context|Cluster|User|Namespace|
|---|---|---|---|
|dev-context|dev-cluster|dev-user|development|
|prod-context|prod-cluster|admin-user|production|
|kind-context|kind-cluster|admin|default|

**أوامر مهمة:**

```
# عرض كل الـ Contexts
kubectl config get-contexts

# معرفة الـ Context الحالي
kubectl config current-context

# تغيير الـ Context
kubectl config use-context kind-context

# تغيير الـ Namespace الافتراضي للـ Context الحالي
kubectl config set-context --current --namespace=np-lab
```

## **3. الفرق في الاستخدام العملي**

تخيل إنك نفذت:

```
kubectl config use-context kind-context
```

أنت كده اخترت الـ Cluster اللي هتتعامل معاه.

وبعدها:

```
kubectl config set-context --current --namespace=np-lab
```

أنت كده خليت `np-lab` هو الـ Namespace الافتراضي للـ Context الحالي.

الآن لما تنفذ:

```
kubectl get pods
```

هيجيب Pods من `np-lab` تلقائيًا.

لكن تقدر تتعامل مع Namespace تاني باستخدام:

```
kubectl get pods -n kube-system
```

## **4. خلاصة الفرق**

|المقارنة|Namespace|Context|
|---|---|---|
|مكانه|داخل Kubernetes Cluster|داخل kubeconfig|
|وظيفته|تنظيم وعزل Resources|تحديد إعدادات الاتصال|
|بيحدد Cluster؟|لا|نعم|
|بيحدد User؟|لا|نعم|
|بيحدد Namespace؟|هو نفسه Namespace|ممكن يحدد Default Namespace|
|يؤثر على `kubectl`؟|بتحدده باستخدام `-n`|بيحدد وجهة الاتصال الافتراضية|

**احفظ الجملة دي:**

- Namespace = Where are my Kubernetes resources organized?
    
- Context = Which cluster and identity am I using, and which namespace is my default?
    

وبالنسبة للـ Lab بتاعنا: إحنا أنشأنا `np-lab` كـ Namespace، لكن ما غيرناش الـ Context. يعني ما زلنا بنتعامل مع نفس الـ Cluster الحالي.