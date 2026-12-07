# Running a local cluster using Minikube 

> [!quote]
 >Another way to create a Kubernetes cluster is to use _Minikube_, a tool maintained by the Kubernetes community. The version of Kubernetes that Minikube deploys is usually more recent than the version deployed by Docker Desktop. 
 >The cluster consists of a ***single node*** and is suitable for both testing Kubernetes and developing applications locally. 
 >It normally runs Kubernetes in a Linux VM, but if your computer is Linux-based, it can also deploy Kubernetes directly in your host OS via Docker.



bash
```bash
$ minikube start --driver=docker
😄  minikube v1.39.0 on Ubuntu 22.04 (kvm/amd64)
✨  Using the docker driver based on existing profile
👍  Starting "minikube" primary control-plane node in "minikube" cluster
🚜  Pulling base image v0.0.51 ...
🏃  Updating the running docker "minikube" container ...
📦  Preparing Kubernetes v1.37.0 on containerd 2.3.4 ...
🔎  Verifying Kubernetes components...
    ▪ Using image gcr.io/k8s-minikube/storage-provisioner:v5
🌟  Enabled addons: storage-provisioner, default-storageclass
💡  kubectl not found. If you need it, try: 'minikube kubectl -- get pods -A'
🏄  Done! kubectl is now configured to use "minikube" cluster and "default" namespace by default
```
The process may take several minutes, because the VM image and the container images of
the Kubernetes components must be downloaded.


bash
```bash


~$  minikube status
minikube
type: Control Plane
host: Running
kubelet: Running
apiserver: Running
kubeconfig: Configured
```

The output of the command shows that:
	- the Kubernetes `host` (the VM that hosts Kubernetes)is running, 
	- and so are the `Kubelet` – the agent responsible for managing the node 
	- and the Kubernetes API server. 
	- The last line shows that the `kubectl` command-line tool (CLI) is configured to use the Kubernetes cluster that Minikube has provided. 
	
Minikube doesn’t install the CLI tool, but it does create its configuration file.

## VISUALIZING THE SYSTEM

The architecture of the system, which is shown in the next figure, is practically identical to the one in Docker Desktop.

![IMG-20260914171820420](../../../../../Attachment/IMG-20260914171820420.png)
The Control Plane components run in containers in the VM or directly in your host OS if you used the `--vm-driver none` option to create the cluster. 
The `Kubelet` runs directly in the VM’s or your host’s operating system. It runs the applications you deploy in the cluster via the Docker Daemon.


