# Calico High-Level Architecture
## شرح معماري مبسّط وموثّق لمكوّنات Calico

> **الهدف من الوثيقة:** فهم الصورة الكبيرة (High-level Architecture) لكيفية تعاون مكوّنات Calico داخل Kubernetes، مع التمييز بين إدارة الإعدادات، وتجهيز شبكة الـ Pods، وتمرير الـ Traffic، وتطبيق Network Policies، ومراقبة الاتصالات.

| العنصر | القيمة |
|---|---|
| الموضوع | Calico High-level Architecture |
| بيئة التطبيق | Kubernetes على kind |
| إصدار Calico المستخدم في الـ Lab | v3.33.0 |
| طريقة التثبيت | Tigera Operator |
| مستوى الشرح | Architecture / Conceptual |

---

## ما المقصود بـ High-level Architecture؟

مصطلح **High-level Architecture** يعني النظر إلى النظام من مستوى عام لفهم:

- ما المكوّنات الرئيسية التي يتكوّن منها؟
- ما المسؤولية الأساسية لكل مكوّن؟
- كيف تتبادل المكوّنات المعلومات؟
- أين يتم اتخاذ القرار، وأين يتم تنفيذ العمل فعليًا؟
- ما المكوّنات الأساسية لتشغيل الشبكة، وما المكوّنات الإضافية للتوسّع أو المراقبة؟

في هذا المستوى لا نحتاج إلى معرفة كل ملف إعداد أو كل أمر داخلي ينفذه المكوّن. نريد أولًا بناء **Mental Model** صحيح للنظام.

في Calico من المفيد تقسيم الصورة إلى أربع مجموعات وظيفية:

1. **Management & Configuration:** إدارة تثبيت Calico والتحقق من الإعدادات ومزامنة الحالة.
2. **Node Networking & Data Plane:** تجهيز شبكة الـ Pods وتطبيق إعدادات الشبكة والسياسات على الـ Nodes.
3. **Scaling:** توزيع تحديثات الإعدادات بكفاءة في الـ Clusters الكبيرة.
4. **Network Visibility:** جمع معلومات الاتصالات وعرضها لأغراض المراقبة والتحليل.

## الصورة العامة (Architecture Diagram)

> الرسم التالي تصوّري (Conceptual). الأسهم توضّح علاقات منطقية وتدفّق إعدادات أو معلومات، وليست بالضرورة اتصالات مباشرة بين كل مكوّنين.

```mermaid
flowchart TB
    API["Kubernetes API Server"]
    CRD["Calico CRDs / Resources"]

    subgraph MGMT["Management and Configuration"]
        OP["Tigera Operator"]
        WH["Calico Admission Webhooks"]
        KC["Calico Kube Controllers"]
    end

    subgraph NODE["Kubernetes Nodes"]
        CNI["Calico CNI"]
        IPAM["Calico IPAM"]
        FELIX["Felix Agent"]
        DP["Linux Data Plane"]
        BIRD["BIRD / BGP (when enabled)"]
    end

    subgraph SCALE["Scaling"]
        TYPHA["Typha (optional scaling component)"]
    end

    subgraph OBS["Network Visibility"]
        GOLD["Goldmane"]
        WHISKER["Whisker"]
    end

    API <--> CRD
    API --> OP
    API <--> WH
    API <--> KC
    OP -. manages installation .-> NODE
    OP -. manages components .-> SCALE
    OP -. manages components .-> OBS
    CNI --> IPAM
    CNI --> DP
    KC --> TYPHA
    TYPHA --> FELIX
    KC -. configuration updates .-> FELIX
    FELIX --> DP
    FELIX -. configures BGP when enabled .-> BIRD
    FELIX -. flow information .-> GOLD
    GOLD --> WHISKER
```

### كيف تقرأ الرسم؟

- **Kubernetes API Server:**
   هو واجهة Kubernetes التي تُقرأ منها وتُكتب فيها موارد Kubernetes وموارد Calico.
