
> Source: [Docker Swarm Architecture and Components Explained: A Complete Guide](https://medium.com/@Staragiletechbytes/docker-swarm-architecture-and-components-explained-a-complete-guide-cb9e3dabd1d3)

**_Curious how Docker Swarm actually works behind the scenes? Let’s break down its architecture and key components, minus the jargon._**

If you’re diving into the world of container orchestration, chances are you’ve stumbled upon [Docker Swarm installation](https://staragile.com/blog/how-to-install-docker-swarm). While researching and creating tech content, I found Docker Swarm’s architecture refreshingly simple, making it one of the easiest ways to manage containers at scale. So, let’s break it down together — I’ll walk you through the key components, along with some real-world examples and insights I’ve picked up along the way.

## 1. **What is Docker Swarm Architecture and Why Should You Care?**

Docker Swarm isn’t just a clustering tool — it’s the backbone of scalable, resilient container deployments. Let’s break down its architecture and why it matters for your DevOps success.

## 2. The Container Orchestration Challenge

Container orchestration addresses a fundamental challenge in modern software deployment: managing hundreds or thousands of containers across multiple servers. Through my research into this topic, I’ve found that companies face three primary challenges that Docker Swarm architecture aims to solve.

First, there’s the scaling challenge. Netflix, for instance, runs thousands of containers to stream content to millions of users worldwide. According to their engineering blog, they need a system that can:

- **Automatically scale services based on demand** — During peak viewing hours, Netflix’s infrastructure must handle traffic spikes of up to 300%. Docker Swarm components enable automatic distribution of containers across available servers, ensuring smooth streaming even during high-demand periods like new show releases.
- **Maintain high availability** — When servers fail (and they inevitably do), the system must quickly redistribute workloads. Netflix’s published case studies show that their container orchestration system can detect failures and redeploy containers within seconds, minimizing service disruption.
- **Simplify deployment complexity** — Before implementing container orchestration, Netflix’s deployment process was manual and time-consuming. Their engineering team reports that Docker Swarm reduced deployment time from hours to minutes through automated service management.

## 3. Docker Swarm vs Other Orchestration Tools

In researching container orchestration platforms, I’ve found that Docker Swarm occupies a unique position in the market. While Kubernetes dominates with an 88% market share according to the Cloud Native Computing Foundation’s 2023 survey, Docker Swarm maintains its relevance through simplicity and native Docker integration.

MetLife’s case study provides valuable insight into this choice. Their engineering team selected Docker Swarm because it leveraged their existing Docker knowledge, avoiding the steep learning curve associated with Kubernetes. Today, MetLife’s Docker Swarm architecture manages over 2,000 containers running critical insurance applications, from customer portals to claim processing systems.

## 4. Understanding the Core Docker Swarm Components

Press enter or click to view image in full size

![](https://miro.medium.com/v2/resize:fit:1400/0*xFuNytlif2BcV2si)
![IMG-20260723112923613](../../../Attachment/IMG-20260723112923613.png)

## 5. Manager Nodes: The Brain of Your Swarm

Manager nodes serve as the control center of your Docker Swarm architecture. 
Based on Docker’s official documentation and various implementation case studies, manager nodes handle three critical functions:

- **Cluster state management** ==الحفاظ على "الحالة المرغوبة"  للخدمات== — 
	- Manager nodes maintain a :  مسؤولة عن **إدارة حالة الـ Cluster** واتخاذ القرارات (orchestration).
		- complete picture of your swarm cluster, 
		- tracking every service, task, and node. 
	- They use the Raft consensus algorithm to ensure consistency across multiple managers. تحتفظ بقاعدة بيانات موزعة تعتمد على بروتوكول **Raft Consensus** لضمان التوافق بين المدراء.
	- PayPal’s implementation showcases this in action — they run five manager nodes for their payment processing microservices, ensuring the cluster remains operational even if two managers fail simultaneously.
- **Service scheduling decisions** — 
	- When you deploy services, manager nodes determine optimal placement across worker nodes. 
	- They consider factors like: 
		- resource availability, 
		- placement constraints, 
		- and current workload distribution. 
	- According to Docker’s architecture documentation, this scheduling process completes in milliseconds, enabling rapid scaling responses.
- **API endpoint management** — 
	- All Docker commands and API calls route through manager nodes. 
	- They process these requests and update the cluster state accordingly. 
	- This *centralized control point* simplifies cluster management while maintaining distributed execution capabilities.


## 6. الفرق بين Swarm Cluster و Swarm Stack

المفهومان مترابطان لكنهما يمثلان طبقتين مختلفتين تمامًا في هيكلية Docker Swarm.

### Swarm Cluster (المجموعة)

هو **البنية التحتية** نفسها — مجموعة من الأجهزة (العقد) المتصلة ببعضها والتي تعمل معًا كنظام واحد موحّد.

- يتكون من عقد مدير (Managers) وعقد عامل (Workers).
- هو "المكان" الذي تعمل فيه كل الأشياء — الخدمات، الشبكات، الأسرار، إلخ.
- يُنشأ مرة واحدة عبر `docker swarm init`.
- مستقل تمامًا عن أي تطبيق معين — يمكن أن يحتوي على عشرات التطبيقات المختلفة في نفس الوقت.

bash

```bash
docker swarm init          # إنشاء الـ Cluster
docker node ls             # عرض عقد الـ Cluster
```

### Swarm Stack (الحزمة)

هي **مجموعة من الخدمات المترابطة** تُعرّف معًا في ملف `docker-compose.yml` واحد وتُنشر دفعة واحدة على الـ Cluster الموجود مسبقًا.

- تمثّل تطبيقًا كاملاً (مثلاً: خدمة ويب + قاعدة بيانات + Redis + Nginx) بدلاً من خدمة واحدة منفصلة.
- تُدار كوحدة واحدة — تحديث أو حذف أو مراقبة الـ Stack تؤثر على كل خدماتها معًا.
- يمكن أن يكون لديك **عدة Stacks** تعمل على نفس الـ Cluster في نفس الوقت (مثلاً stack للإنتاج وآخر للاختبار).

bash

```bash
docker stack deploy -c docker-compose.yml myapp   # نشر الـ Stack على الـ Cluster
docker stack services myapp                        # عرض خدمات الـ Stack
```

### الفرق باختصار


| |Swarm Cluster|Swarm Stack|
|---|---|---|
|**ما هو**|البنية التحتية (الأجهزة/العقد)|تطبيق مُعرّف كمجموعة خدمات|
|**المستوى**|طبقة الأجهزة والشبكة|طبقة التطبيق|
|**يُنشأ بـ**|`docker swarm init`|`docker stack deploy`|
|**العلاقة**|يوجد واحد فقط لكل بيئة|يمكن وجود عدة Stacks على نفس الـ Cluster|
|**مثال واقعي**|مزرعة الخوادم نفسها|كل تطبيق (متجر إلكتروني، نظام حجوزات...) يعمل عليها|

### تشبيه بسيط

تخيل الـ **Cluster** مبنى سكني كامل بشققه وبنيته التحتية (كهرباء، مياه، مصاعد). أما الـ **Stack** فهي كل شقة بأثاثها وسكانها — يمكن أن يكون هناك عشرات الشقق (Stacks) داخل نفس المبنى (Cluster)، كل واحدة مستقلة لكنها تشترك في نفس البنية التحتية.

بمعنى آخر: **أنت تُنشئ الـ Cluster مرة واحدة، ثم تنشر عليه عدة Stacks حسب احتياجك.**

## 7. Worker Nodes: Where the Magic Happens

Worker nodes execute the actual containers in your Docker Swarm architecture. 
My research into production deployments reveals their key responsibilities:

- **Container execution** — 
	- Worker nodes run Docker Engine and execute containers as directed by manager nodes. 
	- ADP’s case study illustrates this at scale — their payroll processing system uses thousands of worker nodes that handle over 10 million container executions daily during peak payroll periods.
- **Health reporting** — 
	- Worker nodes continuously communicate their status to managers, including:
		- container health, 
		- resource utilization, 
		- and availability. 
	- This constant feedback enables managers to make informed scheduling decisions and quickly respond to failures.
- **Resource allocation** — 
	- Each worker node manages its local resources (CPU, memory, disk, network) and reports availability to the cluster. 
	- This distributed resource management prevents overloading and ensures optimal performance across the entire swarm.

## 8.Services and Tasks: Breaking Down the Workload

Understanding the relationship between services and tasks is crucial for grasping Docker Swarm components. Here’s how they work together:

- **Services** represent your desired state — for example, “maintain 10 instances of my web application.” 
- **Tasks** are the individual containers that fulfill this service requirement. 
The New York Times’ migration to Docker Swarm illustrates this concept perfectly. They defined services for each component of their content delivery system: article serving, image processing, and user authentication. Docker Swarm automatically creates and manages tasks (containers) to maintain their specified service levels.

### الخدمات والمهام (Services & Tasks)

- **الخدمة (Service):** تعريف مجرّد لكيفية تشغيل الحاويات — تحدد الصورة (Image)، عدد النسخ (Replicas)، المنافذ، الشبكات، وسياسات إعادة التشغيل.
    - **وضع النسخ المتماثلة (Replicated Mode):** يحدد المستخدم عددًا معينًا من النسخ، ويتكفّل Swarm بتوزيعها.
    - **الوضع العام (Global Mode):** تشغّل نسخة واحدة من الحاوية على **كل** عقدة في الـ Cluster.
- **المهمة (Task):** هي الوحدة التنفيذية الفعلية — حاوية واحدة تعمل على عقدة معينة، وتُنشأ من قِبل الخدمة. لا يمكن نقل المهمة بين العقد؛ إذا فشلت، يُنشئ Swarm مهمة جديدة بدلاً منها.
## 9.Deep Dive into Docker Swarm Architecture Layers

Curious how Docker Swarm works under the hood? Let’s take a deep dive into its architecture layers and uncover how it orchestrates containers with precision and scalability.

### 9.1The Control Plane Architecture

The control plane orchestrates all cluster operations through several interconnected components:

- **The Orchestrator ==المنسق== component** — 
	- This **maintains your desired service state**. 
	- If you specify 10 replicas of a service, the orchestrator ensures exactly 10 remain running at all times. 
	- When tasks fail, it automatically creates replacements to maintain the target count.

- **The Scheduler ==المجدول== component** — 
	- This system **assigns tasks to nodes** *based on resource availability* and defined constraints. 
	- Lyft’s implementation demonstrates sophisticated scheduling — their ride-matching services use placement constraints to ensure location-based services run in geographically appropriate regions, reducing latency for users.

- **The Dispatcher ==المرسل== component** — 
	- After scheduling decisions, the dispatcher **routes** tasks to designated worker nodes. 
	- It **tracks task states** throughout their:
		- lifecycle, 
		- handling updates, 
		- health checks, 
		- and removals. 
	- The dispatcher ensures reliable task delivery even in large-scale deployments.



#### شرح على معمارية طبقة التحكم (Control Plane) في Docker Swarm

النص يصف بدقة عمل **SwarmKit** (المكتبة الداخلية التي يعتمد عليها Docker Swarm)، وهو تفصيل تقني أعمق مما ذكرناه سابقًا عن "عقد المدير" بشكل عام. لكن يستحق بعض التوضيح والتصحيح البسيط لضمان الدقة الكاملة.

##### ملاحظة مهمة أولاً: ترتيب العمليات الفعلي

النص يقدّم المكونات بترتيب منطقي للفهم، لكن **الترتيب الفعلي للتنفيذ داخل SwarmKit** هو:

**Orchestrator → Allocator → Scheduler → Dispatcher**

أي أن المنسّق (Orchestrator) هو من يقرر "نحتاج مهمة جديدة" أولاً، ثم يوزّع المخصصات (IP، الشبكة)، ثم يأتي دور الجدولة والإرسال. سأشرح كل مكوّن بترتيبه الصحيح مع تصحيح بسيط لنص السؤال.

![IMG-20260723114345040](../../../Attachment/IMG-20260723114345040.png)
#### شرح كل مكوّن بالتفصيل

##### 1. المنسّق (Orchestrator) — نقطة البداية الحقيقية

هو المسؤول عن **مقارنة الحالة المرغوبة بالحالة الفعلية** باستمرار.

- لو حددت `--replicas 10`، فهو يراقب باستمرار: هل يوجد فعلاً 10 نسخ تعمل؟
- لو فشلت مهمة أو تعطلت عقدة، يكتشف الفرق فورًا وينشئ "طلب مهمة جديدة" لتعويض النقص.
- **مهم:** الشرح في النص صحيح لكنه وضع الـ Orchestrator في آخر الترتيب، بينما هو فعليًا **نقطة الانطلاق** — هو من "يقرر" أن مهمة جديدة لازم تُنشأ، قبل ما تدخل حتى في مرحلة الجدولة.

##### 2. المخصِّص (Allocator) — مكوّن مفقود من النص

النص تجاهل هذا المكوّن تمامًا، وهو خطوة مهمة تحدث **بين** Orchestrator و Scheduler:

- يمنح كل مهمة عنوان IP من شبكة الـ Overlay.
- يخصص أي موارد شبكية أخرى مطلوبة (VIPs للخدمات مثلاً).

##### 3. المجدول (Scheduler) — صحيح تمامًا

الشرح في النص دقيق. الـ Scheduler يقرر **أي عقدة** ستستضيف المهمة بناءً على:

- الموارد المتاحة (CPU/Memory).
- **قيود التموضع (Placement Constraints)** — مثال Lyft ممتاز وواقعي فعلاً؛ يمكن كتابة قيد مثل:

bash

```bash
docker service create --constraint 'node.labels.region==us-east' myservice
```

- سياسات التوزيع (Spread) لتفادي تكديس كل النسخ على عقدة واحدة.

##### 4. المُرسِل (Dispatcher) — صحيح مع إضافة بسيطة

الشرح صحيح، لكن يجب توضيح أن الـ Dispatcher لا "يُرسل فقط" بل يبقى **قناة اتصال مستمرة**:

- يستخدم آلية **Heartbeat** — كل عقدة عامل ترسل نبضة دورية (كل ~5 ثوانٍ افتراضيًا) لتأكيد أنها لا تزال حية.
- لو انقطعت النبضات لفترة محددة، يُعلن Dispatcher أن العقدة "غير متاحة"، وهذا يُشعّل Orchestrator من جديد لإعادة الجدولة على عقدة أخرى — وهنا تكتمل الحلقة.


---


### 9.2Data Plane and Communication Flow

The data plane handles actual container execution and inter-node communication:

هذا الجزء يتحدث عن **Data Plane** في Docker Swarm، أي الجزء المسؤول عن **تشغيل الحاويات فعليًا ونقل البيانات بينها**. بينما الـ **Control Plane** يقرر _ماذا يجب أن يحدث_، فإن الـ **Data Plane** هو الذي ينفذ هذه القرارات.

تخيل Swarm بهذا الشكل:

- **Manager Node (Control Plane):** يقول "شغّل 3 نسخ من التطبيق."
- **Worker Nodes (Data Plane):** تقوم بتشغيل الحاويات، وربطها بالشبكة، وتمرير الطلبات بينها.


- **Gossip protocol implementation** ==بروتوكول النميمة== — 
	- Docker Swarm uses a gossip protocol for: 
		- node discovery 
		- and information dissemination ==نشر المعلومات==. 
	- Nodes periodically exchange state information with randomly selected peers, ensuring rapid information propagation throughout the cluster. 
	- This decentralized approach eliminates single points of failure in cluster communication.

الجملة:

> Docker Swarm uses a gossip protocol for node discovery and information dissemination.

المقصود أن كل Node لا تعتمد على Manager فقط لمعرفة حالة باقي العقد.

بدلاً من ذلك تستخدم بروتوكول يسمى **Gossip**.

الفكرة مأخوذة من طريقة انتشار الشائعات بين الناس.

مثلاً لديك:

```
Node A
Node B
Node C
Node D
```

إذا انضم Node جديد:

```
Node E
```

بدلاً من أن يخبر الـ Manager جميع العقد:

```
Manager
   |
--------------------
| | | |
A B C D
```

يقوم Node بإخبار Node آخر.

مثلاً:

```
A -> B

بعد ثانية

B -> C

بعد ثانية

C -> D

بعد ثانية

D -> E
```

وخلال ثوانٍ قليلة تصبح كل العقد تعرف أن هناك Node جديد.

ولهذا يسمى **Gossip**.

---

#### لماذا؟

لأنه:

- سريع جدًا
- لا يرهق الـ Manager
- لا توجد نقطة فشل واحدة (Single Point of Failure)

فلو كان Manager يخبر كل Node بنفسه:

```
Manager
 | | | | | | |
```

سيصبح الحمل كبيرًا جدًا.

أما Gossip فيوزع الحمل على جميع العقد.

---

#### ماذا يتم تبادله؟

ليس البيانات الخاصة بالتطبيق.

بل معلومات مثل:

- Node جديدة انضمت.
- Node خرجت من الكلاستر.
- حالة الشبكات.
- معلومات الخدمات.
- بعض معلومات الـ endpoints.

أي معلومات تساعد الكلاستر على معرفة حالته.



- **Overlay network functionality** — 
	- Docker Swarm creates virtual networks spanning all cluster nodes, enabling seamless container communication regardless of physical location. ==تمكين التواصل السلس بين الحاويات بغض النظر عن الموقع الفعلي.== 
	- Intuit’s tax processing services leverage overlay networks to enable secure microservice communication across different nodes without exposing internal traffic to public networks.

هذه من أهم مميزات Swarm.

الجملة:

> Docker Swarm creates virtual networks spanning all cluster nodes.

أي أن Docker ينشئ شبكة افتراضية فوق الشبكات الحقيقية.

لنفترض لديك:

```
Worker 1
IP = 10.0.0.10

Worker 2
IP = 10.0.0.20

Worker 3
IP = 10.0.0.30
```

وشغلت Service بها ثلاث حاويات:

```
Container A
Container B
Container C
```

كل واحدة موجودة على جهاز مختلف.

بدون Overlay Network ستكون الحاويات مضطرة للتواصل باستخدام:

```
10.0.0.10
10.0.0.20
10.0.0.30
```

ويجب أن تعرف أين توجد كل حاوية.

---

أما مع Overlay Network فإن Docker يجعلها تبدو وكأنها على نفس الشبكة المحلية.

مثلاً:

```
frontend
backend
database
```

يمكن للـ frontend أن يتصل ببساطة بـ:

```
http://backend:8080
```

حتى لو كان الـ backend على جهاز آخر بالكامل.

---

Docker يهتم تلقائيًا بـ:

- معرفة مكان الحاوية.
- إنشاء الاتصال.
- تشفير الاتصال بين العقد (إذا تم تفعيل التشفير).
- نقل الحزم عبر الأجهزة المختلفة.

ولهذا تسمى:

**Virtual Network**

وليس شبكة حقيقية.

---

#### المثال المذكور

> Intuit’s tax processing services leverage overlay networks...

شركة Intuit لديها خدمات كثيرة (Microservices).

بدلاً من أن تكشف عناوين IP الداخلية لكل خدمة:

```
Tax API

Billing API

Auth API
```

تضعها جميعًا على Overlay Network.

فتتواصل الخدمات داخليًا دون أن تكون هذه الاتصالات مكشوفة للعالم الخارجي.



- **Integrated load balancing** — 
	- The data plane includes: 
		- built-in load balancing capabilities, 
		- automatically distributing incoming requests across service replicas. 
	- This eliminates the need for external load balancers in many deployment scenarios.

الجملة:

> automatically distributing incoming requests across service replicas

هذه من أفضل مزايا Swarm.

لنفرض لديك:

```
docker service create

replicas=3
```

فيصبح لديك:

```
Web 1

Web 2

Web 3
```

إذا دخل مستخدم إلى:

```
http://myapp
```

فإن Swarm يوزع الطلبات تلقائيًا.

مثلاً:

```
Request 1
      ↓
    Web 1

Request 2
      ↓
    Web 2

Request 3
      ↓
    Web 3

Request 4
      ↓
    Web 1
```

أي أنه يقوم بعملية **Load Balancing** داخليًا.

---

#### ماذا يحدث إذا ماتت Replica؟

مثلاً:

```
Web 2
```

تعطلت.

تصبح:

```
Web 1

Web 3
```

وسيقوم Swarm بتوجيه الطلبات إلى النسخ السليمة فقط، وفي الوقت نفسه سيحاول إنشاء Replica جديدة لتحقيق العدد المطلوب من النسخ.

---

#### لماذا هذا مهم؟

بدون Swarm قد تحتاج إلى:

- Nginx
- HAProxy
- أو Load Balancer خارجي

ليوزع الطلبات.

أما Swarm فيحتوي على Load Balancer مدمج يسمى **Routing Mesh**، يستطيع استقبال الطلبات على أي Node في الكلاستر ثم توجيهها إلى إحدى نسخ الخدمة أينما كانت.

---

#### الصورة الكاملة

```
                Control Plane
           (Manager Nodes)
      ┌────────────────────────┐
      │ Schedules Services     │
      │ Maintains Desired State│
      └───────────┬────────────┘
                  │
                  ▼
            Data Plane
────────────────────────────────────────────

Worker 1        Worker 2        Worker 3

Container A     Container B     Container C

      │               │               │
      └──── Overlay Network ──────────┘
                 │
          Gossip Protocol
      (تبادل معلومات الكلاستر)

                 │
        Built-in Load Balancer
     (يوزع الطلبات على الحاويات)
```

**باختصار:**

- **Gossip Protocol** يجعل العقد تتبادل معلومات حالة الكلاستر بطريقة موزعة وسريعة دون الاعتماد الكامل على الـ Manager.
- **Overlay Network** تجعل الحاويات على أجهزة مختلفة تتواصل وكأنها على نفس الشبكة المحلية باستخدام أسماء الخدمات بدلًا من عناوين الـ IP.
- **Integrated Load Balancing (Routing Mesh)** يوزع الطلبات تلقائيًا على نسخ الخدمة ويستمر في العمل حتى إذا تعطلت إحدى النسخ.

#### ملخص الفرق بين الطبقتين

|                        | Control Plane                                  | Data Plane                       |
| ---------------------- | ---------------------------------------------- | -------------------------------- |
| **المسؤولية**          | القرارات (جدولة، حالة مرغوبة)                  | التنفيذ (تشغيل، شبكة، توزيع حمل) |
| **البروتوكول الأساسي** | Raft (بين المدراء فقط)                         | Gossip (بين كل العقد)            |
| **المكوّنات**          | Orchestrator, Allocator, Scheduler, Dispatcher | Overlay Network, IPVS, VXLAN     |

#### الفرق بين Overlay Network, IPVS, VXLAN

المفهومان الثلاثة **ليسوا بدائل لبعضهم البعض** — بل كل واحد يعمل في **طبقة مختلفة** ويخدم غرضًا مختلفًا تمامًا. Overlay Network هو المفهوم الأشمل الذي يعتمد داخليًا على VXLAN للنقل، بينما IPVS مسؤول عن التوازن، لا عن النقل.

![IMG-20260723121320656](../../../Attachment/IMG-20260723121320656.png)


#### الشرح التفصيلي لكل مفهوم

##### 1. VXLAN (Virtual Extensible LAN)

**بروتوكول تغليف على مستوى الشبكة** — هو الآلية التقنية الأدنى التي تنقل البيانات فعليًا.

- يأخذ حزمة الشبكة الأصلية (Layer 2 frame) الصادرة من الحاوية، ويُغلّفها داخل حزمة UDP جديدة.
- يضيف معرّف يُسمى **VNI (VXLAN Network Identifier)** يميّز كل شبكة افتراضية عن الأخرى.
- يُرسل الحزمة المُغلّفة عبر الشبكة الفيزيائية الحقيقية بين العقد، باستخدام **منفذ UDP 4789**.
- هو المسؤول عن السماح لحاويتين على جهازين فيزيائيين مختلفين تمامًا (وحتى في مراكز بيانات مختلفة) بالتصرف وكأنهما على نفس الشبكة المحلية.

**باختصار:** VXLAN = "كيف تنتقل البيانات فعليًا عبر الأسلاك".

##### 2. Overlay Network

**مفهوم Docker الإداري/المنطقي** — هو الطبقة التي يتعامل معها المستخدم مباشرة.

- عندما تكتب `docker network create --driver overlay my-net`، أنت تنشئ Overlay Network.
- Docker يستخدم VXLAN **داخليًا وتلقائيًا** لتنفيذ هذه الشبكة — أنت لا تتعامل مع VXLAN مباشرة أبدًا.
- يوفر أيضًا خدمات إضافية فوق VXLAN: DNS داخلي لاكتشاف الخدمات بالاسم، عزل بين الشبكات المختلفة، وإدارة عناوين IP للحاويات.

**باختصار:** Overlay Network = "الواجهة اللي بتديرها كمستخدم"، وVXLAN = "المحرك اللي بيشتغل تحتها بدون ما تشوفه".

##### 3. IPVS (IP Virtual Server)

**آلية موازنة حمل** — مختلفة تمامًا عن الاثنين السابقين لأنها لا تتعامل مع "النقل بين العقد" بل مع **"توزيع الطلبات على النسخ"**.

- ميزة مدمجة في نواة Linux نفسها (kernel-level)، وليست جزءًا من بروتوكول الشبكة.
- كل خدمة في Swarm تحصل على **Virtual IP (VIP)** ثابت واحد.
- عندما يصل طلب لهذا الـ VIP، يتدخّل IPVS ليختار عشوائيًا (أو حسب خوارزمية) إحدى النسخ الفعلية للخدمة ويوجّه الطلب إليها.
- يعمل **بعد** أن تكون الحزمة قد وصلت أصلاً للعقدة الصحيحة عبر Overlay Network/VXLAN — أي أنه يأتي في مرحلة لاحقة من رحلة الطلب.

**باختصار:** IPVS = "مين هياخد الطلب من بين النسخ المتاحة"، بينما VXLAN/Overlay = "إزاي الطلب وصل أصلاً".

#### جدول المقارنة السريع

| |VXLAN|Overlay Network|IPVS|
|---|---|---|---|
|**الطبقة**|تغليف الشبكة (Data transport)|تجريد Docker (Network abstraction)|موازنة الحمل (Load balancing)|
|**من يديره**|يعمل تلقائيًا داخل النواة|المستخدم عبر `docker network create`|تلقائي بالكامل|
|**السؤال اللي بيجاوب عليه**|"إزاي توصل الحزمة للعقدة الصح؟"|"إزاي أوصل حاويتين ببعض منطقيًا؟"|"مين هياخد الطلب من نسخ الخدمة؟"|
|**العلاقة بالباقي**|التقنية الأساسية اللي يعتمد عليها Overlay|يستخدم VXLAN داخليًا|مستقل، يعمل بعد وصول الحزمة للعقدة|



---

### 9.3 Raft Consensus Algorithm Explained

The Raft consensus algorithm ensures that manager nodes maintain a consistent cluster state. 

Here’s why this matters for Docker Swarm architecture:

- Multiple manager nodes must agree on every cluster change to prevent conflicts. 
- Raft achieves this through leader election — 
	- one manager becomes the leader and processes all changes. 
	- These changes are replicated to follower managers, who must acknowledge receipt before changes are committed to the cluster state.

Pinterest’s engineering blog describes how Raft consensus protected their cluster during a network partition event. When network issues split their data center, Raft ensured only one group of managers could make changes, preventing the “split-brain” scenario that could corrupt the cluster state.

هذا الجزء يشرح **كيف يضمن Docker Swarm ألا تختلف Manager Nodes مع بعضها**، وذلك باستخدام خوارزمية **Raft Consensus** ==**إجماع أعضاء فريق الطوافات**==.

المشكلة التي يحلها Raft هي:

> إذا كان لدينا أكثر من Manager، فمن يقرر التغييرات؟ وكيف نتأكد أن جميع الـ Managers لديهم نفس المعلومات؟

---

#### لماذا نحتاج Raft؟

لنفترض أن لدينا:

```
Manager 1
Manager 2
Manager 3
```

وجميعها تحتفظ بنسخة من حالة الكلاستر (Cluster State)، مثل:

- الخدمات (Services)
- عدد الـ Replicas
- العقد (Nodes)
- الشبكات (Networks)
- الـ Secrets
- الـ Configs

أي شيء يتعلق بإدارة الكلاستر.

إذا قام مستخدم بتنفيذ:

```
docker service scale web=5
```

فلا بد أن تعرف جميع الـ Managers أن الخدمة أصبحت تحتوي على **5 Replicas**.

لكن ماذا لو سجل كل Manager قيمة مختلفة؟

```
Manager1 : 5

Manager2 : 3

Manager3 : 7
```

سيصبح الكلاستر في حالة فوضى.

وهنا يأتي دور **Raft**.

---

#### الفكرة الأساسية

Raft يجعل جميع الـ Managers يتصرفون كأنهم شخص واحد.

ليس كل Manager يستطيع اتخاذ القرارات.

بل يوجد دائمًا:

- Leader
- Followers

مثلاً:

```
        Leader
      Manager1
       /     \
      /       \
Manager2   Manager3
 Followers
```

---

#### Leader Election

الجملة:

> one manager becomes the leader

أي أن واحدًا فقط يصبح القائد.

مثلاً:

```
Manager1 (Leader)

Manager2 (Follower)

Manager3 (Follower)
```

أي أمر إداري يجب أن يمر عبر الـ Leader.

مثلاً:

```
docker node update
```

أو

```
docker service create
```

أو

```
docker service scale
```

كلها تذهب أولًا إلى الـ Leader.

---

#### ماذا يحدث عند تنفيذ أمر؟

لنفترض أنك نفذت:

```
docker service scale web=5
```

الخطوات تكون كالتالي:

##### 1) يصل الطلب إلى الـ Leader

```
User
   |
   V
Leader
```

---

##### 2) Leader يسجل التغيير

يضيف في سجل يسمى:

**Raft Log**

مثلاً:

```
Entry #51

Scale web

3 -> 5
```

ولم يطبق التغيير بعد.

---

##### 3) يرسل السجل إلى الـ Followers

```
          Leader
        scale=5
        /      \
       /        \
Follower      Follower
```

---

##### 4) كل Follower يؤكد الاستلام

يرسل:

```
ACK
```

أي:

> نعم، استلمت التغيير.

---

##### 5) عندما يحصل Leader على موافقة الأغلبية (Majority)

فقط عندها يعتبر التغيير ناجحًا.

مثلاً:

لدينا:

```
3 Managers
```

الأغلبية =

```
2
```

إذا وافق:

- Leader
- Follower واحد

يكفي.

ثم يرسل:

```
Commit
```

فيصبح التغيير رسميًا.

---

#### لماذا الأغلبية؟

لنفترض أن لدينا:

```
5 Managers
```

الأغلبية هي:

```
3
```

إذا وافق ثلاثة Managers يصبح القرار معتمدًا.

وهذا يمنع وجود نسختين مختلفتين من الكلاستر.

---

#### ماذا لو تعطل الـ Leader؟

مثلاً:

```
Leader
   X
```

مات أو انقطع.

الـ Followers ينتظرون فترة قصيرة.

إذا لم يستجيب:

يبدأون انتخابات جديدة.

مثلاً:

قبل:

```
Leader

Manager1
```

بعد تعطله:

```
Manager2
```

يصبح هو الـ Leader الجديد.

ثم يكمل العمل.

---

#### ماذا لو انقسمت الشبكة؟

هذا ما يسمى:

**Network Partition**

مثلاً كان لدينا:

```
Manager1

Manager2

Manager3
```

ثم حدث انقطاع في الشبكة.

فأصبح:

```
Group A

Manager1
```

وفي جهة أخرى:

```
Group B

Manager2

Manager3
```

كل مجموعة لا ترى الأخرى.

السؤال:

هل يسمح للطرفين بتعديل الكلاستر؟

الإجابة:

**لا.**

---

#### لماذا؟

Raft يشترط وجود أغلبية.

لدينا:

```
3 Managers
```

الأغلبية =

```
2
```

المجموعة الأولى:

```
Manager1
```

لا تمتلك أغلبية.

إذن:

❌ لا تستطيع تنفيذ أي تغيير.

أما المجموعة الثانية:

```
Manager2

Manager3
```

تمتلك الأغلبية.

إذن:

✅ تستمر في العمل.

---

#### Split-Brain

الجملة تقول:

> preventing the "split-brain"

وهي من أخطر مشاكل الأنظمة الموزعة.

تعني أن هناك **قائدين** في نفس الوقت.

مثلاً:

```
Leader A

يصنع نسخة جديدة
```

وفي نفس الوقت:

```
Leader B

يحذف الخدمة
```

فتصبح حالة الكلاستر:

```
Manager1

web = 5
```

بينما:

```
Manager2

web = deleted
```

أي أن "عقل" الكلاستر انقسم إلى رأيين مختلفين، ومن هنا جاءت التسمية **Split-Brain**.

Raft يمنع هذا تمامًا، لأنه لا يسمح إلا للطرف الذي يمتلك **الأغلبية** باتخاذ القرارات.

---

#### مثال Pinterest

في المثال المذكور، حدث **Network Partition** داخل مركز البيانات.

انقسمت الـ Managers إلى مجموعتين.

بفضل Raft:

- المجموعة التي امتلكت الأغلبية واصلت إدارة الكلاستر.
- المجموعة التي فقدت الأغلبية توقفت عن قبول أي تغييرات.

وبذلك لم يحدث تعارض أو فساد في حالة الكلاستر.

---

#### الصورة الكاملة

```
                 User
                  |
                  V
            Leader Manager
                  |
        يضيف التغيير إلى Raft Log
                  |
        ┌─────────┴─────────┐
        │                   │
        ▼                   ▼
   Follower            Follower
      ACK                 ACK
        \                 /
         \               /
          ─── Majority ───
                 |
                 ▼
             Commit
                 |
                 ▼
      يتم تحديث حالة الكلاستر
```

#### الخلاصة

- **Raft** هو خوارزمية تضمن أن جميع **Manager Nodes** تحتفظ بنفس حالة الكلاستر.
- يوجد دائمًا **Leader واحد فقط** يستقبل وينفذ جميع التغييرات الإدارية.
- التغيير لا يصبح رسميًا إلا بعد موافقة **الأغلبية (Majority)** من الـ Managers.
- إذا تعطل الـ Leader، تُجرى **Leader Election** لاختيار قائد جديد.
- إذا انقسمت الشبكة (**Network Partition**)، فإن المجموعة التي لا تمتلك الأغلبية لا تستطيع إجراء أي تغييرات، مما يمنع مشكلة **Split-Brain** ويحافظ على اتساق الكلاستر.

---
### 9.4 Networking in Docker Swarm Components

In Docker Swarm, networking plays a critical role in enabling seamless communication between services and nodes. Let’s explore how Swarm manages internal and external traffic through its key networking components.

هذا الجزء يشرح **كيف يدير Docker Swarm الشبكات والأمان** حتى تبدو جميع الحاويات وكأنها تعمل على جهاز واحد، مع توفير التشفير واكتشاف الخدمات وتوزيع الحمل.

عند تشغيل Service في Swarm، غالبًا تكون الحاويات موزعة على عدة Nodes.

مثلاً:

```
Manager

        |
-------------------------
|           |           |
Worker1   Worker2    Worker3
```

ولنفترض أن لديك:

- frontend
- backend
- database

قد يتم توزيعها هكذا:

```
Worker1
---------
frontend

Worker2
---------
backend

Worker3
---------
database
```

السؤال:

**كيف يتواصل frontend مع backend وهو على جهاز مختلف؟**

هنا يأتي دور Networking في Swarm.

#### 9.4.1 **Overlay Networks and Service Discovery**

Docker Swarm’s networking capabilities provide sophisticated service discovery and communication:

- **Automatic DNS-based service discovery** — 
	- Every service receives a DNS name within the swarm. 
	- Docker Swarm automatically updates DNS records as containers start, stop, or relocate. 
	- Mercado Libre, Latin America’s largest e-commerce platform, leveraged this feature to eliminate its external service registry. Their microservices now discover each other using simple service names, regardless of physical container location.

- **Built-in encryption capabilities** — 
	- Overlay networks support automatic encryption for inter-node traffic using IPSec with AES encryption. 
	- Financial services company Robinhood relied on this feature when deploying Docker Swarm across multiple data centers, ensuring secure communication without additional VPN infrastructure.
- **Network isolation and multi-tenancy** — You can create multiple isolated overlay networks within the same swarm cluster. This enables running production and staging environments on shared infrastructure while maintaining complete network separation — a pattern commonly used in enterprise deployments.

**1) Automatic DNS-based Service Discovery**
الجملة:

> Every service receives a DNS name within the swarm.

أي أن كل Service تحصل تلقائيًا على اسم DNS.

مثلاً:

```
docker service create --name backend
```

يصبح اسمها داخل الشبكة:

```
backend
```

ولو أنشأت:

```
docker service create --name database
```

يصبح اسمها:

```
database
```

---

### بدون Service Discovery

كان يجب أن تعرف IP الخاص بكل Container.

مثلاً:

```
10.0.0.12

10.0.0.18

10.0.0.45
```

وهذه الـ IPs تتغير باستمرار.

---

### مع Swarm

يكفي أن تستخدم:

```
http://backend:8080
```

أو

```
database:5432
```

ولا يهم أين توجد الحاوية.

Docker DNS سيحول الاسم إلى الـ IP الصحيح.

---

### ماذا يحدث إذا انتقلت الحاوية؟

مثلاً:

قبل:

```
backend

Worker2
```

ثم تعطل Worker2.

يقوم Swarm بتشغيلها على:

```
Worker1
```

هل يحتاج التطبيق لتغيير شيء؟

لا.

يبقى الاتصال:

```
backend
```

Docker يحدث سجل DNS تلقائيًا.

ولهذا يقول:

> automatically updates DNS records

---

**2) Built-in Encryption**

الجملة:

> Overlay networks support automatic encryption

أي أن الاتصال بين الـ Nodes يمكن تشفيره.

بدون تشفير:

```
Worker1
   |
Network
   |
Worker2
```

أي شخص يستطيع اعتراض البيانات إذا تمكن من الوصول للشبكة.

---

أما مع التشفير:

```
Worker1

Encrypt

======== الشبكة ========

Decrypt

Worker2
```

حتى لو اعترض شخص البيانات فسيرى شيئًا مثل:

```
AF39B8129D....
```

وليس البيانات الأصلية.

---

الكتاب يذكر:

> IPSec + AES

أي أن Docker يستخدم تقنيات تشفير قوية لحماية البيانات أثناء انتقالها بين العقد.

---

**3) Network Isolation**

