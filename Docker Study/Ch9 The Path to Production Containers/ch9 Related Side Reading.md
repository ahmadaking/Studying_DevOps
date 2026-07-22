# [1.] CVEs


## أولًا: ما هو CVEs؟

**CVE** اختصار لـ:

> **Common Vulnerabilities and Exposures**

أي:

> **الثغرات الأمنية والتعرّضات الشائعة**.

يمكن اعتبار CVE **رقمًا تعريفيًا عالميًا لثغرة أمنية معروفة**.

مثال:

```
CVE-2021-44228
```

وهو الرقم التعريفي لثغرة **Log4Shell** الشهيرة.

كل CVE له:

- رقم فريد.
- وصف للثغرة.
- درجة خطورة (CVSS Score).
- البرامج والإصدارات المتأثرة.
- طرق الإصلاح.

---

### مثال

لنفترض أنك بنيت صورة Docker:

```
FROM ubuntu:20.04
```

قد تحتوي هذه الصورة على مكتبة بها ثغرة أمنية.

عند فحص الصورة بأداة مثل:

- Trivy
- Docker Scout
- Grype

قد تظهر النتيجة:

```
CVE-2024-12345
Severity: HIGH
Package: openssl
Installed Version: 3.0.2
Fixed Version: 3.0.4
```

أي أن مكتبة OpenSSL الموجودة داخل الصورة تحتوي على ثغرة معروفة.

---

### لماذا تهم DevOps؟

قبل نشر صورة Docker إلى الإنتاج، يقوم الـ CI غالبًا بفحصها بحثًا عن CVEs.

إذا كانت هناك ثغرات خطيرة، قد يفشل الـ Pipeline حتى يتم تحديث الصورة أو الحزم.

---

## ثانيًا: ما المقصود بـ CI builds؟

**CI** اختصار لـ:

> **Continuous Integration**

أي:

> **التكامل المستمر**.

و**Build** تعني:

> **عملية بناء المشروع**.

إذًا:

> **CI builds** تعني **عمليات البناء التي ينفذها نظام الـ CI تلقائيًا**.

---

### مثال عملي

أنت تكتب كودًا ثم:

```
Git Commit

↓

Git Push

↓

GitHub Actions يبدأ

↓

Build Docker Image

↓

Run Tests

↓

Security Scan

↓

Push Image
```

الجزء الذي يبني المشروع أو صورة Docker يسمى:

> **CI Build**

---

### مثال باستخدام GitHub Actions

```
jobs:
  build:
    steps:
      - uses: actions/checkout@v4

      - run: docker build -t myapp .
```

هذا هو **CI Build**.

إذا نجح، ينتقل إلى الخطوات التالية مثل الاختبارات أو النشر.

---

## العلاقة بينهما

في المشاريع الاحترافية يكون الـ Pipeline غالبًا:

```
Developer

↓

Git Push

↓

CI Build

↓

Run Unit Tests

↓

Scan CVEs

↓

Push Docker Image

↓

Deploy
```

أي أن **CI Build** يبني الصورة، ثم تُفحص الصورة لاكتشاف أي **CVEs** قبل السماح بنشرها إلى بيئة الإنتاج.

---

### الخلاصة

|المصطلح|المعنى|
|---|---|
|**CVE**|معرف عالمي لثغرة أمنية معروفة (مثل `CVE-2024-12345`).|
|**CVEs**|مجموعة من الثغرات الأمنية المعروفة التي قد تؤثر على نظام أو برنامج أو صورة Docker.|
|**CI**|Continuous Integration (التكامل المستمر).|
|**CI Build**|عملية البناء التي ينفذها نظام الـ CI تلقائيًا عند كل Push أو Pull Request، مثل بناء صورة Docker وتشغيل الاختبارات.|

---
---

# [2.] What is `cosign`?

**Cosign** هو أداة مفتوحة المصدر لتوقيع (Sign) والتحقق (Verify) من صور الحاويات (Container Images) والـ Artifacts الأخرى، وهي جزء من مشروع **Sigstore**.

الفكرة الأساسية هي:

> **كيف تتأكد أن صورة Docker التي ستشغلها هي فعلًا الصورة التي بناها فريقك، ولم يتم التلاعب بها؟**

---

## لماذا نحتاج Cosign؟

تخيل أن لديك هذا الـ Pipeline:

```
Developer
    │
    ▼
GitHub Actions
    │
    ▼
Build Docker Image
    │
    ▼
Push إلى Registry
```

