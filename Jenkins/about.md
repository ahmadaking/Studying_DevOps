# [Q1] كلمنى عن jencins اللى بنعمل بيه ci/cd


## [A1]
بما إنك بتتعلم Docker حالياً وهدفك تشتغل كـ DevOps بمستوى أعلى، فـ Jenkins هيكون من أهم الأدوات اللي هتتعامل معاها. وبعد ما تخلص Docker هتلاقي تعلم Jenkins أسهل بكتير.

### ما هو Jenkins؟

Jenkins هو **Automation Server** مفتوح المصدر، وظيفته الأساسية إنه يشغل أي خطوات متكررة في عملية تطوير ونشر البرامج بدون تدخل بشري. أشهر استخدام له هو تنفيذ **CI/CD Pipelines**.

ببساطة، بدل ما المطور يعمل Build وTest وDeploy بإيده، Jenkins يعملهم تلقائياً.

---

### يعنى إيه CI/CD؟

لنفترض عندك مطور عمل تعديل في الكود.

بدون Jenkins:

```
Developer    |    | git push    |Admin يدخل السيرفر    |git pull    |npm install    |npm test    |docker build    |docker push    |docker compose up
```

كل الخطوات دى يدوية.

أما مع Jenkins:

```
Developer    |git push    |GitHub    |Webhook    |Jenkins    |+------------------+| Checkout Code    || Build            || Test             || Scan             || Build Docker     || Push Image       || Deploy           |+------------------+
```

كل ده يحصل أوتوماتيك فى دقائق.

---

### أين يجلس Jenkins؟

تخيل عندك:

```
Developer Laptop        |        |      GitHub        |        |    Jenkins Server        |        |Docker Server / Kubernetes
```

Jenkins مجرد Server شغال عليه خدمة Jenkins.

---

### كيف يعرف Jenkins أن هناك كود جديد؟

عن طريق:

```
GitHub Webhook
```

أول ما تعمل

```
git push
```

GitHub يرسل رسالة إلى Jenkins:

> يوجد Commit جديد.

فيبدأ Pipeline.

---

### Pipeline

الـ Pipeline هو السيناريو الذى تريد Jenkins أن ينفذه.

مثلاً:

```
Stage 1Checkout Code↓Stage 2Install Dependencies↓Stage 3Run Tests↓Stage 4Build Docker Image↓Stage 5Push Image↓Stage 6Deploy
```

كل مرحلة اسمها Stage.

---

### مثال حقيقى لتطبيق NodeJS

لنفترض المشروع موجود على GitHub.

Jenkins يعمل:

```
git clone
```

ثم

```
npm install
```

ثم

```
npm test
```

ثم

```
docker build
```

ثم

```
docker push
```

ثم

```
docker service update
```

وبذلك التطبيق يتحدث تلقائياً.

---

### Jenkinsfile

كل الـ Pipeline يتم كتابته فى ملف داخل المشروع اسمه

```
Jenkinsfile
```

مثال بسيط جداً:

```
pipeline {    agent any    stages {        stage('Build') {            steps {                sh 'docker build -t myapp .'            }        }        stage('Test') {            steps {                sh 'npm test'            }        }        stage('Deploy') {            steps {                sh 'docker compose up -d'            }        }    }}
```

Jenkins يقرأ الملف وينفذ ما بداخله.

---

### ما هو Agent؟

لو عندك Builds كثيرة.

لا تريد أن يعمل السيرفر الرئيسي كل شيء.

فتجعل:

```
             Jenkins Controller               /      |      \              /       |       \         Agent1   Agent2   Agent3
```

كل Agent عبارة عن Machine أو VM أو Container ينفذ Jobs.

الـ Controller فقط يوزع العمل.

هذا التصميم يستخدم كثيراً في الشركات لأنه يزيد الأداء ويعزل البيئات.

---

### أشهر Plugins

قوة Jenkins تأتي من الإضافات (Plugins).

من أشهرها:

- Git
- GitHub
- Docker
- Docker Pipeline
- SSH
- Slack
- Kubernetes
- SonarQube
- Credentials
- Blue Ocean

يوجد أكثر من 1800 Plugin تقريبًا.

---

### أين يستخدم Docker مع Jenkins؟

هنا ستجد الترابط بين ما تدرسه الآن وJenkins.

مثلاً:

```
Stage 1git clone↓docker build↓docker run tests↓docker push↓kubectl apply
```

أو

```
docker service update
```

أو

```
docker compose up
```

يعني Docker هو ما يقوم ببناء وتشغيل التطبيق، بينما Jenkins هو الذي ينسق ويشغل هذه الخطوات.

---

### أين يأتي Kubernetes؟

بعد ذلك يصبح:

```
Developer↓GitHub↓Jenkins↓Docker Build↓Push to Registry↓Kubernetes
```

Jenkins لا يشغل التطبيق بنفسه.

هو فقط يعطي أوامر لـ Kubernetes.

---

### ما الذى تتعلمه فى Jenkins؟

الموضوعات المهمة التي يركز عليها معظم مهندسي DevOps:

- Installation
- Freestyle Jobs
- Pipelines
- Declarative Pipeline
- Scripted Pipeline
- Jenkinsfile
- Git Integration
- GitHub Webhooks
- Credentials
- Docker Integration
- Multi-branch Pipeline
- Shared Libraries
- Controller & Agents
- Backup & Restore
- Security
- Plugin Management

