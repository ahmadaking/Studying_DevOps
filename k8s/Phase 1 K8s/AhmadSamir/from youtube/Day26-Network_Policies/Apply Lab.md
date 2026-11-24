After install Calico, we did this :

```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day26-Network_Policies  on   main ?11 
╰─ k get namespaces                                                                              ─╯
NAME                 STATUS   AGE
calico-system        Active   2d13h
default              Active   2d13h
kube-node-lease      Active   2d13h
kube-public          Active   2d13h
kube-system          Active   2d13h
local-path-storage   Active   2d13h
tigera-operator      Active   2d13h

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day26-Network_Policies  on   main ?11 
╰─ k config current-context                                                                      ─╯
kind-cka-new

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day26-Network_Policies  on   main ?11 
╰─ k get nodes -o wide                                                                           ─╯
NAME                    STATUS   ROLES           AGE     VERSION   INTERNAL-IP   EXTERNAL-IP   OS-IMAGE                       KERNEL-VERSION             CONTAINER-RUNTIME
cka-new-control-plane   Ready    control-plane   2d13h   v1.36.1   172.18.0.5    <none>        Debian GNU/Linux 13 (trixie)   6.12.54-linuxkit (amd64)   containerd://2.3.1
cka-new-worker          Ready    <none>          2d13h   v1.36.1   172.18.0.8    <none>        Debian GNU/Linux 13 (trixie)   6.12.54-linuxkit (amd64)   containerd://2.3.1
cka-new-worker2         Ready    <none>          2d13h   v1.36.1   172.18.0.4    <none>        Debian GNU/Linux 13 (trixie)   6.12.54-linuxkit (amd64)   containerd://2.3.1

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day26-Network_Policies  on   main ?11 
╰─ k get pods -n calico-system                                                                   ─╯
NAME                                       READY   STATUS    RESTARTS      AGE
calico-kube-controllers-57d877d85d-4nfw4   1/1     Running   1 (88m ago)   2d13h
calico-node-66dsx                          1/1     Running   1 (88m ago)   2d13h
calico-node-7kflq                          1/1     Running   1 (88m ago)   2d13h
calico-node-jtwqc                          1/1     Running   2 (88m ago)   2d13h
calico-typha-54fb64fb9f-tqglf              1/1     Running   1 (88m ago)   2d13h
calico-typha-54fb64fb9f-xpxp2              1/1     Running   1 (88m ago)   2d13h
calico-webhooks-7d655bcb48-2b7cp           1/1     Running   1 (88m ago)   2d13h
calico-webhooks-7d655bcb48-565jf           1/1     Running   1 (88m ago)   2d13h
csi-node-driver-g6mng                      2/2     Running   2 (88m ago)   2d13h
csi-node-driver-mkgpk                      2/2     Running   2 (88m ago)   2d13h
csi-node-driver-mswg9                      2/2     Running   2 (88m ago)   2d13h
goldmane-7c87b647d7-5nl6m                  1/1     Running   1 (88m ago)   2d13h
whisker-5cd55cd8d6-rw685                   2/2     Running   2 (88m ago)   2d13h
```