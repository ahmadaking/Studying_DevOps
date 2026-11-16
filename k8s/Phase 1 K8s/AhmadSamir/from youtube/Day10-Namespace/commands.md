
```bash
$ kubectl get ns                ─╯
NAME              STATUS   AGE
default           Active   138m
kube-node-lease   Active   138m
kube-public       Active   138m
kube-system       Active   138m
```

```bash
 kubectl get all --namespace=kube-system                                 ─╯
NAME                                   READY   STATUS    RESTARTS       AGE
pod/coredns-7d764666f9-2c2jw           1/1     Running   0              140m
pod/etcd-minikube                      1/1     Running   0              140m
pod/kube-apiserver-minikube            1/1     Running   0              140m
pod/kube-controller-manager-minikube   1/1     Running   0              140m
pod/kube-proxy-8hx7r                   1/1     Running   0              140m
pod/kube-scheduler-minikube            1/1     Running   0              140m
pod/storage-provisioner                1/1     Running   1 (140m ago)   140m

NAME               TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)     AGE
service/kube-dns   ClusterIP   10.96.0.10   <none>        53/UDP,53/TCP,9153/TCP   140m

NAME                        DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR            AGE
daemonset.apps/kube-proxy   1         1         1       1            1   kubernetes.io/os=linux   140m

NAME                      READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/coredns   1/1     1            1           140m

NAME                                 DESIRED   CURRENT   READY   AGE
replicaset.apps/coredns-7d764666f9   1         1         1       140m
```

```bash
kubectl get all -n default                                                                                                                     ─╯
NAME                                   READY   STATUS    RESTARTS   AGE
pod/nginx-deployment-8c7649cfb-884j7   1/1     Running   0          114m
pod/nginx-deployment-8c7649cfb-8cdkf   1/1     Running   0          109m
pod/nginx-deployment-8c7649cfb-dm8px   1/1     Running   0          114m
pod/nginx-deployment-8c7649cfb-fkwxw   1/1     Running   0          114m
pod/nginx-deployment-8c7649cfb-hqpm9   1/1     Running   0          114m
pod/nginx-deployment-8c7649cfb-w6bhq   1/1     Running   0          115m
pod/nginx-deployment-8c7649cfb-xrhgz   1/1     Running   0          115m

NAME                 TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
service/kubernetes   ClusterIP   10.96.0.1    <none>        443/TCP   143m

NAME                               READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/nginx-deployment   7/7     7            7           115m

NAME                                          DESIRED   CURRENT   READY   AGE
replicaset.apps/nginx-deployment-77bc99b4b6   0         0         0       113m
replicaset.apps/nginx-deployment-8c7649cfb    7         7         7       115m
```

```bash
╰─ kubectl delete ns demo                                                                                                 ─╯
namespace "demo" deleted
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day10-Namespace  on   main !39 ?1 
╰─ kubectl create ns demo                                                                                                 ─╯
namespace/demo created
```


```
k create deploy nginx-demo --image=nginx -n demo                                                                       ─╯
deployment.apps/nginx-demo created

k get all -n demo                                                                                                      ─╯
NAME                              READY   STATUS              RESTARTS   AGE
pod/nginx-demo-5c86c7d69f-pvdkc   0/1     ContainerCreating   0          19s

NAME                         READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/nginx-demo   0/1     1            0           19s

NAME                                    DESIRED   CURRENT   READY   AGE
replicaset.apps/nginx-demo-5c86c7d69f   1         1         0       19s
```


```bash
k get pod -n demo                                                          ─╯
NAME                          READY   STATUS    RESTARTS   AGE
nginx-demo-5c86c7d69f-pvdkc   1/1     Running   0          2m32s
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day10-Namespace  on   main !39 ?1 
╰─                                                                                            ─╯

╰─ k create deploy nginx-test --image=nginx                                                   ─╯
deployment.apps/nginx-test created
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day10-Namespace  on   main !39 ?1 
╰─ k get deployments.apps                                                                     ─╯
NAME               READY   UP-TO-DATE   AVAILABLE   AGE
nginx-deployment   7/7     7            7           131m
nginx-test         1/1     1            1           15s
```


Connect two spacenames:

```
╰─ k get pod -o wide                                                                          ─╯
NAME                               READY   STATUS    RESTARTS   AGE     IP            NODENOMINATED NODE   READINESS GATES
nginx-test-6ff8854996-l4ct8        1/1     Running   0          4m38s   10.244.0.25   minikube<none>           <none>

╰─ k get pod                                                                                  ─╯
NAME                               READY   STATUS    RESTARTS   AGE
nginx-deployment-8c7649cfb-884j7   1/1     Running   0          133m
nginx-deployment-8c7649cfb-8cdkf   1/1     Running   0          128m
nginx-deployment-8c7649cfb-dm8px   1/1     Running   0          133m
nginx-deployment-8c7649cfb-fkwxw   1/1     Running   0          133m
nginx-deployment-8c7649cfb-hqpm9   1/1     Running   0          133m
nginx-deployment-8c7649cfb-w6bhq   1/1     Running   0          134m
nginx-deployment-8c7649cfb-xrhgz   1/1     Running   0          134m
nginx-test-6ff8854996-l4ct8        1/1     Running   0          3m6s
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day10-Namespace  on   main !39 ?1 
╰─ k exec -it nginx-test-6ff8854996-l4ct8 -- sh                                               ─╯
# pwd
/
# ls
bin   dev                  docker-entrypoint.sh  home  lib64  mnt  proc  run   srv  tmp  var
boot  docker-entrypoint.d  etc                   lib   media  opt  root  sbin  sys  usr
# 
```

