فيه نقطة مهمة الأول: "System Design" بالشكل اللي بتشوفه في الإنترفيوهات (صمم تويتر مثلاً) مفيش جامعة بتدرّسه كمادة بالاسم ده. الجامعات بتغطيه من خلال مواد Systems و Distributed Systems. دي أفضل السلاسل المتاحة مجاناً، مرتبة بالتدريج:

### 1) الأساس: تصميم الأنظمة الكبيرة

- **MIT 6.033 – Computer System Engineering**: أقرب كورس جامعي لمفهوم System Design. بيغطي Modularity و Networking و Fault Tolerance و Security. المحاضرات والملاحظات على MIT OpenCourseWare.
- **Harvard CS75 – Scalability (David Malan)**: 
  محاضرة مشهورة على يوتيوب عن Load Balancing و Caching و Replication و Sharding. مبسطة ومناسبة للبداية.
[# CS164 Lecture 9 Scalability](https://www.youtube.com/watch?v=gmKPkRCLNek&list=PLdVO0gnXFfyQhNCXCEyd4uN_PX4IgPOXm&index=11)

[# CS75 (Summer 2012) Lecture 9 Scalability Harvard Web Development David Malan](https://www.youtube.com/watch?v=-W9F__D3oY4)

[# System Design - David Malan](https://www.youtube.com/playlist?list=PLdVO0gnXFfyQhNCXCEyd4uN_PX4IgPOXm)

### 2) الأنظمة الموزعة (قلب الموضوع)

- **University of Cambridge – Distributed Systems (Martin Kleppmann)**:
   8 محاضرات على يوتيوب، وده مؤلف كتاب _Designing Data-Intensive Applications_. بيشرح Consensus و Replication و Time/Clocks بشكل ممتاز.
- **MIT 6.824 / 6.5840 – Distributed Systems (Robert Morris)**:
   أشهر كورس في الموضوع، محاضرات على يوتيوب مع Labs (MapReduce, Raft, Sharded KV). أصعب شوية بس بيبني فهم عميق.
- **CMU 15-440 – Distributed Systems**: بديل قوي لو عايز زاوية تانية.

### 3) قواعد البيانات (جزء أساسي في أي تصميم)

- **CMU 15-445 – Database Systems (Andy Pavlo)**:
   على قناة CMU Database Group في يوتيوب، شرح عملي وممتع للـ Storage و Indexing و Transactions.

### 4) لو مهتم بالـ ML Systems

- **Stanford CS 329S – Machine Learning Systems Design (Chip Huyen)**:
   مواد الكورس متاحة أونلاين.

### ترتيب مقترح

1. Harvard Scalability (ساعة تقريباً) للمفاهيم الأساسية
2. MIT 6.033
3. Cambridge Distributed Systems
4. CMU 15-445 بالتوازي
5. MIT 6.824 لما تبقى جاهز للعمق

### كتاب يكمّل المحاضرات

**Designing Data-Intensive Applications** لـ Martin Kleppmann. هو المرجع العملي اللي بيربط كل اللي فوق.

ملحوظة: روابط وتوفر الفيديوهات بتتغير من سنة للتانية، فالأضمن تدوّر على اسم الكورس ورقمه على يوتيوب أو موقع الجامعة.


---
---

>[!question]
>اخبرنى بالتفاصيل و الامثلة كيف لمهندس mid level devops ان يستفيد من ذلك؟  
وقسملى المستويات

## إزاده بيستفيد المهندس الـ Mid-level DevOps من كورسات System Design

### ليه الموضوع مهم ليك بالذات؟

الـ DevOps الـ Junior بيعرف **يشغّل** الأدوات (Terraform, K8s, Jenkins). الـ Senior بيعرف **ليه** النظام بيفشل وإزاي يصمّمه عشان ما يفشلش. الفرق بينهم هو فهم الأنظمة الموزعة، وده اللي الكورسات دي بتبنيه.

---

### المستوى 1: الأساسيات (من 2 لـ 3 أسابيع)

**المحتوى:** Harvard CS75 Scalability + أول ربع من MIT 6.033

|المفهوم|بتستخدمه في شغلك إزاي|
|---|---|
|Load Balancing|فرق بين L4 و L7، وليه Round Robin بيوقع سيرفر تقيل. بتختار بين NLB و ALB وبتظبط HAProxy/Nginx|
|Caching|Redis/CDN، ومتى تعمل Cache ومتى لأ|
|Vertical vs Horizontal Scaling|قرارات الـ Auto Scaling Groups و HPA|
|Stateless vs Stateful|ليه الـ Deployment غير الـ StatefulSet|

**مثال عملي: Cache Stampede.** بعد Deploy الـ Redis بيتفرغ، فآلاف الـ Requests بتضرب الـ Database مرة واحدة والـ DB بتقع. اللي فاهم الموضوع بيحل بـ Cache Warming، و TTL عشوائي (Jitter)، و Request Coalescing.

**تطبيق:** ارسم معمارية للنظام اللي شغال عليه دلوقتي وحدد فين الـ Single Points of Failure.

---

### المستوى 2: قواعد البيانات (من 3 لـ 4 أسابيع)

**المحتوى:** CMU 15-445 (ركّز على Storage, Indexing, Transactions, Recovery, ومتفتّشش في Query Optimizer بعمق)

**أمثلة من شغلك:**

- **Replication Lag:** 
  المستخدم بيكتب بيانات وبعدها يقرأ من Read Replica فمبيلاقيش اللي كتبه. فاهم الـ WAL والـ Async Replication يعرف يفسّر ويحل.
- **Connection Exhaustion:**
   كل Pod بيفتح 20 اتصال بالـ Postgres، وبعد Scale لـ 100 Pod الـ DB بتقع. الحل PgBouncer أو RDS Proxy، ومعرفة ليه الاتصال في Postgres تقيل.
- **Backups:**
   الفرق بين Snapshot و PITR، وليه الـ Backup اللي ما اتعملوش Restore Test ليه مش Backup.
- **Migrations بدون Downtime:**
   نمط Expand/Contract عشان الـ Rolling Deployment ما يكسرش الـ Schema.

**تطبيق:** اعمل Postgres Primary + Replica بـ Docker، وجرّب تقتل الـ Primary وتعمل Failover يدوي، وشوف إيه اللي بيضيع.

---

### المستوى 3: الأنظمة الموزعة (من 4 لـ 6 أسابيع) ⭐ الأهم

**المحتوى:** Cambridge (Kleppmann) كامل + فصول 5, 6, 8, 9 من كتاب DDIA

**أمثلة من شغلك:**

1. **etcd و Quorum:**
    ليه الـ K8s Control Plane بيتعمل بـ 3 أو 5 Nodes مش 2 ولا 4؟ لأن الـ Quorum = (N/2)+1، فبـ 3 تتحمل فشل 1، وبـ 4 برضو تتحمل 1 بس (يعني زودت تكلفة من غير فايدة)، وبـ 2 أسوأ من 1.
2. **Split Brain:**
    الـ Network Partition فصل الـ Data Center، والـ Failover التلقائي رقّى Replica وهو الـ Primary القديم لسه شغال. الاتنين بيقبلوا Writes وتحصل Data Corruption.
3. **Retry Storms:**
    خدمة بطيئة، فكل الـ Clients بيعيدوا المحاولة فورًا، فالحمل بيتضاعف والخدمة بتموت تمامًا. الحل Exponential Backoff مع Jitter، و Circuit Breaker، و Timeouts مظبوطة.
4. **Idempotency:**
    Pipeline اتعمله Retry فعمل Deploy أو Charge مرتين. بتصمم الخطوات إنها آمنة لو اتنفذت أكتر من مرة.
5. **Clock Skew:**
    مقارنة Logs بين سيرفرات وقتها مش متزامن، أو Certificates/Tokens بتنتهي بدري. وده سبب أهمية NTP/Chrony.
6. **Kafka:**
    فهم `acks=all` و `min.insync.replicas` و Leader Election وليه بتفقد رسائل لو ضبطتها غلط.

**تطبيق:** ركّب 3-node etcd cluster، اقتل node، وبعدين اقتل اتنين وشوف الـ Cluster بيتصرف إزاي.

---

### المستوى 4: العمق (من 6 لـ 8 أسابيع) — اختياري بس بيفرّق

**المحتوى:** MIT 6.824 (المحاضرات + Lab 2 بتاع Raft على الأقل)

الفايدة: بعد ما تنفّذ Raft بإيدك، بتفهم من جوه إزاي شغالين etcd و Consul و CockroachDB و Kafka KRaft. فبدل ما تعامل الأدوات دي كـ Black Box، بتعرف تقرأ الـ Logs بتاعتها وتفهم ليه بتعمل Leader Election، وإيه معنى "Leader changed" في الـ Alerts.

الـ Labs بلغة Go، وده بيخدمك لأن أغلب أدوات الـ Cloud Native مكتوبة بيها.

---

### المستوى 5: التطبيق كمهندس موثوقية (مستمر)

ده مش كورس جامعي، لكنه المكان اللي كل اللي فات بيتحول فيه لقرارات:

- **SLO و Error Budgets:** 
  تحدد مستوى الاعتمادية المطلوب بالأرقام، ومن غير ده التصميم كله تخمين. (كتاب Google SRE مجاني أونلاين)
- **Capacity Planning:**
   قانون Little: `Concurrency = Throughput × Latency`.
    لو عندك 1000 req/s والـ Latency 200ms، يبقى محتاج تتحمل 200 طلب متزامن.
- **Multi-Region و DR:**
   تفرق بين Active-Active و Active-Passive، وتعرف الـ RPO و RTO.
- **Observability Design:**
   تصمم الـ Metrics والـ Tracing على أساس الـ Failure Modes، مش بس تركّب Grafana.
- **Chaos Engineering:**
   تجرّب الفشل عمدًا عشان تتأكد إن التصميم صح.

---

### خطة زمنية مقترحة (بمعدل 6-8 ساعات أسبوعيًا)

|المستوى|المدة|الناتج|
|---|---|---|
|1|3 أسابيع|رسم معماري + قائمة SPOFs|
|2|4 أسابيع|Lab الـ Failover|
|3|6 أسابيع|Lab الـ etcd + مراجعة الـ Incidents السابقة بعين جديدة|
|4|8 أسابيع|Raft Implementation (اختياري)|
|5|مستمر|Design Doc لتحسين نظام حقيقي في شغلك|

---

### نصايح عملية

1. **اربط كل محاضرة بحادثة حقيقية** حصلت عندك أو في الصناعة. اقرأ Post-mortems شركات زي Cloudflare و GitHub و AWS، وهتلاقيها كلها تطبيقات لنفس المفاهيم.
2. **اكتب Design Doc** لمشكلة حقيقية عندك بعد كل مستوى. ده اللي بيطلّعك من فئة Mid لـ Senior.
3. **تخطّى** الأجزاء النظرية البحتة في الأول (زي Proofs في Consensus)، وارجع لها لو احتجت.

---
---

## شرح موسّع: إزاي كل مستوى بيغيّر شغلك كـ DevOps

هشرح كل مستوى بالمفهوم من جوه، وبعدين إزاي بيظهر في شغلك اليومي.

---

### المستوى 1: الأساسيات

#### 1.1 الـ Load Balancing

**الفرق بين L4 و L7:**

- **L4 (مثل NLB):**
   بيشوف IP و Port بس، وبيوجّه الـ TCP connection كلها لسيرفر واحد. سريع جدًا ومبيفهمش HTTP.
- **L7 (مثل ALB/Nginx):**
   بيفتح الـ HTTP request ويقرأ الـ Path والـ Headers، فيقدر يوجّه `/api` لمجموعة و `/static` لمجموعة تانية.

**الخوارزميات:**

|الخوارزمية|مناسبة لـ|مشكلتها|
|---|---|---|
|Round Robin|طلبات متساوية في التكلفة|بتوزّع بالعدد مش بالحمل الفعلي|
|Least Connections|طلبات تتفاوت في المدة (WebSocket, uploads)|محتاجة تتبّع حالة|
|Consistent Hashing|Cache servers، لأن نفس الـ Key يروح لنفس السيرفر|توزيع غير متساوٍ أحيانًا|

**مثال واقعي:** عندك 3 سيرفرات، واحد منهم بيعمل GC pause طويل. Round Robin هيفضل يبعتله طلبات ويتراكموا. Least Connections هيتجنبه تلقائيًا. وكمان **Health Checks** لازم تكون عميقة: `/health` اللي بيرجّع 200 دايمًا من غير ما يتأكد إن الـ DB متصلة هتسيب سيرفر ميت في الـ Pool.

**نقطة DevOps مهمة: Connection Draining.**
 وانت بتعمل Rolling Deploy، لو شلت السيرفر من الـ LB فجأة، الطلبات الشغالة بتتقطع. لازم تضبط `deregistration_delay` (في ALB) و `preStop` hook و `terminationGracePeriodSeconds` في K8s بحيث الـ Pod يخلّص شغله قبل ما يموت.

#### 1.2 الـ Caching

**أنماط الكتابة:**

- **Cache-Aside:**
   التطبيق يسأل الـ Cache، لو مفيش يروح للـ DB ويحط النتيجة. الأشهر والأبسط.
- **Write-Through:**
   الكتابة بتروح للـ Cache والـ DB معًا. أبطأ في الكتابة لكن متّسقة.
- **Write-Behind:**
   الكتابة للـ Cache وبتتأجل للـ DB. سريعة جدًا لكن لو الـ Cache وقع قبل الـ Flush بتضيع بيانات.

**المشاكل الكلاسيكية:**

1. **Cache Stampede:**
    مفتاح مشهور بينتهي، فـ 5000 طلب يروحوا للـ DB سوا. الحل: Request Coalescing (واحد بس يحسب والباقي يستنى)، أو تجديد المفتاح قبل انتهائه.
2. **Thundering Herd بعد Restart:**
    Cache فاضي بعد Deploy. الحل: Warm-up قبل ما تدخّل الـ Traffic.
3. **Hot Key:**
    مفتاح واحد بياخد 50% من الحمل فبيحمّل Redis shard واحد. الحل: Local cache قصير العمر جنب الـ Redis.

**ليه ده يهمك:** قرار "نزوّد Redis memory" مقابل "نغيّر سياسة الـ Eviction" مقابل "نظبط الـ TTL" مبني على فهمك لإيه اللي بيحصل فعليًا.

#### 1.3 Stateless مقابل Stateful

الخدمة الـ Stateless تقدر تقتلها وتشغّل غيرها من غير خسارة، وعشان كده الـ Scaling بتاعها سهل. المشكلة بتظهر لما التطبيق بيخزّن Session في الذاكرة. الحل إما **Sticky Sessions** (حل مؤقت بيعمل توزيع غير متساوٍ ومشاكل عند موت السيرفر) أو **نقل الـ Session لـ Redis/JWT** (الأفضل). فهمك لده بيفسّر ليه الـ StatefulSet بيدّي كل Pod اسم ثابت وـ Volume خاص.

---

### المستوى 2: قواعد البيانات

#### 2.1 الـ WAL: أهم مفهوم

أي تغيير في Postgres بيتكتب **الأول** في الـ Write-Ahead Log على الديسك (بشكل تسلسلي سريع)، وبعدين بيتطبّق على ملفات البيانات. فائدته:

- **Crash Recovery:** بعد الانهيار الـ DB بتعيد تشغيل الـ WAL.
- **Replication:** الـ Replica بتستلم نفس الـ WAL وتطبّقه.
- **PITR:** Base Backup + أرشيف الـ WAL = ترجع لأي ثانية.

#### 2.2 مشاكل واقعية بتنتج عنه

**أ) Replication Slot يملأ الديسك:**  
الـ Primary بيحتفظ بالـ WAL لحد ما الـ Replica تستلمه (لو فيه Slot). لو الـ Replica وقعت يومين، الـ WAL يتراكم على الـ Primary لحد ما الديسك يمتلي والـ Primary نفسه يقع. **ده سيناريو DevOps كلاسيكي.** مراقبة `pg_replication_slots` وضبط `max_slot_wal_keep_size` بتمنعه.

**ب) Replication Lag:**

- **Async (الافتراضي):** الـ Primary بيرد بنجاح قبل ما الـ Replica تستلم. سريع، لكن لو الـ Primary مات فيه بيانات ممكن تضيع.
- **Sync:** بيستنى الـ Replica. آمن، لكن لو الـ Replica وقعت الكتابة بتتوقف.

هو ده أول تطبيق عملي لمعضلة **Consistency مقابل Availability**.

**ج) Connection Exhaustion:**  
Postgres بيشغّل Process لكل اتصال (مش Thread)، فالاتصال تقيل (حوالي 5-10MB). عندك 100 Pod × 20 اتصال = 2000 اتصال، وده هيخنق الـ DB. الحل **Connection Pooler** (PgBouncer):

