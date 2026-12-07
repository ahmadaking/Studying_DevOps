---
type: lesson
domain: kubernetes
phase: fundamentals
level: intermediate
status: in-progress
priority: high
lesson: L02
topics: Pod
prerequisites: "[K8s L1 - Arch](../1.1%20Kubernetes%20Architecture/K8s%20L1%20-%20Arch.md)"
---
> [!info] This chapter covers
> - Understanding how and when to group containers
> - Running an application by creating a Pod object from a YAML file
> - Communicating with an application, viewing its logs, and exploring its environment
> - Adding a sidecar container to extend the pod’s main container
> - Initializing pods by running init containers at pod startup
# Kubernetes — L2: Pod

دلوقتي ندخل أول Kubernetes object فعلي، والـ**Pod** مهم جدًا لأن معظم باقي الـKubernetes concepts هتتبني عليه.

---
![IMG-20260811232010927](../../../../../Attachment/IMG-20260811232010927.png)

## 1. قبل Kubernetes: الـContainer

في Docker ممكن تعمل:

```
docker run nginx
```

فتكون عندك:

```
Host
└── Container
    └── nginx
```

طبيعي جدًا تسأل:

> ليه Kubernetes ما يديرش الـContainer مباشرة؟

الإجابة مهمة.

Kubernetes قرر إن **الـunit الأساسية للـdeployment والـscheduling مش الـContainer، وإنما الـPod**.

---

## 2. ما هو الـPod؟

الـPod هو:

> **أصغر deployable unit في Kubernetes.**

لكن خلي بالك:

**Pod ≠ Container**

الـPod ممكن يحتوي:

```
Pod
├── Container A
├── Container B
└── Container C
```

وغالبًا في التطبيقات العادية:

```
Pod
└── Application Container
```

لكن Kubernetes **يسمح** بأكثر من container داخل نفس الـPod عندما يكون بينهم ارتباط قوي ويحتاجون مشاركة بعض الموارد.

---

## 3. لماذا اخترع Kubernetes الـPod؟

دي أهم نقطة في الدرس.

تخيل application container محتاج:

- logging agent
- proxy
- monitoring agent

مثلاً:

```
Pod
├── Application
├── Log Collector
└── Sidecar Proxy
```

الـcontainers الثلاثة:

- يعيشون معًا
- يتم scheduling لهم معًا
- لهم نفس lifecycle
- يمكنهم مشاركة network
- يمكنهم مشاركة volumes

فـKubernetes يقول:

> أنا أريد أن أتعامل مع هذه المجموعة كوحدة واحدة.

وهذه الوحدة هي:

**Pod**

- pods may contain several, it’s **not uncommon** ==ليس أمراً غير مألوف== for a pod to contain just a single container.
- When a pod has multiple containers: 
	- all of them run on the same worker node
	- a single pod instance never spans multiple nodes. Figure 5.2 will help you visualize this information.

![IMG-20260914214623205](../../../../../Attachment/IMG-20260914214623205.png)

### 3.1 Understanding why we need pods
#### 3.1.1 UNDERSTANDING WHY ONE CONTAINER SHOULDN’T CONTAIN MULTIPLE PROCESSES

We need **Pods** because an application may consist of multiple processes that need to communicate through **IPC (Inter-Process Communication)** or shared files and therefore must run on the same computer.

Although a container can run multiple processes, this makes it difficult to manage. **Containers are designed around running a single main process** (excluding its child processes), and both container tooling and Kubernetes assume this model.

For example, containerized processes are expected to write logs to **standard output**. If multiple processes share one container, their logs are mixed together, making it difficult to determine which process produced each line.

Both container tooling and Kubernetes were developed around this fact.

Also, the **container runtime only restarts the container when its root process terminates**. It doesn't monitor or restart child processes independently; the root process is responsible for keeping them running.

**Therefore, to fully benefit from container runtime features, each container should generally run only one process.**


#### 3.1.2 UNDERSTANDING HOW A POD COMBINES MULTIPLE CONTAINERS


Since a container should generally run only one process, we need a higher-level construct that allows **related processes to run together across multiple containers** while still communicating as if they were on the same computer. This is why **Pods** were introduced.

A **Pod** groups closely related containers, giving their processes an environment similar to running together in one container. They remain somewhat isolated but **share certain resources**, combining the benefits of containers with the ability for processes to work together. A Pod therefore makes these interconnected containers manageable as a **single unit**.

Containers normally have their own Linux **namespaces**, but Kubernetes can configure containers in the same Pod to share some of them:

1. **Network namespace:** All containers share the same *network interfaces*, *IP address(es)*, and *port space*. Therefore, containers in the same Pod **cannot bind to the same port**, while containers in different Pods have separate network namespaces and can use the same ports.
2. **UTS namespace:** Containers share the same **hostname**.
3. **IPC (Inter-Process Communication) namespace:** Containers can communicate using normal **IPC mechanisms**.
4. **PID namespace:** A Pod can *optionally* use a shared PID namespace, allowing all containers to share one process tree. This must be explicitly enabled.

> **NOTE:** If containers use separate PID namespaces, they cannot see each other's processes or send signals such as `SIGTERM` or `SIGINT` to each other.

Sharing these namespaces makes processes in a Pod appear to be running together, even though they are actually running in separate containers.

In contrast, each container always has its own **Mount namespace** and therefore its own filesystem. If containers need to share files, a **Volume** can be added to the Pod and mounted into both containers. They still have separate Mount namespaces, but both access the same shared volume.
![IMG-20260914215754134](../../../../../Attachment/IMG-20260914215754134.png)


### 3.2 Organizing containers into pods

*You can think of each pod as a separate computer*. 
Unlike virtual machines, which typically host multiple applications, you typically run only one application in each pod. 
You never need to combine multiple applications in a single pod, as pods have almost no resource overhead.
You can have as many pods as you need, so instead of stuffing all your applications into a single pod, you should divide them so that each pod runs only closely related application processes.
Let me illustrate this with a concrete example.

#### 3.2.1 SPLITTING A MULTI-TIER APPLICATION STACK INTO MULTIPLE PODS

### 3.3 Front-end and Back-end: Should They Be in the Same Pod?

Consider a system with a **front-end web server** and a **back-end database**. They shouldn’t run in the same container because containers are designed around running a single process.

Although they _can_ run in separate containers within the same Pod, this is generally **not the best approach**.

All containers in a Pod are always **co-located on the same cluster node**. Since the web server and database can communicate over the network, they **don’t need to run on the same computer**.

Therefore, they should normally be placed in **separate Pods**:

```
Pod 1                         Pod 2
┌──────────────┐              ┌──────────────┐
│ Front-end    │ ── Network ─→│ Database     │
│ Container    │              │ Container    │
└──────────────┘              └──────────────┘
    Node 1                        Node 2
```

This also allows Kubernetes to distribute them across different nodes. For example, in a two-node cluster, the front-end can run on one node and the database on the other, making better use of available **CPU, memory, disk, and network resources**.

**Key rule:**

> Put containers in the same Pod only when they are **tightly coupled and need to run on the same node and share resources**.


#### 3.3.1 SPLITTING INTO MULTIPLE PODS TO ENABLE INDIVIDUAL SCALING

A **Pod** is not only the basic unit of deployment, but also the basic unit of **scaling**. When you scale a Deployment, Kubernetes creates additional **Pods (replicas)**, not individual containers inside a Pod.

Because **front-end and back-end components usually have different scaling requirements**, they should typically run in separate Pods so they can be scaled independently.

If both containers are in the same Pod, scaling it creates additional instances of **both** front-end and back-end, which may be unnecessary or undesirable.

This is especially important for **stateful back-ends such as databases**, which generally cannot be scaled as easily as **stateless front-ends**.

> **Rule:** If a component needs to be scaled independently from another component, it should be deployed in a **separate Pod**.


The following figure illustrates what was just explained.

![IMG-20260914222329777](../../../../../Attachment/IMG-20260914222329777.png)

---

## 4. الـPod هو وحدة الـScheduling

دي نقطة مهمة جدًا.

لما Scheduler يقرر:

> هذا workload سيعمل على Node 2

هو يقرر ذلك على مستوى **Pod**.

مثلاً:

```
Cluster

Node 1
Node 2
Node 3
```

وعندنا:

```
Pod A
Pod B
Pod C
```

Scheduler قد يقرر:

```
Node 1
└── Pod A

Node 2
├── Pod B
└── Pod C

Node 3
```

مش:

```
Container A → Node 1
Container B → Node 2
```

لو Container A وContainer B داخل نفس Pod، **لا يمكن توزيعهم على Nodes مختلفة**.

---

## 5. Containers داخل نفس Pod

مثال:

```
                  Pod
        ┌─────────────────────┐
        │                     │
        │  App Container      │
        │                     │
        │  Sidecar Container  │
        │                     │
        └─────────────────────┘
                  │
                Node
```

الـcontainers داخل الـPod يشتركون في بعض الموارد.

أهمها:

### Network namespace

يعني containers داخل نفس Pod تشترك في:

- نفس IP
- نفس network namespace
- نفس network interface

مثلاً:

```
Pod IP = 10.10.2.15
```

فالـcontainer A والـcontainer B يستخدمان نفس الـPod IP.

---

## 6. طيب إزاي Container A يكلم Container B؟

عن طريق:

```
localhost
```

مثلاً:

```
Container A
   │
   │ localhost:8080
   ▼
Container B
```

لأن الاثنين في نفس network namespace.

مثال مشهور:

```
Pod
├── Application → localhost:8080
└── Proxy       → localhost:15001
```