الجملة:

> You can create multiple isolated overlay networks.

أي يمكن إنشاء أكثر من شبكة.

مثلاً:

```
frontend-net
```

و

```
backend-net
```

و

```
staging-net
```

كل شبكة معزولة عن الأخرى.

مثلاً:

```
Production

frontend
backend
database
```

على شبكة:

```
prod-network
```

بينما بيئة الاختبار:

```
frontend-test

backend-test
```

على شبكة:

```
staging-network
```

لا يمكن لخدمات الإنتاج الوصول إلى خدمات الاختبار إلا إذا ربطتها بالشبكتين.

---
---


#### 9.4.2 Load Balancing and Ingress Routing

Docker Swarm’s ingress routing mesh provides powerful traffic management:

- **Swarm-wide port publishing** — 
	- When you publish a service port, it becomes accessible on every node in the swarm, regardless of where containers run. 
	- General Electric’s Predix platform utilizes this feature, allowing industrial IoT clients to connect to any node while Docker Swarm transparently routes traffic to appropriate service instances.
- **Session affinity capabilities** — 
	- For stateful applications, Docker Swarm supports session affinity through consistent hashing algorithms. 
	- This ensures users maintain connections to the same container instance across requests, preserving session state.
- **Automated health monitoring** — The routing mesh continuously monitors container health, automatically removing unhealthy instances from the load balancing pool. This ensures traffic only routes to responsive, healthy containers.