- **Calico CRDs:**
   تضيف أنواع موارد خاصة بـ Calico إلى Kubernetes API.
- **Tigera Operator:**
   يدير دورة حياة تثبيت Calico ومكوّناته.
- **CNI وIPAM:**
   يشاركان في إعداد شبكة الـ Pod وتخصيص عنوان IP له عند إنشائه.
- **Felix:**
   يطبّق إعدادات الشبكة والسياسات على الـ Node.
- **Linux Data Plane:**
   هو المسار الذي يعالج الـ Packets فعليًا.
- **Typha:**
   يساعد في توزيع تحديثات الحالة على عدد كبير من Felix agents.
- **Goldmane وWhisker:**
   يقدّمان وظائف Network Flow visibility، وليسا شرطًا لتمرير الـ Pod traffic الأساسي.

## Kubernetes API Server وCalico CRDs

### Kubernetes API Server

الـ API Server هو نقطة الدخول الرئيسية للتعامل مع Kubernetes. عندما ننفّذ أمرًا مثل:

```bash
kubectl apply -f network-policy.yaml
```

يرسل `kubectl` الطلب إلى Kubernetes API Server. يقوم الـ API Server بمعالجة الطلب وتخزين الـ Resource إذا تم قبوله.

### ما هي CRDs؟

**CustomResourceDefinitions (CRDs):**
 هي آلية تسمح بإضافة أنواع موارد جديدة إلى Kubernetes API.

Calico
 يستخدم موارد Kubernetes وموارد مخصصة له، مثل:

- `Installation`
- `IPPool`
- `NetworkPolicy` الخاصة بـ Calico
- `BGPPeer`
- `FelixConfiguration`

> **تمييز مهم:** Kubernetes NetworkPolicy القياسية وCalico NetworkPolicy ليستا المورد نفسه. Calico يستطيع تطبيق Kubernetes NetworkPolicies، كما يوفّر موارد وسياسات إضافية خاصة به.

أمثلة للاستكشاف:

```bash
kubectl get crds | grep -i projectcalico
kubectl get ippools.projectcalico.org
kubectl get installation.operator.tigera.io
```

**الفكرة الأساسية:** الـ API Server وموارد Calico تمثلان واجهة حفظ وإدارة الـ Desired State؛ أما تطبيق الإعدادات على الـ Nodes فتقوم به مكوّنات أخرى.

## Management & Configuration Layer

هذه الطبقة مسؤولة عن إدارة Calico ومزامنة الإعدادات. لا ينبغي الخلط بينها وبين الـ Data Plane الذي يعالج الـ Network Packets.

### Tigera Operator

**المسؤولية:** Installation and Lifecycle Management.

الـ Tigera Operator يراقب موارد التثبيت، خصوصًا مورد `Installation`، ثم ينشئ مكوّنات Calico المطلوبة ويحافظ على حالتها وفق الإعداد المطلوب.

من مسؤولياته:

- تثبيت مكوّنات Calico.
- إدارة إعدادات التثبيت.
- مراقبة الحالة المطلوبة ومقارنتها بالحالة الفعلية.
- إدارة تغييرات الإعدادات ودورة حياة المكوّنات.

هذا مثال على **Operator Pattern** في Kubernetes:
 Controller
  متخصص يراقب موارد معينة ويعمل باستمرار للوصول إلى الحالة المطلوبة.

```text
Installation Custom Resource
            |
            v
     Tigera Operator
            |
            v
Create / Configure Calico Components
            |
            v
       Cluster State
```

الـ Operator لا يمرّر Packets بين الـ Pods، ولا يقوم بنفس وظيفة Felix.

### Calico Admission Webhooks

**المسؤولية:** Admission Validation and Defaulting.

تعمل الـ Admission Webhooks كجزء من مسار قبول الموارد في Kubernetes API. عند إرسال Resource ينطبق عليها webhook:

1. يصل الطلب إلى Kubernetes API Server.
2. يرسل الـ API Server طلب Admission إلى الـ Webhook المناسب.
3. يتم التحقق من البيانات أو تطبيق قيم افتراضية وفق نوع الـ Webhook.
4. يقبل الـ API Server الطلب أو يرفضه بناءً على نتيجة المعالجة.

الـ Webhooks لا تطبّق Network Policies على الـ Packets، ولا تقوم بعمل CNI.

### Calico Kube Controllers

**المسؤولية:** مراقبة Kubernetes resources ومزامنة الحالة المطلوبة مع Calico.

تراقب هذه الـ Controllers تغيّرات موارد Kubernetes ذات الصلة، وتحدّث معلومات Calico المقابلة عند الحاجة.

مثال مبسّط:

- ينشئ المستخدم Kubernetes NetworkPolicy.
- يحفظ Kubernetes API Server الـ Resource.
- تراقب مكوّنات Calico التغيير وتحدّث حالة Calico اللازمة.
- تصل معلومات السياسة إلى الـ Node agents ليتم تطبيقها.

**تمييز مهم:**

- `Tigera Operator`: 
  يدير تثبيت Calico ومكوّناته.
- `Calico Kube Controllers`: 
  تتعامل مع مزامنة موارد Kubernetes وCalico.
- `Felix`:
   يطبّق إعدادات الشبكة والسياسات على الـ Node.

## Node Networking & Data Plane

هذه الطبقة هي الأقرب إلى حركة البيانات الفعلية بين الـ Pods.

### Calico CNI

**المسؤولية:** إعداد شبكة الـ Pod عند إنشائه.

CNI اختصار لـ **Container Network Interface**،
 وهي مواصفة تحدد طريقة تفاعل الـ Container Runtime مع Plugin الشبكة.

بشكل مبسّط، عند إنشاء Pod:

1. يختار Kubernetes Scheduler الـ Node.
2. يطلب Kubelet من الـ Container Runtime إنشاء Pod sandbox.
3. يستدعي الـ Container Runtime الـ CNI plugin وفق إعداد الشبكة.
4. يقوم Calico CNI بإعداد واجهة الشبكة والاتصال المطلوب للـ Pod.
5. يتم تخصيص عنوان IP من خلال IPAM عند استخدام Calico IPAM.

الـ CNI ليس Network Controller يعمل كـ Deployment مستقل بالضرورة؛
 هو Plugin يُثبّت على الـ Node ويستدعيه الـ Container Runtime عند الحاجة.

### Calico IPAM

**المسؤولية:** IP Address Management.

IPAM مسؤول عن تخصيص وإدارة عناوين IP الخاصة بالـ Pods من الـ IP Pools المعرّفة في Calico.

مثال توضيحي:

```text
Pod Network Pool: 192.168.0.0/16

Node A: 192.168.0.0/24
Node B: 192.168.1.0/24
Node C: 192.168.2.0/24
```

هذه العناوين مثال توضيحي لتقسيم العناوين، وليست بالضرورة نفس ترتيب العناوين الذي سيحصل عليه كل Node في كل Cluster.

**الفرق بين CNI وIPAM:**

| CNI | IPAM |
|---|---|
| يجهّز اتصال شبكة الـ Pod | يخصّص عنوان IP |
| يضبط واجهة الشبكة | يدير العناوين والـ allocations |
| يُستدعى أثناء إعداد Pod network | يُستدعى كجزء من عملية تخصيص العنوان |

### Felix

**المسؤولية:** Node-level Networking Configuration and Policy Enforcement.

Felix هو Agent يعمل على كل Node من خلال `calico-node`.
 يراقب الحالة والإعدادات المطلوبة، ثم يبرمج الـ Host networking والـ Data Plane لتحقيقها.

من أهم وظائفه:

- إعداد Routes المطلوبة.
- تطبيق Network Policy rules.
- إدارة إعدادات واجهات الشبكة ذات الصلة.
- مراقبة حالة الشبكة والإبلاغ عن الأخطاء.

**مثال NetworkPolicy:**

