

```bash
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day13-Static Pods, Manual Scheduling, Labels, and Selectors  on   main !39 ?1 ────────────────────────── 1 ✘  at kind-cka-cluster2 󱃾  at 08:32:34 AM  ▓▒░─╮
╰─ k taint node cka-cluster2-worker gpu=true:NoSchedule                                                                                                                                                    ─╯
node/cka-cluster2-worker tainted
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day13-Static Pods, Manual Scheduling, Labels, and Selectors  on   main !39 ?1 ──────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 08:32:42 AM  ▓▒░─╮
╰─ k taint node cka-cluster2-worker2 gpu=true:NoSchedule                                                                                                                                                   ─╯
node/cka-cluster2-worker2 tainted
```

```bash
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day13-Static Pods, Manual Scheduling, Labels, and Selectors  on   main !39 ?1 ──────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 08:32:54 AM  ▓▒░─╮
╰─ k describe nodes cka-cluster2-worker | grep -i taint                                                                                                                                                    ─╯
Taints:             gpu=true:NoSchedule
```

```bash
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day13-Static Pods, Manual Scheduling, Labels, and Selectors  on   main !39 ?1 ──────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 08:33:47 AM  ▓▒░─╮
╰─ k run nginx --image=nginx                                                                                                                                                                               ─╯
pod/nginx created
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day13-Static Pods, Manual Scheduling, Labels, and Selectors  on   main !39 ?1 ──────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 08:34:20 AM  ▓▒░─╮
╰─ k get pods                                                                                                                                                                                              ─╯
NAME    READY   STATUS    RESTARTS   AGE
nginx   0/1     Pending   0          4s


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day13-Static Pods, Manual Scheduling, Labels, and Selectors  on   main !39 ?1 ──────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 08:34:24 AM  ▓▒░─╮
╰─ k describe pod nginx  

Events:
  Type     Reason            Age   From               Message
  ----     ------            ----  ----               -------
  Warning  FailedScheduling  33s   default-scheduler  0/3 nodes are available: 3 node(s) had untolerated taint(s). no new claims to deallocate, preemption: 0/3 nodes are available: 3 Preemption is not helpful for scheduling.



╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day13-Static Pods, Manual Scheduling, Labels, and Selectors  on   main !39 ?1 ──────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 08:36:02 AM  ▓▒░─╮
╰─ k run redis --image=redis --dry-run=client                                                                                                                                                              ─╯
pod/redis created (dry run)

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir/from youtube/Day14-Taints and Tolerations  on   main !39 ?1 ─────────────────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 08:36:21 AM  ▓▒░─╮
╰─ k run redis --image=redis --dry-run=client -o yaml > redis.yaml 

```

For untain:
```bash
k taint  node cka-cluster2-worker2 gpu=true:NoSchedule-
```

```bash
╰─ k get nodes --show-labels                                                                                                                                                ─╯
NAME                         STATUS   ROLES           AGE   VERSION   LABELS
cka-cluster2-control-plane   Ready    control-plane   64m   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-control-plane,kubernetes.io/os=linux,node-role.kubernetes.io/control-plane=,node.kubernetes.io/exclude-from-external-load-balancers=
cka-cluster2-worker          Ready    <none>          64m   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker,kubernetes.io/os=linux
cka-cluster2-worker2         Ready    <none>          64m   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker2,kubernetes.io/os=linux

```

Fo Lables and Selectors
```bash
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir/from youtube/Day14-Taints and Tolerations  on   main !39 ?1 ─────────────────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 09:07:01 AM  ▓▒░─╮
╰─ k apply -f nginx_new.yaml                                                                                                                                                                               ─╯
pod/nginx-new created
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir/from youtube/Day14-Taints and Tolerations  on   main !39 ?1 ─────────────────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 09:07:37 AM  ▓▒░─╮
╰─ k get pods                                                                                                                                                                                              ─╯
NAME        READY   STATUS    RESTARTS   AGE
nginx-new   0/1     Pending   0          2s
redis       1/1     Running   0          20m

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir/from youtube/Day14-Taints and Tolerations  on   main !39 ?1 ─────────────────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 09:07:39 AM  ▓▒░─╮
╰─ k describe pod nginx-new   
Events:
  Type     Reason            Age   From               Message
  ----     ------            ----  ----               -------
  Warning  FailedScheduling  25s   default-scheduler  0/3 nodes are available: 3 node(s) had untolerated taint(s). no new claims to deallocate, preemption: 0/3 nodes are available: 3 Preemption is not helpful for scheduling.

# adding lable to node
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir/from youtube/Day14-Taints and Tolerations  on   main !39 ?1 ─────────────────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 09:10:29 AM  ▓▒░─╮
╰─ k label nodes cka-cluster2-worker gpu=false                                                                                                                                                             ─╯
node/cka-cluster2-worker labeled

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir/from youtube/Day14-Taints and Tolerations  on   main !39 ?1 ─────────────────────────────────────── ✔  at kind-cka-cluster2 󱃾  at 09:11:55 AM  ▓▒░─╮
╰─ k get nodes cka-cluster2-worker --show-labels                                                                                                                                                           ─╯
NAME                  STATUS   ROLES    AGE   VERSION   LABELS
cka-cluster2-worker   Ready    <none>   72m   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,gpu=false,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker,kubernetes.io/os=linux
```