كيف يتأكد Kubernetes لاحقًا أن الصورة الموجودة في الـ Registry لم يتم استبدالها بصورة خبيثة؟

هنا يأتي دور **Cosign**.

---

## ماذا يفعل؟

بعد بناء الصورة:

```
docker build -t myapp:v1 .
```

ثم رفعها:

```
docker push myapp:v1
```

يقوم Cosign بإضافة **توقيع رقمي (Digital Signature)** للصورة.

فيصبح التسلسل:

```
Build Image
      │
      ▼
Push Image
      │
      ▼
Sign Image (Cosign)
      │
      ▼
Registry
```

---

## عند النشر

قبل تشغيل الصورة يمكن التحقق منها:

```
Registry

↓

Verify Signature

↓

إذا التوقيع صحيح
    ↓
Deploy

إذا التوقيع خاطئ
    ↓
رفض التشغيل
```

---

## مثال

توقيع صورة:

```
cosign sign docker.io/myuser/myapp:v1
```

التحقق منها:

```
cosign verify docker.io/myuser/myapp:v1
```

إذا كانت الصورة معدلة بعد التوقيع:

```
Verification failed
```

---

## ما المشكلة التي يحلها؟

بدون Cosign:

```
Registry

myapp:v1
```

من الذي بناها؟

هل هي من فريقك؟

هل عدلها أحد؟

لا تعرف.

---

مع Cosign:

```
Image

+

Digital Signature
```

يمكنك التأكد أن:

- الصورة من المصدر الصحيح.
- لم يتم تعديلها.
- هي نفسها التي خرجت من الـ CI Pipeline.

---

## كيف يختلف عن SHA256؟

كل صورة Docker لها Digest مثل:

```
sha256:abc123...
```

هذا يضمن سلامة المحتوى (Integrity)، لكنه **لا يخبرك من الذي أنشأ الصورة**.

أما Cosign فيضيف **إثباتًا لهوية الجهة التي وقعت الصورة**، بالإضافة إلى ضمان عدم تغييرها بعد التوقيع.

---

## أين يستخدم؟

غالبًا داخل الـ CI/CD:

```
GitHub Actions

↓

Build Image

↓

Run Tests

↓

Scan CVEs

↓

Sign Image (Cosign)

↓

Push Registry

↓

Deploy
```

---

## العلاقة مع Kubernetes

في البيئات المتقدمة، يمكن إعداد Kubernetes بحيث:

> لا يسمح بتشغيل أي صورة إلا إذا كان توقيع Cosign صحيحًا.

وهذا يمنع تشغيل صور غير موثوقة أو تم العبث بها.

---

## لماذا أصبح مشهورًا؟

لأنه جزء من مشروع **Sigstore**، وهو مشروع مفتوح المصدر تدعمه جهات كبيرة مثل Google وRed Hat وChainguard وغيرهم، وأصبح من الأدوات الأساسية في مجال **Software Supply Chain Security**.

---

## خلاصة

| المصطلح           | المعنى                                                                                                     |
| ----------------- | ---------------------------------------------------------------------------------------------------------- |
| **Cosign**        | أداة لتوقيع والتحقق من صور Docker والـ Artifacts.                                                          |
| **الغرض**         | إثبات أن الصورة أصلية ولم يتم تعديلها بعد بنائها.                                                          |
| **يستخدم في**     | CI/CD، Kubernetes، وتأمين سلسلة توريد البرمجيات (Software Supply Chain Security).                          |
| **ليس بديلًا عن** | فحص الثغرات (مثل Trivy أو Docker Scout)، بل يُستخدم معه لتوفير كلٍ من **سلامة المحتوى** و**أصالة المصدر**. |

---
---

# [3.] What is `Docker Content Trust`?

## ما هو Docker Content Trust؟

**Docker Content Trust** هي ميزة في Docker تسمح لك **بتوقيع (Sign)** صور Docker والتحقق من أنها أصلية ولم يتم التلاعب بها.

فكرتها مشابهة جدًا لـ **Cosign**، لكنها تعتمد على نظام مختلف وأقدم.

---

## لماذا نحتاجها؟

تخيل أن لديك Registry يحتوي على:

```
mycompany/api:v1
```

كيف تعرف أن هذه الصورة:

- هي التي بناها فريقك؟
- لم يستبدلها أحد بصورة خبيثة؟
- لم يتم تعديلها بعد رفعها؟

