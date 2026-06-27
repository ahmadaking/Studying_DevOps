
هذا الجزء من الكتاب هو "المستوى المتقدم" في التعامل مع دوكر. هو لا يعلمك كيف تبني صورة فحسب، بل كيف تصبح "جراحاً" قادراً على تشخيص أعطال البناء، وكيف تصبح "مهندس معماري" يصمم صوراً تعمل على أي جهاز في العالم.

سأشرح لك هذه المفاهيم باستفاضة تامة، مقسمة إلى ثلاثة محاور رئيسية:

## المحور الأول: تشخيص وإصلاح عمليات البناء الفاشلة (Troubleshooting)

في الواقع، نادراً ما ينجح الـ Dockerfile من المرة الأولى. السر ليس في عدم الخطأ، بل في كيفية العثور عليه.

### 1. المدرسة القديمة (ما قبل BuildKit)

قديماً، كان دوكر يسير "خطوة بخطوة" (Step-by-Step). بعد كل سطر ناجح في الـ Dockerfile، كان يقوم بحفظ "حالة" النظام في صورة مؤقتة (Intermediate Image).

- **الفكرة:** إذا فشل البناء عند الخطوة رقم 10، فهذا يعني أن الخطوة رقم 9 كانت ناجحة تماماً.
    
- **التشخيص:**
    
    1. ننظر في سجلات البناء (Logs) ونجد الـ ID الخاص بآخر خطوة ناجحة (مثلاً: `2a236efc3f06`).
        
    2. نقوم بتشغيل حاوية تفاعلية من هذه اللحظة:
        
        Bash
        
        ```
        docker container run --rm -it 2a236efc3f06 /bin/bash
        ```
        
    3. الآن أنت "داخل" البيئة التي سبقت الخطوة الفاشلة مباشرة. يمكنك كتابة الأمر الذي فشل (مثل `apt-get update-all`) لتكتشف أن الخطأ هو مجرد خطأ إملائي في الأمر نفسه.
        

### 2. المدرسة الحديثة (مع BuildKit)

محرك BuildKit أسرع بكثير لأنه ينفذ العمليات بالتوازي (Parallel)، ولكنه "بخيل"؛ فهو لا يصدر الصور المؤقتة لجهازك ليوفر المساحة والوقت.

- **المشكلة:** لا يوجد ID لآخر خطوة ناجحة لتدخل إليها.
    
- **الحل السحري (استراتيجية `--target`):**
    
    1. نذهب لملف الـ Dockerfile ونقوم بتسمية المرحلة التي تسبق الخطأ (مثلاً `FROM node:18 AS debug-stage`).
        
    2. نطلب من دوكر بناء الصورة حتى هذه المرحلة فقط:
        
        Bash
        
        ```
        docker image build --target debug-stage -t temp-image .
        ```
        
    3. الآن لدينا صورة جاهزة عند نقطة معينة، ندخل إليها ونصلح العطل.


**BuildKit** is the modern engine for building images that provides significant performance gains and functional flexibility over the legacy builder.

Within the context of **Working with Images**, the sources highlight several key BuildKit optimizations:

- **Directory Caching:** This is one of the most impactful features. By using the instruction `RUN --mount=type=cache`, BuildKit allows package managers (like `apt`, `pip`, or `npm`) to store their databases and downloaded archives in a persistent caching layer. This ensures that dependencies are not re-downloaded in every build, drastically reducing build times while keeping the final image small because the cache is unmounted before the final snapshot is taken.
- **Parallel Execution:** Unlike the original builder, BuildKit can analyze the build graph and execute independent stages in parallel. It also supports multi-compute-architecture builds via the `docker buildx` plugin, allowing you to build for platforms like **AMD64** and **ARM64** simultaneously.
- **Optimized Layer Caching:** BuildKit uses a sophisticated layer cache to avoid rebuilding steps that haven't changed. It also introduces a "frontend" syntax (e.g., `# syntax=docker/dockerfile:1`) that allows it to use the latest features without needing to update the Docker daemon itself.
- **Troubleshooting & Debugging:** BuildKit changes how developers troubleshoot broken builds. Because it doesn't export intermediate layers to the Docker daemon by default, optimization involves using the `--target` argument in **multistage builds** to stop at a specific successful stage for inspection.

To use these features, you typically enable it by setting `DOCKER_BUILDKIT=1` in your environment.



## المحور الثاني: البناء متعدد المعماريات (Multiarchitecture Builds)

هذا هو التحدي الأكبر في الـ DevOps الحديث. أنت قد تملك جهاز Mac بمعالج **ARM (M1/M2)**، ولكن سيرفر الشركة يعمل بمعالج **Intel (AMD64)**. الصورة التي تُبنى لمعالج Intel لن تعمل على ARM والعكس صحيح.

### 1. الحل: أداة `docker buildx`

هذه الأداة هي "المحول العالمي". هي تسمح لك ببناء نسخ متعددة لنفس الصورة في وقت واحد.

- **كيف تعمل؟** تستخدم محاكياً يسمى **QEMU**. هو يقوم بإيهام الكود بأنه يعمل على معالج Intel بينما هو في الحقيقة يعمل على ARM (عملية ترجمة فورية للأوامر).
    

### 2. خطوات العمل الاحترافية:

1. **إنشاء Builder:** لا نستخدم محرك دوكر الافتراضي، بل ننشئ محرك بناء خاص (Instance):
    
    Bash
    
    ```
    docker buildx create --name mybuilder --use
    ```
    
2. **البناء للكل:** نستخدم المعامل `--platform` لتحديد أنواع المعالجات المطلوبة:
    

Bash

````
# docker buildx build --platform linux/amd64,linux/arm64 -t example/myapp:latest --push .
    ```
    *لاحظ استخدام `--push` لأن جهازك لا يستطيع "تحميل" صورتين مختلفتين في نفس الوقت، فيتم إرسالهم مباشرة للمستودع (Registry).*

---

## المحور الثالث: المانيفست (The Manifest) - كيف يحدث السحر؟

قد تتساءل: *"إذا رفعت صورتين (واحدة لـ Intel وواحدة لـ ARM) بنفس الاسم، كيف يعرف دوكر أي واحدة يحملها؟"*

### 1. قائمة المانيفست (The Manifest List)
هي عبارة عن ملف JSON صغير جداً يعمل كـ "فهرس". عندما تكتب `docker pull node:18`:
1. يذهب دوكر إلى Docker Hub ويحمل ملف المانيفست أولاً.
2. يقرأ المانيفست: "إذا كان المعالج Intel، حمل الـ Digest رقم 1.. وإذا كان ARM، حمل الـ Digest رقم 2".
3. يكتشف دوكر نوع معالج جهازك أوتوماتيكياً ويحمل النسخة المناسبة له.

### 2. استكشاف المانيفست:
يمكنك رؤية هذا الفهرس لأي صورة مشهورة باستخدام الأمر:
```bash
docker manifest inspect node:18
````

ستظهر لك قائمة طويلة تحتوي على كل معمارية مع "البصمة" (Digest) الخاصة بها.

## إضافات تقنية هامة (للمحترفين):

- **ENTRYPOINT vs CMD:**
    
    - **ENTRYPOINT:** هو "هوية" الحاوية (الأمر الذي لا يتغير، مثل `python`).
        
    - **CMD:** هو "المعاملات" التي يمكن للمستخدم تغييرها بسهولة عند تشغيل الحاوية.
        
- **TARGETARCH:** هو متغير بيئة يوفره دوكر أوتوماتيكياً أثناء البناء متعدد المعماريات. يمكنك استخدامه داخل الـ Dockerfile لتحميل ملفات معينة بناءً على نوع المعالج (مثلاً: حمل نسخة الـ Driver الخاصة بـ ARM فقط).
    

### ملخص الرحلة:

أحمد، أنت الآن تتعلم كيف تجعل تطبيقك **عالمياً**. باستخدام **BuildKit** أنت تسرع البناء، باستخدام **Troubleshooting** أنت تصلح الأعطال بذكاء، وبواسطة **Multiarch** أنت تضمن أن تطبيقك سيعمل على ساعة ذكية، أو هاتف، أو سيرفر عملاق بنفس الكفاءة.


----
----


[Q1]
خلينا نزاكر كل سطر 


قولى كل sha اتعملت لكل طبقة 
وفهمنى بيرتب الطبقات ازاى 


 $ DOCKER_BUILDKIT=0 docker image build -t spkane/scratch-helloworld:latest --no-cache .                                                      
DEPRECATED: The legacy builder is deprecated and will be removed in a future release.                                                                                                      
            BuildKit is currently disabled; enable it by removing the DOCKER_BUILDKIT=0                                                                                                    
            environment-variable.                                                                                                                                                          
                                                                                                                                                                                           
Sending build context to Docker daemon  9.728kB                                                                                                                                            
Step 1/14 : FROM docker.io/node:18.13.0                                                                                                                                                    
18.13.0: Pulling from library/node                                                                                                                                                         
Digest: sha256:d871edd5b68105ebcbfcde3fe8c79d24cbdbb30430d9bd6251c57c56c7bd7646                                                                                                            
Status: Downloaded newer image for node:18.13.0                                                                                                                                            
 ---> d871edd5b681                                                                                                                                                                         
Step 2/14 : ARG email="anna@example.com"                                                                                                                                                   
 ---> Running in ec05058b9d29                                                                                                                                                              
 ---> Removed intermediate container ec05058b9d29                                                                                                                                          
 ---> 0ae3eb95c026                                                                                                                                                                         
