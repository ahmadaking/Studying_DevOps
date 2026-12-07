**In this article, I will guide you step-by-step on how to deploy your app and create a CI/CD pipeline using GitHub Actions. We’ll start by dockerizing a ReactJS application using a Dockerfile. After that, I’ll show you how to create a Helm chart for your app. Finally, we’ll set up a CI/CD pipeline with GitHub Actions to automate the deployment process.**

![](Attachments/file-20261203021934828.png)
***CI/CD Pipeline with Docker, GitHub Actions, and Kubernetes using Helm***

## What We Will Learn:

1. **Dockerizing Your App for Optimal Performance: A Step-by-Step Guide**
2. **Creating and Configuring Your Helm Chart for Kubernetes Deployment**
3. **Creating a Pipeline Using GitHub Actions**
4. **Test the deployment**


## Why Use Helm and Kubernetes?

Using **Helm** in conjunction with **Kubernetes** enables developers to effectively manage and deploy containerized applications, ensuring they are robust, scalable, and easy to maintain. **Kubernetes** is a powerful container orchestration platform that automates the deployment, scaling, and management of applications within containers. On the other hand, **Helm** serves as a package manager for Kubernetes, simplifying the installation and management of applications through reusable templates known as charts. This combination creates a solid foundation for building cloud-native applications that can easily adapt to the evolving demands of modern software development.

## 1- How to Dockerize Your React App for Optimal Performance: Step-by-Step Guide

In this section, I’ll walk you through how to dockerize a ReactJS application while maintaining optimal performance. Below is the Dockerfile I used, and I’ll explain each step of the process to ensure the best practices are followed.

Create a file named `Dockerfile` in the root directory

  
# Stage 1: Build the React App  
FROM node:20.11.1-alpine3.19 AS build  
  
# Set working directory  
WORKDIR /app  
  
# Copy package files and install dependencies  
COPY package.json package-lock.json ./  
RUN npm install  
  
# Set PATH to include node_modules binaries  
ENV PATH /app/node_modules/.bin:$PATH  
  
# Copy all other project files and run the build process  
COPY . .  
RUN npm run build  
  
# Stage 2: Serve the built app with NGINX  
FROM nginx:1.25.4-alpine3.18  
  
# Copy custom NGINX configuration  
COPY ./nginx.conf /etc/nginx/conf.d/default.conf  
  
# Copy the built React app from the build stage  
COPY --from=build /app/dist /var/www/html/  
  
# Expose port 3005  
EXPOSE 3005  
  
# Start NGINX server  
ENTRYPOINT ["nginx", "-g", "daemon off;"]

> Benefits of This Approach:
> 
> **Performance Optimization:** By using NGINX, we leverage a high-performance web server optimized for static file delivery, which can serve your React app faster and handle more concurrent requests.
> 
> **Smaller Image Size**: The multi-stage build ensures that only the necessary files (the built React app) are included in the final image. The development dependencies (Node.js, build tools) are discarded after the build process.

### Then create an "`nginx.conf"` file that will contain the following code:

server {  
    listen 3005;    
    server_name localhost;  
  
    location / {  
        root /var/www/html;  
        index index.html index.htm;  
        try_files $uri $uri/ /index.html$is_args$args;  
    }  
}

> **Note:**  
> If you’re using a Single Page Application (SPA) like React, this configuration is essential. Without it, refreshing the page or directly accessing client-side routes could lead to a “404 Not Found” error. This setup allows the browser to request the `index.html` file, which React will then use to render the correct page for the given route.

## 2- Creating and Configuring Your Helm Chart for Kubernetes Deployment

