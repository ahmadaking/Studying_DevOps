
```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ kind delete cluster --name=cka                                ─╯
Deleting cluster "cka" ...

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day26-Network_Policies  on   main ?10 
╰─ kind create cluster --name=cka-new --config=kind.yaml         ─╯
Creating cluster "cka-new" ...
 ✓ Ensuring node image (kindest/node:v1.36.1) 🖼 
 ✓ Preparing nodes 📦 📦 📦  
 ✓ Writing configuration 📜 
 ✓ Starting control-plane 🕹️ 
 ✓ Installing StorageClass 💾 
 ✓ Joining worker nodes 🚜 
Set kubectl context to "kind-cka-new"
You can now use your cluster with:

kubectl cluster-info --context kind-cka-new

Thanks for using kind! 😊


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day26-Network_Policies  on   main ?10 
╰─ k get nodes                                                   ─╯
NAME                    STATUS     ROLES           AGE   VERSION
cka-new-control-plane   NotReady   control-plane   45s   v1.36.1
cka-new-worker          NotReady   <none>          33s   v1.36.1
cka-new-worker2         NotReady   <none>          33s   v1.36.1


$ k describe node cka-new-control-plane 
  MemoryPressure   False   Sat, 21 Nov 2026 22:38:06 +0200   Sat, 21 Nov 2026 22:37:56 +0200   KubeletHasSufficientMemory   kubelet hassufficient memory available
  DiskPressure     False   Sat, 21 Nov 2026 22:38:06 +0200   Sat, 21 Nov 2026 22:37:56 +0200   KubeletHasNoDiskPressure     kubelet hasno disk pressure
  PIDPressure      False   Sat, 21 Nov 2026 22:38:06 +0200   Sat, 21 Nov 2026 22:37:56 +0200   KubeletHasSufficientPID      kubelet hassufficient PID available
  Ready            False   Sat, 21 Nov 2026 22:38:06 +0200   Sat, 21 Nov 2026 22:37:56 +0200   KubeletNotReady              container runtime network not ready: NetworkReady=false reason:NetworkPluginNotReady message:Network plugin returns error: cni plugin not initialized
```