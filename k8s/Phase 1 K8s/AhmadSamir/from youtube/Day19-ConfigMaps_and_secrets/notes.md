# Create ConfigMaps from files Vs Create a ConfigMap from a directory

الفرق بين **Create ConfigMaps from files** و **Create a ConfigMap from a directory** في Kubernetes هو طريقة إدخال الملفات إلى الـ ConfigMap باستخدام `kubectl`.

الاتنين بيعملوا نفس الـ Resource، لكن الاختلاف في طريقة تحديد الملفات والـ Keys الناتجة.

## **Create ConfigMaps from files**

هنا بتحدد ملف أو أكثر بشكل صريح.

لنفترض عندك:

```
config/
├── app.properties
└── database.conf
```

تنشئ ConfigMap:

```
kubectl create configmap app-config \
  --from-file=config/app.properties \
  --from-file=config/database.conf
```

النتيجة:

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  app.properties: |
    ...
  database.conf: |
    ...
```

**الـ Key** بيكون اسم الملف افتراضيًا، والـ Value محتوى الملف.

ممكن كمان تحدد اسم الـ Key بنفسك:

```
kubectl create configmap app-config \
  --from-file=application.properties=config/app.properties
```

هنا الـ Key هيكون `application.properties` بدل `app.properties`.

## **Create a ConfigMap from a directory**

هنا بدل ما تحدد كل ملف، بتحدد Directory بالكامل:

```
kubectl create configmap app-config \
  --from-file=config/
```

لو محتويات الـ Directory:

```
config/
├── app.properties
├── database.conf
└── logging.yaml
```

Kubernetes هينشئ Key لكل ملف:

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  app.properties: |
    ...
  database.conf: |
    ...
  logging.yaml: |
    ...
```

يعني الملفات المؤهلة داخل الـ Directory تتحول إلى Keys داخل ConfigMap.

## **مقارنة مباشرة**

|المقارنة|From files|From directory|
|---|---|---|
|تحديد الملفات|ملف ملف|Directory بالكامل|
|التحكم في الملفات|دقيق|تلقائي|
|إضافة ملفات جديدة|لازم تضيفها للأمر|تدخل تلقائيًا عند إنشاء ConfigMap جديد|
|تغيير اسم Key|ممكن|ممكن لكن يحتاج صيغة مختلفة|
|الاستخدام|ملفات محددة|مجموعة إعدادات مرتبطة|

**ملحوظة مهمة:** Kubernetes لا يراقب الـ Directory ولا يضيف الملفات الجديدة تلقائيًا إلى ConfigMap موجود. الأمر بيقرأ الملفات وقت التنفيذ فقط.

## **إزاي أستخدمها داخل Pod؟**

مثلًا لو عندك ConfigMap اسمه `app-config`، تقدر تركّبه كـ Volume:

```
apiVersion: v1
kind: Pod
metadata:
  name: config-demo
spec:
  containers:
    - name: app
      image: nginx
      volumeMounts:
        - name: config-volume
          mountPath: /etc/app/config
  volumes:
    - name: config-volume
      configMap:
        name: app-config
```

النتيجة داخل الـ Container:

```
/etc/app/config/
├── app.properties
├── database.conf
└── logging.yaml
```

كل Key بيتحول إلى ملف، والـ Value بتاعه هو محتوى الملف.

## **نقطة مهمة للـ CKA**

احفظ الأوامر دي:

```
# From a single file
kubectl create configmap my-config --from-file=app.properties

# From multiple files
kubectl create configmap my-config \
  --from-file=app.properties \
  --from-file=database.conf

# From a directory
kubectl create configmap my-config --from-file=./config/

# From a literal value
kubectl create configmap my-config \
  --from-literal=APP_ENV=production
```

وتقدر تتأكد من النتيجة:

```
kubectl get configmap my-config -o yaml
```

**نصيحتي للامتحان:** لو السؤال بيطلب ConfigMap من ملفات محددة، استخدم `--from-file` لكل ملف. لو بيطلب من Directory، استخدم `--from-file=directory/`.

الفرق الأساسي مش في شكل الـ ConfigMap النهائي، لكن في **مصدر البيانات وطريقة تحديد الملفات**.



---
---

# `kubectl create configmap` force creation

في Kubernetes، الأمر `kubectl create configmap` لا ينشئ ConfigMap بنفس الاسم لو موجود بالفعل. خيار `--force` وحده مش هو الطريقة الصحيحة لتحديثه.