الآن بعد أن أصبحت الخدمات تستطيع التواصل، كيف يدخل المستخدم إلى التطبيق؟

---

**1) Swarm-wide Port Publishing**

الجملة:

> published service port becomes accessible on every node

وهذه من أهم خصائص Swarm.

لنفرض:

```
docker service create \
-p 80:80
```

ولدينا:

```
Worker1

Worker2

Worker3
```

حتى لو كانت الحاوية تعمل فقط على:

```
Worker2
```

فإن المستخدم يستطيع الدخول إلى:

```
Worker1:80
```

أو

```
Worker2:80
```

أو

```
Worker3:80
```

كلها تعمل.

---

كيف؟

لأن هناك شيء يسمى:

**Ingress Routing Mesh**

وهو يستقبل الطلبات على أي Node.

---

مثلاً:

```
Client

↓

Worker1
```

لكن الخدمة موجودة على:

```
Worker3
```

يقوم Swarm داخليًا بتحويل الطلب:

```
Client

↓

Worker1

↓

Worker3

↓

Container
```

والمستخدم لا يشعر بشيء.

---

**2) Session Affinity** ==تقارب الجلسة==

الجملة:

> users maintain connections to the same container

تخيل أن لديك ثلاثة Containers.

```
App1

App2

App3
```

