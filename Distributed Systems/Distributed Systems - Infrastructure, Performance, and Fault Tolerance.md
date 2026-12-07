
[MIT 6.824 Distributed Systems (Spring 2020) - youtube playlist](https://www.youtube.com/playlist?list=PLrw6a1wE39_tb2fErI4-WkMbsvGQk9_UB)
[6.5840: Distributed Systems - Spring 2026](https://pdos.csail.mit.edu/6.824/)
[Schedule: Spring 2026](https://pdos.csail.mit.edu/6.824/schedule.html)
[# Journey to MIT 6.824 - Lab 1 MapReduce](https://medium.com/codex/journey-to-mit-6-824-lab-1-mapreduce-ebe58800ef9e)
[# MIT 6.824: Lectures 6 & 7 - Fault Tolerance(Raft)](https://timilearning.com/posts/mit-6.824/lecture-6-7-fault-tolerance-raft/)

This **MIT lecture transcript** provides a foundational overview of **distributed systems**, defining them as collections of networked computers working together on a unified task. The text details why developers build these systems, specifically focusing on **high-performance parallelism, fault tolerance, and physical distribution**. Professor Robert Morris explains that while distributed systems are powerful, they are difficult to construct due to **concurrency issues, partial failures, and performance bottlenecks**. A significant portion of the lecture introduces **MapReduce**, a programming framework designed to handle massive data computations by simplifying how work is split and reorganized across thousands of servers. The source also discusses critical architectural trade-offs regarding **network bandwidth, data locality, and consistency models**. Ultimately, the material serves as an introduction to a course where students learn to build **scalable infrastructure** that hides the complexity of distribution from application programmers.


---


[Q]
ما الكتب و المراجع التى يعتمد عليها الكورس؟

[A]
يعتمد هذا الكورس بشكل أساسي على **الأوراق البحثية (Research Papers)** بدلاً من كتاب دراسي تقليدي واحد،. وفيما يلي تفصيل للمراجع والمواد التي يعتمد عليها:

- **الأوراق البحثية:** يخصص الكورس ورقة بحثية للقراءة لكل محاضرة تقريباً. وتتنوع هذه الأوراق بين:
    - **أوراق بحثية كلاسيكية:** مثل ورقة بحثية حول نظام **MapReduce**، والتي تُعد أساساً للعديد من الأعمال الأكاديمية والواقعية.
    - **أوراق بحثية حديثة:** تتناول أحدث الأبحاث وما يركز عليه الباحثون في الوقت الحالي.
    - **دراسات حالة (Case Studies):** يعتمد جزء كبير من المحاضرات على دراسة أوراق بحثية أكاديمية أو أوراق كتبها متخصصون في الصناعة تصف حلولاً واقعية لمشكلات معقدة.
- **الامتحانات السابقة:** يُنصح الطلاب بمراجعة امتحانات وحلول قديمة تعود إلى **20 عاماً** مضت، حيث يساعد ذلك في فهم نوعية الأسئلة التي يطرحها الأستاذ، خاصة وأن الأسئلة غالباً ما تتكرر حول الأوراق البحثية نفسها.
- **الموقع الإلكتروني للكورس:** يُعد المرجع الأساسي للحصول على جدول المحاضرات، وتكليفات المختبرات (Labs)، وروابط الأوراق البحثية.
- **منصة Piazza:** تُستخدم كصفحة تفاعلية لطرح الأسئلة والحصول على إجابات من طاقم التدريس (المحاضر والمساعدين).

ويشدد المحاضر على أهمية **قراءة الأوراق البحثية قبل الحضور للمحاضرة**، لأن المحاضرات تركز على تحليل محتوى هذه الأوراق ولا تكتفي بشرحها فقط.

---

[Q]
ماذا يمكن ان استفيد من هذه المحاضرات كمهندس devops ؟

[A]

بصفتك مهندس **DevOps**، توفر لك هذه المحاضرات فهماً عميقاً للبنية التحتية والأنظمة الموزعة التي تشكل صلب عملك اليومي. إليك أهم الفوائد التي ستجنيها:

1. فهم متقدم للبنية التحتية (Infrastructure)

يركز الكورس بشكل أساسي على **البنية التحتية للتطبيقات**، وتحديداً في مجالات التخزين (Storage)، الاتصالات (Communication)، والحوسبة (Computation). ستتعلم كيفية بناء واجهات تخفي الطبيعة المعقدة للأنظمة الموزعة لتظهر كأنظمة بسيطة للمبرمجين، وهو جوهر عمل الـ DevOps في توفير بيئات مستقرة وسهلة الاستخدام.

2. إتقان استراتيجيات تحمل الأخطاء (Fault Tolerance)

تعد إدارة الفشل جزءاً لا يتجزأ من عمل المهندس، وهذه المحاضرات تشرح كيفية:

- **إخفاء الفشل (Masking Failures):** بناء أنظمة تستمر في العمل رغم تعطل بعض أجزائها.
- **التفرقة بين التوافرية (Availability) والقدرة على الاسترداد (Recoverability):** فهم متى يظل النظام يعمل تحت ضغط الأخطاء ومتى يتوقف ليتم إصلاحه دون فقدان البيانات.
- **النسخ الاحتياطي المتزامن (Replication):** استخدام تقنيات مثل **Raft** لإدارة نسخ البيانات وضمان اتساقها في حال تعطل الخوادم.

3. تحقيق القابلية للتوسع (Scalability) والأداء

كثير من مهام الـ DevOps تتعلق بحل مشكلات الاختناق (Bottlenecks). ستتعلم من خلال الكورس:

- **السرعة القابلة للتوسع (Scalable Speed-up):** كيف يؤدي إضافة المزيد من الأجهزة (Resources) إلى زيادة الأداء بشكل متناسب.
- **تحديد الاختناقات:** فهم كيف يمكن أن ينتقل الاختناق من خوادم الويب إلى قاعدة البيانات، وكيفية إعادة التصميم لتجاوز ذلك.
- **أداء الشبكات:** دراسة تأثير سعة الشبكة في مراكز البيانات على أداء الأنظمة، كما في حالة MapReduce.

4. التعامل مع الأنظمة والتقنيات الحديثة

تستعرض المحاضرات دراسات حالة (Case Studies) لتقنيات واقعية تستخدمها كبرى الشركات، مثل:

- **نظم الملفات الموزعة:** مثل **GFS** (Google File System).
- **معالجة البيانات الضخمة:** مثل **MapReduce** و **Spark**.
- **خدمات التنسيق وقواعد البيانات:** مثل **Zookeeper**، **Spanner**، و **Memcached**.

5. مهارات عملية في بناء الأنظمة المعقدة

من خلال المختبرات (Labs)، ستكتسب خبرة عملية في:

- بناء **خادم مفتاح-قيمة (Key-Value Server)** يتميز بتحمل الأخطاء.
- تطبيق تقنية **Sharding** لتقسيم البيانات عبر مجموعات من الخوادم لتحسين الأداء المتوازي.
- **تصحيح الأخطاء (Debugging):** التعامل مع الأخطاء المعقدة المرتبطة بالتزامن (Concurrency) والتواصل بين الأنظمة، وهو ما ينمي مهارات حل المشكلات التقنية الصعبة.

باختصار، هذا الكورس سينقلك من مرحلة "تشغيل" الأدوات إلى مرحلة "فهم الهندسة" التي بنيت عليها تلك الأدوات، مما يجعلك أقدر على تصميم وإدارة بنية تحتية قوية وفعالة.

----
[Q]
اليست هذه الامور للمطورين؟

[A]

في الحقيقة، يوضح المحاضر أن هناك **انقساماً في الرؤية** بين ما يراه "المطور" وما يراه "مهندس البنية التحتية" (الذي يتقاطع دوره بشكل كبير مع مهندس الـ DevOps):

- **رؤية المطور (الأبليكيشن):** هدف الكورس هو بناء واجهات برمجية (Abstractions) **تُخفي التعقيد** عن المطور. فالمطور يكتب فقط الكود الأساسي (مثل دالتي Map و Reduce) دون الحاجة لأن يكون خبيراً في الأنظمة الموزعة أو يقلق بشأن كيفية توزيع البيانات أو التعامل مع الأعطال [30، 31].
- **رؤية مهندس البنية التحتية (Infrastructure):** هذا هو جوهر الكورس؛ حيث يركز على **بناء وإدارة الإطار العملي (Framework)** الذي يعمل عليه كود المطور. فبينما يكتب المطور كوداً بسيطاً، يكون مهندس البنية التحتية مسؤولاً عن:
    - **إدارة آلاف الخوادم:** التعامل مع حقيقة أن نظاماً يضم 1000 خادم سيشهد أعطالاً يومية في الأجهزة أو الكابلات أو الشبكة [18، 19].
    - **حل اختناقات الشبكة:** مثل التعامل مع محدودية سرعة الشبكة في مراكز البيانات (مثل bottleneck الـ 50 ميجابت لكل جهاز) وضمان عدم تأثيرها على الأداء.
    - **تنسيق العمل (Master/Worker):** إدارة الخادم الرئيسي (Master) الذي يوزع المهام على مئات الخوادم الأخرى ويراقب تنفيذها.
    - **النسخ المتماثل (Replication):** ضمان وجود نسخ احتياطية متزامنة من البيانات بحيث إذا تعطل خادم، ينتقل العمل لآخر دون أن يشعر المطور أو المستخدم النهائي [22، 24].

**لماذا تهمك هذه الأمور كمهندس DevOps؟** المحاضر يذكر أن الهدف من هذه الأنظمة الموزعة هو توفير **تخزين وحوسبة واتصالات** تتسم بالموثوقية العالية. وبصفتك مهندس DevOps، أنت الشخص الذي يقوم بـ:

1. **تحقيق القابلية للتوسع (Scalability):** تحويل النظام من خادم واحد إلى آلاف الخوادم للحصول على أداء أعلى بمجرد إضافة أجهزة جديدة [15، 16].
2. **إدارة "إخفاء الفشل" (Masking Failures):** بناء بنية تحتية تُخفي الأعطال عن المبرمجين حتى لا يضطر كل مطور لكتابة حلول معقدة للأعطال في كل تطبيق يطوره.
3. **التعامل مع الأنظمة الواقعية:** الكورس يدرس حالات من شركات كبرى مثل **Google** (نظام GFS و MapReduce) و **Facebook** (نظام Memcached)، وهي أنظمة تقع في صلب عمل المهندسين المسؤولين عن استقرار المواقع الكبرى [29، 45].

لذا، بينما يستخدم المطور هذه الأدوات، فإن الكورس يعلمك **كيفية بناء وإدارة المحرك** الذي يجعل هذه الأدوات تعمل بكفاءة وموثوقية في بيئة إنتاج حقيقية [41، 13].


---
---
![IMG-20260530215936511](../../Attachment/IMG-20260530215936511.png)
### ليه هذا الكورس تحديدًا مهم لك كـ DevOps؟

معظم DevOps engineers يستخدمون أدوات زي Kubernetes وetcd وKafka وRedis يوميًا دون أن يعرفوا المبادئ اللي بُنيت عليها. هذا الكورس هو الفرق بين شخص "يشغّل الأدوات" وشخص "يفهم ليه الأدوات بتتصرف كده."

---

### أعمق نقاط الاستفادة

**Raft Consensus (المحاضرات 6-7) — الأهم على الإطلاق**

كـ DevOps، etcd هو قلب Kubernetes. كل state في الكلاستر مخزّن فيه. لما فيه split-brain أو etcd quorum يتكسر، الكلاستر كله بيتوقف. بعد ما تدرس Raft هتفهم تحديدًا ليه etcd يحتاج عدد فردي من الـ nodes (3 أو 5)، وليه اثنين بيكونوا أخطر من واحد، وكيف تعمل leader election أثناء node failure. هتقرأ etcd logs وتفهم جملة "lost quorum" فورًا بدل ما تتحير.

**ZooKeeper (المحاضرة 9) — فهم Kafka من الجذر**

Kafka اتبنى أصلًا على ZooKeeper للـ coordination. حتى بعد KRaft (اللي بيحل محل ZooKeeper)، فهمك لـ ZooKeeper هيخليك تفهم ليه Kafka brokers بيتفاوضوا على partition leadership بالطريقة دي، وليه consumer group rebalancing بيحصل في اللحظات دي بالذات.

**Cache Consistency — Memcached at Facebook (المحاضرة 16)**

الـ paper ده بيشرح كيف Facebook اكتشفت أن أبسط cache invalidation strategy ممكن تكسر consistency في scale كبير. هتطبق اللي فيه مباشرة على كل Redis cluster بتصممه — فهم متى تستخدم write-through vs write-behind، وكيف تحمي نفسك من thundering herd وcache stampede.

**Distributed Transactions / 2PC (المحاضرة 11)**

كـ DevOps بتعمل database migrations على production بـ zero downtime. لما تفهم Two-Phase Commit وليه بيتعطل في network partitions، هتفهم ليه Saga pattern ظهر كبديل، وهتصمم rollback strategies أذكى. فهمك لـ distributed locks هيتحسن جذريًا.

**GFS → فهم Object Storage من الداخل**

ورا كل S3 bucket فيه مبادئ GFS — chunk servers، master node، replication factor. لما تقرأ عن consistency model في S3 (eventual consistency قديمًا، strong consistency دلوقتي)، هتفهم التغيير ده بشكل أعمق.

**AWS Lambda Internals (المحاضرة 17)**

Marc Brooker من AWS بنفسه بيحاضر عن كيف Lambda بتشتغل من الجوه. هتفهم cold starts من منظور systems، وكيف container snapshotting بيشتغل، وليه VPC-attached Lambdas أبطأ.

---

### استراتيجية الدراسة العملية المقترحة

ما تقراش الكورس كلمة كلمة. خد الـ papers وافتح أداة DevOps بتعرفها بجانبها. مثلًا، وانت بتقرأ Raft paper افتح etcd documentation وشوف كيف الـ terms بتتطابق. وانت بتقرأ GFS اعمل grep في Kubernetes source code على كلمة "chunk". الربط الفوري هو اللي بيخلي المعلومة تثبت.

المحاضرات الأكثر أولوية ليك بالترتيب: Raft (6-7) ← ZooKeeper (9) ← Memcached/Facebook (16) ← Distributed Transactions (11) ← GFS (3) ← Lambda (17).


---
---


[Q]
انا لسا فى بداية طريقى وانت تعرف عنى معلومات انا بستهدف انى اجهز نفسى لوظيفة mid-level devops وانت اقترحت عليا خطة للتحضير فى محداثة سابقة فهل انا احتاج هذا الكورس الان؟ ومتى ساحتاجه؟

[A]
**الإجابة المباشرة: لأ، مش محتاجه دلوقتي.**

MIT 6.824 هو كورس لفهم _كيف تُبنى_ الأنظمة الموزعة من الداخل — Raft من الصفر، ZooKeeper من الصفر، كل ده بـ Go. ده مستوى مناسب لحد عنده سنتين+ تجربة عملية ومحتاج يفهم _ليه_ etcd بيتصرف كده لما بيصلحه في production.

أنت دلوقتي في مرحلة مختلفة تماماً.

---

**إيه اللي محتاجه دلوقتي بالضبط من الكورس ده؟**

لا شيء. الخطة اللي عندك بالفعل بتغطي كل اللي تحتاجه كـ mid-level. لما توصل للأسبوع 9 وتدرس Kubernetes، هتقرأ إن etcd بيستخدم Raft — وده كافي تماماً. مش محتاج تبني Raft بنفسك عشان تشغّل Kubernetes cluster.

---

**متى تيجي تحتاجه فعلاً؟**

في واحدة من الحالات دي:

بعد سنة+ شغل فعلي في production، لما تبدأ تواجه أسئلة زي "ليه etcd فقد الـ quorum في السيناريو ده بالذات؟" أو "ليه Kafka rebalancing بيأخد وقت طويل؟" — وتلاقي إن الـ documentation مش بتجاوبك. عندها الـ papers في 6.824 هتكون مفيدة جداً.

أو لو استهدفت شركات كبيرة زي Amazon أو Google أو Cloudflare اللي بتعمل system design interviews عميقة جداً.

---

**التركيز الصح دلوقتي:**

خطتك من الأسبوع 1 للأسبوع 16 محتاج تخلصها أولاً. ده هو الـ ROI الحقيقي ليك دلوقتي. كل ساعة تقضيها في 6.824 دلوقتي هي ساعة مأخوذة من Terraform أو Kubernetes أو Observability — اللي هو اللي هيوصّلك للوظيفة.

----
----