- **Session mode:** اتصال لكل Client طول الجلسة (قليل الفايدة).
- **Transaction mode:** الاتصال بيتأجّر بس أثناء الـ Transaction (الأكثر استخدامًا، لكن بيكسر Prepared Statements والـ Session variables).

#### 2.3 Migrations بدون Downtime

مثال: عايز تغيّر اسم عمود من `name` لـ `full_name`. لو عملت `ALTER TABLE RENAME` مباشرة، النسخة القديمة من التطبيق (لسه شغالة أثناء الـ Rolling Deploy) هتفشل. الحل **Expand/Contract**:

1. **Expand:** أضف `full_name` واكتب في العمودين.
2. **Backfill:** انسخ البيانات القديمة على دفعات.
3. **Switch:** حوّل القراءة للعمود الجديد.
4. **Contract:** احذف `name` بعد ما تتأكد إن مفيش نسخة قديمة.

وكمان انتبه: `ALTER TABLE` ممكن ياخد Lock يوقف كل الطلبات على جدول كبير، فاستخدم `lock_timeout` و `CREATE INDEX CONCURRENTLY`.

---

### المستوى 3: الأنظمة الموزعة

الفكرة المحورية هنا: **في النظام الموزع أي حاجة ممكن تفشل، وأسوأ فشل هو اللي مش بتعرف إنه حصل.** لما بتبعت طلب ومبيجيش رد، مش عارف هل السيرفر مات؟ ولا الشبكة قطعت؟ ولا الطلب اتنفذ والرد اللي ضاع؟

