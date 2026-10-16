أيوه. ولو المقابلة مع **Sarmad** قريبة، فأنا لا أنصحك الآن أن تحاول "تتعلم Kubernetes وAWS وTerraform بالكامل". ده هيضيع وقتك.

أنت عندك أساس Production قوي بالفعل. المطلوب في الأيام القادمة هو **سد الفجوات التي ستظهر في المقابلة**، وليس تحويلك إلى Kubernetes Engineer في أسبوع.

وبناءً على الـJD الخاص بـSarmad، أرتب الأولويات هكذا:

### الأولوية

1. **Kubernetes — أهم فجوة**
2. **AWS fundamentals**
3. **Terraform / IaC**
4. **ArgoCD / GitOps**
5. **DevOps architecture & troubleshooting**
6. **Observability**
7. DevSecOps
8. تفاصيل أقل أهمية مثل Ruby/Azure

---

# 1. أول شيء: Kubernetes — لا تذاكره كـ course

أنت محتاج توصل لمرحلة تستطيع فيها شرح هذا السيناريو:

```
Developer
   │
   ▼
GitHub
   │
   ▼
GitHub Actions
   │
   ├── Test
   ├── Build
   ├── Docker Image
   └── Push
          │
          ▼
     Container Registry
          │
          ▼
       ArgoCD
          │
          ▼
     Kubernetes Cluster
          │
    ┌─────┴─────┐
    ▼           ▼
 Deployment   Service
    │
    ▼
   Pods
    │
    ▼
 Application
```

لو سألوك:

> How would you deploy a containerized application to Kubernetes?

تقدر تمشي معهم في الصورة دي من البداية للنهاية.

### لازم تفهم عمليًا:

- Pod
- Deployment
- ReplicaSet
- Service
- ConfigMap
- Secret
- Namespace
- Ingress
- PersistentVolume / PVC
- Requests / Limits
- Liveness probe
- Readiness probe
- Startup probe
- Rolling update
- `kubectl`
- basic scheduling
- basic networking

**مش مطلوب الآن** تدخل في تفاصيل Kubernetes internals العميقة.

---

# 2. استغل Customer Portal بتاعك

وده في رأيي **أقوى شيء ممكن تعمله الآن**.

بدل ما تعمل Kubernetes Lab منفصل لا علاقة له بخبرتك، خذ مشروعك الحالي.

أنت عندك أصلًا:

```
Customer Portal
├── Flask application
├── PostgreSQL
├── Nginx
├── Monitoring
├── Prometheus
└── Grafana
```

اعمل له نسخة Kubernetes.

مثلًا:

```
k8s/
├── namespace.yaml
├── deployment.yaml
├── service.yaml
├── configmap.yaml
├── secret.yaml
├── ingress.yaml
├── postgres/
│   ├── deployment.yaml
│   └── pvc.yaml
└── monitoring/
```

حتى لو النسخة الأولى بسيطة جدًا.

ثم شغل:

```
kubectl get pods
kubectl get deployments
kubectl get services
kubectl describe pod ...
kubectl logs ...
kubectl exec ...
```

واعمل **intentional failures**:

- Pod CrashLoopBackOff
- ImagePullBackOff
- Service لا يصل للـPod
- readiness probe تفشل
- container يستهلك memory
- wrong ConfigMap
- wrong Secret

وبعدين أصلحها.

ده سيحول كلامك في المقابلة من:

> "I studied Kubernetes."

إلى:

> "I deployed my Customer Portal on Kubernetes and troubleshot issues such as..."

وده فرق ضخم جدًا.

---

# 3. AWS: لا تحاول إنهاء Cloud Practitioner

أنت حاليًا بتدرس AWS Cloud Practitioner.

**استمر، لكن غيّر طريقة الدراسة للمقابلة.**

Sarmad كتبت:

> AWS cloud and infrastructure automation

إذن ركز على:

### Compute

- EC2
- AMI
- Auto Scaling
- Load Balancer

### Networking

- VPC
- Public/private subnet
- Route table
- Internet Gateway
- NAT Gateway
- Security Group
- NACL

### IAM

- User
- Role
- Policy
- Least privilege

### Storage

- S3
- EBS

### Database

- RDS

### Monitoring

- CloudWatch

والأهم:

**اربط AWS بما تعرفه بالفعل.**

مثلاً:

> How would you deploy a production application on AWS?

تقدر تقول:

```
Route 53
   ↓
ALB
   ↓
Kubernetes / EC2
   ↓
Application
   ↓
RDS PostgreSQL
   ↓
S3
```

وتشرح لماذا كل component موجود.

---

# 4. Terraform — لا تذاكر Terraform كله

يكفي جدًا في البداية أن تستطيع بناء:

```
VPC
 ├── Subnets
 ├── Security Groups
 └── EC2
```

وتفهم:

```
resource
variable
output
provider
module
state
plan
apply
destroy
```

وتستطيع شرح:

### ما هو Terraform state؟

### الفرق بين:

```
terraform plan
terraform apply
terraform destroy
```

### لماذا Infrastructure as Code؟

### Terraform vs Ansible؟

### Terraform vs CloudFormation؟

### ما معنى idempotency؟

لو استطعت الإجابة على هذه الأسئلة بثقة، فأنت قطعت جزءًا كبيرًا من فجوة Terraform للمقابلة.

---

# 5. ArgoCD — مهم جدًا بالنسبة لك

لأن Sarmad تذكر:

> GitLab, ArgoCD