بدون توقيع، لا توجد طريقة قوية لإثبات ذلك.

---

## كيف تعمل؟

### بدون Docker Content Trust

```
Developer
     │
     ▼
Build Image
     │
     ▼
Push Registry
```

أي شخص يستطيع سحب الصورة، لكن لا يوجد إثبات لهوية ناشرها.

---

### مع Docker Content Trust

```
Developer
     │
     ▼
Build Image
     │
     ▼
Sign Image
     │
     ▼
Push Registry
```

وعند السحب:

```
docker pull

      │
      ▼

Verify Signature

      │
      ├── صحيح → يسمح بالسحب
      │
      └── خاطئ → يرفض السحب
```

---

## كيف يتم تفعيله؟

بتفعيل المتغير:

```
export DOCKER_CONTENT_TRUST=1
```

بعدها:

```
docker pull nginx
```

سيقوم Docker بالتحقق من التوقيع.

إذا لم يكن للصورة توقيع موثوق فقد يفشل السحب.

---

## ما علاقة Docker Content Trust بـ Cosign؟

اليوم، في المشاريع الحديثة، أصبح **Cosign** هو الخيار المفضل.

### Docker Content Trust

- أقدم.
- يعتمد على **Notary v1**.
- مرتبط بنظام Docker.
- لم يعد محور التطوير الأساسي.

### Cosign

- أحدث.
- جزء من مشروع **Sigstore**.
- يدعم صور Docker وأنواعًا أخرى من الـ Artifacts.
- أصبح المعيار الأكثر شيوعًا في Kubernetes وسلاسل توريد البرمجيات الحديثة.

---

## أيهما أتعلم؟

إذا كنت تتعلم DevOps اليوم:

1. افهم فكرة **Docker Content Trust** لأنها قد تظهر في الكتب أو المقابلات.
2. ركز عمليًا على **Cosign**، لأنه الأكثر استخدامًا في البيئات الحديثة.

---

## مقارنة سريعة

| Docker Content Trust             | Cosign                                                                                                                             |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| أقدم                             | أحدث                                                                                                                               |
| يعتمد على Notary v1              | يعتمد على Sigstore                                                                                                                 |
| خاص بمنظومة Docker               | يعمل مع Docker وغيرها من الـ Artifacts                                                                                             |
| استخدامه أقل في المشاريع الجديدة | أصبح الخيار الشائع في Kubernetes وCI/CD                                                                                            |
| يوقع صور Docker ويتحقق منها      | يوقع الصور ويتحقق منها، ويدعم ميزات أحدث مثل التوقيع بدون إدارة مفاتيح محلية (Keyless Signing) وإرفاق بيانات إضافية (Attestations) |

**الخلاصة:** كلاهما يهدف إلى **ضمان أصالة وسلامة صور Docker**، لكن إذا كنت تبني مهارات تناسب سوق العمل الحالي، فاجعل **Cosign** هو تركيزك الأساسي، مع معرفة أن Docker Content Trust هو الجيل الأقدم من نفس الفكرة.

---
---

# [4.] 12-Factor App

الـ **12-Factor App** هو مجموعة من **12 مبدأً** نُشرت عام 2011 بواسطة فريق Heroku لوصف كيفية بناء تطبيقات سحابية (Cloud-Native Applications) تكون سهلة النشر، والتوسع، والصيانة.

هذه المبادئ أصبحت أساسًا لكثير من ممارسات Docker وKubernetes الحديثة.

---

## المبادئ الـ 12

|#|المبدأ|الفكرة|
|---|---|---|
|1|Codebase|لكل تطبيق مستودع (Repository) واحد، ويمكن نشره في عدة بيئات.|
|2|Dependencies|أعلن عن جميع الاعتمادات (Dependencies) بشكل صريح، ولا تعتمد على ما هو مثبت على النظام.|
|3|Config|خزّن الإعدادات في Environment Variables، وليس داخل الكود.|
|4|Backing Services|تعامل مع قواعد البيانات وRedis وغيرها كخدمات يمكن استبدالها بسهولة.|
|5|Build, Release, Run|افصل مراحل البناء (Build) والنشر (Release) والتشغيل (Run).|
|6|Processes|شغّل التطبيق كعملية (Process) عديمة الحالة (Stateless).|
|7|Port Binding|اجعل التطبيق يستمع على منفذ (Port) بنفسه، ولا يعتمد على Web Server خارجي.|
|8|Concurrency|زد عدد النسخ (Scale Out) بتشغيل عدة عمليات أو حاويات.|
|9|Disposability|يجب أن يبدأ التطبيق بسرعة ويتوقف بسرعة وبشكل نظيف.|
|10|Dev/Prod Parity|اجعل بيئات التطوير والاختبار والإنتاج متشابهة قدر الإمكان.|
|11|Logs|لا تدِر ملفات اللوج بنفسك؛ اطبع اللوج إلى `stdout` و`stderr`.|
|12|Admin Processes|شغّل المهام الإدارية (مثل Migration) كعمليات منفصلة لمرة واحدة.|