---

### هل ما زال Jenkins مطلوبًا؟

نعم، ما زال مستخدمًا على نطاق واسع، خاصة في الشركات الكبيرة والأنظمة القديمة (Legacy Systems) التي استثمرت فيه لسنوات. وفي المقابل، كثير من المشاريع الحديثة تستخدم بدائل مثل GitHub Actions أو GitLab CI أو CircleCI لأنها أسهل في الإدارة عندما يكون الكود مستضافًا على تلك المنصات. لذلك من المفيد أن تفهم مفاهيم CI/CD جيدًا، لأن الانتقال بين الأدوات بعد ذلك يكون أسهل بكثير.

### بالنسبة لك كـ DevOps

بناءً على خبرتك الحالية (Linux، GitHub، Docker، Odoo)، المسار المنطقي هو:

1. إنهاء كتاب Docker.
2. تعلم Jenkins وربطه مع GitHub وDocker.
3. تنفيذ مشروع كامل: **GitHub → Jenkins → Docker → Docker Swarm**.
4. بعد ذلك الانتقال إلى Kubernetes، وستجد أن كثيرًا من أفكار الـ Pipeline ستظل كما هي، لكن مرحلة النشر (Deploy) ستصبح إلى Kubernetes بدلًا من Docker Compose أو Docker Swarm.

هذا التسلسل سيعطيك أساسًا قويًا يناسب كثيرًا من وظائف الـ DevOps متوسطة المستوى.


---
---

# [Q2] ايه مصدر التعلم المناسب


## [A2]

بما أني أعرف مسارك الحالي، فأنت لا تبحث عن مجرد "تشغيل Jenkins"، بل تريد الوصول لمستوى يؤهلك لوظائف DevOps في حدود **2000–2500 دولار**. لذلك أنصحك بمصدر يعلمك **كيف يستخدم Jenkins في بيئات الإنتاج** وليس فقط كيفية تثبيته.

أفضل المصادر مرتبة:

### 1. كتاب O'Reilly (الخيار الأول)

**Learning Continuous Integration with Jenkins** – Nikhil Pathania

المميزات:

- يشرح Jenkins من الصفر.
- يركز على Pipelines.
- يشرح Controllers وAgents.
- يتكلم عن Docker Integration.
- يناسب من لديه خلفية Linux.

العيب:

- بعض الأجزاء قديمة نسبيًا، لأن Jenkins تطور كثيرًا، لكن أساسياته ما زالت صحيحة.

---

### 2. Jenkins Documentation (ضروري)

الوثائق الرسمية ممتازة جدًا، خصوصًا بعد أن تكون أخذت الأساسيات.

ستتعلم منها:

- Pipeline Syntax
- Jenkinsfile
- Credentials
- Shared Libraries
- Best Practices

---

### 3. Udemy (إذا كنت تفضل الفيديو)

هناك عدة دورات جيدة، لكن ابحث عن دورة تتضمن:

- Jenkins
- Docker
- GitHub Webhooks
- Pipeline as Code
- Declarative Pipeline
- Agents

ولا تختَر دورة تعتمد بالكامل على Freestyle Jobs، لأن معظم الشركات الحديثة تعتمد على Pipelines.

---

### 4. YouTube

مفيد جدًا للمراجعة أو لفهم نقطة معينة، لكنه لا أنصح أن يكون المصدر الأساسي، لأن المحتوى غالبًا متفرق.

---

### ما أنصحك به أكثر من أي كتاب

اعمل مشروعًا يشبه بيئة العمل الحقيقية.

مثلاً:

```
GitHub      │      ▼ Jenkins      │      ▼ Build Docker Image      │      ▼ Push Image      │      ▼ Docker Swarm
```

بعدها طوّره إلى:

```
GitHub      │      ▼ Jenkins      │      ▼ Unit Tests      │      ▼ SonarQube      │      ▼ Docker Build      │      ▼ Push Registry      │      ▼ Kubernetes
```

إذا نفذت هذا المشروع بنفسك، فسيكون أقوى بكثير من إنهاء دورة كاملة بدون تطبيق.

### ماذا أنصحك أنت تحديدًا؟

بما أنك:

- أنهيت جزءًا كبيرًا من كتاب Docker.
- لديك خبرة جيدة في Linux وGit وPostgreSQL.
- تعمل بالفعل على خوادم حقيقية.

فأنا لا أنصح أن تقرأ كتابًا طويلًا آخر عن Jenkins بنفس أسلوب Docker.

أنصح بهذا الترتيب:

1. أنهِ كتاب Docker حتى الفصل السابع أو الثامن (أو أكمله بالكامل إذا كنت قريبًا من النهاية).
2. اقرأ **Jenkins Documentation** مع التطبيق العملي خطوة بخطوة.
3. ابنِ مشروع CI/CD كامل بنفسك باستخدام Jenkins وDocker وGitHub.
4. بعد ذلك انتقل إلى Kubernetes.

هذا المسار سيجعلك تتعلم Jenkins بالطريقة التي ستستخدمها فعليًا في الشركات، بدلًا من حفظ خصائص الأداة فقط.