#### 3.1 الـ Quorum بالحساب

Quorum = ⌊N/2⌋ + 1

|N|Quorum|بتتحمل فشل|
|---|---|---|
|1|1|0|
|2|2|0|
|3|2|1|
|4|3|1|
|5|3|2|

يعني 4 Nodes مفيهاش فايدة عن 3، و2 أسوأ من 1 (احتمال الفشل أعلى). ولو الـ Cluster موزّع على Zones، توزيع (2,2,1) على 3 Zones أفضل من (3,2) على Zone اتنين، لأن فقدان الـ Zone الأكبر في التوزيع التاني يكسر الـ Quorum.

#### 3.2 Split Brain والـ Fencing

الشبكة انقسمت: الـ Primary القديم في جانب، والـ Monitoring رقّى Replica جديدة في الجانب التاني. دلوقتي **اتنين Primary**. الحماية:

- **Quorum-based election:** الجانب اللي مش معاه أغلبية مبيقدرش ينتخب.
- **Fencing Token:** كل Leader بياخد رقم تصاعدي، والـ Storage بترفض أي كتابة برقم أقدم. وده بيحمي حتى لو الـ Leader القديم "فاكر" نفسه Leader.
- **STONITH:** إطفاء الـ Node القديمة فعليًا (في Pacemaker).

