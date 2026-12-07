عندى سؤالين

- هل انا المسؤول عن تصميم النظام؟
- بما ان كتابة الكود بقت اسهل مهمة , فهل انا ممكن انا مبعرفش اكتب كود (هنقول مبتدئ بسيط فى بايثون) ان اتخطى جزئية كتابة الكود واتحول لsoftware senior/arch



السؤالين دول مرتبطين ببعض جداً، وإجابتي محتاجة تكون صريحة؛ لأن فيه فرق كبير بين إنك تكون مهندس بيعرف يصمم Systems، وإنك تكون Software Architect أو Senior Software Engineer.

خلينا نفصلهم.

# **1. هل أنت المسؤول عن تصميم النظام؟**

**مش بالضرورة تكون أنت المسؤول الوحيد، لكن كلما ارتفع مستواك الهندسي، زادت مسؤوليتك عن القرارات المعمارية.**

الموضوع بيتوقف على دورك وحجم الشركة وطبيعة الفريق.

خلينا ناخد مثال شركة بتبني منصة إلكترونية.

**مين بيشارك في تصميم النظام؟**

**Product Manager / Business Analyst**

يحدد احتياجات العمل: النظام بيحل مشكلة إيه؟ مين المستخدم؟ إيه المتطلبات؟

**Software Architect / Staff Engineer**

يضع التصور المعماري العام، يحدد مكونات النظام، ويوازن بين الأداء والتكلفة والاعتمادية والتعقيد.

**Senior Software Engineer**

يصمم أجزاء من النظام، يحدد API Contracts، Database Design، ويتخذ قرارات تنفيذية.

**Senior DevOps / Platform Engineer / SRE**

يصمم Deployment Architecture، Networking، Infrastructure، CI/CD، Observability، Reliability، Security، وDisaster Recovery.

**Developers**

ينفذون الـ Application Logic والـ APIs والـ Business Features، ويشاركون في القرارات المتعلقة بتنفيذها.

الأدوار دي مش حدود ثابتة. في الشركات الصغيرة ممكن شخص واحد يتحمل عدة مسؤوليات، وفي الشركات الكبيرة ممكن يكون عندك Architects وStaff Engineers وPlatform Engineers متخصصين.

### **مثال عملي**

افترض أن الشركة تريد بناء E-Commerce Platform.

مين يقرر:

|القرار|المسؤولية المعتادة|
|---|---|
|هل نستخدم Monolith أم Microservices؟|Architect / Senior Engineers|
|تصميم Database Schema|Backend Senior / Architect|
|تصميم REST APIs|Backend Engineers|
|اختيار AWS Architecture|Cloud / Platform Architect|
|Kubernetes Cluster Design|Platform / Infrastructure Engineer|
|CI/CD Strategy|DevOps / Platform Engineer|
|Monitoring وSLOs|SRE / Platform Engineer|
|Business Logic|Software Engineers|

لاحظ أن تصميم النظام عملية مشتركة، وليست مجرد شخص يرسم Architecture Diagram ويسلمها للمطورين.

**بالنسبة لمسارك:** ممكن تكون مسؤولاً عن تصميم جزء كبير من الـ Infrastructure Architecture، ومشاركاً في System Design العام، حتى لو مش أنت اللي بتكتب الـ Business Logic.

وده مسار مهني حقيقي اسمه Platform Engineering / Cloud Architecture / SRE.

# **2. هل ممكن أتخطى كتابة الكود وأتحول إلى Senior Software Engineer أو Architect؟**

هنا لازم نفرق بين حاجتين:

- هل ممكن تصبح مهندساً قوياً في تصميم الأنظمة من غير ما تكون Programmer محترفاً؟ نعم.
    
- هل ممكن تتخطى تعلم البرمجة تماماً وتصبح Senior Software Engineer أو Software Architect؟ لا، مش بشكل مهني حقيقي.
    

والسبب مهم.

## **أولاً: الذكاء الاصطناعي غيّر قيمة كتابة الكود، لكنه لم يُلغِ فهم الكود**

