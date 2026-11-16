
```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir  on   main !39 ?1 ──────── 1 ✘  at kind-cka-cluster2 󱃾  at 05:08:17 PM  ▓▒░─╮
╰─ k get nodes --show-labels                             ─╯
NAME                         STATUS   ROLES           AGE   VERSION   LABELS
cka-cluster2-control-plane   Ready    control-plane   28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-control-plane,kubernetes.io/os=linux,node-role.kubernetes.io/control-plane=,node.kubernetes.io/exclude-from-external-load-balancers=
cka-cluster2-worker          Ready    <none>          28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,gpu=false,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker,kubernetes.io/os=linux
cka-cluster2-worker2         Ready    <none>          28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker2,kubernetes.io/os=linux
```

```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir  on   main !39 ?1 ────────── ✔  at kind-cka-cluster2 󱃾  at 05:08:51 PM  ▓▒░─╮
╰─ k get pods                             ─╯
NAME        READY   STATUS    RESTARTS        AGE
nginx-new   1/1     Running   1 (2d21h ago)   28d
redis       1/1     Running   1 (2d21h ago)   28d
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/AhmadSamir  on   main !39 ?1 ────────── ✔  at kind-cka-cluster2 󱃾  at 05:09:58 PM  ▓▒░─╮
╰─ k delete pods redis nginx-new                               ─╯
pod "redis" deleted from default namespace
pod "nginx-new" deleted from default namespace
```

```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k apply -f affinity.yaml                                                                         ─╯
pod/redis created
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k get pods                                                                                       ─╯
NAME    READY   STATUS    RESTARTS   AGE
redis   0/1     Pending   0          9s
```

```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k describe pods redis 
Events:
  Type     Reason            Age    From               Message
  ----     ------            ----   ----               -------
  Warning  FailedScheduling  3m50s  default-scheduler  0/3 nodes are available: 1 node(s) didn't matchPod's node affinity/selector, 2 node(s) had untolerated taint(s). no new claims to deallocate, preemption: 0/3 nodes are available: 3 Preemption is not helpful for scheduling.
```

```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k get nodes                                                                                      ─╯
NAME                         STATUS   ROLES           AGE   VERSION
cka-cluster2-control-plane   Ready    control-plane   28d   v1.36.1
cka-cluster2-worker          Ready    <none>          28d   v1.36.1
cka-cluster2-worker2         Ready    <none>          28d   v1.36.1
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k label node cka-cluster2-worker disktype=ssd                                                    ─╯
node/cka-cluster2-worker labeled
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k get nodes --show-labels                                                                        ─╯
NAME                         STATUS   ROLES           AGE   VERSION   LABELS
cka-cluster2-control-plane   Ready    control-plane   28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-control-plane,kubernetes.io/os=linux,node-role.kubernetes.io/control-plane=,node.kubernetes.io/exclude-from-external-load-balancers=
cka-cluster2-worker          Ready    <none>          28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,disktype=ssd,gpu=false,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker,kubernetes.io/os=linux
cka-cluster2-worker2         Ready    <none>          28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker2,kubernetes.io/os=linux
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k get pods                                                                                       ─╯
NAME    READY   STATUS    RESTARTS   AGE
redis   1/1     Running   0          7m29s
```

delete label from node 
```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k label node cka-cluster2-worker disktype-                                                       ─╯
node/cka-cluster2-worker unlabeled
```

adding blank label to test `Exists` operator in file  `affinity-2.yaml`

```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k label node cka-cluster2-worker disktype=                                                       ─╯
node/cka-cluster2-worker labeled
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k get nodes --show-labels                                                                        ─╯
NAME                         STATUS   ROLES           AGE   VERSION   LABELS
cka-cluster2-control-plane   Ready    control-plane   28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-control-plane,kubernetes.io/os=linux,node-role.kubernetes.io/control-plane=,node.kubernetes.io/exclude-from-external-load-balancers=
cka-cluster2-worker          Ready    <none>          28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,disktype=,gpu=false,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker,kubernetes.io/os=linux
cka-cluster2-worker2         Ready    <none>          28d   v1.36.1   beta.kubernetes.io/arch=amd64,beta.kubernetes.io/os=linux,kubernetes.io/arch=amd64,kubernetes.io/hostname=cka-cluster2-worker2,kubernetes.io/os=linux


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day15-Node Affinity  on   main !39 ?1 
╰─ k get pods                                                                                       ─╯
NAME      READY   STATUS    RESTARTS   AGE
redis-2   1/1     Running   0          6m23s
```