عندك 3 طرق حسب هدفك:

### **Create or Update (الأفضل غالبًا)**

استخدم `--dry-run=client -o yaml | kubectl apply`:

```
k create cm game-config-2 \
  --from-file=configure-pod-container/configmap/game.properties \
  --from-file=configure-pod-container/configmap/ui.properties \
  --dry-run=client -o yaml | k apply -f -
```

- لو ConfigMap مش موجود: هيتعمل Create.
    
- لو موجود: هيتعمل Update.
    

### **Delete ثم Create**

لو عايز تحذفه وتنشئه من جديد:

```
k delete cm game-config-2 --ignore-not-found

k create cm game-config-2 \
  --from-file=configure-pod-container/configmap/game.properties \
  --from-file=configure-pod-container/configmap/ui.properties
```

### ** استخدام** `--save-config`**؟**

مش محتاجه هنا؛ ده خيار مرتبط بالـ last-applied configuration annotation في سيناريوهات معينة، ومش بديل عن `apply`.

**بالنسبة للـ CKA:** احفظ الطريقة الأولى؛ لأنها بتعمل Create أو Update بأمر واحد، ودي طريقة عملية جدًا في الامتحان.

---
---


#  `--from-env-file` Vs  `--from-file`

الفرق الأساسي إن `--from-file` بيعتبر **الملف كله قيمة واحدة (Value)** داخل ConfigMap، بينما `--from-env-file` بيقرأ الملف على إنه **مجموعة Environment Variables** ويفصل كل متغير عن التاني.

خلينا نشوف مثال عملي.

## ** باستخدام** `--from-file`

افترض إن محتوى `game.properties` هو:

`enemies=aliens lives=3 difficulty=hard`

الأمر:

```
kubectl create configmap game-config-2 \
  --from-file=configure-pod-container/configmap/game.properties
```

النتيجة:

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: game-config-2
data:
  game.properties: |
    enemies=aliens
    lives=3
    difficulty=hard
```

لاحظ إن عندك **Key واحد فقط** اسمه `game.properties`، والـ Value هو محتوى الملف بالكامل كنص.

## **باستخدام** `--from-env-file`

نفس الملف، لكن الأمر:

```
kubectl create configmap game-config-2 \
  --from-env-file=configure-pod-container/configmap/game.properties
```

النتيجة:

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: game-config-2
data:
  enemies: aliens
  lives: "3"
  difficulty: hard
```

هنا Kubernetes قرأ كل سطر باعتباره `KEY=VALUE`، وأنشأ Key منفصل لكل متغير.

## ** المقارنة**

|المقارنة|`--from-file`|`--from-env-file`|
|---|---|---|
|طريقة القراءة|الملف بالكامل|سطر بسطر|
|عدد الـ Keys|Key واحد لكل ملف|Key لكل متغير|
|اسم الـ Key|اسم الملف افتراضيًا|الاسم قبل `=`|
|المحتوى|نص الملف بالكامل|قيم المتغيرات|

## ** إمتى أستخدم كل واحد؟**

**استخدم** `--from-file` لما يكون عندك Configuration File عايز تحتفظ ببنيته الأصلية، زي:

- `nginx.conf`
    
- `application.properties`
    
- `redis.conf`
    

**استخدم** `--from-env-file` لما يكون عندك ملف Environment Variables:

```
APP_ENV=production
DB_HOST=postgres
DB_PORT=5432
```

## **نقطة مهمة للـ CKA**

تقدر تستخدم الـ ConfigMap الناتج من `--from-env-file` مباشرةً كـ Environment Variables داخل Container:

```
envFrom:
  - configMapRef:
      name: game-config-2
```

أما لو استخدمت `--from-file`، فغالبًا هتستخدمه كـ Volume عشان يظهر الملف بمحتواه داخل الـ Container.

**احفظ القاعدة دي:**

- `--from-file` → File becomes a ConfigMap key.
    
- `--from-env-file` → Each `KEY=VALUE` line becomes a ConfigMap entry.

---
---

# **Define a container environment variable with data from a single ConfigMap**

يعني تحدد Environment Variable واحدة أو أكثر، وتجيب قيمتها من **ConfigMap واحدة** باستخدام `configMapKeyRef`.

**مثال**

عندنا ConfigMap اسمها `game-config`:

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: game-config
data:
  player_initial_lives: "3"
  ui_properties_file_name: "user-interface.properties"