الاتصال بينهم يتم عبر localhost.

---

## 7. هل هذا معناه إن كل الـPods تستخدم نفس IP؟

لا.

كل Pod عادة يحصل على **Pod IP** خاص به داخل شبكة الـCluster.

مثلاً:

```
Pod A → 10.244.1.10
Pod B → 10.244.1.11
Pod C → 10.244.2.10
```

والـPod IP ليس هو IP الـNode.

```
Node IP
10.0.1.20
       │
       ├── Pod A → 10.244.1.10
       ├── Pod B → 10.244.1.11
       └── Pod C → 10.244.1.12
```

التفاصيل الخاصة بالـCNI والـPod networking هنأخذها في **Kubernetes Networking**.

---

## 8. الـPod والـNode

العلاقة:

```
Cluster
│
├── Node 1
│   ├── Pod A
│   └── Pod B
│
├── Node 2
│   ├── Pod C
│   └── Pod D
│
└── Node 3
    └── Pod E
```

الـPod لا يختار بنفسه الـNode.

الـScheduler هو المسؤول عن placement.


### 8.1 INTRODUCING SIDECAR CONTAINERS

Putting multiple containers in the same Pod is appropriate when the application has a **primary process** plus one or more **complementary processes**. The complementary container is called a **sidecar container**. A Pod can have multiple sidecars.

Examples:

- **HTTPS reverse proxy:** A Node.js application supports HTTP only. A sidecar reverse-proxy container can handle HTTPS, convert it to HTTP, and forward it to the Node.js container—without modifying the application.
- **Web server + content downloader:** The primary container serves files, while a sidecar periodically downloads updated content and stores it in the web server’s webroot. Both containers share the files through a **Volume**.
- Other examples include **log rotators/collectors, data processors, and communication adapters**.

Sidecars consume additional resources, but they can be easier and faster than modifying **legacy applications**, especially when the code is difficult to modify, the build environment is complicated, or the source code is unavailable.

![IMG-20260914222540173](../../../../../Attachment/IMG-20260914222540173.png)

##### الفكرة الأساسية

الـ **Pod** مش بنحط فيه Containers كتير لمجرد إنهم متعلقين بنفس الـApplication.
بنحطهم مع بعض لما يكون عندنا:

```
        Pod
┌──────────────────────┐
│ Primary Container    │
│   Application        │
│          ↕           │
│ Sidecar Container    │
│   Supporting task    │
└──────────────────────┘
```

الـ **Primary** هو اللي بيعمل الـbusiness/application work، والـ**Sidecar** بيضيف capability حواليه بدون ما نعدل الـapplication نفسها.

###### مثال مهم
عندك Node.js application:

```
Internet
   │ HTTPS
   ↓
┌────────────── Pod ──────────────┐
│                                │
│ Reverse Proxy    →    Node.js  │
│   Sidecar              Primary │
│                                │
└────────────────────────────────┘
```
![IMG-20260914223125132](../../../../../Attachment/IMG-20260914223125132.png)
الـNode.js يعرف HTTP فقط.

بدل ما تعدّل الكود عشان تضيف HTTPS:
- الـSidecar يستقبل HTTPS.
- يعمل TLS termination.
- يحوّل الطلب إلى HTTP.
- يرسله للـNode.js.
    
**ليه نفس Pod؟**

لأن الـproxy والـapplication هنا بيشكلوا **وحدة تشغيلية واحدة**، ومحتاجين يكونوا قريبين جدًا من بعض ويتشاركوا نفس الـnetwork namespace.

---

###### مثال الـVolume



```
        Shared Volume
       ┌─────────────┐
       │ webroot     │
       └──────┬──────┘
              │
       ┌──────┴──────┐
       ↓             ↓
   Web Server     Downloader
    Primary        Sidecar
```
![IMG-20260914223223737](../../../../../Attachment/IMG-20260914223223737.png)


الـDownloader يجيب الملفات → يحطها في الـVolume → Web Server يقدمها.

هنا الـSidecar بيعمل **supporting function** للـPrimary.

---

### 8.2 HOW TO DECIDE WHETHER TO SPLIT CONTAINERS INTO MULTIPLE PODS
 
#### الـMental Model المهم

فكر فيها كده:

**Separate Pods = Independent components**

```
Frontend Pod  ← network →  Backend Pod
```

كل واحد ممكن:

- يتعمله scale لوحده
- يتdeploy لوحده
- يفشل لوحده

أما:

**Same Pod = One operational unit**

```
Primary + Sidecar
       ↓
   وحدة واحدة
```

لو الـSidecar والـPrimary **لازم يعيشوا مع بعض ويتعاملوا كوحدة واحدة** → Same Pod.

> **قاعدة عملية:**  
> **Default = Separate Pods.**  
> استخدم Sidecar فقط عندما يكون هناك **tight coupling** وسبب معماري واضح لجعل الـprocesses تعمل على نفس الـPod.



Ask:

1. **Do they have to run on the same host?**
2. **Do I want to manage them as a single unit?**
3. **Do they form a unified whole rather than independent components?**
4. **Do they have to be scaled together?**
5. **Can a single node provide their combined resource requirements?**

If the answer to **all** is **yes**, put them in the same Pod.

> **Rule of thumb:** Put containers in **separate Pods by default**, unless there is a specific reason they must belong to the same Pod.


---

## 9. First Pod YAML
 
Pods and other Kubernetes objects are usually created by creating a JSON or YAML manifest file and posting it to the Kubernetes API

> **NOTE:** The decision whether to use YAML or JSON to define your objects is yours. Most people prefer to use YAML because it’s slightly more human-friendly and allows you to add comments to the object definition.
خلينا نكتب أبسط Pod:

```
apiVersion: v1                 
kind: Pod                      

metadata:
  name: nginx-pod              

spec:
  containers:
    - name: nginx
      image: nginx:latest
```

لاحظ:

```
apiVersion
kind
metadata
spec
```

دي بنية شائعة جدًا في Kubernetes objects.

```bash
apiVersion: v1           #A  
kind: Pod                #B  
metadata:  
	name: kubia               #C  
spec:  
	containers:  
		- name: kubia             #D  
		image: luksa/kubia:1.0    #E  
		ports:  
		- containerPort: 8080     #F
```

`#A` This manifest uses the v1 API version to define the object
`#B` The object specified in this manifest is a pod
`#C` The name of the pod
`#D` The name of the container
`#E` Container image to create the container from
`#F` The port the app is listening on

The manifest in listing here is short only because it does not yet contain all the fields that a pod object gets after it is created through the API. 
For example, you’ll notice that the metadata section contains only a single field and that the `status` section is completely missing. 
Once you create the object from this manifest, this will no longer be the case. But we’ll get to that later.

> [!tip]
> Whenever you want to create a pod manifest from scratch, you can also use the following command to create the file and then edit it to add more fields:
>  `kubectl run kubia --image=luksa/kubia:1.0 --dry-run=client -o yaml > mypod.yaml`.
> The `--dry-run=client `flag tells kubectl to output the definition instead of actually creating the object via the API.



---

## 10. نشر الـPod

After you’ve prepared the manifest file for your pod, you can now create the object by posting the file to the Kubernetes API.

### 10.1 CREATING OBJECTS BY APPLYING THE MANIFEST FILE TO THE CLUSTER
لو الملف اسمه:

```
pod.yaml
```

تعمل:

```
kubectl apply -f pod.yaml
```

ثم:

```
kubectl get pods
```

ممكن تشوف:

```
NAME         READY   STATUS    RESTARTS   AGE
nginx-pod    1/1     Running   0          10s
```


### UPDATING OBJECTS BY MODIFYING THE MANIFEST FILE AND RE-APPLYING IT

- The `kubectl apply` command is used for creating objects as well as for making changes to existing objects. 
- If you later decide to make changes to your pod object, you can simply edit the `pod.yaml` file and run the apply command again. 
- Some of the pod’s fields aren’t mutable, so the update may fail, but you can always delete the pod and then create it again. 
- You’ll learn how to delete pods and other objects at the end of this chapter.

> [!Tip] Retrieving the full manifest of a running pod

The pod object is now part of the cluster configuration. You can now read it back from the API to see the full object manifest with the following command:

```
$ kubectl get pod kubia -o yaml
```

If you run this command, you’ll notice that the manifest has grown considerably compared to the one in the `kubia.yaml` file. 
You’ll see that the `metadata` section is now much bigger, and the object now has a `status` section. 
The `spec` section has also grown by several fields. 
You can use `kubectl` explain to learn more about these new fields, but most of them will be explained in this and the following chapters.

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get pod
NAME                     READY   STATUS    RESTARTS   AGE
# one created by imperative method
nginx-7b8b87776c-dkd6g   1/1     Running   0          12h
# one created by declarative methode
nginx-pod                1/1     Running   0          5s


puppexuser@platform-devs-servers:~/k8s$ kubectl get pod nginx-pod -o yaml
apiVersion: v1
kind: Pod
metadata:
  annotations:
    kubectl.kubernetes.io/last-applied-configuration: |
      {"apiVersion":"v1","kind":"Pod","metadata":{"annotations":{},"name":"nginx-pod","namespace":"default"},"spec":{"containers":[{"image":"nginx:latest","name":"nginx"}]}}
  creationTimestamp: "2026-09-15T06:52:11Z"
  generation: 1
  name: nginx-pod
  namespace: default
  resourceVersion: "54806"
  uid: c0266a86-179a-4e41-8ebf-305c06df961b