---

## المبدأ رقم 11: Logs

هذا هو المقصود في الفقرة التي تقرأها.

الـ 12-Factor يقول:

> **التطبيق لا يجب أن يهتم بتخزين ملفات اللوج.**

أي **لا تكتب ملفات مثل:**

```
/app/logs/app.log
```

أو

```
/var/log/myapp.log
```

بدلاً من ذلك:

اطبع اللوج مباشرة إلى:

- `stdout`
- `stderr`

مثلاً في Python:

```
print("Application started")
```

أو باستخدام `logging.StreamHandler(sys.stdout)`.

---

### لماذا؟

لأن Docker يلتقط تلقائيًا:

```
stdout

stderr
```

ثم يمكنك رؤيتها:

```
docker logs my-container
```

---

وفي Kubernetes:

```
Application

↓

stdout

↓

Container Runtime

↓

kubectl logs

↓

Fluent Bit

↓

Elasticsearch

↓

Grafana / Kibana
```

التطبيق لا يعرف شيئًا عن Elasticsearch أو CloudWatch أو Loki.

كل ما يفعله هو:

```
print()
```

أو

```
logger.info()
```

---

## ماذا يقصد بـ Structured Logs؟

بدلاً من:

```
User login
```

اكتب شيئًا منظمًا مثل JSON:

```
{
  "level": "INFO",
  "user": "ahmad",
  "action": "login"
}
```

أو:

```
{
  "timestamp": "2026-07-21T10:00:00Z",
  "level": "ERROR",
  "service": "api",
  "message": "Database connection failed"
}
```

فتستطيع أن تبحث بسهولة عن:

- كل رسائل ERROR.
- كل عمليات Login.
- كل أحداث Service معينة.

---

## لماذا هذا مهم في Docker؟

إذا كتبت اللوج داخل ملف:

```
/app/logs/app.log
```

فقد تواجه مشاكل مثل:

- امتلاء القرص.
- الحاجة إلى Log Rotation.
- صعوبة جمع اللوج من عدة حاويات.

أما إذا استخدمت:

```
stdout
```

فإن Docker أو Kubernetes أو CloudWatch أو Fluentd يتولون جمع اللوج وإدارته.

---

## علاقة هذا بـ Docker

إذا كان التطبيق يطبع إلى:

```
stdout
```

فيمكنك ببساطة:

```
docker logs container-name
```

وفي Compose:

```
docker compose logs -f
```

ولا تحتاج إلى الدخول إلى الحاوية والبحث عن ملفات اللوج.

---

## لماذا يسمى "12-Factor"؟

لأنه يحتوي على **12 مبدأً**، وليس لأن الرقم له معنى خاص.

رغم أنه كُتب منذ سنوات، إلا أن معظم هذه المبادئ أصبحت الأساس الذي تُبنى عليه التطبيقات الحديثة باستخدام Docker وKubernetes.

إذا كنت تتجه نحو DevOps أو Cloud، فهذه المبادئ ليست مجرد نظرية، بل ستلاحظ أنها تتكرر في Docker وCompose وKubernetes وCI/CD بشكل مستمر، وخاصة مبادئ **Configuration** و**Logs** و**Build/Release/Run** و**Dev/Prod Parity**.


---
----

# [5.] Hadolint

**Hadolint** هو أداة **Linting** لملفات **Dockerfile**.

يمكن اعتباره مثل:

- **ESLint** لـ JavaScript.
- **Pylint** لـ Python.
- **ShellCheck** لـ Bash.

لكن خاص بـ **Dockerfile**.

---

## ماذا يفعل؟

يقوم بتحليل Dockerfile ويخبرك إذا كنت تكتب شيئًا:

- غير صحيح.
- غير آمن.
- غير مطابق لأفضل الممارسات (Best Practices).
- سيئ للأداء.
- قد يسبب مشاكل في الـ CI أو الإنتاج.