#### 3.3 Retry Storms والـ Amplification

لو عندك 3 طبقات (Gateway ← Service A ← Service B ← DB) وكل طبقة بتعيد 3 مرات، فطلب واحد على الـ DB ممكن يتحول لـ **27 طلب**. وفي لحظة الـ DB بطيئة، ده يقتلها نهائيًا. الأدوات:

- **Exponential Backoff + Jitter:** `delay = random(0, base × 2^attempt)`. الـ Jitter ضروري عشان الـ Clients ميتزامنوش.
- **Retry Budget:** مثلًا مسموح بـ Retries بحد أقصى 10% من إجمالي الطلبات.
- **Circuit Breaker:** بعد نسبة فشل معينة، وقف الطلبات فترة بدل ما تضرب خدمة بتحاول تتعافى.
- **Timeouts متدرّجة:** timeout الطبقة الخارجية لازم يكون أكبر من مجموع الداخلية.

#### 3.4 ضمانات التسليم والـ Idempotency

- **At-most-once:** ممكن الرسالة تضيع.
- **At-least-once:** مضمونة لكن ممكن تتكرر (الأشهر).
- **Exactly-once:** عمليًا = At-least-once + Idempotent processing.

**Idempotent** يعني تنفيذها مرتين = تنفيذها مرة. أمثلة DevOps:

- `terraform apply` بطبيعته Declarative فآمن للتكرار.
- سكريبت بيعمل `INSERT` من غير فحص مش Idempotent. الحل `INSERT ... ON CONFLICT DO NOTHING` أو Idempotency Key.
- في Pipeline الـ Deploy، لو الخطوة فشلت بعد التنفيذ وقبل التسجيل وعملت Retry، لازم الخطوة تشوف الحالة الحالية أولًا.

#### 3.5 الوقت

- **Wall-clock** (`time.Now()`): ممكن يقفز للخلف عند ضبط NTP، فمتستخدموش لقياس المدد.
- **Monotonic clock:** بيزيد دايمًا، استخدمه للـ Timeouts والـ Durations.
- لو بتعتمد على ترتيب الأحداث بين سيرفرات بالوقت، ممكن تخسر بيانات (Last-Write-Wins بيمسح كتابة أحدث لو ساعة السيرفر متأخرة). وده سبب استخدام Logical Clocks و Version Vectors.

#### 3.6 Kafka كمثال متكامل

للحصول على أقل احتمال لفقد رسائل:

```
replication.factor = 3
min.insync.replicas = 2
acks = all
unclean.leader.election.enable = false
```

**الشرح:** `acks=all` يعني الـ Leader مبيردّش إلا لما كل الـ In-Sync Replicas تستلم. و `min.insync.replicas=2` يعني لو أقل من اتنين متزامنين الكتابة تُرفض (تفضّل الاتساق على الإتاحة). وتعطيل `unclean.leader.election` يمنع ترقية Replica متأخرة (كانت هتضيّع رسائل). كل Setting هنا هو قرار CAP متجسّد.