spec:
  containers:
  - image: nginx:latest
    imagePullPolicy: Always
    name: nginx
    resources: {}
    terminationMessagePath: /dev/termination-log
    terminationMessagePolicy: File
    volumeMounts:
    - mountPath: /var/run/secrets/kubernetes.io/serviceaccount
      name: kube-api-access-t29kb
      readOnly: true
  dnsPolicy: ClusterFirst
  enableServiceLinks: true
  nodeName: minikube
  preemptionPolicy: PreemptLowerPriority
  priority: 0
  restartPolicy: Always
  schedulerName: default-scheduler
  securityContext: {}
  serviceAccount: default
  serviceAccountName: default
  terminationGracePeriodSeconds: 30
  tolerations:
  - effect: NoExecute
    key: node.kubernetes.io/not-ready
    operator: Exists
    tolerationSeconds: 300
  - effect: NoExecute
    key: node.kubernetes.io/unreachable
    operator: Exists
    tolerationSeconds: 300
  volumes:
  - name: kube-api-access-t29kb
    projected:
      defaultMode: 420
      sources:
      - serviceAccountToken:
          expirationSeconds: 3607
          path: token
      - configMap:
          items:
          - key: ca.crt
            path: ca.crt
          name: kube-root-ca.crt
      - downwardAPI:
          items:
          - fieldRef:
              apiVersion: v1
              fieldPath: metadata.namespace
            path: namespace
status:
  conditions:
  - lastProbeTime: null
    lastTransitionTime: "2026-09-15T06:52:11Z"
    observedGeneration: 1
    status: "True"
    type: PodReadyToStartContainers
  - lastProbeTime: null
    lastTransitionTime: "2026-09-15T06:52:11Z"
    observedGeneration: 1
    status: "True"
    type: Initialized
  - lastProbeTime: null
    lastTransitionTime: "2026-09-15T06:52:16Z"
    observedGeneration: 1
    status: "True"
    type: Ready
  - lastProbeTime: null
    lastTransitionTime: "2026-09-15T06:52:16Z"
    observedGeneration: 1
    status: "True"
    type: ContainersReady
  - lastProbeTime: null
    lastTransitionTime: "2026-09-15T06:52:11Z"
    observedGeneration: 1
    status: "True"
    type: PodScheduled
  containerStatuses:
  - containerID: containerd://2214079a7eea9da63989b92ce64d988a5ce065bfb078b2d81c7c59df8e504b97
    image: docker.io/library/nginx:latest
    imageID: docker.io/library/nginx@sha256:05b8cb60c354a44ab824ea6e7dc69b46d50762cdbe728a347a5b656e6fb3d7c4
    lastState: {}
    name: nginx
    ready: true
    resources: {}
    restartCount: 0
    started: true
    state:
      running:
        startedAt: "2026-09-15T06:52:16Z"
    user:
      linux:
        gid: 0
        supplementalGroups:
        - 0
        uid: 0
    volumeMounts:
    - mountPath: /var/run/secrets/kubernetes.io/serviceaccount
      name: kube-api-access-t29kb
      readOnly: true
      recursiveReadOnly: Disabled
  hostIP: 192.168.49.2
  hostIPs:
  - ip: 192.168.49.2
  observedGeneration: 1
  phase: Running
  podIP: 10.244.0.8
  podIPs:
  - ip: 10.244.0.8
  qosClass: BestEffort
  resources: {}
  startTime: "2026-09-15T06:52:11Z"
  
puppexuser@platform-devs-servers:~/k8s$ cat nginx.yaml 
apiVersion: v1                 
kind: Pod                      

metadata:
  name: nginx-pod              

spec:
  containers:
    - name: nginx
      image: nginx:latest
```

---

## 11. ماذا تعني `1/1`؟
### Checking the newly created pod
#### QUICKLY CHECKING THE STATUS OF A POD

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get pod nginx-pod
NAME        READY   STATUS    RESTARTS   AGE
nginx-pod   1/1     Running   0          4m52s
```

دي مهمة.

```
READY
1/1
```

تعني:

```
Ready containers / Total containers
```

لو عندك Pod فيه containerين:

```
2/2
```

ولو:

```
1/2
```

فمعناه:

> عندي containerين، لكن واحد فقط Ready.

ودي هتبقى مهمة جدًا لما نبدأ troubleshooting.

---

## 12. كيف ترى تفاصيل الـPod؟

You can see that the pod is running, but not much else. To see more, you can try the `kubectl get pod -o wide` or the `kubectl describe` command
استخدم:

```
kubectl describe pod nginx-pod
```

هتلاقي information كثيرة جدًا.

من أهمها:

```
Name
Namespace
Node
IP
Containers
Images
State
Conditions
Events
```
![IMG-20260913161025609](../../../../../Attachment/IMG-20260913161025609.png)
![IMG-20260913161132987](../../../../../Attachment/IMG-20260913161132987.png)

والـ**Events** تحديدًا مهمة جدًا في troubleshooting.

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get pod -o wide
NAME                     READY   STATUS    RESTARTS   AGE   IP           NODE       NOMINATED NODE   READINESS GATES
nginx-7b8b87776c-dkd6g   1/1     Running   0          12h   10.244.0.7   minikube   <none>           <none>
nginx-pod                1/1     Running   0          20m   10.244.0.8   minikube   <none>           <none>
```

#### 12.1 INSPECTING EVENTS TO SEE WHAT HAPPENS BENEATH THE SURFACE


As in the previous chapter where you used the `describe node` command to inspect a Node object, the `describe pod` command should display several events related to the pod at the bottom of the output.

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl describe node
Name:               minikube
Roles:              control-plane
Labels:             beta.kubernetes.io/arch=amd64
                    beta.kubernetes.io/os=linux
                    kubernetes.io/arch=amd64
                    kubernetes.io/hostname=minikube
                    kubernetes.io/os=linux
                    minikube.k8s.io/commit=7a9f6a841470a207de8cf4bafcccee0969d8ba10
                    minikube.k8s.io/name=minikube
                    minikube.k8s.io/primary=true
                    minikube.k8s.io/updated_at=2026_09_14T14_08_43_0700
                    minikube.k8s.io/version=v1.39.0
                    node-role.kubernetes.io/control-plane=
                    node.kubernetes.io/exclude-from-external-load-balancers=
Annotations:        node.alpha.kubernetes.io/ttl: 0
                    volumes.kubernetes.io/controller-managed-attach-detach: true
CreationTimestamp:  Mon, 14 Sep 2026 14:08:39 +0000
Taints:             <none>
Unschedulable:      false
Lease:
  HolderIdentity:  minikube
  AcquireTime:     <unset>
  RenewTime:       Tue, 15 Sep 2026 07:14:21 +0000
Conditions:
  Type             Status  LastHeartbeatTime                 LastTransitionTime                Reason                       Message
  ----             ------  -----------------                 ------------------                ------                       -------
  MemoryPressure   False   Tue, 15 Sep 2026 07:11:13 +0000   Mon, 14 Sep 2026 14:08:37 +0000   KubeletHasSufficientMemory   kubelet has sufficient memory available
  DiskPressure     False   Tue, 15 Sep 2026 07:11:13 +0000   Mon, 14 Sep 2026 14:08:37 +0000   KubeletHasNoDiskPressure     kubelet has no disk pressure
  PIDPressure      False   Tue, 15 Sep 2026 07:11:13 +0000   Mon, 14 Sep 2026 14:08:37 +0000   KubeletHasSufficientPID      kubelet has sufficient PID available
  Ready            True    Tue, 15 Sep 2026 07:11:13 +0000   Mon, 14 Sep 2026 14:09:04 +0000   KubeletReady                 kubelet is posting ready status
Addresses:
  InternalIP:  192.168.49.2
  Hostname:    minikube
Capacity:
  cpu:                8
  ephemeral-storage:  332805349376
  hugepages-2Mi:      0
  memory:             16372020Ki
  pods:               110
Allocatable:
  cpu:                8
  ephemeral-storage:  332805349376
  hugepages-2Mi:      0
  memory:             16372020Ki
  pods:               110
System Info:
  Machine ID:                 b7566eefbea02b7ce85821e86a97158b
  System UUID:                7824ee33-0928-4a95-854a-638e6db213e7
  Boot ID:                    e5612b9f-bc95-447f-ad65-72ddfa9fdb98
  Kernel Version:             5.15.0-185-generic
  OS Image:                   Debian GNU/Linux 12 (bookworm)
  Operating System:           linux
  Architecture:               amd64
  Container Runtime Version:  containerd://2.3.4
  Kubelet Version:            v1.37.0
  Kube-Proxy Version:         
PodCIDR:                      10.244.0.0/24
PodCIDRs:                     10.244.0.0/24
Non-terminated Pods:          (12 in total)
  Namespace                   Name                                          CPU Requests  CPU Limits  Memory Requests  Memory Limits  Age
  ---------                   ----                                          ------------  ----------  ---------------  -------------  ---
  default                     nginx-7b8b87776c-dkd6g                        0 (0%)        0 (0%)      0 (0%)           0 (0%)         12h
  default                     nginx-pod                                     0 (0%)        0 (0%)      0 (0%)           0 (0%)         22m
  kube-system                 coredns-559f6c778d-tdfhk                      100m (1%)     0 (0%)      70Mi (0%)        170Mi (1%)     17h
  kube-system                 etcd-minikube                                 100m (1%)     0 (0%)      100Mi (0%)       0 (0%)         17h
  kube-system                 kindnet-gs4pq                                 100m (1%)     100m (1%)   50Mi (0%)        50Mi (0%)      17h
  kube-system                 kube-apiserver-minikube                       250m (3%)     0 (0%)      0 (0%)           0 (0%)         17h
  kube-system                 kube-controller-manager-minikube              200m (2%)     0 (0%)      0 (0%)           0 (0%)         17h
  kube-system                 kube-proxy-2ncpc                              0 (0%)        0 (0%)      0 (0%)           0 (0%)         17h
  kube-system                 kube-scheduler-minikube                       100m (1%)     0 (0%)      0 (0%)           0 (0%)         17h
  kube-system                 storage-provisioner                           0 (0%)        0 (0%)      0 (0%)           0 (0%)         17h
  kubernetes-dashboard        dashboard-metrics-scraper-69cbd87b98-pbws9    0 (0%)        0 (0%)      0 (0%)           0 (0%)         13h
  kubernetes-dashboard        kubernetes-dashboard-6df74558bd-r25qd         0 (0%)        0 (0%)      0 (0%)           0 (0%)         13h
Allocated resources:
  (Total limits may be over 100 percent, i.e., overcommitted.)
  Resource           Requests    Limits
  --------           --------    ------
  cpu                850m (10%)  100m (1%)
  memory             220Mi (1%)  220Mi (1%)
  ephemeral-storage  0 (0%)      0 (0%)
  hugepages-2Mi      0 (0%)      0 (0%)
Events:              <none>
```


