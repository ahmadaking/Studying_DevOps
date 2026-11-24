```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req and Limits  on   main ?1
╰─ k apply -f metrics-server.yaml                                                                   ─╯
serviceaccount/metrics-server created
clusterrole.rbac.authorization.k8s.io/system:aggregated-metrics-reader created
clusterrole.rbac.authorization.k8s.io/system:metrics-server created
rolebinding.rbac.authorization.k8s.io/metrics-server-auth-reader created
clusterrolebinding.rbac.authorization.k8s.io/metrics-server:system:auth-delegator created
clusterrolebinding.rbac.authorization.k8s.io/system:metrics-server created
service/metrics-server created
deployment.apps/metrics-server created
apiservice.apiregistration.k8s.io/v1beta1.metrics.k8s.io created

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req and Limits  on   main ?1 
╰─ k get pods -n kube-system                                                                        ─╯
NAME                                                 READY   STATUS    RESTARTS         AGE
coredns-589f44dc88-ftjd6                             1/1     Running   1 (2d23h ago)    28d
coredns-589f44dc88-mpc2w                             1/1     Running   1 (2d23h ago)    28d
etcd-cka-cluster2-control-plane                      1/1     Running   0                2d23h
kindnet-85gnw                                        1/1     Running   1 (2d23h ago)    28d
kindnet-hjgfp                                        1/1     Running   1 (2d23h ago)    28d
kindnet-ns9rk                                        1/1     Running   1 (2d23h ago)    28d
kube-apiserver-cka-cluster2-control-plane            1/1     Running   0                2d23h
kube-controller-manager-cka-cluster2-control-plane   1/1     Running   26 (7h52m ago)   28d
kube-proxy-97x64                                     1/1     Running   1 (2d23h ago)    28d
kube-proxy-lqqbl                                     1/1     Running   1 (2d23h ago)    28d
kube-proxy-qctht                                     1/1     Running   1 (2d23h ago)    28d
kube-scheduler-cka-cluster2-control-plane            1/1     Running   28 (7h52m ago)   28d
metrics-server-5f6f949497-m5wgh                      1/1     Running   0                66s


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req and Limits  on   main ?1 
╰─ k top node                                                                                       ─╯
NAME                         CPU(cores)   CPU(%)   MEMORY(bytes)   MEMORY(%)   
cka-cluster2-control-plane   209m         1%       1590Mi          20%         
cka-cluster2-worker          39m          0%       648Mi           8%          
cka-cluster2-worker2         29m          0%       662Mi           8%   
```


```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req_and_Limits  on   main ?1 
╰─ k apply -f metrics-server.yaml                                                                   ─╯
serviceaccount/metrics-server unchanged
clusterrole.rbac.authorization.k8s.io/system:aggregated-metrics-reader unchanged
clusterrole.rbac.authorization.k8s.io/system:metrics-server unchanged
rolebinding.rbac.authorization.k8s.io/metrics-server-auth-reader unchanged
clusterrolebinding.rbac.authorization.k8s.io/metrics-server:system:auth-delegator unchanged
clusterrolebinding.rbac.authorization.k8s.io/system:metrics-server unchanged
service/metrics-server unchanged
deployment.apps/metrics-server configured
apiservice.apiregistration.k8s.io/v1beta1.metrics.k8s.io unchanged

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req_and_Limits  on   main ?1 
╰─ kubectl get apiservices       
NAME                              SERVICE                      AVAILABLE   AGE
v1beta1.metrics.k8s.io            kube-system/metrics-server   True        5h38m

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req_and_Limits  on   main ?1 
╰─ k apply -f memory-request-limit.yaml                                                             ─╯
pod/memory-demo created


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req_and_Limits  on   main ?1 
╰─ k get pods -n mem-example                                                                        ─╯
NAME          READY   STATUS    RESTARTS   AGE
memory-demo   1/1     Running   0          66s


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req_and_Limits  on   main ?1 
╰─ k get pods -n mem-example                                                                        ─╯
NAME          READY   STATUS    RESTARTS   AGE
memory-demo   1/1     Running   0          2m32s

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day16-Req_and_Limits  on   main ?1 
╰─ k top pod memory-demo -n mem-example                                                             ─╯
NAME          CPU(cores)   MEMORY(bytes)   
memory-demo   13m          150Mi  
```