إذا سجل المستخدم الدخول في:

```
App2
```

ثم جاء الطلب التالي وذهب إلى:

```
App1
```

قد يفقد الجلسة (Session)، إذا كانت الجلسات مخزنة داخل الحاوية.

Session Affinity تجعل المستخدم يعود غالبًا إلى نفس الحاوية باستخدام خوارزميات مثل **Consistent Hashing**.

> **ملاحظة:** هذه ليست الطريقة المفضلة في التطبيقات الحديثة؛ الأفضل أن تكون الجلسات مخزنة في Redis أو قاعدة بيانات مشتركة حتى لا تعتمد على حاوية معينة.

---

# 3) Automated Health Monitoring

لنفترض:

```
App1

App2

App3
```

وفجأة:

```
App2
```

توقفت.

يقوم Swarm باكتشاف ذلك عبر **Health Checks**.

فيصبح توزيع الطلبات:

```
App1

App3
```

ولا يرسل أي طلب إلى:

```
App2
```

ثم يحاول إنشاء نسخة جديدة إذا كان العدد المطلوب من الـ Replicas لم يعد متحققًا.


---
---

### 9.5 Security and Encryption Between Nodes

Security features in Docker Swarm components extend throughout the architecture:

- **Mutual TLS authentication**  ==**مصادقة TLS المتبادلة**==  —
	-  All nodes authenticate using automatically generated and rotated TLS certificates. 
	- The U.S. Department of Defense’s evaluation of container orchestration platforms highlighted Docker Swarm’s automatic certificate management as meeting their stringent security requirements without manual intervention.