خلينا نفترض إنك طلبت من AI:

"Build a distributed job processing system using Flask, Redis, and PostgreSQL."

ممكن ينتج لك:

- Flask API.
    
- Redis Queue.
    
- Background Workers.
    
- Dockerfiles.
    
- Kubernetes Manifests.
    
- Tests.
    

لكن هل ده معناه إنك أصبحت قادراً على تصميم النظام؟

لأ.

لازم تكون قادر تجاوب:

1. ماذا يحدث لو Redis توقفت أثناء معالجة Job؟
    
2. هل ممكن Job تتنفذ مرتين؟
    
3. إزاي تضمن Idempotency؟
    
4. ماذا يحدث لو Worker مات بعد تنفيذ العملية وقبل تأكيد الرسالة؟
    
5. هل النظام بيضمن At-least-once ولا Exactly-once Processing؟
    
6. إزاي تكتشف تراكم الـ Queue؟
    
7. هل المشكلة في Application ولا Database ولا Infrastructure؟
    

AI ممكن يساعدك في كتابة الكود، لكن أنت مسؤول عن التأكد من أن النظام صحيح وآمن وقابل للتشغيل.

## **ثانياً: هل تقدر تكون Architect من غير Coding عميق؟**

نعم، لكن فيه مستويات مختلفة.

|الدور|عمق البرمجة المطلوب|
|---|---|
|Cloud Architect|متوسط، مع فهم قوي للأنظمة|
|Infrastructure Architect|متوسط|
|Platform Engineer|متوسط إلى قوي|
|SRE|متوسط إلى قوي|
|Software Architect|قوي في فهم البرمجيات وتصميمها، وغالباً خبرة تنفيذية معتبرة|
|Senior Backend Engineer|قوي جداً|
|Staff / Principal Software Engineer|قوي جداً، حتى لو لم يكتب الكود يومياً|

الـ Architect مش بالضرورة يكتب آلاف الأسطر كل أسبوع، لكنه لازم يكون قادراً على مراجعة الكود وفهم سلوكه واكتشاف العيوب المعمارية.

# **3. فيه فرق بين Coding وSoftware Engineering**

ودي أهم نقطة عايزك تفهمها.

**Coding** هو تحويل المطلوب إلى تعليمات برمجية.

أما **Software Engineering** فهو يشمل:

- Requirements Analysis.
    
- System Design.
    
- Data Modeling.
    
- API Design.
    
- Architecture.
    
- Testing.
    
- Performance.
    
- Security.
    
- Reliability.
    
- Debugging.
    
- Maintainability.
    

كتابة الكود جزء من المنظومة، لكنها ليست المنظومة كلها.

ومع أدوات AI، أصبح من الممكن تسريع كتابة الكود بدرجة كبيرة، لكن ما زال مطلوباً منك أن تفهم ما تنتجه الأدوات وتختبره وتتحمل مسؤولية قراراتك.

![](Attachments/Screenshot%202026-12-03%20at%201.03.44%20PM.png)


# **4. طيب أنت محتاج تتعلم Python لحد فين؟**

هنا عندي اقتراح مختلف عن إنك تدخل Backend Development وتدرس Python بشكل أكاديمي أو تحاول تنافس Backend Engineers في كتابة الكود.

أنت محتاج توصل إلى مستوى **Engineering Programming Proficiency**.

يعني تكون قادراً على قراءة الكود وكتابته وتعديله وتشخيص مشاكله، حتى لو استعنت بـ AI في أجزاء كبيرة منه.

دي المهارات اللي أريدك تمتلكها:

|المهارة|المستوى المستهدف|
|---|---|
|Python Syntax & Data Structures|جيد|
|Functions & Modules|جيد|
|OOP|جيد|
|Exceptions & Error Handling|جيد|
|Files & JSON|جيد|
|HTTP & REST APIs|جيد|
|SQL & Database Interaction|جيد|
|Async & Concurrency|أساسيات إلى متوسط|
|Testing (pytest)|جيد|
|Debugging|جيد|
|Logging|جيد|
|Reading unfamiliar code|جيد جداً|
|Git & Code Review|جيد|

