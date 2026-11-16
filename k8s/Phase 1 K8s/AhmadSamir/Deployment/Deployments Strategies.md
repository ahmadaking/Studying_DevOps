# 1. Rolling Update (Default Strategy)

This strategy **gradually replaces old pods with new ones** in a phased manner. Kubernetes ensures service availability by checking readiness probes before terminating old instances. [1](https://launchdarkly.com/blog/kubernetes-deployment-strategies/), [2](https://www.geeksforgeeks.org/devops/what-are-the-kubernetes-deployment-stratagies/), [3](https://www.youtube.com/watch?v=9Irvo1ptD4A)

- ****Phased Replacement:**** Gradually replaces old pods with new ones in small batches, ensuring a minimum number of instances are always available to serve traffic.
- ****Zero Downtime:**** By keeping the service active throughout the transition, it maintains continuous availability and avoids the "blackout" period seen in Recreate deployments.
- ****Version Coexistence:**** During the update window, both the old and new versions run simultaneously, requiring the application to be backward compatible with databases and APIs.
- ****Resource Efficient:**** Updates occur within the existing infrastructure capacity (or with a small temporary "surge"), making it more cost-effective than Blue/Green deployments.
- **Key Controls:**
    - `maxSurge`: How many pods (number or percentage) can be created *above* the desired replica count during the update.
    - `maxUnavailable`: The maximum number of pods (number or percentage) that can be unavailable during the rollout. [1](https://auth0.com/blog/deployment-strategies-in-kubernetes/)
- **Best For:** Standard *stateless* web applications where old and new versions can safely coexist. [1](https://www.ibm.com/think/insights/kubernetes-deployment), [2](https://medium.com/@shivasingh.1dev/kubernetes-deployment-strategies-explained-with-hands-on-examples-2c120c191426)
 The following YAML can be used to implement this kind of deployment:

```bash
apiVersion: apps/v1  
kind: Deployment  
metadata:  
  name: my-app  
spec:  
  replicas: 3  
  strategy:  
    type: RollingUpdate  
    rollingUpdate:  
      maxSurge: 1  
      maxUnavailable: 1  
  selector:  
    matchLabels:  
      app: my-app  
  template:  
    metadata:  
      labels:  
        app: my-app  
    spec:  
      containers:  
      - name: my-app-container  
        image: my-image:latest
```

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Deployment/Screenshot 2026-10-14 at 6.55.40 PM.png]]

# 2. Recreate Deployment Strategy

- ****Complete Replacement:**** Terminates all existing pods of the old version simultaneously before starting any pods of the new version.
- ****Service Downtime:**** Guaranteed period of downtime occurs between the deletion of old instances and the readiness of new ones, as no pods are available to serve traffic.
- ****State Consistency:**** Ideal for applications that do not support multiple versions running at once or require exclusive access to a database or persistent volume.
- ****Simplicity:**** The most straightforward strategy to manage, as it avoids the complexity of backward compatibility or traffic splitting between different versions.


![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Deployment/Screenshot 2026-10-14 at 6.58.02 PM.png]]

The following YAML can be used to implement this kind of deployment:

```bash
apiVersion: apps/v1  
kind: Deployment  
metadata:  
  name: my-app  
spec:  
  replicas: 3  
  strategy:  
    type: Recreate  
  selector:  
    matchLabels:  
      app: my-app  
  template:  
    metadata:  
      labels:  
        app: my-app  
    spec:  
      containers:  
      - name: my-app-container  
        image: my-image:latest
```

# 3. Canary Deployment Strategy

- ***Incremental Risk:*** Introduces the new version to a small percentage of users (e.g., 5%) to validate stability before a wider rollout.
- ***Metric-Based Promotion:*** Traffic increases only if specific KPIs (latency, error rates) remain healthy on the "canary" instance.
- **Granular Routing:*** ==التوجيه الدقيق== Often managed via a service mesh (like Istio) to split traffic based on percentages or specific user attributes.
- **Small Blast Radius:** Limits the impact of a failed release to a tiny fraction of the user base.

![[Screenshot 2026-10-14 at 7.05.20 PM.png]]