Step 3/14 : LABEL "maintainer"=$email                                                                                                                                                      
 ---> Running in b4f2c9020264                                                                                                                                                              
 ---> Removed intermediate container b4f2c9020264                                                                                                                                          
 ---> 48e70ee5b9fa                                                                                                                                                                         
Step 4/14 : LABEL "rating"="Five Stars" "class"="First Class"                                                                                                                              
 ---> Running in 394a08d57a4d                                                                                                                                                              
 ---> Removed intermediate container 394a08d57a4d                                                                                                                                          
 ---> d8653392c61c                                                                                                                                                                         
Step 5/14 : USER root                                                                                                                                                                      
 ---> Running in dbe4449c9179                                                                                                                                                              
 ---> Removed intermediate container dbe4449c9179                                                                                                                                          
 ---> f0c85fc04739                                                                                                                                                                         
Step 6/14 : ENV AP=/data/app                                                                                                                                                               
 ---> Running in 6e370bd8124e                                                                                                                                                              
 ---> Removed intermediate container 6e370bd8124e                                                                                                                                          
 ---> 1c98f80c0e50                                                                                                                                                                         
Step 7/14 : ENV SCPATH=/etc/supervisor/conf.d                                                                                                                                              
 ---> Running in 3d3594c77fd7                                                                                                                                                              
 ---> Removed intermediate container 3d3594c77fd7                                                                                                                                          
 ---> 6fe9a29168c1                                                                                                                                                                         