You can run `minikube ssh` to log into the Minikube VM and explore it from inside. For example, you can see what’s running in the VM by running `ps aux` to list running processes or docker ps to list running containers.
```bash
puppexuser@platform-devs-servers:~$ minikube ssh
Linux minikube 5.15.0-185-generic #195-Ubuntu SMP Fri Jun 19 17:11:50 UTC 2026 x86_64

The programs included with the Debian GNU/Linux system are free software;
the exact distribution terms for each program are described in the
individual files in /usr/share/doc/*/copyright.

Debian GNU/Linux comes with ABSOLUTELY NO WARRANTY, to the extent
permitted by applicable law.
docker@minikube:~$ ps aux
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root           1  0.0  0.0  20428 12268 ?        Ss   14:08   0:03 /sbin/init
root         107  0.0  0.0  25532 12384 ?        Ss   14:08   0:00 /lib/systemd/systemd-journald
root         176  0.0  0.0  15452  9400 ?        Ss   14:08   0:00 sshd: /usr/sbin/sshd -D [listener] 0 of 10-100 startups
message+     262  0.0  0.0   8060  4544 ?        Ss   14:08   0:00 /usr/bin/dbus-daemon --system --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
root        1055  0.2  0.0 1268524 10900 ?       Sl   14:08   0:27 /usr/bin/containerd-shim-runc-v2 -namespace k8s.io -id 8b51095ec3aa61388d1eaf415365a356bc213645e3659f1b33cf2db6441004ab -address /r
65535       1082  0.0  0.0   1020     4 ?        Ss   14:08   0:00 /pause
root        1097  0.2  0.0 1268524 10916 ?       Sl   14:08   0:27 /usr/bin/containerd-shim-runc-v2 -namespace k8s.io -id eee370c7687601ce9905699c1064f640c1b5d9ea2f5d5b15445054a6c3d495af -address /r
root        1117  0.2  0.0 1334132 10364 ?       Sl   14:08   0:27 /usr/bin/containerd-shim-runc-v2 -namespace k8s.io -id 98ea124d04aab32607dff412aeb42ccbf836983dd72117a31857957866a84200 -address /r
root        1142  0.2  0.0 1268268 10956 ?       Sl   14:08   0:26 /usr/bin/containerd-shim-runc-v2 -namespace k8s.io -id cfbca0e43d70e1747e70a9057e9c2bbc81aba1882610745a5aa5862b82371700 -address /r
65535       1164  0.0  0.0   1020     4 ?        Ss   14:08   0:00 /pause
65535       1198  0.0  0.0   1020     4 ?        Ss   14:08   0:00 /pause
65535       1206  0.0  0.0   1020     4 ?        Ss   14:08   0:00 /pause
root        1245  3.9  0.3 11837976 65144 ?      Ssl  14:08   7:42 etcd --advertise-client-urls=https://192.168.49.2:2379 --cert-file=/var/lib/minikube/certs/etcd/server.crt --client-cert-auth=true 
root        1267  7.2  1.8 1558868 295312 ?      Ssl  14:08  13:59 kube-apiserver --advertise-address=192.168.49.2 --allow-privileged=true --authorization-mode=Node,RBAC --client-ca-file=/var/lib/mi
root        1306  1.2  0.3 1312324 63708 ?       Ssl  14:08   2:20 kube-scheduler --authentication-kubeconfig=/etc/kubernetes/scheduler.conf --authorization-kubeconfig=/etc/kubernetes/scheduler.conf
root        1316  3.3  0.6 1406212 110292 ?      Ssl  14:08   6:24 kube-controller-manager --authentication-kubeconfig=/etc/kubernetes/controller-manager.conf --authorization-kubeconfig=/etc/kuberne
root        1399  3.8  0.5 2431900 92708 ?       Ssl  14:08   7:27 /var/lib/minikube/binaries/v1.37.0/kubelet --bootstrap-kubeconfig=/etc/kubernetes/bootstrap-kubelet.conf --config=/var/lib/kubelet/
root        1585  0.2  0.0 1268524 12156 ?       Sl   14:08   0:28 /usr/bin/containerd-shim-runc-v2 -namespace k8s.io -id 041ba846759d7059f015be1741850d47b323aeeff19aa440bcb39d936b79fc9d -address /r
65535       1611  0.0  0.0   1020     4 ?        Ss   14:08   0:00 /pause
root        1626  0.2  0.0 1268524 11076 ?       Sl   14:08   0:27 /usr/bin/containerd-shim-runc-v2 -namespace k8s.io -id 6612efc4374afc773f235604767d987489671e6aea54f586ac95bfad69949731 -address /r
65535       1649  0.0  0.0   1020     4 ?        Ss   14:08   0:00 /pause
root        1675  0.0  0.2 1371568 45404 ?       Ssl  14:08   0:04 /usr/local/bin/kube-proxy --config=/var/lib/kube-proxy/config.conf --hostname-override=minikube
root        1852  0.0  0.2 1308364 34732 ?       Ssl  14:08   0:03 /bin/kindnetd
root        1919  0.2  0.0 1333876 10816 ?       Sl   14:09   0:30 /usr/bin/containerd-shim-runc-v2 -namespace k8s.io -id f1f1c652b9f054d00332b69db91623c50cd8a654ef66b46a2ef9b5f4210dbcc2 -address /r
65535       1952  0.0  0.0   1020     4 ?        Ss   14:09   0:00 /pause
root        1983  0.2  0.0 1268524 10936 ?       Sl   14:09   0:28 /usr/bin/containerd-shim-runc-v2 -namespace k8s.io -id c809727c1bc3ee5a89df272f8f87ad97edddea735e85c4cff31156d81ff3600b -address /r
root        2017  0.3  0.1 737008 30084 ?        Ssl  14:09   0:39 /storage-provisioner
65535       2027  0.0  0.0   1020     4 ?        Ss   14:09   0:00 /pause
65532       2067  0.2  0.3 1335508 60404 ?       Ssl  14:09   0:32 /coredns -conf /etc/coredns/Corefile
root        2500  1.6  0.3 2480812 60796 ?       Ssl  14:20   3:04 /usr/bin/containerd
root        4862  0.1  0.0  15892 10140 ?        Ss   17:21   0:00 sshd: docker [priv]
docker      4868  0.0  0.0  16152  6244 ?        S    17:21   0:00 sshd: docker@pts/1
docker      4869  0.0  0.0   4196  3436 pts/1    Ss   17:21   0:00 -bash
docker      4872  0.0  0.0   8096  3932 pts/1    R+   17:21   0:00 ps aux

docker@minikube:~$ docker ps
Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?

puppexuser@platform-devs-servers:~$ docker ps
CONTAINER ID   IMAGE                                 COMMAND                  CREATED       STATUS       PORTS                                                                                                                                  NAMES
068031add48b   gcr.io/k8s-minikube/kicbase:v0.0.51   "/usr/local/bin/entr…"   3 hours ago   Up 3 hours   127.0.0.1:32768->22/tcp, 127.0.0.1:32769->2376/tcp, 127.0.0.1:32770->5000/tcp, 127.0.0.1:32771->8443/tcp, 127.0.0.1:32772->32443/tcp   minikube
```