```
╰─ k get pod -n demo -o wide                                                                  ─╯
NAME                          READY   STATUS    RESTARTS   AGE   IP            NODE       NOMINATED NODE   READINESS GATES
nginx-demo-5c86c7d69f-pvdkc   1/1     Running   0          11m   10.244.0.24   minikube   <none>          <none>

╰─ k get pod -n demo                                                                          ─╯
NAME                          READY   STATUS    RESTARTS   AGE
nginx-demo-5c86c7d69f-pvdkc   1/1     Running   0          8m1s
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day10-Namespace  on   main !39 ?1 
╰─ k exec -it nginx-demo-5c86c7d69f-pvdkc -n demo -- sh                                       ─╯
# ls
bin   dev                  docker-entrypoint.sh  home  lib64  mnt  proc  run   srv  tmp  var
boot  docker-entrypoint.d  etc                   lib   media  opt  root  sbin  sys  usr
# 

```
We find each namespace reach other 
We do scal for both an repeate test

```
╰─ k scale --replicas=3 deploy/nginx-demo -n demo                                             ─╯
deployment.apps/nginx-demo scaled
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day10-Namespace  on   main !39 ?1 
╰─ k get pods -n demo                                                                         ─╯
NAME                          READY   STATUS    RESTARTS   AGE
nginx-demo-5c86c7d69f-44qg8   1/1     Running   0          116s
nginx-demo-5c86c7d69f-pvdkc   1/1     Running   0          15m
nginx-demo-5c86c7d69f-rfsgq   1/1     Running   0          116s

╰─  k get pods -n demo -o wide                                                                       ─╯
NAME                               READY   STATUS    RESTARTS   AGE     IP            NODE 
nginx-demo-5c86c7d69f-44qg8   1/1     Running   0          3m47s   10.244.0.27   minikube   <none>           <none>
nginx-demo-5c86c7d69f-pvdkc   1/1     Running   0          17m     10.244.0.24   minikube   <none>           <none>
nginx-demo-5c86c7d69f-rfsgq   1/1     Running   0          3m47s   10.244.0.26   minikube   <none>           <none>


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day10-Namespace  on   main !39 ?1 
╰─ k get pod -o wide                                                                         ─╯
NAME                               READY   STATUS    RESTARTS   AGE     IP            NODE 
nginx-test-6ff8854996-8mc4m        1/1     Running   0          2m49s   10.244.0.28   minikube<none>           <none>
nginx-test-6ff8854996-l4ct8        1/1     Running   0          10m     10.244.0.25   minikube<none>           <none>
nginx-test-6ff8854996-mnfxb        1/1     Running   0          2m49s   10.244.0.29   minikube<none>           <none>
```

```bash
╰─ k expose deploy/nginx-demo --name=svc-demo --port 80 -n demo                               ─╯
service/svc-demo exposed

╰─ k expose deploy/nginx-test --name=svc-test --port 80                                       ─╯
service/svc-test exposed
```

```bash
╰─ k get svc                                                                  ─╯
NAME         TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
kubernetes   ClusterIP   10.96.0.1       <none>        443/TCP   3h2m
svc-test     ClusterIP   10.111.101.73   <none>        80/TCP    5m20s

╰─ k get svc -n demo                                                          ─╯
NAME       TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
svc-demo   ClusterIP   10.96.132.139   <none>        80/TCP    5m52s
```

We could reach pods from diffrent namespaces using ips and can no did this by svc names
```bash
╰─ k exec -it nginx-demo-5c86c7d69f-44qg8 -n demo -- sh                       ─╯
# curl svc-test
curl: (6) Could not resolve host: svc-test
# 
```

We can also do this by fully qualified names, but if we access the services inside the same namespace , we can access using service name
![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/from youtube/Day10-Namespace/Screenshot 2026-10-18 at 7.21.55 PM.png]]

```
# cat /etc/resolv.conf
nameserver 10.96.0.10
search demo.svc.cluster.local svc.cluster.local cluster.local
options ndots:5

# cat /etc/resolv.conf
nameserver 10.96.0.10
search default.svc.cluster.local svc.cluster.local cluster.local
options ndots:5

# curl svc-test.default.svc.cluster.local
<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html { color-scheme: light dark; }
body { width: 35em; margin: 0 auto;
font-family: Tahoma, Verdana, Arial, sans-serif; }
</style>
</head>
<body>
<h1>Welcome to nginx!</h1>
<p>If you see this page, nginx is successfully installed and working.
Further configuration is required for the web server, reverse proxy, 
API gateway, load balancer, content cache, or other features.</p>

<p>For online documentation and support please refer to
<a href="https://nginx.org/">nginx.org</a>.<br/>
To engage with the community please visit
<a href="https://community.nginx.org/">community.nginx.org</a>.<br/>
For enterprise grade support, professional services, additional 
security features and capabilities please refer to
<a href="https://f5.com/nginx">f5.com/nginx</a>.</p>

<p><em>Thank you for using nginx.</em></p>
</body>
</html>
```
