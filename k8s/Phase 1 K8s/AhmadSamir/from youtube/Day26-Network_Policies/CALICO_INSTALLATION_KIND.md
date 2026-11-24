# Installing Calico CNI on a Multi-Node kind Cluster

## 1. Environment

This guide documents how to install **Calico v3.33.0** on a multi-node Kubernetes cluster created with **kind**, using the **Tigera Operator** installation method.

|Component|Version / Configuration|
|---|---|
|Kubernetes|v1.36.1|
|kind|v0.32.0|
|Calico|v3.33.0|
|Installation method|Tigera Operator|
|Cluster nodes|1 Control Plane + 2 Workers|
|Pod CIDR|`192.168.0.0/16`|
|Calico namespace|`calico-system`|

## 2. Prerequisites

Make sure the following tools are installed:

- Docker Desktop
    
- kind
    
- kubectl
    

Check installed versions:

```
docker version
kind version
kubectl version --client
```

## 3. Create the kind Cluster

### Step 1: Create the cluster configuration

Create a file named `kind-config.yaml`:

```
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4

nodes:
  - role: control-plane
    extraPortMappings:
      - containerPort: 30001
        hostPort: 30001

  - role: worker

  - role: worker

networking:
  disableDefaultCNI: true
  podSubnet: 192.168.0.0/16
```

### Important configuration details

`**disableDefaultCNI: true**`

Disables kind's default CNI (`kindnet`).

This is necessary because Calico will be responsible for providing Pod networking.

`**podSubnet: 192.168.0.0/16**`

Defines the IP address range allocated to Kubernetes Pods.

This CIDR must match the Pod network CIDR configured in Calico's custom resources.

`**extraPortMappings**`

Maps port `30001` on the host machine to port `30001` on the kind control-plane container. This is useful when testing a NodePort Service.

### Step 2: Create the cluster

```
kind create cluster \
  --name cka-new \
  --config kind-config.yaml \
  --image kindest/node:v1.36.1
```

Check the cluster:

```
kubectl cluster-info
kubectl get nodes -o wide
```

**Expected behavior:** Nodes will initially show `NotReady`. This is normal because the default CNI is disabled and Calico has not been installed yet.

## 4. Install Calico using Tigera Operator

**Important:** This guide uses the Tigera Operator method. Do not mix it with the standalone `calico.yaml` installation method.

### Step 1: Install Calico Native v3 CRDs

For Kubernetes v1.36 and later, install the Native v3 CRDs:

```
kubectl create -f \
https://raw.githubusercontent.com/projectcalico/calico/v3.33.0/manifests/v3_projectcalico_org.yaml
```

**What are CRDs?**

CustomResourceDefinitions extend the Kubernetes API with additional resource types.

Calico uses these APIs to define and manage its networking configuration.

### Step 2: Install Tigera Operator

```
kubectl create -f \
https://raw.githubusercontent.com/projectcalico/calico/v3.33.0/manifests/tigera-operator.yaml
```

Check the Operator:

```
kubectl get pods -n tigera-operator
```

The Operator is responsible for managing the Calico installation lifecycle, including deploying and maintaining Calico components.

### Step 3: Create Calico custom resources

```
kubectl create -f \
https://raw.githubusercontent.com/projectcalico/calico/v3.33.0/manifests/custom-resources.yaml
```

This manifest defines the Calico installation configuration.

**Important CIDR check:**

Before applying the manifest, inspect its `Installation` resource and verify that the IP pool CIDR matches the kind cluster Pod subnet:

```
spec:
  calicoNetwork:
    ipPools:
      - cidr: 192.168.0.0/16
```

The CIDR must match the `podSubnet` configured in `kind-config.yaml`.

The default v3.33.0 custom resources manifest uses `192.168.0.0/16`, which matches this lab configuration.

## 5. Verify the Installation

### Step 1: Check Kubernetes nodes

```
kubectl get nodes -o wide
```

Expected result: All three nodes should eventually become `Ready`.

### Step 2: Check Calico pods

```
kubectl get pods -n calico-system -o wide
```

Check the Operator:

```
kubectl get pods -n tigera-operator
```

### Step 3: Check Calico component status

```
kubectl get tigerastatus
```

Wait until the relevant Calico components report:

- `AVAILABLE: True`
    
- `PROGRESSING: False`
    
- `DEGRADED: False`
    

You can monitor the status continuously:

```
watch kubectl get tigerastatus
```

Press `Ctrl+C` to stop watching.

### Step 4: Check Calico Node DaemonSet

```
kubectl get daemonset -n calico-system
```

Check that the desired, current, and ready pod counts match the number of cluster nodes.

### Step 5: Check Node networking annotations

```
kubectl describe nodes
```

Look for Calico-related annotations, such as:

- `projectcalico.org/IPv4Address`
    
- `projectcalico.org/IPv4VXLANTunnelAddr`
    

These provide useful information about Calico's node networking configuration.

## 6. Troubleshooting

### Problem: Nodes remain NotReady

Check:

```
kubectl get nodes
kubectl get pods -n calico-system -o wide
```

If a node reports:

```
NetworkPluginNotReady
cni plugin not initialized
```

Investigate the `calico-node` DaemonSet pod running on that node.

### Inspect a Calico Node pod

```
kubectl describe pod <calico-node-pod> -n calico-system
```

List its init containers:

```
kubectl get pod <calico-node-pod> \
  -n calico-system \
  -o jsonpath='{.spec.initContainers[*].name}{"\n"}'
```

Inspect the logs of the failing init container:

```
kubectl logs <calico-node-pod> \
  -n calico-system \
  -c <init-container-name>
```

If the container has restarted, inspect its previous logs:

```
kubectl logs <calico-node-pod> \
  -n calico-system \
  -c <init-container-name> \
  --previous
```

### Problem: Other Calico pods remain Pending

Inspect scheduling events:

```
kubectl describe pod <pod-name> -n calico-system
```

Pay attention to:

- Untolerated node taints
    
- Node readiness
    
- Resource constraints
    
- Scheduling events
    

**Important:** Do not manually remove Kubernetes-managed `node.kubernetes.io/not-ready` taints as a workaround. These taints should clear when the underlying node readiness problem is resolved.

## 7. Useful Diagnostic Commands

```
kubectl get nodes -o wide

kubectl get pods -A -o wide

kubectl get pods -n calico-system

kubectl get tigerastatus

kubectl get daemonset -n calico-system

kubectl get ippools.crd.projectcalico.org

kubectl get events -A --sort-by='.lastTimestamp'
```

## 8. Clean Up

To delete the entire kind cluster:

```
kind delete cluster --name cka-new
```

## 9. Key Takeaways

1. Disable kind's default CNI before installing Calico.
    
2. Make sure the Kubernetes Pod subnet matches the Calico IP pool CIDR.
    
3. For Kubernetes v1.36 with Calico v3.33.0, install the Native v3 CRDs before the Tigera Operator.
    
4. Install the Operator before creating Calico custom resources.
    
5. Nodes being `NotReady` before CNI installation is expected.
    
6. Verify the installation using node readiness, Calico pods, DaemonSet status, and `tigerastatus`.
    
7. Troubleshoot the failing `calico-node` init container before attempting to fix downstream Pending pods.
    

---

**Installation method:** Tigera Operator  
**Calico version:** v3.33.0  
**Kubernetes version:** v1.36.1  
**Cluster:** kind — 3 nodes