---

### المستوى 4: Raft من الداخل

الفكرة في 3 أجزاء:

1. **Leader Election:** كل Node لها Election Timeout عشوائي. لو ما سمعتش Heartbeat من Leader، تبقى Candidate وتطلب أصوات. اللي ياخد الأغلبية يبقى Leader في **Term** جديد.
2. **Log Replication:** كل الكتابات تمر بالـ Leader، وبيبعتها للـ Followers، والعملية بتتأكد (Committed) لما الأغلبية تخزّنها.
3. **Safety:** المرشح لازم يكون Log بتاعه محدّث على الأقل زي الأغلبية، فمستحيل Leader جديد يكون ناقصه حاجة اتأكدت.

**ليه ده يفيدك عمليًا؟** حالة حقيقية: etcd عندك بيعمل Leader changes كتير والـ K8s API بطيء. بتعرف إن:

- الـ Leader لازم يعمل `fsync` للـ WAL قبل ما يرد، فـ **الديسك البطيء** يخلّي الـ Heartbeats تتأخر، فالـ Followers تفتكر الـ Leader مات وتبدأ انتخابات جديدة. العلاج: SSD سريعة، ومراقبة `etcd_disk_wal_fsync_duration_seconds`.
- الـ Heartbeat interval والـ Election timeout لازم يتظبطوا بحسب زمن الشبكة (في Multi-Region بتزودهم).
- الـ Cluster بين Regions بعيدة هتكون بطيئة لأن كل كتابة محتاجة الأغلبية.

---

### المستوى 5: الاعتمادية بالأرقام

#### SLO وميزانية الخطأ

|الـ SLO|Downtime مسموح في الشهر|
|---|---|
|99%|≈ 7.3 ساعة|
|99.9%|≈ 43 دقيقة|
|99.99%|≈ 4.3 دقيقة|

كل "تسعة" زيادة بتكلّف أضعاف (Multi-AZ ثم Multi-Region). ولو الـ SLO بتاعك 99.9% وأنت استهلكت 80% من الميزانية في أسبوع، يبقى توقّف عن الـ Risky Deploys. وده بيحوّل النقاش من رأي لقرار.

