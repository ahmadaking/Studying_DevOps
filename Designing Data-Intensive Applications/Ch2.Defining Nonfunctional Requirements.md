---
title: "البحث عن شرح الكتاب"
source: "https://chatgpt.com/c/6b1b5850-6290-83ea-82f6-125eb6cde7b1"
author:
published: 2026-12-11
created: 2026-12-11
description:
tags:
  - "clippings"
---
هنشرح الفصل باعتباره محاضرة في **Systems Engineering + Software Architecture + DevOps**، مش مجرد تلخيص للكتاب.

هدفنا إنك بعد الفصل ده تقدر:

- تحلل أي System وتحدد إيه المطلوب منه فعلًا.
- تحول كلمات زي Fast وReliable وScalable إلى أرقام قابلة للقياس.
- تفهم ليه بعض الأنظمة بتقع رغم إن كل Server شغال.
- تحدد إمتى تحتاج Vertical Scaling أو Horizontal Scaling.
- تصمم Infrastructure قابلة للتشغيل والصيانة والتطوير.
- تربط قرارات DevOps بمتطلبات النظام الفعلية بدل ما تختار Kubernetes أو Redis أو AWS لمجرد استخدامها.

**الفكرة المركزية للفصل:**

مش كفاية إن النظام يعمل الوظيفة المطلوبة؛ لازم نحدد جودة أدائه، ومدى استمراريته، وقدرته على النمو، ومدى سهولة تشغيله وتغييره.

الفصل بيتناول أربعة محاور أساسية:

![](Attachments/Screenshot%202026-12-11%20at%206.35.39%20AM.png)


هل يمكن تشغيله وفهمه وتطويره بسهولة؟

هنمشي على ترتيب الفصل نفسه، ونستخدم مثالًا واحدًا نرجع إليه طوال الشرح: منصة Social Network شبيهة بـ Facebook، وبعدها نسقط كل مفهوم على مشروع Customer Portal بتاعك المبني باستخدام Flask وNginx وPostgreSQL وRedis وPrometheus وGrafana.

المصدر الأساسي لترتيب الموضوعات هو فهرس الطبعة الثانية، مع الاستعانة بمراجع توضيحية مستقلة.

