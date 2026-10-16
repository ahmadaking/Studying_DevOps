
A reconciliation loop is ==a continuous control pattern that compares a system's desired state with its actual runtime state and takes corrective action to eliminate any differences==
🔄 The Three Core Steps of the Loop

The loop acts as an automated feedback mechanism, constantly repeating three foundational phases: [1](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view), [2](https://www.linkedin.com/posts/sukhen-tiwari-48022916_kubernetes-k8s-operators-function-through-activity-7401812974447026176-dtPS), [3](https://www.redhat.com/en/blog/self-healing-infrastructure-closed-loop-automation-blueprint), [4](https://www.cloudoptimo.com/blog/what-is-container-orchestration-in-kubernetes/)

```
   ┌────────────────────────────────┐
   │    Observe (Read Current)      │
   └───────────────┬────────────────┘
                   │
                   ▼
   ┌────────────────────────────────┐
   │    Diff (Compare States)       │
   └───────────────┬────────────────┘
                   │
                   ▼
   ┌────────────────────────────────┐
   │    Act (Fix Discrepancies)    │
   └────────────────────────────────┘
```

- **Observe:** The controller queries the Kubernetes API server to check both the _desired state_ (e.g., a Deployment YAML requesting 3 Pods) and the _actual state_ (e.g., only 2 Pods are currently running on the nodes). [1](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view), [2](https://www.youtube.com/watch?v=GYlGetqvNQ8&t=16)
- **Diff:** It compares the two states to find any discrepancies or "drift". [1](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view), [2](https://www.linkedin.com/pulse/phase-2-topic-9-reconciliation-loop-heart-kubernetes-singh-q1ize)
- **Act:** If a gap exists, the controller sends instructions to the API server to fix it (e.g., spinning up a 3rd Pod). If the states match, the controller does nothing and waits for the next cycle. [1](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view), [2](https://www.youtube.com/watch?v=GYlGetqvNQ8&t=16), [3](https://www.civo.com/learn/kubernetes-api-custom-resources-definitions), [4](https://medium.com/@anishbhatk/kubernetes-controllers-explained-1c8c80cb92bb), [5](https://hkassaei.com/posts/kubernetes-and-reconciliation-patterns/)
- **Update:** It writes the updated status back to the data store or API server and waits for the next trigger. [1](https://www.chainguard.dev/unchained/the-principle-of-reconciliation), [2](https://www.linkedin.com/pulse/understanding-kubernetes-controller-reconciliation-loop-luca-sepe-jcz5f), [3](https://medium.com/@sharathkumarlokesh/understanding-kubernetes-controllers-inside-the-reconciliation-loop-1fa36ccabcb9), [4](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view), [5](https://randomwrites.com/architecture/06-Reconciliation-Mechanics)
## 🧠 Key Design Principles

To handle :
	- network drops, 
	- server crashes, 
	- and edge cases, 
Kubernetes reconciliation follows specific distributed systems patterns: [linkedin-understanding-kubernetes-controller-reconciliation-loop](https://www.linkedin.com/pulse/understanding-kubernetes-controller-reconciliation-loop-luca-sepe-jcz5f)

1- **State Over Events (Level-Triggered):** ==الاعتماد على الحالة بدلاً من الأحداث (التشغيل القائم على المستوى/الحالة).== 
While controllers use event alerts (watches) as performance hints, they do not rely blindly on them. If an event notification is lost due to a network blip, the loop evaluates the _current absolute state_ during its next turn, ensuring nothing is missed. [1](https://stackoverflow.com/questions/70567016/kubernetes-operators-informers-vs-reconcile-loop), [2](https://www.linkedin.com/pulse/understanding-kubernetes-controller-reconciliation-loop-luca-sepe-jcz5f), [3](https://medium.com/@devops.vivek369/the-lifecycle-of-a-manifest-what-happens-when-you-run-kubectl-apply-9363d5952a37)

**Controller continuously works to make the actual state converge toward the desired state.**

في الأنظمة الموزعة، "الأحداث" (Events) قد تضيع بسبب مشاكل الشبكة (Network blips). إذا اعتمد النظام فقط على "وصول رسالة" (مثل: تم حذف الـ Pod)، وفقدت الرسالة، فسيظل النظام في حالة غير متسقة.

2- **نهج Kubernetes:** يستخدم Kubernetes ما يسمى بـ **Level-Triggered approach**. هذا يعني أن الكنترولر لا يسأل "ماذا حدث؟"، بل يسأل دائماً **"ما هي الحالة الحالية للمنظومة؟"** ثم يقارنها بالحالة المستهدفة (Desired State).
    
- **ببساطة:** إذا فاتك إشعار، فلا مشكلة؛ لأن الحلقة القادمة (Reconciliation Loop) ستنظر إلى النظام، ترى الفرق، وتصححه فوراً. هذا يمنح النظام مرونة هائلة ضد الأخطاء.


3- **Idempotency:** ==التكرارية== A reconciliation block must be strictly idempotent. Running the same logic multiple times with the same cluster state must produce identical results without generating unintended duplicates or side effects. [1](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view), [2](https://www.linkedin.com/pulse/understanding-kubernetes-controller-reconciliation-loop-luca-sepe-jcz5f)

هذا المبدأ هو "الوصية الأولى" في عالم الأتمتة (Infrastructure as Code). تعني Idempotency أنه مهما قمت بتنفيذ نفس الأمر 100 مرة على نفس الحالة، فإن النتيجة النهائية ستكون دائماً واحدة، ولن تحدث آثاراً جانبية غير مقصودة (Side Effects).
يعني لو الـ controller نفذ نفس reconciliation أكثر من مرة، النتيجة النهائية تفضل صحيحة.

- **تطبيق عملي:** تخيل أنك تطلب من الكنترولر: "اجعل عدد الـ Pods يساوي 3". إذا كان العدد حالياً 3، فالكنترولر لا يفعل شيئاً. إذا كان 2، يقوم بإنشاء واحدة. إذا قمت بتشغيل نفس المنطق 10 مرات، لن يتم إنشاء 10 Pods، بل سيظل العدد 3.
    
- **لماذا هو ضروري؟** لأنه يمنحك الأمان في حالة فشل الأوامر أو حدوث عمليات Retry تلقائية، دون الخوف من تكرار الموارد (Duplicate resources).


4- **Self-Healing:** ==الإصلاح الذاتي== If a physical node fails and destroys a Pod, the next loop execution identifies the missing instance and reschedules it automatically. [1](https://medium.com/@inchararlingappa/kubernetes-reconciliation-loop-74d3f38e382f), [2](https://medium.com/@dhruvbhl/kubernetes-controllers-101-watch-reconcile-repeat-8d93398e19bd), [3](https://kubegrade.com/kubernetes-how-to-deploy/), [4](https://dev.to/aws-builders/what-really-happens-when-you-run-kubectl-apply-episode-3-22kp), [5](https://medium.com/@TechInternals/the-silver-bullet-for-your-magnum-aa8d3fcc60ca)

هذا هو السبب الرئيسي لشعبية Kubernetes. النظام لا يراقب فقط الموارد، بل يسعى دائماً لإعادة النظام إلى حالته "المثالية" (Target State) دون تدخل بشري.

- **تطبيق عملي:** لنفترض أن Node (خادم) تعطل بالكامل وماتت معه مجموعة Pods. الكنترولر (الذي يعمل بنظام Level-Triggered المذكور أعلاه) يكتشف أن الـ Pods المطلوبة غير موجودة في "الحالة الحالية".
    
- **النتيجة:** يقوم فوراً باتخاذ إجراء "إصلاحي" (Remediation) عن طريق إعادة جدولة (Schedule) هذه الـ Pods على Node أخرى سليمة.
    
- **الفلسفة:** النظام لا ينهار بانهيار أجزائه؛ بل يستمر في الكفاح لإبقاء الحالة المطلوبة كما هي، مما يقلل من وقت التوقف (Downtime) بشكل كبير.
**Failure is normal** ⭐⭐⭐

دي خُدها بجد.

Kubernetes مبني على افتراض إن:

```
Network can fail
Pod can die
Node can die
Controller can restart
Watch can disconnect
API requests can fail
Events can be duplicated/missed
```

وبالتالي الـ reconciliation architecture مصمم بحيث النظام **يرجع للحالة المطلوبة** بدل ما يعتمد على إن كل الأحداث حصلت بالترتيب المثالي.

دي نقطة هتفيدك جدًا لاحقًا في Distributed Systems.

## ⚙️ How it Works in Real Components

The entire Kubernetes ecosystem relies on this loop pattern, split across internal systems and custom extensions: [[1](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view)]

| Component                   | Responsibility / Action in Loop                                                                                         |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| **Kube-Controller-Manager** | Houses default core loops like the `Deployment` or `Job` controllers to maintain replica counts.                        |
| **Kube-Scheduler**          | Loops through unscheduled Pods, calculates node placement scores, and assigns the Pod to a node.                        |
| **Kubelet**                 | Runs on each node, looping to match container runtime states with specifications from the API server.                   |
| **Custom Operators**        | Uses tools like [Kubebuilder](https://book.kubebuilder.io/) to extend the loop pattern to user-defined software stacks. |
هذا الجزء من النص ينقلنا من الإطار النظري إلى التنفيذ العملي، وهو الجزء المفضل لدي كمهندس معمارية (Architect)؛ لأنه يوضح كيف تعمل تروس (Kubernetes) معاً بتناغم تام.

إليك ترجمة وشرح كيف يُطبق نمط "حلقة المطابقة" (Reconciliation Loop) في مكونات Kubernetes الأساسية:

### ⚙️ كيف تعمل هذه المبادئ في المكونات الفعلية

يعتمد نظام Kubernetes البيئي بأكمله على نمط "الحلقة" هذا، وهو مقسم بين الأنظمة الداخلية الأساسية والامتدادات المخصصة:

#### 1. Kube-Controller-Manager (مدير متحكمات كوبرنيتيس)

- **الترجمة / المسؤولية:** يضم الحلقات الأساسية الافتراضية، مثل متحكمات الـ Deployment أو الـ Job، للحفاظ على أعداد النسخ المطلوبة (Replica counts).
    
- **شرح الـ DevOps Architect:** يعتبر هذا المكون بمثابة "المدير التنفيذي" داخل الـ Control Plane. فهو يحتوي على مجموعة من الـ Controllers التي تعمل بشكل دائم في الخلفية. على سبيل المثال، الـ Deployment Controller يظل يسأل باستمرار: _"هل عدد الـ Pods الفعلي يطابق العدد المطلوب؟"_. إذا قمت بتحديث التطبيق وطلبت 5 نسخ وكان الموجود 3 فقط، فسيقوم بإنشاء نسختين إضافيتين. وإذا زاد العدد عن المطلوب، فسيقوم بحذف الزيادة. هو التطبيق الحرفي لمبدأ **State Over Events** الذي تحدثنا عنه سابقاً.
    

#### 2. Kube-Scheduler (المجدول)

- **الترجمة / المسؤولية:** يمر في حلقة مستمرة على الـ Pods غير المجدولة، ويحسب درجات التقييم (Scores) لتحديد العقدة (Node) الأنسب، ثم يعين الـ Pod لتلك العقدة.
    
- **شرح الـ DevOps Architect:** عندما تطلب تشغيل Pod جديد: 
- - فإنه يبدأ بحالة "Pending" (بلا مأوى).
- دور الـ Scheduler هنا ليس تشغيل الـ Pod، بل تحديد **"أين"** يجب أن يعمل.
- يدور المجدول في حلقته ليفحص الموارد المتاحة في كل الـ Nodes (مثل الـ CPU والـ Memory)، ويأخذ في الحسبان القواعد المعقدة مثل (Affinity، Taints/Tolerations). بعد حساب "النقاط"، يختار الخادم الفائز ويربط (Binding) الـ Pod به.
    

#### 3. Kubelet (وكيل العقدة)

- **الترجمة / المسؤولية:** يعمل على كل عقدة (Node)، ويدور في حلقة مستمرة لمطابقة حالة تشغيل الحاويات (Container Runtime) مع المواصفات القادمة من الـ API server.
    
- **شرح الـ DevOps Architect:** الـ Kubelet هو "العميل الميداني" أو "كابتن السفينة" على مستوى كل خادم (Node). هو الذي يستلم الأوامر من الـ Control Plane (مثل: "الـ Scheduler اختار لك هذا الـ Pod لتشغيله"). يقوم الـ Kubelet بالتواصل مع الـ Container Runtime (مثل containerd أو Docker) لتشغيل الحاويات فعلياً. والأهم من ذلك، أنه يظل يراقبها محلياً؛ فإذا تعطلت حاوية داخل الـ Pod، سيكتشف الـ Kubelet ذلك في حلقته التالية ويحاول إعادة تشغيلها، وهو ما يمثل خط الدفاع الأول في مبدأ **Self-Healing**.
    

#### 4. Custom Operators (المشغلات المخصصة)

- **الترجمة / المسؤولية:** تستخدم أدوات مثل Kubebuilder لتوسيع نمط الحلقة ليشمل حزم البرمجيات (Software stacks) المعرفة من قِبل المستخدم.
    
- **شرح الـ DevOps Architect:** هنا يكمن السحر الحقيقي الذي جعل Kubernetes معياراً عالمياً. الـ Operators تتيح لك أخذ فكرة الـ "Reconciliation Loop" وتطبيقها على تطبيقاتك الخاصة. بدلاً من إدارة بنية تحتية صماء، يمكنك تعليم Kubernetes كيف يدير قاعدة بيانات مثل PostgreSQL أو أداة مثل Prometheus. الـ Operator يحتوي على Controller مخصص يفهم منطق تطبيقك (مثل كيفية أخذ نسخة احتياطية أو عمل ترقية دون توقف). بفضل الـ Operators، تحول Kubernetes من مجرد منصة تشغيل إلى نظام ذكي قادر على أتمتة دورة حياة أعقد التطبيقات بشكل ذاتي.




---
----


# Understanding the Kubernetes Controller Reconciliation Loop (client-go)

[![Luca Sepe](https://media.licdn.com/dms/image/v2/D4D03AQGgV6MvtKxbmg/profile-displayphoto-scale_100_100/B4DZ5ToQEuKwAc-/0/1779519524316?e=1790812800&v=beta&t=7RPtMsJ6exaFE6GDi1_E5ebZgKlXoHEsjFE0PElkV5c)
](https://www.linkedin.com/in/lucasepe/)
[## Luca Sepe](https://www.linkedin.com/in/lucasepe/)
Staff-level Go/Kubernetes Architect • Platform Engineering, Technical Discovery & Infrastructure Automation
December 14, 2025

This article introduces the reconciliation architecture used by Kubernetes controllers as implemented in [client-go](https://github.com/kubernetes/client-go).

Before building controllers, or controller frameworks, it is essential to understand what Kubernetes controllers actually do - and, more importantly, what they deliberately do not do.

## Preamble — Why Understanding the Reconciliation Loop Comes First

Before introducing a new controller framework, it is necessary to pause and answer a more fundamental question:

> What problem are Kubernetes controllers actually solving?

Kubernetes controllers are often described as _“event-driven”_ systems, but this description is misleading. Events exist, but they are not the contract. The contract is **state convergence under failure**. ==**تقارب الحالة في ظل الفشل**==

The controller reconciliation loop implemented in [client-go](https://github.com/kubernetes/client-go) is the result of years of production experience with: 
	1- unreliable event streams ==تدفقات أحداث غير موثوقة==, 
	2- partial system failures, 
	3- process restarts, 
	4- network partitions, 
	5- duplicated and 
	6- out-of-order notifications ==إشعارات تعطل الخدمة==.

As a consequence ==ونتيجةً لذلك==, Kubernetes controllers are intentionally designed around ==صُمِّمَ عمداً ليتمركز حول== a very specific set of principles:
- state is authoritative, events are hints ==الحالة لها الكلمة الفصل، والأحداث مجرد إشارات.==
- correctness beats immediacy ==الصحة تتفوق على الفورية==
- retries are expected, not exceptional ==تُعد عمليات إعادة المحاولة أمراً متوقعاً، وليست استثناءً.==
- reconciliation must be idempotent ==يجب أن تكون عملية المصالحة قابلة للتكرار==
- components must be restart-safe ==يجب أن تكون المكونات آمنة عند إعادة التشغيل.==

When building a controller framework without first internalizing these constraints, it is easy to: 
	- over-trust events, 
	- couple logic too tightly to watches, ==ربط المنطق ارتباطاً وثيقاً للغاية بالساعات== 
	- leak state across reconciliations, ==تسرب الحالة عبر عمليات المواءمة==
	- accidentally introduce ordering assumptions, ==إدخال افتراضات تتعلق بالترتيب عن غير قصد== 
	- confuse convenience with correctness. ==الخلط بين الملاءمة والصواب==

Many _“simplified”_ controller frameworks fail not because they are missing features, but because they subtly violate one of these principles.

This series starts by dissecting the [client-go](https://github.com/kubernetes/client-go) reconciliation architecture not to replicate it blindly, but to understand: 
 - which components are essential, 
 - which invariants must be preserved, 
 - which abstractions can be safely reimagined outside Kubernetes.

Only after understanding why the reconciliation loop is structured the way it is does it make sense to design a framework that borrows its ideas while adapting them to different domains, data models, or operational constraints.

In short:

> You cannot simplify what you do not first understand.

The rest of this article series builds on that premise.

## Controllers Are State Reconcilers, Not Event Handlers
==المتحكّمات هي أدوات لمواءمة الحالة، وليست معالجات للأحداث==

At a high level, a Kubernetes controller continuously works to make the **observed state** of the system converge toward a **desired state**.

> This is fundamentally different from traditional event-driven systems.

![Article content](https://media.licdn.com/dms/image/v2/D4D12AQFUv4Y-VheQvw/article-inline_image-shrink_400_744/B4DZsck.F8IsAY-/0/1765711012646?e=1790812800&v=beta&t=fZEZ_RoOmw81nJ4_ddDIFGT84EzuyQkFvL048uy2sY4)

A controller:

- does not react to events directly
- does not assume events are complete or ordered
- does not persist long-lived internal state ==لا يحتفظ بحالة داخلية طويلة الأمد==

Instead, it repeatedly:

1. Observes the current state
2. Computes what *should* exist
3. Applies changes until convergence is reached

This design is intentional and foundational to Kubernetes’ resilience.

## High-Level Architecture of a client-go Controller

The controller pattern implemented by client-go can be divided into three major subsystems:

1. State observation (List + Watch)
2. Local caching and deduplication ==التخزين المؤقت المحلي وإلغاء التكرار==
3. Work scheduling and reconciliation

Each box exists to solve a very specific failure mode

![client-go controller pattern: each box exists to solve a very specific failure mode](https://media.licdn.com/dms/image/v2/D4D12AQEL3-PTwBf1XA/article-inline_image-shrink_1500_2232/B4DZsduq.KLQAU-/0/1765730333053?e=1790812800&v=beta&t=dp4q1Az3Il_dbKNmC3On8XSZFazJld7me__181bqm2I)

each box exists to solve a very specific failure mode

### List and Watch: Authoritative State vs Optimizations

The Kubernetes API exposes two primitives:

- [List](https://github.com/kubernetes/client-go/blob/a296bd743c2dd954f56664f6ee7bc8558f7d8e32/tools/cache/listwatch.go#L42): returns a full snapshot of current state
- [Watch](https://github.com/kubernetes/client-go/blob/a296bd743c2dd954f56664f6ee7bc8558f7d8e32/tools/cache/listwatch.go#L80): streams incremental changes

Controllers rely on both, but they do not trust _Watch_ alone.

Key properties:

- watches can disconnect
- events can be missed
- lists are always authoritative

> Design principle: _List_ establishes correctness, _Watch_ improves latency

### Reflector and DeltaFIFO: Collapsing Event Noise

The [Reflector](https://github.com/kubernetes/client-go/blob/master/tools/cache/reflector.go#L58) is responsible for:

- Performing List
- Establishing Watch
- Feeding changes into a queue

That queue is [DeltaFIFO](https://github.com/kubernetes/client-go/blob/master/tools/cache/delta_fifo.go).

![Article content](https://media.licdn.com/dms/image/v2/D4D12AQGxqF3yLgSFKw/article-inline_image-shrink_1500_2232/B4DZsdxqrCIgAU-/0/1765731118126?e=1790812800&v=beta&t=cQcI4Ql3QWMDHHRSAtjLJqDGcykt_oysZEVai1wb4e0)

Multiple events for the same object collapse into one entry.This is critical:

- controllers should not process every event
- controllers should process the latest state

### DeltaFIFO: State over Events

DeltaFIFO does not represent a stream of events.

> It represents pending reconciliation work per key

![Article content](https://media.licdn.com/dms/image/v2/D4D12AQFoLWqDyR1gMA/article-inline_image-shrink_1000_1488/B4DZsdycARH4AQ-/0/1765731320279?e=1790812800&v=beta&t=jn__X6grAcDsfUwJEz1aQ8KybuEqdryMw67dWqd-lvg)

The controller never reasons about: how many updates happened, in what order, whether something was added then deleted.

> It only reasons about what exists now.

## SharedIndexInformer: The Read Model

The [SharedInformer](https://github.com/kubernetes/client-go/blob/master/tools/cache/shared_informer.go) combines all observation machinery into a single abstraction.

![Article content](https://media.licdn.com/dms/image/v2/D4D12AQG_byY_QyHZ9w/article-inline_image-shrink_1500_2232/B4DZsdzNBDL0AY-/0/1765731520989?e=1790812800&v=beta&t=lc39_xylrSe_GttkYa7BWVeBj5A77QIA5p6r96DrwSA)

Key design choice:

- controllers read from a local cache
- controllers do not query the API server on every reconciliation

> This dramatically reduces load and improves scalability.

## WorkQueue: The Decoupling Boundary

![Article content](https://media.licdn.com/dms/image/v2/D4D12AQHi4y8D0MvwrQ/article-inline_image-shrink_1500_2232/B4DZsdzmb2JIAU-/0/1765731625149?e=1790812800&v=beta&t=jN7KPVBbo1s8g-G0v-usygHOGk7AzqH4faOr8NzGTP8)

The [WorkQueue](https://github.com/kubernetes/client-go/blob/master/util/workqueue/queue.go) provides:

- deduplication
- backpressure
- rate limiting
- retry semantics

Without it, controllers would be fragile and unscalable.

## The Controller Worker Loop

client-go deliberately does not implement the controller logic itself. Instead, it provides building blocks. A typical worker loop looks like this:

![Article content](https://media.licdn.com/dms/image/v2/D4D12AQF7rGyiLxS8xA/article-inline_image-shrink_1500_2232/B4DZsd0kYzLcAU-/0/1765731878871?e=1790812800&v=beta&t=hxN9XGDzyu82dJvQB0iHLqnAmiz7YLzDLRgtWekDTSo)

This loop encodes several invariants:

- workers are stateless
- errors are retryable
- success resets backoff

## End-to-End Reconciliation Flow

Putting everything together:

![Article content](https://media.licdn.com/dms/image/v2/D4D12AQGpooHmMX4G2A/article-inline_image-shrink_1000_1488/B4DZsd09gKLcAQ-/0/1765731981799?e=1790812800&v=beta&t=kDvIUav0dmmFvUWSzc-cp3aatPPPoQyJiMQmfN07eSE)

### What This Architecture Explicitly Avoids

Controller **does NOT**:

- trust event order
- assume delivery guarantees
- store long-lived state
- act on stale objects

## Closing Thoughts

Before building a controller framework, you must internalize one idea:

> The reconciliation loop is a correctness machine, not an event processor.

In the next article, we will map this architecture to a minimal controller framework, inspired by client-go - and explain which pieces are essential, which are optional, and which can be safely redesigned.