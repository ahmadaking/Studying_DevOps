# Calico Architecture & Components

----
---
---

## **مراجع رسمية للمراجعة**

الوثيقة مبنية على توثيق Calico Open Source 3.33، ودي أهم الصفحات اللي ترجع لها لما تحب تتعمق:

1. [Component Architecture](https://docs.tigera.io/calico/latest/reference/architecture/overview?utm_source=chatgpt.com) — شرح Felix وBIRD وTypha وCNI وIPAM والـ Controllers.
    
    Calico Documentation
    
2. [Kubernetes Controllers](https://docs.tigera.io/calico/latest/reference/kube-controllers/configuration?utm_source=chatgpt.com) — تفاصيل الـ Controllers ووظائفها.
    
    Calico Documentation
    
3. [Tigera Operator API](https://docs.tigera.io/calico/latest/reference/installation/api/?utm_source=chatgpt.com) — طريقة إدارة الـ Installation والـ Components.
    
    Calico Documentation
    

**نصيحتي في المذاكرة:** ركّز على فهم رحلة إنشاء Pod من لحظة الـ Scheduling لحد ما يحصل له IP ويتصل بباقي الـ Pods، وبعدها افهم إزاي Felix يطبق NetworkPolicy. لو فهمت الرحلتين دول، هتكون فاهم الجزء الأهم من Calico عمليًا، مش مجرد حافظ أسماء الـ Pods.


----
----
---


## Understanding the Role of Each Calico Component

**Environment:** Kubernetes on kind  
**Calico Version:** v3.33.0  
**Installation Method:** Tigera Operator  
**Namespace:** `calico-system`

---

# Calico Architecture Overview

Calico is a Kubernetes networking solution that provides:

1. Pod-to-Pod networking.
    
2. IP address allocation for Pods.
    
3. Network routing between Kubernetes nodes.
    
4. Network Policy enforcement.
    
5. Network visibility and troubleshooting capabilities.
    

Calico consists of multiple components that work together.

We can logically divide them into four groups:

|Group|Responsibility|
|---|---|
|Node Networking|Provides connectivity and enforces network policies|
|Control Plane|Manages network configuration and cluster state|
|Installation & Management|Installs and maintains Calico components|
|Network Visibility|Provides network flow monitoring and visualization|

## High-level architecture

```mermaid
flowchart TB
    K8S["Kubernetes API Server / CRDs"]

    subgraph Management["Management Layer"]
        OP["Tigera Operator"]
        WH["Calico Webhooks"]
        KC["Calico Kube Controllers"]
    end

    subgraph Node1["Kubernetes Node"]
        CNI["Calico CNI + IPAM"]
        FELIX["Felix"]
        DP["Linux Data Plane"]
        BIRD["BIRD / BGP"]
    end

    subgraph Scaling["Scaling Layer"]
        TYPHA["Typha"]
    end

    subgraph Visibility["Visibility Layer"]
        GOLD["Goldmane"]
        WHISKER["Whisker"]
    end

    K8S --> OP
    K8S --> KC
    K8S --> WH

    OP --> Node1
    K8S --> CNI
    CNI --> DP
    K8S --> TYPHA
    TYPHA --> FELIX
    FELIX --> DP
    FELIX --> BIRD
    FELIX --> GOLD
    GOLD --> WHISKER
```

_Conceptual architecture; not every component is required for basic networking._

See more: [[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/from youtube/Day26-Network_Policies/Calico High-Level Architecture|Calico High-Level Architecture]]

---

# Node Networking Components

These components are responsible for providing actual network connectivity and enforcing network policies.

## calico-node

**Type:** DaemonSet  
**Namespace:** `calico-system`  
**Deployment:** One Pod per Kubernetes node.

The `calico-node` Pod is one of the most important components in Calico.

It runs on every node and provides the node-level networking functionality.

Its responsibilities include:

- Running Felix.
    
- Managing node networking configuration.
    
- Installing and configuring CNI components.
    
- Managing routing and network policy functionality.
    
- Running BGP-related components when the selected networking backend requires them.
    

Think of `calico-node` as the main networking agent deployed on every Kubernetes node.

Check it:

```
kubectl get daemonset -n calico-system
```

```
NAME              DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR            AGE
calico-node       3         3         3       3            3           kubernetes.io/os=linux   2d12h
csi-node-driver   3         3         3       3            3           kubernetes.io/os=linux   2d12h
```

```
kubectl get pods -n calico-system -o wide
```

```
NAME                                       READY   STATUS    RESTARTS      AGE     IP NODE                    NOMINATED NODE   READINESS GATES
calico-kube-controllers-57d877d85d-4nfw4   1/1     Running   1 (52m ago)   2d12h   192.168.143.10 cka-new-worker2         <none>           <none>
calico-node-66dsx                          1/1     Running   1 (52m ago)   2d12h   172.18.0.4 cka-new-worker2         <none>           <none>
calico-node-7kflq                          1/1     Running   1 (52m ago)   2d12h   172.18.0.5 cka-new-control-plane   <none>           <none>
calico-node-jtwqc                          1/1     Running   2 (51m ago)   2d12h   172.18.0.8 cka-new-worker          <none>           <none>
calico-typha-54fb64fb9f-tqglf              1/1     Running   1 (52m ago)   2d12h   172.18.0.8 cka-new-worker          <none>           <none>
calico-typha-54fb64fb9f-xpxp2              1/1     Running   1 (52m ago)   2d12h   172.18.0.4 cka-new-worker2         <none>           <none>
calico-webhooks-7d655bcb48-2b7cp           1/1     Running   1 (52m ago)   2d12h   192.168.143.12 cka-new-worker2         <none>           <none>
calico-webhooks-7d655bcb48-565jf           1/1     Running   1 (52m ago)   2d12h   192.168.143.15 cka-new-worker2         <none>           <none>
csi-node-driver-g6mng                      2/2     Running   2 (52m ago)   2d12h   192.168.143.17 cka-new-worker2         <none>           <none>
csi-node-driver-mkgpk                      2/2     Running   2 (52m ago)   2d12h   192.168.58.2 cka-new-control-plane   <none>           <none>
csi-node-driver-mswg9                      2/2     Running   2 (52m ago)   2d12h   192.168.217.130 cka-new-worker          <none>           <none>
goldmane-7c87b647d7-5nl6m                  1/1     Running   1 (52m ago)   2d12h   192.168.143.11 cka-new-worker2         <none>           <none>
whisker-5cd55cd8d6-rw685                   2/2     Running   2 (52m ago)   2d12h   192.168.143.16 cka-new-worker2         <none>           <none>
```

**Important:** `calico-node` is a container that bundles multiple internal components. It is not a synonym for Felix.

## Felix

**Type:** Per-node networking agent  
**Runs inside:** `calico-node`

Felix is the core networking and policy enforcement agent in Calico.

Its primary responsibility is to translate Calico's desired network configuration into actual configuration on the Linux host.

### Main responsibilities

**1. Route Programming**

Felix configures routes in the Linux kernel routing table.

These routes tell the operating system where to send packets destined for different Pod networks.

**2. Network Policy Enforcement**

Felix programs firewall rules and other data-plane mechanisms to enforce Network Policies.

Depending on the configured data plane, this may use:

- iptables
    
- nftables
    
- eBPF
    

**3. Interface Management**

Felix manages network interfaces associated with Calico workloads and configures the required host networking behavior.

**4. Health Reporting**

Felix reports networking status and configuration errors.

### Example

Suppose we have:

- Pod A: `192.168.1.10`
    
- Pod B: `192.168.2.20`
    

A Network Policy denies traffic from Pod A to Pod B.

Felix is responsible for programming the appropriate rules into the data plane so that the traffic is blocked.

**Remember:**

Felix = Networking configuration + Routing + Network Policy enforcement.

## Calico CNI Plugin

**Type:** CNI executable installed on every node  
**Execution:** Invoked by kubelet during Pod network setup.

CNI stands for Container Network Interface.

It is a specification that defines how container runtimes and networking plugins interact.

When Kubernetes creates a Pod, the container runtime invokes the configured CNI plugin to configure the Pod's network.

Calico CNI is responsible for:

- Creating and configuring the Pod's network interface.
    
- Connecting the Pod to the node's networking infrastructure.
    
- Assigning the Pod an IP address through the configured IPAM plugin.
    
- Configuring the required routes and network setup.
    

### What happens when a Pod is created?

1. Kubernetes schedules the Pod to a node.
    
2. Kubelet asks the container runtime to create the Pod sandbox.
    
3. The container runtime invokes the configured CNI plugin.
    
4. Calico CNI configures the Pod network.
    
5. The Pod receives an IP address.
    
6. The Pod becomes ready once its containers and other readiness conditions are satisfied.
    

### Important distinction

The Calico CNI plugin is not necessarily deployed as a continuously running Pod.

It is installed as an executable on each node and invoked when network setup is required.

Inspect the Calico node installation:

```
kubectl describe pod <calico-node-pod> -n calico-system
```

Look at the init containers responsible for installing the CNI binaries and configuration.

## Calico IPAM

**Full name:** IP Address Management  
**Type:** CNI IPAM plugin.

IPAM is responsible for allocating and managing IP addresses for Kubernetes Pods.

Calico IPAM uses Calico IP pools and IPAM blocks to manage address allocation.

### Example

Suppose the cluster Pod CIDR is:

```
192.168.0.0/16
```

Calico can allocate IP address blocks to individual nodes.

For example:

|Node|Pod CIDR|
|---|---|
|Control Plane|`192.168.0.0/24`|
|Worker 1|`192.168.2.0/24`|
|Worker 2|`192.168.1.0/24`|

When a new Pod is created, Calico IPAM allocates an available IP address from the appropriate pool and block.

### Important distinction

- CNI: Configures the Pod network.
    
- IPAM: Allocates and manages Pod IP addresses.
    

They work together, but they have different responsibilities.

## BIRD

**Full name:** BIRD Internet Routing Daemon  
**Type:** BGP routing daemon  
**Runs inside:** `calico-node`, when BGP routing is enabled.

BIRD is responsible for exchanging routing information between Calico nodes using BGP.

BGP stands for Border Gateway Protocol.

### Why is BGP needed?

Consider a cluster with multiple nodes:

- Node A hosts Pod A.
    
- Node B hosts Pod B.
    

The nodes need to know how to reach each other's Pod networks.

With BGP, Calico can advertise routes between nodes.

For example:

```
Node A advertises: 192.168.0.0/24
Node B advertises: 192.168.2.0/24
```

Other nodes learn these routes through BGP.

### Important distinction

BIRD is not mandatory for every Calico networking configuration.

For example, a VXLAN-based configuration can provide inter-node connectivity without relying on BGP route distribution.

In this lab, the Calico network configuration uses VXLAN CrossSubnet.

Therefore, do not assume that BIRD must be actively exchanging routes for the cluster to work.

## confd

**Type:** Configuration management daemon  
**Runs inside:** `calico-node` when applicable.

confd monitors Calico configuration and generates configuration files for BIRD.

Its workflow is:

1. Receive updated Calico configuration.
    
2. Detect relevant changes.
    
3. Generate or update BIRD configuration files.
    
4. Trigger BIRD to reload its configuration.
    

**Relationship:**

```
Calico Configuration
        |
        v
      confd
        |
        v
    BIRD Config
        |
        v
      BIRD
        |
        v
   BGP Routing
```

confd is relevant to BGP-enabled deployments, not a requirement for every networking backend.

# Control Plane Components

These components manage Calico configuration and coordinate its behavior with Kubernetes.

## Tigera Operator

**Namespace:** `tigera-operator`  
**Type:** Deployment

The Tigera Operator manages the lifecycle of the Calico installation.

It uses the Kubernetes Operator pattern.

### Main responsibilities

- Installs Calico components.
    
- Creates and manages Calico resources.
    
- Configures Calico according to the desired installation specification.
    
- Handles upgrades and reconciliation.
    
- Maintains the desired state of the installation.
    

### How does it work?

When we create an Installation resource:

```
kubectl get installation.operator.tigera.io
```

The Operator observes that resource and makes sure the cluster matches the requested configuration.

For example:

```
Installation CR
      |
      v
Tigera Operator
      |
      v
Create / Configure Calico Components
      |
      v
Actual Cluster State
```

This is the reconciliation loop.

**Important distinction:**

The Tigera Operator installs and manages Calico. It is not the component that forwards Pod traffic.

## calico-kube-controllers

**Namespace:** `calico-system`  
**Type:** Deployment

The Calico Kubernetes Controllers monitor the Kubernetes API and perform actions based on changes in cluster state.

They synchronize Kubernetes information with Calico's internal resources.

### Main controllers

**1. Policy Controller**

Watches Kubernetes Network Policies and synchronizes them with Calico's policy data model.

**2. Namespace Controller**

Monitors Kubernetes namespaces and manages associated Calico profiles.

**3. ServiceAccount Controller**

Monitors ServiceAccounts and manages associated Calico profiles.

**4. Workload Endpoint Controller**

Synchronizes workload endpoint information.

**5. Node Controller**

Monitors Kubernetes nodes and maintains associated Calico node information.

### Example

When a new Kubernetes NetworkPolicy is created:

```
kubectl apply -f network-policy.yaml
```

The policy controller observes the change and synchronizes the policy information.

Felix then programs the required enforcement rules on the relevant nodes.

**Remember:**

- kube-controllers: Watches Kubernetes resources and synchronizes state.
    
- Felix: Enforces networking configuration on each node.
    

They are complementary components.

## Typha

**Namespace:** `calico-system`  
**Type:** Deployment

Typha is a scalability component that reduces the load on the datastore and Kubernetes API.

It works as an intermediate layer between the datastore and Calico node agents.

### Why do we need Typha?

Imagine a Kubernetes cluster with 500 nodes.

Without Typha, each Felix instance may independently watch the datastore for updates.

This can generate a significant amount of API and datastore traffic.

Typha helps by:

- Maintaining a smaller number of datastore connections.
    
- Caching network configuration.
    
- Deduplicating updates.
    
- Distributing relevant updates to Felix instances.
    

### Architecture

```
       Kubernetes API / Datastore
                   |
                   v
                 Typha
                   |
        +----------+----------+
        |          |          |
        v          v          v
      Felix      Felix      Felix
     Node 1     Node 2     Node 3
```

**Important:**

Typha is primarily a scalability optimization. It does not replace Felix or act as the Pod traffic router.

## Calico Webhooks

**Namespace:** `calico-system`  
**Type:** Deployment

Calico Webhooks provide admission-time validation and defaulting for Calico resources.

They integrate with the Kubernetes admission control mechanism.

### What do they do?

When a user submits a Calico custom resource:

1. The request reaches the Kubernetes API server.
    
2. The API server invokes the relevant admission webhook.
    
3. The webhook validates or applies defaults to the resource.
    
4. The API server accepts or rejects the request.
    

### Example

```
kubectl apply -f installation-config.yaml
```

If the submitted resource violates the relevant validation rules, the admission process can reject it.

**Important:**

Webhooks are not responsible for forwarding Pod traffic or enforcing Network Policies.

Also, with the Native v3 CRDs used in this installation, Calico uses admission policies for validation and defaulting rather than the legacy Calico API aggregation server.

# Network Visibility Components

These components provide visibility into network traffic and are not required for basic Pod connectivity.

## Goldmane

**Namespace:** `calico-system`  
**Type:** Deployment

Goldmane is Calico's network flow aggregation and storage component.

It receives network flow information from Calico nodes and makes it available to other components.

### Main responsibilities

- Receives network flow information.
    
- Aggregates network flow records.
    
- Stores flow information for querying.
    
- Provides flow data to the visualization layer.
    

Think of Goldmane as the backend responsible for collecting and serving network flow information.

## Whisker

**Namespace:** `calico-system`  
**Type:** Deployment

Whisker is the network flow visualization interface.

It provides a user interface for exploring network communication.

### Main responsibilities

- Visualizes network flows.
    
- Helps identify which workloads communicate with each other.
    
- Provides visibility into network traffic.
    
- Helps troubleshoot connectivity and policy-related issues.
    

### Relationship between Goldmane and Whisker

```
Calico Nodes
     |
     | Network Flow Information
     v
  Goldmane
     |
     | Flow Data
     v
  Whisker
     |
     v
Network Visibility UI
```

**Important:**

Goldmane and Whisker are visibility components. They are not prerequisites for the basic operation of the Calico CNI.

# Other Supporting Components

## Calico CSI Driver

**CSI:** Container Storage Interface.

The Calico CSI driver provides integration with Kubernetes storage-related mechanisms for Calico features that require CSI support.

It is a supporting component, not the CNI networking engine.

Do not confuse it with the Calico CNI plugin:

|Component|Responsibility|
|---|---|
|Calico CNI|Configures Pod networking|
|Calico IPAM|Allocates Pod IP addresses|
|Calico CSI|Provides CSI integration for supported Calico features|

Its presence does not mean Calico is using a storage system to route Pod traffic.

## Calico API Server

The Calico API Server is an API aggregation component used in certain Calico installation configurations.

It allows users to manage Calico resources through Kubernetes API mechanisms.

**Important for this lab:**

We installed Native v3 CRDs:

```
projectcalico.org/v3
```

In this configuration, the separate Calico API aggregation server is not used.

Kubernetes works directly with the Native v3 CRDs, while admission policies handle validation and defaulting.

Do not assume that every Calico installation must contain a `calico-apiserver` Pod.

# Component Classification

This table summarizes the components and their roles.

|Component|Scope|Main responsibility|
|---|---|---|
|Tigera Operator|Cluster|Installation and lifecycle management|
|calico-node|Every node|Node networking agent bundle|
|Felix|Every node|Routing and Network Policy enforcement|
|Calico CNI|Every node|Pod network configuration|
|Calico IPAM|During Pod setup|Pod IP allocation|
|BIRD|Per node, when applicable|BGP route distribution|
|confd|Per node, when applicable|Generates BIRD configuration|
|kube-controllers|Cluster|Kubernetes/Calico state synchronization|
|Typha|Cluster|Datastore update fan-out and scaling|
|Webhooks|Cluster|Admission validation and defaulting|
|Goldmane|Cluster|Network flow aggregation|
|Whisker|Cluster|Network flow visualization|
|Calico CSI|Supporting|CSI integration for supported features|
|Calico API Server|Optional/configuration-dependent|Calico API aggregation|

# How the Components Work Together

Let's follow a practical example: creating a new Pod.

### Kubernetes schedules the Pod

The Kubernetes Scheduler selects a node.

### CNI configures the Pod network

The container runtime invokes the Calico CNI plugin.

### IPAM allocates an IP address

Calico IPAM allocates an address from the configured IP pool.

### Felix configures networking

Felix ensures the required networking and policy configuration is applied to the node.

### Typha distributes configuration

When Typha is enabled, it distributes relevant datastore updates to Felix agents.

### BGP distributes routes when applicable

If the deployment uses BGP, BIRD advertises routes to its BGP peers.

With VXLAN, inter-node traffic can instead travel through VXLAN tunnels.

### kube-controllers synchronize cluster state

The controllers maintain the relationship between Kubernetes resources and Calico resources.

### Goldmane and Whisker provide visibility

When flow visibility is enabled, network flow information can be collected and visualized.

# Practical Commands for Component Inspection

### List Calico components

```
kubectl get pods -n calico-system -o wide
kubectl get deployments -n calico-system
kubectl get daemonsets -n calico-system
```

### Inspect the Operator

```
kubectl get pods -n tigera-operator
kubectl describe deployment tigera-operator -n tigera-operator
```

### Inspect Calico status

```
kubectl get tigerastatus
```

### Inspect IP pools

```
kubectl get ippools.crd.projectcalico.org
```

### Inspect Calico nodes

```
kubectl get nodes.crd.projectcalico.org
```

### Inspect workload endpoints

```
kubectl get workloadendpoints.crd.projectcalico.org -A
```

### Inspect Calico configuration

```
kubectl get installation.operator.tigera.io default -o yaml
```

---

# CKA Exam — What Should I Focus On?

Not every Calico internal component has the same importance for the CKA exam.

Prioritize these topics:

|Topic|Priority|
|---|---|
|CNI and its role|Very High|
|Pod IP allocation and IPAM|High|
|Network Policies|Very High|
|Ingress and Egress rules|Very High|
|Felix and policy enforcement|Medium|
|Node-to-node networking|High|
|BGP and VXLAN concepts|Medium|
|Tigera Operator|Medium|
|Typha|Low|
|Goldmane and Whisker|Low|
|CSI|Low|

**Final mental model:**

- CNI connects the Pod to the network.
    
- IPAM assigns the Pod IP.
    
- Felix configures routing and enforces policies.
    
- BIRD distributes routes using BGP when applicable.
    
- Typha distributes configuration updates efficiently.
    
- kube-controllers synchronize Kubernetes and Calico resources.
    
- Tigera Operator manages the Calico installation.
    
- Goldmane and Whisker provide network visibility.