ومش مطلوب منك في المرحلة الحالية:

- التخصص في Algorithms & Competitive Programming.
    
- بناء Framework من الصفر.
    
- التعمق في Frontend.
    
- أن تكون خبيراً في Python Internals.
    

لكن لازم تقدر تكتب Script من الصفر، وتقرأ Application صغيرة، وتكتشف Bug، وتعدل Feature، وتكتب Test.

**تقديري:** ممكن توصل للمستوى العملي ده خلال 3–5 شهور، بمعدل 4–5 ساعات أسبوعياً، مع تطبيق مستمر على مشروعك. ده تقدير للتعلم وليس ضماناً لإتقان كل المهارات.

# **5. المسار الذي أنصحك به: Systems Engineer وليس Software Architect مباشرة**

خليني أربط ده بخبرتك الحالية.

أنت عندك بالفعل خبرة في:

- Linux Production.
    
- Docker.
    
- CI/CD.
    
- Nginx.
    
- PostgreSQL.
    
- Monitoring.
    
- Bash / Python Automation.
    

فأنت مش بتبدأ من الصفر في Engineering.

لكن عندك فجوة في:

- Computer Systems Depth.
    
- Distributed Systems.
    
- Software Engineering Fundamentals.
    
- Database Internals.
    
- Advanced Networking.
    
- System Design.
    

أنا شايف إن أفضل اتجاه مهني ليك هو:


![](Attachments/Screenshot%202026-12-03%20at%201.04.08%20PM.png)


مش لازم تمشي في المسار ده حرفياً، وممكن تصل إلى Architecture Roles من خلال Cloud أو Platform Engineering من غير المرور بوظيفة Backend Senior.

# **6. إزاي نعدل خطة دراستك الحالية؟**

أنا لا أريدك تضيف كورس Python كامل وكورس Backend كامل فوق Berkeley وDDIA وAWS وKubernetes.

ده هيشتتك.

بدلاً من ذلك، نضيف Programming Track صغير ومستمر:

|المسار|الوقت الأسبوعي|
|---|---|
|Berkeley CS162|4 ساعات|
|DDIA|ساعتان|
|Python / Software Engineering|ساعتان|
|تطبيق على Customer Portal|ساعتان|

وفي التطبيق العملي، استخدم AI في كتابة أجزاء من الكود، لكن اشترط على نفسك:

1. تفهم كل ملف جديد.
    
2. تقدر تشرح وظيفة كل Function أساسية.
    
3. تراجع Error Handling وSecurity.
    
4. تكتب أو تراجع Tests.
    
5. تقدر تشخص مشكلة من Logs وStack Trace.
    
6. لا تقبل Code لا تستطيع تفسيره.
    

## **7. عايز أختبر معاك فكرة مهمة**

تخيل إنك في شركة، والمدير طلب منك تصميم نظام لمعالجة 100 ألف طلب يومياً.

أنت مسؤول عن Architecture، وعندك AI يقدر يكتب أي كود تطلبه منه.

لكن ظهرت المشكلة التالية:

- الطلبات بتدخل أسرع من قدرة Workers على معالجتها.
    
- Redis Queue بتزيد باستمرار.
    
- PostgreSQL عليها ضغط كبير.
    
- بعض المهام بتتنفذ مرتين.
    

في رأيك، إيه أول حاجة المفروض تعملها؟

مش عايز إجابة برمجية. عايز أعرف طريقة تفكيرك الهندسية.

**والخلاصة:** تقدر تستفيد من AI لتقليل الوقت الذي تقضيه في كتابة الكود، لكن لا تحاول تتجاوز فهم البرمجيات نفسها. استهدف أن تكون مهندساً يستطيع تصميم النظام، ويفهم تنفيذه، ويختبره، ويشغله، حتى لو AI كتب جزءاً كبيراً من الكود. ده مسار واقعي وقوي جداً بالنسبة لخلفيتك الحالية.