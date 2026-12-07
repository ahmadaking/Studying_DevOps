## 1. ما هو Helm؟

**Helm هو Package Manager لـ Kubernetes**، والـ **Helm Chart** هو Package يحتوي على قوالب وإعدادات Kubernetes Resources اللازمة لنشر تطبيق وإدارته.

يمكن تشبيه Helm بـ:
- `apt` أو `yum` في Linux، لكن لإدارة تطبيقات Kubernetes.
- `docker compose` من ناحية تجميع تعريفات عدة مكونات، مع اختلاف الوظيفة وآلية التشغيل.

Helm لا يشغّل الـ Containers بنفسه، ولا يستبدل Kubernetes. هو يولّد Kubernetes manifests من Templates وValues، ثم يرسلها إلى Kubernetes API.

## 2. المشكلة التي يحلها Helm

لنفترض أن تطبيق Flask يتكون من:
- Deployment لتشغيل Pods.
- Service لتوفير الوصول الشبكي.
- ConfigMap للإعدادات.
- Secret للبيانات الحساسة.
- Ingress لاستقبال HTTP traffic.
- PersistentVolumeClaim عند الحاجة إلى تخزين دائم.

من دون Helm قد يكون تنظيم الملفات هكذا:

```text
kubernetes/
├── deployment.yaml
├── service.yaml
├── configmap.yaml
├── secret.yaml
├── ingress.yaml
└── pvc.yaml
```

وتحتاج إلى تعديل القيم يدوياً بين Development وProduction.

| Configuration | Development | Production |
|---|---:|---:|
| Replicas | 1 | 3 |
| Image tag | dev | v1.2.0 |
| CPU limit | 250m | 1000m |
| Memory limit | 256Mi | 1Gi |
| Ingress | Disabled | Enabled |

Helm يسمح باستخدام Templates واحدة مع Values مختلفة لكل بيئة.

## 3. مكونات Helm Chart

مثال على هيكل Chart:

```text
myapp/
├── Chart.yaml
├── values.yaml
├── charts/
└── templates/
    ├── deployment.yaml
    ├── service.yaml
    ├── ingress.yaml
    └── configmap.yaml
```

### Chart.yaml

ملف تعريف الـ Chart:

```yaml
apiVersion: v2
name: myapp
description: A Helm chart for my Flask application
type: application
version: 0.1.0
appVersion: "1.0.0"
```

الفرق بين:
- `version`: إصدار الـ Helm Chart نفسه.
- `appVersion`: إصدار التطبيق الذي ينشره الـ Chart.

يمكن تحديث Chart من `0.1.0` إلى `0.2.0` دون تغيير إصدار التطبيق.

### values.yaml

يحتوي على القيم الافتراضية التي تستخدمها Templates:

```yaml
replicaCount: 2

image:
  repository: nginx
  tag: "1.27"
  pullPolicy: IfNotPresent

service:
  type: ClusterIP
  port: 80

resources:
  requests:
    cpu: 100m
    memory: 128Mi
  limits:
    cpu: 500m
    memory: 512Mi
```

بدلاً من تثبيت القيم داخل Kubernetes YAML، نجعلها قابلة للتغيير من ملف Values.

### templates/

هنا نضع Kubernetes manifests باستخدام Go Template syntax.

مثال `templates/deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: {{ .Release.Name }}-myapp
spec:
  replicas: {{ .Values.replicaCount }}
  selector:
    matchLabels:
      app: myapp
  template:
    metadata:
      labels:
        app: myapp
    spec:
      containers:
        - name: myapp
          image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
          ports:
            - containerPort: 80
          resources:
            {{- toYaml .Values.resources | nindent 12 }}
```

معاني التعبيرات:
- `{{ .Values.replicaCount }}`: قراءة القيمة من `values.yaml`.
- `{{ .Values.image.repository }}`: قراءة اسم الـ Image repository.
- `{{ .Release.Name }}`: اسم الـ Release الذي تنشره.
- `toYaml`: تحويل قيمة إلى YAML.
- `nindent`: إضافة indentation مع سطر جديد.

Helm يرندر Templates إلى Kubernetes YAML عادي قبل إرسال الموارد إلى Kubernetes API Server.

## 4. الفرق بين Chart وRelease

