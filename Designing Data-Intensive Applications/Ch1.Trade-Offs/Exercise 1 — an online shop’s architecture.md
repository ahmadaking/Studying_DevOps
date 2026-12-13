>[!question]
>Picture this: you've got a shop that takes orders, plus cache, search, reporting, and recommendations. Say which store is the authority for each fact and which views are derived. Then tell me: what happens when the order commits but publishing the event blows up? Spell out each view's freshness contract, how you'd rebuild it, and the cheapest architecture that still works.

# from lab

---
created: 2026-12-11T13:37:17 (UTC +02:00)
tags: []
source: http://127.0.0.1:8766/studio/index.html?chapter=1
author: 

---

# System design studio · DDIA

> ## Excerpt
> Clarify before you drawA good answer states these points out loud. Ask the interviewer, or write your assumption down.Clarify before you drawNames the authority for each factCompares dual write with o

---
### Clarify before you draw

A good answer states these points out loud. Ask the interviewer, or write your assumption down.

### Clarify before you draw

-   Names the authority for each fact
-   Compares dual write with outbox/CDC and idempotency
-   Gives measurable freshness and rebuild criteria

**3**

### Answer and mechanism

Here's the thing: the orders database is the only system of record. The cache, the search index, the monthly report and the recommendation model are all derived — they hold copies, not truth. So write synchronously to the record only, publish the change once through a durable outbox/CDC log, and let each view consume it idempotently with its own freshness contract. And when the commit lands but the publication blows up? The outbox relay retries until the event is out — the order is never lost, and no view is ever written before the record. One record, four views, one log.

**4**

### State the assumptions

-   Here's the setup: order writes run at ≈ 23/s average and ≈ 231/s peak (teaching rates from chapter 2 math).
-   The punchline: the freshness targets are the teaching contracts — cache in seconds, search in tens of seconds, report in the next period, model at the next retrain.
-   Rule of thumb: consumers are at-least-once; that means every view update has to be idempotent and replayable.

**5**

### Name the record first

The orders database is the record: the only place where 'the order exists' becomes official. The synchronous, durable write (transaction + minimal replication) lives here.

**6**

### Cache: one volatile derivative

The status cache is a volatile derivative: its only job is to make reads fast. A new order means invalidate or refill it; losing it costs you nothing.

**7**

### Search: a rebuildable derivative

The search index is a rebuildable derivative: it gets fed by the 'order created' event. A few seconds of lag is fine, but the delivery has to be eventual and reliable.

**8**

### Report and model: two batch derivatives

The monthly report is a batch derivative over a closed window; the recommendation model is a statistical derivative with periodic retraining. One single order moves neither.

**9**

### Publish once, consume idempotently

Publication: synchronous to the record only. Everything else rides asynchronously off one change log (outbox/CDC) with idempotent consumption. Commit-without-publication simply means the relay retries — never a half-write.

**10**

### Work the concrete example

Let's start with the numbers: teaching sizes — an order row ≈ 1 KB in the record; the same order as a search document ≈ 2 KB, as a cache entry ≈ 0.5 KB, as a report row ≈ 0.2 KB. At 231 orders/s peak, the log carries ≈ 0.2 MB/s — trivial. Freshness contracts (teaching): cache ≤ 5 s via key invalidation, search ≤ 60 s via event consume, report = next nightly batch, model = next weekly retrain. Minimum architecture: one primary + one standby, one durable log, one queue per consumer group — anything more needs a named reason. That is the floor of the work, not the whole job.

**11**

### Atomic commit first, then publish — and recover from a crash

Five orders go in and the relay dies halfway through. Read the lifelines top to bottom, walking the Commit, Publish and Crash + recovery bands.

