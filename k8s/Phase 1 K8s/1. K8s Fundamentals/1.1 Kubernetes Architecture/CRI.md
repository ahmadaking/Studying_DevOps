# 1. What is CRI?

The **Container Runtime Interface (CRI)** is a standardized API layer in Kubernetes. It allows the Kubernetes node agent (`kubelet`) to communicate with various container runtimes (the software that actually runs containers) without needing to recompile the Kubernetes source code for every new tool. [[1](https://kubernetes.io/docs/concepts/containers/cri/), [2](https://www.upwind.io/glossary/what-is-container-runtime-interface-cri)]

# 2. The Problem: Docker is Not Naturally CRI-Compliant

Historically, Kubernetes was hard-coded to work directly with Docker. As Kubernetes evolved, it introduced the CRI standard to support other runtimes. However, **Docker Engine was never built to support CRI**. [[1](https://kubesphere.io/blogs/part-1-explaining-container-runtimes/), [2](https://www.youtube.com/watch?v=mU996VP69JM&t=1)]

- **The Old Solution (Dockershim):** To keep Docker working, Kubernetes temporarily maintained a built-in piece of code called "dockershim" to translate CRI commands into Docker commands. [[1](https://www.mirantis.com/blog/cri-dockerd-faq-blog/), [2](https://kubesphere.io/blogs/part-1-explaining-container-runtimes/)]

- **The Removal:** Kubernetes officially removed dockershim in version 1.24. This meant Kubernetes could no longer talk directly to standard Docker out of the box. [[1](https://www.site24x7.com/learn/container-runtime-interface.html)]

# 3. The Definition of `cri-dockerd`

To prevent organizations that relied on Docker from being left behind, Mirantis and Docker co-developed **cri-dockerd**. [[1](https://www.mirantis.com/blog/how-to-install-cri-dockerd-and-migrate-nodes-from-dockershim/), [2](https://www.mirantis.com/blog/cri-dockerd-faq-blog/)]

It acts as an external **CRI adapter (or shim)**. It intercepts the CRI gRPC requests coming from Kubernetes, translates them into regular Docker Engine API calls, and passes them to the Docker daemon (`dockerd`). [[1](https://www.devopsschool.com/blog/list-of-top-container-runtime-interface-projects/), [2](https://www.geeksforgeeks.org/devops/docker-vs-cri-o/), [3](https://www.upwind.io/glossary/what-is-container-runtime-interface-cri), [4](https://www.mirantis.com/blog/cri-dockerd-faq-blog/), [5](https://www.mirantis.com/blog/how-to-install-cri-dockerd-and-migrate-nodes-from-dockershim/)]

Summary: How the Stack Looks

When using Docker as your Kubernetes runtime today, your control chain looks like this:  
\(\text{Kubernetes\ (Kubelet)}\xrightarrow{\text{via\ CRI}}\textbf{cri-dockerd}\xrightarrow{\text{via\ REST\ API}}\text{Docker\ Daemon\ (dockerd)}\xrightarrow{}\text{Containers}\)

_(Note: If you do not want to use the `cri-dockerd` translation layer, modern Kubernetes setups typically bypass the full Docker suite entirely and use native CRI runtimes like **[containerd](https://medium.com/@kikuchidaisuke.zr/cri-containerd-explained-29ad5c598f8b)** or **[CRI-O](https://devsecopsschool.com/blog/cri-o/)** directly)._ [[1](https://medium.com/@kikuchidaisuke.zr/cri-containerd-explained-29ad5c598f8b), [2](https://www.upwind.io/glossary/what-is-container-runtime-interface-cri)]

If you are looking to work with this architecture, let me know if you need help with:

- **Installing and configuring** `cri-dockerd` on a Kubernetes node

- **Migrating away** from an old dockershim environment

- Comparing Docker to **native alternatives** like `containerd` [[1](https://www.youtube.com/watch?v=b8BYiMawi8A&t=1), [2](https://www.mirantis.com/blog/how-to-install-cri-dockerd-and-migrate-nodes-from-dockershim/), [3](https://medium.com/@kikuchidaisuke.zr/cri-containerd-explained-29ad5c598f8b), [4](https://kubesphere.io/blogs/part-1-explaining-container-runtimes/)]