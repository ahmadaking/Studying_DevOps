

هنا هنبدأ نشوف **القوة الحقيقية لـKubernetes**.

في L1 قلنا:

> Kubernetes عنده Desired State، ويعمل Reconciliation باستمرار.

وفي L2 قلنا:

> الـPod هو أصغر وحدة Scheduling، لكنه ephemeral، وعادة لا نديره مباشرة.

الآن السؤال:

> **مين يدير الـPods ويضمن إن العدد والحالة المطلوبة موجودين؟**

الإجابة تبدأ بـ:

**Deployment → ReplicaSet → Pod**

---

# 1. المشكلة في إدارة الـPod مباشرة

افترض أنك عملت:

```
Pod
└── customer-portal
```

والـPod شغال.

لكن بعد فترة:

```
Pod
   ↓
Node failure
   ↓
Pod gone
```

لو أنت عامل الـPod مباشرة، Kubernetes لا يعرف أنك تقصد:

> "أنا عايز دائمًا نسخة من التطبيق ده موجودة."

أنت فقط قلت له:

> "شغّل لي Pod."

وده فرق ضخم.

---

# 2. Desired State

بدل ما تقول:

> شغل Pod.

تقول:

> **I want 3 replicas of my application.**

فتصبح:

```
Desired State:

customer-portal
replicas = 3
```

Kubernetes يبدأ يعمل reconciliation:

```
Desired = 3
Actual  = 3

        ↓

Everything OK
```

لكن:

```
Desired = 3
Actual  = 2

        ↓

Create another Pod
```

وهنا ندخل على **ReplicaSet**.

---

# 3. ReplicaSet

الـReplicaSet مسؤول بشكل أساسي عن:

> **Maintaining a stable number of identical Pods.**

مثلاً:

```
ReplicaSet
replicas = 3
        │
        ├── Pod A
        ├── Pod B
        └── Pod C
```

لو Pod B مات:

```
ReplicaSet
    │
    ├── Pod A
    ├── Pod B ❌
    └── Pod C
```

ReplicaSet يلاحظ:

```
Desired = 3
Actual = 2
```

فيعمل:

```
Create Pod D
```

فتعود:

```
ReplicaSet
    │
    ├── Pod A
    ├── Pod C
    └── Pod D
```

**ده هو self-healing.**

---

# 4. إذن لماذا نحتاج Deployment؟

سؤال ممتاز.

ReplicaSet يحل:

> **How many Pods should exist?**

لكن التطبيق يحتاج أكثر من ذلك.

مثلاً:

> أنا عايز أغير نسخة التطبيق من `v1` إلى `v2`.

ماذا نفعل؟

عندك:

```
ReplicaSet v1
├── Pod v1
├── Pod v1
└── Pod v1
```

نريد:

```
ReplicaSet v2
├── Pod v2
├── Pod v2
└── Pod v2
```

ونريد الانتقال **بدون downtime**.

هنا يأتي:

**Deployment**

---

# 5. Deployment

الـDeployment هو abstraction أعلى من ReplicaSet.

العلاقة:

```
Deployment
     │
     ▼
ReplicaSet
     │
     ▼
Pods
     │
     ▼
Containers
```

الـDeployment مسؤول عن أشياء مثل:

- managing ReplicaSets
- rolling updates
- rollback
- desired replicas
- deployment history

بينما ReplicaSet مسؤول عن:

> maintaining the desired number of Pods.

---

# 6. الصورة الكاملة

خلي الصورة دي ثابتة في دماغك:

```
                  Deployment
                       │
                       │ manages
                       ▼
                  ReplicaSet
                       │
                       │ manages
                       ▼
                  ┌────┼────┐
                  ▼    ▼    ▼
                Pod   Pod   Pod
                 │     │     │
                 ▼     ▼     ▼
              Container...
```

لكن عمليًا أثناء الـRolling Update ممكن يكون عندك أكثر من ReplicaSet في نفس الوقت.

وهذه نقطة سنصل لها بعد قليل.