# Running a local cluster using kind (Kubernetes in Docker)

> [!quote]
 An alternative to Minikube, although not as mature, is _kind_ (Kubernetes-in-Docker). Instead of running Kubernetes in a virtual machine or directly on the host, kind runs each Kubernetes cluster node inside a container. 
Unlike Minikube, this allows it to create ***multi-node clusters*** by starting several containers. The actual application containers that you deploy to Kubernetes then run within these node containers. The system is shown in the next figure.

![IMG-20260914203026131](../../../../../Attachment/IMG-20260914203026131.png)

> [!quote]
 In the previous chapter I mentioned that a process that runs in a container actually runs in the host OS. This means that when you run Kubernetes using kind, all Kubernetes components run in your host OS. The applications you deploy to the Kubernetes cluster also run in your host OS. 
This makes kind the perfect tool for development and testing, as everything runs locally and you can debug running processes as easily as when you run them outside of a container. 
I prefer to use this approach when I develop apps on Kubernetes, as it allows me to do magical things like run network traffic analysis tools such as Wireshark or even my web browser inside the containers that run my applications. I use a tool called `nsenter` that allows me to run these tools in the network or other namespaces of the container. 
If you’re new to Kubernetes, the safest bet is to start with Minikube, but if you’re feeling adventurous, here’s how to get started with kind.
>
> Source: Marko Luksa - Kubernetes in Action , p. 60


> [!quote]
> ## INSTALLING KIND
> Source: Marko Luksa - Kubernetes in Action , p. 60


# 3.1.4 Creating a managed cluster with Google Kubernetes Engine

- If you want to use a full-fledged multi-node Kubernetes cluster instead of a local one, you can use a managed cluster, such as the one provided by Google Kubernetes Engine (GKE).

# 3.1.5 Creating a cluster using Amazon Elastic Kubernetes Service

# 3.2 Interacting with Kubernetes

## 3.2.1 Setting up kubectl - the Kubernetes command-line client

#### DOWNLOADING AND INSTALLING KUBECTL

```bash
curl -LO https://storage.googleapis.com/kubernetes-release/release/$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)/bin/linux/amd64/kubectl && chmod +x kubectl && sudo mv kubectl /usr/local/bin/
```

## 3.2.2 Configuring kubectl to use a specific Kubernetes cluster

