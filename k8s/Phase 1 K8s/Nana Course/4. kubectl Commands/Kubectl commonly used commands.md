| **Command**                                                                        | **Description**                                                                                           |
| ---------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| **Kubectl basic commands – getting information**                                   |                                                                                                           |
| _kubectl cluster-info_                                                             | View Cluster Information                                                                                  |
| _kubectl get nodes_                                                                | View All Nodes                                                                                            |
| _kubectl get pods_                                                                 | View All Pods                                                                                             |
| _kubectl get services_                                                             | View All Services                                                                                         |
| _kubectl get deployments_                                                          | View All Deployments                                                                                      |
| **_Pod Management_**                                                               |                                                                                                           |
| _kubectl run <pod-name> –image=<image-name>_                                       | Create a Pod                                                                                              |
| _kubectl delete pod <pod-name>_                                                    | Delete a Pod                                                                                              |
| _kubectl describe pod <pod-name>_                                                  | Describe a Pod                                                                                            |
| _kubectl logs <pod-name>_                                                          | Log output from a Pod                                                                                     |
| _kubectl exec -it <pod-name> — /bin/sh_                                            | Start an interactive shell in a pod                                                                       |
| **_Deployment Management_**                                                        |                                                                                                           |
| _kubectl create deployment <deployment-name> –image=<image-name>_                  | Create a Deployment                                                                                       |
| _kubectl scale deployment <deployment-name> –replicas=<number-of-replicas>_        | Scale a Deployment                                                                                        |
| _kubectl set image deployment/<deployment-name> <container-name>=<new-image-name>_ | Update a Deployment                                                                                       |
| _kubectl delete deployment <deployment-name>_                                      | Delete a Deployment                                                                                       |
| **_Service Management_**                                                           |                                                                                                           |
| _kubectl expose deployment <deployment-name> –type=<service-type> –port=<port>_    | Create a Service                                                                                          |
| _kubectl describe service <service-name>_                                          | View Details of a Service                                                                                 |
| _kubectl delete service <service-name>_                                            | Delete a Service                                                                                          |
| **_Namespaces_**                                                                   |                                                                                                           |
| _kubectl get namespaces_                                                           | List all Namespaces                                                                                       |
| _kubectl create namespace <namespace-name>_                                        | Create a Namespace                                                                                        |
| _kubectl delete namespace <namespace-name>_                                        | Delete a Namespace                                                                                        |
| _kubectl config set-context –current –namespace=<namespace-name>_                  | Switch context to a Namespace                                                                             |
| **_Configuration and Management_**                                                 |                                                                                                           |
| _kubectl apply -f <file-name>.yaml_                                                | Apply a configuration from the file                                                                       |
| _kubectl delete -f <file-name>.yaml_                                               | Delete Resources from a Configuration File                                                                |
| _kubectl get all_                                                                  | View Current Configurations                                                                               |
| _kubectl get <resource> <resource-name> -o yaml_                                   | View Configuration of a Resource                                                                          |
| **_Troubleshooting Commands_**                                                     |                                                                                                           |
| _kubectl get events_                                                               | View Events                                                                                               |
| _kubectl describe pod <pod-name>_                                                  | View Pod Status                                                                                           |
| _kubectl exec -it <pod-name> — <command>_                                          | Execute a Command in a Pod                                                                                |
| _kubectl logs -f <pod-name>_                                                       | Follow the logs of a pod in real-time                                                                     |
| _kubectl top pod_                                                                  | Display resource usage for pods                                                                           |
| _kubectl top node_                                                                 | Display resource usage for nodes                                                                          |
| **_Node Management_**                                                              |                                                                                                           |
| _kubectl get nodes_                                                                | View All Nodes                                                                                            |
| _kubectl cordon <node-name>_                                                       | Mark a node as unschedulable                                                                              |
| _kubectl drain <node-name>_                                                        | Evict all pods from a node                                                                                |
| _kubectl uncordon <node-name>_                                                     | Mark a node as schedulable                                                                                |
| **_Krew plugins_**                                                                 |                                                                                                           |
| _kubectl krew install neat_                                                        | Format _kubectl get_ output for better readability.                                                       |
| _kubectl krew install tree_                                                        | Visualize resource hierarchies and relationships                                                          |
| _kubectl tree deployment <deployment-name>_                                        | Display a tree view of a deployment, showing its associated pods, replica sets, and other related objects |
| _kubectl krew install ctx_                                                         | To manage and switch between multiple Kubernetes contexts.                                                |
| _kubectl krew install resources_                                                   | View resource requests and limits for pods and containers.                                                |