---

# 7. أول Deployment

مثلاً:

```
apiVersion: apps/v1
kind: Deployment

metadata:
  name: customer-portal

spec:
  replicas: 3

  selector:
    matchLabels:
      app: customer-portal

  template:
    metadata:
      labels:
        app: customer-portal

    spec:
      containers:
        - name: customer-portal
          image: nginx:1.27
          ports:
            - containerPort: 80
```

خلينا نفككه.

---

# 8. `kind: Deployment`

```
kind: Deployment
```

معناها:

> هذا object هو Deployment.

والـDeployment موجود في API group:

```
apiVersion: apps/v1
```

---

# 9. `replicas: 3`

```
replicas: 3
```

دي Desired State.

أنت تقول:

> I want 3 Pods.

مش:

> Create Pod 1, Pod 2, Pod 3.

Kubernetes هو اللي يقرر كيف يحقق ذلك.

---

# 10. `selector`

```
selector:
  matchLabels:
    app: customer-portal
```

دي مهمة جدًا.

الـDeployment يحتاج يعرف:

> ما هي الـPods التي تنتمي لهذا workload؟

عن طريق Labels.

---

# 11. Labels

الـPod template يحتوي:

```
labels:
  app: customer-portal
```

والـDeployment يقول:

```
matchLabels:
  app: customer-portal
```

فتصبح العلاقة:

```
Deployment
     │
     │ selector:
     │ app=customer-portal
     ▼
Pods
app=customer-portal
```

---

# 12. ليه الـLabels مهمة؟

لأن Kubernetes يعتمد عليها في أشياء كثيرة جدًا:

- Deployments
- Services
- ReplicaSets
- scheduling بعض الحالات
- monitoring
- policies

مثلاً:

```
Pod A
app=frontend

Pod B
app=frontend

Pod C
app=backend
```

تقدر تقول:

```
app=frontend
```

وتتعامل مع المجموعة.

---

# 13. `template`

الجزء ده:

```
template:
  metadata:
    labels:
      app: customer-portal

  spec:
    containers:
      - name: customer-portal
        image: nginx:1.27
```

ده **Pod template**.

يعني Deployment يقول:

> لما أحتاج إنشاء Pods، استخدم هذا الشكل.

فتصبح:

```
Deployment
     │
     │ Pod Template
     ▼
ReplicaSet
     │
     ├── Pod
     ├── Pod
     └── Pod
```

---

# 14. ماذا يحدث عند `kubectl apply`؟

لنفترض:

```
kubectl apply -f deployment.yaml
```

الـflow:

```
kubectl
   │
   ▼
API Server
   │
   ▼
Deployment object
   │
   ▼
Deployment Controller
   │
   ▼
ReplicaSet
   │
   ▼
Pods
```

ثم Scheduler:

```
Pods
 │
 ▼
Scheduler
 │
 ├── Node 1
 ├── Node 2
 └── Node 3
```

ثم:

```
kubelet
   ↓
container runtime
   ↓
containers
```

---

# 15. ليه فيه Deployment Controller؟

لأن Deployment نفسه declarative.

أنت تقول:

```
Deployment:
replicas = 3
image = nginx:1.27
```

Deployment Controller يترجم المطلوب إلى ReplicaSet.

ReplicaSet Controller يضمن عدد الـPods.

يعني عندنا طبقات من controllers.

```
Desired State
      │
      ▼
Deployment Controller
      │
      ▼
ReplicaSet
      │
      ▼
ReplicaSet Controller
      │
      ▼
Pods
```

ودي نقطة مهمة جدًا لفهم Kubernetes architecture.

---

# 16. Self-Healing عمليًا

أنت عندك:

```
Deployment
replicas = 3
```

والواقع:

```
Pod A
Pod B
Pod C
```

نفترض:

```
Pod B → crash
```

فيصبح:

```
Desired = 3
Actual = 2
```

ReplicaSet controller يعمل reconciliation.

ثم:

```
Pod D created
```

فتعود:

