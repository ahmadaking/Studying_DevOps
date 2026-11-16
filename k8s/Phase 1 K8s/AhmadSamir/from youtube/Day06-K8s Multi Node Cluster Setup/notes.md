Step 1: Create the Cluster Configuration File

Create a file named `kind-config.yaml` and paste the following structure to define **one control plane node and two worker nodes**: [[1](https://medium.com/@prasanta.mohanty/deploy-multi-node-k8s-cluster-with-kind-in-15mins-60aa59cdcf73), [2](https://dev.to/i_am_vesh/multi-node-kubernetes-cluster-setup-with-kind-mih)]

yaml
```
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
  - role: control-plane
  - role: worker
  - role: worker
```

Use code with caution.

Step 2: Spin Up the Multi-Node Cluster

Run the creation command pointing to your custom configuration file: [[1](https://dev.to/i_am_vesh/multi-node-kubernetes-cluster-setup-with-kind-mih)]

bash

```
kind create cluster --config kind-config.yaml --name multi-node-cluster
```

Use code with caution.

Step 3: Verify the Cluster Layout

Once the initialization completes, verify that all three nodes are online and ready: [[1](https://www.youtube.com/watch?v=RORhczcOrWs&t=61)]

bash

```
kubectl get nodes
```

Use code with caution.

**Expected output:**

text

```
NAME                                 STATUS   ROLES           AGE   VERSION
multi-node-cluster-control-plane     Ready    control-plane   1m    v1.31.0
multi-node-cluster-worker            Ready    <none>          1m    v1.31.0
multi-node-cluster-worker2           Ready    <none>          1m    v1.31.0
```

Use code with caution.

---

Pro-Tips & Customizations

- **Specify a Kubernetes Version:** You can target a specific version of Kubernetes by pinning a specific tag from the official `kindest/node` repository: [[1](https://medium.com/@kedarnath93/creating-multiple-kubernetes-clusters-using-kind-part-1-29efa300ab92), [2](https://medium.com/@aravind-cloud/from-zero-to-production-ready-kubernetes-part-1-d8140d55e2d5)]
    
    yaml
    
    ```
    nodes:
      - role: control-plane
        image: kindest/node:v1.31.0
    ```
    
    Use code with caution.
    
- **High Availability (HA):** Need multiple control-planes to test master failover? Just add more `control-plane` roles to your configuration: [[1](https://kind.sigs.k8s.io/docs/user/quick-start/), [2](https://www.youtube.com/watch?v=RORhczcOrWs&t=61)]
    
    yaml
    
    ```
    nodes:
      - role: control-plane
      - role: control-plane
      - role: worker
    ```
    
    Use code with caution.
    
- **Clean Up:** When you are done testing, tear down the multi-node infrastructure completely using: [[1](https://medium.com/@kedarnath93/creating-multiple-kubernetes-clusters-using-kind-part-1-29efa300ab92)]
    
    bash
    
    ```
    kind delete cluster --name multi-node-cluster
    ```
    
    Use code with caution.
    

If you are ready to configure networking or local registries, let me know if you want to **map host ports (Ingress)** or **mount local volumes** onto your worker nodes.