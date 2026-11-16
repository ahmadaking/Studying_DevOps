ببساطة، Taints وTolerations بيتحكموا في الـ Pods اللي مسموح لها تشتغل على Nodes معيّنة في Kubernetes.

تخيّل إن عندك Node مخصّصة للـ workloads الحساسة، وعاوز تمنع الـ Pods العادية من العمل عليها.

## 1. Taint — على الـ Node

الـ `Taint` بتحطّه على الـ Node عشان تمنع Pods من الجدولة عليها، إلا لو عندها الـ `Toleration` المناسبة.

مثال:

```
kubectl taint nodes worker-1 dedicated=database:NoSchedule
```

معناه: لا تضع Pods جديدة على `worker-1` إلا لو عندها Toleration متوافقة مع الـ Taint دي.

## 2. Toleration — على الـ Pod

الـ `Toleration` بتضيفها إلى تعريف الـ Pod، عشان تسمح لها بتقبّل الـ Taint.

```
spec:
  tolerations:
    - key: dedicated
      operator: Equal
      value: database
      effect: NoSchedule
```

الـ Pod دي أصبحت مسموحًا لها إنها تتجدول على الـ Node المذكورة، لكن ده مش ضمان إنها هتتجدول عليها؛ لأن الـ Scheduler بيأخذ عوامل أخرى في الاعتبار.

## 3. الفرق بينهم

|Taint|Toleration|
|---|---|
|تُضاف إلى Node|تُضاف إلى Pod|
|تضع قيدًا على الجدولة|تسمح للـ Pod بتقبّل القيد|
|تمنع Pods غير المتوافقة|لا تجبر الـ Pod على اختيار Node بعينها|

## 4. أنواع Taint effects

- `NoSchedule`: يمنع جدولة Pods جديدة غير المتوافقة.
    
- `PreferNoSchedule`: يحاول تجنّب وضع Pods غير المتوافقة، لكنه مش منعًا صارمًا.
    
- `NoExecute`: يمنع الجدولة، ويمكنه أيضًا إخراج Pods الموجودة بالفعل إذا لم تتوافق مع الـ Taint.
    

احفظ القاعدة دي:

> Taint repels; Toleration permits.

يعني الـ Taint بتصدّ الـ Pods، والـ Toleration بتسمح لها بتقبّل القيد، لكنها مش بتضمن تشغيلها على الـ Node دي.



---
---

الكود ده في Kubernetes معناه إن الـ Pod عنده سماحية (Toleration) تخليه يشتغل على Node عليها Taint معيّن.

```
spec:
  tolerations:
    - key: dedicated
      operator: Equal
      value: database
      effect: NoSchedule
```

خلينا نفهمه سطر بسطر.

## 1. شرح كل جزء

|الجزء|معناه|
|---|---|
|`spec`|إعدادات الـ Pod.|
|`tolerations`|قائمة بالـ Taints اللي الـ Pod مستعد يتعايش معاها.|
|`key: dedicated`|اسم المفتاح اللي لازم يطابق الـ Taint الموجود على الـ Node.|
|`operator: Equal`|لازم قيمة الـ Taint تساوي القيمة المحددة في الـ Toleration.|
|`value: database`|القيمة المطلوبة هي `database`.|
|`effect: NoSchedule`|السماحية دي تخص الـ Taint اللي تأثيره `NoSchedule`.|

## 2. إزاي ده بيشتغل عمليًا؟

تخيّل إن عندك Node مخصصة لتشغيل قواعد البيانات فقط.

أولًا، بتحط عليها Taint:

```
kubectl taint nodes worker-1 dedicated=database:NoSchedule
```

الـ Node دلوقتي بتقول للـ Pods:

> مش هتسمحلك تشتغلي عليّ لو معندكيش Toleration مطابقة.

ثانيًا، بتحط الـ Toleration في الـ Pod:

```
spec:
  tolerations:
    - key: dedicated
      operator: Equal
      value: database
      effect: NoSchedule
```

الـ Pod كده عنده السماحية المطلوبة، وبالتالي ممكن يتجدول على الـ Node دي.

Node: `worker-1`

Taint: `dedicated=database:NoSchedule`

Pod A — عنده Toleration مطابقة

مسموح له بالتواجد على الـ Node، لو باقي شروط الجدولة مناسبة.

Pod B — معندوش Toleration مطابقة

الـ Scheduler مش هيجدوله على الـ Node دي بسبب الـ Taint.

## 3. نقطة مهمة جدًا

وجود الـ Toleration مش معناه إن الـ Pod لازم يشتغل على الـ Node دي؛ هو بس بيسمح بده.

يعني لو عندك 3 Nodes، واحدة منهم عليها الـ Taint ده، فالـ Pod اللي عنده الـ Toleration ممكن يتجدول على أي Node مناسبة من الثلاثة، ما لم تستخدم إعدادات أخرى لتوجيهه.

لو عايز تضمن إنه يروح للـ Node المخصصة، ممكن تحتاج كمان `nodeSelector` أو `nodeAffinity`.

الخلاصة اللي تحفظها:

- Taint: بيحط قيد على الـ Node عشان يبعد عنها Pods غير المناسبة.
    
- Toleration: بتسمح للـ Pod بتجاوز القيد ده.
    
- Toleration لا تضمن مكان الـ Pod؛ هي فقط بتسمح بالجدولة على الـ Node المطابقة.