---

### مثال

لنفترض أن لديك:

```
FROM ubuntu

RUN apt-get update
RUN apt-get install -y nginx
```

يشير Hadolint إلى مشكلة مثل:

> لا تستخدم `apt-get update` في أمر منفصل عن `apt-get install`.

والأفضل هو:

```
FROM ubuntu

RUN apt-get update && \
    apt-get install -y nginx && \
    rm -rf /var/lib/apt/lists/*
```

السبب:

- يمنع مشاكل الـ Cache.
- يقلل حجم الصورة.
- يلتزم بأفضل الممارسات.

---

### مثال آخر

```
FROM python:latest
```

سيحذرك:

> لا تستخدم `latest`.

لأن:

```
FROM python:3.12-alpine
```

أكثر استقرارًا وقابلية لإعادة إنتاج نفس البيئة (Reproducibility).

---

### مثال ثالث

```
RUN apt-get install python3
```

سينبهك إلى أنه من الأفضل استخدام:

```
RUN apt-get install -y python3
```

حتى لا يتوقف البناء منتظرًا إدخال المستخدم.

---

## كيف يعمل؟

نفترض لديك:

```
Dockerfile
```

تشغل:

```
hadolint Dockerfile
```

فيعطيك:

```
DL3008 Use pinned versions in apt-get install

DL3007 Using latest is discouraged

DL3009 Delete the apt lists after installing
```

---

## ما معنى الأكواد مثل DL3007؟

كل قاعدة في Hadolint لها رقم.

مثلاً:

|الكود|المعنى|
|---|---|
|DL3007|تجنب استخدام `latest`.|
|DL3008|ثبّت إصدارات الحزم (Pin Versions).|
|DL3009|احذف ملفات `apt` المؤقتة بعد التثبيت.|
|DL3025|استخدم صيغة JSON مع `CMD` و`ENTRYPOINT` (مثل `CMD ["python", "app.py"]`).|

---

## هل تستخدمه الشركات؟

نعم، كثير من الشركات تضيفه إلى CI/CD.

مثلاً:

```
Git Push
      │
      ▼
GitHub Actions
      │
      ▼
Hadolint
      │
      ├── أخطاء
      │      ▼
      │   Fail Pipeline
      │
      ▼
Docker Build
      ▼
Tests
      ▼
Security Scan
      ▼
Deploy
```

إذا وجد مشاكل خطيرة، قد يمنع بناء الصورة.

---

## هل يفحص الأمان؟

**ليس بشكل مباشر.**

Hadolint يركز على:

- جودة Dockerfile.
- أفضل الممارسات.
- بعض النصائح الأمنية.

أما البحث عن **CVEs** داخل الصورة فيتم بأدوات مثل:

- **Trivy**
- **Docker Scout**
- **Grype**

---

## تثبيته

على Ubuntu:

```
sudo wget -O /usr/local/bin/hadolint \
https://github.com/hadolint/hadolint/releases/latest/download/hadolint-Linux-x86_64

sudo chmod +x /usr/local/bin/hadolint
```

ثم:

```
hadolint Dockerfile
```

---

## مثال على Dockerfile جيد

```
FROM python:3.12-alpine

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

USER nobody

CMD ["python", "app.py"]
```

Hadolint سيجد فيه أخطاء أقل بكثير مقارنةً بـ Dockerfile مكتوب بشكل عشوائي.

---

## هل يجب أن تتعلمه؟

**نعم، لكن ليس كموضوع مستقل.**

بما أنك انتهيت تقريبًا من Docker وتستعد لـ Kubernetes، يكفي أن:

1. تثبته.
2. تشغله على كل Dockerfile تكتبه.
3. تقرأ كل تحذير وتحاول فهم سببه.

بهذه الطريقة ستتعلم أفضل ممارسات كتابة Dockerfile بشكل عملي، وهو ما تفعله كثير من فرق DevOps في المشاريع الحقيقية.

---
---

# [6.] ArgoCD

**Argo CD** هو أحد أشهر أدوات **GitOps** للنشر على Kubernetes.

إذا أردت تلخيصه في جملة واحدة:

> **Argo CD يجعل Git هو المصدر الوحيد للحقيقة (Single Source of Truth)، ويقوم تلقائيًا بمزامنة Kubernetes مع ما هو موجود في Git.**

---

## المشكلة التي يحلها

الطريقة التقليدية:

```
Developer
      │
      ▼
kubectl apply -f deployment.yaml
```