![](https://www.google.com/s2/favicons?domain=https://www.oreilly.com&sz=32)

O'Reilly Media+2

# **1\. Functional Requirements vs. Nonfunctional Requirements**

قبل ما نتكلم عن Infrastructure أو Architecture، لازم نفهم إحنا بنبني النظام ليه.

## **1.1 Functional Requirements**

هي المتطلبات التي تحدد **What the system does**.

يعني الوظائف التي يجب أن يوفرها النظام للمستخدم.

تخيل إننا بنبني Social Network.

المتطلبات الوظيفية ممكن تكون:

1. المستخدم يستطيع إنشاء حساب.
2. المستخدم يستطيع تسجيل الدخول.
3. المستخدم يستطيع نشر Post.
4. المستخدم يستطيع متابعة مستخدم آخر.
5. المستخدم يستطيع مشاهدة Home Timeline.
6. المستخدم يستطيع الإعجاب بمنشور.
7. المستخدم يستطيع التعليق.

دي كلها Functional Requirements.

لو المستخدم ضغط Like، والنظام سجل الـ Like في قاعدة البيانات، فالوظيفة اشتغلت.

لكن هل ده معناه إن النظام جيد؟

مش بالضرورة.

## **1.2 Nonfunctional Requirements (NFRs)**

دي متطلبات بتحدد **How well the system performs its functions**.

مثلاً:

- المستخدم يشوف الـ Timeline خلال 300ms في 95% من الطلبات.
- النظام يظل متاحًا بنسبة 99.95%.
- النظام يتحمل 100,000 Request per second.
- النظام لا يفقد المنشورات التي تم تأكيد حفظها.
- المهندسون يستطيعون نشر إصدار جديد دون توقف الخدمة.
- يمكن إضافة Features جديدة دون إعادة كتابة النظام بالكامل.

لاحظ الفرق:

| Functional | Nonfunctional |
| --- | --- |
| المستخدم ينشر Post | نشر Post يتم خلال 200ms |
| المستخدم يشاهد Timeline | Timeline تظهر خلال 300ms |
| المستخدم يسجل الدخول | تسجيل الدخول يظل متاحًا 99.95% |
| المستخدم يرفع صورة | النظام يتحمل 10,000 عملية رفع متزامنة |
| المستخدم يسترجع بياناته | البيانات المؤكدة لا تضيع عند تعطل Server |

### **نقطة مهمة جدًا**

Nonfunctional Requirements مش معناها متطلبات ثانوية أو تجميلية.

لو تطبيق البنك يستطيع تحويل الأموال، لكنه أحيانًا يخصم الفلوس مرتين، فالـ Functional Requirement موجودة، لكن النظام فشل في أهم خصائصه.

ولو التطبيق سريع جدًا لكنه لا يعمل معظم الوقت، فهو أيضًا فاشل.

## **1.3 تحويل المتطلبات إلى Engineering Specifications**

خلينا نأخذ مثالًا.

الـ Product Manager يقول:

> The application should be fast.

دي مش Engineering Requirement كافية.

لأننا محتاجين نعرف:

- Fast بالنسبة لمين؟
- أي عملية تحديدًا؟
- في أي ظروف؟
- كم مستخدم في نفس الوقت؟
- هل القياس من داخل التطبيق أم من جهاز المستخدم؟
- ما النسبة المسموح لها بتجاوز الوقت المستهدف؟

نحولها إلى:


`Requirement: 
95% of timeline requests must complete within 300ms.  

Measurement: 
HTTP request duration at the API boundary.  

Load: 
2,000 requests per second.  

Environment: 
Production-like environment.  

Test duration: 
30 minutes.`

الآن أصبح عندنا Requirement يمكن اختبارها.

**تطبيق DevOps:**

أنت كـ DevOps Engineer لازم تحول الـ NFRs إلى:

- Infrastructure sizing.
- Monitoring metrics.
- Alerting thresholds.
- Load testing.
- Autoscaling policies.
- Deployment strategies.
- Disaster recovery requirements.

أنت مش مجرد شخص بيشغل Servers؛ أنت مسؤول عن توفير البيئة التي تحقق المتطلبات دي.

# **2\. Case Study: Social Network Home Timelines**

ده الجزء العملي المهم في الفصل؛ لأنه بيستخدم مشكلة بسيطة ظاهريًا لتوضيح قرارات تصميم الأنظمة.

## **2.1 المشكلة**

تخيل عندنا Social Network.

المستخدم أحمد بيتابع:

- Mohamed
- Ali
- Sara

كل واحد منهم بينشر Posts.

لما أحمد يفتح الصفحة الرئيسية، عايز يشوف المنشورات الخاصة بالأشخاص اللي بيتابعهم، مرتبة من الأحدث للأقدم.

ده اسمه:

**Home Timeline / News Feed**

![System Design Series Part 11: Real-World Case Studies - Wasil Zafar](https://images.openai.com/static-rsc-4/-UpkBE1lsSqe2y4Ji2EMYv_llBhpTKLnwQP67fwf6v5vjfAMFIYu5NHk6r0QYN3S2xPz0SCEl4gAQT_7XvhPZc2omUnZL4RDlTe7h7GjWikdYYk_JoQN_pbAFeyJiWCLGUKz3eCYbtAOFdBPMK49kKsp739-Zi_e4luyPQDuumk?purpose=inline)

[wasilzafar.com](https://www.wasilzafar.com/pages/series/system-design/system-design-real-world-case-studies.html?utm_source=chatgpt.com)

السؤال الهندسي:

إزاي ننفذ الـ Timeline؟

عندنا أكثر من طريقة.

## **2.2 Representing Users, Posts, and Follows**

أولًا محتاجين نمثل البيانات.

ممكن نستخدم Relational Database مثل PostgreSQL.

### **Users Table**

| user\_id | name |
| --- | --- |
| 1 | Ahmad |
| 2 | Mohamed |
| 3 | Ali |
| 4 | Sara |

### **Posts Table**

| post\_id | user\_id | content |
| --- | --- | --- |
| 101 | 2 | Hello World |
| 102 | 3 | Learning DevOps |
| 103 | 4 | New Project |

### **Follows Table**

| follower\_id | followee\_id |
| --- | --- |
| 1 | 2 |
| 1 | 3 |
| 1 | 4 |

لاحظ:

- follower\_id: الشخص الذي يتابع.
- followee\_id: الشخص الذي تتم متابعته.

العلاقة هنا Many-to-Many.

أحمد يتابع أشخاصًا كثيرين، وكل شخص يتابعه أشخاص كثيرون.

### **استعلام لجلب Timeline**

مبدئيًا:


```SQL
SELECT
    posts.post_id,
    posts.user_id,
    posts.content,
    posts.created_at
FROM posts
JOIN follows
    ON posts.user_id = follows.followee_id
WHERE follows.follower_id = 1
ORDER BY posts.created_at DESC
LIMIT 20;
```

إيه اللي بيحصل؟

1. نبحث عن الأشخاص الذين يتابعهم أحمد.
2. نجلب المنشورات الخاصة بهم.
3. نرتب المنشورات حسب تاريخ إنشائها.
4. نرجع أحدث 20 منشورًا.

ده حل منطقي وبسيط.

لكن المشكلة تظهر مع زيادة حجم النظام.

## **2.3 Materializing and Updating Timelines**

هنا الكتاب بيناقش فكرة مهمة جدًا:

**Materialized Timeline**

بدل ما نحسب الـ Timeline من جديد في كل مرة المستخدم يفتح الصفحة، ممكن نحضرها مسبقًا ونخزنها.

خلينا نفهم الفرق.

### **Approach A: Fan-out on Read**

![System Design Blueprint: Fundamentals of Scalable and Reliable Systems | by Krishangulati1 | Medium](https://images.openai.com/static-rsc-4/5WOjMIRsVmHEoq0sviJatnEHmKcYactx7G6onHbwQnGyXJLpLgj7oez-_Lji4e-zXYfYNESPnnag3pK1vN_-cH7aPIaO7eYVcdHbJtO6jrHIrdXxuvyMkbJ43a1Yrb2cGrqL72koOHTkQB_jz-DE0IKsaTFwfOWuFKiTZdoECLE?purpose=inline)

[medium.com](https://medium.com/%40krishangulati1996/system-design-fundamentals-the-blueprint-of-scalable-systems-716df7a0fd1e?utm_source=chatgpt.com)

كل مرة أحمد يفتح Timeline:

1. نبحث عن الأشخاص الذين يتابعهم.
2. نجلب Posts الخاصة بهم.
3. ندمج النتائج.
4. نرتبها.
5. نرسل النتيجة لأحمد.

يعني الحساب بيتم وقت القراءة.

**المميزات:**

- نشر Post سهل.
- مش محتاج نحدث Timeline لكل المتابعين عند النشر.
- مناسب للأنظمة الصغيرة أو عندما يكون عدد المتابعين محدودًا.

**العيوب:**

- كل قراءة تتطلب عمليات Database إضافية.
- ممكن يكون الاستعلام ثقيلًا.
- المستخدم الذي يتابع آلاف الأشخاص قد يحتاج وقتًا طويلًا للحصول على Timeline.

### **Approach B: Fan-out on Write**

![News feed system design - by Fahim ul Haq](https://images.openai.com/static-rsc-4/Z4gquxpXszcArdi3lZURIFG0NThezQn0rubtHpKbjQ4i6AHbKFgHWwEVgxh8sO2SM-3lUjhe2Y8KczDojhbraJUVC6MfSF4w_pPoF7UGnGcorskArjMlDhlahZ74KjR6vvWvFNue-2wJvxSyj4NYcpRfuE1_ctx4PjjU4UcGcFo?purpose=inline)

[grokkingtechcareer.substack.com](https://grokkingtechcareer.substack.com/p/news-feed-system-design?utm_source=chatgpt.com)

هنا بنعمل العكس.

لما Mohamed ينشر Post:

1. نخزن المنشور في Posts Table.
2. نحدد كل الأشخاص الذين يتابعون Mohamed.
3. نضيف Post إلى Timeline الخاصة بكل واحد منهم.
4. عندما يفتح أحمد الصفحة، نقرأ Timeline جاهزة.

ممكن نستخدم Redis لتخزين الـ Timeline.

مثلاً:



```Plain text
timeline:user:1 
timeline:user:5 
timeline:user:8 
timeline:user:12
```

وعند نشر Mohamed منشورًا جديدًا، نضيفه إلى قوائم المتابعين.

**المميزات:**

- القراءة سريعة جدًا.
- لا نحتاج إلى إجراء Join كبير في كل Request.
- مناسب للأنظمة التي لديها Read Traffic مرتفع.

**العيوب:**

- عملية النشر أصبحت مكلفة.
- لو المستخدم عنده ملايين المتابعين، لازم نحدث عددًا ضخمًا من الـ Timelines.
- نحتاج إلى Background Workers وQueues.
- لازم نتعامل مع فشل بعض عمليات التحديث وإعادة المحاولة.

## **2.4 مشكلة Celebrity Users**

تخيل أن عندنا مستخدمًا مشهورًا يتابعه 20 مليون شخص.

لما ينشر Post، Fan-out on Write التقليدي قد يتطلب تحديث 20 مليون Timeline.

دي عملية ضخمة.

الحل الممكن هو Hybrid Approach:

- المستخدمون العاديون: Fan-out on Write.
- المستخدمون أصحاب المتابعين الضخم: Fan-out on Read.
- عند فتح Timeline ندمج النتائج من المصدرين.

ده مثال على إن مفيش Architecture واحدة مناسبة لكل الأحمال.

### **الإسقاط على DevOps**

تخيل إن عندك Flask API:



```Plain text
User
 |
 v
Nginx
 |
 v
Flask API
 |
 +------> PostgreSQL
 |
 +------> Redis
 |
 +------> Background Worker
                |
                v
              Queue
```

لو استخدمت Fan-out on Write، فأنت محتاج:

- Redis لتخزين Timelines.
- Queue مثل RabbitMQ أو Kafka أو SQS حسب طبيعة النظام.
- Workers لمعالجة المهام.
- Retry Mechanism.
- Dead Letter Queue.
- Monitoring لزمن معالجة الـ Jobs.
- آلية لمعالجة التحديثات التي فشلت.

لاحظ إن قرار Database Architecture أثّر مباشرة على Infrastructure Architecture.

وده من أهم الدروس في الكتاب.

# **3\. Describing Performance**

ده من أهم أجزاء الفصل بالنسبة لشغلك كـ DevOps وSystems Engineer.

لما نقول إن النظام سريع، لازم نفهم إحنا بنقيس إيه بالضبط.

فيه مفهومين لازم نفرق بينهم:

1. Response Time
2. Throughput

وفيه مفهوم ثالث مرتبط بيهم:

3\. Latency

## **3.1 Response Time**

هو الوقت الذي يستغرقه النظام حتى يستجيب لطلب معين.

مثلاً:



```Plain text
Client sends HTTP request
        |
        v
    Nginx receives request
        |
        v
    Flask processes request
        |
        v
    PostgreSQL executes query
        |
        v
    Flask builds response
        |
        v
    Nginx returns response
        |
        v
    Client receives response
```

لو المستخدم أرسل Request عند 10:00:00.000 واستلم Response عند 10:00:00.350:

$$
Response\ Time = 350ms
$$

لكن هنا فيه تفصيلة مهمة.

## **3.2 Latency vs. Service Time vs. Queueing Delay**

مش كل الوقت اللي بيستغرقه Request بيكون وقت تنفيذ فعلي.

خلينا نفترض إن Flask Server عنده عدد محدود من Workers.

لو كل الـ Workers مشغولين، الـ Request الجديد هيضطر ينتظر.

![Why the response time could be high: A Queuing Theory approach](https://images.openai.com/static-rsc-4/XvQaRNwW3RSVrzl-0-NFUvxPjPUg1I2wW1DOfTGul8-Au1Oyvr9tTbuEPGnG95q5U39ySE0VQkm2RzHAtq2Ut96Or1iABC2bBsweDgVS0WmUZaa0WJoM4a2Fw2hOk-X-HCifTOVWVgdeKta3W4aJsSoTdP62hr3BWAF6_zBUzLk?purpose=inline)

[andrewpakhomov.com](https://andrewpakhomov.com/posts/why-the-response-time-could-be-high-queuing-theory-approach/?utm_source=chatgpt.com)

نقسم الزمن بشكل مبسط إلى:

**A. Queueing Delay**

الوقت الذي ينتظره الطلب قبل أن يبدأ تنفيذه.

مثال:

- كل Workers مشغولين.
- Request جديد وصل.
- الطلب انتظر 200ms حتى يتوفر Worker.

**B. Service Time**

الوقت الذي استغرقه النظام في معالجة الطلب فعليًا.

مثلاً:

- Flask processing: 30ms.
- PostgreSQL query: 50ms.
- Response serialization: 10ms.

إجمالي Service Time في المثال المبسط = 90ms.

**C. Network Latency**

الوقت المرتبط بانتقال البيانات بين العميل والسيرفر وبين مكونات النظام.

فيه Network Delays في أكثر من مرحلة، مش مجرد اتصال المستخدم بالسيرفر.

بالتالي:

$$
Response\ Time \approx Queueing + Service + Network
$$

المعادلة تقريبية، لأن بعض العمليات قد تحدث بالتوازي، وقد تتداخل أزمنة الاتصال والتنفيذ.

### **تطبيق عملي على Nginx وGunicorn**

تخيل إن عندك:



```Plain text
Nginx
  |
  v
Gunicorn
  |
  v
Flask
  |
  v
PostgreSQL
```

المستخدم بيشتكي إن التطبيق بطيء.

هل الحل تزود CPU؟

مش بالضرورة.

ممكن تكون المشكلة:

| السبب | التأثير |
| --- | --- |
| Gunicorn Workers قليلة | Queueing Delay |
| PostgreSQL Query بطيئة | Service Time |
| Network مشكلة | Network Latency |
| CPU مشغول | Processing Delay |
| Memory Pressure | Swapping / OOM |
| Connection Pool ممتلئ | Waiting for DB Connection |

**درس Systems Engineering:** لازم تحدد مكان التأخير قبل ما تختار الحل.

## **3.3 Average Response Time**

أبسط طريقة لقياس الأداء هي حساب المتوسط.

تخيل عندنا 5 Requests:

| Request | Response Time |
| --- | --- |
| R1 | 100ms |
| R2 | 120ms |
| R3 | 130ms |
| R4 | 150ms |
| R5 | 1000ms |

المتوسط:

$$
Average = \frac{100+120+130+150+1000}{5}
$$

$$
Average = 300ms
$$

هل معنى كده إن أداء النظام 300ms؟

مش بالضرورة.

لأن 4 طلبات كانت سريعة نسبيًا، لكن طلبًا واحدًا استغرق ثانية كاملة.

المتوسط لا يوضح توزيع الأداء.

## **3.4 Median**

الـ Median هو القيمة الموجودة في منتصف البيانات بعد ترتيبها.

عندنا:



```Plain text
100, 120, 130, 150, 1000
```

إذن:

$$
Median = 130ms
$$

يعني نصف الطلبات تقريبًا أسرع من 130ms والنصف الآخر أبطأ منها أو مساوي لها.

الـ Median أفضل من Average في بعض الحالات، لكنه ما زال لا يوضح لنا أسوأ التجارب.

## **3.5 Percentiles**

هنا بنوصل لمفهوم أساسي جدًا في Production Monitoring.

بدل ما نقول متوسط Response Time، نستخدم Percentiles.

### **P50**

50th Percentile.

نصف الطلبات تقريبًا يستغرق زمنها أقل من أو يساوي هذه القيمة.

وهو الـ Median.

### **P95**

95th Percentile.

95% من الطلبات تستغرق زمنًا أقل من أو يساوي القيمة دي.

والـ 5% المتبقية أبطأ.

### **P99**

99th Percentile.

99% من الطلبات تستغرق زمنًا أقل من أو يساوي القيمة دي.

والـ 1% المتبقية أبطأ.

مثال:
![](Attachments/Screenshot%202026-12-11%20at%206.41.29%20AM.png)


ليه P99 مهمة؟

لأن المستخدم الذي يحصل على أسوأ تجربة ممكن يكون عميلًا مهمًا، أو طلبه يحتوي على بيانات ضخمة، أو يكون النظام في حالة ضغط.

### **Tail Latency**

ده مصطلح مهم.

الـ Tail Latency هي أزمنة الاستجابة الموجودة في الطرف البطيء من توزيع الأداء، مثل P95 وP99.

تخيل إن API عندك تعتمد على 10 Services متتالية:



```Plain text
API Gateway
     |
     v
User Service
     |
     v
Post Service
     |
     v
Follow Service
     |
     v
Timeline Service
     |
     v
Redis
     |
     v
PostgreSQL
```

حتى لو معظم الخدمات سريعة، ممكن طلب واحد يتأخر بسبب خدمة واحدة بطيئة.

ولو النظام بيستدعي خدمات متعددة بالتوازي وينتظرها جميعًا، فإن زمن الطلب الكلي يتأثر بأبطأ خدمة.

مثال توضيحي:

| Service | Response Time |
| --- | --- |
| User Service | 20ms |
| Post Service | 30ms |
| Follow Service | 25ms |
| Timeline Service | 250ms |

لو الـ API تنتظر الأربع خدمات بالتوازي، زمن الانتظار يكون على الأقل زمن أبطأ واحدة، أي 250ms، بالإضافة إلى أي معالجة واتصالات أخرى.

وده سبب مهم للاهتمام بالـ Tail Latency.

## **3.6 Why Average Can Be Misleading**

تخيل عندك 1,000,000 Request:

- 990,000 طلب استغرقوا 100ms.
- 10,000 طلب استغرقوا 5 seconds.

المتوسط:

$$
Average = \frac{990000(100)+10000(5000)}{1000000}
$$

$$
Average = 149ms
$$

المتوسط يبدو جيدًا نسبيًا، لكن 10,000 مستخدم انتظروا 5 ثوانٍ!

وده يوضح ليه Production Monitoring لازم يتابع Distribution مش مجرد Average.

## **3.7 Overloaded Systems and Queueing**

دي نقطة عميقة ومهمة جدًا في تصميم الأنظمة.

تخيل إن عندك Server يستطيع معالجة 100 Requests/sec.

لكن وصل له 150 Requests/sec.

إيه اللي هيحصل؟

- السيرفر يعالج 100 طلب.
- 50 طلبًا يتراكموا في Queue.
- الطلبات الجديدة تزيد.
- وقت الانتظار يرتفع.
- Memory المستخدمة في Queues ممكن ترتفع.
- ممكن يحصل Timeout.
- العملاء يعيدوا إرسال الطلبات.
- الحمل يزيد أكثر.

![Limit Work for Reliable Servers (with examples in Go/gRPC) | by Evan Jones | Bluecore Engineering | Medium](https://images.openai.com/static-rsc-4/-BGaWOfCqMA0VeDoKTU4Hl-DYij0HXzlj4fvddI5EvvNxCRKwFWhhX_c8E3CsoG5h8LQHho0ZLlE-mhD-sRBPw1jJm0VVTM73gtoUC-t3PDVRuSWTBdOfZPS-BsvTPY3ga6rs0m8VI3gsKxG4kQeKVx_3U7Xze6fuCR6AnZ8ZmY?purpose=inline)

[medium.com](https://medium.com/bluecore-engineering/limit-work-for-reliable-servers-with-examples-in-go-grpc-72d2c83fb0f3?utm_source=chatgpt.com)

### **Utilization**

نقدر نعبر عن نسبة استخدام مورد معين:

$$
Utilization = \frac{Demand}{Capacity}
$$

لو:

- Demand = 80 Requests/sec
- Capacity = 100 Requests/sec

إذن:

$$
Utilization = 80\%
$$

لكن لو الطلب وصل إلى 100% من القدرة الاستيعابية، مش معناه إن النظام سيظل مستقرًا عندها.

لأن الطلبات متغيرة، ووقت معالجة كل طلب متغير، وأحيانًا بتحصل Bursts مفاجئة.

**Overloaded systems may not recover automatically.**

تخيل السيناريو ده:

1. Server يتعرض لحمل زائد.
2. Requests تبدأ تتراكم.
3. Response Time يرتفع.
4. Clients تبدأ تعمل Retries.
5. الـ Retries تضيف Requests جديدة.
6. الحمل يزيد.
7. Server يفشل.
8. عند إعادة تشغيله، يستقبل الطلبات المتراكمة مرة أخرى.
9. يفشل مرة أخرى.

ده ممكن يتحول إلى Cascading Failure.

### **إزاي نمنع المشكلة؟**

هنا DevOps وSystems Engineering بيتقابلوا:

| Technique | الوظيفة |
| --- | --- |
| Rate Limiting | تحديد معدل الطلبات |
| Backpressure | منع المكونات من إرسال حمل أكبر من قدرة المستقبِل |
| Bounded Queues | تحديد حجم الـ Queue |
| Load Shedding | رفض بعض الطلبات للحفاظ على الخدمة الأساسية |
| Timeouts | منع الانتظار إلى أجل غير محدود |
| Circuit Breakers | وقف استدعاء خدمة متعطلة مؤقتًا |
| Autoscaling | زيادة الموارد عند ارتفاع الحمل |
| Retry with Backoff | إعادة المحاولة بتدرج بدلًا من الضغط المستمر |
| Bulkheads | عزل الموارد بين أجزاء النظام |

ملحوظة مهمة: Autoscaling مش حل سحري؛ ممكن يكون بطيئًا في الاستجابة، أو لا يستطيع معالجة Bottleneck موجود في Database.

## **3.8 Using Response Time Metrics**

إزاي نستخدم الأرقام دي في إدارة Production System؟

هنا بنحتاج نفهم:

- SLA
- SLO
- SLI

### **SLI — Service Level Indicator**

هو المقياس الفعلي الذي نراقبه.

أمثلة:

- Availability.
- Request Latency.
- Error Rate.
- Successful Request Ratio.

مثال:

Plain text

```
SLI:
Percentage of successful HTTP requests
```

### **SLO — Service Level Objective**

هو الهدف الذي نريد تحقيقه.

Plain text

```
SLO:
99.9% of requests should succeed monthly.
```

أو:

Plain text

```
95% of API requests should complete within 300ms.
```

### **SLA — Service Level Agreement**

هو اتفاق رسمي مع العميل يحدد مستوى الخدمة والتزامات مقدم الخدمة، وقد يتضمن تعويضات أو Service Credits عند عدم تحقيق الالتزامات.

| المصطلح | السؤال |
| --- | --- |
| SLI | إحنا بنقيس إيه؟ |
| SLO | إحنا مستهدفين نوصل لفين؟ |
| SLA | إيه التزامنا التعاقدي تجاه العميل؟ |

### **Error Budget**

مفهوم مرتبط بالـ SLO.

لو SLO بتاعنا 99.9% Availability خلال شهر، يبقى مسموح لنا بقدر محدود من عدم التوافر.

على افتراض شهر 30 يومًا:

$$
Error\ Budget = 30 \times 24 \times 60 \times 0.001
$$

$$
= 43.2 \text{ minutes}
$$

يعني عندنا 43.2 دقيقة تقريبًا كميزانية عدم توافر خلال الشهر.

لو استهلكنا الميزانية بسرعة، ممكن نحتاج نوقف التغييرات عالية المخاطر ونركز على Reliability.

**تطبيق DevOps:**

في Grafana تقدر تعمل Dashboard فيها:

Plain text

```
API Request Rate
API Error Rate
P50 Latency
P95 Latency
P99 Latency
CPU Utilization
Memory Utilization
Database Connection Usage
Queue Depth
```

وممكن تستخدم Prometheus Histogram لقياس Latency.

مثال:



```Python
from prometheus_client import Histogram

REQUEST_DURATION = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration",
    ["method", "endpoint"]
)
```

وتحسب P95 من Histogram في Prometheus باستخدام `histogram_quantile`.

مثال:



```promql
histogram_quantile(
  0.95,
  sum by (le) (
    rate(http_request_duration_seconds_bucket[5m])
  )
)
```

هنا بنحسب P95 خلال نافذة خمس دقائق، مع تجميع البيانات عبر Instances.

لاحظ إننا بنقيس Response Time من خلال Instrumentation، مش بنفترض إن CPU Usage وحده يعبّر عن أداء التطبيق.

# **4\. Reliability and Fault Tolerance**

المحور الثاني.

خلينا نبدأ بسؤال:

لو عندك Application شغالة على AWS EC2، والسيرفر تعطل، هل النظام Reliable؟

لو النظام توقف بالكامل بسبب تعطل Instance واحدة، يبقى عندك مشكلة في Reliability Architecture.

لكن لازم نفهم المصطلحات أولًا.

## **4.1 Reliability**

Reliability معناها قدرة النظام على الاستمرار في أداء الوظيفة المطلوبة بصورة صحيحة، حتى عندما تحدث مشكلات أو أعطال.

فيه ثلاثة جوانب أساسية نفكر فيها:

1. هل النظام يقوم بالوظيفة الصحيحة؟
2. هل يستطيع التعامل مع الأخطاء؟
3. هل يحافظ على البيانات والنتائج الصحيحة؟

مثلاً:

لو تطبيق البنك يعمل، لكن يحوّل مبلغ 100 جنيه مرتين بدل مرة واحدة، فهو متاح لكنه غير موثوق.

إذن:

**Availability لا تساوي Reliability بالكامل.**

## **4.2 Fault, Failure, and Fault Tolerance**

لازم نفرق بين ثلاثة مصطلحات.

### **Fault**

هو السبب أو العيب الذي يمكن أن يؤدي إلى مشكلة.

أمثلة:

- HDD Failure.
- Bug في Application.
- Configuration خاطئة.
- Network Packet Loss.
- Database Connection Exhaustion.

### **Failure**

هو عدم قدرة النظام على تقديم الخدمة المطلوبة بالشكل المتوقع.

مثلاً:

- API ترجع HTTP 500.
- Database لا تستجيب.
- المستخدم لا يستطيع تسجيل الدخول.

### **Fault Tolerance**

هي قدرة النظام على الاستمرار في العمل رغم حدوث Fault في أحد مكوناته.

مثال:

عندك اثنان من Application Servers:

Plain text

```
             Load Balancer
              /        \
             /          \
            v            v
        Server A      Server B
```

لو Server A تعطل، Load Balancer يوجه الطلبات إلى Server B.

ده مثال على Fault Tolerance على مستوى Application Servers.

لكن هل كده النظام بالكامل Fault Tolerant؟

لا.

ممكن يكون عندك:

- Database واحدة.
- Load Balancer واحد.
- Redis واحد.
- Availability Zone واحدة.

وبالتالي ما زالت هناك نقاط فشل محتملة.

## **4.3 Hardware Faults**

أعطال Hardware تشمل:

- Disk Failure.
- Memory Failure.
- CPU Failure.
- Power Failure.
- Network Interface Failure.
- Machine Failure.

في Cloud Environments، أنت مش بتدير كل Hardware بنفسك، لكن ده لا يعني إن الأعطال اختفت.

AWS EC2 Instance ممكن تتوقف أو تصبح غير متاحة.

EBS Volume ممكن تواجه مشكلة.

Network Connectivity ممكن تتأثر.

Availability Zone ممكن تتعرض لعطل.

### **كيف نتعامل معها؟**

- Replication.
- Redundancy.
- Backups.
- Multi-AZ Deployment.
- Health Checks.
- Automatic Failover.
- Disaster Recovery Plans.

لكن لازم نفرق بين Replication وBackup.

Replication بتوفر نسخة أخرى من البيانات، لكنها قد تنقل معها البيانات التي تم حذفها أو تلفها.

Backup يوفر إمكانية استعادة بيانات سابقة وفقًا لسياسة الاحتفاظ.

عشان كده الاتنين مهمين.

## **4.4 Software Faults**

الأعطال البرمجية أكثر تعقيدًا أحيانًا من Hardware Failures.

أمثلة:

**A. Bugs**

خطأ في كود التطبيق يؤدي إلى Crash أو نتائج خاطئة.

**B. Resource Leaks**

التطبيق لا يحرر Memory أو File Descriptors أو Connections.

**C. Dependency Failures**

Application تعتمد على خدمة أخرى، والخدمة دي تتعطل.

**D. Cascading Failures**

مشكلة في Component تنتقل إلى Components أخرى.

مثال:

Plain text

```
PostgreSQL becomes slow
         |
         v
Flask requests wait for DB
         |
         v
Gunicorn workers become occupied
         |
         v
Request queue increases
         |
         v
Nginx starts timing out
         |
         v
Users experience service failure
```

المشكلة بدأت في PostgreSQL، لكن تأثيرها وصل إلى التطبيق كله.

### **كيف نحد من Cascading Failures؟**

- Database Connection Pool Limits.
- Timeouts.
- Circuit Breakers.
- Bulkheads.
- Bounded Queues.
- Graceful Degradation.
- Retry Policies with Exponential Backoff and Jitter.

مثال:

لو Redis غير متاح، هل لازم التطبيق كله يقع؟

مش بالضرورة.

ممكن النظام يرجع إلى PostgreSQL مباشرة لبعض العمليات، إذا كانت طبيعة البيانات تسمح، مع قبول أداء أقل.

ده اسمه Graceful Degradation.

لكن لازم تكون حذرًا: لو Redis هو مصدر البيانات الوحيد لبعض المعلومات، أو الرجوع لـ PostgreSQL سيضاعف الحمل عليها، فالـ Fallback نفسه قد يسبب كارثة.

## **4.5 Human Errors and Reliability**

دي نقطة مهمة جدًا للـ DevOps.

مش كل الأعطال سببها Hardware أو Software Bugs.

الإنسان نفسه ممكن يكون مصدر Fault.

أمثلة:

- حذف Production Database بالخطأ.
- تشغيل Terraform Destroy في Environment غلط.
- تغيير Security Group بشكل يمنع الوصول.
- نشر Configuration غير صحيحة.
- تعديل IAM Policy بطريقة تكسر الخدمات.
- حذف S3 Bucket يحتوي على بيانات مهمة.

خلينا نسقط ده على مشروع AWS Terraform بتاعك.

أنت عندك Infrastructure يتم إدارتها باستخدام Terraform.

تخيل إنك نفذت:



```Bash
terraform destroy
```

وأنت داخل Production Workspace بدلًا من Lab.

ده Human Error.

لكن التصميم الجيد يقلل احتمال تحوله إلى Failure.

### **وسائل تقليل Human Errors**

| الوسيلة | كيف تساعد؟ |
| --- | --- |
| Least Privilege IAM | تقليل صلاحيات المستخدم |
| Terraform Plan Review | مراجعة التغييرات قبل التنفيذ |
| Separate Environments | فصل Dev عن Production |
| Approval Gates | طلب موافقة قبل التغييرات الحساسة |
| Version Control | الاحتفاظ بتاريخ التغييرات |
| State Backups | إمكانية استرجاع Terraform State |
| MFA | حماية الوصول |
| Runbooks | توحيد خطوات التشغيل |
| Automated Tests | اكتشاف أخطاء الإعدادات مبكرًا |

مثال:



```bash
terraform plan -out=tfplan
terraform show tfplan
terraform apply tfplan
```

الفكرة إنك تراجع التغييرات قبل تطبيقها.

لكن `terraform plan` وحده لا يمنع كل الأخطاء؛ لازم كمان يكون عندك حماية على مستوى IAM، والـ Backend، والـ Environment، والـ Review Process.

## **4.6 Redundancy and Single Point of Failure (SPOF)**

SPOF هو مكون واحد إذا تعطل، يؤدي إلى تعطل النظام أو جزء أساسي منه.

مثال:

Plain text

```
          Users
            |
            v
      Single EC2
            |
            v
      Single Database
```

عندك نقطتا فشل واضحتان.

ممكن نحسن التصميم:

![REL10-BP01 Deploy the workload to multiple locations - AWS Well-Architected Framework](https://images.openai.com/static-rsc-4/nIq1LLVzqNcDSXuRJyahgx3jFwqoWl8BDS6Si2ShVXFdQAa9NX1uuM54Uc0NJTkRKDBKmTCB1MAVORJbYfv2_6ru-QcdTaP9F1d9oZSgxwMGDIZlXxE5YDTGZ2wgdDBvT4yMvPF9o6-2lPYbL2xa5PjF2329tGxqVg0oMWrzGLQ?purpose=inline)

[docs.aws.amazon.com](https://docs.aws.amazon.com/wellarchitected/2024-06-27/framework/rel_fault_isolation_multiaz_region_system.html?utm_source=chatgpt.com)

Plain text

```

                 Users
                   |
                   v
             Application LB
              /          \
             v            v
         EC2-A          EC2-B
          AZ-A           AZ-B
              \          /
               \        /
                RDS Multi-AZ

```

لكن خد بالك:

- Multi-AZ Database لا تعني بالضرورة إن عندك Read Scaling.
- Load Balancer نفسه خدمة مُدارة لها بنية توفر عالية، لكنه لا يلغي كل احتمالات الفشل.
- لو عندك Dependency خارجية واحدة، ممكن تظل هي نقطة الفشل.
- الـ DNS والـ Network والـ IAM والـ Deployment Process كلها أجزاء من Reliability.

**المهم:** لا تفكر في Availability لكل Server منفردًا؛ فكر في النظام ككل وفي Dependencies الخاصة به.

## **4.7 Fault Injection**

إزاي نعرف إن النظام فعلًا يتحمل الأعطال؟

مش بمجرد إننا نرسم Architecture فيها سيرفرين.

لازم نختبرها.

Fault Injection معناها إدخال عطل متعمد لمعرفة رد فعل النظام.

أمثلة:

- إيقاف Application Instance.
- فصل الاتصال عن Database في بيئة اختبار.
- زيادة Network Latency.
- قتل Background Worker.
- إيقاف Redis.
- محاكاة Disk Full.
- منع اتصال خدمة خارجية.

الاختبارات دي تدخل ضمن Chaos Engineering عندما تُنفذ بمنهجية وتحت ضوابط مناسبة.

مثال:

Plain text

```
Experiment:
Terminate one application instance.

Expected:
Load balancer removes unhealthy instance.
Remaining instances continue serving requests.

Success criteria:
No sustained service outage.
Error rate remains within SLO.
```

مهم جدًا: تبدأ الاختبارات في Staging أو بيئة معزولة، وتضع حدودًا واضحة للتجربة وRollback Plan قبل تنفيذها في Production.

## **4.8 Humans and Incident Reviews**

عند حدوث Incident، السؤال التقليدي:

مين اللي غلط؟

لكن المنهج الأفضل هو:

- إيه اللي حصل؟
- ليه حصل؟
- إيه الظروف اللي سمحت بحدوثه؟
- ليه Monitoring لم يكتشفه مبكرًا؟
- إيه اللي منعنا من Recovery بسرعة؟
- إزاي نمنع تكراره؟

ده اسمه Blameless Postmortem.

مثال:

Engineer نشر إصدارًا تسبب في توقف التطبيق.

بدل ما نقول إن المهندس أخطأ، نبحث:

- هل كان فيه Automated Tests؟
- هل فيه Staging Environment؟
- هل Deployment كان محتاج Approval؟
- هل كان فيه Canary Deployment؟
- هل Rollback سهل؟
- هل الـ Health Checks اكتشفت المشكلة؟

**الدرس:** Reliability مش مجرد Server Uptime؛ هي نتيجة تفاعل التصميم والكود والتشغيل والعمليات البشرية.

# **5\. Scalability**

المحور الثالث.

الـ Scalability من أكثر المصطلحات التي يتم استخدامها بشكل غير دقيق.

كتير من الناس تقول:

> النظام Scalable لأننا نقدر نزود عدد EC2 Instances.

لكن ده مش تعريف كافٍ.

## **5.1 What Is Scalability?**

Scalability هي قدرة النظام على التعامل مع زيادة الحمل مع الحفاظ على خصائص الأداء المطلوبة، أو مع تدهورها ضمن حدود مقبولة.

يعني لو عدد المستخدمين زاد من 1,000 إلى 100,000:

- هل Response Time هيفضل مقبولًا؟
- هل Error Rate هيفضل منخفضًا؟
- هل النظام هيقدر يعالج الطلبات؟
- هل تكلفة التشغيل هتفضل معقولة؟
- هل الـ Database هتتحمل الحمل؟

لازم نحدد الأول إيه المقصود بـ Load.

## **5.2 Understanding Load**

Load مش مجرد عدد المستخدمين.

ممكن نقيسه بأكثر من طريقة.

| Load Parameter | مثال |
| --- | --- |
| Requests/sec | 5,000 HTTP Requests/sec |
| Concurrent Users | 20,000 مستخدم متصل |
| Read/Write Ratio | 90% Reads و10% Writes |
| Data Volume | 2 TB Data |
| Connections | 3,000 Database Connections |
| Message Throughput | 50,000 Events/sec |
| Data Ingestion | 100 GB/day |

لاحظ الفرق بين Concurrent Users وRequests per Second.

ممكن يكون عندك 10,000 مستخدم متصل، لكن كل مستخدم يرسل طلبًا كل دقيقة.

وممكن يكون عندك 1,000 مستخدم فقط، لكن كل مستخدم يرسل 100 Request/sec.

إذن عدد المستخدمين وحده لا يكفي.

### **مثال عملي**

تخيل تطبيق Customer Portal.

عندك:

- 10,000 Registered Users.
- 1,000 Daily Active Users.
- 300 Concurrent Users.
- 200 Requests/sec في أوقات الذروة.
- 80% Read Operations.
- 20% Write Operations.

دي بداية جيدة لوصف Load Profile.

لكن لازم تعرف كمان:

- هل فيه Bursts؟
- هل الطلبات متساوية في التكلفة؟
- هل بعض الطلبات بتنفذ تقارير ثقيلة؟
- هل حجم البيانات بيزيد بمرور الوقت؟
- هل الحمل موسمي؟

## **5.3 Three Scaling Architectures**

الفصل يعرض ثلاثة أشكال مهمة لتوزيع الموارد.

### **A. Shared-Memory Architecture**

![PPT - Parallel and Distributed Systems PowerPoint Presentation, free download - ID:5803783](https://images.openai.com/static-rsc-4/GqFzbcE4E4oqUP-CvJWebRponl-OQJU1Qhl8uw3d_mKgaeHJ5rU_DFuEuRhFKDG_ckLOg5Dfd-UEwbIXsBAC1dqmmxMfVfiJtvjmDG7xB9I1q7Y3-sk-eh6YRoD5s7vvWDEMu-qvDX_oRo2eBo2iFRmewh-F2Mn_tR8nrBdoPwQ?purpose=inline)

[slideserve.com](https://www.slideserve.com/jasper/parallel-and-distributed-systems-powerpoint-ppt-presentation?utm_source=chatgpt.com)

في التصميم ده، أكثر من Processor أو Core بيشاركوا نفس Memory.

مثال شائع:

- Server واحد.
- CPU متعدد الأنوية.
- RAM مشتركة.
- Processes متعددة.

لو عندك Flask Application على Machine واحدة، والـ Machine فيها 16 CPU Cores و64 GB RAM، فأنت تستفيد من موارد مشتركة على نفس النظام.

**المميزات:**

- مشاركة البيانات والذاكرة أسهل.
- الاتصال بين العمليات المحلية سريع نسبيًا.
- الإدارة أبسط من توزيع البيانات بين Machines.

**العيوب:**

- كل العمليات تعتمد على Machine واحدة.
- الذاكرة المشتركة تصبح موردًا محدودًا.
- التوسع له سقف Hardware.
- تعطل Machine قد يؤثر على كل العمليات.

ده مرتبط بـ Vertical Scaling.

### **B. Shared-Disk Architecture**

![Shared data architecture and shared nothing architecture are two approaches to database systems… | by Adel Alsagoff | Medium](https://images.openai.com/static-rsc-4/-kUxRIAQVluc-7nx-4QLe79i7EOdBP-MNhsFDgD8Co7InxsC_J_ZrR9INnSVJ8RB2Y8oX9VsFLrzT6PQLed3Soq9RfPzu-CyN8MXEFMDu83JWM5thFQ6QOToA8dvLH6_WOLSkVfmdzY9FE4dHxx3dvtJqfskJSDjjpEECFJFkhY?purpose=inline)

[medium.com](https://medium.com/%40adelalsagoff/shared-data-architecture-and-shared-nothing-architecture-are-two-approaches-to-database-systems-6938e837640f?utm_source=chatgpt.com)

في التصميم ده:

- عندك أكثر من Compute Node.
- كل Node عندها CPU وMemory خاصة بها.
- لكن Nodes تشارك نفس Storage.

مثال تصوري:

Plain text

```
       Compute Node A
              |
              |
       Shared Storage
              |
              |
       Compute Node B
```

الفكرة إنك تزود Compute Nodes مع الاحتفاظ بمخزن بيانات مشترك.

**المميزات:**

- يمكن زيادة عدد Compute Nodes.
- البيانات تكون مشتركة بين الـ Nodes.
- فصل نسبي بين Compute وStorage.

**العيوب:**

- Shared Storage ممكن يصبح Bottleneck.
- يحتاج تنسيقًا مناسبًا للـ Concurrent Access.
- إدارة Locking وConsistency قد تكون معقدة.
- الاعتماد على Storage مشترك يظل نقطة تحتاج إلى تصميم واعتمادية.

### **C. Shared-Nothing Architecture**

![Shared data architecture and shared nothing architecture are two approaches to database systems… | by Adel Alsagoff | Medium](https://images.openai.com/static-rsc-4/FcLhaEU3Gx9GapGTNYtvRlrZz2szDGeNlofq_1CdKVhNj3e3Dd3M6x7no1RtN3dGYlOnPnNng-d13FpdYUem7mHqRyPD1t-QVdU9YUxH_ZC0k7z278NlmN9SFW87pq9iV2-4aLgnmbgj5Ns_kwhawGQlIOcUiBeKxFmykT-cfa0?purpose=inline)

[medium.com](https://medium.com/%40adelalsagoff/shared-data-architecture-and-shared-nothing-architecture-are-two-approaches-to-database-systems-6938e837640f?utm_source=chatgpt.com)

ده تصميم مهم جدًا في Distributed Systems.

كل Node عندها:

- CPU خاص بها.
- Memory خاصة بها.
- Storage خاص بها.

والـ Nodes تتواصل من خلال Network.

Plain text

```
       Node A             Node B             Node C
    +----------+       +----------+       +----------+
    | CPU      |       | CPU      |       | CPU      |
    | Memory   |       | Memory   |       | Memory   |
    | Disk     |       | Disk     |       | Disk     |
    +----------+       +----------+       +----------+
          \                 |                 /
           \                |                /
                    Network
```

أمثلة على التصميمات الموزعة التي تستخدم مبادئ Shared-Nothing:

- Sharded Databases.
- Distributed Data Processing Systems.
- بعض Distributed Storage Systems.

**المميزات:**

- يمكن إضافة Nodes جديدة.
- كل Node تملك مواردها.
- يمكن توزيع الحمل والبيانات.
- يقل الاعتماد على مورد مركزي مشترك.

**العيوب:**

- Network Communication يصبح جزءًا أساسيًا من النظام.
- نحتاج إلى توزيع البيانات.
- نحتاج إلى التعامل مع Node Failures.
- نواجه مشاكل Consistency وReplication وCoordination.
- بعض العمليات أصبحت أكثر تعقيدًا.

### **مقارنة الأنواع الثلاثة**

| Architecture | CPU | Memory | Storage |
| --- | --- | --- | --- |
| Shared Memory | متعدد/مشترك داخل النظام | مشتركة | محلي غالبًا |
| Shared Disk | لكل Node | لكل Node | مشترك |
| Shared Nothing | لكل Node | لكل Node | لكل Node |

**ربط مهم:** Shared-Nothing لا يعني أن النظام لا يستخدم أي خدمات مشتركة على الإطلاق؛ المقصود أن عقد المعالجة لا تعتمد على Memory أو Disk مشترك بين بعضها بالطريقة السابقة.

## **5.4 Vertical Scaling vs Horizontal Scaling**

دي من أهم القرارات في Infrastructure Design.

### **Vertical Scaling — Scale Up**

تزود موارد نفس الـ Machine.

مثال:

Plain text

```
Before:
4 vCPU
8 GB RAM

After:
16 vCPU
64 GB RAM
```

**المميزات:**

- سهل نسبيًا.
- لا يحتاج دائمًا إلى Distributed Architecture.
- مناسب للأنظمة التي يصعب توزيعها.

**العيوب:**

- له حدود Hardware أو Cloud Instance Sizes.
- قد تكون التكلفة مرتفعة.
- Machine واحدة قد تظل Single Point of Failure.

### **Horizontal Scaling — Scale Out**

تزود عدد الـ Machines أو Instances.

Plain text

```
Before:
1 EC2 Instance

After:
4 EC2 Instances
       |
       v
  Load Balancer
```

**المميزات:**

- زيادة Capacity بإضافة Nodes.
- إمكانية توزيع الحمل.
- يدعم High Availability عند تصميمه بشكل صحيح.

**العيوب:**

- يحتاج Load Balancing.
- يحتاج إدارة State.
- يحتاج Session Management مناسب.
- قد يتطلب Distributed Caching.
- قد يتطلب Service Discovery.
- يزيد تعقيد Monitoring وNetworking.

### **مثال على Flask Application**

التصميم الأول:

Plain text

```
Nginx
  |
  v
Flask on EC2
  |
  v
PostgreSQL
```

التصميم الثاني:

Plain text

```
             Load Balancer
              /        \
             v          v
         Flask A      Flask B
              \        /
               \      /
                PostgreSQL
```

هل التصميم الثاني أفضل دائمًا؟

لا.

لو عندك Application صغيرة وTraffic منخفض، قد يكون التصميم الأول كافيًا.

ولو عندك Application تعتمد على Local Session Storage، فالتوسع الأفقي يحتاج إلى معالجة هذا الأمر.

ممكن تستخدم:

- Redis لتخزين Sessions.
- JWT في حالات مناسبة.
- Shared Object Storage للملفات.
- Externalized Configuration.

لكن كل اختيار له Trade-offs.

## **5.5 Principles for Scalability**

الفصل لا يكتفي بتعريف Scaling؛ بل يركز على التفكير في الحمل نفسه وكيفية التعامل معه.

فيه مبادئ عملية مهمة:

### **1\. Break Work into Independent Tasks**

بدل ما تنفذ كل شيء داخل HTTP Request، انقل المهام الثقيلة إلى Background Processing.

مثال:

المستخدم يرفع ملفًا كبيرًا.

بدل:

Plain text

```
HTTP Request
    |
    v
Upload File
    |
    v
Process File
    |
    v
Generate Report
    |
    v
Return Response
```

ممكن تعمل:

Plain text

```
HTTP Request
    |
    v
Upload File
    |
    v
Store File
    |
    v
Publish Job to Queue
    |
    v
Return 202 Accepted
```

وبعدها:

Plain text

```
Queue
  |
  v
Worker
  |
  v
Process File
  |
  v
Generate Report
```

النتيجة:

- API أسرع.
- يمكن زيادة عدد Workers بصورة مستقلة.
- يمكن إعادة المحاولة.
- يمكن التحكم في حجم الحمل.

### **2\. Avoid Central Bottlenecks**

لو كل Application Servers تعتمد على Redis Instance واحدة صغيرة، ممكن Redis يصبح Bottleneck.

ولو كل Requests تذهب إلى Database واحدة لا تتحمل الحمل، التوسع في Application Servers مش هيحل المشكلة.

لازم تحدد Bottleneck الحقيقي.

### **3\. Understand Read and Write Patterns**

لو النظام عنده Reads أكثر بكثير من Writes، ممكن تستخدم Caching أو Read Replicas حسب طبيعة الاتساق المطلوبة.

لو Writes هي الغالبة، قد تحتاج إلى تحسين Write Path أو تقسيم البيانات.

### **4\. Re-evaluate Architecture as Load Grows**

التصميم الذي ينجح مع 100 Request/sec قد لا ينجح مع 10,000 Request/sec.

ممكن تحتاج إلى إعادة التفكير في:

- Database Schema.
- Indexes.
- Caching.
- Queueing.
- Partitioning.
- Replication.
- Data Distribution.

### **5\. Measure Before Scaling**

ما تزودش Servers لمجرد إن المستخدمين اشتكوا من البطء.

اعمل Profiling وMonitoring وحدد:

- CPU-bound؟
- Memory-bound؟
- I/O-bound؟
- Network-bound؟
- Database-bound؟
- Queue-bound؟

دي طريقة التفكير الهندسية الصحيحة.

# **6\. Maintainability**

المحور الرابع، وفي رأيي من أكثر المحاور أهمية في مسارك المهني.

لأن كثيرًا من الناس تستطيع بناء Infrastructure، لكن عددًا أقل يستطيع بناء Infrastructure سهلة التشغيل والتغيير على مدار سنوات.

الكتاب يقسم Maintainability إلى ثلاثة مبادئ:

1. Operability.
2. Simplicity.
3. Evolvability.

## **6.1 Operability — Making Life Easy for Operations**

Operability معناها إن النظام مصمم بحيث يستطيع فريق التشغيل الحفاظ عليه في حالة جيدة.

مش مجرد إن النظام اشتغل أول يوم.

تخيل إنك استلمت Infrastructure فيها:

- 20 EC2 Instances.
- 5 Databases.
- 10 Microservices.
- 3 Queues.
- 2 Redis Clusters.

لكن مفيش:

- Documentation.
- Monitoring.
- Centralized Logging.
- Deployment Automation.
- Backup Policy.
- Runbooks.
- Alerts واضحة.

هل النظام قابل للتشغيل بشكل جيد؟

لا.

### **صفات النظام الجيد من ناحية Operability**

**A. Visibility**

لازم نعرف حالة النظام.

باستخدام:

- Metrics.
- Logs.
- Traces.
- Dashboards.
- Alerts.

**B. Automation**

العمليات المتكررة لازم تكون مؤتمتة قدر الإمكان.

مثلاً:

- Infrastructure Provisioning.
- Application Deployment.
- Backup.
- Certificate Renewal.
- Log Rotation.
- Health Checks.

**C. Documentation**

المهندس الجديد لازم يقدر يفهم:

- Architecture.
- Dependencies.
- Deployment Process.
- Recovery Process.
- Configuration.
- Operational Procedures.

**D. Predictable Behavior**

لازم النظام يتصرف بطريقة متوقعة.

مثلاً لو Database غير متاحة، التطبيق لا ينتظر إلى أجل غير محدود؛ بل يطبق Timeout واضحًا ويرجع Error مناسبًا.

### **تطبيق عملي على مشروعك**

في Customer Portal:

| الحاجة | الأداة أو الحل |
| --- | --- |
| Metrics | Prometheus |
| Dashboards | Grafana |
| Application Logs | Structured Logging |
| Container Health | Docker Healthcheck |
| Deployment | GitHub Actions |
| Infrastructure | Terraform |
| Database Backup | PostgreSQL Backup Strategy |
| Operational Guide | Runbooks |
| Architecture Documentation | ARCHITECTURE.md |
| Incident Tracking | Postmortems |

لاحظ إن كل أداة هنا لها هدف تشغيلي واضح.

مش مجرد Tools Collection.

## **6.2 Simplicity — Managing Complexity**

الـ Simplicity مش معناها إنك تستخدم أقل عدد من البرامج بأي ثمن.

المقصود إن التصميم يكون مفهومًا، ومتسقًا، ويخفي التفاصيل غير الضرورية.

تخيل عندك تطبيق بسيط.

ممكن تشغله على:


```nginx
Nginx
  |
  v
Flask
  |
  v
PostgreSQL
```

لكن قررت تستخدم:

- Kubernetes.
- Istio.
- Kafka.
- Elasticsearch.
- Cassandra.
- Multiple Microservices.
- Service Mesh.
- Multiple API Gateways.

هل ده تصميم أفضل؟

مش بالضرورة.

ممكن تكون زودت Operational Complexity بدون فائدة حقيقية.

### **Essential Complexity vs Accidental Complexity**

مفهومان مهمان لفهم التعقيد.

**Essential Complexity**

التعقيد الناتج عن طبيعة المشكلة نفسها.

مثال:

لو بتصمم نظامًا مصرفيًا موزعًا، لازم تتعامل مع:

- Transactions.
- Consistency.
- Concurrency.
- Security.
- Auditing.

دي تعقيدات مرتبطة بالمشكلة.

**Accidental Complexity**

تعقيد إضافي سببه الأدوات أو طريقة التنفيذ أو اختيارات التصميم، وليس طبيعة المشكلة نفسها.

مثلاً:

- Configuration مكررة في 10 ملفات.
- Deployment يدوي ومعقد.
- Microservices غير ضرورية.
- عشرات Scripts لا يوجد توثيق لها.
- أدوات متعددة تؤدي نفس الوظيفة.

لكن فيه ملاحظة: الحد الفاصل بين النوعين ليس ثابتًا دائمًا؛ أحيانًا أداة كانت تسبب تعقيدًا إضافيًا تصبح ضرورية عندما يتغير حجم النظام.

### **Abstraction**

من أهم وسائل إدارة التعقيد.

Abstraction معناها إخفاء تفاصيل التنفيذ خلف واجهة واضحة.

مثلاً:

أنت كـ DevOps Engineer تستخدم Terraform:



```hcl
resource "aws_instance" "web" {
  ami           = var.ami_id
  instance_type = var.instance_type
}
```

أنت لا تحتاج في كل مرة إلى كتابة كل تفاصيل AWS API لإنشاء EC2.

Terraform يوفر Abstraction فوق الـ Cloud Provider APIs.

لكن Abstraction السيئة ممكن تخفي تفاصيل مهمة وتخلي Troubleshooting أصعب.

إذن الهدف ليس إخفاء كل شيء، بل إخفاء التفاصيل التي لا يحتاج المستهلك إلى التعامل معها مباشرة.

## **6.3 Evolvability — Making Change Easy**

Evolvability معناها قدرة النظام على التكيف مع التغييرات المستقبلية.

الأنظمة لا تظل ثابتة.

بعد سنة قد تحتاج إلى:

- إضافة Features.
- تغيير Database.
- إضافة API.
- الانتقال من Single Server إلى Distributed Architecture.
- تغيير Cloud Provider.
- دعم عدد أكبر من المستخدمين.
- تحديث Application Runtime.
- تغيير Authentication Mechanism.

التصميم الجيد يجعل التغييرات ممكنة بتكلفة ومخاطر معقولة.

### **مثال: Database Migration**

تخيل إنك تستخدم PostgreSQL.

في المستقبل قررت تضيف عمودًا جديدًا:



```SQL
ALTER TABLE users
ADD COLUMN phone_number VARCHAR(20);
```

لو التطبيق القديم لا يتوقع وجود هذا العمود، ممكن يحدث تعارض حسب طريقة استخدامه.

التصميم الأكثر مرونة قد يعتمد على:

**Expand and Contract Pattern**

1. Expand: إضافة التغيير الجديد بشكل متوافق مع القديم.
2. Deploy: نشر Application تدعم القديم والجديد.
3. Migrate: نقل أو تحديث البيانات.
4. Switch: التحويل إلى الشكل الجديد.
5. Contract: حذف الأجزاء القديمة بعد التأكد من عدم استخدامها.

ده مثال على Evolvability.

### **تطبيق DevOps: CI/CD**

Pipeline جيدة تساعد على التطوير الآمن:

Plain text

```
Developer
    |
    v
Git Push
    |
    v
Automated Tests
    |
    v
Build Docker Image
    |
    v
Security / Quality Checks
    |
    v
Deploy to Staging
    |
    v
Smoke Tests
    |
    v
Production Deployment
```

لكن الـ Pipeline نفسها لازم تكون قابلة للتطوير.

يعني:

- Reusable Workflows.
- Versioned Configuration.
- Environment Separation.
- Automated Rollback.
- Deployment Approvals.
- Consistent Build Artifacts.

### **الفرق بين Operability وSimplicity وEvolvability**

| المبدأ | السؤال |
| --- | --- |
| Operability | هل نستطيع تشغيل النظام والمحافظة عليه؟ |
| Simplicity | هل نستطيع فهم النظام دون تعقيد غير ضروري؟ |
| Evolvability | هل نستطيع تغييره وتطويره بأمان؟ |

# **7\. تطبيق الفصل كاملًا على Customer Portal**

دلوقتي نربط كل اللي فات بمشروعك العملي.

افترض إننا بنبني Customer Portal باستخدام:

- Flask.
- Nginx.
- PostgreSQL.
- Redis.
- Docker.
- Prometheus.
- Grafana.
- GitHub Actions.

![Деплой в Docker Swarm / Хабр](https://images.openai.com/static-rsc-4/hHeWXF7pDsseUDsZfxITEJRbpO7cYXEG2hGjEUILtJh-HN6GPx1AdmVYfsBfrcgh6lZMH1o-vNQ0PAOIDmW1rJxqnaX09Yb76bhgdnsj7pgcXM89sK1g2p2DnLxLSHdvc4uhHePeIcAJZveWDN579Wq-a7j6UNBqMRAO-BNDe-U?purpose=inline)

[habr.com](https://habr.com/ru/articles/836850/?utm_source=chatgpt.com)

التصميم المبدئي:

Plain text

```
                Users
                  |
                  v
                Nginx
                  |
                  v
              Flask API
              /       \
             v         v
        PostgreSQL    Redis
             |
             v
         Persistent
          Storage
```

خلينا نحدد متطلبات النظام.

## **7.1 Performance Requirements**

| Requirement | Target |
| --- | --- |
| API P95 | أقل من 300ms |
| API P99 | أقل من 800ms |
| Throughput | 200 Requests/sec |
| Database Query P95 | أقل من 100ms |
| Error Rate | أقل من 0.1% |

دي أهداف افتراضية للتدريب وليست أرقامًا مقاسة من مشروعك.

**ماذا ستفعل كـ DevOps؟**

- إعداد Prometheus Instrumentation.
- إنشاء Grafana Dashboard.
- تشغيل Load Testing باستخدام k6.
- مراقبة Database Connections.
- تحليل Slow Queries.
- تحديد Gunicorn Worker Capacity.
- مراقبة Redis Latency.

## **7.2 Reliability Requirements**

| Requirement | Design Decision |
| --- | --- |
| Application Availability | Multiple Instances |
| Database Recovery | Backup + Restore Testing |
| Instance Failure | Health Checks + Replacement |
| Deployment Failure | Rollback |
| Redis Failure | Defined Fallback Strategy |
| Configuration Error | Validation + Review |

هنا أنت لا تختار الأدوات فقط، بل تصمم طريقة تعامل النظام مع الأعطال.

## **7.3 Scalability Requirements**

لو الحمل زاد:

- تزود Flask Instances.
- تستخدم Load Balancer.
- تستخدم Redis Cache.
- تفصل Background Tasks.
- تراجع PostgreSQL Indexes.
- تراجع Connection Pooling.
- تفكر في Read Replicas إذا كان نمط القراءة يسمح.

لكن كل قرار لازم يكون مبنيًا على قياسات.

## **7.4 Maintainability Requirements**

لازم المشروع يكون فيه:

Plain text

```
customer-portal/
│
├── app/
│
├── nginx/
│
├── docker/
│
├── monitoring/
│   ├── prometheus/
│   └── grafana/
│
├── tests/
│
├── infrastructure/
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── ROADMAP.md
│   ├── ADRs/
│   ├── RUNBOOKS/
│   └── INCIDENTS/
│
├── docker-compose.yml
└── .github/
    └── workflows/
```

الهدف إن أي Engineer يقدر يفهم المشروع ويشغله ويختبره ويطوره.

# **8\. من منظور Systems Engineer: إزاي تفكر قبل تصميم أي System؟**

دي أهم خلاصة عملية للفصل.

لما تستلم مشروع جديد، متبدأش بكتابة Terraform أو Dockerfile.

ابدأ بالأسئلة دي:

**Systems Engineering Requirements Checklist**

**1\. Functionality**

- إيه الوظائف المطلوبة؟
- مين المستخدمون؟
- إيه العمليات الأساسية؟

**2\. Performance**

- كام Request/sec؟
- إيه P95 وP99 المستهدفين؟
- هل النظام CPU-bound أم I/O-bound؟
- ما أقصى Response Time مقبول؟

**3\. Reliability**

- إيه الأعطال المحتملة؟
- هل عندنا SPOF؟
- هل عندنا Backup وRecovery؟
- إيه سلوك النظام عند فشل Dependencies؟

**4\. Scalability**

- إزاي الحمل هينمو؟
- إيه الـ Bottlenecks المتوقعة؟
- هل نحتاج Scale Up أم Scale Out؟
- هل نحتاج Distributed Architecture؟

**5\. Maintainability**

- هل النظام سهل التشغيل؟
- هل عندنا Observability؟
- هل الـ Deployment مؤتمت؟
- هل التغييرات المستقبلية سهلة؟

## **8.1 مثال: اتخاذ قرار Architecture**

تخيل عميل طلب منك بناء نظام يستوعب 100,000 مستخدم.

مهندس مبتدئ ممكن يقول:

> هنستخدم Kubernetes و20 EC2 Instances.

لكن Systems Engineer يسأل:

1. هل 100,000 مستخدم Registered أم Concurrent؟
2. كام Request/sec؟
3. إيه نسبة Reads إلى Writes؟
4. إيه نوع العمليات؟
5. إيه Performance Target؟
6. هل فيه Peak Traffic؟
7. إيه Availability Target؟
8. ما حجم البيانات؟
9. هل النظام يحتاج Strong Consistency؟
10. ما ميزانية التشغيل؟

بعد الإجابات، تبدأ تعمل Architecture.

ممكن تكتشف إن النظام لا يحتاج Kubernetes أصلًا، وإن ECS Fargate أو حتى مجموعة EC2 بسيطة تحقق المطلوب.

**دي النقلة من Tool-oriented Engineer إلى Systems-oriented Engineer.**

# **9\. أهم المصطلحات التي يجب أن تتقنها**

| Concept | المعنى |
| --- | --- |
| Functional Requirements | ما الذي يفعله النظام؟ |
| Nonfunctional Requirements | ما مستوى جودة أداء النظام؟ |
| Response Time | الوقت الكلي للاستجابة |
| Service Time | وقت تنفيذ المعالجة |
| Queueing Delay | وقت انتظار الطلب |
| Network Latency | تأخير انتقال البيانات |
| Throughput | معدل معالجة العمليات |
| Percentile | موقع زمني ضمن توزيع الاستجابة |
| Tail Latency | أزمنة الاستجابة في الطرف البطيء |
| SLI | مقياس مستوى الخدمة |
| SLO | هدف مستوى الخدمة |
| SLA | اتفاق مستوى الخدمة |
| Error Budget | هامش عدم تحقيق SLO |
| Reliability | استمرار أداء الوظيفة بصورة صحيحة |
| Fault | سبب محتمل للعطل |
| Failure | فشل الخدمة في أداء المطلوب |
| Fault Tolerance | تحمل الأعطال |
| SPOF | نقطة فشل واحدة |
| Cascading Failure | انتقال الفشل بين المكونات |
| Fault Injection | إدخال أعطال لاختبار النظام |
| Backpressure | التحكم في تدفق الحمل |
| Fan-out | توزيع حدث أو عملية على عدة مستهلكين |
| Materialization | تجهيز وتخزين نتائج مسبقًا |
| Vertical Scaling | زيادة موارد Machine |
| Horizontal Scaling | زيادة عدد Machines |
| Shared-Nothing | كل Node تملك مواردها |
| Operability | سهولة التشغيل |
| Simplicity | تقليل التعقيد غير الضروري |
| Evolvability | سهولة التغيير والتطوير |

# **10\. اختبر فهمك للفصل**

عايزك تفكر كـ Systems Engineer، مش تحفظ التعريفات.

**Chapter 2 Knowledge Check**

0/6 answered

**1****.** **عندك API متوسط Response Time فيها 100ms، لكن P99 يساوي 4 ثوانٍ. ما الاستنتاج الأدق؟**

كل النظام بطيء

هناك نسبة صغيرة من الطلبات تعاني من Tail Latency مرتفعة

الـ CPU بالتأكيد ضعيف

**2****.** **Flask Workers كلها مشغولة، والطلبات الجديدة تنتظر قبل التنفيذ. ما نوع التأخير الأساسي؟**

Queueing Delay

Database Replication Lag

Disk Throughput

**3****.** **عند زيادة Application Instances من 2 إلى 10، أصبحت PostgreSQL غير قادرة على استقبال الاتصالات. ما المشكلة؟**

مشكلة في Nginx فقط

Database Connection Bottleneck

مشكلة في DNS بالضرورة

**4****.** **عند تعطل EC2 Instance، يستمر النظام من خلال Instance أخرى. أي مفهوم يصف ذلك؟**

Evolvability

Fault Tolerance

Materialization

**5****.** **لديك نظام يعمل جيدًا، لكن أي تغيير صغير يتطلب تعديلات كثيرة في ملفات وأجزاء غير مرتبطة. أي خاصية ضعيفة؟**

Maintainability / Evolvability

Throughput

Availability

**6****.** **عند نشر Post، تقوم بتحديث Timelines الخاصة بمتابعي الكاتب مسبقًا. ما هذا الأسلوب؟**

Fan-out on Read

Fan-out on Write

Vertical Scaling

Check my answers

# **11\. إيه اللي لازم تخرج به من الفصل؟**

عايزك تركز على خمس أفكار، لأنها هتتكرر معاك في بقية الكتاب:

1. **Performance:** لا تستخدم Average وحده للحكم على أداء النظام. افهم Percentiles وThroughput وQueueing.
2. **Reliability:** لا تصمم نظامًا يفترض أن كل شيء سيعمل دائمًا. صمم للتعامل مع الأعطال.
3. **Scalability:** لا تبدأ بإضافة Servers قبل فهم طبيعة Load والـ Bottlenecks.
4. **Maintainability:** النظام الذي يصعب تشغيله وفهمه وتغييره هو نظام مكلف حتى لو كان يعمل.
5. **Trade-offs:** كل قرار Architecture له تكلفة ومميزات وعيوب؛ لا توجد أداة أو بنية مثالية لكل الحالات.

## **12\. المصادر المساعدة للفصل**

- [O'Reilly – Chapter 2 official book page](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/ch02.html?utm_source=chatgpt.com): فهرس الفصل والموضوعات الأصلية.
- [DDIA Second Edition Chapter 2 Recap](https://htunkhainglynn.github.io/blog/ddia-second-edition-chapter-2/?utm_source=chatgpt.com): ملاحظات تفسيرية للفصل.
- [DDIA 2nd Edition Study Guides](https://sofien6.github.io/Designing-Data-Intensive-Applications-2nd-edition/?utm_source=chatgpt.com): ملخصات وFlashcards واختبارات لكل فصل.
- [DDIA Chapter 2 Visual Study Lab](https://ddia-study-lab.vercel.app/ch2-nonfunctional/?utm_source=chatgpt.com): رسومات توضيحية للمفاهيم.

**توصيتي لطريقة مذاكرتك:** لا تنتقل للفصل الثالث قبل أن تطبق مفاهيم الفصل الثاني على Customer Portal. أريدك تحديدًا أن تكتب ملفًا اسمه `NFR.md` يحتوي على Performance وReliability وScalability وMaintainability Requirements، مع تحديد ما ستقيسه فعليًا باستخدام Prometheus وGrafana.

الفصل الثالث سيبدأ بعد ذلك في Data Models and Query Languages، وساعتها هتفهم لماذا اختيار PostgreSQL أو Redis أو غيرهما ليس مجرد اختيار أداة، وإنما قرار معماري له تأثير على كل المتطلبات التي درسناها هنا.