# What do you need to understand to apply
**الإجابة المختصرة: لا.** مش محتاج تفهم كل تفاصيل Calico الداخلية علشان تبدأ تستخدم `NetworkPolicy` في Kubernetes. المطلوب إنك تفهم أساسيات الشبكات في Kubernetes، وتعرف إيه الجزء المسؤول عن تطبيق الـ Policies.

## المفاهيم الأساسية المطلوبة

ركّز على المفاهيم دي:

1. **CNI (Container Network Interface):**
    المسؤول عن توصيل الـ Pods بالشبكة وتوفير الاتصال بينها.
     لازم يكون عندك CNI يدعم NetworkPolicy؛ وجود CNI وحده مش معناه بالضرورة إنه بيدعم تطبيقها.
2. **NetworkPolicy:** 
   Kubernetes resource
    بتحدد أنواع الاتصال المسموح بها للـ Pods.
3. **Labels & Selectors:** 
   الـ `podSelector` بيحدد الـ Pods اللي الـ Policy هتطبق عليها.
4. **Ingress & Egress:**
   - `Ingress`: الترافيك الداخل إلى الـ Pod.
   - `Egress`: الترافيك الخارج من الـ Pod.
5. **Default Deny & Allow Rules:** 
   إزاي تعزل الـ Pods وتسمح فقط بالاتصالات المطلوبة.

## إيه اللي يهمك من Calico؟

| المكوّن | المطلوب تعرفه حاليًا |
|---|---|
| Calico CNI | بيوصل الـ Pods بالشبكة وبيشارك في إعداد اتصالها |
| IPAM | بيوزّع عناوين IP على الـ Pods |
| Felix | الـ agent المسؤول عن إعداد قواعد الشبكة وتطبيق سياسات الـ NetworkPolicy على الـ Node |
| Tigera Operator | بيدير تثبيت Calico وإعداداته ودورة حياته |
| Typha | بيحسّن scalability عن طريق تقليل اتصالات الـ Nodes بالـ datastore وتوزيع التحديثات |
| BIRD / BGP | مهم لو بتستخدم BGP routing؛ مش مطلوب في لابك الحالي المعتمد على VXLAN |
| Goldmane / Whisker | للرصد وتحليل وعرض تدفقات الشبكة؛ مش مطلوبين لتطبيق NetworkPolicy الأساسية |
| Webhooks / Kube Controllers | يكفي حاليًا تعرف دورهم العام في التحقق من الموارد ومزامنة المعلومات |

**الخلاصة:** في التطبيق العملي، ركّز على `CNI` و`Felix` و`IPAM`. مش مطلوب تحفظ تفاصيل باقي المكونات الآن.

## قواعد مهمة لازم تفهمها قبل كتابة YAML

### أ. الـ Policy بتحدد الـ Pods بالـ Labels

مثال:

```yaml
podSelector:
  matchLabels:
    app: backend
```

ده معناه إن الـ Policy هتستهدف الـ Pods اللي عندها label اسمه `app` وقيمته `backend`، داخل الـ Namespace اللي اتعملت فيه الـ Policy.

### ب. Ingress و Egress اتجاهان منفصلان

- `Ingress` بيتحكم في الاتصالات الداخلة إلى الـ Pod.
- `Egress` بيتحكم في الاتصالات الخارجة من الـ Pod.

عزل اتجاه لا يعني تلقائيًا عزل الاتجاه الآخر.

### ج. السلوك الافتراضي قبل وجود Policy

لو مفيش NetworkPolicy بتعزل الـ Pod في اتجاه معيّن، فالاتصالات في الاتجاه ده بتكون مسموحة افتراضيًا.

بمجرد ما Policy تختار الـ Pod وتعزله في اتجاه `Ingress` أو `Egress`، الاتصالات في الاتجاه ده لا تُسمح إلا لو فيه Rule تسمح بها.

### د. الـ Policies additive

قواعد السماح في الـ NetworkPolicies بتتجمع مع بعضها (union). يعني Policy إضافية ممكن تسمح باتصالات أخرى، لكنها لا تلغي السماح اللي قدمته Policy سابقة.

### هـ. مفيش Deny Rule صريحة في Kubernetes NetworkPolicy الأساسية

الطريقة المعتادة للمنع هي إنك تعزل الـ Pod في اتجاه معيّن، وبعد كده تسمح فقط بالترافيك المطلوب. أي اتصال لا تطابقه قاعدة سماح يظل ممنوعًا في الاتجاه المعزول.

> ملحوظة: Kubernetes NetworkPolicy محتاجة Network Plugin يدعمها. في اللاب الحالي، Calico هو اللي بينفّذ السياسات. بعض الـ CNI plugins، مثل Flannel وحده، لا تطبّق Kubernetes NetworkPolicies.

## خطة التطبيق العملي المقترحة

مش هنحتاج نبدأ بكل تفاصيل Calico. هنمشي تدريجيًا على الـ Cluster الحالي:

1. **Baseline connectivity:**
    ننشئ Pods ونتأكد إنها بتتواصل مع بعضها قبل تطبيق أي Policy.
2. **Default Deny Ingress:**
    نعزل الـ Pods عن الاتصالات الداخلة.
3. **Allow specific Ingress:**
    نسمح لتطبيق محدد بالوصول إلى Pod معين.
4. **Default Deny Egress:** نعزل الاتصالات الخارجة.
5. **Allow DNS:**
    نسمح باستعلامات DNS على UDP وTCP port `53` عند الحاجة.
6. **ربط السيناريو بالكامل:** 
   نطبق سياسات على تطبيق مكوّن من Frontend وBackend وDatabase.
7. **Troubleshooting:**
    نختبر الاتصال ونحدد سبب فشل أي Request.

## السيناريو النهائي اللي هنطبقه

هنفترض إن عندنا تطبيق بالشكل ده:

```text
Frontend
   |
   | TCP 8080
   v
Backend
   |
   | TCP 5432
   v
Database
```

المطلوب:

- الـ Frontend يقدر يوصل للـ Backend على TCP `8080`.
- الـ Backend يقدر يوصل للـ Database على TCP `5432`.
- الاتصالات الأخرى غير المسموح بها تكون محجوبة حسب الـ Policies اللي هنكتبها.
- نراعي السماح بـ DNS لو الـ Pods محتاجة تستخدم أسماء Services بدل IPs.

## إيه اللي نأجله؟

مش محتاج حاليًا تتعمق في:

- تفاصيل BGP وBIRD؛ لأن اللاب الحالي بيستخدم VXLAN.
- Typha internals.
- Goldmane وWhisker.
- تفاصيل Webhooks.
- تفاصيل Kube Controllers الداخلية.
- Calico-specific NetworkPolicy CRDs.

ابدأ بـ Kubernetes NetworkPolicy القياسية (`networking.k8s.io/v1`). بعد ما تفهمها وتطبقها، ممكن ننتقل إلى Calico-specific policies لو احتجت إمكانيات إضافية.

## الخلاصة

هدفك دلوقتي مش إنك تبقى خبير في Calico internals؛ هدفك إنك تعرف:

- إزاي تختار Pods باستخدام Labels وSelectors.
- إزاي تفرق بين Ingress وEgress.
- إزاي تعمل Default Deny.
- إزاي تسمح باتصال محدد باستخدام `from` أو `to` و`ports`.
- إزاي تختبر إن الـ Policy بتشتغل فعلًا.

**الخطوة المنطقية التالية:** نبدأ لاب عملي من الصفر على الـ Cluster الحالي، ونكتب أول NetworkPolicy ونختبر تأثيرها خطوة بخطوة.