- If you remember, these events aren’t part of the object itself, but are separate objects.
- The following listing shows all **the events** that were logged after creating the **pod**.
- These events are printed in chronological order. The most recent event is at the bottom.
```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get events
LAST SEEN   TYPE     REASON      OBJECT          MESSAGE
24m         Normal   Scheduled   pod/nginx-pod   Successfully assigned default/nginx-pod to minikube
24m         Normal   Pulling     pod/nginx-pod   Pulling image "nginx:latest"
24m         Normal   Pulled      pod/nginx-pod   Successfully pulled image "nginx:latest" in 4.59s (4.59s including waiting). Image size: 66343926 bytes.
24m         Normal   Created     pod/nginx-pod   Container created
24m         Normal   Started     pod/nginx-pod   Container started
```

---

## 13. كيف تشوف Logs؟
### 13 Interacting with the application and the pod
Your container is now running. In this section, you’ll learn: 
- how to communicate with the application, 
- inspect its logs, 
- and execute commands in the container to explore the application’s environment. 

Let’s confirm that the application running in the container responds to your requests.
#### 13.1 Sending requests to the application in the pod
For development, testing and debugging purposes, you may want to communicate directly with a specific pod, rather than using a service that forwards connections to randomly selected pods.

You’ve learned that each pod is assigned its own IP address where it can be accessed by every other pod in the cluster. 
This IP address is typically internal to the cluster. You can’t access it from your local computer, except when Kubernetes is deployed in a specific way – for example, when using kind or Minikube without a VM to create the cluster. 
In general, to access pods, you must use one of the methods described in the following sections. First, let’s determine the pod’s IP address.
#####  13.1.1 GETTING THE POD’S IP ADDRESS
You can get the pod’s IP address by: 
- retrieving the pod’s full YAML and searching for the `podIP` field in the `status` section.
- display the IP with `kubectl describe`
```bash
  # from example before
  hostIP: 192.168.49.2
  hostIPs:
  - ip: 192.168.49.2
  observedGeneration: 1
  phase: Running
  podIP: 10.244.0.8
  podIPs:
  - ip: 10.244.0.8
  qosClass: BestEffort
  resources: {}
  startTime: "2026-09-15T06:52:11Z"
```
-  the easiest way is to use `kubectl get` with the wide output option
```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get pod -o wide
NAME                     READY   STATUS    RESTARTS   AGE   IP           NODE       NOMINATED NODE   READINESS GATES
nginx-7b8b87776c-dkd6g   1/1     Running   0          13h   10.244.0.7   minikube   <none>           <none>
nginx-pod                1/1     Running   0          40m   10.244.0.8   minikube   <none>           <none>
```

Now I need to determine the port number the application is listening on.
##### 13.1.2 GETTING THE PORT THE APPLICATION IS BOUND TO

If you don’t know which port an application listens on, you could inspect its source code or Dockerfile, but you may not have access to either. If someone else created the Pod, the **Pod definition** can tell you which ports the container uses.

You can specify a list of **container ports** in the Pod definition. Although this is optional, it’s recommended to always define them.

> **Important:** Specifying a port is **informational only**. It does **not** control whether clients can connect to that port. If the application listens on a port bound to the Pod’s IP, clients can connect even if the port is omitted or incorrectly specified in the Pod spec.

> [!Tip] Why specify container ports in pod definitions
Defining ports is still useful because:
> - It documents which ports the Pod exposes.
> - You can assign **names** to ports.
> - Named ports are especially useful when exposing Pods through **Services**.

For example, if the Pod manifest specifies port **8080**, you know the application is listening on that port and can communicate with it accordingly.


##### 13.1.3 CONNECTING TO THE POD FROM THE WORKER NODES

The Kubernetes network model states that **every Pod can communicate with every other Pod**, and every **Node can reach any Pod**, regardless of which Node hosts it.

Therefore, you can test a Pod directly by logging into a worker Node and using its **Pod IP + port**:

```
curl 10.244.2.4:8080
```

In Minikube, for example:

```
minikube ssh
```

Normally, you **don’t communicate with Pods this way**; you use a **Service**. However, direct Pod access is very useful for **troubleshooting network problems**.

For the shortest possible communication path, log into the **Node hosting the Pod** and test from there. Since the traffic stays local to that Node, it has the **highest chance of succeeding** and helps determine whether the problem is inside the Pod or somewhere in the cluster network.
##### 13.1.4 CONNECTING FROM A ONE-OFF CLIENT POD

The second way to test connectivity is to create a **temporary Pod** and run `curl` from it. This tests whether **other Pods can actually reach your Pod**, which may fail even when the cluster network itself is working—for example, when **NetworkPolicies** restrict Pod-to-Pod communication.

Example:

```
kubectl run --image=tutum/curl -it --restart=Never --rm client-pod curl 10.244.2.4:8080
```

This creates a temporary Pod containing `curl`, executes the request, then removes the Pod.

- `-it` → attaches your terminal to the container.
- `--restart=Never` → Pod becomes `Completed` after the command finishes.
- `--rm` → deletes the Pod afterward.
- `client-pod` → Pod name.
- `curl 10.244.2.4:8080` → command executed inside the container.


> [!note]  NOTE: 
> You can also modify the command to run the bash shell in the client pod and then run `curl` from the shell.


**Use this method when you specifically want to test Pod-to-Pod connectivity.** If you only want to verify that your application itself is responding, another testing method may be more appropriate.

##### 13.1.6 CONNECTING TO PODS VIA KUBECTL PORT FORWARDING

During development, the easiest way to access a specific Pod is **`kubectl port-forward`**. It creates a local proxy that forwards a port on your computer to a port in the a specific Pod.

![IMG-20260915112531337](../../../../../Attachment/IMG-20260915112531337.png)

```
kubectl port-forward kubia 8080:8080
... Forwarding from 127.0.0.1:8080 -> 8080
... Forwarding from [::1]:8080 -> 8080
```

The proxy now waits for incoming connections. Run the following curl command in another terminal:

```
curl localhost:8080
```

You don't need to know the Pod's IP—only its **name and port**.


###### What happens internally?

The communication path is relatively long:

```
curl
  ↓
Local Proxy
  ↓
API Server
  ↓
Kubelet (Node hosting the Pod)
  ↓
Pod's localhost / loopback
  ↓
Container
```
 it’s also the most complex method in terms of what happens underneath.
![IMG-20260915112608308](../../../../../Attachment/IMG-20260915112608308.png)


Therefore, `port-forward` is **excellent for development and troubleshooting**, but it is not representative of normal Pod-to-Pod networking. Communication passes through several components, so if anything is broken in the communication path, can prevent access even when the Pod itself is reachable through normal networking.

> **Important:** The application must listen on the **Pod's loopback interface** for `kubectl port-forward` to reach it. If it listens only on the Pod's `eth0` interface, port-forward won't work.

`kubectl port-forward` can also be used with **Services** and has additional options.


> [!note] NOTE 
> The `kubectl port-forward` command can also forward connections to services instead of pods and has several other useful features. Run `kubectl port-forward --help` to learn more.

---

#### 13.2 Viewing application logs
Containerized applications usually write logs to **`stdout`** and **`stderr`** instead of log files.

The **container runtime** intercepts this output, stores it in a consistent location (usually `/var/log/containers`), and makes the logs accessible without needing to know where the application itself stores them.

With Docker:

```
docker logs <container-id>
```

With Kubernetes, instead of accessing the Node and using Docker directly, Kubernetes provides:

```
kubectl logs <pod-name>
```

**Key idea:** Application → `stdout/stderr` → Container Runtime → Kubernetes → `kubectl logs`
##### 13.2.1 RETRIEVING A POD’S LOG WITH KUBECTL LOGS

Let us create node-js pod by careating this yaml file named `node-lab.yaml`

```bash
apiVersion: v1
kind: Pod
metadata:
  name: node-lab
  labels:
    app: node-lab
spec:
  containers:
    - name: node
      image: node:22-alpine
      ports:
        - name: http
          containerPort: 3000
      command: ["node"]
      args:
        - "-e"
        - |
          const http = require('http');

          const server = http.createServer((req, res) => {
            console.log(`${new Date().toISOString()} ${req.method} ${req.url}`);

            res.writeHead(200, {'Content-Type': 'text/plain'});
            res.end('Hello from Node.js on Kubernetes!\n');
          });

          server.listen(3000, '0.0.0.0', () => {
            console.log('Node.js server listening on port 3000');
          });

          setInterval(() => {
            console.log(`heartbeat: ${new Date().toISOString()}`);
          }, 10000);
```

