# 8 Different Types of Kubernetes Deployment Strategies

![8 Different Types of Kubernetes Deployment Strategies](https://spacelift.io/_next/image?url=https%3A%2F%2Fsecure.gravatar.com%2Favatar%2Ffdec2516452c20f52419d0d4c7215c33dbb89a1442c71a1870509965c20380a7%3Fs%3D96%26d%3Dmm%26r%3Dg&w=96&q=75)

[Jack Roper](https://spacelift.io/blog/author/jackr)

Updated 26 Jan 2026·11 min read

![Kubernetes Deployment Strategies](https://spacelift.io/_next/image?url=https%3A%2F%2Fspacelift.io%2Fwp-content%2Fuploads%2F2022%2F08%2F85.kubernetes-deployment-strategies.png&w=3840&q=75)

- [1](https://twitter.com/intent/tweet?text=8%20Different%20Types%20of%20Kubernetes%20Deployment%20Strategies&tw_p=tweetbutton&url=https%3A%2F%2Fspacelift.io%2Fblog%2Fkubernetes-deployment-strategies)
- [2](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fspacelift.io%2Fblog%2Fkubernetes-deployment-strategies)
- [3](https://news.ycombinator.com/submitlink?u=https%3A%2F%2Fspacelift.io%2Fblog%2Fkubernetes-deployment-strategies&t=8%20Different%20Types%20of%20Kubernetes%20Deployment%20Strategies)
- [4](https://reddit.com/submit?url=https%3A%2F%2Fspacelift.io%2Fblog%2Fkubernetes-deployment-strategies&title=8%20Different%20Types%20of%20Kubernetes%20Deployment%20Strategies)

### Table of contents

- [What is a Kubernetes Deployment Strategy?](https://spacelift.io/blog/kubernetes-deployment-strategies#what-is-a-kubernetes-deployment-strategy)
- [1. Recreate Deployment](https://spacelift.io/blog/kubernetes-deployment-strategies#1-recreate-deployment)
- [2. Rolling Update](https://spacelift.io/blog/kubernetes-deployment-strategies#2-rolling-update)
- [3. Ramped Slow Rollout](https://spacelift.io/blog/kubernetes-deployment-strategies#3-ramped-slow-rollout)
- [4. Blue/Green Deployment](https://spacelift.io/blog/kubernetes-deployment-strategies#4-bluegreen-deployment)
- [5. Best-Effort Controlled Rollout](https://spacelift.io/blog/kubernetes-deployment-strategies#5-besteffort-controlled-rollout)
- [6. Shadow Deployment](https://spacelift.io/blog/kubernetes-deployment-strategies#6-shadow-deployment)
- [7. Canary Deployments](https://spacelift.io/blog/kubernetes-deployment-strategies#7-canary-deployments)
- [8. A/B Testing](https://spacelift.io/blog/kubernetes-deployment-strategies#8-ab-testing)
- [Key Points](https://spacelift.io/blog/kubernetes-deployment-strategies#key-points)

In this post, we will delve into Kubernetes (K8s) deployment concepts and some common strategies, looking at the advantages and disadvantages of each. A suitable deployment strategy enables you to minimize downtime, enhance your customer experience, and increase reliability when releasing your application.

Kubernetes offers two built-in Deployment strategies (Recreate and RollingUpdate). On top of these, platform and SRE teams commonly implement advanced deployment _patterns_ such as Blue/Green, Canary, Shadow, and A/B testing using service meshes, gateways, and progressive delivery controllers.

## What is a Kubernetes Deployment Strategy?

A Kubernetes Deployment is a declarative statement usually configured in a YAML file that defines the application lifecycle and how updates to that application should be applied.

**Deployment strategies** control the behavior of Pod replacement when a new version of an application is released to ensure availability and minimal disruption. Kubernetes offers eight built-in strategies to manage how and when old Pods are replaced with new ones during updates. Each strategy addresses different business needs: **high availability**, **risk mitigation**, or **testing**. For example, RollingUpdate is ideal for production services requiring continuous uptime.

### Types of Kubernetes Deployment Strategies

When deploying your applications to a [K8s cluster](https://spacelift.io/blog/kubernetes-cluster), your chosen **deployment strategy** will determine how those applications are updated to a newer version from an older one. Some strategies will involve downtime. Some will introduce testing concepts and enable user analysis. There are two basic commonly used K8s deployment strategies we will look at in this post:

- **Recreate**: Shuts down all existing Pods before starting new ones. Simple but causes downtime
- **Rolling Update (default)**: Gradually replaces old Pods with new ones, minimizing downtime  
    

The following strategies are considered “***Advanced deployment strategies***” because the flow of traffic can be controlled in various ways:

- **Blue/Green**: Deploys a new version (green) alongside the current (blue), then switches traffic once stable
- **Canary**: Sends a small percentage of traffic to the new version, gradually increasing after validation
- **A/B Testing**: Routes traffic to different versions based on specific user segments or rules
- **Ramped Slow Rollout** ==طرح تدريجي متصاعد==: Slowly increases the number of Pods with the new version over time
- **Shadow Deployment**: Clones live traffic to a new version for testing without affecting users
- **Best-Effort Controlled Rollout:** Attempts gradual rollout with intelligent backoff or analysis. It is not natively built into Kubernetes, but can be orchestrated using tools like Argo Rollouts or Flagger with metrics-based decision-making.

The default deployment strategy in Kubernetes is RollingUpdate. For workloads requiring zero downtime and version control, RollingUpdate is the most suitable default approach. However, there are certain use cases when this may not be appropriate.

The table below summarizes the differences between the eight Kubernetes deployment strategies:

|   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
|**Deployment strategy**|**Traffic shift model**|**Downtime risk**|**Rollback effort**|**Typical K8s primitives / tools**|**Ideal use cases**|**Key caveats**|
|**Recreate**|**Cut‑then‑start** – old Pods killed, then new Pods created|High (complete outage)|Very easy (just redeploy old image)|`Deployment` with `strategy.type: Recreate`|Quick lab environments; state‑reset migrations|Outage; fails health checks; hurts SLAs|
|**Rolling update**|**Gradual replace** – new Pods added while old drain|Low (configurable)|Easy (roll back rev)|Default `Deployment` (RollingUpdate, maxSurge, maxUnavailable)|Standard production updates|Can mask errors until high % shipped; slower overall|
|**Ramped / Slow rollout**|Same as Rolling, but **intentionally throttled & gated** with pauses|Very low|Easy|`kubectl rollout pause/resume`, Argo Rollouts “manual pause”, GitOps gates|Mission‑critical apps where metrics must be checked between waves|Ops overhead; requires release engineer on duty|
|**Blue‑green**|**All‑at‑once traffic switch** between two identical fleets|Zero (if switch passes readiness)|Instant (DNS/service switch back)|Two `Deployments` + two Services; swap selector or use `Service` label update / Ingress weight 0→1|Major version jumps, DB schema swaps, compliance constraints|Doubles infra cost; stale “green” environment if not cleaned|
|**Best‑effort  controlled rollout**|Rolling with **aggressive** `maxSurge + maxUnavailable` (e.g., 100%/100%)|Moderate (brief blips possible)|Easy|Plain `Deployment`; surge/unavailable tuned for speed|Large stateless fleets where _speed_ > strict uptime|May violate SLO if replicas drop below load peak|
|**Shadow deployment**|**Mirrored requests** – new version gets copy of prod traffic, but responses aren’t served|Zero (users never see shadow)|None (nothing live)|Service mesh (Istio `TrafficMirroring`), Envoy filters, Telepresence|Perf/regression testing with prod‑like load; ML model validation|Double compute cost; must scrub PII in mirrored payloads|
|**Canary**|**Progressive % traffic** to new Pods (e.g., 1%→10%→25%→100%)|Very low|Very easy (shift weight back)|Argo Rollouts, Flagger, Istio `VirtualService` weights|Feature launches, config changes, error‑budget‑aware orgs|Needs metrics & alerting to automate promotion/abort|
|**A/B testing**|Traffic split by **user/context attributes** (headers, cookies, segments)|Very low|Moderate (need to retire user cohorts)|Service mesh or API‑gateway routing rules; Feature‑flag platforms|UX experiments, pricing/tests, ML model comparison|Requires analytics pipeline; can leak state between variants|

Let’s discuss each in more detail!

All of these strategies work best when they’re expressed as code and rolled out consistently across environments. That’s exactly what a **GitOps** workflow with **Spacelift** gives you: Kubernetes manifests (or Helm/Kustomize configs) live in Git, and Spacelift keeps your clusters in sync with what’s in the repo using Kubernetes Stacks and [policy-driven automation](https://docs.spacelift.io/concepts/policy/).

If you want to learn more about Spacelift, [create a free account today](https://spacelift.io/free-trial) or [book a demo with one of our engineers](https://spacelift.io/schedule-demo).

## 1. Recreate Deployment

Recreating Deployment terminates all the pods and replaces them with the new version. This can be useful in situations where an old and new version of the application cannot run at the same time. The amount of downtime incurred using this strategy will depend on how long the application takes to shut down and start back up. The application state is entirely renewed since they are completely replaced.

An example Spec: section in the manifest file could look like this:

```bash
spec:
  replicas: 10
  strategy:
    type: Recreate
```

## 2. Rolling Update

Rolling deployments are the default K8S offering designed to reduce downtime to the cluster. A rolling deployment replaces pods running the old version of the application with the new version without downtime.

To achieve this, Readiness probes are used:

- **Readiness** probes monitor when the application becomes available. If the probes fail, no traffic will be sent to the pod. These are used when an app needs to perform certain initialization steps before it becomes ready. An application may also become overloaded with traffic and cause the probe to fail, preventing more traffic from being sent to it and allowing it to recover.

Once the readiness probe detects the new version of the application is available, the old version of the application is removed. If there is a problem, the rollout can be stopped and rolled back to the previous version, avoiding downtime across the entire cluster. Because each pod is replaced one by one, deployments can take time for larger clusters. If a new deployment is triggered before another has finished, the version is updated to the version specified in the new deployment, and the previous deployment version is disregarded where it has not yet been applied.

A rolling deployment is **triggered when** something in the pod spec is changed, such as when the image, environment, or label of a pod is updated. A pod image can be updated using the command `kubectl set image`.

The spec: -> strategy: section of the manifest file can be used to refine the deployment by making use of two optional parameters — `maxSurge` and `maxUnavailable`. Both can be specified using a percentage or absolute number. A percentage figure should be used when Horizontal Pod Autoscaling is used.

- **MaxSurge** specifies the maximum number of pods the Deployment is allowed to create at one time.
- **MaxUnavailable** specifies the maximum number of pods that are allowed to be unavailable during the rollout.

For example, the configuration below would specify a requirement for 10 replicas, with a maximum of 3 being created at any one time, allowing for 1 to be unavailable during the rollout:

```bash
spec:
  replicas: 10
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 3
      maxUnavailable: 1
```

**Read more:** [Kubernetes Rolling Updates for Reliable Deployments](https://spacelift.io/blog/kubernetes-rolling-update)

## 3. Ramped Slow Rollout ==طرح تدريجي متصاعد==

Ramped Slow Rollout means the new version is rolled out slowly, creating new replicas replacing the old ones. This is also another term for a Canary deployment that we discuss later in the article.

💡 You might also like:

- [How to Provision Kubernetes Cluster with Spacelift and Terraform](https://spacelift.io/blog/provision-kubernetes-cluster-terraform-spacelift)
- [15 Kubernetes Best Practices to Follow](https://spacelift.io/blog/kubernetes-best-practices)
- [Top Most Useful CI/CD Tools for DevOps](https://spacelift.io/blog/ci-cd-tools)

## 4. Blue/Green Deployment

A [blue-green deployment](https://spacelift.io/blog/blue-green-deployment-kubernetes) involves deploying the new application version (green) alongside the old one (blue). A [load balancer](https://spacelift.io/blog/kubernetes-load-balancer) in the form of the service selector object is used to direct the traffic to the new application (green) instead of the old one when it has been tested and verified. Blue/Green deployments can prove costly as twice the amount of application resources need to be stood up during the deployment period.

To enable this, we set up a service sitting in front of the deployments. For example, the service selector section of the manifest file for the blue deployment for an app called web-app with v1.0.0 could look like the below:

```hcl
kind: Service
metadata:
 name: web-app-01
 labels:
   app: web-app
selector:
   app: web-app
   version: v1.0.0
```

And the deployment for the blue web app:

```bash
kind: Deployment
metadata:
  name: web-app-01
spec:
  template:
        metadata:
           labels:
             app: web-app
             version: "v1.0.0"
```

When we want to direct traffic to the new (green) version of the app, we update the manifest to point to the new version, v2.0.0.

```bash
kind: Service
metadata:
 name: web-app-02
 labels:
   app: web-app
selector:
   app: web-app
   version: v2.0.0
```

The deployment for the green app:

```bash
kind: Deployment
metadata:
  name: web-app-02
spec:
  template:
        metadata:
           labels:
             app: web-app
             version: "v2.0.0"
```

**Read more:** [Blue/Green Deployments With Terraform & Kubernetes](https://spacelift.io/blog/terraform-blue-green-deployment)

## 5. Best-Effort Controlled Rollout

Blue / green deployments may also be referred to as ‘best-effort controlled rollouts’ — again, with the focus on updating your application or microservices with a focus on minimizing downtime and ensuring that the application remains available as much as possible during the deployment process.

## 6. Shadow Deployment

Canary or ‘Ramped slow rollout’ strategies are sometimes used interchangeably with the term ‘Shadow Deployment’.

A Shadow Deployment is a strategy where a new version of an application is deployed alongside the existing production version, primarily for monitoring and testing purposes. User traffic is not actively routed to the new version in a shadow deployment.

## 7. Canary Deployments

A Canary deployment can be used to let a subset of the users test a new version of the application or when you are not fully confident about the new version’s functionality. This involves deploying a new version of the application alongside the old one, with the old version of the application serving most users and the newer version serving a small pool of test users. The new deployment is rolled out to more users if it is successful.

For example, in a [K8s cluster](https://spacelift.io/blog/provision-kubernetes-cluster-terraform-spacelift) with 100 running pods, 95 could be running v1.0.0 of the application, with 5 running the new v2.0.0 of the application. 95% of the users will be routed to the old version, and 5% will be routed to the new version. For this, we use 2 deployments side-by-side that can be scaled separately.

The spec section of the old application manifest would look like the following:

```bash
spec:
  replicas: 95
```

And the new application manifest:

```bash
spec:
  replicas: 5
```

In the example above, it might be impractical and costly to run 100 pods. A better way to achieve this is to use a load balancer such as [NGINX](https://www.nginx.com/), [HAProxy](http://www.haproxy.org/), or [Traefik](https://traefik.io/), or a [service mesh](https://spacelift.io/blog/what-is-a-service-mesh) like [Istio](https://istio.io/), [Hashicorps Consul](https://www.consul.io/), or [Linkrd](https://linkerd.io/).

For painless and efficient maintenance of your K8s clusters, follow these [15 Kubernetes Best Practices](https://spacelift.io/blog/kubernetes-best-practices).

## 8. A/B Testing

Similar to a Canary deployment, using an A/B deployment, you can target a given subsection of users based on some target parameters (usually the HTTP headers or a cookie), as well as distribute traffic amongst versions based on weight. This technique is widely used to test the conversion of a given feature, and then the version that converts the most is rolled out.

This approach is usually taken based on data collected on user behavior and can be used to make better business decisions. Users are usually uninformed of the new features during the A/B testing period, so true testing can be done, and experiences between the users using the old version and those using the new version can be compared. Rollouts can be slower using A/B deployments due to the additional testing period and analysis of the user experience.

A/B deployments can be automated using [Istio](https://istio.io/) and [Flagger](https://flagger.app/), check out the [tutorial here](https://docs.flagger.app/tutorials/istio-ab-testing) for more information on how to set it up.

## Key Points

In this article, we discussed eight common K8s deployment strategies. Having an understanding of how these can be used, the [Kubernetes tools](https://spacelift.io/blog/kubernetes-tools) that can be used to enable each of them, and the advantages and disadvantages of each is key when deciding how to deploy or upgrade your application to a newer version. Choosing the right strategy for your business needs can help reduce downtime, enable testing and improve the customer feedback loop enabling your team to develop a better product over time.