- **Encrypted storage for cluster state** ==**تخزين مشفر لحالة المجموعة**== — 
	- Manager nodes encrypt cluster state at rest, protecting sensitive information like secrets and configurations. 
	- This encryption persists even if an attacker gains physical access to the manager node storage.
- **Granular access control** ==**التحكم الدقيق في الوصول**== — 
	- Docker Swarm integrates with Docker’s role-based access control system, enabling fine-grained permissions management ==إدارة دقيقة للأذونات==. 
	- Samsung’s multi-team deployment uses this feature to ensure teams can only access and modify their assigned services.

هذا الجزء يتحدث عن حماية الكلاستر نفسه.

---

**1) Mutual TLS Authentication**

الجملة:

> All nodes authenticate using TLS certificates.

أي أن كل Node تمتلك شهادة (Certificate).

عندما يحاول Node الانضمام:

بدلًا من أن يقول:

```
Hello
```

يقول:

```
هذه شهادتي
```

والـ Manager يرد:

```
وهذه شهادتي
```

إذا كانت الشهادتان صحيحتين:

✅ يتم الاتصال.

إذا لم تكن:

❌ يتم رفضه.

ولهذا يسمى:

**Mutual TLS (mTLS)**

لأن كلا الطرفين يثبت هويته للآخر.