Then :
```bash
puppexuser@platform-devs-servers:/tmp$ kubectl port-forward pod/node-lab 8080:3000
Forwarding from 127.0.0.1:8080 -> 3000
Forwarding from [::1]:8080 -> 3000
Handling connection for 8080
```

```bash
puppexuser@platform-devs-servers:~$ curl localhost:8080/
Hello from Node.js on Kubernetes!

puppexuser@platform-devs-servers:~$ curl localhost:8080/hello
Hello from Node.js on Kubernetes!

puppexuser@platform-devs-servers:~$ curl localhost:8080/test
Hello from Node.js on Kubernetes!
```

```bash
puppexuser@platform-devs-servers:~$ kubectl logs node-lab
Node.js server listening on port 3000
heartbeat: 2026-09-15T12:09:29.885Z
heartbeat: 2026-09-15T12:09:39.895Z
2026-09-15T12:21:01.685Z GET /
heartbeat: 2026-09-15T12:21:10.278Z
heartbeat: 2026-09-15T12:21:20.277Z
```



##### 13.2.2 STREAMING LOGS USING KUBECTL LOGS -F

To view continues heartbeat:

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl logs -f node-lab
2026-09-15T12:21:01.685Z GET /
heartbeat: 2026-09-15T12:21:10.278Z
heartbeat: 2026-09-15T12:21:20.277Z
heartbeat: 2026-09-15T12:21:30.287Z
heartbeat: 2026-09-15T12:21:40.294Z
heartbeat: 2026-09-15T12:21:50.294Z
heartbeat: 2026-09-15T12:22:00.302Z
heartbeat: 2026-09-15T12:22:10.311Z
2026-09-15T12:27:29.687Z GET /hello
heartbeat: 2026-09-15T12:27:30.472Z
2026-09-15T12:26:46.526Z GET /test
heartbeat: 2026-09-15T12:26:50.461Z
```

وهنا أنت عمليًا شفت الـflow الكامل:

```
curl
 │
 ▼
localhost:8080
 │
 ▼
kubectl port-forward
 │
 ▼
Pod:3000
 │
 ▼
Node.js
 │
 ├── HTTP Response
 │
 └── stdout
       │
       ▼
  kubectl logs
```

هدف التمرين هو فهم:

> **كيف أستطيع الوصول إلى Pod معين من جهازي أثناء development بدون معرفة أو استخدام Pod IP؟**


##### 13.2.3 DISPLAYING THE TIMESTAMP OF EACH LOGGED LINE


##### 13.2.4 DISPLAYING RECENT LOGS

##### 13.2.5 DISPLAYING THE LAST SEVERAL LINES OF THE LOG

##### 13.2.6 UNDERSTANDING THE AVAILABILITY OF THE POD’S LOGS

##### 13.2.7 WHAT ABOUT APPLICATIONS THAT WRITE THEIR LOGS TO FILES?


```
kubectl logs nginx-pod
```
![IMG-20260913161316346](../../../../../Attachment/IMG-20260913161316346.png)
لو عندك أكثر من container:

```
kubectl logs nginx-pod -c nginx
```

---

## 14. كيف تدخل إلى الـContainer؟

مثل Docker:

```
kubectl exec -it nginx-pod -- /bin/bash
```

أو:

```
kubectl exec -it nginx-pod -- /bin/sh
```

وبالتالي:

```
kubectl
   ↓
API Server
   ↓
kubelet
   ↓
Container Runtime
   ↓
Container
```

مرة أخرى:

**kubectl لا يدخل مباشرة إلى الـcontainer.**

---

## 15. Pod Lifecycle

القاعدة الذهبية قبل أن نبدأ: **الـ Pods كائنات مؤقتة (Ephemeral)**. الـ Pod يُولد، يعيش، ويموت. إذا مات، فإنه لا يُبعث من جديد، بل يقوم الـ Controller بإنشاء Pod جديد كلياً (بـ ID و IP مختلفين) ليحل محله.

إليك شرح مفصل للمراحل الخمس (Phases) التي يمر بها أي Pod، وكيف نقرأها كمهندسين:

الـPod له lifecycle.

بشكل مبسط:

```
Pending
   ↓
Running
   ↓
Succeeded
```

أو:

```
Pending
   ↓
Running
   ↓
Failed
```

وممكن تشوف حالات مثل:

```
Pending
Running
Succeeded
Failed
Unknown
```

![IMG-20260811233604021](../../../../../Attachment/IMG-20260811233604021.png)

![IMG-20260913162435835](../../../../../Attachment/IMG-20260913162435835.png)


---

### 15.1 `Pending` قيد الانتظار

يعني الـPod لم يصل إلى مرحلة التشغيل الطبيعية بعد.

- **ماذا تعني؟** لقد استلم الـ API Server طلبك بإنشاء الـ Pod وتم تسجيله في قاعدة البيانات (etcd)، لكن الـ Pod لم يتم تشغيله بعد.
    
- **نظرة المهندس (Troubleshooting):** إذا علق الـ Pod في هذه المرحلة، فالمشكلة عادة تكون في البنية التحتية أو الإعدادات، وليس في كود التطبيق.
    
    - **السبب الأول:** الـ Scheduler لم يجد Node مناسبة (لا يوجد CPU/RAM كافية، أو هناك قيود Taints/Affinity تمنع نزوله).
        
    - **السبب الثاني:** تم تحديد الـ Node، لكن الـ Kubelet يواجه مشكلة في تحميل صورة الحاوية (مثلاً خطأ في اسم الـ Image أو الصلاحيات، مما يسبب `ImagePullBackOff`).

مثلاً:

```
Pod created
    ↓
Scheduler
    ↓
No suitable node
```

فيظل:

```
Pending
```

وقد يكون السبب:

- insufficient CPU
- insufficient memory
- taint ==التلوث== ==a property applied to a node that allows the node to repel a set of pods==.
- affinity constraints ==قيود التقارب==
- storage issue
- scheduling constraints

---

### 15.2 `Running`

لا تعني بالضرورة أن application شغال بشكل صحيح 100%.

تعني بشكل عام أن الـPod تم وضعه على Node وبدأت عملية تشغيل حاوية واحدة (Container) على الأقل داخل هذا الـ Pod.

وهنا نقطة Senior مهمة:

> **Running ≠ Ready**

ممكن:

```
STATUS = Running
READY = 0/1
```

والـapplication غير جاهز لاستقبال traffic.

هنفهم السبب بالتفصيل مع **Readiness Probes**.

---

### 15.3 `Succeeded`

تظهر كثيرًا في workloads التي تنتهي.
- **ماذا تعني؟** جميع الحاويات داخل الـ Pod أنهت عملها بنجاح (أرجعت Exit Code = 0) ولن يتم إعادة تشغيلها.
    
- **نظرة المهندس:** هذه المرحلة لا تراها عادة في تطبيقات الويب أو واجهات برمجة التطبيقات (APIs) لأنها يفترض أن تعمل باستمرار. نرى هذه الحالة غالباً عند تشغيل مهام مؤقتة مثل **Kubernetes Jobs أو CronJobs** (مثلاً: Pod يقوم بعمل نسخة احتياطية لقاعدة البيانات، ينهي المهمة، ثم يموت بسلام).

مثلاً:

```
Pod
└── Backup Job
```

يشتغل:

```
Backup
   ↓
Complete
   ↓
Succeeded
```

وده مختلف عن application server الذي يفترض أن يظل running.

---

### 15.4 `Failed`


- **ماذا تعني؟** جميع الحاويات توقفت عن العمل، ولكن هناك حاوية واحدة على الأقل توقفت بسبب خطأ (أرجعت Exit Code لا يساوي 0).
    
- **نظرة المهندس (Troubleshooting):** هنا تكمن الكوارث.
    
    - قد يكون التطبيق الخاص بك قد انهار (Crash) بسبب خطأ برمجي (Null Pointer Exception مثلاً).
        
    - أو قد يكون الـ Node نفسه قد قتل الحاوية لاستهلاكها ذاكرة أعلى من المسموح به (ويظهر لك الخطأ الشهير `OOMKilled` - Out Of Memory).
مثلاً:

```
Application
   ↓
Crash
   ↓
Process exits
   ↓
