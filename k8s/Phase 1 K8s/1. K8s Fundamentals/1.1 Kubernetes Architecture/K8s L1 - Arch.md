---
type: lesson
domain: kubernetes
phase: fundamentals
level: intermediate
status: review
priority: high
lesson: L01
topics:
prerequisites:
---
# Kubernetes — Lesson 1



## لماذا Kubernetes؟ وما الذي يحدث داخل الـCluster؟

قبل ما نلمس `Pod` أو `Deployment` أو YAML، لازم نفهم **المشكلة التي جاء Kubernetes ليحلها**.

---

## 1. المشكلة التي يحلها Kubernetes

تخيل عندك application اسمه:

```
customer-portal
```

في البداية عندك Container واحد:

```
Server
└── Docker
    └── customer-portal
```

الأمور بسيطة.

لكن التطبيق نجح، وبقى عندك:

```
10,000 users
```

فقلت:

> محتاج أشغل 5 instances من التطبيق.

فتصبح:

```
Server
├── customer-portal-1
├── customer-portal-2
├── customer-portal-3
├── customer-portal-4
└── customer-portal-5
```

ثم تبدأ المشاكل.

---

### المشكلة الأولى: Container مات

مثلاً:

```
customer-portal-3
        ↓
      CRASH
```

مين هيشغله تاني؟

Docker ممكن يعمل restart للـcontainer.

لكن ماذا لو:

```
Server itself dies
```

؟

هنا المشكلة أكبر.

---

## 2. طيب نستخدم أكثر من Server

نعمل:

```
             Load Balancer
                  │
        ┌─────────┼─────────┐
        ▼         ▼         ▼
      Server1   Server2   Server3
        │         │         │
      App1      App2      App3
      App2      App3      App1
```

جميل.

لكن الآن عندنا مشاكل جديدة:

- مين يقرر الـcontainer يروح على أي server؟
- ماذا لو Server2 مات؟
- مين يعوض الـinstances؟
- مين يوزع الـtraffic؟
- إزاي تعمل deployment جديد؟
- إزاي تعمل rollback؟
- إزاي تزود instances؟
- إزاي تعرف أي server عليه workload؟
- إزاي تمنع application من استهلاك كل resources؟
- إزاي تعمل كل ده على 100 أو 1000 server؟

وهنا تظهر فكرة **orchestration**.

---

## 3. Container Runtime vs Container Orchestration

دي نقطة مهمة جدًا.

### Docker

Docker يهتم أساسًا بتشغيل الـcontainers.

```
Docker
   ↓
Run containers
```

أما Kubernetes:

```
Kubernetes
      ↓
Manage containers/workloads
      ↓
Scheduling
Scaling
Networking
Service discovery
Self-healing
Rolling updates
Configuration
Storage
```

بمعنى:

> Docker يشغل الـcontainer، Kubernetes يدير الـworkload والـplatform المحيطة به.

وفي Kubernetes الحديثة، الـcontainer runtime مش لازم يكون Docker؛ Kubernetes يتعامل مع runtimes متوافقة مع **CRI**  (Container Runtime Interface) مثل containerd وCRI-O. 
see more information : ![CRI](CRI.md)



وده سؤال ممكن يجي لك:

> **Does Kubernetes require Docker?**

الإجابة:

**No.**

---

## 4. الفكرة الأساسية في Kubernetes

أهم concept في Kubernetes هو:

> **Declarative desired state**

يعني بدل ما تقول:

> "شغللي container رقم 1، وبعده container رقم 2..."

أنت تقول:

> "أنا عايز يكون عندي 3 replicas من التطبيق ده."

مثلاً:

```
replicas: 3
```

Kubernetes هو اللي يحاول باستمرار يخلي الواقع يطابق المطلوب.

---

## 5. Desired State vs Actual State

دي من أهم الأفكار في Kubernetes.

عندك:

```
Desired State

customer-portal
replicas = 3
```

والواقع:

```
Actual State

Pod 1   Running
Pod 2   Running
Pod 3   Running
```

كل شيء تمام.

لكن:

```
Pod 2
  ↓
CRASH
```

فيصبح:

```
Desired = 3

Actual = 2
```

Kubernetes يلاحظ:

```
3 desired
2 actual
```

فيعمل:

```
Create another Pod
```

فتعود:

```
Desired = 3
Actual = 3
```

**هذه هي جوهرة Kubernetes.**

---

## 6. Kubernetes ليس مجرد "Docker manager"

لو سألك interviewer:

> What is Kubernetes?

ما تقولش فقط:

> "Kubernetes is a container orchestration platform."

دي صحيحة، لكنها سطحية.

الأفضل:

> **Kubernetes is a declarative platform for orchestrating and managing containerized workloads. 
> It continuously reconciles the actual state of the system with the desired state, while providing :
> 	- scheduling, 
> 	- service discovery, 
> 	- networking, 
> 	- scaling, 
> 	- self-healing 
> 	- and deployment capabilities.**

دي إجابة أقرب لمستوى Senior.

---

## 7. Kubernetes Cluster

دلوقتي نبدأ الـarchitecture.

![IMG-20260811222910391](../../../../../Attachment/IMG-20260811222910391.png)

![IMG-20260811222934811](../../../../../Attachment/IMG-20260811222934811.png)

Kubernetes عنده **Cluster**.

الـCluster عبارة عن مجموعة من machines بتشغل Kubernetes workloads.

بشكل مبسط:

```
                    Kubernetes Cluster
                           │
              ┌────────────┴────────────┐
              │                         │
         Control Plane              Worker Nodes
              │                         │
       ┌──────┼──────┐           ┌──────┼──────┐
       │      │      │           │      │      │
      API   etcd  Controllers   Node1  Node2  Node3
```


![IMG-20260811222228956](../../../../../Attachment/IMG-20260811222228956.png)

عندنا نوعين أساسيين:

### Control Plane

العقل الإداري للـcluster.

### Worker Nodes

المكان الذي يتم فيه تشغيل الـworkloads.

---

## 8. Control Plane

الـControl Plane يحتوي على مكونات أساسية.

أهمها:

```
API Server
etcd
Scheduler
Controller Manager
```

خلينا نفهمهم واحد واحد.




---

## 9. kube-apiserver - The Front Door of the Cluster

ده أهم component في Kubernetes architecture.
![IMG-20260811222415698](../../../../../Attachment/IMG-20260811222415698.png)

فكر فيه كأنه:

> **البوابة الرسمية للـcluster.**

أي حد عايز يتعامل مع Kubernetes غالبًا يتعامل مع الـAPI Server.

مثلاً:

```
kubectl get pods
```

أنت مش بتكلم الـPod مباشرة.

الـflow تقريبًا:

```
kubectl
   │
   ▼
kube-apiserver
   │
   ▼
Kubernetes API
```

والـAPI Server مسؤول عن استقبال ومعالجة الـAPI requests.

---

## 10. etcd - The Cluster’s Memory

دي من أهم النقاط التي يجب أن تفهمها.

`etcd` عبارة عن:

> **Distributed key-value store used by Kubernetes to persist cluster state.**

يعني Kubernetes يحتاج مكانًا يخزن فيه information عن حالة الـcluster.

مثلاً:

```
What Deployments exist?
What Pods are desired?
What Services exist?
What ConfigMaps exist?
What Nodes exist?
```

وغيرها من Kubernetes objects/state.

بشكل مبسط:

```
             API Server
                  │
                  ▼
                etcd
                  │
         Cluster state
```

### نقطة مهمة جدًا

**etcd لا يشغل الـcontainers.**

هو يخزن الـstate.

---

## 11. Scheduler -  The Decision Maker

عندنا Pod مطلوب تشغيله.

لكن عندنا:

```
Node 1
Node 2
Node 3
```