The `kubeconfig` configuration file is located at `~/.kube/config`. If you deployed your cluster using Docker Desktop, Minikube or GKE, the file was created for you. If you’ve been given access to an existing cluster, you should have received the file. Other tools, such as kind, may have written the file to a different location. Instead of moving the file to the default location, you can also point `kubectl` to it by setting the `KUBECONFIG` environment variable as follows:
```bash
$ export KUBECONFIG=/path/to/custom/kubeconfig
```

```bash
puppexuser@platform-devs-servers:~$ ls ~/.kube/config
/home/puppexuser/.kube/config


```

## 3.2.3 Using kubectl

Assuming you’ve installed and configured kubectl, you can now use it to talk to your cluster.

### VERIFYING IF THE CLUSTER IS UP AND KUBECTL CAN TALK TO IT

Listing 3.9 Displaying cluster information
```bash
$ kubectl cluster-info

Kubernetes control plane is running at https://192.168.49.2:8443
CoreDNS is running at https://192.168.49.2:8443/api/v1/namespaces/kube-system/services/kube-dns:dns/proxy

To further debug and diagnose cluster problems, use 'kubectl cluster-info dump'.
```

This indicates that the API server is active and responding to requests. The output lists the URLs of the various Kubernetes cluster services running in your cluster.

### LISTING CLUSTER NODES

```bash
$ kubectl get nodes
NAME       STATUS   ROLES           AGE     VERSION
minikube   Ready    control-plane   3h44m   v1.37.0
```

> [!quote]
> Everything in Kubernetes is represented by an object and can be retrieved and manipulated via the RESTful API. The `kubectl get` command retrieves a list of objects of the specified type from the API. You’ll use this command all the time, but it only displays summary information about the listed objects.

### RETRIEVING ADDITIONAL DETAILS OF AN OBJECT

```bash
$ kubectl describe node minikube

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
  RenewTime:       Mon, 14 Sep 2026 17:55:45 +0000
Conditions:
  Type             Status  LastHeartbeatTime                 LastTransitionTime                Reason                       Message
  ----             ------  -----------------                 ------------------                ------                       -------
  MemoryPressure   False   Mon, 14 Sep 2026 17:50:52 +0000   Mon, 14 Sep 2026 14:08:37 +0000   KubeletHasSufficientMemory   kubelet has sufficient memory available
  DiskPressure     False   Mon, 14 Sep 2026 17:50:52 +0000   Mon, 14 Sep 2026 14:08:37 +0000   KubeletHasNoDiskPressure     kubelet has no disk pressure
  PIDPressure      False   Mon, 14 Sep 2026 17:50:52 +0000   Mon, 14 Sep 2026 14:08:37 +0000   KubeletHasSufficientPID      kubelet has sufficient PID available
  Ready            True    Mon, 14 Sep 2026 17:50:52 +0000   Mon, 14 Sep 2026 14:09:04 +0000   KubeletReady                 kubelet is posting ready status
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
Non-terminated Pods:          (8 in total)
  Namespace                   Name                                CPU Requests  CPU Limits  Memory Requests  Memory Limits  Age
  ---------                   ----                                ------------  ----------  ---------------  -------------  ---
  kube-system                 coredns-559f6c778d-tdfhk            100m (1%)     0 (0%)      70Mi (0%)        170Mi (1%)     3h47m
  kube-system                 etcd-minikube                       100m (1%)     0 (0%)      100Mi (0%)       0 (0%)         3h47m
  kube-system                 kindnet-gs4pq                       100m (1%)     100m (1%)   50Mi (0%)        50Mi (0%)      3h47m
  kube-system                 kube-apiserver-minikube             250m (3%)     0 (0%)      0 (0%)           0 (0%)         3h47m
  kube-system                 kube-controller-manager-minikube    200m (2%)     0 (0%)      0 (0%)           0 (0%)         3h47m
  kube-system                 kube-proxy-2ncpc                    0 (0%)        0 (0%)      0 (0%)           0 (0%)         3h47m
  kube-system                 kube-scheduler-minikube             100m (1%)     0 (0%)      0 (0%)           0 (0%)         3h47m
  kube-system                 storage-provisioner                 0 (0%)        0 (0%)      0 (0%)           0 (0%)         3h47m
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

# 3.3 Running your first application on Kubernetes

## 3.3.1 Deploying your application
### CREATING A DEPLOYMENT

***The imperative way*** to deploy an application is to use the `kubectl create deployment` command. As the command itself suggests, it creates a _Deployment_ object, which represents an application deployed in the cluster. By using the imperative command, you avoid the need to know the structure of Deployment objects as when you write YAML or JSON manifests.

```bash
puppexuser@platform-devs-servers:~$ kubectl create deployment nginx --image=nginx:alpine