إذا كانت هناك Policy تمنع Pod من الوصول إلى Pod آخر، يقوم Felix على الـ Node المعنية ببرمجة القواعد المطلوبة في الـ Data Plane حتى يتم تطبيق المنع.

Felix لا يساوي الـ Data Plane:

- Felix يقرّر ويبرمج القواعد المطلوبة.
- الـ Data Plane يتعامل مع الـ Packets وفق القواعد المبرمجة.

### Linux Data Plane

**المسؤولية:** معالجة الـ Network Packets فعليًا.

هو الجزء الذي يطبّق قواعد الشبكة على حركة البيانات. حسب إعداد Calico، قد يستخدم آليات مثل:

- `iptables`
- `nftables`
- `eBPF`

ليس من الصحيح افتراض أن كل تثبيت Calico يستخدم الآليات الثلاث معًا؛ نوع الـ Data Plane يعتمد على إعداد التثبيت والإصدار والبيئة.

**العلاقة الأساسية:**

```text
Desired Network Configuration
             |
             v
           Felix
             |
             v
     Linux Data Plane
             |
             v
      Packet Processing
```

### BIRD وBGP

**المسؤولية:** تبادل معلومات الـ Routing باستخدام BGP عند استخدام BGP backend.

- **BGP:** بروتوكول لتبادل معلومات الـ Routes بين Routers أو أنظمة التوجيه.
- **BIRD:** Routing daemon يمكن أن يستخدمه Calico لتبادل هذه المعلومات.

في إعداد BGP، يمكن أن يعلن كل Node عن الشبكات التي يستطيع الوصول إليها، ويتعلم الـ Nodes الأخرى هذه الـ Routes.

لكن BIRD ليس مطلوبًا في كل إعدادات Calico.

**في الـ Lab الحالي:** تم استخدام VXLAN CrossSubnet.
 لذلك لا تفترض أن BIRD هو المسؤول عن تمرير الترافيك بين الـ Nodes في هذا الإعداد. 
 يمكن لـ VXLAN توفير Overlay networking بين الشبكات الفرعية المختلفة دون الاعتماد على BGP لتبادل الـ Pod routes.

## Scaling Layer — Typha

**المسؤولية:** تقليل ضغط الاتصالات وتوزيع تحديثات الحالة بكفاءة.

عندما يكبر الـ Cluster ويحتوي على عدد كبير من Nodes، يصبح من غير الفعّال أن ينشئ كل Felix اتصالات مستقلة كثيرة مع مصدر البيانات.

Typha يعمل كطبقة وسيطة تساعد في:

- تقليل عدد اتصالات الـ Datastore.
- تجميع وتوزيع التحديثات.
- تقليل التكرار في تحديثات الحالة.
- تحسين قابلية التوسّع (Scalability).

```text
       Kubernetes API / Datastore
                   |
                   v
                 Typha
          /        |        \
         v         v         v
      Felix     Felix     Felix
     Node A    Node B    Node C
```

Typha لا يستبدل Felix، ولا يقوم بنفس وظيفة CNI، ولا يُعدّ الـ Data Plane الذي يمرّر Packets.

وجوده وطريقة استخدامه يعتمدان على إعداد Calico وحجم البيئة.

## Network Visibility Layer — Goldmane وWhisker

هذه الطبقة تساعد على فهم الاتصالات ومراقبة الـ Network Flows. وهي منفصلة وظيفيًا عن آلية تمرير الـ Packets الأساسية.

### Goldmane

**المسؤولية:** Network Flow Aggregation and Querying.

يستقبل Goldmane معلومات الـ Network Flows من مكوّنات Calico التي توفر هذه المعلومات، ويجمعها ويتيحها للاستعلام.

يمكن الاستفادة من هذه البيانات لفهم:

- أي Workloads تتواصل مع بعضها؟
- ما مصادر ووجهات الاتصالات؟
- ما معلومات الـ Flow المتاحة خلال فترة معينة؟

### Whisker

**المسؤولية:** Network Flow Visualization.

Whisker هو واجهة مرئية لاستكشاف معلومات الـ Network Flows التي يوفرها Goldmane.

