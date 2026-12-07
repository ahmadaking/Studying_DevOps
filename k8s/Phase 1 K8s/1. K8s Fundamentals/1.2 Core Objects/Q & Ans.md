## 1. Pod vs ReplicaSet vs Deployment

These three are often misunderstood.  
- **Pod**   smallest execution unit that contains your running containers 
	The smallest deployable unit.  
	Runs one or more containers that share IP and storage.  
	Pods is abstraction layer in top of containers
	Pods are ephemeral, they can die anytime.  

- **ReplicaSet**  
Ensures a specified number of Pods are always running.  
If a Pod crashes, it recreates it automatically (self-healing).  

-  **Deployment** & **Statefulset**  a higher-level controller that manages those Pods automatically
	Manages ReplicaSets.  
	`Deployment` for stateLESS Apps
	`Deployment` is abstraction layer on top of pods ( a blueprint )
	Enables rolling updates, rollbacks, and controlled scaling.  
	Creates new ReplicaSets when you update your app version.
	`Statefulset` for stateFUL Apps of Databases
	Deploying `Statefulset` not easy
	Database are often hosted outside of k8s cluster
  
- **What actually happens during an update?  **

	When you change the image version:  
	• Deployment creates a new ReplicaSet  
	• Gradually scales up new Pods  
	• Scales down old Pods  
	• Keeps your app available during the transition  
  
That’s production-grade Kubernetes. If you’re deploying real applications, you almost always use Deployments, not Pods directly. Understand the control flow, and Kubernetes stops feeling complex.

![IMG-20260920145821169](../../../../../Attachment/IMG-20260920145821169.png)


![IMG-20260920154725298](../../../../../Attachment/IMG-20260920154725298.png)


### 1.2 Quick Comparison

| Feature                       | Pod (`kind: Pod`)                                                        | ReplicaSet (`kind: ReplicaSet`)                                                           | Deployment (`kind: Deployment`)                                   |
| ----------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| **What it is**                | The basic deployable unit containing **one or more containers**.         | A supervisor that ensures a specific **number of Pod replicas** are running.              | A manager that **automates the lifecycle** of Pods.               |
| **Resilience & Self-Healing** | ❌ **None.** If a naked Pod dies or its node crashes, it is gone forever. | **High.** Replaces failed Pods, but cannot self-heal if the ReplicaSet itself is deleted. | **High.** Automatically replaces failed Pods on healthy nodes.    |
| **Scaling**                   | ❌ **Manual.** You must manually spin up or delete individual Pods.       | **Automated.** Scales Pods up or down based on a `replicas` count.                        | **Automated.** Easily scales up or down using a `replicas` count. |
| **Updates & Rollbacks**       | ❌ Cannot perform rolling updates or roll back versions.                  | ❌ **No update logic.** Changing the image template will not update existing running Pods. | Supports seamless **rolling updates** and easy **rollbacks**.     |
| **Use Case**                  | Quick debugging, testing, or temporary one-off tasks.                    | Rarely created manually; used under the hood by Deployments.                              | **Production workloads** and stateless web applications.          |

---

### 1.3 Understanding the Hierarchy

When you create a Deployment, it doesn't run your application directly. Instead, it works through layers:

- **Deployment:** You define the _desired state_ (e.g., "I want 3 replicas of my web app running Nginx version 1.14"). [1](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), [2](https://www.youtube.com/watch?v=AHrCOYewD-M&t=30)

- **ReplicaSet:** The Deployment automatically creates a backend object called a ReplicaSet. The ReplicaSet's sole job is to make sure exactly 3 Pods are running at all times. [1](https://www.youtube.com/watch?v=BA4T8TvDMk8&t=3), [2](https://www.youtube.com/watch?v=AHrCOYewD-M&t=30)

- **Pods:** The ReplicaSet provisions and monitors the actual **Pods**, which inside carry the **Docker/container images** running your code. [1](https://medium.com/@jadhav.swatissj99/difference-between-container-pod-and-deployment-in-kubernetes-acfc9699623f), [2](https://www.youtube.com/watch?v=BA4T8TvDMk8&t=3)

### 1.3.4 The Command Line Difference

When using `kubectl`, you can interact with both objects differently:

- **To run a single temporary Pod (Imperative):**
```
kubectl run my-test-pod --image=nginx
```    

- **To create a managed Deployment (Imperative):**
```
kubectl create deployment my-web-app --image=nginx --replicas=3
```    

- **To safely deploy or update via a configuration file (Recommended / Declarative):**
```
kubectl apply -f deployment.yaml
```


If you are setting up an application for a live environment, you should **always use a Deployment** rather than creating Pods directly. [1](https://stackoverflow.com/questions/41325087/what-is-the-difference-between-a-pod-and-a-deployment), [2](https://blog.alphabravo.io/part-4-essential-kubernetes-concepts-pods-deployments-and-services/)

### 1.3.5 creating deployment

####  `kubectl create deployment nginx-dep1 --image=nginx`
- blueprint for creating pods
- most basic configuration for deployment (name and image to use)
- rest defaults


```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get deployments.apps 
NAME    READY   UP-TO-DATE   AVAILABLE   AGE
nginx   1/1     1            1           5d19h

puppexuser@platform-devs-servers:~/k8s$ kubectl create deployment nginx-dep1 --image=nginx 
deployment.apps/nginx-dep1 created

puppexuser@platform-devs-servers:~/k8s$ kubectl get deployments.apps 
NAME         READY   UP-TO-DATE   AVAILABLE   AGE
nginx        1/1     1            1           5d19h
nginx-dep1   1/1     1            1           8s


puppexuser@platform-devs-servers:~/k8s$ kubectl get pods 
NAME                          READY   STATUS    RESTARTS       AGE
nginx-7b8b87776c-dkd6g        1/1     Running   1 (5d1h ago)   5d19h
nginx-dep1-57bdc99f87-qnr5h   1/1     Running   0              22s
nginx-pod                     1/1     Running   1 (5d1h ago)   5d6h
node-lab                      1/1     Running   0              5d1h
```

#### `kubectl get replicaset`

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get replicasets.apps 
NAME                    DESIRED   CURRENT   READY   AGE
nginx-7b8b87776c        1         1         1       5d19h
nginx-dep1-57bdc99f87   1         1         1       3m55s
```


- Everything below Deployment is handled by k8s

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl edit deployments.apps nginx-dep1

```

this will open Auto-generated configuration file with default values, let's edit image version to be 1.16 :

```
# Please edit the object below. Lines beginning with a '#' will be ignored,
# and an empty file will abort the edit. If an error occurs while saving this file will be
# reopened with the relevant failures.
#
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    deployment.kubernetes.io/revision: "1"
  creationTimestamp: "2026-09-20T13:37:36Z"
  generation: 1
  labels:
    app: nginx-dep1
  name: nginx-dep1
  namespace: default
  resourceVersion: "458551"
  uid: 6a1de254-ce34-4ca8-8599-bf01aaae8c42
spec:
  progressDeadlineSeconds: 600
  replicas: 1
  revisionHistoryLimit: 10
  selector:
    matchLabels:
      app: nginx-dep1
  strategy:
    rollingUpdate:
      maxSurge: 25%
      maxUnavailable: 25%
    type: RollingUpdate
  template:
    metadata:
      labels:
        app: nginx-dep1
    spec:
      containers:
      - image: nginx
        imagePullPolicy: Always
        name: nginx
        resources: {}
        terminationMessagePath: /dev/termination-log
        terminationMessagePolicy: File
      dnsPolicy: ClusterFirst
      restartPolicy: Always
      schedulerName: default-scheduler
      securityContext: {}
      terminationGracePeriodSeconds: 30
status:
  availableReplicas: 1
  conditions:
  - lastTransitionTime: "2026-09-20T13:37:43Z"
    lastUpdateTime: "2026-09-20T13:37:43Z"
    message: Deployment has minimum availability.
    reason: MinimumReplicasAvailable
    status: "True"
    type: Available
  - lastTransitionTime: "2026-09-20T13:37:36Z"
    lastUpdateTime: "2026-09-20T13:37:43Z"
    message: ReplicaSet "nginx-dep1-57bdc99f87" has successfully progressed.
    reason: NewReplicaSetAvailable
    status: "True"
    type: Progressing
  observedGeneration: 1
  readyReplicas: 1
  replicas: 1
  terminatingReplicas: 0
  updatedReplicas: 1
```

OR , we can use **imperative command**: :

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl set image deployment/nginx-dep1 nginx=nginx:1.16
deployment.apps/nginx-dep1 image updated
```

```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get pod
NAME                          READY   STATUS              RESTARTS       AGE
nginx-dep1-6558b7dd7-zsjkp    1/1     Running             0              2m4s
nginx-dep1-86f857cb88-jlb69   0/1     ContainerCreating   0              2s

puppexuser@platform-devs-servers:~/k8s$ kubectl get pod
NAME                          READY   STATUS    RESTARTS       AGE
nginx-dep1-86f857cb88-jlb69   1/1     Running   0              35s


puppexuser@platform-devs-servers:~/k8s$  kubectl rollout status deployment/nginx-dep1
deployment "nginx-dep1" successfully rolled out
```

```bash
nginx=nginx:1.16
│     │
│     └── image
└──────── container name
```

يعني:

- `nginx-dep1` → اسم الـ Deployment
- `nginx` → اسم الـ container داخل الـ Deployment
- `nginx:1.16` → الـ image الجديدة



**ملاحظة تعليمية مهمة:**  
الأمر `kubectl set image` هو في الحقيقة shortcut لتعديل:

```
spec:
  template:
    spec:
      containers:
      - name: nginx
        image: nginx:1.16
```

وتغيير الـ `Pod Template` في Deployment سيؤدي إلى إنشاء **ReplicaSet جديد** ثم Kubernetes يعمل **rolling update** للـ Pods. ده بالضبط المفهوم الذي نريد ربطه الآن بـ Deployment → ReplicaSet → Pod.


- Old replicaset has no pods on it:
```bash
puppexuser@platform-devs-servers:~/k8s$ kubectl get replicasets.apps 
NAME                    DESIRED   CURRENT   READY   AGE
nginx-7b8b87776c        1         1         1       5d19h
nginx-dep1-57bdc99f87   0         0         0       27m
nginx-dep1-6558b7dd7    0         0         0       11m
nginx-dep1-86f857cb88   1         1         1       9m3s
```