First of all, you need to install Helm. You can check the official Helm installation guide for instructions [Link](https://helm.sh/docs/i).

Once Helm is installed, let’s use it in our app. To create a Helm chart, you can run the following command:

helm create my-app

> This command initializes a new Helm chart named `**my-app**`. A Helm chart is a package of pre-configured Kubernetes resources that can be easily deployed and managed.

You will get a structure like this

![](Attachments/file-20261203022023484.png)

> **Templates**: Define the Kubernetes resources (like deployments and services) using Go templating syntax, allowing dynamic configuration based on provided values.
> 
> **Values**: Contain default configuration settings that can be overridden during installation to customize the behavior of the chart.
> 
> **Chart**: A package that includes metadata, templates, and values, which together facilitate the deployment and management of applications on Kubernetes

**_Now that our setup is complete, let’s create our image repository on Docker Hub. You can choose other options such as GitHub Containers or GitLab, but in this case, I will be using Docker Hub_**

> using an image repository is essential for efficient, secure, and scalable application development and deployment, making it a best practice in modern software workflows

## Creating an Image Registry

Go to Docker Hub and follow the instructions on how to create an image registry.


![](Attachments/file-20261203022039769.png)


Now that everything is set up, your `values.yaml` file should look like this:

image:  
  repository: username/exemple  
  tag: "latest"  
  pullPolicy: Always  
  
service:  
  type: LoadBalancer  
  port: 3005  
  
replicaCount: 3

> This configuration specifies the Docker image repository, the tag for the image, the pull policy, the service type, the port, and the number of replicas for your application  
> **_Note:_** The `values.yaml` file is similar to a `.env` file, as it stores configuration values for the application. Additionally, the port for the service needs to match the port used in your Dockerfile.

Now, let’s create our deployment and service in the `templates` directory. We will create a file named `deployment.yaml` that will contain the deployment configuration:

apiVersion: apps/v1  # Specifies the version of the Kubernetes API to use for the Deployment  
kind: Deployment     # Defines the resource type; in this case, it is a Deployment  
metadata:  
  name: my-app   # The name of the Deployment, used to identify it within the Kubernetes cluster  
spec:  
  replicas: 1        # The desired number of pod replicas to run  
  selector:  
    matchLabels:     # Selector to identify the pods managed by this Deployment  
      app: my-app # The label that must match the pods to be managed  
  template:          # Template for the pod that will be created by the Deployment  
    metadata:  
      labels:       # Labels assigned to the pods created by this Deployment  
        app: my-app # The same label used in the selector to link the pods to the Deployment  
    spec:  
      containers:    # Specifies the list of containers to run in the pod  
        - name: my-app  # Name of the container  
          image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}" # Docker image used for the container  
          ports:       # List of ports to expose from the container  
            - containerPort: 3005 # The port that the container listens on, matching the port defined in the Dockerfile

> This structure allows Kubernetes to manage the application effectively, ensuring that the specified number of pod replicas are running and accessible.

Now, let’s create our service in the `templates` directory. We will create a file named `service.yaml` that will contain the service configuration:

apiVersion: v1                # Specifies the version of the Kubernetes API to use for the Service  
kind: Service                 # Defines the resource type; in this case, it is a Service  
metadata:  
  name: my-app           # The name of the Service, used to identify it within the Kubernetes cluster  
spec:  
  type: {{ .Values.service.type }}   # The type of service (e.g., ClusterIP, NodePort, LoadBalancer), pulled from values.yaml  
  ports:  
    - port: {{ .Values.service.port }}  # The port exposed by the Service, pulled from values.yaml  
      targetPort: 3005          # The port on the container that the Service should forward traffic to  
  selector:  
    app: my-app             # Selector to identify the pods the Service should route traffic to

> The `service.yaml` file defines a Service resource in Kubernetes that allows external access to your application. By using Helm's templating features, we can dynamically set the service type and port through the `values.yaml` file. This flexibility allows you to easily modify the service configuration without changing the template directly.

Now that everything is set up for the Helm installation, we can proceed with deploying our application.

## **3-Creating a Pipeline Using GitHub Actions**

First, we need to store the credentials for our Docker Hub and the kubeconfig in the Secrets section inside GitHub. You can find the kubeconfig in your virtual machine in the `.kube` directory. To add these secrets, follow these steps:

### Steps to Add Secrets in GitHub

1. **Go to gitbub repository >Settings>Secrets and variables>Actions**
2. **Click on the “New repository secret”**
3. **Store Docker Hub Credentials:Name:**  
    Enter a name for your Docker Hub credentials, `DOCKER_USERNAME ,   `Repeat this step for your Docker Hub password (name it `DOCKER_PASSWORD`).
4. **Store Kubeconfig:  
    Name**: Enter a name for your kubeconfig , `KUBECONFIG`

> **Value**: Copy the contents of your kubeconfig file. You can find it by running the command:

cat ~/.kube/config

**Note :** By following these steps, you can securely store your Docker Hub and kubeconfig credentials in GitHub Secrets, allowing you to use them in your GitHub Actions workflow without exposing sensitive information.