يساعد في تحليل الاتصالات بين الـ Workloads وفهم سلوك الشبكة.

```text
Calico Nodes / Flow Information
               |
               v
            Goldmane
               |
               v
             Whisker
               |
               v
       Network Flow Visualization
```

**مهم:** Goldmane وWhisker لا يقومان بإنشاء اتصال Pod-to-Pod ولا يمنعان الترافيك بدلًا من Felix والـ Data Plane. هما مكوّنان للرؤية والتحليل.

## رحلة إنشاء Pod: كيف تتعاون المكوّنات؟

لنربط الأجزاء ببعضها من خلال سيناريو إنشاء Pod جديد.

1. **Scheduler:** يختار الـ Node التي سيعمل عليها الـ Pod.
2. **Kubelet / Container Runtime:** يبدأان عملية إنشاء Pod sandbox.
3. **Calico CNI:** يتم استدعاؤه لإعداد شبكة الـ Pod.
4. **Calico IPAM:** يخصّص عنوان IP من الـ IP Pool.
5. **Node networking:** يتم إعداد الاتصال والواجهات المطلوبة.
6. **Felix:** يضمن تطبيق إعدادات الشبكة والسياسات المطلوبة على الـ Node.
7. **Linux Data Plane:** يعالج الـ Packets وفق الإعدادات والقواعد المطبقة.

> ملاحظة: هذه رحلة مفاهيمية وليست ترتيبًا زمنيًا صارمًا لكل العمليات الداخلية. بعض الإعدادات والتحديثات تتم بالتوازي أو قبل إنشاء الـ Pod.

## رحلة تطبيق NetworkPolicy

لنفترض أننا أنشأنا Kubernetes NetworkPolicy تمنع الـ Ingress إلى مجموعة من الـ Pods إلا من مصادر محددة.

```text
kubectl apply -f network-policy.yaml
                 |
                 v
        Kubernetes API Server
                 |
                 v
       Calico Controllers observe
          and synchronize state
                 |
                 v
       Updates reach node agents
          (Typha if enabled)
                 |
                 v
               Felix
                 |
                 v
         Linux Data Plane
                 |
                 v
      Traffic allowed or denied
       according to the policy
```

الخطوات الأساسية:

1. المستخدم يرسل الـ NetworkPolicy إلى Kubernetes API Server.
2. الـ API Server يقبل الـ Resource بعد استكمال مراحل التحقق والـ Admission ذات الصلة.
3. Calico يراقب التغيير ويزامن الحالة المطلوبة.
4. تصل معلومات السياسة إلى Felix على الـ Nodes المعنية، مباشرة أو عبر Typha عند استخدامه.
5. Felix يبرمج قواعد الـ Data Plane.
6. يتم السماح أو المنع وفقًا لقواعد السياسة.

**الخلاصة:** إنشاء الـ Policy شيء، وتطبيقها على الـ Network Packets شيء آخر. الـ API والـ Controllers يديرون حالة السياسة، بينما Felix والـ Data Plane يحققان enforcement.

## جدول مراجعة سريع

| Component | المسؤولية الأساسية | النطاق |
|---|---|---|
| Kubernetes API Server | واجهة إدارة Kubernetes resources | Cluster |
| Calico CRDs | إضافة أنواع موارد Calico إلى Kubernetes API | Cluster |
| Tigera Operator | تثبيت وإدارة دورة حياة Calico | Cluster |
| Admission Webhooks | Validation / Defaulting | Cluster |
| Calico Kube Controllers | مراقبة ومزامنة موارد Kubernetes وCalico | Cluster |
| Calico CNI | إعداد شبكة الـ Pod | كل Node عند إنشاء Pod |
| Calico IPAM | تخصيص وإدارة Pod IPs | أثناء إعداد الشبكة |
| Felix | إعداد الشبكة وتطبيق السياسات | كل Node |
| Linux Data Plane | معالجة الـ Packets | كل Node |
| BIRD / BGP | تبادل Routes عند تفعيل BGP | حسب إعداد التوجيه |
| Typha | توزيع تحديثات الحالة بكفاءة | Scaling layer |
| Goldmane | تجميع وإتاحة Network Flow data | Visibility |
| Whisker | عرض Network Flow data | Visibility |