- **Chart:** الحزمة أو القالب الذي يصف التطبيق والموارد المطلوبة.
- **Release:** نسخة منشورة من Chart داخل Kubernetes Cluster.

يمكن استخدام Chart واحد لإنشاء أكثر من Release، مثلاً:

```bash
helm install myapp-dev ./myapp \
  --namespace dev \
  --create-namespace

helm install myapp-prod ./myapp \
  --namespace prod \
  --create-namespace \
  --set replicaCount=3
```

هنا لدينا Release باسم `myapp-dev` وأخرى باسم `myapp-prod`، ويمكن أن تختلف إعداداتهما.

## 5. أهم أوامر Helm

| Command | الوظيفة |
|---|---|
| `helm version` | معرفة إصدار Helm |
| `helm create myapp` | إنشاء Chart جديد |
| `helm lint ./myapp` | فحص Chart واكتشاف أخطاء شائعة |
| `helm template myapp ./myapp` | توليد YAML محلياً دون نشر |
| `helm install` | تثبيت Release |
| `helm upgrade` | تحديث Release |
| `helm upgrade --install` | تثبيت Release إذا لم تكن موجودة أو تحديثها إذا كانت موجودة |
| `helm list -A` | عرض Releases في جميع Namespaces |
| `helm history myapp` | عرض تاريخ إصدارات Release |
| `helm rollback myapp 1` | الرجوع إلى Revision رقم 1 |
| `helm uninstall myapp` | حذف Release |

من المفيد جداً استخدام `helm template` و`helm lint` قبل النشر، حتى تفحص الناتج وتكتشف أخطاء Templates مبكراً.

مثال:

```bash
helm lint ./myapp

helm template myapp ./myapp \
  --namespace production
```

## 6. إدارة بيئات مختلفة باستخدام Values

يمكن أن يكون تنظيم المشروع هكذا:

```text
myapp/
├── Chart.yaml
├── values.yaml
└── templates/
    ├── deployment.yaml
    ├── service.yaml
    └── ingress.yaml

environments/
├── values-dev.yaml
├── values-staging.yaml
└── values-production.yaml
```

مثال `values-dev.yaml`:

```yaml
replicaCount: 1

image:
  repository: myregistry/myapp
  tag: dev

ingress:
  enabled: false
```

مثال `values-production.yaml`:

```yaml
replicaCount: 3

image:
  repository: myregistry/myapp
  tag: "1.2.0"

ingress:
  enabled: true
```

النشر إلى Production:

```bash
helm upgrade --install myapp ./myapp \
  --namespace production \
  --create-namespace \
  -f environments/values-production.yaml
```

**مهم:** وضع `ingress.enabled: true` في Values لا ينشئ Ingress تلقائياً. يجب أن يحتوي `templates/ingress.yaml` على شرط Template يقرأ هذه القيمة، مثل:

```yaml
{{- if .Values.ingress.enabled }}
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: {{ .Release.Name }}
spec:
  # Add ingressClassName, rules and backend configuration here.
{{- end }}
```

## 7. Helm في CI/CD Pipeline

سير عمل نموذجي:

1. Developer يرفع تغييرات إلى Git.
2. GitHub Actions تشغّل Tests.
3. Pipeline تبني Docker Image.
4. Pipeline ترفع Image إلى Container Registry باستخدام Tag واضح.
5. Helm ينشر الإصدار الجديد على Kubernetes.
6. Kubernetes يدير Deployment وReplicaSets وPods.

مثال أمر نشر:

```bash
helm upgrade --install customer-portal ./helm/customer-portal \
  --namespace production \
  --create-namespace \
  --set image.repository="$IMAGE_REPOSITORY" \
  --set image.tag="$IMAGE_TAG" \
  -f values-production.yaml \
  --wait \
  --timeout 5m
```

في هذا المثال:
- `--set`: يمرر قيماً وقت النشر، وهنا نحدد Image repository وtag.
- `-f`: يحمّل إعدادات البيئة.
- `--wait`: ينتظر حتى تصبح الموارد المدعومة جاهزة، أو تنتهي المهلة.
- `--timeout 5m`: يحدد مهلة الانتظار.

يفضل استخدام Image tags ثابتة وغير قابلة للتغيير، مثل Git commit SHA أو إصدار واضح، بدلاً من الاعتماد على `latest`.