### Creating Our Deployment for GitHub Actions

In our application, we first need to create a `.github` directory. By doing this, GitHub will automatically detect it. Inside this directory, we will create a `workflows` folder and a file named `deploy.yaml`

name: Deploy to Kubernetes using Helm  
  
on:  
  push:  
    branches:  
      - main  
  
jobs:  
  build:  
    runs-on: ubuntu-latest  
  
    steps:  
    - name: Checkout code  
      uses: actions/checkout@v2  
  
    - name: Set up Docker Buildx  
      uses: docker/setup-buildx-action@v2  
  
    - name: Log in to Docker Hub  
      run: echo "${{ secrets.DOCKER_PASSWORD }}" | docker login -u "${{ secrets.DOCKER_USERNAME }}" --password-stdin  
  
    - name: Build and push Docker image  
      run: |  
        docker build -t yourImageRepository:${{ github.sha }} .  
        docker push yourImageRepository:${{ github.sha }}  
  
    - name: Set up Kubectl  
      uses: azure/setup-kubectl@v3  
      with:  
        version: 'v1.23.0'   
  
    - name: Install Helm  
      uses: azure/setup-helm@v1  
  
    - name: Create kubeconfig file  
      run: echo "${{ secrets.KUBECONFIG }}" > ${{ github.workspace }}/kubeconfig  
  
    - name: Deploy to Kubernetes using Helm  
      env:  
        KUBECONFIG: ${{ github.workspace }}/kubeconfig  
      run: |  
       cd my-app       helm upgrade --install my-app . \  
       --set image.repository=yourImageRepository \  
       --set image.tag=${{ github.sha }} \  
       --namespace default

### **Each job consists of several steps that execute specific actions.**

1. **Checkout Code**: This step checks out the repository code to the GitHub Actions runner, allowing subsequent steps to access it
2. **Set Up Docker Buildx**:This step sets up Docker Buildx, which is an advanced tool for building multi-platform Docker images.
3. **Log in to Docker Hub**:This step logs into Docker Hub using credentials stored in GitHub Secrets. The password is echoed into the `docker login` command to authenticate securely
4. **Build and Push Docker Image**:This step builds a Docker image using the Dockerfile in the repository and tags it with the current commit SHA for uniqueness. After building, it pushes the image to Docker Hub.
5. **Set Up Kubectl**:This step installs `kubectl`, the command-line tool for interacting with Kubernetes clusters, specifying the version to use.
6. **Install Helm**:This step installs Helm, the package manager for Kubernetes, allowing you to manage your applications more easily.
7. **Create Kubeconfig File**:This step creates a kubeconfig file from the secret stored in GitHub, which contains the configuration necessary for `kubectl` to communicate with the Kubernetes cluster.
8. **Deploy to Kubernetes Using Helm**:In this final step, the workflow navigates to the `my-app` directory and deploys the application to Kubernetes using Helm. It uses the `upgrade --install` command, which either upgrades an existing release or installs a new one if it doesn't exist. The image repository and tag are set dynamically based on the built Docker image.

**This workflow automates the build and deployment process, ensuring that every push to the main branch triggers a fresh deployment to the Kubernetes cluster, promoting a continuous integration/continuous deployment (CI/CD) strategy.**

## 4- Test the Deployment

Now, let’s push the code to the **main** branch and navigate to the **Actions** section in your GitHub repository.

![](Attachments/file-20261203022100850.png)



Now that our build has passed successfully, let’s verify the deployment in our virtual machine. You can check the deployment by running the following commands:

kubectl get services  
kubectl get deployments

You should see your app listed along with the port it is running on.

If you want to test your app and do not have a host set up (e.g., without an ingress file), you can run the following command to get the internal IP address:

kubectl get nodes -o wide

This will provide you with the internal IP that you can use as the host for your application.

## Summary:

In this guide, we covered the essential steps to effectively dockerize a React application, ensuring optimal performance and streamlined deployment. We explored how to create and configure a Helm chart, which simplifies managing Kubernetes applications through reusable templates. Finally, we set up a CI/CD pipeline using GitHub Actions, automating the deployment process and enhancing the efficiency of our development workflow. This comprehensive approach empowers developers to build, deploy, and manage cloud-native applications seamlessly.

**I hope this article will be helpful to everyone. If you have any questions, feel free to ask!**