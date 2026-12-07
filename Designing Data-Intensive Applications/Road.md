كتاب **Designing Data-Intensive Applications (DDIA)** لـ Martin Kleppmann من أهم الكتب اللي أنصحك تدخلها في مسارك. وبصراحة، لو هدفك تتحول من DevOps Engineer إلى **Systems Engineer فاهم الأنظمة من الداخل**، فالكتاب ده أهم من إنك تشاهد عشرات ساعات System Design Interviews.

![Just got my copy of DDIA, 2nd edition by Martin Kleppmann - one of the best books if your interests lie anywhere near distributed systems.
Proud to see SoftwareMill among the acknowledgments! Even… | Adam Warski](https://images.openai.com/static-rsc-4/sxB5Cur_rkRrOH6zXsTVyLvNrVfhDOLFfGd8_Si2-i7AHvc9xEebO4yBd7VeoAoLX5dFb7-Z346u6qVPx1kmoJVJ47fy2S6kmbMbNVvW0cQm_CaH77Ii9yLRPvxFK1J2dK-bMPEiAiN2SFRGN61RVEv8kaHfQ9mZWJiuIJ1TMwE?purpose=inline)

**فكرته الأساسية:** إزاي تصمم أنظمة تتعامل مع كميات كبيرة من البيانات، وتكون Reliable وScalable وMaintainable، وإزاي تختار بين التقنيات المختلفة بناءً على Trade-offs حقيقية، مش لأنها تريند.

يعني بدل ما تحفظ إن Redis سريع أو Kafka للـ Messaging، تفهم:

- ليه Redis مناسب لمشكلة معينة ومش مناسب لمشكلة تانية؟
    
- إيه اللي بيحصل لما Database تتوزع على أكثر من Node؟
    
- إزاي Replication وConsistency بيأثروا على النظام؟
    
- ليه Distributed Systems ممكن تفشل حتى لو كل Server شغال؟
    
- إزاي تصمم نظام يتحمل الأعطال من غير ما تفقد البيانات؟
    

وده بالضبط النوع من الفهم اللي هيفرق معاك في شغل Production.

## **1. الكتاب بيغطي إيه؟**

الكتاب مش كتاب Database Administration، ومش كتاب Backend Programming. هو كتاب عن **Data Systems Architecture**، وبيشرح الأسس اللي بتقوم عليها أنظمة زي PostgreSQL وRedis وKafka وDistributed Databases.

الطبعة الثانية، الصادرة في فبراير 2026، من تأليف Martin Kleppmann وChris Riccomini، وعدد صفحاتها حوالي 672 صفحة، ومستواها Intermediate إلى Advanced.

![](https://www.google.com/s2/favicons?domain=https://www.oreilly.com&sz=32)

oreilly.com+1

وده تقسيم موضوعاته:

|الفصل|الموضوع|أهميته لمسارك|
|---|---|---|
|1|Trade-offs in Data Systems|10/10|
|2|Nonfunctional Requirements|10/10|
|3|Data Models & Query Languages|8/10|
|4|Storage & Retrieval|10/10|
|5|Encoding & Evolution|9/10|
|6|Replication|10/10|
|7|Sharding|9/10|
|8|Transactions|10/10|
|9|Trouble with Distributed Systems|10/10|
|10|Consistency & Consensus|10/10|
|11|Batch Processing|7/10|
|12|Stream Processing|9/10|
|13|Philosophy of Streaming Systems|8/10|
|14|Doing the Right Thing|6/10|

التقسيم ده وفق فهرس الطبعة الثانية.

![](https://www.google.com/s2/favicons?domain=https://www.oreilly.com&sz=32)

oreilly.com+1

## **2. إيه اللي هتتعلمه منه فعلياً؟**

خليني أربطه بالتقنيات اللي بتتعامل معاها.

![PostgreSQL Indexes and MVCC: How Queries Stay Fast and Consistent | by Vedant Thakkar | Medium](https://images.openai.com/static-rsc-4/OoSiiqk9Hit-YEtbyDCYOdtPrzV6T-SBY9oaTgAbC16Q_k8O4GqUBVTXBbBpe7boAhYooY0-gYSa7Le-zadz6pfipCDe_piU3hORrMXnjKQ-bP1blkx0nUjHF3kWWsq-f2DW3oUPJr4w92Mwn05WfEllRGcMb8RaxB-vgPhsvuc?purpose=inline)

**أولاً: Database Internals**

هتفهم:

- B-Trees وLSM-Trees.
    
- Indexing وQuery Performance.
    
- Transactions وACID.
    
- Replication وDatabase Scaling.
    

**النتيجة:** مش مجرد تعرف تشغل PostgreSQL، لكن تفهم ليه بيبطأ وإزاي تشخص مشاكله.

![Strong vs Eventual Consistency in Distributed Systems](https://images.openai.com/static-rsc-4/mBms6O5NqNYpqmETA0pn8ItPcPbXFE5t3tQG8l9vlmvN9b95MRZLaA2KkRQd9OH38D8ZdwcRPm9LhqDJjp4IFyjtlzvAbZOgsnB3Weuv4BPxAVUjLCuhP8U8MDUMt57spNK4ckIznco28NQVxC8ObppZhEcorRiMTXd4lvT_ePQ?purpose=inline)

**ثانياً: Distributed Systems**

هتفهم:

- Network Partitions.
    
- Partial Failures.
    
- Replication Lag.
    
- Consistency Models.
    
- Consensus Algorithms.
    

**النتيجة:** تفهم ليه وجود 3 Servers مش معناه تلقائياً إن النظام أكثر اعتمادية.

![Kafka’s Role in MLOps: Scalable and Reliable Data Streams | by Neel Shah | Medium](https://images.openai.com/static-rsc-4/KZleiHnVaOSO5rJPP986Y5zMGocYAJgGNCYU54Zm_YVN4KBjc6YZtmn2CHP0BZVnXbWpQKA9OV2Q7Fy2r1lcOiH8VYznvVnKAz0x_39uZs6DMTfPHeZZrcMzxL5nqs3A2cbDQb6CtTmNw7lmifJVH2aKaQyHWcbtplQALb57bkg?purpose=inline)

**ثالثاً: Messaging & Streaming**

هتفهم:

- Message Brokers.
    
- Event Streams.
    
- Log-Based Architecture.
    
- Change Data Capture.
    
- Batch vs Stream Processing.
    

**النتيجة:** تفهم استخدام Kafka وRabbitMQ والـ asynchronous processing، ومتى تحتاج كل واحد.

![Database Sharding in System Design - DEV Community](https://images.openai.com/static-rsc-4/8kImI20T4yRSAuMz40KeEgXPLPPGxKXnM7S2NatTfuCBCzpOVLK-1RgdW2drGBxFIPjLoCv6yx8iuCvjTsarymLTnNmh8x1ZgRqA7Af8R30Sz87Xy_oETjEOuEkZu8B1sUmcCS3hOy8o6shFdEHApGP8tT9NCUcc7lIs1G5SMrI?purpose=inline)

**رابعاً: Scalability & Reliability**

هتفهم:

- Horizontal Scaling.
    
- Sharding.
    
- Fault Tolerance.
    
- High Availability.
    
- Latency وThroughput.
    

**النتيجة:** تقدر تفكر في تصميم بنية تتحمل زيادة المستخدمين وفشل بعض مكوناتها.

## **3. هل الكتاب مناسب لمستواك الحالي؟**

تقييمي:

# **9.5/10**

**مدى ملاءمة الكتاب لهدف Systems Engineer**

تقدير شخصي بناءً على المسار المهني الذي تستهدفه، وليس تقييماً رسمياً للكتاب.

- DevOps Engineer: ممتاز.
    
- Senior DevOps Engineer: ممتاز.
    
- SRE: ممتاز جداً.
    
- Cloud / Platform Engineer: ممتاز جداً.
    
- Distributed Systems Engineer: أساس قوي، لكنه لا يغني عن التطبيق والتعمق البرمجي.
    

لكن عندي ملاحظة مهمة: الكتاب مش سهل، وبعض الفصول محتاجة أساسيات في:

- Operating Systems.
    
- Networking.
    
- SQL وDatabase Fundamentals.
    
- Programming وConcurrency.
    

وده سبب إضافي إن دراسة Berkeley CS162 بالتوازي معاه اختيار جيد.

## **4. أدرس الكتاب إزاي؟**

مش أنصحك تقرأه من الغلاف للغلاف بنفس العمق. الأفضل تقرأه على مراحل.

**المرحلة الأولى — الأساسيات**

أولوية قصوى

- Chapter 1: Trade-Offs in Data Systems Architecture
    
- Chapter 2: Defining Nonfunctional Requirements
    
- Chapter 4: Storage and Retrieval
    
- Chapter 8: Transactions
    

الهدف: تفهم تصميم الأنظمة وقواعد البيانات والأداء.

**المرحلة الثانية — Distributed Systems**

أولوية قصوى

- Chapter 6: Replication
    
- Chapter 7: Sharding
    
- Chapter 9: The Trouble with Distributed Systems
    
- Chapter 10: Consistency and Consensus
    

الهدف: تفهم المشاكل الحقيقية للأنظمة الموزعة.

**المرحلة الثالثة — Data Infrastructure**

مهمة جداً

- Chapter 3: Data Models and Query Languages
    
- Chapter 5: Encoding and Evolution
    
- Chapter 12: Stream Processing
    
- Chapter 13: A Philosophy of Streaming Systems
    

الهدف: تفهم تصميم Data Pipelines والـ Messaging والـ Event-Driven Architecture.

**المرحلة الرابعة — استكمال الصورة**

- Chapter 11: Batch Processing
    
- Chapter 14: Doing the Right Thing
    

اقرأهم بعد الانتهاء من الأولويات الأساسية.

## **5. التطبيق العملي على Customer Portal**

هنا الجزء الأهم: متحولش قراءة الكتاب إلى مجرد Notes.

كل مجموعة فصول لازم تنتج عنها تجربة عملية.

|موضوع الكتاب|التطبيق العملي|
|---|---|
|Storage & Retrieval|اختبر PostgreSQL Indexes وQuery Plans|
|Transactions|اختبر Concurrent Updates|
|Replication|أنشئ PostgreSQL Primary/Replica Lab|
|Sharding|اعمل محاكاة لتقسيم البيانات|
|Distributed Systems|اختبر Network Failure وTimeouts|
|Consistency|قارن بين بيانات Redis وPostgreSQL|
|Stream Processing|ابنِ Background Job Processing باستخدام Message Broker|

مثلاً، تخيل عندك Flask Application عليها 10,000 مستخدم:

- PostgreSQL هي الـ Source of Truth.
    
- Redis للـ Caching.
    
- Nginx لتوزيع الطلبات.
    
- Workers لمعالجة المهام في الخلفية.
    
- Prometheus لمراقبة الأداء.
    

ثم اسأل نفسك:

1. ماذا يحدث لو PostgreSQL أصبحت بطيئة؟
    
2. ماذا يحدث لو Redis توقفت؟
    
3. ماذا يحدث لو Worker استقبل نفس الرسالة مرتين؟
    
4. كيف تمنع فقدان البيانات؟
    
5. كيف تتعامل مع Replication Lag؟
    
6. كيف تكتشف أن النظام بدأ يفقد قدرته على تحمل الضغط؟
    

دي أسئلة الكتاب بيدربك على التفكير فيها.

## **6. هل أحتاج الطبعة الأولى أم الثانية؟**

![Designing Data-Intensive Applications (English, Martin Kleppmann, 2017) - Galaxus](https://images.openai.com/static-rsc-4/N-VE5_Bhk3Ihc9Lz2W2sCSoBbQqZL3ZgG401VBbqIUqNFDYiKdRwUin92C73Gry6v7bQz6tMhkviyb_pKSn1_LRLYLOrf3Y03bNdfkHKUutFvWY4vBdulPSC0S-1yFE4zDhLcGULjg5QE-KJKF87D3uChuVzIr7XjSHwX6auf98?purpose=inline)

**First Edition — 2017**

مرجع قوي جداً، وما زال مفيداً. فيه 12 فصلاً، ويغطي الأسس الكلاسيكية للأنظمة الموزعة وقواعد البيانات.

[الطبعة الأولى على O'Reilly](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/cover.html?utm_source=chatgpt.com)

![Designing Data-intensive Applications: The Big Ideas Behind Reliable, Scalable, And Maintainable Systems Book By Martin Kleppmann,chris Riccomini, ('tp') | Indigo](https://images.openai.com/static-rsc-4/pYUhGQSD7l84RnjoDGphgCl9WcoEzdQM_qD-Qdk0MnYrQI5z-nymSAjq9BIjzoD4db_iCF9xdckzvQFt_0xwKWA3mn0QnjvkyP8wdolv_it9gDi7aLycsa7FYAIWACMYXb6MAQf5DcxuHfW3zM7-SCj6J-Y8SqKnTpQc2gjhogg?purpose=inline)

**Second Edition — 2026**

أحدث، وفيها 14 فصلاً، مع تحديثات لموضوعات Cloud-Native Architecture والأنظمة الحديثة وStreaming.

اختياري المفضل لو هتبدأ من الصفر

[الطبعة الثانية على O'Reilly](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/?st_source=ai_overview&utm_source=chatgpt.com)

## **7. مكانه في خطة دراستك**

أنا شايف إنك تستخدم المصادر دي بأدوار مختلفة:

|المصدر|دوره|
|---|---|
|Berkeley CS162|فهم Computer Systems وOS|
|DDIA|فهم Data Systems وDistributed Systems|
|System Design Videos|بناء Architecture والتفكير في التصميم|
|AWS SAA|فهم Cloud Services وArchitecture|
|Kubernetes|تشغيل وإدارة الأنظمة الموزعة|
|Terraform|بناء وإدارة Infrastructure|

**تقديري للوقت:** خصص له 3 ساعات أسبوعياً لمدة 4–6 شهور، مع التطبيق العملي. مش مطلوب تخلصه بسرعة.

## **خلاصة رأيي**

لو هختار كتاب واحد ينقلك من مجرد تشغيل Infrastructure إلى فهم الأنظمة اللي بتشغلها، هيكون DDIA.

لكن عايز أتأكد من حاجة واحدة قبل ما نحدد خطة القراءة:

**هل النسخة اللي عندك من الكتاب هي First Edition (2017) ولا Second Edition (2026)؟** لأن ترتيب الفصول والموضوعات مختلف، وعايز أبني لك خطة قراءة دقيقة حسب نسختك.

ايه الاختلافات بين الطبعيتن

الفرق بين الطبعتين أكبر من مجرد تحديث أمثلة أو إضافة فصول. **الطبعة الثانية من DDIA هي مراجعة واسعة للكتاب، مع الحفاظ على نفس الفلسفة الأساسية، لكن تحديث المحتوى لواقع الأنظمة الحديثة في 2026.**

والأهم بالنسبة لمسارك: الطبعة الثانية أصبحت أكثر ارتباطاً بالـ Cloud-Native Architecture والأنظمة التي تعمل على نطاق واسع في Cloud، بينما الطبعة الأولى تظل قوية جداً في الأساسيات.

## **1. مقارنة سريعة**

|العنصر|الطبعة الأولى|الطبعة الثانية|
|---|---|---|
|سنة النشر|2017|فبراير 2026|
|المؤلفون|Martin Kleppmann|Martin Kleppmann وChris Riccomini|
|عدد الفصول|12|14|
|عدد الصفحات|حوالي 600|672|
|المحتوى|أساسيات Data Systems|مراجعة وتوسيع وتحديث شامل|
|التركيز|Databases وDistributed Systems|الأساسيات + Cloud-Native + أنظمة حديثة|

![](https://www.google.com/s2/favicons?domain=https://www.oreilly.com&sz=32)

oreilly.com+2

## **2. أهم الاختلافات في المحتوى**

### **أ. Cloud-Native Architecture أصبح جزءاً أساسياً**

الطبعة الأولى صدرت في وقت كان فيه Cloud موجوداً بالفعل، لكن طريقة بناء Data Systems وقتها كانت مختلفة عن النهارده.

الطبعة الثانية أضافت تغطية أوضح لموضوعات مثل:

- Cloud vs Self-Hosting.
    
- Managed Cloud Services.
    
- Cloud-Native Data Systems.
    
- استخدام Object Storage بدلاً من الاعتماد على Local Disks.
    
- تشغيل قواعد البيانات في بيئات Cloud وEdge وOn-Premises.
    

**وده تغيير مهم جداً بالنسبة لك**؛ لأنك بتدرس AWS وTerraform وKubernetes، وهتقدر تربط تصميم قواعد البيانات بالـ Infrastructure اللي بتديرها.

![](https://www.google.com/s2/favicons?domain=https://www.scylladb.com&sz=32)

ScyllaDB+1

### **ب. تحديث موضوعات Storage Engines**

الأساسيات القديمة ما زالت موجودة، مثل:

- B-Trees.
    
- LSM-Trees.
    
- Log-Structured Storage.
    
- Indexing.
    
- Full-Text Search.
    

لكن الطبعة الثانية توسعت في موضوعات أحدث، منها:

- Vector Indexes.
    
- Vector Embeddings.
    
- البحث الدلالي Semantic Search.
    
- تطورات أنظمة التخزين والتحليل.
    

وده مرتبط بتطور أنظمة AI وData Processing.

![](https://www.google.com/s2/favicons?domain=https://dokumen.pub&sz=32)

dokumen.pub+1

### **ج. إضافات في Data Processing**

الطبعة الثانية توسعت في موضوعات مثل:

- DataFrames وMatrices.
    
- GraphQL.
    
- Event Sourcing وCQRS.
    
- Sync Engines.
    
- Local-First Software.
    
- Workflow Engines وDurable Execution.
    
- Formal Methods وRandomized Testing.
    

بعض هذه الموضوعات لم تكن موجودة بنفس الصورة أو العمق في الطبعة الأولى.

![](https://www.google.com/s2/favicons?domain=https://dokumen.pub&sz=32)

dokumen.pub+1

### **د. تحديث النظرة إلى Distributed Systems**

المفاهيم الأساسية مثل Replication وSharding وTransactions وConsistency وConsensus ما زالت موجودة في الطبعتين.

لكن الثانية أعادت صياغة وتحديث أجزاء كبيرة من الشرح والأمثلة، وربطتها بالتقنيات والأنماط المعاصرة.

يعني مش هتلاقي إن الطبعة الأولى أصبحت عديمة القيمة؛ بالعكس، المبادئ الأساسية فيها ما زالت مهمة.

![](https://www.google.com/s2/favicons?domain=https://www.scylladb.com&sz=32)

ScyllaDB+1

### **هـ. إضافة موضوع المسؤولية والأخلاقيات**

الطبعة الثانية أضافت فصلاً كاملاً بعنوان:

**Doing the Right Thing**

ويتناول:

- Privacy.
    
- Data Protection.
    
- Bias and Discrimination.
    
- Accountability.
    
- Surveillance.
    
- Responsible Use of Data.
    

وده توسع مهم في فهم مسؤولية تصميم الأنظمة التي تتعامل مع بيانات المستخدمين.

![](https://www.google.com/s2/favicons?domain=https://www.oreilly.com&sz=32)

oreilly.com+1

## **3. هل ترتيب الفصول اتغير؟**

نعم، ودي نقطة مهمة جداً لو بتستخدم خطة دراسة موجودة على الإنترنت.

**الطبعة الأولى — 12 فصلاً**

الهيكل الأصلي

1. Reliable, Scalable, and Maintainable Applications
    
2. Data Models and Query Languages
    
3. Storage and Retrieval
    
4. Encoding and Evolution
    
5. Replication
    
6. Partitioning
    
7. Transactions
    
8. The Trouble with Distributed Systems
    
9. Consistency and Consensus
    
10. Batch Processing
    
11. Stream Processing
    
12. The Future of Data Systems
    
    **الطبعة الثانية — 14 فصلاً**
    

الهيكل الجديد

1. Trade-Offs in Data Systems Architecture
    
2. Defining Nonfunctional Requirements
    
3. Data Models and Query Languages
    
4. Storage and Retrieval
    
5. Encoding and Evolution
    
6. Replication
    
7. Sharding
    
8. Transactions
    
9. The Trouble with Distributed Systems
    
10. Consistency and Consensus
    
11. Batch Processing
    
12. Stream Processing
    
13. A Philosophy of Streaming Systems
    
14. Doing the Right Thing
    
    الفهرس الرسمي للطبعة الثانية: [O'Reilly – Table of Contents](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/?utm_source=chatgpt.com)
    

لاحظ إن الفصل الأول القديم اتوسع واتقسم بصورة مختلفة، وأرقام الفصول بعد كده اتحركت. لذلك لا تعتمد على رقم الفصل في أي خطة قديمة؛ اعتمد على اسم الموضوع.

## **4. هل تستحق الطبعة الثانية فرق السعر؟**

رأيي:

|حالتك|اختياري|
|---|---|
|عندك الطبعة الأولى بالفعل|استمر فيها|
|هتشتري الكتاب لأول مرة|الطبعة الثانية|
|عايز تدرس Cloud-Native Systems|الثانية|
|عايز تفهم أساسيات Distributed Systems|الاثنتان ممتازتان|
|بتدرس AI Data Infrastructure|الثانية|

## **5. قراري بالنسبة لمسارك**

أرشح الطبعة الثانية

لأنك مش بتدرس الكتاب لمجرد فهم قواعد البيانات، أنت بتبني مسار يجمع بين:

- Computer Systems.
    
- Distributed Systems.
    
- System Design.
    
- Cloud Infrastructure.
    
- Platform Engineering.
    
- Reliability Engineering.
    

والطبعة الثانية أكثر ملاءمة لهذا المزيج.

لكن عندي نصيحة: **ما تستناش تخلص CS162 أو Kubernetes عشان تبدأ DDIA.** ابدأ بالتوازي، ولو واجهت مفهوماً صعباً مثل Concurrency أو TCP أو Memory، ارجع لأساسياته أولاً.

ولو عندك الطبعة الأولى، لا تشتري الثانية لمجرد التحديث؛ تقدر تتعلم معظم المبادئ الجوهرية منها، وتستكمل التطورات الحديثة من مصادر متخصصة.

للاطلاع على مقدمة الطبعة الثانية وما تغير فيها، ده رابط الناشر الرسمي:

[What's New in the Second Edition – O'Reilly](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/preface01.html?utm_source=chatgpt.com).