puppexuser@platform-devs-servers:~$ kubectl get deployment
NAME    READY   UP-TO-DATE   AVAILABLE   AGE
nginx   1/1     1            1           2m1s
puppexuser@platform-devs-servers:~$ kubectl get pod
NAME                     READY   STATUS    RESTARTS   AGE
nginx-7b8b87776c-dkd6g   1/1     Running   0          2m5s
```

You’ve specified three things here:
- You want to create a `deployment` object.
- You want the object to be called `nginx`.
- You want the deployment to use the container image `nginx:alpine`.

### INTRODUCING PODS

- A pod is a group of one or more closely related containers (not unlike peas in a pod) that run together on the same worker node and need to share certain ***Linux namespaces***, so that they can interact more closely than with other pods.
- By sharing the ***network namespace***, both processes use the same network interfaces, share the same IP address and port space.
- By sharing the ***UTS namespace***, both see the same system hostname.
- This is exactly what happens when you run containers in thesame pod.
- As illustrated in figure 3.8, you can think of each pod as a separate logical computer that contains one application.
- Each pod has its own:
	- IP, 
	- hostname, 
	- processes, 
	- network interfaces 
	- and other resources.
- Containers that are part of the same pod think that they’re the only ones running on the computer. They don’t see the processes of any other pod, even if located on the same node.![IMG-20260914211149724](../../../../../Attachment/IMG-20260914211149724.png)

### LISTING PODS

```bash
$ kubectl get pods
NAME READY STATUS RESTARTS AGE
kubia-9d785b578-p449x 0/1 Pending 0 1m
```


- to see the details of a worker node:
```bash
$ kubectl describe pod
```

For a running pod, they should be similar to the following listing.
```bash
Events:

Type    Reason    Age    From                Message

----    ------     ----   ----                -------

Normal   Scheduled 25s  default-scheduler      Successfully assigned 
												default/kubia-9d785b578-p449x
												to worker2
Normal Pulling 23s kubelet, worker2             Pulling image "luksa/kubia:1.0"
Normal Pulled 21s kubelet, worker2              Successfully pulled image
Normal Created 21s kubelet, worker2             Created container kubia
Normal Started 21s kubelet, worker2             Started container kubia
```


```bash
puppexuser@platform-devs-servers:~$ kubectl describe pod
Name:             nginx-7b8b87776c-dkd6g
Namespace:        default
Priority:         0
Service Account:  default
Node:             minikube/192.168.49.2
Start Time:       Mon, 14 Sep 2026 18:24:22 +0000
Labels:           app=nginx
                  pod-template-hash=7b8b87776c
Annotations:      <none>
Status:           Running
IP:               10.244.0.7
IPs:
  IP:           10.244.0.7