مين يقرر الـPod يروح فين؟

**kube-scheduler.**

مثلاً:

```
New Pod
   │
   ▼
Scheduler
   │
   ├── Node1 ❌
   ├── Node2 ✅
   └── Node3 ❌
```

فيختار Node2.

لكن الاختيار ليس عشوائيًا.

Scheduler ينظر إلى أشياء مثل:

- resource requests
- node constraints
- affinity  ==التقارب== : a scheduling rule that attracts workloads (like Kubernetes pods) to specific nodes or keeps related pods close together
- taints/tolerations : ==Kubernetes mechanisms that work together to let nodes repel a set of pods or ensure they are not placed on inappropriate nodes==.
- topology : ==refers to how cluster resources, workloads, and network paths are distributed across physical or logical failure domains==—such as nodes, racks, availability zones, and regions.
- وغيرها

وسندرس هذه بالتفصيل لاحقًا.

---

## 12. Controller Manager - The Cluster’s Automation Engine

دي واحدة من أهم أفكار Kubernetes.

Kubernetes عنده **Controllers**.

الـController يراقب:

```
Desired State
        vs
Actual State
```

ويحاول يعمل reconciliation.

مثلاً:

```
Desired:
3 Pods

Actual:
2 Pods
```

Controller يقول:

> Something is wrong.

ويحاول تصحيح الحالة.

---

## 13. الـReconciliation Loop ==حلقة المصالحة==

دي عبارة لازم تحفظ **فكرتها** وليس الكلمة فقط.
A reconciliation loop is ==a continuous control pattern that compares a system's desired state with its actual runtime state and takes corrective action to eliminate any differences==

الـcontroller يعمل بشكل مستمر تقريبًا:

```
       ┌───────────────────┐
       │ Desired State     │
       │ replicas = 3      │
       └─────────┬─────────┘
                 │
                 ▼
       ┌───────────────────┐
       │   Actual State    │
       │   replicas = 2    │
       └─────────┬─────────┘
                 │
                 ▼
          Reconciliation
                 │
                 ▼
          Create Pod
                 │
                 ▼
       Actual State = 3
                 │
                 └───────────┐
                             │
                             ▼
                       Check again
```

**دي واحدة من أهم الأفكار التي تفسر Kubernetes كله.**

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
---

## 14. Worker Node

دلوقتي نروح للـWorker.

الـWorker Node عادة يحتوي على:

```
Worker Node
├── kubelet
├── container runtime
└── kube-proxy
```

![IMG-20260811224927370](../../../../../Attachment/IMG-20260811224927370.png)

---

## 15. kubelet

Runs on each node, looping to match container runtime states with specifications from the API server.
الـ`kubelet` هو agent موجود على كل Worker Node.

مسؤوليته الأساسية:

> التأكد أن الـPods المطلوبة على الـnode تعمل كما هو متوقع.

مثلاً:

```
Scheduler:
"Pod X should run on Node2"
```

Node2 عليه kubelet.

الـkubelet يتعامل مع الـcontainer runtime لإنشاء وتشغيل الـcontainers الخاصة بالـPod.

الـ Kubelet هو "العميل الميداني" أو "كابتن السفينة" على مستوى كل خادم (Node). هو الذي يستلم الأوامر من الـ Control Plane (مثل: "الـ Scheduler اختار لك هذا الـ Pod لتشغيله"). يقوم الـ Kubelet بالتواصل مع الـ Container Runtime (مثل containerd أو Docker) لتشغيل الحاويات فعلياً. والأهم من ذلك، أنه يظل يراقبها محلياً؛ فإذا تعطلت حاوية داخل الـ Pod، سيكتشف الـ Kubelet ذلك في حلقته التالية ويحاول إعادة تشغيلها، وهو ما يمثل خط الدفاع الأول في مبدأ **Self-Healing**.

---

## 16. Container Runtime

ده الجزء الذي يشغل الـcontainers فعليًا.

