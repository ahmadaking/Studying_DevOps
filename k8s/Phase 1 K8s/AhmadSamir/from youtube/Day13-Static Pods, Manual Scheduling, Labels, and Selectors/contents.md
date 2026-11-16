Let's start your Kubernetes journey together! TIMESTAMP [0:00:00](https://www.youtube.com/watch?v=6eGf7_VSbrQ\&list=PLl4APkPHzsUUOkOv3i62UidrLmSB8DcGC\&index=14) - Scheduler Intro [0:04:21](https://www.youtube.com/watch?v=6eGf7_VSbrQ\&list=PLl4APkPHzsUUOkOv3i62UidrLmSB8DcGC\&index=14\&t=261s) - Introduction to Static PODs [0:05:08](https://www.youtube.com/watch?v=6eGf7_VSbrQ\&list=PLl4APkPHzsUUOkOv3i62UidrLmSB8DcGC\&index=14\&t=308s) - Static pods demo [0:13:50](https://www.youtube.com/watch?v=6eGf7_VSbrQ\&list=PLl4APkPHzsUUOkOv3i62UidrLmSB8DcGC\&index=14\&t=830s\&pp=0gcJCWMAwfN6Pr3D) - Scheduling the pods [0:21:10](https://www.youtube.com/watch?v=6eGf7_VSbrQ\&list=PLl4APkPHzsUUOkOv3i62UidrLmSB8DcGC\&index=14\&t=1270s) - Labels and Selectors [0:27:03](https://www.youtube.com/watch?v=6eGf7_VSbrQ\&list=PLl4APkPHzsUUOkOv3i62UidrLmSB8DcGC\&index=14\&t=1623s) - Namespaces

# Kubernetes Scheduler

In Kubernetes, *scheduling* refers to making sure that [Pods](https://kubernetes.io/docs/concepts/workloads/pods/) are matched to [Nodes](https://kubernetes.io/docs/concepts/architecture/nodes/) so that [Kubelet](https://kubernetes.io/docs/reference/command-line-tools-reference/kubelet) can run them.

## Scheduling overview[](https://kubernetes.io/docs/concepts/scheduling-eviction/kube-scheduler/#scheduling)

A scheduler watches for newly created Pods that have no Node assigned. For every Pod that the scheduler discovers, the scheduler becomes responsible for finding the best Node for that Pod to run on. The scheduler reaches this placement decision taking into account the scheduling principles described below.

If you want to understand why Pods are placed onto a particular Node, or if you're planning to implement a custom scheduler yourself, this page will help you learn about scheduling.

## kube-scheduler[](https://kubernetes.io/docs/concepts/scheduling-eviction/kube-scheduler/#kube-scheduler)

[kube-scheduler](https://kubernetes.io/docs/reference/command-line-tools-reference/kube-scheduler/) is the default scheduler for Kubernetes and runs as part of the [control plane](https://kubernetes.io/docs/reference/glossary/?all=true#term-control-plane). kube-scheduler is designed so that, if you want and need to, you can write your own scheduling component and use that instead.

Kube-scheduler selects an optimal node to run newly created or not yet scheduled (unscheduled) pods. Since containers in pods - and pods themselves - can have different requirements, the scheduler filters out any nodes that don't meet a Pod's specific scheduling needs. Alternatively, the API lets you specify a node for a Pod when you create it, but this is unusual and is only done in special cases.

In a cluster, Nodes that meet the scheduling requirements for a Pod are called **feasible** nodes. If none of the nodes are suitable, the pod remains unscheduled until the scheduler is able to place it.

The scheduler finds feasible Nodes for a Pod and then runs a set of functions to score the feasible Nodes and picks a Node with the highest score among the feasible ones to run the Pod. The scheduler then notifies the API server about this decision in a process called **binding**.

Factors that need to be taken into account for scheduling decisions include individual and collective:
\- resource requirements,
\- hardware / software / policy constraints,
\- affinity and anti-affinity specifications,
\- data locality,
\- inter-workload interference,
and so on.

### Node selection in kube-scheduler[](https://kubernetes.io/docs/concepts/scheduling-eviction/kube-scheduler/#kube-scheduler-implementation)

kube-scheduler selects a node for the pod in a 2-step operation:

1. Filtering
2. Scoring

# Static Pods

*Static Pods* are managed directly by the kubelet daemon on a specific node, without the [API server](https://kubernetes.io/docs/concepts/architecture/#kube-apiserver) observing them. Unlike Pods that are managed by the control plane (for example, a [Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)), the kubelet watches each static Pod and restarts it if it fails.

Static Pods are always bound to one [kubelet](https://kubernetes.io/docs/reference/command-line-tools-reference/kubelet) on a specific node.

The main use for static Pods is to run a self-hosted control plane: in other words, using the kubelet to supervise the individual [control plane components](https://kubernetes.io/docs/concepts/overview/components/#control-plane-components). For example, [kubeadm](https://kubernetes.io/docs/reference/setup-tools/kubeadm/) uses static Pods to run `kube-apiserver`, `kube-controller-manager`, `kube-scheduler`, and `etcd` on control plane nodes.

#### Note:

If your cluster runs control plane components as Pods, they are likely static Pods. You can recognize their mirror Pods in the `kube-system` namespace by the `kubernetes.io/config.mirror` annotation.