وفي الـSenior Sarmad الذي وجدته على LinkedIn، عندك بالفعل شخص لديه خبرة قوية في ArgoCD/Kubernetes.

فممكن جدًا تكون هذه من التقنيات الموجودة فعلًا في الفريق.

افهم فقط نموذج:

```
Git
 │
 │ desired state
 ▼
GitOps Repository
 │
 ▼
ArgoCD
 │
 │ reconcile
 ▼
Kubernetes
```

وافهم:

**CI ≠ CD**

GitHub Actions:

```
Build
Test
Scan
Push image
```

ArgoCD:

```
Observe Git
      ↓
Compare desired state
      ↓
Kubernetes actual state
      ↓
Sync
```

وسؤال ممتاز ممكن يأتي:

> Why use ArgoCD instead of deploying directly from GitHub Actions?

لازم تكون قادرًا على الإجابة.

---

# 6. ركز جدًا على Troubleshooting

دي نقطة **أنت عندك فيها أفضلية حقيقية**.

ممكن المقابلة لا تكون:

> "What is Kubernetes?"

بل:

> "The application is down. How would you troubleshoot it?"

هنا خبرتك الحالية مهمة جدًا.

اتبع منهج:

```
Is the service reachable?
        ↓
DNS?
        ↓
Network?
        ↓
Load Balancer / Nginx?
        ↓
Application?
        ↓
Container?
        ↓
Database?
        ↓
Logs?
        ↓
Metrics?
```

وفي Kubernetes:

```
Ingress
   ↓
Service
   ↓
Endpoints
   ↓
Pod
   ↓
Container
   ↓
Application
```

لو الـPod شغال لكن التطبيق لا يعمل:

```
kubectl get pods
kubectl describe pod
kubectl logs
kubectl get svc
kubectl get endpoints
```

دي أسئلة مناسبة جدًا لخبرتك.

---

# 7. Observability

عندك أصلًا خبرة Monitoring.

حولها إلى لغة SRE/Cloud Native.

راجع:

### Metrics

Prometheus

### Visualization

Grafana

### Logs

ELK / Loki

### Tracing

Tempo / OpenTelemetry

وافهم:

**Logs ≠ Metrics ≠ Traces**

وكمان:

- Alerting
- SLI
- SLO
- SLA
- MTTR
- availability
- latency
- error rate

مش لازم تبقى SRE expert، لكن لازم تكون قادرًا على النقاش.

---

# 8. DevSecOps

الـJD عند Sarmad يذكر DevSecOps.

راجع pipeline بالشكل ده:

```
Code
 ↓
SAST
 ↓
Dependency Scan
 ↓
Build
 ↓
Container Scan
 ↓
Push Image
 ↓
Deploy
 ↓
Runtime Monitoring
```

وافهم أمثلة:

- Trivy
- SAST
- dependency scanning
- secrets scanning
- image scanning

---

# 9. أهم شيء: لا تخفي فجوة Kubernetes

لو سألوك:

> How much Kubernetes experience do you have?

**لا تقل:**

> "I have strong Kubernetes experience."

وأنت لم تستخدمه production.

الأفضل:

> "My strongest production experience so far has been Linux infrastructure, Docker, CI/CD, PostgreSQL, monitoring and automation. Kubernetes is an area I'm currently transitioning into, and I've been building hands-on deployments and labs around it."

ثم تكمل بما بنيته فعليًا.

ده أفضل بكثير من bluffing.

---

# خطة 7 أيام لو المقابلة قريبة

لو عندك أسبوع تقريبًا، أعمل الآتي:

|اليوم|التركيز|
|---|---|
|Day 1|Kubernetes fundamentals + kubectl|
|Day 2|Deploy Customer Portal على Kubernetes|
|Day 3|Kubernetes troubleshooting|
|Day 4|AWS networking + IAM + EC2 + RDS|
|Day 5|Terraform + IaC|
|Day 6|ArgoCD + GitOps + CI/CD architecture|
|Day 7|Mock interviews + مراجعة|

والـCustomer Portal يكون هو **المشروع المحوري**.

---

# لكن عندي لك نقطة أهم

أنا لا أريدك تدخل Sarmad بعقلية:

> "أنا ناقصني AWS + Kubernetes + Terraform."

ادخل بعقلية:

> **"أنا Production DevOps Engineer عندي 4+ سنوات، وأقوم الآن بنقل خبرتي إلى Cloud Native."**

لأن دي الحقيقة الأقرب لوصف خبرتك.

أنت بالفعل تعرف:

**Linux → Production → Networking → Nginx → PostgreSQL → Docker → CI/CD → Monitoring → Automation → Troubleshooting**

والذي ينقصك أساسًا هو:

**AWS + Kubernetes + Terraform + GitOps**

وده **امتداد طبيعي جدًا** للخبرة التي عندك، وليس بداية DevOps من الصفر.

### ولو عندك 3–5 أيام فقط

لا تفتح 10 كورسات.

اعمل **مشروع واحد صغير جدًا**:

```
Customer Portal
      │
      ▼
Docker
      │
      ▼
Kubernetes
      │
      ▼
GitHub Actions
      │
      ▼
Container Registry
      │
      ▼
ArgoCD
      │
      ▼
Kubernetes
```

ثم حضّر نفسك لشرح **لماذا صممت كل جزء بهذه الطريقة، وكيف ستكتشف المشكلة إذا حدث failure**.

هذا في رأيي سيكون **أعلى عائد على وقتك قبل مقابلة Sarmad**.