**Burn Rate Alerts:** بدل Alert على "الـ Error rate عالي"، بتنبّه لما معدل استهلاك الميزانية يهدد بإنهائها قبل نهاية الفترة.

#### Capacity Planning بقانون Little

`L = λ × W`: عدد الطلبات المتزامنة = المعدل × زمن الاستجابة. لو 1000 req/s و 200ms → 200 متزامن. لو كل Pod يتحمل 20 متزامن، تحتاج 10 Pods على الأقل، وزوّد هامش أمان وحسبة لفقدان Zone كاملة (N+1 أو N+2).

#### الـ DR

- **RPO:** أقصى بيانات مسموح تضيع (بالزمن).
- **RTO:** أقصى وقت لاسترجاع الخدمة.
- الأنماط من الأرخص للأغلى: Backup & Restore ← Pilot Light ← Warm Standby ← Active-Active.

---

### مثال تجميعي: Incident واحد بعدسة كل المستويات

_الحادثة:_ Deploy جديد ← الـ Latency ارتفعت ← الخدمة وقعت لمدة 20 دقيقة.

|المستوى|اللي كان هتلاحظه|
|---|---|
|1|الـ Cache فاضي بعد الـ Restart، والـ LB بدأ يبعت Traffic قبل الـ Warm-up|
|2|آلاف الاتصالات الجديدة ضربت Postgres وخلّصت الـ Connections|
|3|الـ Clients عملوا Retry فوري فضاعفوا الحمل (Retry Storm)|
|4|الـ etcd الخاص بالـ K8s اتأثر وعمل Leader election|
|5|الـ Error Budget الشهري خلص في الحادثة دي، فمحتاجين Freeze|

مهندس Mid بيشوف "الخدمة وقعت". مهندس Senior بيشوف **سلسلة السببية دي كاملة**، وبيصمّم عشان تتقطع في أكتر من مكان.

---

### إزاي تذاكر بفاعلية

1. **قبل المحاضرة:** اسأل نفسك سؤال من شغلك (مثلًا: "ليه الـ Failover عندنا أخد 90 ثانية؟").
2. **أثناء المحاضرة:** دوّن المفهوم والـ Failure Mode المرتبط بيه.
3. **بعدها:** نفّذ Lab صغير أو اكتب Design Doc من صفحة واحدة.
4. **كل أسبوع:** اقرأ Post-mortem واحد وحلله بمفاهيم المستوى اللي وصلتله.

تحب أحوّل ده لملف (Doc أو PDF) تحتفظ بيه، ولا أجهّز لك الـ Lab التفصيلي لمستوى معيّن بالأوامر والخطوات؟


>[!question]
>انا اقصد انه شغل developer مش devops ?

عندك حق، وده تصحيح مهم. جزء كبير من اللي شرحته شغل Developer أو Backend، مش DevOps.

### اللي هو شغل Developer أساساً

- **تصميم الـ Caching داخل الكود:** Cache-Aside و Write-Through، ومنع الـ Stampede بـ Request Coalescing.
- **الـ Idempotency وضمانات التسليم:** تصميم الـ API والـ Consumers عشان تتحمل التكرار.
- **الـ Retries والـ Circuit Breaker:** بتتكتب في كود الخدمة أو الـ Client Library.
- **تصميم الـ Schema وكتابة الـ Migrations:** Expand/Contract بيبدأ من قرار المطوّر.
- **اختيار نوع الـ DB والـ Consistency Model** للتطبيق.
- **الـ Raft من الداخل:** ده Distributed Systems Engineering صرف.

مطوّر الـ Backend بيتعلمهم عشان **يبني** النظام.

### اللي هو شغل DevOps/SRE فعلاً

|الموضوع|شغل الـ DevOps إيه فيه|
|---|---|
|Load Balancing|اختيار L4/L7 وضبط Health Checks و Connection Draining|
|الـ Stateless/Stateful|Deployment مقابل StatefulSet، الـ Storage والـ Volumes|
|الـ Quorum|تحديد حجم etcd/Kafka/Consul Clusters وتوزيعها على الـ Zones|
|الـ DB تشغيلياً|Replication Slots و Backups/PITR و PgBouncer و Failover|
|الـ SLOs و Burn Rate|تعريفها، وبناء الـ Alerts والـ Dashboards|
|Capacity Planning|حسابات الـ Pods والـ Nodes وهامش فقدان Zone|
|الـ DR|RPO/RTO وتنفيذ الـ Failover والتجارب الدورية|
|الـ Observability|Metrics و Tracing مبنية على الـ Failure Modes|
|الـ Kafka/etcd تشغيلياً|ضبط الإعدادات ومراقبة الـ Leader Elections وزمن الـ fsync|