كما أن Swarm يدير هذه الشهادات ويجددها تلقائيًا.

---

**2) Encrypted Cluster State**

الـ Manager يحتفظ ببيانات حساسة مثل:

- Secrets
- Passwords
- TLS Certificates
- Configurations

هذه تُخزن مشفرة على القرص.

أي إذا سرق شخص القرص الصلب فلن يستطيع قراءة هذه البيانات بسهولة لأنها ليست مخزنة كنص واضح.

---

**3) Granular Access Control**

الجملة:

> fine-grained permissions

أي يمكن تحديد الصلاحيات بدقة.

مثلاً:

```
Team A
```

يسمح له بإدارة:

```
frontend
```

بينما:

```
Team B
```

يسمح له بإدارة:

```
database
```

ولا يستطيع أي فريق تعديل خدمات الفريق الآخر.

---

#### كيف تعمل كل هذه المكونات معًا؟

لنفترض أن مستخدمًا يفتح موقعك:

```
Client
   │
   ▼
أي Node في الكلاستر (Ingress Routing Mesh)
   │
   ▼
Swarm Load Balancer
   │
   ▼
frontend Service
   │
   ▼
DNS الداخلي يحول "backend" إلى الحاوية المناسبة
   │
   ▼
backend Service
   │
   ▼
DNS الداخلي يحول "database" إلى الحاوية المناسبة
   │
   ▼
database Service
```

وخلال هذا المسار:

- تستخدم الخدمات **DNS الداخلي** للوصول إلى بعضها بأسماء الخدمات بدلًا من عناوين IP.
- تنتقل البيانات عبر **Overlay Network**، ويمكن تشفيرها بين الـ Nodes.
- إذا تعطلت إحدى الحاويات، يزيلها **Load Balancer** من مسار الطلبات ويعيد Swarm إنشاء نسخة جديدة.
- تتحقق العقد من هوية بعضها باستخدام **Mutual TLS**، بينما تُحفظ الأسرار وإعدادات الكلاستر مشفرة على أقراص الـ Manager Nodes.

هذه المنظومة هي ما يجعل Docker Swarm قادرًا على تشغيل تطبيقات موزعة بطريقة تبدو للمطور وكأنها تعمل على جهاز واحد، رغم أنها قد تكون موزعة على عشرات أو مئات العقد.

---
---

## 10.Implementing Docker Swarm Architecture in Production

### 10.1 Planning Your Swarm Cluster Design

Successful Docker Swarm deployments require careful planning:

- **Strategic manager node deployment** — 
	- Best practices recommend **odd numbers of manager nodes** (3, 5, or 7) for optimal Raft consensus operation. 
	- Expedia’s hotel booking platform demonstrates this principle — they deployed *five manager nodes across three data centers*, ensuring cluster survival even with complete data center failures.
الكتاب يذكر:

> five manager nodes across three data centers

مثلاً:

```
DC1

Manager1

Manager2
```

```
DC2

Manager3

Manager4
```

```
DC3

Manager5
```

إذا فقدت مركز بيانات كاملًا:

يبقى لديك 3 Managers.

والأغلبية = 3.

إذن يستمر الكلاستر.


- **Thoughtful worker node configuration** — 
	- *Node sizing should match workload requirements.* 
	- The Weather Channel discovered that using heterogeneous worker nodes — different configurations for different workload types — improved their resource utilization by 40% compared to uniform node sizing.

الجملة:

> Node sizing should match workload requirements.

ليس كل Worker يجب أن يكون بنفس المواصفات.

مثلاً:

لدينا تطبيق:

```
Frontend

Backend

AI Processing
```

هل يحتاج الجميع لنفس الموارد؟

طبعًا لا.

---

قد يكون لديك:

```
Worker A

4 CPU

8 GB RAM
```

لتشغيل:

```
Frontend
```

بينما:

```
Worker B

32 CPU

128 GB RAM
```

لتشغيل:

```
Machine Learning
```

هذا يسمى:

**Heterogeneous Workers**

أي عمال بمواصفات مختلفة حسب نوع الحمل.

وهذا أفضل من شراء أجهزة متطابقة إذا كانت الأحمال مختلفة.

- **Network architecture considerations** — 
	- Careful overlay network planning improves both security and performance. 
		- *Create separate networks* for different application tiers, 
		- implement network policies for traffic control, 
		- and consider bandwidth requirements between nodes.

ويجب أيضًا التفكير في:

- سرعة الاتصال بين العقد.
- كمية البيانات التي تنتقل بينها.
- أماكن وضع العقد.

---
### 10.2 Best Practices for High Availability

Production deployments require specific practices to ensure high availability:
هذا الجزء يشرح كيف تجعل التطبيق يعمل باستمرار حتى مع وجود أعطال.
- **Resource reservation strategies** ==**استراتيجيات حجز الموارد**== — 
	- Reserve adequate resources for Docker Swarm components themselves. ==خصص موارد كافية لمكونات Docker Swarm نفسها.==
	- Adobe Creative Cloud services reserve 10% of each node’s resources for system operations, preventing resource starvation that could destabilize the cluster.
خطأ شائع:

تشغيل التطبيقات بحيث تستهلك:

```
100%
```

من الـ CPU والذاكرة.

في هذه الحالة:

حتى Docker نفسه لن يجد موارد ليعمل.

وقد يتوقف:

- الـ Manager
- الـ Scheduler
- الـ Networking

---

لذلك تترك جزءًا من الموارد للنظام.

مثلاً:

```
Node

32 GB RAM
```

لا تعط التطبيقات:

```
32 GB
```

بل:

```
28 GB
```

واترك:

```
4 GB
```

للنظام وDocker.

الكتاب ذكر أن Adobe تحجز:

```
10%
```

من الموارد.

وهذا مثال عملي، وليس رقمًا إلزاميًا.

- **Rolling update configurations** ==**تحديثات التكوينات المتدرجة**== — 
	- Configure update parallelism and delays to prevent service disruption. 
		- Start with conservative settings ==ابدأ بإعدادات محافظة== — 
		- updating one or two replicas at a time —
		- and adjust based on service characteristics and testing results.

عندما تصدر نسخة جديدة.

لدينا:

```
Replica1

Replica2

Replica3

Replica4
```

إذا حدث تحديث لجميع النسخ دفعة واحدة:

```
Stop

Stop

Stop

Stop
```

سيتوقف الموقع.

---

لذلك يستخدم Swarm:

Rolling Update.

مثلاً:

```
Replica1
```

تحدث أولًا.

إذا نجحت:

```
Replica2
```

ثم:

```
Replica3
```

وهكذا.

يمكن التحكم بذلك مثلًا:

```
docker service update \
  --update-parallelism 1 \
  --update-delay 30s
```

أي:

- حدث نسخة واحدة.
- انتظر 30 ثانية.
- ثم حدث التالية.



