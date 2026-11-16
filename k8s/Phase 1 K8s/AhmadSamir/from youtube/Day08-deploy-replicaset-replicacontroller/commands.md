live object content

```
kubectl edit rs/nginx-rs
```


scale(up - down)
```
kubectl scale --replicas=7 rs/nginx-rs
```


open help
```
 kubectl scale --help
```


change nginx image version on running object
```bash
$ kubectl set image deploy/nginx-deployment \                            ─╯
> nginx=nginx:1.9.1
deployment.apps/nginx-deployment image updated

$ kubectl describe deploy/nginx-deployment 
Pod Template:
  Labels:  env=demo
  Containers:
   nginx:
    Image:         nginx:1.9.1
```

see result of changing nginx live object (2 is the update change)
```bash
$ kubectl rollout history deploy/nginx-deployment                        ─╯
deployment.apps/nginx-deployment 
REVISION  CHANGE-CAUSE
1         <none>
2         <none> 
```


rollout back
```bash
$ kubectl rollout undo deploy/nginx-deployment                           ─╯
deployment.apps/nginx-deployment rolled back
```

now 2 is nginx version 1.9.1
```bash
kubectl rollout history deploy/nginx-deployment                        ─╯
deployment.apps/nginx-deployment 
REVISION  CHANGE-CAUSE
2         <none>
3         <none>


$ kubectl describe deploy/nginx-deployment 
Pod Template:
  Labels:  env=demo
  Containers:
   nginx:
    Image:         nginx:stable
```


create new deploy from current with new default configs
```bash
$ kubectl create deploy deploy/nginx-new --image=nginx --dry-run=client
deployment.apps/deploy/nginx-new created (dry run)


# generate yamle file 
$ kubectl create deploy deploy/nginx-new --image=nginx --dry-run=client -o y
aml > deploy-new.yaml

# see diff
$ cat deploy-new.yaml                                                    ─╯
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: deploy/nginx-new
  name: deploy/nginx-new
spec:
  replicas: 1
  selector:
    matchLabels:
      app: deploy/nginx-new
  strategy: {}
  template:
    metadata:
      labels:
        app: deploy/nginx-new
    spec:
      containers:
      - image: nginx
        name: nginx
        resources: {}
status: {}


$ cat deployment.yaml                                                    
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx-deployment
  labels:
    env: demo
spec:
  template:
    metadata:
      labels:
        env: demo
    spec:
      containers:
        - name: nginx
          image: nginx:stable
          ports:
            - containerPort: 80
  replicas: 7
  selector:
    matchLabels:
      env: demo
```