```

عايزين نستخدم قيمة `player_initial_lives` كـ Environment Variable داخل Container.

```
apiVersion: v1
kind: Pod
metadata:
  name: config-demo
spec:
  containers:
    - name: demo
      image: nginx
      env:
        - name: PLAYER_LIVES
          valueFrom:
            configMapKeyRef:
              name: game-config
              key: player_initial_lives
```

لاحظ التركيب:

|Field|وظيفته|
|---|---|
|`env`|تعريف Environment Variables|
|`name`|اسم المتغير داخل Container|
|`valueFrom`|القيمة مصدرها Resource آخر|
|`configMapKeyRef`|تحديد ConfigMap ومفتاح معين|
|`name: game-config`|اسم ConfigMap|
|`key: player_initial_lives`|الـ Key المطلوب قراءته|

داخل Container هتلاقي:

```
echo $PLAYER_LIVES
```

Output:

```
3
```

**ملحوظة:** تقدر تعمل عدة Variables من ConfigMap واحدة باستخدام عدة عناصر داخل `env`.


---
---

# **Define container environment variables with data from multiple ConfigMaps**

هنا نفس الفكرة، لكن هتجيب Environment Variables من أكثر من ConfigMap.

 **مثال**

عندنا ConfigMap أولى:

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: game-config
data:
  PLAYER_LIVES: "3"
```

وعندنا ConfigMap ثانية:

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: ui-config
data:
  THEME: dark
  LANGUAGE: en
```

تقدر تجمعهم داخل Container باستخدام `envFrom`:

```
apiVersion: v1
kind: Pod
metadata:
  name: config-demo
spec:
  containers:
    - name: demo
      image: nginx
      envFrom:
        - configMapRef:
            name: game-config
        - configMapRef:
            name: ui-config
```

النتيجة داخل Container:

```
echo $PLAYER_LIVES
echo $THEME
echo $LANGUAGE
```

Output:

```
3
dark
en
```

لاحظ إن `envFrom` بيستورد **كل الـ Keys** الموجودة في كل ConfigMap كـ Environment Variables.

## **الفرق المهم:** `configMapKeyRef` **vs** `configMapRef`

`configMapKeyRef` **مع** `env`

Selective import

بتختار Key معين من ConfigMap وتحدد اسم Environment Variable بنفسك.

```
env:
  - name: MY_VARIABLE
    valueFrom:
      configMapKeyRef:
        name: game-config
        key: PLAYER_LIVES
```

`configMapRef` **مع** `envFrom`

Import all keys

بتستورد كل الـ Keys من ConfigMap بأسمائها.

```
envFrom:
  - configMapRef:
      name: game-config
```

## **نقطة مهمة جدًا: ماذا لو فيه نفس الـ Key في أكثر من ConfigMap؟**

مثلًا:

```
envFrom:
  - configMapRef:
      name: config-a
  - configMapRef:
      name: config-b
```

والاتنين فيهم:

```
APP_ENV
```

في الحالة دي، عند وجود نفس المتغير في أكثر من مصدر `envFrom`، القيمة من المصدر اللاحق في القائمة بتكون هي المستخدمة.

كمان لو عرّفت نفس المتغير صراحةً باستخدام `env`، فقيمته بتتغلب على القيمة المستوردة من `envFrom`.

## **إيه المطلوب منك في CKA؟**

أنصحك تحفظ الأشكال الثلاثة دول:

|المطلوب|الطريقة|
|---|---|
|Variable واحدة من ConfigMap|`env` + `configMapKeyRef`|
|عدة Variables من ConfigMap|عدة عناصر `env` + `configMapKeyRef`|
|كل Variables من ConfigMap أو أكثر|`envFrom` + `configMapRef`|

## **اختبر فهمك**

عندك ConfigMap اسمها `database-config`:

```
data:
  DB_HOST: postgres
  DB_PORT: "5432"
  DB_NAME: app
```

مطلوب منك إنشاء Pod بحيث:

1. يستورد `DB_HOST` فقط كـ Environment Variable اسمها `DATABASE_SERVER`.
    
2. يستورد كل المتغيرات الموجودة في ConfigMap ثانية اسمها `app-config`.
    

**أي YAML structure هتستخدم لكل مطلب؟**

حاول تكتب `env` و`envFrom` بنفسك؛ لأن كتابة الـ YAML من الذاكرة أهم من مجرد فهمه نظريًا.