Failed
```

لكن خلي بالك:

في production أنت غالبًا **مش هتنشئ Pods مباشرة**.

ودي نقطة مهمة جدًا.

---

### 15.5 Unknown مرحلة غير معروف

- **ماذا تعني؟** لا يستطيع الـ Control Plane معرفة حالة الـ Pod الحالية.
    
- **نظرة المهندس (Troubleshooting):** المشكلة هنا 100% في الشبكة أو في الـ Node. 
  الـ Kubelet الموجود على الـ Node لا يستطيع إرسال تقرير (Heartbeat) إلى الـ API Server. ربما انقطعت شبكة الخادم، أو الخادم نفسه تعطل تماماً.

---

### 💡 لمسة معمارية (Architect Insight): الحالات الداخلية للحاوية (Container States)

الـ Pod Phase يعطيك الصورة الكبرى، لكن داخل الـ Pod، الحاويات (Containers) لها دورة حياتها الخاصة التي يجب أن تراقبها:

1. **Waiting:** الحاوية تنتظر شيئاً للبدء (مثلاً تحميل الصورة). 
   إذا فشلت الحاوية بشكل متكرر، ستراها هنا في حالة **`CrashLoopBackOff`** 
   (وهي تعني: الحاوية تموت، أحاول تشغيلها، تموت مجدداً، سأنتظر وقتاً أطول قبل المحاولة القادمة).
    
2. **Running:** الحاوية تعمل حالياً.
    
3. **Terminated:** الحاوية توقفت (سواء بنجاح أو بفشل).
    

**كيف نستخدم هذا في الـ CLI؟** عندما تقوم بتنفيذ أمر `kubectl get pods`، العمود الذي يحمل اسم `STATUS` يجمع لك بين الـ Pod Phase والـ Container State ليعطيك أفضل وصف للحالة. فإذا رأيت `CrashLoopBackOff`، فاعلم أن الـ Pod فعلياً في مرحلة الـ `Running` (لأنه تم توزيعه على Node)، لكن الحاوية داخله في حالة `Waiting` لأنها عالقة في دوامة الفشل!

---
## 16. هل أنشئ Pods مباشرة؟

إجابة قصيرة ومباشرة: **لا، تجنب إنشاء الـ Pods بشكل مباشر (Naked Pods) في بيئات الإنتاج (Production) نهائياً.**

بصفتي مهندس معماري (Architect)، دعني أشرح لك لماذا نعتبر إنشاء الـ Pods يدوياً "ممارسة خاطئة" (Anti-Pattern)، وما هو البديل الصحيح الذي يجب أن تستخدمه.

### ⚠️ لماذا لا يجب إنشاء الـ Pods مباشرة؟

إذا قمت بكتابة ملف `yaml` نوعه (Kind: Pod) وقمت بتشغيله، فأنت تفقد كل الميزات السحرية لـ Kubernetes التي تحدثنا عنها سابقاً:

1. **فقدان الإصلاح الذاتي (No Self-Healing):** الـ Pod المباشر غير مرتبط بأي "حلقة مطابقة" (Reconciliation Loop). إذا تعطل الخادم (Node) الذي يعمل عليه هذا الـ Pod، سيموت الـ Pod ولن يتدخل الـ Control Plane لإعادة إنشائه على خادم آخر. تطبيقك سيتوقف تماماً.
    
2. **استحالة التوسع (No Scaling):** لا يمكنك القول لـ Kubernetes: "اجعل هذا الـ Pod يعمل بـ 3 نسخ". الـ Pod كائن مفرد لا يقبل التكاثر.
    
3. **لا يوجد تحديثات آمنة (No Rolling Updates):** إذا أردت تحديث التطبيق للإصدار الجديد، ستحتاج إلى مسح الـ Pod القديم يدوياً وإنشاء واحد جديد، مما يعني توقف خدمتك (Downtime) أثناء التحديث.
    

### 💡 البديل الصحيح: استخدم "المتحكمات" (Controllers)

بدلاً من إنشاء الـ Pod مباشرة، نحن نطلب من الـ **Controllers** أن تقوم بإنشاء وإدارة الـ Pods نيابة عنا. بناءً على نوع تطبيقك، تختار المتحكم المناسب:



#### 1. Deployment (وهو الخيار الافتراضي لـ 90% من التطبيقات)

- **متى تستخدمه؟** لتطبيقات الويب، الـ APIs، وأي تطبيق "عديم الحالة" (Stateless).
    
- **كيف يعمل؟** أنت تخبر الـ Deployment: "أريد 3 نسخ من تطبيق Nginx". الـ Deployment سيقوم بإنشاء متحكم وسيط يسمى (ReplicaSet)، والذي بدوره سيخلق 3 Pods. إذا مات Pod، سيكتشف الـ ReplicaSet ذلك ويخلق بديلاً فوراً. وإذا أردت التحديث، سيتولى الـ Deployment التحديث التدريجي (Rolling Update) دون توقف.

```
Deployment
    ↓
Desired replicas = 3
    ↓
ReplicaSet
    ↓
Pods
```

#### 2. StatefulSet

- **متى تستخدمه؟** لقواعد البيانات (مثل PostgreSQL، MongoDB، أو Kafka)؛ أي تطبيقات "تحتفظ بالحالة" (Stateful).
    
- **كيف يعمل؟** يضمن أن الـ Pods يتم إنشاؤها بالترتيب (pod-0, pod-1)، ويضمن أن مساحة التخزين (Storage) تظل ملتصقة بالـ Pod الخاص بها حتى لو تعطل وانتقل لخادم آخر.
    

#### 3. DaemonSet

- **متى تستخدمه؟** عندما تريد تشغيل نسخة واحدة فقط من الـ Pod على **كل خادم (Node)** في الكلاستر.
    
- **الاستخدام الشائع:** برامج جمع اللوجات (مثل Fluentd أو Promtail) وبرامج المراقبة ومضادات الفيروسات. إذا أضفت خادماً جديداً للكلاستر، سيقوم الـ DaemonSet تلقائياً بإنشاء هذا الـ Pod عليه.
    

#### 4. Job / CronJob

- **متى تستخدمه؟** للمهام المؤقتة التي تبدأ، تنجز عملاً، ثم تنتهي (لا تعمل إلى الأبد).
    
- **الاستخدام الشائع:** أخذ نسخة احتياطية من قاعدة البيانات يومياً الساعة 2 صباحاً، أو تشغيل سكريبت يقوم بترحيل البيانات (Database Migration) مرة واحدة.
    

### هل هناك أي استثناء لإنشاء Pod مباشر؟

**نعم، في حالة واحدة فقط:** أثناء الاختبار السريع أو تشخيص الأخطاء (Troubleshooting) في بيئة التطوير. على سبيل المثال، قد تستخدم أمر مثل: `kubectl run my-test-pod --image=nginx --restart=Never` لإنشاء حاوية سريعة بغرض الدخول إليها (exec) واختبار الاتصال بشبكة داخلية، ثم مسحها فوراً بعد الانتهاء.

---

## 17. Pod IP مهم جدًا

افترض:

```
Pod A
IP = 10.244.1.10

Pod B
IP = 10.244.1.11
```

ممكن Pod A يكلم Pod B مباشرة:

```
10.244.1.10
      │
      ▼
10.244.1.11
```

لكن عندنا مشكلة:

لو Pod B مات واتعمل Pod جديد:

```
Old Pod B
10.244.1.11
    ↓
    DEAD