## Explaination:

الفرق الجوهري إنك استخدمت أداتين ليهم وظيفتين مختلفتين تمامًا في Kubernetes:

- `nodeSelector`: بيحدد الـ Pod تروح لأي Node.
    
- `tolerations`: بتسمح للـ Pod إنها تتواجد على Node عليها Taint معين.
    

خلينا نطبّق ده على المثالين بتوعك.

### 1. الـ nginx-new: استخدمت nodeSelector

```
nodeSelector:
  gpu: "false"
```

معناها:

> أنا عايز الـ Pod دي تشتغل فقط على Node عليها Label اسمها `gpu` وقيمتها `false`.

مثلًا، عندك:

|Node|Label|
|---|---|
|worker-1|`gpu=false`|
|worker-2|`gpu=true`|
|worker-3|`gpu=true`|

الـ `nginx-new` ممكن تتجدول فقط على `worker-1`.

لكن خد بالك: لو `worker-1` عليها Taint والـ Pod معندهاش Toleration مناسبة، مش هتقدر تتجدول عليها.

### 2. الـ redis: استخدمت tolerations

```
tolerations:
  - key: "gpu"
    operator: "Equal"
    value: "true"
    effect: "NoSchedule"
```

معناها:

> أنا أسمح للـ Pod دي إنها تشتغل على Node عليها Taint بالشكل ده: `gpu=true:NoSchedule`.

مثلًا، عندك:

```
kubectl taint nodes worker-2 gpu=true:NoSchedule
kubectl taint nodes worker-3 gpu=true:NoSchedule
```

الـ Redis عندها Toleration مطابقة، وبالتالي مسموح لها تتجدول على الـ Nodes دي.

لكن ده لا يعني إنها لازم تروح عليها!

ممكن تتجدول على Node تانية مناسبة، حتى لو مفيهاش Taint أصلًا.

### 3. المقارنة العملية

nginx-new — nodeSelector

اختيار مكان التشغيل

تطلب Node تحمل Label محددة.

worker-1

gpu=false

redis — tolerations

السماح بتجاوز Taint

تسمح بالتشغيل على Node عليها Taint مطابق.

worker-2

gpu=true:NoSchedule

### 4. هل ممكن أستخدم الاثنين مع بعض؟

نعم، وده شائع جدًا.

مثلًا، عايز Redis تشتغل فقط على Nodes المخصصة للـ GPU، وفي نفس الوقت تسمح لها بتجاوز الـ Taint الموجود عليها:

```
apiVersion: v1
kind: Pod
metadata:
  name: redis
spec:
  nodeSelector:
    gpu: "true"

  tolerations:
    - key: gpu
      operator: Equal
      value: "true"
      effect: NoSchedule

  containers:
    - name: redis
      image: redis
```

هنا عندك شرطين:

1. الـ Node لازم يكون عليها `gpu=true`.
    
2. الـ Pod لازم يكون عندها Toleration تسمح لها بتجاوز `gpu=true:NoSchedule`.
    

وبالتالي لا يكفي تحقق شرط واحد فقط.

### 5. اختبر فهمك

عندك 3 Nodes:

|Node|Label|Taint|
|---|---|---|
|A|`gpu=true`|`gpu=true:NoSchedule`|
|B|`gpu=false`|لا يوجد|
|C|`gpu=true`|لا يوجد|

وعندك Pod تحتوي على:

```
nodeSelector:
  gpu: "true"
tolerations:
  - key: gpu
    operator: Equal
    value: "true"
    effect: NoSchedule
```

على أي Nodes يمكن جدولة الـ Pod؟

- Node A فقط
- Node A وNode C
- Node A وNode B وNode C
- Node C فقط

إجابة صحيحة

الـ Pod ممكن تشتغل على A لأن عندها Toleration، وعلى C لأنها مطابقة للـ Label ولا يوجد عليها Taint

> احفظ القاعدة دي لأنها أساسية في CKA:

`nodeSelector` = Where can I go?
`Toleration` = Which taints can I tolerate?
`nodeAffinity` = More advanced rules for choosing where I should go.