```
A
C
D
```

الـapplication رجع إلى 3 replicas.

**أنت لم تفعل شيئًا يدويًا.**

وده معنى:

> Self-healing.

---

# 17. الآن نصل للنقطة المهمة جدًا: Rolling Update

افترض أن Production شغال:

```
Deployment
     │
 ReplicaSet v1
     │
 ├── Pod v1
 ├── Pod v1
 └── Pod v1
```

وعايز:

```
nginx:1.27
      ↓
nginx:1.28
```

غيرت:

```
image: nginx:1.28
```

وعملت:

```
kubectl apply -f deployment.yaml
```

ماذا يحدث؟

**Kubernetes لا يقتل الثلاثة مرة واحدة افتراضيًا.**

Deployment ينشئ ReplicaSet جديد:

```
Deployment
   │
   ├── ReplicaSet v1
   │      ├── Pod v1
   │      ├── Pod v1
   │      └── Pod v1
   │
   └── ReplicaSet v2
          ├── Pod v2
          └── ...
```

ثم يبدأ ينقل workload من v1 إلى v2.

---

# 18. Rolling Update

بشكل مبسط:

```
Initial:

v1 v1 v1
```

ثم:

```
v1 v1 v2
```

ثم:

```
v1 v2 v2
```

ثم:

```
v2 v2 v2
```

وبالتالي:

```
Old ReplicaSet
      ↓
scaled down

New ReplicaSet
      ↓
scaled up
```

---

# 19. لماذا هذا أفضل من Recreate؟

لو عملت:

```
Kill all v1
     ↓
Start v2
```

ممكن تحصل:

```
No Pods
   ↓
Downtime
```

أما Rolling Update:

```
Old Pods
   +
New Pods
```

فيقلل أو يمنع downtime، بشرط أن يكون التطبيق والـdeployment strategy مصممين بشكل صحيح.

---

# 20. `maxUnavailable`

Kubernetes يسمح لك تتحكم في الـrolling update.

مثلاً:

```
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxUnavailable: 1
```

يعني بشكل مبسط:

> لا تسمح بأن يزيد عدد الـPods غير المتاحة عن الحد المحدد أثناء الـrollout.

---

# 21. `maxSurge`

مثلاً:

```
maxSurge: 1
```

يعني Kubernetes يمكنه مؤقتًا تشغيل Pod إضافي فوق العدد المطلوب.

لو عندك:

```
replicas = 3
```

قد يصبح مؤقتًا:

```
4 Pods
```

أثناء الـrollout.

مثلاً:

```
Before:
v1 v1 v1

During:
v1 v1 v1 v2

Then:
v1 v1 v2 v2

Then:
v1 v2 v2 v2

Finally:
v2 v2 v2
```

ده أحد أسباب قوة الـRolling Update.

---

# 22. لكن هنا توجد مشكلة

افترض أن `v2` فيها bug.

أنت بدأت rollout:

```
v1 v1 v1
     ↓
v1 v1 v2
     ↓
v1 v2 v2
```

ثم:

```
v2 = broken
```

ماذا تفعل؟

**Rollback.**

---

# 23. Rollback

Kubernetes يحتفظ بتاريخ الـDeployment revisions.

تقدر تشوف:

```
kubectl rollout history deployment/customer-portal
```

وتعمل rollback:

```
kubectl rollout undo deployment/customer-portal
```

فتعود إلى النسخة السابقة.

مفهوميًا:

```
v1
 ↓
v2
 ↓
v3 ❌
 ↓
rollback
 ↓
v2
```

وده مهم جدًا في production.

---

# 24. `kubectl rollout status`

لمتابعة rollout:

```
kubectl rollout status deployment/customer-portal
```

وممكن تشوف:

```
Waiting for deployment...
deployment successfully rolled out
```

---

# 25. Scaling

الـDeployment يخليك تغير:

```
replicas: 3
```

إلى:

```
replicas: 10
```

أو مباشرة:

```
kubectl scale deployment customer-portal --replicas=10
```