Atomic commit first, then publish — and recover from a crash[Open full diagram](http://127.0.0.1:8766/ch1-tradeoffs/diagrams/sol1-step1-commit-publish.html)

-   Top: the Client sends POST /orders to the Order API — the only synchronous call in the whole story.
-   The API commits the order row plus its outbox row atomically in the Orders DB, gets commit ok, and returns 201 + order id. The synchronous write ends right here.
-   The Outbox Relay polls the log from its kept offset, receives order-created events 1-5, and publishes events 1-2 of 5 to the Search Consumer.
-   The stream breaks: the relay crashes with its offset kept. On restart it resumes from the kept offset, the log redelivers events 1-5, and the relay republishes all 5, duplicates included.
-   The consumer upserts by order id into the Search Index and gets ok, duplicates harmless — five events converge on exactly five indexed orders.

The decision point is the atomic-commit arrow: the order row plus the outbox row in one transaction. Everything downstream of it — polls, publishes, redeliveries — is retryable.

**12**

### One log fanning out to four views, each with its own freshness contract

One committed order has to reach four different views. Start at the truth box on the left and follow each tap to its mechanism and its freshness contract.

One log fanning out to four views, each with its own freshness contract[Open full diagram](http://127.0.0.1:8766/ch1-tradeoffs/diagrams/sol1-step2-view-consumers.html)

-   Left: the Orders DB, the only truth box. Every commit appends an outbox row in the same transaction — one arrow into the log per commit.
-   Middle: the Outbox / CDC log, one ordered stream. The vertical bus drops one tap per view — every view reads the same single publication, each at its own pace.
-   Top taps: the Status Cache invalidates by key and is fresh within 5 seconds (teaching); the Search Index consumes the event and is fresh within 60 seconds (teaching).
-   Bottom taps: the Monthly Report takes a nightly batch extract and is fresh at the next batch (teaching); the Recommender Model takes a weekly retrain feed and is fresh at the next retrain (teaching). One order moves neither.
-   Any tap can replay: a dropped cache or index re-reads the log from the oldest needed offset — the retention horizon bounds how far back a rebuild can go.

The decision point is the single log in the middle: freshness is a per-view contract on a shared publication, not a property of the write path. Fast views pay per-event work; slow views pay batch work.

**13**

### One commit, one log, four views each with its own freshness contract

An order lands at midnight and the search team asks why it is not there yet. Start at the dark order box on the left and follow each arrow to its view and its contract.

One commit, one log, four views each with its own freshness contract[Open full diagram](http://127.0.0.1:8766/ch1-tradeoffs/diagrams/sol1-record-derived.html)

-   Left: the orders database, the only dark box — the system of record. The synchronous write stops right here.
-   Middle: the outbox/CDC log — one arrow in per commit, one ordered stream out. The relay keeps retrying until delivery.
-   Right: the four views — cache (invalidate), search (consume), report (batch), model (retrain) — each one labelled with its freshness contract.
-   Dashed arrow: the replay path from the log to any view — the rebuild story for a dropped index or cache.

The decision point is the outbox row inside the order transaction: it turns 'two writes' into 'one atomic write plus a relay'. Every arrow downstream of it is retryable.

**14**

### Compare alternatives

-   Synchronous dual write (record + cache/index in one request): it's only defensible when the derived copy is tiny, loss-tolerant and the extra latency is already budgeted — say, invalidating one cache key inside the request. Never for search indexes, reports or models.

**15**

### Check failure histories

-   Commit without publication: the outbox row sits in the same transaction as the order, so the relay keeps retrying after a crash. The views lag but they converge, and nothing is ever half-written.
-   Duplicate delivery: a retried event applies cleanly again because the consumers key by order id and upsert. Design the poison case too — a malformed event goes to dead-letter after N tries and never blocks the log.
-   View loss: dropping the search index or the cache loses no durable data — replay the log from the oldest needed offset and rebuild. Do state the retention horizon that bounds the replay.

**16**

### Avoid these incorrect answers

-   Synchronous fan-out to record + cache + index in one request: one slow view fails the order, and a crash between writes leaves permanent disagreement. Record first, propagate async — in that order.
-   Treating the cache as truth ('it is faster, so read only from cache'): a dropped cache then becomes data loss. Caches must always have the record behind them.

**17**

### Answer the follow-up

Your customer places an order but can't find it in search yet — how do you keep them happy?

Never fake it by writing to the index synchronously. Keep the async path and protect the experience another way: after placing the order, show the user their own order from the record (read-your-writes) with a 'search updates within seconds' note; route the user's own queries to record + pending state first. Honestly, the freshness contract stays honest, and the one person caught by the lag never sees it.

**18**

### Stress it and break it

-   Your customer places an order but can't find it in search yet — how do you keep them happy?

**19**

### State the trade-offs

Only the order store is authoritative; search, cache and reports are rebuilt from its event stream. This sketch is editable; the full reasoning is in the linked solution.



# In Arabic

السؤال ده بيختبر فهمك لمجموعة أفكار أساسية في كتاب **DDIA**، خصوصًا:

- Data Systems Architecture
    
- Systems of Record vs. Derived Data
    
- Data Integration
    
- Event-Driven Architecture
    
- Change Data Capture (CDC)
    
- Eventual Consistency
    
- Fault Tolerance
    
- Rebuilding Derived Data
    

المطلوب مش إنك ترسم Architecture فيها أكبر عدد من التقنيات، لكن إنك تفكر كـ Systems Engineer وتحدد: **كل معلومة مين مصدرها الأساسي؟ إزاي باقي الأنظمة تحصل عليها؟ وإيه اللي يحصل لو جزء من العملية فشل؟**

خلينا نفك السؤال جزء جزء.

# **1. Understand the task — فهم السيناريو**

تخيّل إنك بتصمم Online Shop.

المتجر عنده خمس وظائف أساسية:

![](Attachments/Screenshot%202026-12-11%20at%201.50.44%20PM.png)

كل وظيفة ممكن تستخدم نوع تخزين مختلف.

مثلًا:

|Component|Technology مثالًا|وظيفته|
|---|---|---|
|Primary Database|PostgreSQL|حفظ الطلبات والمنتجات|
|Cache|Redis|تسريع قراءة البيانات|
|Search|Elasticsearch / OpenSearch|البحث عن المنتجات|
|Reporting|Data Warehouse|تحليل المبيعات|
|Recommendations|Feature Store / Database|اقتراح المنتجات للعملاء|

السؤال هنا: هل كل واحدة من قواعد البيانات دي تعتبر مصدرًا أصليًا للبيانات؟ أم بعضها مجرد نسخ مشتقة من مصدر آخر؟

وده يقودنا لأول جزء.

# **2. Which store is the authority for each fact?**

يعني: مين الـ Source of Truth لكل معلومة؟

تخيّل أن عندك البيانات التالية:

|Fact|Authority (مصدر الحقيقة)|
|---|---|
|Customer's email|Customer Database|
|Product price|Product Database|
|Available inventory|Inventory Database|
|Order status|Orders Database|
|Payment status|Payment System|
|Total sales per day|Reporting Database (derived)|
|Product search index|Search Index (derived)|
|Cached product details|Redis (derived)|

**Authority** معناها إن النظام أو الـ Database دي هي المرجع الأساسي الذي نرجع إليه عند وجود تعارض.

مثال:

لو PostgreSQL بيقول إن سعر المنتج 500 جنيه، وRedis بيقول 450 جنيه، مين الصح؟

PostgreSQL هو المرجع، وRedis مجرد Cache يحتفظ بنسخة من البيانات لتسريع القراءة.

مهم: مش شرط تكون كل البيانات في Database واحدة. ممكن كل Domain يكون له مصدر الحقيقة الخاص به، زي نظام المدفوعات والمخزون.

# **3. Which views are derived?**

يعني: إيه البيانات التي تم اشتقاقها أو بناؤها من بيانات أخرى؟

كلمة **Derived Data** مهمة جدًا في DDIA.

مثال:

عندك جدول Orders في PostgreSQL:

|Order ID|Customer|Amount|
|---|---|---|
|101|Ahmed|500|
|102|Mohamed|300|
|103|Ali|700|

ممكن تعمل Reporting View:

|Date|Total Sales|
|---|---|
|Dec 11|1500|

الـ Reporting View دي لم يتم إدخالها كحقيقة مستقلة؛ هي ناتجة عن معالجة الطلبات الأصلية.

أمثلة أخرى:

- Redis Cache: نسخة مشتقة من بيانات PostgreSQL.
    
- Elasticsearch Index: نسخة محسنة للبحث من بيانات المنتجات.
    
- Reporting Tables: بيانات مجمعة من Orders وPayments.
    
- Recommendation Data: نتائج معالجة تاريخ الشراء وسلوك العملاء.
    

الفكرة الأساسية:

**لو فقدت الـ Derived Data، المفروض تقدر تعيد بناءها من الـ Source of Truth أو من سجل أحداث موثوق.**

وده سؤال مهم جدًا في تصميم الأنظمة.

# **4. What happens when the order commits but publishing the event blows up?**

أهم جزء في التمرين

هنا السؤال بيختبر فهمك لمشكلة اسمها **Dual Write Problem**.

خلينا نفترض إن العميل اشترى منتجًا.

العملية المفروض تعمل حاجتين:

1. تحفظ الطلب في PostgreSQL.
    
2. تنشر Event اسمه `OrderCreated` إلى Message Broker مثل Kafka.
    

تصور التنفيذ:

![](Attachments/Screenshot%202026-12-11%20at%201.51.13%20PM.png)

النتيجة:

- العميل يرى أن الطلب تم بنجاح.
    
- PostgreSQL يحتوي على الطلب.
    
- Reporting لا يحسب الطلب الجديد.
    
- Recommendation System لا يعرف أن العميل اشترى المنتج.
    
- أي خدمة تعتمد على `OrderCreated` لم يتم تحديثها.
    

وده اسمه **Inconsistent State Across Systems**.

## **ليه الحل البسيط مش كفاية؟**

ممكن تفكر إننا نعمل:

```
try:    save_order(order)    publish_event("OrderCreated", order)except Exception:    rollback()
```

لكن المشكلة إن `save_order()` ممكن يكون نفّذ Commit بالفعل.

بالتالي `rollback()` في التطبيق مش هيقدر يرجع العملية اللي تم اعتمادها بالفعل في قاعدة البيانات.

## **الحل الشائع: Transactional Outbox Pattern**

بدل ما تحفظ الطلب وتنشر الحدث في عمليتين منفصلتين، احفظ الاثنين داخل نفس PostgreSQL Transaction.

مثال:

```
BEGIN;

INSERT INTO orders (
    id,
    customer_id,
    total_amount,
    status
)
VALUES (
    101,
    20,
    500,
    'confirmed'
);

INSERT INTO outbox_events (
    event_id,
    aggregate_id,
    event_type,
    payload,
    published_at
)
VALUES (
    'evt-001',
    101,
    'OrderCreated',
    '{"order_id": 101, "amount": 500}',
    NULL
);

COMMIT;
```

الآن عندك ضمان مهم:

- إما الطلب والـ Event Record يتم حفظهما معًا.
    
- أو لا يتم حفظ أي منهما.
    

بعد ذلك، Outbox Publisher يقرأ الأحداث غير المنشورة ويرسلها إلى Kafka.

![](Attachments/Screenshot%202026-12-11%20at%201.51.53%20PM.png)

ملاحظة مهمة: Outbox لا يضمن أن Kafka سيستقبل الحدث مرة واحدة فقط. ممكن يحصل Publish ناجح ثم يتوقف Publisher قبل تحديث `published_at`، فيعيد إرسال الحدث. لذلك نحتاج **Idempotent Consumers** باستخدام `event_id` لمنع معالجة الحدث مرتين.

# **5. Spell out each view's freshness contract**

ده معناه إنك تحدد لكل نظام: إلى أي مدى يُسمح أن تكون بياناته قديمة؟

اسم المفهوم هو **Freshness Contract**.

مثلًا:

|View|Freshness Contract|لماذا؟|
|---|---|---|
|Orders in PostgreSQL|Immediately consistent after commit|الطلبات لا تحتمل فقدان التأكيد|
|Redis Cache|Updated within 1–5 seconds|بعض التأخير مقبول|
|Search Index|Updated within 5–30 seconds|البحث لا يحتاج دائمًا تحديثًا لحظيًا|
|Reporting|Updated within 1–5 minutes|التقارير غالبًا لا تحتاج Real-time|
|Recommendations|Updated within 5–15 minutes|التوصيات يمكن أن تتحمل تأخيرًا أكبر|

الأرقام دي مجرد افتراضات توضيحية للتمرين، وليست قيمًا ثابتة أو توصية لكل متجر.

مثال:

عميل اشترى منتجًا، لكن Search Index لم يتحدث إلا بعد 10 ثوانٍ.

هل ده مقبول؟

لو المنتج اتغير اسمه، غالبًا 10 ثوانٍ مقبولة.

لكن لو المنتج أصبح غير متاح، هل نسمح للعميل بشرائه؟

هنا لازم نرجع إلى Inventory Authority وقت إتمام الطلب، ولا نعتمد على Search Index لمعرفة المخزون الحقيقي.

**Freshness ليست مجرد سرعة تحديث؛ إنها اتفاق هندسي على مقدار التأخير المقبول لكل View.**

# **6. How would you rebuild it?**

يعني: لو فقدت واحدة من الـ Derived Views، إزاي تعيد بناءها؟

مثال: Elasticsearch Index اتلف أو اتمسح.

مش المفروض نرجع يدويًا نضيف المنتجات واحدًا واحدًا.

نعيد بناؤه من Product Database أو من سجل تغييرات موثوق.

|Derived View|Rebuild Source|
|---|---|
|Redis Cache|Primary Database|
|Search Index|Product Database / CDC Snapshot|
|Reporting|Orders + Payments + Inventory Records|
|Recommendations|Customer Activity + Orders + Product Data|

فيه تحدي مهم هنا: لو بتعيد بناء Search Index بينما الأحداث الجديدة مستمرة في الوصول، لازم تضمن عدم فقدان التغييرات التي حدثت أثناء إعادة البناء.

الحلول تشمل:

- Snapshot ثم Replay للأحداث التي جاءت بعد نقطة الـ Snapshot.
    
- استخدام CDC مع Offset أو Log Position.
    
- بناء Index جديد ثم التحويل إليه بعد اكتمال البناء (Atomic Switch).
    

دي نقطة مهمة جدًا في Distributed Systems.

# **7. What's the cheapest architecture that still works?**

ده سؤال تصميم اقتصادي وهندسي في نفس الوقت.

المطلوب منك ألا تبني Architecture معقدة لمجرد أنك تستطيع استخدام Kafka وElasticsearch وData Warehouse.

تخيل متجرًا صغيرًا أو متوسطًا.

أنا أبدأ بالآتي:![](Attachments/Screenshot%202026-12-11%20at%201.52.33%20PM.png)

ليه ده أرخص؟

- PostgreSQL واحدة بدل عدة Databases من البداية.
    
- Outbox Table بدل إدخال Kafka من أول يوم.
    
- Background Worker بسيط بدل Microservices متعددة.
    
- Redis فقط لو فيه مشكلة أداء فعلية.
    
- Search Engine منفصل فقط لما احتياجات البحث تستدعيه.
    
- Reporting ممكن يبدأ بـ SQL Queries أو Materialized Views.
    

ومع نمو المشروع، ممكن تنقل Outbox Publishing إلى CDC أو Kafka دون تغيير مبدأ التصميم.

# **8. إيه المطلوب منك في التمرين تحديدًا؟**

السؤال مش طالب منك كتابة كود. هو طالب منك تصميم Architecture وتبرير قراراتك.

المفروض إجابتك النهائية تحتوي على ستة أجزاء:

1. **Source of Truth:** حدد مصدر الحقيقة لكل Fact.
    
2. **Derived Views:** حدد البيانات المشتقة وكيف تتكون.
    
3. **Failure Handling:** اشرح مشكلة فشل نشر الحدث بعد حفظ الطلب، والحل.
    
4. **Freshness Contracts:** حدد مقدار التأخير المقبول لكل View.
    
5. **Rebuild Strategy:** اشرح كيف تعيد بناء كل View عند فقدانها.
    
6. **Cost-effective Architecture:** اقترح أقل تصميم يحقق المتطلبات.
    

## **خلينا نختبر فهمك قبل ما نكتب الحل**

مش عايز أديك الإجابة النهائية وتحفظها؛ عايزك تفكر كمهندس أنظمة.

**السؤال الأول:**

عندك Online Shop. تم تغيير سعر منتج من 500 إلى 600 جنيه في PostgreSQL، لكن Redis ما زال يحتوي على السعر القديم 500 جنيه.

![](Attachments/Screenshot%202026-12-11%20at%201.53.17%20PM.png)

إجابة صحيحة

**10/10 من حيث اختيار النظام، و8/10 من حيث اكتمال التفسير.**

اختيارك PostgreSQL صحيح، والسبب الذي ذكرته يعكس فهمًا مهمًا في تصميم الأنظمة: **Single Source of Truth لكل نوع من البيانات.**

لكن خليني أضيف لك نقطة مهمة تجعل إجابتك أقوى هندسيًا.

## **1. لماذا PostgreSQL هي الإجابة الصحيحة؟**

لأننا افترضنا أن PostgreSQL هي الـ **Authoritative Store** لسعر المنتج.

لدينا:

![](Attachments/Screenshot%202026-12-11%20at%201.53.40%20PM.png)

Redis هدفه تحسين Performance وتقليل الضغط على PostgreSQL، وليس تحديد السعر الذي يجب أن يدفعه العميل.

لذلك عند إتمام الطلب، يجب أن يتحقق Order Service من السعر المعتمد في مصدر الحقيقة، أو يستخدم نسخة موثوقة ومتحققًا من صلاحيتها وفق تصميم النظام.

## **2. تحسين تفسيرك**

أنت قلت:

> يجب أن يكون مصدر الحقيقة واحدًا لكل نوع من البيانات.

دي قاعدة ممتازة، لكن انتبه: مش بالضرورة أن يكون عندنا Database واحدة لكل النظام.

مثلًا في نظام كبير:

|Data|Authority|
|---|---|
|Product Price|Product Service Database|
|Order Status|Order Service Database|
|Payment Status|Payment Service Database|
|Inventory Quantity|Inventory Service Database|

كل Domain ممكن يكون له مصدر حقيقة مستقل.

الأدق أن نقول:

**Each fact should have one authoritative owner, even if the system has multiple databases.**

## **3. نقطة إضافية مهمة: هل نقرأ PostgreSQL في كل مرة؟**

مش بالضرورة.

فيه أكثر من طريقة:

- قراءة السعر مباشرة من PostgreSQL عند Checkout.
    
- استخدام Cache مع آلية تحديث موثوقة والتحقق من إصدار البيانات.
    
- الاحتفاظ بسعر المنتج وإصداره داخل الطلب بعد التحقق من السعر المعتمد.
    

كمان لازم تحتفظ بسعر المنتج وقت الشراء داخل Order Item، لأن سعر المنتج ممكن يتغير لاحقًا، لكن الطلب القديم يجب أن يحتفظ بالسعر الذي تم الاتفاق عليه وقت الشراء.

وده مثال على أهمية **Historical Facts**.

## **السؤال الثاني — Failure Handling**

دلوقتي افترض السيناريو التالي:

1. العميل أرسل Order.
    
2. PostgreSQL نجحت في حفظ الطلب وعملت `COMMIT`.
    
3. التطبيق حاول ينشر `OrderCreated` إلى Kafka.
    
4. Kafka كانت غير متاحة، وفشل النشر.

![](Attachments/Screenshot%202026-12-11%20at%201.54.11%20PM.png)


اختيار صحيح

**إجابتك: Transactional Outbox — صحيحة.**

لكن خلينا نقيم الاختيار والتفسير بشكل منفصل، لأن عندك فهم صحيح للمبدأ، وفيه نقطة مهمة محتاجة ضبط في التعبير.

## **1. تقييم الاختيار: 10/10**

اختيارك لـ **Transactional Outbox** هو الحل الصحيح للمشكلة.

المشكلة الأصلية كانت:

1. التطبيق يحفظ الطلب في PostgreSQL بنجاح.
    
2. بعدها يحاول نشر Event إلى Kafka.
    
3. عملية النشر تفشل.
    

النتيجة: الطلب موجود في قاعدة البيانات، لكن الأنظمة الأخرى لم تعرف بوجوده.

وده اسمه **Dual Write Problem**؛ لأن التطبيق بيكتب في نظامين مستقلين، ولا توجد Transaction واحدة تضمن نجاح العمليتين معًا.

## **2. تقييم التفسير: 8/10**

أنت قلت:

> حتى نتأكد إما أن الطلب وتأكيده الاثنان نجحا مع بعض أو لم ينجحا معًا.

الفكرة قريبة جدًا من المطلوب، لكن عندي تصحيح مهم:

**الـ Outbox لا يضمن أن الطلب ونشر الـ Event إلى Kafka ينجحان معًا في نفس اللحظة.**

هو يضمن شيئًا مختلفًا:

أن حفظ الطلب وحفظ الـ Event داخل جدول Outbox يحدثان معًا في نفس PostgreSQL Transaction.

بمعنى:

![](Attachments/Screenshot%202026-12-11%20at%201.54.38%20PM.png)

.

لاحظ الفرق:

- لو حفظ الطلب والـ Outbox Event فشلا: لن يتم إنشاء الطلب.
    
- لو نجح الـ COMMIT وفشل Kafka: الطلب والـ Event ما زالا محفوظين في PostgreSQL.
    
- عندما يعود Kafka للعمل، يستطيع Publisher إعادة المحاولة ونشر الـ Event.
    

إذن نجاح الطلب لا يعتمد على نجاح Kafka في نفس اللحظة.

## **3. ماذا لو فشل النشر عدة مرات؟**

هنا ننتقل من فهم الـ Outbox إلى فهم كيفية تشغيله في Production.

نفترض أن Kafka غير متاح لمدة ساعة:

1. الطلبات تستمر في الحفظ داخل PostgreSQL.
    
2. أحداثها تتراكم في Outbox Table.
    
3. Publisher يحاول النشر مجددًا باستخدام Retry Policy.
    
4. عند عودة Kafka، يبدأ في نشر الأحداث المتراكمة.
    
5. بعد تأكيد النشر، يتم تحديث حالة الحدث أو حذفه وفق سياسة الاحتفاظ.
    

لكن هناك مشكلة أخرى مهمة:

**ماذا لو نجح النشر إلى Kafka، ثم تعطل Publisher قبل تحديث سجل الـ Outbox بأنه تم نشره؟**

عندما يعمل مجددًا، قد ينشر نفس الحدث مرة أخرى!

لذلك Transactional Outbox لا يضمن `Exactly-once Delivery`.

نحتاج إلى:

- `event_id` فريد لكل Event.
    
- Consumers تستخدم Idempotency لمنع تنفيذ نفس الحدث مرتين.
    
- Retry مع Exponential Backoff.
    
- Monitoring لمراقبة تراكم الأحداث وعمر أقدم Event لم يتم نشره.

## **4. التقييم النهائي**

|الجانب|التقييم|
|---|---|
|تحديد المشكلة|ممتاز|
|اختيار الحل|10/10|
|فهم الـ Atomicity|8/10|
|فهم حدود الحل|لم نختبره بعد|

**أهم تعديل على فهمك:** الـ Outbox يضمن Atomicity بين Order وOutbox Event داخل قاعدة البيانات، وليس بين PostgreSQL وKafka.

## **السؤال الثالث — اختبر فهمك**

افترض أن عندك Order بالرقم `1001`، والـ Publisher أرسل Event إلى Kafka بنجاح، لكن قبل تحديث `published_at` في Outbox Table حصل Crash.

بعد Restart، الـ Publisher وجد أن الحدث لم يتم تعليمه بأنه Published.

**ماذا تتوقع أن يحدث؟ وكيف تمنع أن يؤدي ذلك إلى تنفيذ نفس العملية مرتين عند Consumer؟**

عاوزك تجاوب من فهمك، مش مجرد تعريف `Idempotency`.