## 8. الفرق بين Docker وKubernetes وHelm وTerraform

| Technology | المسؤولية الأساسية |
|---|---|
| Docker | بناء Container Images وتشغيل Containers |
| Kubernetes | Orchestration وإدارة التطبيقات والـ Containers |
| Helm | Packaging وإدارة نشر Kubernetes Resources |
| Terraform | Provisioning وإدارة Infrastructure مثل الشبكات والـ Clusters والموارد السحابية |

Helm لا يستبدل Terraform؛ غالباً Terraform ينشئ البنية التحتية، وHelm ينشر التطبيقات داخل Kubernetes.

## 9. Helm مقابل Kustomize

كلاهما يساعد على إدارة Kubernetes manifests، لكن أسلوبهما مختلف:

| Helm | Kustomize |
|---|---|
| يستخدم Templates | يستخدم Base وOverlays |
| يعتمد على Values | يعتمد على تعديلات منظمة فوق ملفات YAML |
| لديه مفهوم Releases | لا يحتاج إلى Release concept |
| يدعم Packaging وتوزيع Charts | يركز على تخصيص manifests |
| مناسب لتطبيقات قابلة لإعادة الاستخدام والتوزيع | مناسب لتخصيص manifests حسب البيئة |

يمكن أن تجد Helm وKustomize مستخدمين معاً في نفس المؤسسة أو المشروع.

## 10. ما الذي تحتاج إلى تعلمه كـ Senior DevOps؟

رتّب تعلمك كالتالي:

1. إنشاء Chart باستخدام `helm create`.
2. فهم Go Templates وعمليات التحكم مثل `if` و`with` و`range`.
3. استخدام `values.yaml` وملفات Values خاصة بكل Environment.
4. إنشاء وإدارة Deployment وService وIngress وConfigMap.
5. فهم Releases وUpgrades وRollbacks.
6. استخدام Helm Repositories وتثبيت Third-party Charts.
7. فهم Dependencies وSubcharts.
8. دمج Helm مع CI/CD.
9. Debugging باستخدام:
   - `helm lint`
   - `helm template`
   - `helm get manifest`
   - `helm get values`
   - `helm status`
   - `kubectl describe`
   - `kubectl logs`
10. إدارة Secrets بأمان؛ لا تضع كلمات مرور أو مفاتيح حقيقية في Values محفوظة داخل Git كنص صريح.

## 11. التطبيق العملي المقترح: Customer Portal

الأفضل تطبيق Helm على مشروع Customer Portal الموجود لديك بدلاً من إنشاء تطبيق تجريبي جديد.

![](Attachment/IMG-20261203020909112.png)
هيكل مبدئي:

```text
customer-portal/
├── helm/
│   └── customer-portal/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│           ├── backend-deployment.yaml
│           ├── backend-service.yaml
│           ├── frontend-deployment.yaml
│           ├── frontend-service.yaml
│           └── ingress.yaml
└── environments/
    ├── dev.yaml
    └── production.yaml
```

التطبيق العملي يغطي:
- نشر Flask Backend.
- نشر Nginx Frontend.
- ضبط replicas وresource requests/limits.
- فصل إعدادات Development وProduction.
- تنفيذ Upgrade وRollback.
- دمج Helm مع GitHub Actions.
- فحص صحة التطبيق ومراقبته بعد النشر.

بعد ذلك يمكن إضافة PostgreSQL وRedis وفق طريقة تشغيل مناسبة للبيئة، مع الانتباه إلى أن قواعد البيانات الإنتاجية تحتاج إلى استراتيجية واضحة للـ persistence والـ backup والـ recovery. لا تفترض أن وضع كل شيء داخل Chart واحد هو دائماً أفضل تصميم.

## 12. الخلاصة

احفظ العلاقة التالية:

- Docker يبني الـ Image.
- Kubernetes يشغّل ويدير التطبيق.
- Helm ينظم ويُكرّر طريقة نشر موارد Kubernetes.
- Terraform ينشئ ويدير البنية التحتية التي يعمل عليها النظام.

لا تكتفِ بحفظ أوامر Helm. افهم كيف يحوّل Helm Templates وValues إلى Kubernetes manifests، وكيف تراجع الناتج قبل نشره. هذه هي الفكرة التي ستحتاجها فعلياً في عمل DevOps.
"""