## نقاط مهمة للمذاكرة وCKA

ركّز على فهم العلاقات التالية:

1. **CNI vs IPAM:** الأول يجهّز الشبكة، والثاني يخصّص الـ IP.
2. **Felix vs Data Plane:** الأول يبرمج القواعد، والثاني يطبّقها على الـ Packets.
3. **Operator vs Kube Controllers:** الأول يدير تثبيت Calico، والثاني يزامن موارد Kubernetes وCalico.
4. **BIRD vs VXLAN:** BIRD يرتبط بتبادل Routes عبر BGP؛ VXLAN آلية Overlay لنقل الترافيك بين Nodes.
5. **Typha:** تحسين توزيع التحديثات وقابلية التوسّع، وليس بديلًا عن Felix.
6. **Goldmane / Whisker:** Visibility and observability، وليسا شرطًا لعمل الـ CNI الأساسي.

لـ CKA، الأولوية العملية الأكبر تكون لفهم CNI، وPod networking، وNetworkPolicy، وIngress/Egress، وكيفية اختبار الاتصال بين Pods.

---

## Official References

للتعمق ومراجعة التفاصيل الفنية، استخدم توثيق Calico الرسمي، ويفضّل اختيار وثائق الإصدار المطابق لبيئتك عند توفرها:

1. [Calico Architecture Overview](https://docs.tigera.io/calico/latest/reference/architecture/overview) — نظرة عامة على بنية Calico ومكوّناتها.
2. [Calico Components](https://docs.tigera.io/calico/latest/reference/architecture/overview#components) — وصف المكوّنات وأدوارها.
3. [Tigera Operator Installation API](https://docs.tigera.io/calico/latest/reference/installation/api) — موارد وإعدادات التثبيت.
4. [Calico CNI Plugin](https://docs.tigera.io/calico/latest/reference/cni-plugin/configuration) — إعدادات CNI.
5. [Calico IPAM](https://docs.tigera.io/calico/latest/reference/configure-ipam) — إدارة وتخصيص عناوين IP.
6. [Calico Network Policy](https://docs.tigera.io/calico/latest/network-policy/get-started/calico-policy/calico-network-policy) — سياسات الشبكة.
7. [Calico VXLAN](https://docs.tigera.io/calico/latest/networking/configuring/vxlan-ipip) — إعداد VXLAN وIP-in-IP.
8. [Typha](https://docs.tigera.io/calico/latest/reference/typha/overview) — دور Typha في قابلية التوسّع.
9. [Flow Visibility](https://docs.tigera.io/calico/latest/observability/flow-visualization) — Goldmane وWhisker ورؤية الـ Network Flows.

> **Version note:** هذه الوثيقة تشرح المفاهيم المعمارية المرتبطة ببيئة Calico v3.33.0. أسماء المكوّنات وتفاصيل توفرها قد تختلف حسب إصدار Calico والـ features المفعّلة وطريقة التثبيت. راجع توثيق الإصدار الفعلي عند تنفيذ تغييرات على Cluster إنتاجي.

---

## Final Mental Model

```text
MANAGEMENT
Tigera Operator + Webhooks + Kube Controllers
                    |
                    v
NODE NETWORKING
CNI + IPAM + Felix
                    |
                    v
DATA PLANE
Linux networking mechanisms
                    |
                    v
PACKET PROCESSING

SCALING
Typha distributes updates efficiently

ROUTING
BIRD / BGP when BGP is enabled

VISIBILITY
Goldmane + Whisker
```

إذا استطعت شرح هذه العلاقات بكلماتك، فأنت فهمت الـ High-level Architecture لـ Calico، وأصبحت جاهزًا للانتقال إلى تفاصيل كل مكوّن على حدة.