المشكلة:

- من قام بالنشر؟
- هل الكلاستر مطابق لما في Git؟
- هل قام أحد بتعديل الكلاستر يدويًا؟
- كيف أرجع للإصدار السابق؟

---

## مع Argo CD

بدلًا من:

```
kubectl apply
```

يصبح:

```
Developer

↓

Git Push

↓

Git Repository

↓

Argo CD يراقب Git

↓

Kubernetes
```

أي أن Argo CD يراقب الـ Git باستمرار.

إذا وجد تغييرًا:

```
replicas: 3
```

يقوم تلقائيًا بتطبيقه على Kubernetes.

---

## مثال

لديك Repository:

```
myapp/
│
├── deployment.yaml
├── service.yaml
└── ingress.yaml
```

غيرت:

```
replicas: 3
```

ثم:

```
git push
```

بعد ثوانٍ:

```
Argo CD

↓

يلاحظ التغيير

↓

kubectl apply

↓

Deployment Updated
```

بدون أن تدخل إلى السيرفر.

---

## ما معنى GitOps؟

GitOps تعني:

> Git هو المكان الوحيد الذي يحدد شكل النظام.

أي لا تعدل Kubernetes يدويًا.

كل شيء يتم من خلال:

```
Git

↓

Pull Request

↓

Merge

↓

Deployment
```

---

## مراقبة الانحراف (Drift Detection)

لنفترض أن شخصًا نفذ:

```
kubectl scale deployment api --replicas=10
```

لكن Git يحتوي على:

```
replicas: 3
```

Argo CD سيكتشف:

```
Git

replicas = 3

Kubernetes

replicas = 10
```

ويعتبر أن هناك **Drift** (انحراف).

إذا كان Auto Sync مفعّلًا:

سيعيد:

```
10

↓

3
```

حتى يعود الكلاستر مطابقًا لـ Git.

---

## واجهة جميلة

من أشهر أسباب شعبية Argo CD أنه يمتلك Web UI.

ترى فيها:

```
Application

✓ Healthy

✓ Synced
```

أو

```
Out Of Sync
```

أو

```
Degraded
```

فتعرف حالة التطبيقات بسرعة.

---

## مع Helm

يمكنه نشر:

```
Helm Charts
```

وليس فقط YAML.

---

## مع Kustomize

يمكنه أيضًا نشر:

```
Kustomize
```

بدون أي مشكلة.

---

## دورة العمل الكاملة

```
Developer

↓

Git Push

↓

GitHub

↓

CI

Build Docker Image

↓

Push Registry

↓

Update Helm Values

↓

Git Commit

↓

Argo CD

↓

Deploy

↓

Kubernetes
```

لاحظ أن:

Argo CD **لا يبني الصور**.

ولا يشغل الاختبارات.

ولا يعمل Security Scan.

هذه وظيفة الـ CI.

هو مسؤول فقط عن:

> **Deployment.**

---

## العلاقة مع GitHub Actions

GitHub Actions:

```
Build

Test

Docker Build

Push Image
```

Argo CD:

```
Deployment

Sync

Rollback

Drift Detection
```

لهذا يستخدمان معًا دائمًا تقريبًا.

---

## هل هو بديل لـ Jenkins؟

لا.

|Jenkins / GitHub Actions|Argo CD|
|---|---|
|Build|❌|
|Test|❌|
|Docker Build|❌|
|Push Image|❌|
|Deploy to Kubernetes|✅|
|GitOps|✅|
|Drift Detection|✅|

---

## أين يستخدم؟

تقريبًا في معظم الشركات التي تستخدم Kubernetes ستجد أحد هذين:

- Argo CD
- Flux CD

وأكثرهما انتشارًا حاليًا هو:

> ⭐ **Argo CD**

---

## أين يأتي في Roadmap؟

إذا رسمنا الطريق الكامل:

```
Linux

↓

Docker

↓

Docker Compose

↓

Kubernetes

↓

Helm

↓

GitHub Actions

↓

Argo CD

↓

Terraform
```

أنت الآن تقريبًا هنا:

```
Linux
   ↓
Docker ✅
   ↓
Docker Compose ✅
   ↓
Kubernetes ← الخطوة القادمة
```

لذلك **لا تبدأ Argo CD الآن**.

ابدأ به **بعد أن تتعلم Kubernetes وHelm**، لأن Argo CD يعتمد على فهمك لكيفية نشر التطبيقات على Kubernetes أولًا.