- **Comprehensive backup procedures** ==**إجراءات النسخ الاحتياطي الشاملة**== — 
	- While Docker Swarm can recover from node failures, regular backups enable faster recovery from catastrophic events ==أحداث كارثية==. 
	- Implement automated backup procedures that capture cluster state without impacting performance.

الكثير يعتقد أن وجود عدة Managers يغني عن النسخ الاحتياطي.

وهذا غير صحيح.

Swarm يحميك من:

- تعطل Node.
- فقدان Worker.

لكن ماذا لو:

- حُذف الكلاستر بالكامل؟
- تلفت بيانات الـ Managers؟
- حدث خطأ بشري؟

هنا تحتاج Backup.

خصوصًا:

- Raft State
- Secrets
- Configs
- Compose Files
- بيانات التطبيقات



---

### 10.3 Monitoring and Troubleshooting Swarm Components

Effective monitoring ensures reliable operations:

- **Comprehensive metrics collection** — 
	- *Deploy monitoring agents as global services* to cover all nodes. 
	- Target’s e-commerce platform uses Prometheus deployed as a Docker Swarm service, collecting metrics on container performance, node health, and cluster operations.
هناك نوع من الخدمات في Swarm يسمى:

```
--mode global
```

أي:

تشغل نسخة واحدة على كل Node.

مثلاً:

```
Worker1

Node Exporter
```

```
Worker2

Node Exporter
```

```
Worker3

Node Exporter
```

كل Worker يجمع معلومات مثل:

- CPU
- RAM
- Disk
- Network

ثم يرسلها إلى:

```
Prometheus
```



- **Centralized log management** — 
	- Aggregate logs from all containers and nodes using Docker’s logging drivers. 
	- This centralization proves essential for troubleshooting issues that span multiple nodes or services.

بدلاً من الدخول لكل Worker:

```
docker logs
```

على كل جهاز.

تجمع كل الـ Logs في مكان واحد.

مثلاً:

```
Worker1
 \
Worker2 ---> Loki / ELK
 /
Worker3
```

فتستطيع البحث في جميع السجلات من شاشة واحدة.

وهذا مهم جدًا إذا كان الطلب مر بعدة خدمات على عقد مختلفة.


- **Proactive alerting strategies** ==**استراتيجيات التنبيه الاستباقية**== — 
	- Configure alerts for critical conditions like:
		- manager node failures, 
		- resource exhaustion, 
		- or service deployment failures. 
	- Bloomberg’s trading platform employs sophisticated alerting rules to detect and respond to issues before they impact trading operations.
المراقبة وحدها لا تكفي.

يجب أن يرسل النظام تنبيهًا عند وجود مشكلة.

مثلاً:

إذا:

```
CPU > 90%
```

يرسل:

📧 Email

أو

📱 Slack

أو

📞 PagerDuty

---

إذا مات Manager:

```
Manager3 DOWN
```

يصلك تنبيه فورًا.

إذا امتلأ القرص:

```
Disk = 95%
```

يصلك تنبيه قبل أن يتوقف النظام.

إذا فشل Deployment:

```
docker service update
```

يعطي Error.

يصل تنبيه أيضًا.

### كيف ترتبط هذه الممارسات ببعضها؟

يمكن تلخيصها كالتالي:

|المرحلة|الهدف|مثال عملي|
|---|---|---|
|**تصميم الكلاستر**|إنشاء بنية قوية|3 أو 5 Managers، وتوزيعهم على أكثر من مركز بيانات، واختيار مواصفات Workers المناسبة|
|**الشبكات**|تنظيم الاتصال بين الخدمات|فصل الإنتاج عن الاختبار، واستخدام Overlay Networks منفصلة|
|**High Availability**|استمرار الخدمة أثناء الأعطال|حجز موارد للنظام، استخدام Rolling Updates، وأخذ نسخ احتياطية منتظمة|
|**المراقبة**|اكتشاف المشكلات مبكرًا|Prometheus، تجميع السجلات، والتنبيهات الآلية|

#### أهم ما يجب أن تتذكره

إذا أردت تشغيل Docker Swarm في بيئة إنتاج حقيقية، فهناك خمس قواعد أساسية:

1. **استخدم عددًا فرديًا من Manager Nodes (3 أو 5 غالبًا)** لضمان عمل Raft بشكل صحيح.
2. **خصص Worker Nodes حسب نوع الحمل**، ولا تشترط أن تكون جميعها بنفس المواصفات.
3. **قسّم الشبكات حسب طبقات التطبيق** (Frontend، Backend، Database) لتحسين الأمان والتنظيم.
4. **حدّث الخدمات تدريجيًا (Rolling Updates)** مع ترك جزء من الموارد للنظام وDocker نفسه.
5. **راقب كل شيء**: اجمع المقاييس (Metrics)، والسجلات (Logs)، واضبط تنبيهات تلقائية حتى تعرف بالمشكلة قبل أن تؤثر على المستخدمين.

---
---

## 11. **_Real-World Container Orchestration Scenarios_**

### 11.1 Scaling Microservices with Docker Swarm

Real organizations implement various scaling strategies with Docker Swarm:

- **Metric-based scaling automation** — 
	- While Docker Swarm lacks built-in autoscaling ==على الرغم من أن Docker Swarm يفتقر إلى خاصية التوسع التلقائي المدمجة==, organizations integrate external monitoring for dynamic scaling. 
	- Zillow’s property listing service uses custom automation that monitors CPU utilization and adjusts service replica counts accordingly.
	- During peak home-searching hours, their services scale from 50 to 500 containers automatically.
- **Geographic service distribution** — 
	- Docker Swarm’s placement constraints enable geographic service distribution. 
	- Airbnb uses node labels and placement rules to ensure search services run near users, significantly reducing query latency and improving user experience.
- **Traffic spike management** — 
	- Docker Swarm’s combination of easy scaling and built-in load balancing helps handle unexpected traffic. 
	- When Disney+ launched, they leveraged Docker Swarm to rapidly scale streaming services by simply adding worker nodes and increasing replica counts.

### 11.2 Disaster Recovery and Failover Strategies

Organizations implement various disaster recovery approaches with Docker Swarm:

- **Multi-region deployment patterns** — 
	- Companies deploy separate swarm clusters in different regions with data synchronization between them. 
	- Nasdaq’s market data distribution system uses this approach, maintaining synchronized swarms that can take over if the primary region fails.
- **Standby cluster configurations** — 
	- Some organizations maintain warm standby clusters ready for immediate failover. 
	- These backup clusters stay synchronized with production but don’t actively serve traffic until needed.
- **Stateful service strategies** ==**استراتيجيات الخدمة ذات الحالة**== — 
	- Managing stateful services requires special consideration. 
	- Organizations typically use external state stores (databases, object storage) to persist data beyond container lifecycles, enabling rapid recovery without data loss.

هذا الفصل لا يتحدث عن Docker Swarm كأوامر (`docker service`, `docker stack`) بل عن **كيفية التفكير عند تشغيل نظام يخدم ملايين المستخدمين**.

الفرق كبير بين:

> "أعرف كيف أشغل Service."

وبين:

> "أعرف كيف أبني منصة تستمر في العمل أثناء الضغط والكوارث."

---

### السيناريو الأول: Scaling Microservices

لنفترض أن لديك تطبيقًا بسيطًا.

```
                Internet
                     │
             Load Balancer
                     │
         ┌───────────┴────────────┐
         │                        │
     Frontend                 API Service
                                   │
                ┌──────────────────┴─────────────┐
                │                                │
             Redis                          PostgreSQL
```

اليوم لديك:

- 100 مستخدم.

غدًا أصبح لديك:

- 100,000 مستخدم.

السؤال الحقيقي ليس:

> هل Docker Swarm يستطيع تشغيل 100 Replica؟

بل:

> **متى أزيدها؟**  
> **وأين أضعها؟**  
> **ومتى أقللها؟**

---

#### أولاً: Metric-Based Scaling

الكتاب يقول:

> Docker Swarm **لا يدعم** Autoscaling.

وهذه نقطة مهمة جدًا.

كثير من المبتدئين يظنون أن:

```
docker service create
```

يعني أن النظام سيكبر تلقائيًا.

لا.

Swarm يعرف فقط:

> Desired State

مثلاً:

```
replicas = 20
```

إذا مات Container يعيده.

لكن إذا احتجت:

```
200 Replica
```

لن يفعل شيئًا بنفسه.

---

##### كيف تحل الشركات هذه المشكلة؟

تضيف طبقة أخرى.

مثلاً:

```
Prometheus
        │
        ▼
AlertManager
        │
        ▼
Automation Script
        │
        ▼
Docker API
        │
        ▼
docker service scale
```

مثلاً:

إذا أصبح:

```
CPU > 80%
```

لمدة:

```
5 minutes
```

يقوم Script بتنفيذ:

```
docker service scale api=40
```

وبعد ساعة:

```
CPU = 20%
```

ينفذ:

```
docker service scale api=10
```

إذن Swarm لا يقوم بالـ Autoscaling.

**أنت تبنيه بنفسك.**

---

##### هل CPU هو أفضل Metric؟

لا.

وهنا يبدأ التفكير الحقيقي.



###### API لو كنت تدير:

ربما تراقب:

```
Requests/sec
```

وليس CPU.

---

###### إذا كنت تدير Kafka

ربما تراقب:

```
Consumer Lag
```

---

###### إذا كنت تدير Queue

ربما تراقب:

```
Queue Length
```

---

###### إذا كنت تدير Streaming

ربما تراقب:

```
Bandwidth
```

---

إذن اختيار الـ Metric أهم من عملية الـ Scaling نفسها.

---

### Geographic Distribution

الكتاب ذكر Airbnb.

الفكرة ليست:

> لدينا أكثر من سيرفر.

بل:

> أين نشغل الخدمة؟

لنفترض أن لديك:

```
Frankfurt

London

Singapore
```

ولدينا مستخدم من ألمانيا.

هل من المنطقي أن يذهب طلبه إلى:

```
Singapore
```

ثم يعود؟

طبعًا لا.

---

لذلك نستخدم:

Node Labels.

مثلاً:

```
docker node update \
--label-add region=eu
```

ثم:

```
placement:
  constraints:
    - node.labels.region == eu
```

فتصبح الخدمة الأوروبية تعمل فقط داخل أوروبا.

---

هذا يقلل:

- Latency

ويقلل:

- تكلفة الشبكة

ويحسن:

- تجربة المستخدم.

---

### Traffic Spike

الكتاب ذكر Disney+.

وهذه مشكلة كلاسيكية.

اليوم لديك:

```
200 Replica
```

ثم بدأ حدث عالمي.

أصبح لديك:

```
10x Traffic
```

إذا لم يكن لديك Worker جاهز.

فلن يفيدك:

```
docker service scale
```

لأنه لا توجد موارد.

لذلك التفكير الصحيح يكون:

```
هل لدي Capacity؟

هل يمكن إضافة Worker بسرعة؟

هل لدي Monitoring؟

هل لدي Automation؟
```

إذن Scaling ليس مجرد زيادة Replica.

بل:

**زيادة القدرة الاستيعابية بالكامل.**

---

### Disaster Recovery

وهذا الجزء أهم من السابق.

لأن الجميع يفكر:

> كيف أشغل النظام؟

لكن قليلًا من يفكر:

> ماذا لو اختفى النظام كله؟

---

#### Multi Region

نفترض أن لدينا:

```
Europe

Swarm A
```

و

```
US

Swarm B
```

ليس Swarm واحدًا.

بل:

**اثنان مستقلان.**

---

لماذا؟

لأن كارثة واحدة قد تدمر المنطقة كلها.

مثلاً:

```
AWS Region Down
```

أو

```
Power Failure
```

أو

```
Fiber Cut
```

---

إذا كان لديك Swarm واحد.

انتهى كل شيء.

---

أما إذا كان لديك:

```
EU Cluster

US Cluster
```

يمكن تحويل الـ DNS.

أو Load Balancer.

إلى الكلاستر الآخر.

---

وهذا يسمى:

Failover.

---

### Warm Standby

هناك ثلاثة أنواع غالبًا:

#### Cold Standby

لا يوجد شيء.

عند الكارثة تبدأ البناء.

قد يستغرق ساعات.

---

#### Warm Standby

كل شيء موجود.

لكن لا يستقبل Traffic.

مثلاً:

```
Production

200 Containers
```

و

```
Standby

200 Containers
```

لكن المستخدمين لا يدخلون إليه.

إذا مات الإنتاج.

خلال دقائق.

يتحول Traffic.

---

#### Active-Active

الكلاستران يعملان معًا.

وهذا أعقد بكثير.

---

### Stateful Services

وهذه النقطة التي يقع فيها معظم المبتدئين.

يفكرون أن:

```
Container
=
Application
=
Data
```

وهذا خطأ.

---

الحاوية مؤقتة.

اليوم:

```
Container ID

abc123
```

بعد ساعة.

أصبحت:

```
xyz999
```

كل شيء داخلها اختفى.

---

لذلك لا تضع البيانات المهمة داخل الحاوية.

---

التصميم الصحيح يكون:

```
Container

Stateless
```

والبيانات:

```
Database
```

أو:

```
S3
```

أو:

```
Redis
```

أو:

```
Ceph
```

أو أي Persistent Storage.

---

مثلاً.

إذا كان لديك:

```
User uploads image
```

هل تحفظ الصورة داخل:

```
/app/uploads
```

داخل الحاوية؟

لا.

لأن أول Deployment سيحذفها.

---

احفظها في:

```
S3
```

ثم يمكن حذف الحاوية ألف مرة.

لن تخسر شيئًا.

---

### التفكير الذي يميز الـ Senior

إذا سألت Junior:

> كيف تزيد الخدمة؟

سيقول:

```
docker service scale
```

وهذا صحيح.

---

إذا سألت Senior:

سيبدأ بطرح أسئلة قبل أن يلمس لوحة المفاتيح:

- **ما الذي يدفع قرار التوسعة؟** CPU، عدد الطلبات، طول الطوابير، أم زمن الاستجابة؟
- **هل توجد سعة فعلية على الـ Workers؟** أم أنني سأحتاج لإضافة Nodes أولًا؟
- **هل التطبيق Stateless؟** أم أن الجلسات والبيانات مرتبطة بحاوية معينة؟
- **إذا تعطل Data Center كامل، كم يستغرق استعادة الخدمة (RTO)؟ وكم بيانات يمكنني تحمل فقدانها (RPO)؟**
- **هل قاعدة البيانات قادرة على تحمل 10 أضعاف عدد الطلبات، أم أنها ستكون عنق الزجاجة حتى لو أضفت مئات الـ Replicas؟**
- **هل لدي Monitoring وAlerts وRunbooks حتى يعرف الفريق بالمشكلة ويستجيب لها بسرعة؟**

لأن المشكلة في بيئات الإنتاج ليست عادةً أن Docker Swarm لا يستطيع تشغيل المزيد من الحاويات، بل أن **النظام بالكامل** (التطبيق، قاعدة البيانات، التخزين، الشبكات، والمراقبة) يجب أن يكون مصممًا ليستوعب النمو والأعطال دون التأثير على المستخدمين.

وهذه هي النقلة الحقيقية من معرفة أوامر Docker إلى التفكير كمهندس DevOps مسؤول عن منصة إنتاج كاملة.


---
---
---

## 12.Getting Started with Docker Swarm for Your DevOps Journey

Ready to scale your containerized apps with ease? Docker Swarm offers a simple yet powerful way to orchestrate containers for your DevOps journey. Here’s how to get started.

### Essential Commands and Configuration

Understanding fundamental Docker Swarm commands is crucial for getting started:

- **Cluster initialization and management** — 
	- Beginning with `docker swarm init` to create your cluster and ‘docker swarm join’ to add nodes, you’ll need to understand: 
		- node labels, 
		- availability modes, 
		- and role assignments. 
	- Best Buy’s development team created standardized node labeling conventions that simplified service placement and maintenance across their clusters.
- **Service deployment and lifecycle management** —
	- Commands like `docker service create` and `docker service update` form the foundation of application management. 
	- Understanding:
		- update configurations, 
		- rollback capabilities, 
		- and health check parameters ensures smooth deployments. 
	- Many organizations develop wrapper scripts to enforce standards and simplify common operations.
- **Stack deployment for complex applications** — 
	- Docker Stack enables deploying complete applications using compose files. 
	- The `docker stack deploy` command with version-controlled compose files has become the standard approach for managing multi-service applications in production environments.

## 13.Bottom Line

Docker Swarm architecture offers a pragmatic approach to container orchestration that balances simplicity with powerful features. From Spotify’s massive streaming infrastructure to financial institutions processing sensitive transactions, organizations worldwide rely on Docker Swarm components for their production workloads. The platform’s tight integration with Docker, straightforward concepts, and proven scalability make it an excellent choice for teams beginning their container orchestration journey or seeking a less complex alternative to other platforms. Understanding these architectural components and real-world implementation patterns provides the foundation for making informed decisions about your container orchestration strategy.