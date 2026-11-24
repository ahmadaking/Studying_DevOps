

```
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/from youtube  on   main ?9 
╰─ k config get-contexts                                         ─╯
CURRENT   NAME                CLUSTER             AUTHINFO  NAMESPACE
          kind-cka-cluster1   kind-cka-cluster1   kind-cka-cluster1  
*         kind-cka-cluster2   kind-cka-cluster2   kind-cka-cluster2  
          minikube            minikube            minikube  default
          
          
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/from youtube  on   main ?9 
╰─ k auth can-i get pod                                          ─╯
yes


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/from youtube  on   main ?9 
╰─ k auth whoami                                                 ─╯
ATTRIBUTE                                           VALUE
Username                                            kubernetes-admin
Groups                                              [kubeadm:cluster-admins system:authenticated]
Extra: authentication.kubernetes.io/credential-id   [X509SHA256

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/from youtube  on   main ?9 
╰─ k auth can-i get pod --as learner                                                                    ─╯
no


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ k apply -f role.yaml                                          ─╯
role.rbac.authorization.k8s.io/pod-reder created
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ k get role                                                    ─╯
NAME        CREATED AT
pod-reder   2026-11-21T17:35:03Z


╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ k describe role                                                                                      ─╯
Name:         pod-reader
Labels:       <none>
Annotations:  <none>
PolicyRule:
  Resources  Non-Resource URLs  Resource Names  Verbs
  ---------  -----------------  --------------  -----
  pods       []                 []              [get watch list]
  
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ k describe rolebinding read-pods                                                                     ─╯
Name:         read-pods
Labels:       <none>
Annotations:  <none>
Role:
  Kind:  Role
  Name:  learner-role
Subjects:
  Kind  Name     Namespace
  ----  ----     ---------
  User  learner  
╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ k get rolebindings.rbac.authorization.k8s.io                                                         ─╯
NAME        ROLE                AGE
read-pods   Role/learner-role   20m

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ k get role -A                                                                                        ─╯
NAMESPACE            NAME                                             CREATED AT
default              pod-reader                                       2026-11-21T18:06:56Z
kube-public          kubeadm:bootstrap-signer-clusterinfo             2026-10-19T04:59:09Z
kube-public          system:controller:bootstrap-signer               2026-10-19T04:59:09Z
kube-system          extension-apiserver-authentication-reader        2026-10-19T04:59:09Z
kube-system          kube-proxy                                       2026-10-19T04:59:10Z
kube-system          kubeadm:kubelet-config                           2026-10-19T04:59:09Z
kube-system          kubeadm:nodes-kubeadm-config                     2026-10-19T04:59:09Z
kube-system          system::leader-locking-kube-controller-manager   2026-10-19T04:59:09Z
kube-system          system::leader-locking-kube-scheduler            2026-10-19T04:59:09Z
kube-system          system:controller:bootstrap-signer               2026-10-19T04:59:09Z
kube-system          system:controller:cloud-provider                 2026-10-19T04:59:09Z
kube-system          system:controller:token-cleaner                  2026-10-19T04:59:09Z
local-path-storage   local-path-provisioner-role                      2026-10-19T04:59:15Z

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ k get role -A --no-headers| wc -l                                                                    ─╯
      13

╭─░▒▓    ~/Doc/O/Studying_DevOps/k/P/A/f/Day23-RBAC Authorization  on   main ?9 
╰─ k config set-credentials learner \                            ─╯
--client-key=../Day21-TLS_in_Kubernetes/exersice/learner.key \
--client-certificate=../Day21-TLS_in_Kubernetes/exersice/issued_learner.crt \
> --embed-certs=true
User "learner" set.
```