New Pod B
10.244.1.20
```

الـIP تغير.

فمينفعش application يعتمد على Pod IP مباشرة.

وهنا نحتاج:
**Service**

دعني آخذك في جولة سريعة ومهمة جداً داخل عقل "الشبكات" (Networking) في Kubernetes، وتحديداً ما يخص الـ **Pod IP**.

نموذج الشبكات في Kubernetes يعتمد على قاعدة ذهبية تسمى: **"IP-per-Pod" (عنوان IP لكل Pod)**. إليك التفاصيل المعمارية التي يجب أن تعرفها:

### 1. مبدأ "IP مستقل لكل Pod" (IP-per-Pod Model)

في عالم Docker التقليدي، كانت الحاويات (Containers) تأخذ عناوين IP داخلية مخفية، وتضطر لعمل (Port Forwarding / NAT) على خادمك (Host) لكي تتواصل مع العالم الخارجي. هذا كان يسبب تعقيداً شديداً إذا كان لديك مئات الخوادم.

**حل Kubernetes كان جذرياً:** تصميم شبكات Kubernetes يعتمد على مبدأ "Flat Network". كل Pod يتم إنشاؤه يحصل على عنوان IP خاص به وفريد على مستوى الـ Cluster بأكمله.

- **ماذا يعني هذا؟** يعني أن أي Pod يمكنه التحدث مع أي Pod آخر في الـ Cluster مباشرة باستخدام الـ Pod IP الخاص به، دون الحاجة لأي تعقيدات (بدون NAT)، حتى لو كان كل منهما يعمل على خادم (Node) مختلف.
    

### 2. ماذا يحدث للحاويات داخل نفس الـ Pod؟ (مشاركة الشبكة)

هذه نقطة معمارية دقيقة: الـ IP لا يتم إعطاؤه للحاوية (Container)، بل يتم إعطاؤه للـ Pod. بما أن الـ Pod قد يحتوي على أكثر من حاوية، فإن جميع الحاويات داخل نفس الـ Pod تتشارك في نفس مساحة الشبكة (Network Namespace) ونفس الـ IP.

- **كيف تتواصل حاويتان داخل نفس الـ Pod؟** ببساطة عن طريق `localhost`.
    
- _(ملاحظة: لهذا السبب لا يمكنك تشغيل حاويتين داخل نفس الـ Pod تستخدمان نفس البورت مثل 80، سيحدث تصادم Port Conflict)._
    

### 3. الحقيقة المعمارية القاسية: الـ Pod IP مؤقت (Ephemeral)

كما ذكرنا في دورة حياة الـ Pod، هو كائن مؤقت يولد ويموت.**القاعدة الذهبية:** عندما يموت الـ Pod، يموت معه الـ IP الخاص به إلى الأبد. عندما يقوم الـ Controller (مثل Deployment) بإنشاء Pod جديد بديل، فإنه يحصل على **Pod IP جديد كلياً**.

### 4. الحل المعماري: لا تعتمد أبداً على الـ Pod IP!

لنفترض أن لديك تطبيق Frontend يريد التحدث مع قاعدة بيانات Backend. إذا قمت بكتابة الـ Pod IP الخاص بالـ Backend بشكل ثابت (Hardcoded) في كود الـ Frontend، سيعمل التطبيق.. لمدة 5 دقائق! بمجرد أن يتعطل الـ Backend Pod ويُعاد إنشاؤه بـ IP جديد، سينهار الاتصال.

**كيف نحل هذا؟ (استخدام الـ Services):** كصناع بنية تحتية، نحن نتجاهل الـ Pod IPs تماماً في اتصالات التطبيقات، ونضع أمام الـ Pods كائناً آخر يسمى **Service**.

- الـ Service توفر عنوان IP ثابت (Static ClusterIP) واسم نطاق (DNS Name) لا يتغيران أبداً.
    
- الـ Service تراقب باستمرار الـ Pods التي تولد وتموت، وتُحدث قائمة الـ Pod IPs خلف الكواليس.
    
- الـ Frontend يتحدث دائماً مع الـ Service، والـ Service تلعب دور موزع الأحمال (Load Balancer) وتوجه الطلب للـ Pod IP الصحيح والحيّ.
    

### 5. نظرة تحت الغطاء: من الذي يوزع هذه العناوين؟

نظام Kubernetes نفسه لا يوزع عناوين الـ IP! بل يترك هذه المهمة لمكون إضافي (Plugin) يجب عليك تثبيته عند بناء الـ Cluster، ويُعرف باسم **CNI (Container Network Interface)**.

- أمثلة شهيرة للـ CNI: **Calico, Flannel, Cilium, WeaveNet**.
    
- عندما يطلب الـ Kubelet تشغيل Pod جديد، فإنه ينادي الـ CNI ويقول له: "أعطني IP من فضلك". الـ CNI هو من يدير شبكة الـ IPs ويضمن عدم إعطاء نفس الـ IP لـ Pods مختلفة، وهو الذي يرسم مسارات الشبكة بين الخوادم.

---

## 18. Multi-container Pod — متى أستخدمه؟

قاعدة عملية:

> Containers inside the same Pod should be tightly coupled and have a shared lifecycle.

مثال:

```
Pod
├── Application
└── Sidecar
```

الـSidecar ممكن يكون:

- logging agent
- proxy
- security agent
- configuration helper

لكن لا تعمل:

```
Pod
├── Frontend
├── Backend
├── PostgreSQL
├── Redis
└── Nginx
```

لمجرد أنك تستطيع.

ده غالبًا تصميم سيئ.

الأفضل:

```
Pod → Frontend
Pod → Backend
Pod → PostgreSQL
Pod → Redis
```

ثم Services للتواصل بينهم، حسب architecture.


في البنية التحتية لـ Kubernetes، القاعدة الافتراضية هي **One Container Per Pod** (حاوية واحدة لكل Pod). ولكن في كثير من الحالات المعمارية المتقدمة، نلجأ إلى تشغيل أكثر من حاوية داخل نفس الـ Pod، وهو ما يُعرف بـ **Multi-container Pod**.

### 1. ما هو الـ Multi-container Pod؟

هو Pod يحتوي على **حاويتين أو أكثر** تعمل معاً كـ "وحدة واحدة لا تتجزأ". هذه الحاويات تكون مترابطة جداً وتتشارك في الموارد التالية:

- **مساحة الشبكة (Shared Network Namespace):** تتشارك جميع الحاويات داخل الـ Pod نفس عنوان الـ IP والـ Ports. وبالتالي، يمكن للحاويات التواصل بينها مباشرة عبر `localhost` بكتلة تداخل شبكي شبه معدومة.
    
- **وحدات التخزين (Shared Volumes):** يمكن ربط مساحة تخزين (Volume) واحدة بالـ Pod، بحيث تستطيع حاوية كتابة بيانات عليها وتستطيع حاوية أخرى قراءتها فوراً.
    
- **التزامن والجدولة (Co-scheduling):** يضمن الـ Scheduler دائماً نزول جميع حاويات الـ Pod على **نفس الخادم (Node)**، وتتشارك نفس دورة الحياة (تولد وتُقتل معاً).
    

الأنماط المعمارية للـ Multi-container Pod. المصدر: Matthew Palmer

### 2. متى أستخدمه؟ (الأنماط المعمارية الشهيرة)

نلجأ للـ Multi-container Pod عندما يكون لدينا **تطبيق رئيسي** وحاوية مكملة أو خادمة له (Helper Container)، وذلك عبر أربعة أنماط معمارية أساسية كما يظهر في الرسم:

#### أ. نمط الـ Sidecar Pattern (الأكثر استخداماً)

- **الفكرة:** حاوية ثانوية تعمل بجانب الحاوية الرئيسية لتعزيز وظائفها دون تعديل كود التطبيق الأصلي.
    
- **أمثلة عملية:**
    
    - **تجميع السجلات (Log Collection):** التطبيق الرئيسي يكتب الـ Logs في مجلد محلي، وحاوية الـ Sidecar (مثل `Fluentd` أو `Promtail`) تقرأ الملف وترسله لمكان مركزي مثل Elasticsearch.
        
    - **إدارة الأسرار (Secret Management):** حاوية Sidecar مثل `Vault Agent` تجلب مفاتيح التشفير وتجددها دورياً وتضعها في مجلد مشترك ليقرأها التطبيق الرئيسي.
        
    - **شبكة الخدمات (Service Mesh):** استخدام `Envoy Proxy` بجانب تطبيقك لإدارة التشفير (mTLS) وحركة المرور (Traffic Routing).
        

#### ب. نمط الـ Ambassador Pattern

- **الفكرة:** حاوية تعمل كـ Proxy أو "سفير" يمثل التطبيق الرئيسي عند الاتصال بالعالم الخارجي.
    
- **مثال عملي:** تطبيقك يحتاج للاتصال بقاعدة بيانات Redis. بدلاً من أن يعرف التطبيق تفاصيل الـ Clustering الخارجي للـ Redis، يتصل بـ Proxy محلي على `localhost` داخل الـ Pod، والـ Ambassador يتولى توجيه الاتصال للبيئة الصحيحة (Dev أو Prod أو Replica).
    

#### ج. نمط الـ Adapter Pattern

- **الفكرة:** حاوية تقوم بتحويل مخرجات التطبيق الرئيسي لتنسيق قياسي (Standard Format) يفهمه باقي الكلاستر.
    
- **مثال عملي:** تطبيق قديم يخرج بيانات الأداء (Metrics) بتنسيق خاص، تقوم حاوية الـ Adapter بتحويلها إلى تنسيق يفهمه أداة المراقبة مثل Prometheus.
    

#### د. حاويات التهيئة (Init Containers)

- **الفكرة:** حاويات تعمل بالتتابع **قبل** أن تبدأ الحاوية الرئيسية في العمل.
    
- **مثال عملي:** حاوية سريعة تختبر هل قاعدة البيانات أصبحت جاهزة للاتصال أم لا؟ بمجرد أن تتأكد، تنتهي الحاوية وتسمح للحاوية الرئيسية بالبدء.
    

### ⚠️ متى نبتعد تماماً عن الـ Multi-container Pod؟ (Anti-Pattern)

الخطأ الشائع الذي يقع فيه الكثيرون هو **وضع تطبيقات مستقلة معاً في نفس الـ Pod** (مثل وضع تطبيق `Node.js` وقاعدة بيانات `PostgreSQL` في Pod واحد).

**لماذا يعتبر هذا خياراً سيئاً؟**

1. **فقدان التوسع المستقل (No Independent Scaling):** إذا زاد الضغط على التطبيق فقط، ستضطر لتكثير الـ Pod بالكامل بما فيه قاعدة البيانات، مما يستهلك موارد الخادم بلا داعٍ.
    
2. **صعوبة التحديثات (Coupled Upgrades):** لا يمكنك تحديث أو إعادة تشغيل التطبيق دون التأثير على قاعدة البيانات.
    
3. **تضارب الموارد (Resource Contention):** قد تستهلك قاعدة البيانات الـ CPU والـ RAM بالكامل، فتتسبب في قتل التطبيق (`OOMKilled`).
    

**الخلاصة المعمارية:** استخدم الـ Multi-container Pod فقط عندما تكون الحاويتان **مترابطتان وثيقاً** (Tightly Coupled) ولا توجد قيمة من تشغيل كل منهما بشكل منفصل على خوادم مختلفة.

---

## 19. Pod vs Container

دي من أشهر أسئلة المقابلات.
هذا السؤال يلمس اللبنة الأساسية لـ Kubernetes. الفارق بين **Pod** و **Container** هو الفارق بين "مكون البرنامج" و"وحدة الإدارة البنيوية".

### المقارنة المباشرة

|وجه المقارنة|Container (الحاوية)|Pod (البود)|
|---|---|---|
|**المفهوم**|بيئة تشغيل معزولة تحتوي على كود التطبيق والـ Dependencies.|غلاف حاضن (Wrapper) يُغلف حاوية واحدة أو أكثر كـ"وحدة واحدة".|
|**مستوى المستوى (Level)**|مستوى الـ Runtime (مثل Docker أو containerd).|أصغر وحدة بناء قابلة للجدولة والإدارة في Kubernetes.|
|**عنوان الشبكة (IP)**|الحاوية لا تملك IP منفصل في الكلاستر بمفردها.|الـ Pod بالكامل يحصل على **Pod IP** فريد على مستوى الـ Cluster.|
|**التواصل**|الحاويات المعزولة تحتاج Network Bridges أو NAT لتتحدث.|الحاويات داخل نفس الـ Pod تتحدث مباشرة عبر `localhost`.|
|**مشاركة البيانات**|مساحة تخزين معزولة لكل حاوية.|يمكن مشاركة الـ Volumes بين جميع الحاويات داخل نفس الـ Pod.|
|**الجدولة (Scheduling)**|يتم تشغيلها مباشرة على الـ Host OS.|يُجدوله الـ Kube-Scheduler لينزل ككتلة واحدة على Node معين.|

### تشبيه معماري بسيط (Analogy)

- **الـ Container:** يشبه **الشخص** (أو العملية Process).
    
- **الـ Pod:** يشبه **المنازل/الشقّة** (أو الخادم الوهمي Virtual Machine).
    

الشخص (Container) يعيش داخل الشقة (Pod). الشقة توفر العنوان البريدي (Pod IP) والحمام والمطبخ المشترك (Volumes). قد يعيش في الشقة شخص واحد (Single-container Pod) وهو الوضع الشائع بنسبة 90%، أو قد يعيش فيها شخصان يعملان معاً كفريق متكامل (Multi-container Pod / Sidecar).

### لماذا ابتكر Kubernetes مفهوم الـ Pod ولم يتعامل مع Docker Containers مباشرة؟

1. **الجدولة الذرية (Atomic Scheduling):** إذا كان لديك تطبيق وحاوية خادمة له (مثل Sidecar للـ Logs)، كيف تضمن ألا يضع Kubernetes التطبيق على الخادم A والحاوية الخادمة على الخادم B؟ الـ Pod يضمن جدولة جميع الحاويات داخله على **نفس الخادم (Node)** وفي نفس اللحظة.
    
2. **تسهيل مشاركة الشبكة والتخزين (Shared Resources):** بدلاً من إعداد اتصالات معقدة بين الحاويات، يقوم الـ Pod بإنشاء بيئة شبكية موحدة (Network Namespace) ومساحة تخزين مشتركة تجعل الحاويات داخله تتصرف وكأنها برامج تعمل على نفس الـ Localhost.
    
3. **فصل Kubernetes عن تقنية الحاويات (Decoupling):** Kubernetes لا يهتم بكيفية تشغيل الحاوية أو التقنية المستخدمة لتغليفها (Docker, containerd, CRI-O, Podman). بالنسبة لـ Kubernetes، المعيار الأساسي للتعامل والسيطرة هو الـ Pod.
    

### الخلاصة المعمارية

- أنت **تبني وتغلف** تطبيقك كـ **Container Image** (باستخدام Dockerfile).
    
- لكن **Kubernetes ينشر ويدير ويراقب** هذه الحاويات عن طريق غلاف الـ **Pod**

|Container|Pod|
|---|---|
|Application process/runtime unit|Kubernetes deployment/scheduling unit|
|له filesystem/network namespace الخاص به عادةً|يوفر environment مشترك للـcontainers داخله|
|Docker/containerd يشغله|Kubernetes يديره|
|ممكن يعيش منفردًا|يحتوي container واحد أو أكثر|
|له lifecycle خاص بالruntime|له lifecycle على مستوى Kubernetes|

والأهم:

> **A Pod is not a replacement for a container; it is a higher-level abstraction that groups one or more containers that need to run together.**

---

## 20. Senior Scenario

لو سألك:

> **Why does Kubernetes use Pods instead of scheduling containers directly?**

هذا السؤال كلاسيكي ومحوري في مقابلات المستويات المتقدمة (**Senior/Architect**). الإجابة المثالية لا تقتصر على القول بأن "الـ Pod غلاف للحاوية"، بل توضح كيف يحل الـ Pod مشاكل معقدة في هندسة الأنظمة الموزعة (Distributed Systems Architecture).

إليك إجابة هادفة ومركزة يمكنك تقديمها في المقابلة:

### الإجابة النموذجية:

Kubernetes لا يتعامل مع الحاويات (Containers) مباشرة بل يستخدم **الـ Pod كأصغر وحدة بناء (Primitive Object)** لثلاثة أسباب معمارية رئيسية:

#### 1. الجدولة الذرية والترابط الوثيق (Atomic Co-scheduling)

في الأنظمة الموزعة، هناك حالات معمارية (مثل نمط **Sidecar Pattern**) تتطلب تشغيل أكثر من حاوية معاً بشكل مترابط جداً (مثل: حاوية التطبيق الرئيسي + حاوية جمع اللوجات أو Envoy Proxy).

- **بدون الـ Pod:** لو كان المجدول (Scheduler) يتعامل مع الحاويات فردياً، قد يقوم بجدولة حاوية التطبيق على **Node A** وحاوية الـ Logging على **Node B**، مما يكسر منطق عمل التطبيق.
    
- **وجود الـ Pod:** يضمن جدولة المجموعة بالكامل كـ "وحدة واحدة" (Atomically) على **نفس الخادم (Node)** في نفس اللحظة، أو عدم جدولتها إطلاقاً.
    

#### 2. توفير بيئة استضافة منطقية مشتركة (Logical Host / Shared Resources)

الـ Pod يعمل كـ **Virtual Host** مصغر للحاويات الموجودة داخله، حيث يوفر لها:

- **مساحة شبكة موحدة (Shared Network Namespace):** جميع الحاويات داخل الـ Pod تتشارك نفس عنوان الـ IP والـ Ports، وتتواصل مع بعضها بسرعة فائقة عبر `localhost`.
    
- **مساحة تخزين مشتركة (Shared Volumes):** تستطيع أي حاوية داخل الـ Pod القراءة والكتابة على نفس ملفات التخزين المشتركة بسهولة.
    

#### 3. تجريد طبقة تشغيل الحاويات (Decoupling from Container Runtimes)

تصميم Kubernetes يهدف إلى فصل مستوى الإدارة (Orchestration) عن تقنية التشغيل الميدانية (Container Runtime):

- التعامل مع الـ Pod كـ Abstraction Layer يجعل Kubernetes غير مرتبط بـ Docker تحديداً.
    
- الـ Control Plane يتبادل الأوامر والتعليلمات مع الـ Pods، ويترك تفاصيل تشغيل الحاويات الفعلية لـ **CRI (Container Runtime Interface)** سواء كان `containerd` أو `CRI-O` أو غيرهما.
    

#### 4. إدارة دورة الحياة على مستوى الخدمة (Unified Lifecycle Management)

متحكمات Kubernetes (مثل Deployments أو ReplicaSets) تحتاج للتعامل مع "نسخة الخدمة" (Application Instance) ككيان واحد من حيث التوسع (Scaling)، التحديث التدريجي (Rolling Updates)، واختبارات الجاهزية (Health Probes)، بدلاً من تتبع كل عملية (Process/Container) بشكل منفصل.

### 💡 ملخص سريع يمكنك ختم إجابتك به:

> "اختصاراً: الـ Container يمثل **العملية (Process)**، بينما الـ Pod يمثل **الخادم (Host)** الذي تعمل عليه هذه العملية. كوبرنيتيس يحتاج لمفهوم الخادم ليتمكن من إدارة الشبكات والتخزين والجدولة بفعالية في الأنظمة الموزعة."
---

## 21. Scenario أهم

السؤال:

> **Can two containers in different Pods communicate using localhost?**

الإجابة:

**No.**

لأن:

```
Pod A
localhost
   ≠
