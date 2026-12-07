الـ **System Design** مش مجرد موضوع ناقص من خطتك؛ هو في الحقيقة الإطار اللي بيربط كل المواضيع اللي بنتكلم فيها: REST API وRedis وPostgreSQL وNetworking وKubernetes وAWS.

وبصراحة، لازم نضيفه كمسار أساسي في خطتك لو هدفك النهائي **Systems Engineer / Senior DevOps / Platform Engineer**.

## **1. ما هو System Design؟**

هو القدرة على تصميم نظام برمجي أو بنية تحتية تحقق متطلبات معينة، مع مراعاة:

- Scalability: النظام يستوعب زيادة المستخدمين والطلبات.
    
- Availability: النظام يفضل متاحاً.
    
- Reliability: النظام يتصرف بشكل متوقع ويتعافى من الأعطال.
    
- Performance: زمن الاستجابة واستهلاك الموارد.
    
- Security: حماية البيانات والاتصالات.
    
- Maintainability: سهولة التطوير والتشغيل والصيانة.
    
- Cost Efficiency: تحقيق المتطلبات بتكلفة مناسبة.
    

مثلاً: لو طلب منك تصميم نظام يستوعب مليون مستخدم، مش كفاية تقول هنستخدم Kubernetes وRedis.

لازم تجاوب:

- إزاي المستخدم يوصل للنظام؟
    
- إزاي نوزع الـ Traffic؟
    
- هل نحتاج Cache؟
    
- إزاي نتعامل مع Database bottleneck؟
    
- إيه اللي يحصل لو Server وقع؟
    
- إزاي نمنع فقدان البيانات؟
    
- إزاي نراقب النظام؟
    
- إيه تكلفة التصميم ده؟
    

دي هي طبيعة System Design.

## **2. فين مكانه في خطتك؟**

أنا أقترح تقسيمه إلى 5 محاور متداخلة مع خطة Berkeley CS162 ودراسة Cloud/DevOps.


![](Attachments/Screenshot%202026-12-03%20at%202.50.58%20AM.png)

## **3. العلاقة بين System Design والتقنيات التي تتعلمها**

دي نقطة مهمة: كل تقنية بتدرسها لازم تفهم المشكلة الهندسية اللي بتحلها.

|Technology|مشكلة System Design التي تعالجها|
|---|---|
|REST API|Communication بين الأنظمة|
|Nginx|Reverse Proxy وLoad Balancing|
|Redis|Caching وShared State|
|PostgreSQL|Persistent Data وTransactions|
|RabbitMQ / Kafka|Asynchronous Communication|
|Docker|Application Packaging|
|Kubernetes|Orchestration وScaling|
|Helm|Reproducible Deployment|
|Terraform|Infrastructure Provisioning|
|Prometheus|Monitoring وMetrics|
|OpenTelemetry|Distributed Tracing|
|AWS|Cloud Infrastructure وManaged Services|

بالتالي، تعلم Redis مثلاً من غير فهم Caching Strategies يعتبر تعلم ناقص بالنسبة لهدفك.

## **4. ما أهم موضوعات System Design التي يجب أن تتعلمها؟**

أرتبها لك حسب الأولوية:

### **المستوى الأول: Fundamentals**

- Functional vs Non-functional Requirements.
    
- Latency vs Throughput.
    
- Vertical vs Horizontal Scaling.
    
- Load Balancing.
    
- Caching.
    
- Database Indexing.
    
- Database Replication.
    
- Database Partitioning.
    
- CDN.
    
- Reverse Proxy.
    

### **المستوى الثاني: Distributed Systems**

- CAP Theorem.
    
- Consistency Models.
    
- Eventual Consistency.
    
- Distributed Transactions.
    
- Message Queues.
    
- Pub/Sub.
    
- Service Discovery.
    
- Circuit Breaker.
    
- Retry with Exponential Backoff.
    
- Idempotency.
    
- Distributed Locks.
    

### **المستوى الثالث: Reliability & Production**

- High Availability.
    