الفرق إن المطوّر بيسأل "إزاي أكتب الكود ده يتحمل الفشل؟" والـ DevOps بيسأل "إزاي أشغّل وأضبط وأراقب البنية دي عشان تفضل شغالة؟".

### المنطقة المشتركة

الاتنين محتاجين يفهموا نفس الأساس (Replication، Consistency، Retry Storms، Timeouts)، ولازم يتكلموا لغة واحدة في الـ Incidents. وده بالظبط اللي بيميّز الـ SRE: بيتداخل مع الاتنين.

### المفروض تعمل إيه كـ DevOps

- **ركّز على:** Load Balancing، التشغيل العملي للـ DB، الـ Quorum، الـ SLOs، الـ Capacity، الـ DR، الـ Observability.
- **افهم المفهوم ومتنفّذش:** الـ Caching Patterns والـ Retries والـ Idempotency. محتاج تعرفهم عشان تراجع Design المطورين وتشخّص الـ Incidents، مش عشان تكتبهم.
- **تجاهل:** تنفيذ Raft.

كمان بدل الكورسات الأكاديمية الثقيلة، الأنسب ليك غالباً:

- كتاب **Google SRE Book** و **SRE Workbook** (مجانيين).
- كتاب **Designing Data-Intensive Applications**، فصول 5 و 6 و 8 و 9 بس.
- **Post-mortems** حقيقية من Cloudflare و GitHub و AWS.
- محاضرات Cambridge (Kleppmann) كمرجع للمفاهيم، مش كمنهج كامل.

ده الرابط الرسمي للسلسلة، وهو متكرر في أكتر من مصدر:

**قائمة التشغيل على يوتيوب (8 محاضرات، 23 فيديو قصير):**  
[https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB](https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB)

**ملاحظات المحاضرات (PDF) فيها تمارين:**  
[https://www.cl.cam.ac.uk/teaching/2021/ConcDisSys/dist-sys-notes.pdf](https://www.cl.cam.ac.uk/teaching/2021/ConcDisSys/dist-sys-notes.pdf)

**صفحة الكورس على موقع Cambridge** (الشرائح والملاحظات والفيديوهات):  
[https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/materials.html](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/materials.html)

### إزاي تستخدمها كـ DevOps

الفيديوهات مقسّمة لأجزاء قصيرة (مثل 1.1 و 8.2)، فمش لازم تشوف كل حاجة. ركّز على الأجزاء دي بحسب موضوعها:

- **نماذج الأنظمة الموزعة والأعطال:** بتشرح إن الرد ممكن ميجيش من غير ما تعرف السبب. ده الأساس لفهم الـ Timeouts والـ Retries.
- **الوقت والساعات وترتيب الأحداث:** تفيدك في Clock Skew وتحليل الـ Logs بين سيرفرات.
- **الـ Replication والـ Quorums:** تفيدك في تحديد حجم etcd و Kafka وفهم الـ Replication Lag.
- **الـ Consensus (Raft):** كمفهوم بس، من غير تنفيذ.
- **نماذج الـ Consistency:** تفيدك في فهم الفرق بين Strong و Eventual وليه DB معينة بتتصرف كده.
- **Spanner (آخر المحاضرة 8):** مثال ممتاز على إزاي الساعات الدقيقة بتحل مشكلة الاتساق.

أما الجزء الخاص بـ Collaboration Software و CRDTs فتقدر تتخطاه.

### نصايح

- شغّل الفيديوهات على سرعة 1.25x، وافتح الملاحظات جنبها لأن فيها تفاصيل أكتر من الشرح الشفوي.
- المحاضرات من 2020 و2021، لكن المحتوى نظري وما بيتغيرش.
- لو الرابط ما اشتغل، دوّر في يوتيوب على "Distributed Systems lecture series Martin Kleppmann".