the foundational software component installed on every Kubernetes node that is **responsible for executing, managing, and pulling container images**

مثلاً:

```
containerd
CRI-O
```

الـflow:

```
Kubernetes
    │
    ▼
kubelet
    │
    ▼
Container Runtime
    │
    ▼
Container
```

---

## 17. kube-proxy

`kube-proxy` مرتبط بشبكة الـServices داخل Kubernetes.

هندرسه بالتفصيل في Kubernetes Networking، لكن حاليًا فكر فيه كجزء يساعد في تنفيذ الـnetworking behavior المرتبط بالـServices على الـnodes.

ولا تقع في trap إنك تقول:

> "kube-proxy is the Kubernetes network plugin."

لا.

الـCNI مسؤول عن Pod networking.

**is a core network agent that runs on every node in a Kubernetes cluster to implement the Kubernetes Service abstraction**

**Key Responsibilities**

- **Service Routing:** Translates abstract `Service` definitions into low-level host operating system network rules.

- **Load Balancing:** Performs simple TCP, UDP, and SCTP stream or round-robin forwarding across a set of backend Pods.

- **Dynamic Rule Updates:** Monitors ephemeral Pod life cycles via the API server; when a Pod dies or is created, `kube-proxy` instantly modifies packet filtering rules. [1](https://kubernetes.io/docs/reference/command-line-tools-reference/kube-proxy/), [2](https://medium.com/@amroessameldin/kube-proxy-what-is-it-and-how-it-works-6def85d9bc8f), [3](https://docs.thalassa.cloud/docs/kubernetes/components/kube-proxy/), [4](https://www.youtube.com/shorts/v72hJ5JK8sI), [5](https://kodekloud.com/blog/kube-proxy/)

---

## 18. الصورة الكاملة

دلوقتي اجمع كل الكلام:

```
                         Kubernetes Cluster
                                 │
                ┌────────────────┴────────────────┐
                │                                 │
                │          CONTROL PLANE          │
                │                                 │
                │   ┌─────────────────────────┐   │
kubectl ────────┼──►│     kube-apiserver      │   │
                │   └────────────┬────────────┘   │
                │                │                │
                │       ┌────────┴────────┐       │
                │       ▼                 ▼       │
                │     etcd           Controllers  │
                │                         │       │
                │                         ▼       │
                │                    Reconciliation│
                │                                 │
                │              Scheduler          │
                │                  │              │
                └──────────────────┼──────────────┘
                                   │
                                   ▼
                    ┌──────────────────────────┐
                    │      Worker Node         │
                    │                          │
                    │  kubelet                 │
                    │     │                    │
                    │     ▼                    │
                    │ container runtime        │
                    │     │                    │
                    │     ▼                    │
                    │   Containers             │
                    │                          │
                    │ kube-proxy               │
                    └──────────────────────────┘
```

---

## 19. ماذا يحدث عندما تعمل `kubectl apply`؟

دي أول **Senior-level flow** لازم نفهمه.

عندك:

```
kubectl apply -f deployment.yaml
```

تقريبًا:

```
kubectl
   │
   ▼
API Server
   │
   ▼
Authentication
   │
   ▼
Authorization
   │
   ▼
Admission
   │
   ▼
Store desired state
   │
   ▼
etcd
```

بعدها controllers تلاحظ الـdesired state.

مثلاً Deployment يقول:

```
I need 3 replicas.
```

Deployment controller يعمل/يدير ReplicaSet.

ثم:

```
ReplicaSet
    ↓
Needs 3 Pods
```

Scheduler يحدد الـNodes.

ثم:

```
Scheduler
    ↓
Pod → Node2
```

ثم kubelet على Node2 يتعامل مع الـcontainer runtime:

```
kubelet
   ↓
containerd
   ↓
container
```

وهكذا.

**لاحظ حاجة مهمة جدًا:**

`kubectl` **لا يشغل الـcontainer بنفسه.**

هو مجرد client للـKubernetes API.

---

## 20. ليه architecture دي قوية؟

لأن عندك separation of concerns.

```
API Server
   ↓
Accept desired state

etcd
   ↓
Persist state

Controllers
   ↓
Reconcile state

Scheduler
   ↓
Choose node

kubelet
   ↓
Manage workload on node

Container Runtime
   ↓
Run container
```

كل component له responsibility واضحة.

وده من أساسيات الـdistributed systems architecture.

---

## 21. Production perspective

في Production، الـControl Plane نفسه لازم يكون highly available.

بدل:

```
Control Plane
    │
    └── API Server
```

ممكن يكون:

```
                 Load Balancer
                      │
             ┌────────┼────────┐
             ▼        ▼        ▼
           API-1    API-2    API-3
             │        │        │
             └────────┼────────┘
                      │
                    etcd
```

طبعًا الـHA design الحقيقي أكثر تعقيدًا، خصوصًا etcd quorum، وسنرجع له لاحقًا.

لكن المطلوب الآن أن تفهم:

> **Control Plane itself can be a distributed highly available system.**


**شرح الـ DevOps Architect:** في بيئات الاختبار أو التطوير (Dev/Test)، عادة ما نستخدم عقدة إدارة واحدة (Single Master Node). ولكن في بيئات الإنتاج (Production)، يعتبر هذا التصميم **"نقطة فشل وحيدة" (Single Point of Failure - SPOF)**. إذا تعطل هذا الخادم، ستفقد السيطرة تماماً على الـ Cluster (لن تتمكن من نشر تطبيقات جديدة أو إصلاح ما يتعطل)، حتى وإن استمرت التطبيقات الحالية في العمل مؤقتاً.

لحل هذه المشكلة، نقوم بتصميم الـ Control Plane كنظام "موزع" (Distributed) و"عالي التوافر" (Highly Available - HA) من خلال تكرار مكوناته عبر عدة خوادم (عادة 3 أو 5 خوادم).

إليك كيف تتصرف مكونات الـ Control Plane عندما نضعها في بيئة موزعة (HA):

- **قاعدة بيانات etcd (العقل المدبر):** هي قاعدة البيانات التي تخزن الحالة الكاملة للـ Cluster.
   لكي تكون عالية التوافر، تعمل كنظام موزع يعتمد على خوارزمية للإجماع تسمى **Raft Consensus**. 
   نقوم بتشغيلها على 3 أو 5 خوادم (دائماً عدد فردي) لضمان تحقيق "النصاب" (Quorum). 
   إذا انهار خادم، تستمر المجموعة في العمل بكفاءة طالما أن الأغلبية تعمل.
    
- **Kube-API Server (بوابة الاتصال):** 
  هذا المكون "عديم الحالة" (Stateless)، مما يجعله الأسهل في التوسع. 
  في بنية الـ HA، نقوم بتشغيل نسخ متعددة من الـ API Server متزامنة مع الـ etcd، ونضعها جميعاً خلف **موزع أحمال (Load Balancer)**. 
  أي طلب (Request) يأتي من المطورين أو من الـ Nodes يتم توزيعه على هذه النسخ، مما يضمن عدم وجود عنق زجاجة (Bottleneck).
    
- **المجدول والمتحكم (Scheduler & Controller Manager):** 
  هنا تبرز مشكلة: لا يمكننا ترك نسختين من المجدول تقومان بجدولة نفس الـ Pod في نفس اللحظة (سيحدث تضارب). 
  لذلك، في بنية الـ HA، تعمل هذه المكونات بنظام **"انتخاب القائد" (Leader Election)**. 
  تعمل نسخة واحدة فقط كقائد نشط (Active) وتقوم بالعمل الفعلي، بينما تظل النسخ الأخرى في وضع الاستعداد (Standby). 
  إذا تعطل القائد، تدرك النسخ الأخرى ذلك فوراً وتنتخب قائداً جديداً في أجزاء من الثانية ليستلم الراية.
    

**الخلاصة المعمارية:** بناء Control Plane موزع يضمن لك شيئين أساسيين: 
	الأول هو **المرونة (Resilience)** ضد أعطال الخوادم، 
	والثاني هو إمكانية إجراء **تحديثات للنظام (Zero-Downtime Upgrades)**؛ حيث يمكنك تحديث خوادم الإدارة واحداً تلو الآخر دون أن تفقد السيطرة على الـ Cluster في أي لحظة.

---

## 22. Kubernetes vs Docker Compose

دي مقارنة مهمة لك تحديدًا.

أنت عندك خبرة في Docker Compose.

Compose:

```
docker compose
       ↓
One host
       ↓
Containers
```

Kubernetes:

```
Kubernetes
     ↓
Cluster
     ↓
Multiple nodes
     ↓
Scheduling
     ↓
Self-healing
     ↓
Service discovery
     ↓
Scaling
     ↓
Rolling deployments
```

لكن ده لا يعني:

> Kubernetes always better than Compose.

لا.

Senior لازم يقول:

> **It depends on the operational and application requirements.**

لو عندك small application على server واحد، Kubernetes ممكن يكون **overengineering**.

---

## 23. أهم 5 أفكار لازم تخرج بها من Lesson 1

لو نسيت كل حاجة، افتكر دول:

### ① Kubernetes is declarative

أنت تصف **what you want**.

---

### ② Kubernetes continuously reconciles state

```
Desired ≠ Actual
       ↓
Reconcile
       ↓
Desired = Actual
```

---

### ③ Control Plane ≠ Worker

Control Plane:

```
API Server
etcd
Scheduler
Controllers
```

Worker:

```
kubelet
Container Runtime
kube-proxy
```

---

### ④ Kubernetes doesn't require Docker

Kubernetes orchestrates workloads، والـcontainer runtime ممكن يكون:

```
containerd
CRI-O
```

---

### ⑤ Kubernetes ليس مجرد container runtime

هو **platform لإدارة workloads والبنية التشغيلية حولها**.

---

## 24. أسئلة Senior — لا تجاوب عليها الآن

هنستخدمها كاختبار بعد ما نخلص الجزء الأول.

### Q1

**Why do we need Kubernetes if Docker can restart containers?**
نعم، Docker يمتلك خاصية `--restart always` لإعادة تشغيل الحاوية إذا فشلت، ولكن الفرق بين Docker و Kubernetes هو كالفرق بين **"حارس شخصي"** و **"جيش منظم"**:

1. **حدود الخادم الواحد (Single Node vs. Cluster):**
    
    - **Docker:**
       يعيش داخل حدود الخادم (الـ Machine) الموجود عليه. إذا تعطل التطبيق، سيقوم Docker بإعادة تشغيله. ولكن... ماذا لو احترق الخادم نفسه أو انقطعت عنه الكهرباء؟ Docker سيموت مع الخادم، وسيتوقف تطبيقك تماماً.
        
    - **Kubernetes:** 
      يرى أسطولاً كاملاً من الخوادم. إذا مات خادم، سينقل Kubernetes التطبيق لخادم آخر (كما شرحنا في السؤال الأول). دوكر لا يملك وعياً بالخوادم الأخرى.
        
2. **إدارة الشبكات واكتشاف الخدمات (Networking & Service Discovery):**
    
    - إذا كان لديك Pod للـ Frontend و Pod للـ Backend، وتغير عنوان الـ IP الخاص بالـ Backend بعد إعادة تشغيله، كيف سيعرفه الـ Frontend؟ Kubernetes يوفر نظام DNS داخلياً وموزع أحمال (Services) لتوجيه الترافيك بذكاء، بينما Docker بمفرده يحتاج لجهد يدوي هائل لربط الحاويات عبر خوادم مختلفة.
        
3. **التوسع التلقائي والتحديثات الآمنة (Scaling & Rolling Updates):**
    
    - لا يستطيع Docker معرفة متى يزداد الضغط على تطبيقك لإنشاء 10 نسخ جديدة (Auto-scaling).
        
    - لا يستطيع Docker تحديث التطبيق من الإصدار 1.0 إلى 2.0 تدريجياً (Rolling Update) مع خاصية التراجع التلقائي (Rollback) إذا اكتشف وجود أخطاء في الإصدار الجديد.
        

**الخلاصة المعمارية:** Docker أداة ممتازة لـ "تغليف" (Packaging) و"تشغيل" (Running) التطبيق، لكنه لا يكفي لإدارة نظام مؤسسي. Kubernetes هو "المايسترو" الذي يستخدم Docker (أو غيره من الـ Runtimes مثل containerd) كأدوات تنفيذية لضمان عمل نظامك الموزع بالكامل بلا توقف.
### Q2

**What is the difference between desired state and actual state?**

### Q3

**What happens internally when you run `kubectl apply`?**

### Q4

**What is the responsibility of kube-apiserver?**
مسؤولية **`kube-apiserver`** باختصار:

> **هو الـ central API endpoint للـ Kubernetes cluster، وكل المكونات تتعامل مع الـ cluster state من خلاله.**

يعني هو البوابة التي يتواصل من خلالها:

```
kubectl
   │
   ▼
kube-apiserver
   │
   ├── etcd
   ├── kube-scheduler
   ├── kube-controller-manager
   └── kubelets / other clients
```

### أهم مسؤولياته

**1. Expose Kubernetes API**

لما تعمل:

```
kubectl get pods
```

الـ `kubectl` لا يتصل مباشرة بالـ kubelet أو etcd.

يعمل request إلى:

```
kube-apiserver
```

---

**2. Authentication & Authorization**

يتأكد:

```
Who are you?
       ↓
Authentication

What are you allowed to do?
       ↓
Authorization (RBAC)
```

مثلاً:

```
kubectl get pods
```

الـ API Server يتحقق هل المستخدم مسموح له بقراءة Pods أم لا.

---

**3. Validate API requests**

لو عملت:

```
kubectl apply -f deployment.yaml
```

فالـ API Server يستقبل الـ request ويتحقق من صحته ومن الـ API schema والقواعد المرتبطة به.

---

**4. Read/write cluster state في etcd**

دي نقطة مهمة جدًا:

```
kube-apiserver
      │
      ▼
    etcd
```

الـ `etcd` هو الـ backing store للـ Kubernetes cluster state.

لكن **المكونات الأخرى لا تتعامل عادةً مع etcd مباشرةً**؛ الـ API Server هو الواجهة الأساسية.

---

**5. Provide Watch mechanism**

وده هيربطك بالمقالة اللي كنت بتقرأها.

Controllers ممكن تعمل:

```
Watch API Server
      ↓
Something changed
      ↓
Reconciliation
```

لكن زي ما المقالة قالت:

> الـ event/watch مش هو مصدر الحقيقة؛ الـ state الموجود عبر الـ API هو الأساس.

---

### أهم distinction تحفظه

لا تقول:

> **kube-apiserver هو اللي بيدير الـ Pods.**

الأدق:

> **kube-apiserver exposes and controls access to the Kubernetes API and cluster state; other components use that API to perform their responsibilities.**

مثلاً:

```
kubectl
   │
   ▼
API Server
   │
   ├──── etcd  ← stores state
   │
   ├──── Scheduler ← decides where Pod should run
   │
   ├──── Controller Manager ← reconciles desired/current state
   │
   └──── Kubelet ← runs workloads on a Node
```

فكر فيه كـ **front door + control-plane API** للـ Kubernetes cluster، وليس "العقل الذي يقوم بكل شيء".

### Q5

**What does etcd store?**

### Q6

**What does the scheduler do?**

### Q7

**What is the role of a Kubernetes controller?**
> **مراقبة الـ current/actual state ومحاولة جعله يطابق الـ desired state باستمرار.**

يعني الـ Controller هو **Reconciliation Loop**.
### Q8

**What is the role of kubelet?**

### Q9

**Does Kubernetes run containers directly?**

### Q10

**What happens if a Pod dies?**
هنا نكون أمام مشكلة أصغر حجماً (مثلاً: استهلاك زائد للذاكرة OOMKilled، أو خطأ برمجي في التطبيق أدى لتوقفه). الاستجابة هنا تكون على مستويين:

- **الدفاع المحلي (Local Kubelet):** إذا تحطمت الحاوية داخل الـ Pod، فإن الـ Kubelet الموجود على نفس الخادم سيلاحظ ذلك فوراً. بناءً على سياسة إعادة التشغيل (Restart Policy، والافتراضي هو `Always`)، سيقوم الـ Kubelet بمحاولة إعادة تشغيل الحاوية في مكانها. إذا استمرت في الفشل، سيطبق مبدأ "التأخير التدريجي" (CrashLoopBackOff) كي لا يستهلك موارد الخادم في محاولات فاشلة متتالية.
    
- **دفاع مستوى الكلاستر (Control Plane):** إذا تم حذف الـ Pod بالكامل (مثلاً قمت أنت بعمل `kubectl delete pod`)، فإن الـ Deployment Controller في الـ Control Plane سيكتشف أن العدد الحالي أصبح أقل من العدد المستهدف، وسيقوم بتوجيه طلب لإنشاء Pod جديد بالكامل.
### Q11

**What happens if a Worker Node dies?**

هذا هو السيناريو الأسوأ في البنية التحتية (انقطاع طاقة، تعطل الـ Hardware، أو انقطاع الشبكة)، وهنا يتجلى سحر Kubernetes:

- **الاكتشاف (Detection):** الـ Control Plane يراقب باستمرار نبضات القلب (Heartbeats) التي يرسلها الـ Kubelet من كل خادم. إذا توقف الخادم عن إرسال النبضات، ينتظر الـ Node Controller فترة زمنية (افتراضياً 5 دقائق).
    
- **عزل العقدة:** بعد انتهاء المهلة، يتم تصنيف هذا الخادم كـ `NotReady`.
    
- **الإخلاء والإصلاح (Eviction & Self-Healing):** هنا تتدخل "حلقة المطابقة" (Reconciliation Loop). يدرك الـ ReplicaSet Controller أن هناك نقصاً في عدد الـ Pods المطلوبة (لأن الـ Pods التي كانت على الخادم الميت لم تعد موجودة).
    
- **الجدولة الجديدة:** يقوم الـ Kube-Scheduler فوراً باختيار خوادم (Nodes) أخرى **سليمة** داخل الـ Cluster، ويأمر بإنشاء Pods جديدة عليها لتعويض النقص.
    
- **النتيجة:** تطبيقك يعود للعمل تلقائياً دون أي تدخل بشري (Zero-touch remediation).


### Q12

**Why is Kubernetes called declarative?**

---

## Next: Lesson 2 — Pod

في الدرس الجاي هنبدأ بأول Kubernetes object فعلي:

# **Pod**

وهنجاوب على أسئلة مهمة جدًا:

- ليه Kubernetes عنده **Pod** بدل ما يشغل Container مباشرة؟
- هل الـPod = Container؟
- هل ممكن Pod يحتوي أكثر من Container؟
- إيه معنى **shared network namespace**؟
- إزاي containers داخل نفس Pod تتواصل؟
- إيه علاقة Pod بالـNode؟
- Pod lifecycle
- restart policy
- static vs managed Pods
- Pod YAML
- `kubectl run`
- `kubectl get/describe/logs/exec`
- وإيه اللي يحصل بالضبط من لحظة إنشاء Pod لحد ما التطبيق يشتغل.

**ومش هننتقل للـDeployment قبل ما الـPod يبقى مفهوم عندك بعمق.**



----

-----