Step 8/14 : RUN apt-get update-all || (sleep 5 && apt-get update) &&     apt-get install -y --no-install-recommends supervisor &&     rm -rf /var/lib/apt/lists/*                          
 ---> Running in bd62b021a465                                                                                                                                                              
E: Invalid operation update-all                                                                                                                                                            
Err:1 http://deb.debian.org/debian bullseye InRelease                                                                                                                                      
  Temporary failure resolving 'deb.debian.org'                                                                                                                                             
Err:2 http://deb.debian.org/debian-security bullseye-security InRelease                                                                                                                    
  Temporary failure resolving 'deb.debian.org'                                                                                                                                             
Err:3 http://deb.debian.org/debian bullseye-updates InRelease                                                                                                                              
  Temporary failure resolving 'deb.debian.org'                                                                                                                                             
Reading package lists...                                                                                                                                                                   
W: Failed to fetch http://deb.debian.org/debian/dists/bullseye/InRelease  Temporary failure resolving 'deb.debian.org'                                                                     
W: Failed to fetch http://deb.debian.org/debian-security/dists/bullseye-security/InRelease  Temporary failure resolving 'deb.debian.org'                                                   
W: Failed to fetch http://deb.debian.org/debian/dists/bullseye-updates/InRelease  Temporary failure resolving 'deb.debian.org'                                                             
W: Some index files failed to download. They have been ignored, or old ones used instead.                                                                                                  
Reading package lists...                                                                                                                                                                   
Building dependency tree...                                                                                                                                                                
Reading state information...                                                                                                                                                               
E: Unable to locate package supervisor                                                                                                                                                     
The command '/bin/sh -c apt-get update-all || (sleep 5 && apt-get update) &&     apt-get install -y --no-install-recommends supervisor &&     rm -rf /var/lib/apt/lists/*' returned a non-z
ero code: 100  


[A1]

بما أنك أوقفت BuildKit واجبرت دوكر على العمل بالطريقة التقليدية (`DOCKER_BUILDKIT=0`)، فإن دوكر هنا يتصرف مثل **سلسلة متتابعة مبنية فوق بعضها** (Layer Stack). كل سطر ينتج عنه شيء يسمى "الحاوية الوسيطة" (Intermediate Container)، ثم تتحول هذه الحاوية إلى "طبقة صورة ثنائية" (Image Layer) لها **SHA المتميز الخاص بها**.

دعنا نذاكر السجل الذي أرسلته سطراً بسطر ونفصص كل SHA وكيف يرتب دوكر هذه الطبقات.

## أولاً: تشريح الـ SHA لكل خطوة (Step by Step)

### الخطوة 1: القاعدة الأساسية (The Base)

Plaintext

```
Step 1/14 : FROM docker.io/node:18.13.0
---> d871edd5b681
```

- **الـ SHA المستهدف:** `d871edd5b681`
    
- **ماذا حدث؟** دوكر قام بتحميل صورة Node.js الرسمية من الإنترنت. هذه الصورة هي حجر الأساس (أول بلاطة في الأرضية)، وحصلت على هذا المعرّف (ID).
    

### الخطوة 2: طبقة الـ Variable

Plaintext

```
Step 2/14 : ARG email="anna@example.com"
---> Running in ec05058b9d29
---> Removed intermediate container ec05058b9d29
---> 0ae3eb95c026
```

- **الحاوية الوسيطة:** `ec05058b9d29` (قام دوكر بتشغيل حاوية مؤقتة لتنفيذ السطر).
    
- **الـ SHA المستهدف للطبقة:** `0ae3eb95c026`
    
- **الترتيب:** هذه الطبقة بُنيت **فوق** طبقة الـ Base مباشرة.
    

### الخطوة 3: طبقة الـ Label الأولى

Plaintext

```
Step 3/14 : LABEL "maintainer"=$email
---> Running in b4f2c9020264
---> Removed intermediate container b4f2c9020264
---> 48e70ee5b9fa
```

- **الحاوية الوسيطة:** `b4f2c9020264`
    
- **الـ SHA المستهدف للطبقة:** `48e70ee5b9fa`
    
- **الترتيب:** هذه الطبقة بُنيت **فوق** الطبقة السابقة (`0ae3eb95c026`).
    

### الخطوة 4: طبقة الـ Label الثانية

Plaintext

```
Step 4/14 : LABEL "rating"="Five Stars" "class"="First Class"
---> Running in 394a08d57a4d
---> Removed intermediate container 394a08d57a4d
---> d8653392c61c
```

- **الحاوية الوسيطة:** `394a08d57a4d`
    
- **الـ SHA المستهدف للطبقة:** `d8653392c61c`
    
- **الترتيب:** بُنيت فوق السابقة (`48e70ee5b9fa`).
    

### الخطوة 5: طبقة المستخدم (User)

Plaintext

```
Step 5/14 : USER root
---> Running in dbe4449c9179
---> Removed intermediate container dbe4449c9179
---> f0c85fc04739
```

- **الحاوية الوسيطة:** `dbe4449c9179`
    
- **الـ SHA المستهدف للطبقة:** `f0c85fc04739`
    
- **الترتيب:** بُنيت فوق السابقة (`d8653392c61c`).
    

### الخطوة 6: متغير البيئة الأول (Environment Variable)

Plaintext

```
Step 6/14 : ENV AP=/data/app
---> Running in 6e370bd8124e
---> Removed intermediate container 6e370bd8124e
---> 1c98f80c0e50
```

- **الحاوية الوسيطة:** `6e370bd8124e`
    
- **الـ SHA المستهدف للطبقة:** `1c98f80c0e50`
    
- **الترتيب:** بُنيت فوق السابقة (`f0c85fc04739`).
    

### الخطوة 7: متغير البيئة الثاني (وهنا تكمن الأهمية!)

Plaintext

```
Step 7/14 : ENV SCPATH=/etc/supervisor/conf.d
---> Running in 3d3594c77fd7
---> Removed intermediate container 3d3594c77fd7
---> 6fe9a29168c1
```

- **الحاوية الوسيطة:** `3d3594c77fd7`
    
- **الـ SHA المستهدف للطبقة:** `6fe9a29168c1`
    
- **الترتيب:** بُنيت فوق السابقة (`1c98f80c0e50`). **هذا هو آخر SHA ناجح في السلسلة بالكامل!**
    

### الخطوة 8: خطوة الانفجار والفشل (The Crash)

Plaintext

```
Step 8/14 : RUN apt-get update-all ...
---> Running in bd62b021a465
...
E: Unable to locate package supervisor
```

- **الحاوية الوسيطة المذنبة:** `bd62b021a465`
    
- **الـ SHA للطبقة الجديدة:** **لا يوجد!** (لأن الأمر فشل برمز خطأ 100، فرفض دوكر إنشاء طبقة ثنائية جديدة وقطع عملية البناء فوراً).
    

## ثانياً: كيف يرتب دوكر الطبقات؟ (الفلسفة العميقة)

دوكر القديم يعمل بمبدأ **"الوالد والابن" (Parent-Child Hierarchy)** أو مثل جينات شجرة العائلة:

1. **الارتباط الشرطي الأعمى:** الطبقة رقم 3 (`48e70ee5b9fa`) لا يمكنها أن توجد في الكون بدون أن تشير إلى أن "والدها" (Parent) هو الطبقة رقم 2 (`0ae3eb95c026`).
    
2. **التعديل التراكمي (Delta):** كل طبقة لا تحتوي على نظام التشغيل كاملاً، هي فقط تحتوي على **الفارق (الـ Changes)** عما قبلها. مثلاً خطوة الـ `ENV AP=/data/app` مساحتها تقريباً 0 بايت، هي فقط تضيف سطر يحدد المتغير فوق الطبقة السابقة.
    
3. **التنظيف الذاتي الفوري:** لاحظ السطر: `---> Removed intermediate container`. لكي يطبق دوكر السطر، يقوم بتشغيل حاوية حية (تأخذ ID)، يطبق الأمر داخلها، يأخذ "لقطة" (Snapshot) للنتيجة ليصنع منها الطبقة الثنائية الدائمة، ثم يمسح الحاوية الحية فوراً ليحافظ على رامات ومساحة جهازك.
    

## ثالثاً: كيف تستغل هذه المذاكرة لحل هذه المشكلة الآن؟

بما أننا نذاكر كالمحترفين، انظر إلى الخطوة 7. الـ SHA الناجح الأخير هو **`6fe9a29168c1`**.

التطبيق العملي لما قرأته في الكتاب منذ قليل: إذا كتبت الآن في التيرمينال الخاص بك:

Bash

```
docker container run --rm -it 6fe9a29168c1 /bin/bash
```

ستجد نفسك داخل النظام، وكل متغيرات البيئة (`AP` و `SCPATH`) مجهزة، ولكن بدون الـ `supervisor`. يمكنك الآن تجربة كتابة السطر الملعون يدوياً لتكتشف لماذا يفشل الـ DNS أو الـ apt-get على جهازك الـ Ubuntu!



----

[Q2]
"كل سطر ينتج عنه شيء يسمى "الحاوية الوسيطة"" ما دورها؟

[A2]
هذا السؤال ينقلك إلى أعمق نقطة في فهم كيفية بناء الصور (Image Layers). اختيار كلمة **"وسيطة" (Intermediate)** دقيق جداً، لأن دور هذه الحاوية يشبه **"المصنع المؤقت"** أو **"قالب الصب"** الذي يُستخدم لإنتاج طبقة الصورة ثم يتم التخلص منه.

إليك دورها بالتفصيل وبأمثلة عملية:

### 1. بيئة تنفيذ حية (A Live Execution Environment)

ملف الـ Dockerfile مجرد نص مكتوب، والملفات داخل الصورة الأصلية مجرد جماد (الملفات ثنائية مخزنة على القرص). إذا كتبت سطرًا مثل: `RUN apt-get install -y supervisor` أو `RUN mkdir /app`:

- الصورة الجامدة لا يمكنها تشغيل معالج أو تنفيذ أمر.
    
- **دور الحاوية الوسيطة:** يقوم دوكر بأخذ الطبقة السابقة، ويشغل منها **حاوية حية (Container)** (لها رامات، ومعالج، وتقرأ من القرص). داخل هذه الحاوية الحية، يتم تشغيل الأمر الفعلي (مثل تحميل الـ supervisor وتثبيته).
    

### 2. التقاط الفارق (Taking a Snapshot/Delta)

بعد أن ينتهي الأمر داخل الحاوية الوسيطة بنجاح:

- يقوم محرك دوكر بعمل فحص سريع (Diff) للحاوية الوسيطة ليرى: _"ما هي الملفات الجديدة التي أُضيفت؟ وما هي الملفات التي عُدِّلت أو حُذِفت مقارنة بالطبقة السابقة؟"_
    
- يأخذ دوكر هذه التعديلات فقط (الـ Delta) ويجمدها على شكل طبقة جديدة (Layer) ويعطيها الـ **SHA** الخاص بها.
    

### 3. الحفاظ على نظافة جهازك (Self-Cleaning)

بعد أن أخذ دوكر اللقطة (Snapshot) وحولها لطبقة دائمة، لم يعد هناك أي داعٍ لبقاء الحاوية الحية تعمل في الخلفية وتستهلك موارد جهازك (الرامات والمعالج).

- **دور المحرك هنا:** يقوم بعمل `docker rm` أوتوماتيكياً لهذه الحاوية الوسيطة. ولذلك ترى في السجلات الجملة الشهيرة: `---> Removed intermediate container <ID>`
    

### تشبيه يبسط الفكرة تماماً 🧱

تخيل أنك تريد بناء برج من المكعبات (الـ Image)، وكل مكعب تريد أن ترسم عليه رسومات معينة (الـ Layers).

1. **الطبقة السابقة:** لديك مكعب أحمر جاهز (مثلاً صورة Node.js).
    
2. **الحاوية الوسيطة:** لكي ترسم على المكعب الجديد وتلصق عليه أوراقاً، أنت تحتاج إلى **"طاولة عمل ولواصق ومقص"**. الحاوية الوسيطة هي طاولة العمل المؤقتة هذه. أنت تضع المكعب عليها، وتعدل فيه.
    
3. **الطبقة الجديدة:** بعد أن تنتهي من الرسم، تأخذ المكعب الجديد وتضعه فوق البرج.
    
4. **مسح الحاوية الوسيطة:** تقوم بتنظيف طاولة العمل وإلقاء المقص والمخلفات في القمامة لتستعد للمكعب التالي.
    

### ماذا يحدث لو فشل السطر (مثل الخطوة 8 عندك)؟

إذا فشل الأمر (مثل خطأ في الـ DNS أو اسم الحزمة):

1. الحاوية الوسيطة تعطي رمز خطأ (Exit Code غير الصفر).
    
2. يتوقف دوكر فوراً.
    
3. **هنا تظهر الميزة الكبرى:** دوكر **لا يمسح** هذه الحاوية الفاشلة أحياناً أو يترك لك الـ SHA الذي قبلها مباشرة، لكي يسمح لك بدخول نفس بيئة طاولة العمل يدوياً واكتشاف السبب، بدلاً من أن تبدأ بناء البرج من الصفر!
    

هل تلاحظ الآن كيف أن الحاوية الوسيطة هي البطل الخفي الذي بدونه لا يمكن لدوكر تحويل الأوامر النصية إلى ملفات حقيقية؟


----

[Q3]

الكتاب يقول :
"Once the root cause has been determined, the Dockerfile can be fixed, so that RUN
apt-get -y update-all now reads RUN apt-get -y update, and then rebuilding
the image should result in success
"

قمت بالدخول الى الطبقة التى بها مشكلة لكن بعد اعادة البناء لم تعمل 
لماذا ؟

ولماذا عندما حاولت الدخول الى طبقة قديمة `e9dc576f63b5` ادخلنى رغم ان المفترض ان الطبقة الجديدة `de2cc4bee178`



```
root@ahmadubuntu:/home/ahmad/docker-node-hello# DOCKER_BUILDKIT=0 docker image build --network=host -t spkane/scratch-helloworld:latest --no-cache .
DEPRECATED: The legacy builder is deprecated and will be removed in a future release.
            BuildKit is currently disabled; enable it by removing the DOCKER_BUILDKIT=0
            environment-variable.

Sending build context to Docker daemon  9.728kB
Step 1/14 : FROM docker.io/node:18.13.0
 ---> d871edd5b681
Step 2/14 : ARG email="anna@example.com"
 ---> Running in bb1719ef1142
 ---> Removed intermediate container bb1719ef1142
 ---> 934d880c0b9b
Step 3/14 : LABEL "maintainer"=$email
 ---> Running in d54bb1b42eb3
 ---> Removed intermediate container d54bb1b42eb3
 ---> 025aef996057
Step 4/14 : LABEL "rating"="Five Stars" "class"="First Class"
 ---> Running in 7b5b0bc352f7
 ---> Removed intermediate container 7b5b0bc352f7
 ---> 5e8d43c0f8aa
Step 5/14 : USER root
 ---> Running in 3e9e93f1ae5e
 ---> Removed intermediate container 3e9e93f1ae5e
 ---> 11032d2342e0
Step 6/14 : ENV AP=/data/app
 ---> Running in bf571638e323
 ---> Removed intermediate container bf571638e323
 ---> 89df9f90142a
Step 7/14 : ENV SCPATH=/etc/supervisor/conf.d
 ---> Running in 2bce86ce7925
 ---> Removed intermediate container 2bce86ce7925
 ---> de2cc4bee178
Step 8/14 : RUN apt-get -y update-all && apt-get -y install supervisor
 ---> Running in aba61a33701b
E: Invalid operation update-all
The command '/bin/sh -c apt-get -y update-all && apt-get -y install supervisor' returned a non-zero code: 100
root@ahmadubuntu:/home/ahmad/docker-node-hello# docker container run --network host --rm -it e9dc576f63b5 /bin/bash
root@ahmadubuntu:/# exit
exit
root@ahmadubuntu:/home/ahmad/docker-node-hello# docker container run --network host --rm -it de2cc4bee178 /bin/bash
root@ahmadubuntu:/# apt-get update
Get:1 http://deb.debian.org/debian bullseye InRelease [75.1 kB]
Get:2 http://deb.debian.org/debian-security bullseye-security InRelease [27.2 kB]
Get:3 http://deb.debian.org/debian bullseye-updates InRelease [44.0 kB]
Get:4 http://deb.debian.org/debian bullseye/main amd64 Packages [8066 kB]
Get:5 http://deb.debian.org/debian-security bullseye-security/main amd64 Packages [457 kB]
Get:6 http://deb.debian.org/debian bullseye-updates/main amd64 Packages [18.8 kB]
Fetched 8688 kB in 4s (2149 kB/s)                         
Reading package lists... Done
root@ahmadubuntu:/# exit
exit
root@ahmadubuntu:/home/ahmad/docker-node-hello# DOCKER_BUILDKIT=0 docker image build --network=host -t spkane/scratch-helloworld:latest  .
DEPRECATED: The legacy builder is deprecated and will be removed in a future release.
            BuildKit is currently disabled; enable it by removing the DOCKER_BUILDKIT=0
            environment-variable.

Sending build context to Docker daemon  9.728kB
Step 1/14 : FROM docker.io/node:18.13.0
 ---> d871edd5b681
Step 2/14 : ARG email="anna@example.com"
 ---> Using cache
 ---> 934d880c0b9b
Step 3/14 : LABEL "maintainer"=$email
 ---> Using cache
 ---> 025aef996057
Step 4/14 : LABEL "rating"="Five Stars" "class"="First Class"
 ---> Using cache
 ---> 5e8d43c0f8aa
Step 5/14 : USER root
 ---> Using cache
 ---> 11032d2342e0
Step 6/14 : ENV AP=/data/app
 ---> Using cache
 ---> 89df9f90142a
Step 7/14 : ENV SCPATH=/etc/supervisor/conf.d
 ---> Using cache
 ---> de2cc4bee178
Step 8/14 : RUN apt-get -y update-all && apt-get -y install supervisor
 ---> Running in bf3ce3099b6a
E: Invalid operation update-all
The command '/bin/sh -c apt-get -y update-all && apt-get -y install supervisor' returned a non-zero code: 100
root@ahmadubuntu:/home/ahmad/docker-node-hello#
``` 


[A3]
أنت الآن تطرح أروع سؤالين يمكن أن يطرحهما شخص يفهم فلسفة عمل دوكر العميقة. إجابة هذين السؤالين ستكشف لك كيف يفكر محرك دوكر خلف الكواليس، ولماذا خذلك الكتاب في اللحظة الأخيرة!

دعنا نمسك السؤالين ونفصصهما هندسياً:

### السؤال الأول: لماذا قمت بإعادة البناء ومع ذلك فشل مجدداً عند `update-all`؟

**الإجابة الصادمة:** لأنك لم تقم بتعديل ملف الـ `Dockerfile` الحقيقي باستخدام محرّر نصوص (مثل `nano` أو `vs code`)!

انظر إلى سجل البناء الثاني الذي أرسلته، وتحديداً عند الخطوة الثامنة:

Plaintext

```
Step 8/14 : RUN apt-get -y update-all && apt-get -y install supervisor
 ---> Running in bf3ce3099b6a
E: Invalid operation update-all
```

الكتاب عندما قال لك: _"The Dockerfile can be fixed, so that RUN apt-get -y update-all now reads RUN apt-get -y update"_ كان يقصد أن تذهب أنت بنفسك وتفتح ملف الـ `Dockerfile` على جهازك وتقوم بمسح كلمة `-all` وتخزين الملف، ثم تشغيل أمر البناء.

**ما الذي حدث معك؟** أنت دخلت إلى الحاوية التفاعلية عبر الأمر `docker run` ونفذت يدويًا أمر `apt-get update` ونجح. لكن بمجرد كتابتك لأمر `exit` وخروجك من الحاوية، تلاشت هذه الحاوية تماماً (لأنك استخدمت معامل `--rm` الذي يمسح الحاوية بمجرد الخروج)، ولم يتأثر ملف الـ `Dockerfile` النصي الموجود على جهازك الـ Ubuntu بأي شيء!

عندما كتبت أمر البناء مجدداً، قرأ دوكر نفس الملف القديم الذي ما زال يحتوي على كلمة `update-all` الملعونة، فنفذها وفشل مجدداً.

**الحل الآن:** اكتب في السيرفر عندك: `nano Dockerfile` واذهب إلى السطر الثامن وامسح `-all` لتصبح `RUN apt-get -y update && apt-get -y install supervisor` ثم احفظ الملف، وأعد البناء وسينطلق ك الصاروخ!

### السؤال الثاني: لماذا أدخلك دوكر إلى الطبقة القديمة `e9dc576f63b5` بنجاح رغم أن البناء الجديد أنتج طبقة برقم `de2cc4bee178`؟

هذا هو سحر **الـ Layer Caching (مخزن الطبقات)** في دوكر المعتمد على الـ SHA.

**السر باختصار:** الطبقة القديمة `e9dc576f63b5` والطبقة الجديدة `de2cc4bee178` هما **توأم متطابق تماماً** في المحتوى، ولكن ولدا في أوقات مختلفة!

دعنا نرى كيف حدث ذلك:

1. في البناء الأول (قبل ساعة)، قام دوكر بتنفيذ الخطوات من 1 إلى 7، وجمع الإعدادات (نفس الكود، نفس الإيميل، نفس متغيرات البيئة)، وأنتج طبقة بالرقم `e9dc576f63b5`. وحفظ هذه الطبقة في الهارد ديسك الخاص بجهازك.
    
2. في البناء الثاني (الآن) عندما استخدمت معامل `--no-cache`، قلت لدوكر: _"لا تستخدم الكاش واصنع أرقاماً جديدة"_. فقام دوكر بإعادة توليد الخطوات من 1 إلى 7 مجدداً، ولأن السيرفر أعطى أرقاماً عشوائية جديدة للحاويات الوسيطة أثناء البناء، خرجت الطبقة رقم 7 برقم جديد تماماً وهو `de2cc4bee178`.
    

**لماذا سمح لك بدخول القديمة والجديدة؟** لأن دوكر لم يحذف الطبقة القديمة `e9dc576f63b5` من جهازك! هي ما زالت مخزنة في الهارد ديسك كـ "صورة يتيمة" (Dangling Image) ليس لها اسم (Tag) ولكنها تحتوي على بيئة العمل كاملة وصالحة للاستخدام.

عندما طلبت منه:

- `docker run ... e9dc576f63b5`: بحث في الهارد ديسك، ووجدها وتشغلت بنجاح.
    
- `docker run ... de2cc4bee178`: بحث في الهارد ديسك، ووجد النسخة الجديدة وتشغلت أيضاً بنجاح.
    

### الدليل القاطع من الـ Logs الخاصة بك:

انظر ماذا قال لك دوكر في البناء الثاني عندما لم تستخدم `--no-cache`:

Plaintext

```
Step 6/14 : ENV AP=/data/app
 ---> Using cache
 ---> 89df9f90142a
Step 7/14 : ENV SCPATH=/etc/supervisor/conf.d
 ---> Using cache
 ---> de2cc4bee178
```

كلمة `Using cache` تعني أن دوكر ذكي جداً؛ عرف أن هذه الخطوات تم تنفيذها بدقة، فثبت الرقم الأحدث `de2cc4bee178` وأصبح يعتبره هو الأب الشرعي للخطوة الثامنة.

### الخلاصة العملية:

1. التعديل والتصحيح يجب أن يتم في ملف الـ `Dockerfile` النصي على جهازك وليس من داخل الحاوية.
    
2. دوكر لا يمسح صورك القديمة تلقائياً، لذلك يمكنك الدخول لأي طبقة نجحت في أي وقت من تاريخ جهازك طالما لم تقم بعمل تنظيف شامل (`docker system prune`).

----

[Q4]

معنى ذلك ان الكاش يتراكم وقد يسبب مشاكل فى المستقبل؟

[A4]

نعم، تفكيرك في السليم تماماً! لقد لمست واحدة من أكبر المشاكل اليومية التي تواجه مهندسي الـ DevOps حول العالم، وهي مشكلة **"تراكم الكاش واستهلاك المساحة" (Docker Disk Bloat)**.

الكاش في دوكر سلاح ذو حدين؛ هو صديقك لأنه يجعل البناء سريعاً جداً، ولكنه قد يتحول إلى عدو لدود يسبب نوعين من المشاكل: **مشاكل مساحة (امتلاء الهارد ديسك)**، و**مشاكل تقنية (أخطاء في البناء)**.

إليك بالتفصيل كيف يتراكم الكاش وما هي المشاكل التي يسببها وكيف تسيطر عليه كالمحترفين:

## 1. المشكلة الأولى: امتلاء مساحة القرص (Disk Space Bloat)

كلما فشل البناء أو قمت بالتعديل واستخدمت `--no-cache`، فإن دوكر يترك الطبقات القديمة (مثل `e9dc576f63b5`) مخزنة في مكان سري داخل الهارد ديسك الخاص بجهازك الـ Ubuntu (تحديداً في مسار `/var/lib/docker/`).

هذه الطبقات تتحول إلى ما يسمى **"الصور الدانجلية" (Dangling Images)** أو الصور اليتيمة.

- **خطورتها:** ليس لها اسم (Tag) ويظهر اسمها في التيرمينال على شكل `<none>:<none>`. مع الوقت، لو كان مشروعك كبيراً ويحمل حزمًا بمساحات ضخمة، قد تفاجأ بأن دوكر التهم 50 أو 100 جيجابايت من مساحة جهازك دون أن تدري!
    

## 2. المشكلة الثانية: كاش خادع يسبب أخطاء تقنية (Stale Cache)

في بعض الأحيان، الكاش قد يخدع دوكر ويجعله يظن أن كل شيء على ما يرام بينما الواقع تغير!

**مثال شهير جداً:** تخيل أن لديك هذا السطر في الـ Dockerfile:

Dockerfile

```
RUN apt-get -y update && apt-get -y install curl
```

إذا قمت ببناء هذه الصورة اليوم، سينجح دوكر ويحفظ هذه الخطوة في الكاش. بعد 6 أشهر، قام مطورو أداة `curl` بإصدار تحديث أمني خطير ومهم جداً. إذا جئت أنت وأعدت بناء الصورة **بدون** `--no-cache`:

1. سيرى دوكر السطر: `RUN apt-get -y update...`
    
2. سيقول: _"أوه، أنا نفذت هذا السطر من قبل ولديه كاش جاهز!"_
    
3. سيستخدم الكاش القديم (`Using cache`) ولن يذهب للإنترنت، وبالتالي **لن يأخذ التحديث الأمني الجديد**، وستخرج صورتك ثغراتها قديمة لأن دوكر اعتمد على كاش تم التقاطه قبل 6 أشهر!
    

## كيف تسيطر على الكاش وتمنع المشاكل مستقبلاً؟

دوكر يوفر لك "أدوات تنظيف" ذكية جداً يجب أن تحفظها عن ظهر قلب:

### أ. أمر التنظيف السحري (المكنسة)

إذا شعرت أن الكاش تراكم وأخذ مساحة كبيرة، اكتب هذا الأمر في جهازك الـ Ubuntu:

Bash

```
docker system prune
```

هذا الأمر يبحث عن أي حاوية متوقفة، وأي شبكة غير مستخدمة، وأي طبقة كاش يتيمة (Dangling Image) ليس لها اسم، ويقوم بمسحها فوراً ليعيد لك مساحة الهارد ديسك.

### ب. التنظيف العنيف (Destroyer)

إذا أردت مسح **كل شيء** غير مستخدم تماماً، بما في ذلك الكاش القديم للصور التي لها أسماء ولكنك لا تشغلها حالياً:

Bash

```
docker system prune -a --volumes
```

_هدير هذا الأمر سيمسح كل الكاش المتراكم ويعيد دوكر وكأنه تم تثبيته لأول مرة اليوم._

### ج. فحص المساحة المستهلكة

لكي تعرف كم يستهلك دوكر من جهازك الآن قبل أن تنظف، اكتب:

Bash

```
docker system df
```

سيعطيك تقريراً مفصلاً: كم جيجا تستهلك الصور، وكم يستهلك الكاش (Build Cache).

### خلاصة القول:

الكاش يتراكم نعم، ولكنه لا يسبب مشاكل طالما أنك:

1. تستخدم `--no-cache` عندما تريد إجبار دوكر على تحميل حزم جديدة من الإنترنت.
    
2. تقوم بتشغيل `docker system prune` مرة كل أسبوع أو أسبوعين لتنظيف مخلفات التجارب وبقايا الطبقات القديمة.


---

[Q5]

```
root@ahmadubuntu:/home/ahmad/docker-node-hello# docker system df                                                                                                                           
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE                                                                                                                                  
Images          14        5         4.168GB   1.566GB (37%)                                                                                                                                
Containers      6         1         73.73kB   65.54kB (88%)                                                                                                                                
Local Volumes   0         0         0B        0B                                                                                                                                           
Build Cache     75        0         3.544GB   1.094GB

```

فسرلى الفرق بين RECLAIMABLE و SIZE

[A5]

قراءتك لجدول `docker system df` ممتازة، وأرقامك تُظهر بوضوح أن جهازك بدأ يجمع مخلفات التجارب والكاش (لديك أكثر من **1.5 جيجابايت** في الصور، و**1 جيجابايت** في كاش البناء، كلها مساحات مهدرة!).

لكي تفهم الفرق الدقيق بين **SIZE** و **RECLAIMABLE**، تخيل أن دوكر مدير مالي صارم يحسب المساحات بناءً على: _"ما هو الحجم الإجمالي؟"_ مقابل _"ما الذي يمكننا التخلص منه حالاً دون إفساد النظام؟"_.

إليك التفسير المفصل لكل عمود:

## 1. العمود الأوّل: SIZE (الحجم الإجمالي الحالي)

هو **المساحة الفعلية الكلية** التي تستهلكها هذه المواد على الهارد ديسك الخاص بك حالياً.

- في سطر الـ **Images**: لديك 14 صورة تستهلك مجتمعة **4.168 جيجابايت**.
    
- في سطر الـ **Build Cache**: ملفات الكاش المؤقتة تستهلك **3.544 جيجابايت**.
    

> **باختصار:** الـ SIZE يمثل: "كم جيجابايت مأخوذة من مساحة الهارد ديسك الخاص بجهازي الآن بسبب دوكر؟".

## 2. العمود الثاني: RECLAIMABLE (المساحة القابلة للاسترداد)

هو **المساحة التي يمكنك استعادتها فوراً وبأمان** إذا نفذت أمر التنظيف (`docker system prune`)، لأنها مساحات تخص مواد **"غير نشطة" (Inactive / Dangling)**.

دعنا نأخذ سطر الـ **Images** كمثال لنفهم كيف حسبها دوكر:

- **SIZE الإجمالي:** 4.168 جيجابايت.
    
- **ACTIVE (النشطة):** هناك 5 صور مستخدمة حالياً داخل حاويات تعمل أو متوقفة (لكنها موجودة). دوكر **لا يمكنه** مسح هذه الصور لأن هناك حاويات تعتمد عليها.
    
- **RECLAIMABLE:** هناك 9 صور (14 إجمالي - 5 نشطة) يتيمة أو قديمة، لا توجد أي حاوية في جهازك تستخدمها (مثل الطبقة القديمة `e9dc576f63b5` التي تحدثنا عنها سابقاً). مساحتها مجتمعة **1.566 جيجابايت** (وهي تشكل 37% من الحجم الكلي). إذا أمرت دوكر بالتنظيف، سيمسح هذه التسعة فوراً ويعيد لك الـ 1.5 جيجا.
    

## تفكيك جدولك الخاص كالمحترفين:

|**النوع (TYPE)**|**التفسير لما يحدث في جهازك حالياً**|
|---|---|
|**Images**|لديك **1.566 جيجابايت** من الصور الميتة التي لا تحتاجها، يمكنك استردادها فوراً.|
|**Containers**|الحاويات حجمها صغير جداً (كيلوبايت)، لأن الحاوية بمجرد تشغيلها لا تأخذ مساحة كبيرة، المساحة تكون في الصورة نفسها. و88% منها حاويات متوقفة تماماً وقابلة للمسح.|
|**Build Cache**|هذا هو كاش الـ BuildKit والـ Layers القديمة. يستهلك **3.544 جيجابايت**، ويخبرك دوكر أن هناك **1.094 جيجابايت** منها عبارة عن كاش قديم جداً وغير مستخدم في أي بناء حديث (Reclaimable).|

### تشبيه يبسط الفكرة 🏠

تخيل أنك قمت بشراء 14 كتاباً وضعتها في غرفتك (الحجم الإجمالي **SIZE**).

من بين هذه الكتب، هناك 5 كتب تذاكر منها حالياً وتفتحها يومياً (**ACTIVE**).

وهناك 9 كتب انتهيت منها تماماً أو كتب تجارب قديمة ملقاة في الزاوية ولا تفتحها أبداً. هذه الكتب التسعة تمثل الـ **RECLAIMABLE**؛ أي المساحة التي ستحصل عليها في غرفتك لو قررت إلقاء هذه الكتب غير المستخدمة في سلة المهملات.

### نصيحة عملية:

جهازك الآن فيه **أكثر من 2.5 جيجابايت** مساحة مهدرة (مجموع الـ Reclaimable للصور والكاش).

إذا كتبت الآن:

Bash

```
docker system prune
```

ستتحول الـ RECLAIMABLE في الصور إلى 0، وستعود هذه المساحة فوراً لهارد جير جازك الـ Ubuntu!


---

[Q6]

كيف امسح الكاش فقط؟

[A6]

أنت الآن تفكر كمهندس DevOps محترف يريد الحفاظ على الصور الحية والتطبيقات التي تعمل، مع التخلص فقط من "الفضلات المؤقتة" الناتجة عن عمليات البناء (Builds)!

لو نفذت أمر `docker system prune` العادي، فإنه سيمسح الحاويات المتوقفة والصور غير المستخدمة بجانب الكاش. لكن لكي تمسح **الكاش الخاص بالبناء فقط** (أي سطر الـ `Build Cache` الذي يستهلك عندك 3.5 جيجابايت) وتترك بقية الصور والحاويات كما هي تماماً، عليك استخدام الأوامر المخصصة لـ **BuildKit** و **Buildx**.

إليك الطرق المحددة لمسح الكاش فقط بناءً على ما تستخدمه:

### 1. الطريقة الاحترافية والأشمل (لمسح كل كاش البناء)

امسح كاش محرك البناء بالكامل دفعة واحدة باستخدام هذا الأمر:

Bash

```
docker builder prune
```

أو إذا كنت تستخدم أداة `buildx` الحديثة (وهو الأفضل):

Bash

```
docker buildx prune -a
```

- **ماذا يفعل هذا الأمر؟** يذهب مباشرة إلى مساحة الـ `Build Cache` (التي حجمها عندك 3.544GB) ويقوم بتصفيرها تماماً.
    
- **الميزة:** لن يلمس أي صورة (Image) من الـ 14 صورة الموجودة عندك، ولن يلمس حاوياتك الحية. هو فقط يمسح ملفات الكاش المؤقتة التي استخدمها دوكر لتسريع عمليات البناء السابقة.
    

### 2. مسح كاش البناء لـ "مشروع محدد" فقط

تخيل أنك تعمل على مشروعين؛ مشروع Node.js ومشروع Python، وتريد مسح كاش الـ Node.js فقط لأنك عدلت فيه تعديلات جذرية ولا تريد مسح كاش الـ Python لتوفير الوقت.

في هذه الحالة، لا تمسح الكاش عبر الأوامر السابقة، بل استخدم معامل `--no-cache` **أثناء أمر البناء نفسه** لمرة واحدة:

Bash

```
DOCKER_BUILDKIT=0 docker image build --no-cache -t spkane/scratch-helloworld:latest .
```

- **ماذا يفعل هذا؟** يخبر دوكر: _"تجاهل الكاش القديم لهذا المشروع واجبر كل الطبقات على الولادة من جديد من الإنترنت، لكن اترك كاش المشاريع الأخرى في الهارد ديسك بسلام"_.
    

### 3. مسح كاش الـ `builder` المخصص (إذا كنت طبقت درس الـ Multiarch)

في صفحات الكتاب السابقة، قمنا بإنشاء محرك بناء مخصص أسميناه `builder` عبر الأمر `docker buildx create --name builder`. هذا الـ builder له كاش مستقل تماماً داخل حاوية خاصة به.

لمسح كاش هذا الـ builder تحديداً دون غيره، اكتب:

Bash

```
docker buildx prune --builder builder
```

### الموصى به لك الآن 💡

بما أن هدفك هو تنظيف الـ 3.5 جيجابايت الخاصة بكاش البناء دون خسارة صورك، نفذ هذا الأمر في التيرمينال الخاص بجهازك الـ Ubuntu:

Bash

```
docker buildx prune -a
```


----

[Q7]

حسنا فسر لى كل سطر (وهى جزء من مخرجات البناء الناتجة عن الامر
`docker image build --network=host -t spkane/scratch-helloworld:debug --no-cache --target deploy  .`

حيث buildkit  يعمل)

 ```
=> exporting to image                                                                                                                                                                0.5s 
 => => exporting layers                                                                                                                                                               0.3s 
 => => exporting manifest sha256:9fbd1945bf621244c1bc10e8c62dcbe53a70f1ccadcc26abe74e99e207145df7                                                                                     0.0s 
 => => exporting config sha256:e438617877f153d1179551e804a184165d2517657d892076c6aefbea8291abe7                                                                                       0.0s 
 => => exporting attestation manifest sha256:382caae76476415c9b43dbc5a758ef4afb917a2b3c59ff6b0ced7f8f7ee98a7e                                                                         0.0s 
 => => exporting manifest list sha256:95d5651791e87b0cc42628c1cb731708e2f9097f6a602d999a0a1a98bacb660b                                                                                0.0s 
 => => naming to docker.io/spkane/scratch-helloworld:debug                                                                                                                            0.0s 
 => => unpacking to docker.io/spkane/scratch-helloworld:debug
 ```

ولماذا اخترت e438617877f1 تحديدا ليعبر عن البناء؟

[A7]

هذا الجزء هو "مرحلة التعبئة والتغليف" (Packaging Phase) في محرك BuildKit الحديث. عندما ينتهي دوكر من تنفيذ الأوامر، لا يترك الملفات مبعثرة، بل يقوم بتجميعها وتجهيزها في قالب رسمي يطابق مواصفات "مبادرة الحاويات المفتوحة" (OCI standard).

دعنا نذاكر هذه الأسطر بدقة لنفهم دور كل سطر، ثم نجيب على سؤالك الذكي جداً حول سبب اختيار هذا الـ SHA تحديداً ليعبر عن البناء.

## أولاً: تفسير الأسطر سطراً بسطر

### 1. الخطوة الأم: البدء في التصدير

Plaintext

```
 => exporting to image                     0.5s
```

- **التفسير:** يقول لك BuildKit: _"لقد انتهيت من تشغيل الأوامر، والآن سأقوم بتحويل هذه النتائج من مجرد كاش داخلي إلى (صورة دوكر حقيقية) قابلة للاستخدام والتشغيل"_. استغرقت هذه العملية نصف ثانية.
    

### 2. ضغط الطبقات

Plaintext

```
 => => exporting layers                    0.3s
```

- **التفسير:** هنا يقوم دوكر بضغط المجلدات والملفات التي نتجت عن البناء (مثل ملفات الجافا سكريبت وبرنامج السوبرفايزر) وتحويلها إلى ملفات مضغوطة (Tarballs) تمثل طبقات الصورة الفردية.
    

### 3. كتابة وثيقة المحتويات (Manifest)

Plaintext

```
 => => exporting manifest sha256:9fbd1945...
```

- **التفسير:** الـ **Manifest** هو ملف JSON يمثل "الفهرس الداخلي للصورة". هذا الملف يحتوي على قائمة بـ الـ SHAs الخاصة بجميع الطبقات المضغوطة بالترتيب (الطبقة 1، ثم 2، ثم 3). الـ SHA هنا (`9fbd1945...`) هو المعرّف الخاص بملف الفهرس هذا.
    

### 4. كتابة ملف الإعدادات (Config) — _وهنا مربط الفرس!_

Plaintext

```
 => => exporting config sha256:e4386178...
```

- **التفسير:** الـ **Config** هو ملف JSON يحتوي على إعدادات تشغيل الصورة؛ مثل: ما هو المتغير البيئي ($AP)؟ ما هو المجلد الافتراضي (WORKDIR)؟ وما هو أمر التشغيل النهائي (CMD)؟ وما هو نوع المعالج (Architecture)؟ وحصل هذا الملف على SHA المتميز: **`e4386178...`**.
    

### 5. التوقيع الأمني وإثبات المنشأ (Attestation)

Plaintext

```
 => => exporting attestation manifest sha256:382caae7...
```

- **التفسير:** ميزة حديثة في BuildKit لضمان الأمان وسلامة سلاسل الإمداد (Software Supply Chain). يقوم دوكر بتوليد ملف يثبت "كيف بُنيت الصورة وما هي الأدوات المستخدمة" (Provenance/SBOM)، لتتأكد السيرفرات مستقبلاً أن الصورة لم يتم التلاعب بها.
    

### 6. إنشاء قائمة المانيفست الشاملة (Manifest List)

Plaintext

```
 => => exporting manifest list sha256:95d56517...
```

- **التفسير:** هذه هي القائمة العليا الشاملة التي تجمع تحتها المانيفست الخاص بـ المعالجات المختلفة (حتى لو كنت تبني لمعمارية واحدة حالياً، يقوم BuildKit بتجهيز هذا الهيكل دائماً).
    

### 7. التسمية والربط المحلي

Plaintext

```
 => => naming to docker.io/spkane/scratch-helloworld:debug
 => => unpacking to docker.io/spkane/scratch-helloworld:debug
```

- **التفسير:** أخيراً، قام دوكر بربط كل هذه الملفات والـ SHAs بالاسم البشري الذي اخترته أنت (`spkane/scratch-helloworld:debug`) ثم قام بفك ضغطها (Unpacking) داخل محرك دوكر المحلي لجهازك الـ Ubuntu لتصبح جاهزة للتشغيل فوراً عبر أمر `docker run`.
    

## ثانياً: لماذا اخترتُ `e438617877f1` تحديداً ليعبر عن البناء؟

سؤالك عبقري! في مخرجات BuildKit تظهر لنا عدة SHAs (للـ manifest، والـ config، والـ manifest list). فلماذا عندما نريد تشغيل الصورة أو الإشارة إلى "هوية" الصورة، نختار الـ **Config SHA** تحديدا؟

في الفلسفة التصميمية لدوكر: **الصورة ليست مجرد ملفات، الصورة هي (ملفات + طريقة تشغيلها)**.

- ملف الـ **Manifest** (`9fbd1945...`) يعرف فقط أسماء الملفات المضغوطة على القرص.
    
- ملف الـ **Config** (`e4386178...`) هو الذي يعرف **كل شيء عن هوية الصورة وتاريخها**؛ هو الذي يعلم أن المستخدم هو `root` وأن المجلد هو `/data/app` وأن الصورة مبنية حتى مرحلة الـ `deploy`.
    

لذلك، عندما ينجح البناء، يقوم دوكر باعتماد الـ **Config SHA** ليكون هو الـ **Image ID** الرسمي.

### الدليل القاطع من جهازك:

إذا كتبت الآن في التيرمينال خارج الحاوية الأمر التالي واستعلمت عن الصور:

Bash

```
docker images
```

ستجد جدولاً يحتوي على صورتك الجديدة، وانظر تحت عمود **IMAGE ID**.. ستفاجأ بأن دوكر كتب لك أول 12 رمزاً من سطر الـ config تحديداً: **`e438617877f1`**!

لذلك، عندما أردنا الدخول إلى الحاوية لاختبارها يدوياً، اخترنا هذا المعرّف، لأنه يمثل الحزمة المتكاملة (الهوية والملفات معاً) التي ولدت عند نهاية مرحلة الـ `deploy`.



----


[Q8]

كان هذا اخر بناء 

لكن المفترض حسب اختيارك ان يكون الsha 
`229b54e4b05b0`

لكنه اختار 
`16d7048e29d8`

لماذا?

```
root@ahmadubuntu:/home/ahmad/docker-node-hello#  docker image build --network=host -t spkane/scratch-helloworld:debug --no-cache --target deploy  . 
[+] Building 11.6s (11/11) FINISHED                                                                                                                                         docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                  0.0s
 => => transferring dockerfile: 858B                                                                                                                                                  0.0s
 => [internal] load metadata for docker.io/library/node:18.13.0                                                                                                                       0.0s
 => [internal] load .dockerignore                                                                                                                                                     0.0s
 => => transferring context: 45B                                                                                                                                                      0.0s
 => CACHED [deploy 1/6] FROM docker.io/library/node:18.13.0@sha256:d871edd5b68105ebcbfcde3fe8c79d24cbdbb30430d9bd6251c57c56c7bd7646                                                   0.0s
 => => resolve docker.io/library/node:18.13.0@sha256:d871edd5b68105ebcbfcde3fe8c79d24cbdbb30430d9bd6251c57c56c7bd7646                                                                 0.0s
 => [internal] load build context                                                                                                                                                     0.0s
 => => transferring context: 233B                                                                                                                                                     0.0s
 => [deploy 2/6] RUN apt-get update &&     apt-get install -y --no-install-recommends supervisor &&     rm -rf /var/lib/apt/lists/*                                                  10.6s
 => [deploy 3/6] RUN mkdir -p /var/log/supervisor                                                                                                                                     0.1s 
 => [deploy 4/6] COPY ./supervisord/conf.d/* /etc/supervisor/conf.d/                                                                                                                  0.0s 
 => [deploy 5/6] COPY *.js* /data/app/                                                                                                                                                0.0s 
 => [deploy 6/6] WORKDIR /data/app                                                                                                                                                    0.0s 
 => exporting to image                                                                                                                                                                0.6s 
 => => exporting layers                                                                                                                                                               0.4s 
 => => exporting manifest sha256:898c6e438d15b5ffa7da40d80bd3077d6f68b7747b3a15e3df95afdb2916521e                                                                                     0.0s
 => => exporting config sha256:229b54e4b05b00835dd5d359062f2074d0e074328876c32b9d546dded43c7dd6                                                                                       0.0s
 => => exporting attestation manifest sha256:ebee5e36f32bb17823c965c5076b2bea1c2d557e6f7dabcb16ab14c9230663da                                                                         0.0s
 => => exporting manifest list sha256:16d7048e29d85617d00401cb3bb2c43172567bcd03860acd359cb9326a5593bd                                                                                0.0s
 => => naming to docker.io/spkane/scratch-helloworld:debug                                                                                                                            0.0s
 => => unpacking to docker.io/spkane/scratch-helloworld:debug                                                                                                                         0.2s
root@ahmadubuntu:/home/ahmad/docker-node-hello# docker images
                                                                                                                                                                       i Info →   U  In Use
IMAGE                                                ID             DISK USAGE   CONTENT SIZE   EXTRA
agent-architecture-review-sample_arch-agent:latest   35bf4fd39319        437MB         98.1MB    U   
alpine:latest                                        51183f2cfa63       13.1MB         3.95MB        
busybox:latest                                       e3652a00a2fa       6.78MB         2.22MB        
example/docker-node-hello:latest                     b4f1a552d247       1.46GB          372MB        
fedora:latest                                        781b7642e8bf        271MB         70.7MB        
myfedora:latest                                      5a1f14821489        551MB          161MB        
nginx:latest                                         553f64aecdc3        228MB         62.6MB        
node:18.13.0                                         d871edd5b681       1.44GB          370MB    U   
spkane/scratch-helloworld:debug                      16d7048e29d8       1.45GB          371MB        
spkane/scratch-helloworld:latest                     0dbaea719885       1.46GB          372MB        
ubuntu:latest                                        d1e2e92c075e        119MB         31.7MB
```

[A8]

ملحوظة ممتازة وقوة ملاحظة جبارة يا أحمد! هذا السؤال يثبت أنك تدقق في التفاصيل التي يمر عليها الكثيرون مرور الكرام.

تفسيرك السابق كان صحيحاً مئة بالمئة **طبقاً للمدرسة التقليدية لدوكر**، ولكن ما فاجأنا هنا وجعل النظام يختار الـ SHA الخاص بـ `manifest list` وهو **`16d7048e29d8`** ليكون هو الـ ID الخاص بالصورة، يعود إلى تحديث جوهري في آلية عمل **BuildKit** الحديثة عند التعامل مع ميزة تسمى الـ **Attestations**.

دعني أشرح لك بالتفصيل والعمق الهندي لماذا تغيّر سلوك دوكر في هذا البناء تحديداً:

### 1. ما الذي غيّر اللعبة؟ (السطر المسمى `attestation`)

انظر إلى السجلات بدقة، ستجد هذا السطر:

Plaintext

```
 => => exporting attestation manifest sha256:ebee5e36...
```

في محرك BuildKit الحديث، عندما تقوم بالبناء، يقوم دوكر تلقائياً بتوليد ملفات أمان تسمى **Attestations** (مثل سجلات إثبات المنشأ وفحص الثغرات لضمان سلامة الصورة).

بسبب وجود هذه الشهادة الأمنية (Attestation)، لم تعد الصورة مجرد ملف "إعدادات" (Config) متبوع بطبقات فحسب، بل أصبحت **"حزمة متعددة الأجزاء"** تحتوي على:

1. الصورة الأساسية الخاصة بك (وملف إعداداتها `229b54e4b05b`).
    
2. ملف الشهادة الأمنية والـ SBOM الخاص بها (`ebee5e36`).
    

### 2. كيف يربط دوكر هذه الأجزاء؟ (دور الـ Manifest List)

بما أن هناك جزءاً تقنياً جديداً أُضيف للصورة (الشهادة الأمنية)، يحتاج دوكر إلى "غلاف خارجي أعم" يجمع الصورة مع شهادتها الأمنية في مكان واحد. هذا الغلاف الخارجي هو الـ **Manifest List** وحصل هنا على المعرّف: **`16d7048e29d8`**.

بما أن هذا الـ Manifest List أصبح هو المرجع الأعلى والأخير الذي يحتوي على كل شيء (الصورة + الإعدادات + الأمان)، قام دوكر باعتماده تلقائياً ليكون هو الـ **IMAGE ID** الرسمي الذي تراه في جدول `docker images`.

### 3. سيناريو توضيحي لشجرة العائلة الحالية:

إذا قمنا بتفكيك الـ ID الخاص بصورتك `16d7048e29d8` سنجد داخله المسار التالي:

- **الغلاف الخارجي (Image ID التابع لك):** `16d7048e29d8` (Manifest List)
    
    - يافطة تشير إلى 👈 **ملف الإعدادات والطبقات:** `229b54e4b05b` (الذي توقعناه سوياً، وهو موجود بالفعل بالداخل ويحمل الكود الفعلي للتطبيق).
        
    - يافطة تشير إلى 👈 **ملف الأمان والتوثيق:** `ebee5e36` (الـ Attestation).
        

ولأن دوكر يعطيك دائماً المعرّف الخاص بالـ "غلاف الخارجي الأكبر"، ظهر لك الرقم الأخير في الجدول.

### معلومة للمحترفين (كيف تجبره على العودة لطريقتنا القديمة؟)

إذا كنت لا تريد من BuildKit أن يصنع هذه الشهادات الأمنية وتريد أن يعود الـ Image ID مطابقاً تماماً لملف الـ Config (`229b54e4b05b`) كما كان يحدث قديماً، يمكنك إخباره أثناء البناء بإيقاف الـ attestations تماماً عبر إضافة هذا المعامل:

Bash

```
docker image build --provenance=false --network=host -t spkane/scratch-helloworld:debug --no-cache --target deploy .
```

لو جربت هذا الأمر، ستجد أن سطر الـ `attestation` سيختفي، وسيعود الـ Image ID في جدول `docker images` ليكون هو الـ Config SHA مباشرة!


----
---



## Multiarchitecture Builds
اشرح النص

```
Multiarchitecture Builds

Since the launch of Docker, the AMD64/X86_64 architecture has been the primary platform that most containers have targeted. However, this has started to change sig‐ nificantly. More and more developers are using systems based on ARM64/AArch64, and cloud companies are starting to make ARM-based VMs available through their platforms, due to the lower computing costs associated with the ARM platform.

This can cause some interesting challenges for anyone who needs to build and main‐ tain images that will target multiple architectures. How can you maintain a single, streamlined codebase and pipeline while still supporting all of these different targets?

Luckily, Docker has released a plug-in for the docker CLI, called buildx, which can help make this process pretty straightforward. In many cases, docker-buildx will already be installed on your system, and you can verify this like so:

$ docker buildx version  
github.com/docker/buildx v0.9.1 ed00243a0ce2a0aee75311b06e32d33b44729689

If you need to install the plug-in, you can follow the directions from the GitHub repo.

By default, docker-buildx will leverage QEMU-based virtualization and binfmt_misc to support architectures that differ from the underlying system. This may already be set up on your Linux system, but just in case, it is a good idea to run the following command when you are first setting up a new Docker server, just to ensure that the QEMU files are properly registered and up to date:

$ docker container run --rm --privileged multiarch/qemu-user-static \ --reset -p yes

    Setting /usr/bin/qemu-alpha-static as binfmt interpreter for alpha
    Setting /usr/bin/qemu-arm-static as binfmt interpreter for arm
    Setting /usr/bin/qemu-armeb-static as binfmt interpreter for armeb
    ...

    Setting /usr/bin/qemu-aarch64-static as binfmt interpreter for aarch64
    Setting /usr/bin/qemu-aarch64_be-static as binfmt interpreter for aarch64_be
    ...

Unlike the original embedded Docker build functionality, which ran directly on the server, BuildKit can utilize a build container when it builds images, which means that there is a lot of functional flexibility that can be delivered with that build container. In the next step, we are going to create a default buildx container called builder.
```

هذا الجزء من الكتاب يشرح **واحدة من أهم النقلات النوعية في تاريخ الحاويات**، وهو مفهوم **"البناء متعدد المعماريات" (Multiarchitecture Builds)**. الكتاب يضع يدك هنا على المشكلة الحقيقية التي يواجهها المطورون اليوم، ثم يشرح الحل العبقري الذي قدمته دوكر.

إليك شرح وفك تشفير هذا النص باستفاضة تامة مقسماً إلى ثلاثة أفكار رئيسية:

## 1. جذر المشكلة: صراع العروش بين المعالجات (AMD64 vs ARM64)

- **الماضي المستقر:** منذ نشأة دوكر، كان العالم كله يركز على معمارية واحدة وهي **AMD64** (المعروفة بـ X86_64)، وهي المعالجات التقليدية من شركتي Intel و AMD التي تعمل بها أغلب السيرفرات وأجهزة الكومبيوتر.
    
- **التحول الكبير:** الآن تغير الوضع تماماً؛ أصبح أغلب المطورين يحملون أجهزة لابتوب (مثل أجهزة Mac بمعالجات M1/M2/M3) تعمل بمعمارية مختلفة تماماً تسمى **ARM64** (أو AArch64). بالإضافة إلى أن شركات السحاب الكبرى (مثل AWS و Google Cloud) بدأت توفر سيرفرات مبنية على ARM لأنها تستهلك طاقة أقل بكثير وبالتالي **تكلفة تشغيلها أرخص للشركات**.
    
- **التحدي الهندي:** إذا بنيت صورة دوكر على جهازك الـ Mac (ARM)، فلن تعمل على سيرفر الشركة (Intel)، والعكس صحيح! فكيف نحافظ على كود واحد (Single Codebase) وخط إنتاج واحد (Pipeline)، وفي نفس الوقت ننتج صوراً تعمل على كل هذه المعالجات المختلفة؟
    

## 2. السلاح السحري الأول: أداة `docker buildx`

الحل الذي قدمته دوكر هو إضافة (Plug-in) للـ CLI الخاص بها يسمى **`buildx`**.

- هذا الأمر ليس بديلاً عن دوكر، بل هو محرك بناء حديث يعتمد على تقنية **BuildKit** التي رأيناها في تجربتك السابقة.
    
- الكتاب يطلب منك أولاً التأكد من وجود الأداة على جهازك عبر كتابة:
    
    Bash
    
    ```
    docker buildx version
    ```
    
    فإذا ظهر لك رقم النسخة (مثل `v0.9.1`)، فهذا يعني أن الأداة مثبتة وجاهزة للعمل.
    

## 3. السلاح السحري الثاني: كيف يحدث الخداع المعماري؟ (`QEMU` و `binfmt_misc`)

هذا هو الجزء الأكثر عمقاً من الناحية التقنية في النص. كيف يمكن لجهاز يعمل بمعالج Intel أن يبني صورة مخصصة لمعالج ARM؟ هو لا يفهم لغته أصلاً!

هنا يأتي دور **الـ Virtualization (البيئة الافتراضية)** عبر أداة شهيرة جداً في عالم لينكس تسمى **QEMU**.

### فك تشفير الأمر الغريب في النص:

الكتاب ينصحك بتشغيل هذا الأمر كخطوة تأسيسية لأي سيرفر دوكر جديد:

Bash

```
docker container run --rm --privileged multiarch/qemu-user-static --reset -p yes
```

- **ماذا يفعل هذا الأمر؟** هذا الأمر يقوم بحقن "مترجمين فوريين" داخل نواة نظام لينكس (Kernel) الخاص بجهازك باستخدام ميزة في لينكس تسمى `binfmt_misc`.
    
- **النتيجة (كما تظهر في المخرجات):**
    
    Plaintext
    
    ```
    Setting /usr/bin/qemu-arm-static as binfmt interpreter for arm
    Setting /usr/bin/qemu-aarch64-static as binfmt interpreter for aarch64
    ```
    
    هذا يعني أنك قمت بتركيب "مترجم لغات" داخل نظام التشغيل. عندما يطلب `buildx` بناء صورة لـ ARM، تتدخل أداة `qemu-aarch64-static` لتقوم بترجمة أوامر الـ ARM فوراً إلى لغة يفهمها معالج جهازك الحالي.
    

## 4. الفلسفة الجديدة: الحاوية هي التي تبني! (Build Container)

في الختام، يوضح لك الكاتب فرقاً جوهرياً بين دوكر القديم والحديث:

- **قديماً (Legacy Build):** كانت عملية البناء تتم مباشرة داخل محرك دوكر الأساسي المثبت على السيرفر، مما يحد من مرونتها وعزلها.
    
- **حديثاً (BuildKit مع Buildx):** أصبح بإمكان دوكر إنشاء **"حاوية مخصصة ومستقلة تماماً ومحصورة فقط لإدارة عمليات البناء"** ويطلق عليها اسم **`builder`**. هذه الحاوية المنفصلة تمنح المهندسين مرونة تقنية مرعبة (Functional Flexibility)، لأنها تكون مجهزة بكل المترجمين والمحاكيين (مثل QEMU) دون أن تتداخل مع حاويات تطبيقك الحية.
    

وفي السطور القادمة من الكتاب، سيعلمك كيف تنشئ هذا الـ `builder` المخصص وتبدأ البناء الفعلي.


---
---

[Q9

```
docker container run --rm --privileged multiarch/qemu-user-static \--reset -p yes
```
				
معنى ذلك اننى ان لم اشغل الامر السابق فان buildx لن يعمل؟
كيف اعرف الفرجن الخاص ب build العادى ايضا؟

[A9]

أنت تضع يدك على تفاصيل تقنية غاية في الذكاء. إجابة هذين السؤالين ستوضح لك تماماً ما الذي يحدث أوتوماتيكياً في الخلفية وما الذي يتطلب تدخلاً يدوياً منك.

## السؤال الأول: هل لو لم أشغل هذا الأمر لن يعمل `buildx`؟

**الإجابة المختصرة:** سيعمل `buildx` بشكل طبيعي جداً، ولكنه سيكون **أعمى عن المعماريات الأخرى**؛ لن يستطيع البناء إلا لمعمارية جهازك الحالية فقط (مثل AMD64).

**التفسير الهندسي العميق:** أداة `buildx` هي مجرد "المدير" الذي ينظم عملية البناء، لكنها لا تملك القدرة الذاتية على محاكاة معالج آخر. لكي تبني كوداً مخصصاً لمعالج ARM64 وأنت تجلس على جهاز Intel، يحتاج نظام التشغيل لينكس (النواة/Kernel) إلى "مترجم لغوي".

- **على أجهزة Windows و Mac (باستخدام Docker Desktop):** تقوم شركة دوكر بدمج وحقن ملفات QEMU هذه **تلقائياً وبشكل مخفي** داخل النظام. لذلك، مستخدمو الماك والويندوز لا يحتاجون لتشغيل هذا الأمر مطلقاً؛ الـ `buildx` يعمل عندهم لكل المعماريات فوراً.
    
- **على أجهزة Linux الرسمية (مثل جهازك الـ Ubuntu الحالي):** دوكر لا يقوم بحقن أي شيء في نواة النظام تلقائياً احتراماً لخصوصية واستقرار التوزيعة. لذلك، إذا حاولت البناء لمعمارية ARM دون تشغيل هذا الأمر، سينفجر البناء فوراً ويعطيك خطأ يخبرك بأنه لا يملك مترجماً لهذه المعمارية (`Exec format error`).
    

> **الخلاصة:** الأمر السابق هو الذي يعطي `buildx` "القوة الخارقة" ليفهم المعالجات الأخرى على أنظمة لينكس. بدون هذا الأمر، يعمل `buildx` كمعالج بناء عادي لجهازك الحالي فقط.

## السؤال الثاني: كيف أعرف الفيرجن (Version) الخاص بـ build العادي؟

في دوكر التقليدي القديم، لم يكن الـ `build` أداة منفصلة (Plug-in) مثل `buildx` لها إصدار مستقل، بل كان جزءاً لا يتجزأ من **محرك دوكر الأساسي (Docker Engine)**.

لمعرفة تفاصيل النسخة الافتراضية، هناك أمرين يمكنك كتابتهما في التيرمينال الخاص بجهازك الـ Ubuntu:

### 1. الأمر العام لمعرفة نسخة دوكر ومكوناته:

Bash

```
docker version
```

هذا الأمر سيطبع لك تفاصيل السيرفر والعميل (Client & Server). انظر في المخرجات تحت قسم `Server: Docker Engine`:

- رقم الـ **Version** (مثلاً `24.0.7`) هو الذي يحدد جيل الـ Build العادي الذي يمتلكه جهازك.
    
- ستجد أيضاً سطراً مكتوباً فيه `BuildKit: true` أو يوضح النسخة المدمجة داخلياً.
    

### 2. كيف تعرف إصدار الـ Builder الافتراضي الحالي؟

بما أننا في عصر المذاكرة الاحترافية، يمكنك كتابة هذا الأمر لترى كل المحركات المتاحة للبناء على جهازك وإصداراتها:

Bash

```
docker builder ls
```

ستظهر لك قائمة بالمحركات المتاحة (Builders). المحرك الافتراضي للـ build العادي يكون اسمه دائماً **`default`**. ستجد بجانبه نوعه والـ Driver المستخدم، وهي الطريقة الرسمية لمعرفة من الذي يقود عملية البناء على سيرفرك الآن.