فيصبح:

```
Deployment
replicas = 10
      │
      ▼
ReplicaSet
      │
 ┌────┼────┬────┬────┐
 ▼    ▼    ▼    ▼    ...
Pod  Pod  Pod  Pod
```

لكن هنا سؤال Senior:

> **هل scaling replicas دائمًا هو أفضل طريقة للـscaling؟**

لا.

لأنك ممكن تحتاج:

**Horizontal Pod Autoscaler — HPA**

وسندرسه لاحقًا.

---

# 26. Deployment لا يشغل الـContainers بنفسه

دي نقطة لازم تثبت.

الـDeployment:

```
doesn't run containers
```

هو يعمل على مستوى الـdesired state.

السلسلة:

```
Deployment
   ↓
ReplicaSet
   ↓
Pod
   ↓
Container
```

أما تنفيذ الـcontainer فعليًا في الـWorker:

```
kubelet
   ↓
container runtime
```

---

# 27. Deployment vs ReplicaSet vs Pod

احفظ الفرق ده:

|Object|مسؤول عن ماذا؟|
|---|---|
|**Pod**|تشغيل مجموعة containers كوحدة واحدة|
|**ReplicaSet**|ضمان عدد معين من Pods|
|**Deployment**|إدارة rollout والـReplicaSets والـdesired state للتطبيق|

أو بشكل أبسط:

```
Pod
↓
"Run this workload"

ReplicaSet
↓
"Keep N Pods alive"

Deployment
↓
"Manage versions and rollouts of those Pods"
```

---

# 28. Production Architecture

لو عندك application production:

```
Deployment
replicas=3
       │
       ▼
ReplicaSet
       │
 ┌─────┼─────┐
 ▼     ▼     ▼
Pod   Pod   Pod
 │     │     │
App   App   App
```

وبعدها عادة تحتاج:

```
                    Deployment
                         │
                     ReplicaSet
                         │
                 ┌───────┼───────┐
                 ▼       ▼       ▼
                Pod     Pod     Pod
                 │       │       │
                 └───────┼───────┘
                         │
                      Service
                         │
                      Clients
```

**Service** سنأخذه لاحقًا، لكن وجوده هنا مهم حتى تفهم الصورة.

---

# 29. سؤال Senior مهم جدًا

> Why not just use a ReplicaSet and skip Deployment?

الإجابة:

ممكن تقنيًا.

لكن Deployment يوفر abstraction أعلى لإدارة lifecycle والـrollout:

- versioning
- rolling updates
- rollback
- ReplicaSet management

فغالبًا في التطبيقات stateless:

```
Deployment
    ↓
ReplicaSet
    ↓
Pods
```

هو الـstandard approach.

---

# 30. سؤال أصعب

> What happens if a Pod created by a Deployment dies?

الإجابة:

```
Pod dies
   ↓
ReplicaSet controller detects
   ↓
Actual replicas < desired replicas
   ↓
New Pod created
```

**Deployment نفسه ليس المسؤول المباشر عن إعادة إنشاء الـPod.**

دي نقطة ممتازة لو قلتها في interview.

---

# 31. سؤال أصعب

> What happens if a Node dies and it contains two Pods belonging to the same Deployment?

مثلاً:

```
Node 1
├── Pod A
└── Pod B

Node 2
└── Pod C
```

Node 1 مات.

يبقى:

```
Actual = 1
Desired = 3
```

الـReplicaSet controller يحاول يعوض الـPods المفقودة.

لكن:

**مين يقرر الـNode الجديد؟**

الـScheduler.

```
ReplicaSet
    ↓
Creates replacement Pods
    ↓
Scheduler
    ↓
Chooses available nodes
```

ودي إجابة Senior ممتازة لأنها بتوضح responsibilities المختلفة.

---

# 32. أهم نقطة معمارية في L3

Kubernetes مش عبارة عن:

```
Deployment → start 3 containers
```

بل:

```
                 Desired State
                      │
                      ▼
                 Deployment
                      │
               manages versions
                      │
                      ▼
                 ReplicaSet
                      │
                maintains count
                      │
                      ▼
                    Pods
                      │
               scheduled by
                      │
                      ▼
                  Scheduler
                      │
                      ▼
                   Node
                      │
                    kubelet
                      │
               container runtime
                      │
                      ▼
                  Container
```

ده الـmental model اللي أريدك تثبته.

---

# 33. Troubleshooting Scenario

افترض:

```
kubectl get deployment
```

ويظهر:

```
NAME              READY   UP-TO-DATE   AVAILABLE
customer-portal   2/3     3            2
```

إيه اللي ممكن يكون حاصل؟

معناه:

```
Desired = 3
Updated = 3
Available = 2
```

ممكن مثلًا:

- Pod واحد مش Ready
- application failed health check
- container crashed
- insufficient resources
- image problem
- scheduling issue

أول خطواتك:

```
kubectl get pods
```

ثم:

```
kubectl describe pod <pod>
```

ثم:

```
kubectl logs <pod>
```

ولو container restart:

```
kubectl logs <pod> --previous
```

ثم Events.

دي methodology هنوسعها جدًا في Kubernetes Troubleshooting.

---

# 34. نقطة مهمة جدًا: Running ≠ Available

مثلاً:

```
Pod:
STATUS = Running
READY = 0/1
```

Deployment قد يعتبره **غير Available**.

وده سبب مهم إننا لاحقًا لازم نفهم:

- Readiness Probe
- Liveness Probe
- Startup Probe

لأن الـRolling Update لا ينبغي أن يعتبر Pod جديدًا healthy فقط لأنه process بدأ.

---

# 35. Senior Interview Questions — L3

دلوقتي دي أسئلة لازم تكون قادر تجاوب عليها:

### Basic

1. What is a Deployment?
2. What is a ReplicaSet?
3. Why do we need ReplicaSet?
4. Why do we normally use Deployment instead of creating Pods directly?
5. What's the relationship between Deployment, ReplicaSet and Pod?

### Architecture

6. Who creates the ReplicaSet?
7. Who creates the Pods?
8. Who schedules the Pods?
9. What happens when a Pod dies?
10. What happens when a Node dies?

### Rollouts

11. How does a rolling update work?
12. What is `maxUnavailable`?
13. What is `maxSurge`?
14. How do you rollback a Deployment?
15. Why is a rolling update better than killing all old Pods first?

### Senior

16. **What happens internally when you change the image in a Deployment?**
17. **Why does Kubernetes need both Deployment and ReplicaSet?**
18. **What happens if the new version is running but not Ready?**
19. **How would you perform a zero-downtime deployment?**
20. **How would you troubleshoot a Deployment stuck at 2/3 available?**

---

# الخلاصة

في L1 تعلمنا:

```
Kubernetes
    ↓
Desired State
    ↓
Reconciliation
```

في L2:

```
Pod
    ↓
Smallest scheduling unit
```

وفي L3 جمعنا الاثنين:

```
Deployment
      ↓
ReplicaSet
      ↓
Pods
      ↓
Containers
```

والـcore behavior:

```
Desired = 3
Actual  = 3
      ↓
    Fine

Desired = 3
Actual  = 2
      ↓
ReplicaSet reconciles
      ↓
New Pod
```

ثم أضفنا:

```
Deployment
    ↓
Rolling Update
    ↓
New ReplicaSet
    ↓
New Pods
    ↓
Old ReplicaSet scales down
```

**وده أول مكان بدأنا فيه نشوف Kubernetes كـplatform declarative حقيقية، مش مجرد طريقة لتشغيل containers.**

الدرس التالي **L4: Kubernetes Services + Service Discovery**، وده هيجاوب على مشكلة مهمة جدًا تركناها في L2:

> **لو الـPod IP بيتغير كل مرة، إزاي الـFrontend يعرف يوصل للـBackend؟**

ومن هنا هنبدأ ندخل فعليًا في **Kubernetes Networking**.