Controlled By:  ReplicaSet/nginx-7b8b87776c
Containers:
  nginx:
    Container ID:   containerd://d36f21ce177f0abcc7d2a4bf8d0c9a004c90b1175236a5e2a48c8bf43b90fad8
    Image:          nginx:alpine
    Image ID:       docker.io/library/nginx@sha256:72ba65eb42c10344912a84ff42408db7d34f2feb642204570ab8fc5ffd29f1d3
    Port:           <none>
    Host Port:      <none>
    State:          Running
      Started:      Mon, 14 Sep 2026 18:24:26 +0000
    Ready:          True
    Restart Count:  0
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-lcfkn (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True 
  Initialized                 True 
  Ready                       True 
  ContainersReady             True 
  PodScheduled                True 
Volumes:
  kube-api-access-lcfkn:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    ConfigMapOptional:       <nil>
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type    Reason     Age    From               Message
  ----    ------     ----   ----               -------
  Normal  Scheduled  3m19s  default-scheduler  Successfully assigned default/nginx-7b8b87776c-dkd6g to minikube
  Normal  Pulling    3m19s  kubelet            Pulling image "nginx:alpine"
  Normal  Pulled     3m16s  kubelet            Successfully pulled image "nginx:alpine" in 3.198s (3.198s including waiting). Image size: 28791510 bytes.
  Normal  Created    3m16s  kubelet            Container created
  Normal  Started    3m15s  kubelet            Container started
```

### UNDERSTANDING WHAT HAPPENS BEHIND THE SCENES
![IMG-20260914212139523](../../../../../Attachment/IMG-20260914212139523.png)



# Deployment
## Creating Deployment

![](Q%20&%20Ans.md#1.3.5%20creating%20deployment|Q%20&%20Ans)


## Debugging Pods

### Logs :

Let us create new deployent

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl create deployment mongo-dep1 --image=mongo
deployment.apps/mongo-dep1 created

puppexuser@platform-devs-servers:~/k8s$ kubectl get deployments.apps 
NAME         READY   UP-TO-DATE   AVAILABLE   AGE
mongo-dep1   1/1     1            1           14s
nginx        1/1     1            1           5d19h
nginx-dep1   1/1     1            1           39m

puppexuser@platform-devs-servers:~/k8s$ kubectl get pods
NAME                          READY   STATUS    RESTARTS       AGE
mongo-dep1-5689ccfcdc-7z75n   1/1     Running   0              20s
```

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl logs mongo-dep1-5689ccfcdc-7z75n
{"t":{"$date":"2026-09-20T14:17:19.909+00:00"},"s":"I",  "c":"-",        "id":8991200, "ctx":"main","msg":"Shuffling initializers","attr":{"seed":3887128882}}
{"t":{"$date":"2026-09-20T14:17:19.922+00:00"},"s":"I",  "c":"CONTROL",  "id":97374,   "ctx":"main","msg":"Automatically disabling TLS 1.0 and TLS 1.1, to force-enable TLS 1.1 specify --sslDisabledProtocols 'TLS1_0'; to force-enable TLS 1.0 specify --sslDisabledProtocols 'none'"}
{"t":{"$date":"2026-09-20T14:17:19.929+00:00"},"s":"I",  "c":"CONTROL",  "id":10500903,"ctx":"main","msg":"Not initializing OpenTelemetry metrics"}
{"t":{"$date":"2026-09-20T14:17:19.930+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"AuthorizationRouter","numThreads":0,"minThreads":0,"maxThreads":1000000000}}
{"t":{"$date":"2026-09-20T14:17:19.932+00:00"},"s":"I",  "c":"NETWORK",  "id":4915701, "ctx":"main","msg":"Initialized wire specification","attr":{"spec":{"incomingExternalClient":{"minWireVersion":0,"maxWireVersion":28},"incomingInternalClient":{"minWireVersion":0,"maxWireVersion":28},"outgoing":{"minWireVersion":6,"maxWireVersion":28},"isInternalClient":true}}}
```


### `exec`:

```bash
 kubectl exec -it [pod name] -- bin/bash
```


```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl exec -it mongo-dep1-5689ccfcdc-7z75n -- bin/bash
root@mongo-dep1-5689ccfcdc-7z75n:/# ls
bin  boot  data  dev  docker-entrypoint-initdb.d  etc  home  js-yaml.js  lib  lib64  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var
```

## Delete Deployment 

`kubectl delete deployment [name]` :

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get deployments.apps 
NAME         READY   UP-TO-DATE   AVAILABLE   AGE
mongo-dep1   1/1     1            1           7m29s
nginx        1/1     1            1           5d20h
nginx-dep1   1/1     1            1           46m

puppexuser@platform-devs-servers:~/k8s$ kubectl get pods
NAME                          READY   STATUS    RESTARTS       AGE
mongo-dep1-5689ccfcdc-7z75n   1/1     Running   0              7m32s
nginx-7b8b87776c-dkd6g        1/1     Running   1 (5d2h ago)   5d20h
nginx-dep1-86f857cb88-jlb69   1/1     Running   0              28m
nginx-pod                     1/1     Running   1 (5d2h ago)   5d7h
node-lab                      1/1     Running   0              5d2h
```

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl delete deployments.apps nginx
deployment.apps "nginx" deleted from default namespace
puppexuser@platform-devs-servers:~/k8s$ kubectl get deployments.apps 
NAME         READY   UP-TO-DATE   AVAILABLE   AGE
mongo-dep1   1/1     1            1           9m17s
nginx-dep1   1/1     1            1           48m


puppexuser@platform-devs-servers:~/k8s$ kubectl get pods
NAME                          READY   STATUS    RESTARTS       AGE
mongo-dep1-5689ccfcdc-7z75n   1/1     Running   0              9m42s
nginx-dep1-86f857cb88-jlb69   1/1     Running   0              30m
nginx-pod                     1/1     Running   1 (5d2h ago)   5d7h
node-lab                      1/1     Running   0              5d2h
```

## Apply Configuration File

`kubectl apply -f [file name]`

Let us create a Configuration for deployment:


![IMG-20260920174030284](../../../../../Attachment/IMG-20260920174030284.yaml)


```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl apply -f  nginx-deployment.yaml 
deployment.apps/nginx-deployment created
puppexuser@platform-devs-servers:~/k8s$ kubectl get deployments.apps 
NAME               READY   UP-TO-DATE   AVAILABLE   AGE
mongo-dep1         1/1     1            1           30m
nginx-dep1         1/1     1            1           69m
nginx-deployment   1/1     1            1           7s

puppexuser@platform-devs-servers:~/k8s$ kubectl get pods
NAME                                READY   STATUS    RESTARTS       AGE
mongo-dep1-5689ccfcdc-7z75n         1/1     Running   0              31m
nginx-dep1-86f857cb88-jlb69         1/1     Running   0              52m
nginx-deployment-7bd4c77464-zxm9c   1/1     Running   0              46s


```

- by editing configuration file to make replica = 2 :
- k8s knows when to create or update deployment
```bash
puppexuser@platform-devs-servers:~/k8s$ vim nginx-deployment.yaml 

puppexuser@platform-devs-servers:~/k8s$ mv nginx-deployment.yam nginx-deployment.yaml

puppexuser@platform-devs-servers:~/k8s$ kubectl apply -f  nginx-deployment.yaml 
deployment.apps/nginx-deployment configured

puppexuser@platform-devs-servers:~/k8s$ kubectl get pods
NAME                                READY   STATUS    RESTARTS       AGE
mongo-dep1-5689ccfcdc-7z75n         1/1     Running   0              32m
nginx-dep1-86f857cb88-jlb69         1/1     Running   0              53m
nginx-deployment-7bd4c77464-48tqn   1/1     Running   0              4s
nginx-deployment-7bd4c77464-zxm9c   1/1     Running   0              2m9s
nginx-pod                           1/1     Running   1 (5d2h ago)   5d7h
node-lab                            1/1     Running   0              5d2h

puppexuser@platform-devs-servers:~/k8s$ kubectl get deployments.apps 
NAME               READY   UP-TO-DATE   AVAILABLE   AGE
mongo-dep1         1/1     1            1           32m
nginx-dep1         1/1     1            1           72m
nginx-deployment   2/2     2            2           2m18s
```

![IMG-20260920175545128](../../../../../Attachment/IMG-20260920175545128.png)



![IMG-20260920175631405](../../../../../Attachment/IMG-20260920175631405.png)