Pod B
localhost
```

لكن:

```
Pod A
   ↓
Pod B IP
```

أو عادة عبر:

```
Pod A
   ↓
Service
   ↓
Pod B
```

---

## 22. Scenario آخر

> **Can two containers inside the same Pod communicate using localhost?**

**Yes.**

لأنهم يشتركون في network namespace.

لكن لازم كل application يستخدم **port مختلف**.

مثلاً:

```
Pod
├── App      → localhost:8080
└── Sidecar  → localhost:15001
```

مش:

```
App      → localhost:8080
Sidecar  → localhost:8080
```

إلا لو عندك design خاص جدًا، لأنهم في نفس network namespace وبالتالي port conflict.

---

## 23. أهم صورة في L2

عايزك تشوف Kubernetes بالشكل ده:

```
                    Kubernetes Cluster
                           │
                    ┌──────┴──────┐
                    │             │
                  Node 1        Node 2
                    │             │
                ┌───┴───┐     ┌───┴───┐
                │       │     │       │
              Pod A   Pod B  Pod C   Pod D
                │             │
          ┌─────┴─────┐       │
          │           │       │
       Container   Container Container
          A1           A2        C1
```

الـPod هو:

**الوحدة التي Kubernetes يـschedule ويـmanage كوحدة واحدة.**

---

## 24. لكن في Production لا تفكر هكذا

مش:

```
"I have a Pod, let me keep it alive."
```

بل:

```
"I have a workload with a desired state."
```

ثم:

```
Deployment
    ↓
ReplicaSet
    ↓
Pods
    ↓
Containers
```

وده يقودنا مباشرة للدرس القادم.

---

## L2 — Interview Checkpoint

قبل ما ننتقل لـL3، لازم تكون قادر تجاوب بدون حفظ:

1. **What is a Pod?**
2. Why is a Pod the smallest scheduling unit?
3. Can a Pod contain multiple containers?
4. Why would you put multiple containers in one Pod?
5. Do containers in the same Pod have separate IP addresses?
6. Can containers in the same Pod communicate through `localhost`?
7. What happens to a Pod's IP when the Pod is recreated?
8. What's the difference between `Running` and `Ready`?
9. Why shouldn't we normally create Pods directly in production?
10. What's the relationship between **Pod → Node → Cluster**؟

وأهم سؤالين Senior:

> **Why did Kubernetes introduce the Pod abstraction instead of scheduling containers directly?**

و:

> **Why should an application normally not depend directly on Pod IPs?**

بعد دول، ننتقل إلى **L3: Deployment + ReplicaSet + Desired State**، وهناك هنشوف لأول مرة إزاي Kubernetes يحول فكرة الـreconciliation اللي اتكلمنا عنها في L1 إلى **self-healing وscaling وrolling updates**.