- Fault Tolerance.
    
- Redundancy.
    
- Disaster Recovery.
    
- RTO / RPO.
    
- Failure Domains.
    
- Health Checks.
    
- SLI / SLO / SLA.
    
- Graceful Degradation.
    
- Chaos Engineering.
    

### **المستوى الرابع: Cloud Native Architecture**

- Microservices.
    
- Monolith vs Microservices.
    
- Container Orchestration.
    
- Kubernetes Architecture.
    
- Service Mesh.
    
- API Gateway.
    
- Autoscaling.
    
- Multi-AZ Architecture.
    
- Multi-Region Architecture.
    

## **5. System Design أهم من تعلم أدوات DevOps؟**

مش بديل عنها، لكن بيغير طريقة استخدامك لها.

مثلاً فيه فرق بين مهندسين:


![](Attachments/Screenshot%202026-12-03%20at%202.51.28%20AM.png)النوع الثاني لا يستغني عن الأدوات؛ هو يفهم لماذا يستخدمها، وما حدودها، وما البدائل.

## **6. مصادر دراسة أنصحك بها**

[🎧 Just finished listening to Designing Data-Intensive Applications by Martin Kleppmann on Audible — and it’s easily one of the most enlightening technical books I’ve gone through. This isn’t just a… | Bakri Bitar](https://images.openai.com/static-rsc-4/1XDZFcIR95HBKcqAApNE0LWktwoPXNfI4WOl086NqO78k8VixLOOCAonHU5MqnoY0o50w39JYvGvv4e0FulyCNbiBCzpqiEaixVLyKSsg04euJymQU4-ACuFSHGbFkoPazrcNZpDTwaIhXG_PDTXeJItlSfUN1gXblmBT0scKFQ?purpose=inline)

**Designing Data-Intensive Applications**

من أهم الكتب لفهم Distributed Systems وDatabases وReplication وConsistency.

مصدر أساسي للتعمق، وليس كتاباً سريعاً.

[الكتاب والموقع الرسمي](https://dataintensive.net/?utm_source=chatgpt.com)

[System Design Interview by Alex Xu | Duri Chitayat](https://images.openai.com/static-rsc-4/9xBpb2KvR198ZBYkk7jp4KKRLpft84d4ZolZqZRo856derH6C2c7bysftvU2OIwTj021lCP4k0cLUYV7Bn5nURZddhXl8wBY7Q6_CzvMwuPk9kcNMnx4IRFt82xC5jxrakgzQ2TVrH0elFA6rcSQto3GrhEszDNvlfKWtj8OvWk?purpose=inline)

**System Design Interview**

مناسب لتعلم طريقة تحليل وتصميم أنظمة مثل URL Shortener وNews Feed وChat System.

[الكتاب](https://www.amazon.com/dp/1736049119?utm_source=chatgpt.com)

[Site Reliability Engineering by Betsy Beyer | Duri Chitayat](https://images.openai.com/static-rsc-4/Icu_g_yVOmd2ZacyTFez5we_ZuxPspcgPdG22UL5M_MTCSkf2nIcDgHRDBURGIsTTCta2RtnQ8wmR0JDNEoJCDiuBsPPO80Y8_cGafCsesYKxIxN18QOQQBLyPQ2D3jPYjsAwwNBhoI_UWGMGYyCmwSiu5a0hinRJ16isnZF5SM?purpose=inline)

**Site Reliability Engineering**

يربط System Design بالتشغيل الفعلي والـ Reliability وMonitoring وIncident Management.

[قراءة مجانية من Google](https://sre.google/sre-book/table-of-contents/?utm_source=chatgpt.com)

[CS 162 — Spring 2026](https://images.openai.com/static-rsc-4/nRjlhn6tcz-vCETZmL8iIcnrQjfj2KI1S2qmQmdhsELvUYR-CBgbwGvxCdtj6AFzpFS5JII4surd8HWYszyAaVgmwFabtj0vqseC066zZVs7sZ2NgeV60YIAI0uR-g3n71_TtUX3FzK0oaXJg8D643TKcoQaK1krHI-86I8SOK8?purpose=inline)

**Berkeley CS162**

لفهم الأساس الذي تقوم عليه الأنظمة: Processes، Concurrency، Memory، Networking.

[الموقع الرسمي](https://cs162.org/?utm_source=chatgpt.com)

## **7. أضيفه إزاي لخطة الـ 16 أسبوع؟**

مش عايزك تبدأ خطة جديدة وتؤجل اللي بتذاكره. الأفضل نضيف System Design بشكل تدريجي.

|الفترة|System Design Topics|
|---|---|
|الأسابيع 1–2|Requirements, Latency, Throughput, Capacity|
|الأسابيع 3–4|Concurrency, Race Conditions, Queues|
|الأسابيع 5–6|Memory, Caching, Resource Management|
|الأسابيع 7–8|Database, Storage, Indexing|
|الأسابيع 9–12|Networking, API Design, Distributed Systems|
|الأسابيع 13–14|HA, Fault Tolerance, Cloud Architecture|
|الأسابيع 15–16|Design + Build + Test Capstone|

خصص له حوالي ساعتين أسبوعياً ضمن وقت الدراسة، وطبّق المفاهيم على Customer Portal.

## **8. مشاريع System Design التي أريدك تنفذها**

بدلاً من دراسة عشرات التصميمات نظرياً، نفذ 4 تصميمات تدريجياً:

[SD #000 - Designing a URL Shortener - DEV Community](https://images.openai.com/static-rsc-4/TFW5SS095hH2vDrsfltTXlurHLt3jmPM5TpmAIY-fkJLFFQcLV9gOIUbd_BSKKz7fZZVAhuioORfqEGvigKlVhN3c0i9DsJxtfi6SJbOMJ5owXQcLZT22yAh4UJ-5h6h3xfO6ZnPJpFCatURvRa7d1nYSVkquuZm1gybuEZQ8qY?purpose=inline)

**1. URL Shortener**

تعلم API Design، Redis Caching، Database Indexing، Rate Limiting.

مبتدئ

[Dhanian 🗯️ (@e_opore) on X](https://images.openai.com/static-rsc-4/NDH5Dd69djq0QbVhzTcMeFh1ZgEz1G3i1Usk3Czax-cDvY3gZMcS__YAyO6OSDitcglFflO7JGCDx2arWp1KE_y3UNx9K1ncog8BdNAlT-g4nCVTC8s7HaZckTr07v2MwfBuHTk5KSEEuBDyhdPuOv1W61iyYJHBNky0dQ0yPao?purpose=inline)

**2. Background Job Processing System**

تعلم Queues، Workers، Retries، Idempotency، Failure Recovery.

متوسط

[Designing an E-commerce Platform in 45 Minutes: A Complete System Design Interview Guide](https://images.openai.com/static-rsc-4/NPRJxSE_cIsiPiefcQV2TWyRq8cxqtmpeG1dmZWV-6V1xiSb3-53LKhHdrrd5YmL4Yfp6jgoOo5BKut_3K5fuOq9wEiV7Xmb_jlCSRHE39JefwOvSeYenT0trBczo2VyJUWvtdpvddWW0k-Zp2PjbfaD5t3lWMy5g_SofmAMLUs?purpose=inline)

**3. E-commerce Backend**

تعلم Microservices، Database Design، Caching، Load Balancing.

متوسط إلى متقدم

[AWS Identity and Access Management (IAM) | AWS Architecture Blog](https://images.openai.com/static-rsc-4/mXAEcEsCNP4vCuk1U03pVvZl1rIhZv3OP3U13CNA1k7TytsKdLEMEeYI6_PHsveqrRX3teN26SCUmlMlvt8jNBnVh61FANV5XE8ypFwkwopyXCn8tFp11c1QT4OADVLbAxApRpuLtrUJ2MQizMdDJDid1gDP3_q2E-97eu1i-oY?purpose=inline)

**4. Highly Available Cloud Platform**

تعلم AWS، Kubernetes، Terraform، Observability، Disaster Recovery.

متقدم

## **خلاصة تقييمي لمسارك**

أنا أرى أن خطتك لازم تتكون من 4 أعمدة متوازنة:

1. **Computer Systems:** OS، Networking، Concurrency، Storage.
    
2. **Software & Distributed Systems:** REST API، Databases، Redis، Messaging.
    
3. **System Design:** Architecture، Scalability، Reliability، Security.
    
4. **Cloud & Platform Engineering:** AWS، Terraform، Kubernetes، Helm، CI/CD، Observability.
    

والأهم: لا تدرس System Design كأنك بتحضر لمقابلة Software Engineer فقط. ادرسه بهدف إنك تقدر تصمم Infrastructure وتشغلها وتختبرها وتتعامل مع أعطالها وتبرر اختياراتك الهندسية.

ابحث داخل القناة عن:

- Site Reliability Engineering.
    
- SLO / SLI / SLA.
    
- Incident Management.
    
- Observability.
    
- Distributed Systems Reliability.
    
- Disaster Recovery.
    
- Chaos Engineering.
    
- Capacity Planning.
    

# **5. القائمة التي أنصحك بمذاكرتها فعلياً**

بدلاً من التنقل بين مئات الفيديوهات، امشِ على الترتيب التالي:

|الترتيب|الموضوع|المصدر|
|---|---|---|
|1|System Design Fundamentals|Gaurav Sen|
|2|Scaling & Load Balancing|Gaurav Sen|
|3|Caching & Redis|Gaurav Sen + ByteByteGo|
|4|API & Microservices|Gaurav Sen|
|5|Networking & Proxies|Hussein Nasser|
|6|Database Architecture|Hussein Nasser|
|7|Queues & Distributed Systems|Hussein Nasser|
|8|High Availability & Fault Tolerance|ByteByteGo|
|9|SRE & Observability|Google Cloud|
|10|Cloud Architecture & Disaster Recovery|Google Cloud|

## **6. جدول مذاكرة مقترح**

خصص ساعتين إلى ثلاث ساعات أسبوعياً لـ System Design بالتوازي مع Berkeley CS162 وAWS وKubernetes.

|الأسبوع|المطلوب|
|---|---|
|1|Fundamentals + Scaling|
|2|Load Balancing + Reverse Proxy|
|3|REST API + API Gateway|
|4|PostgreSQL + Database Scaling|
|5|Redis + Caching|
|6|Message Queues + Event Driven Systems|
|7|Distributed Systems + Consistency|
|8|HA + Fault Tolerance + SRE|

## **7. أهم اختبار بعد كل مجموعة فيديوهات**

ما تتفرجش وتكتفي بالفهم النظري. ارسم Architecture بنفسك.

**System Design Practice: Customer Portal**

صمم النظام الموجود عندك بحيث يدعم 10,000 مستخدم متزامن.

![](Attachments/file-20261203025211561.png)اول تجاوب:

1. هل Flask instance واحدة كافية؟
    
2. كيف ستوزع الـ Traffic؟
    
3. كيف ستستخدم Redis؟
    
4. كيف ستتعامل مع PostgreSQL bottleneck؟
    
5. ماذا يحدث إذا توقفت Redis؟
    
6. ماذا يحدث إذا توقفت إحدى Application Instances؟
    
7. كيف ستراقب Latency وError Rate؟
    
8. كيف ستنفذ التصميم على AWS وKubernetes؟
    

**ترشيحي النهائي:** ابدأ بـ Gaurav Sen لتأسيس المفاهيم، ثم Hussein Nasser للتعمق التقني، واستخدم ByteByteGo لتثبيت الصورة المعمارية، وGoogle SRE لفهم التشغيل والاعتمادية.

مش محتاج تخلص كل الفيديوهات قبل التطبيق. ادرس مفهوم، وارسمه، وطبقه على Customer Portal. ده هيكون أكثر فائدة لمسارك من مشاهدة 100 ساعة بدون تنفيذ.