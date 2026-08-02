# الفصل السابع: جدولة المعالج - مقدمة (CPU Scheduling: Introduction)

```
By now low-level mechanisms of running processes (e.g., context switch-
ing) should be clear; if they are not, go back a chapter or two, and read the
description of how that stuff works again. 
However, we have yet to un-derstand the high-level policies that an OS scheduler employs. 
We will now do just that, presenting a series of scheduling policies (sometimes called disciplines) that various smart and hard-working people have de-veloped over the years.
The origins of scheduling, in fact, predate computer systems ==تسبق أنظمة الحاسوب==; early approaches were taken from the field of operations management and applied to computers. This reality should be no surprise: assembly lines
and many other human endeavors also require scheduling, and many of
the same concerns exist therein, including a laser-like desire for efficiency.
And thus, our problem:
```

> 	 THE CRUX: HOW TO DEVELOP SCHEDULING POLICY
> How should we develop a basic framework for thinking about
scheduling policies? What are the key assumptions? What metrics are
important? What basic approaches have been used in the earliest of com-
puter systems?




تكمن المشكلة الأساسية لنظام التشغيل في أنه عند تطبيق مفهوم الـ **Time-Sharing** (مشاركة الوقت) وإمكانية استعادة السيطرة عبر الـ **Timer Interrupt** (كما شرحنا في الفصل السادس)، يواجه النظام السؤال المصيري:

> **"عندما يستعيد OS السيطرة، أي عملية يختار لتستلم المعالج الآن؟"**

السياسة (**Policy**) التي تتخذ هذا القرار تُسمى **المجدول (Scheduler)**.

## 7.1 فرضيات طبيعة العمل (Workload Assumptions)

قبل بناء أي خوارزمية، يضع الكاتب مجموعة فرضيات تبسيطية حول العمليات المنفذة (تُسمى الـ **Workload**). هذه الفرضيات خيالية، لكن هدفها نبيل: **تبسيط المسألة لنفهم الأساسيات، ثم رفع الفرضيات واحدة تلو الأخرى حتى نصل للواقع.**
>Determining the workload is a critical part of building policies, and the more you know
>about workload, the more fine-tuned your policy can be.
الفرضيات الـ 5 الأولية هي:

1. **الفرضية 1:** كل عملية تحتاج نفس القدر من الوقت للتنفيذ ($Execution\ Time$ متساوي).
2. **الفرضية 2:** جميع العمليات تصل للنظام في نفس اللحظة ($t = 0$).
3. **الفرضية 3:** بمجرد أن تبدأ العملية، تنفذ حتى تنتهي بالكامل (غير قابلة للقطع / **Non-Preemptive**).
4. **الفرضية 4:** جميع العمليات تستخدم المعالج فقط، ولا تقوم بأي عمليات مدخلات/مخرجات (**No I/O**).
5. **الفرضية 5:** زمن تنفيذ كل عملية معروف مسبقاً لمجدول نظام التشغيل (**Known Execution Time**).
    

## 7.2 مقاييس الجدولة (Scheduling Metrics)

لكي نقيم أي خوارزمية جدولة هندسياً، نحتاج إلى **مقياس (Metric)**. يظهر لنا المقياس الأول والأساسي:

### زمن الإنجاز (Turnaround Time)

هو الوقت الإجمالي الذي تستغرقه العملية منذ لحظة وصولها للنظام وحتى اكتمال تنفيذها تماماً:

$$T_{\text{turnaround}} = T_{\text{completion}} - T_{\text{arrival}}$$

- حيث $T_{\text{completion}}$ هو وقت الانتهاء، و $T_{\text{arrival}}$ هو وقت الوصول.
    
- **ملاحظة:** بما أننا افترضنا في الفرضية (2) أن العمليات تصل عند $t=0$، فإن $T_{\text{arrival}} = 0$، فيصبح $T_{\text{turnaround}} = T_{\text{completion}}$.
    
- زمن الإنجاز هو مقياس لأداء النظام (**Performance Metric**).

> You should note that turnaround time is a performance metric, which
will be our primary focus this chapter. Another metric of interest is fair-
ness, as measured (for example) by Jain’s Fairness Index [J91]. Perfor-
mance and fairness are often at odds in scheduling; a scheduler, for ex-
ample, may optimize performance but at the cost of preventing a few jobs
from running, thus decreasing fairness. This conundrum shows us that
life isn’t always perfect.

> **«جدير بالذكر أن "زمن الإنجاز" (Turnaround Time) يُعد مقياساً أساسياً للأداء، وهو محور تركيزنا الرئيسي في هذا الفصل. ولكن هناك مقياساً آخر لا يقل أهمية وهو "العدالة" (Fairness) — والتي يُمكن قياسها، على سبيل المثال، عبر معيار "جين للعدالة" (Jain’s Fairness Index).**
> 
> **غالباً ما يكون الأداء والعدالة على طرفي نقيض في عالم الجدولة؛ فالمجدول قد يُحسّن الأداء الكلي للنظام إلى أقصى حد، ولكن يكون ذلك على حساب حرمان بعض العمليات من التنفيذ (تجويعها)، مما يُخل بمبدأ العدالة. تضعنا هذه المقايضة أمام حقيقة هندسية ثابته: لا يمكنك الحصول على كل شيء بجمال تام في تصميم الأنظمة.»**

### 💡 تعقيب هندسي سريع (Senior OS Perspective)

هذه الفقرة تضع يدها على واحدة من أشهر المقايضات (**Trade-offs**) في هندسة الأنظمة:

- **الأداء العالي (High Performance / Optimization):** مثل خوارزمية **STCF**، تعطيك أفضل متواسط أداء ممكن، لكنها **غير عادلة** إطلاقاً، لأنها قد تترك العمليات الطويلة تتضور جوعاً (**Starvation**) طالما تستمر العمليات القصيرة بالوصول.
    
- **العدالة الكاملة (Fairness):** مثل خوارزمية **Round Robin**، تعطي الجميع حصة متساوية تماماً، لكنها تضحي بالأداء الكلي ويزداد معها زمن الإنجاز الإجمالي (**Turnaround Time**).
    

وهذا بالضبط سبب تصميم مجدول **CFS (Completely Fair Scheduler)** في نواة Linux لاحقاً لتطبيق هذا التوازن بدقة!

## 7.3 خوارزمية FIFO (First-In, First-Out)

هذه هي أبسط خوارزميات الجدولة على الإطلاق، وتُعرف أيضاً بـ **FCFS (First-Come, First-Served)**. ينفذ النظام العملية التي وصلت أولاً، ولا ينتقل لغيرها حتى تنتهي.

### السيناريو الأول: جميع العمليات متساوية (تحقيق الفرضية 1)

- **البيانات:** لدينا 3 عمليات ($A, B, C$)، أطوالها متساوية وتستغرق كل منها **10 ثوانٍ**. وصلت جميعها عند $t=0$ بالترتيب ($A$ ثم $B$ ثم $C$).
    

#### الرسم التوضيحي (Figure 7.1: FIFO With Equal Duration Jobs)

```
      0         10        20        30
      +----------+----------+----------+
A/CPU | AAAAAAAA |          |          |
B/CPU |          | BBBBBBBB |          |
C/CPU |          |          | CCCCCCCC |
      +----------+----------+----------+
```

- **الحسابات:**
    
    - $T_{\text{completion}}$ للعملية $A = 10s$ $\implies T_{\text{turnaround}}(A) = 10 - 0 = 10s$
        
    - $T_{\text{completion}}$ للعملية $B = 20s$ $\implies T_{\text{turnaround}}(B) = 20 - 0 = 20s$
        
    - $T_{\text{completion}}$ للعملية $C = 30s$ $\implies T_{\text{turnaround}}(C) = 30 - 0 = 30s$
        
    - **متوسط زمن الإنجاز (Average Turnaround Time):**
        
        $$\frac{10 + 20 + 30}{3} = \mathbf{20s}$$
        

### السيناريو الثاني: إسقاط الفرضية (1) - أطوال العمليات غير متساوية

ماذا يحدث لو ألغينا الفرضية الأولى وكانت أطوال العمليات مختلفة؟

- **البيانات:**
    
    - العملية $A$ تستغرق **100 ثانية**.
        
    - العملية $B$ تستغرق **10 ثوانٍ**.
        
    - العملية $C$ تستغرق **10 ثوانٍ**.
        
    - وصلت جميعها عند $t=0$ بالترتيب ($A$ ثم $B$ ثم $C$).
        

#### الرسم التوضيحي (Figure 7.2: FIFO With Differing Duration Jobs)

```
      0                                                 100       110       120
      +-------------------------------------------------+---------+---------+
A/CPU | AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA |         |         |
B/CPU |                                                 | BBBBBBB |         |
C/CPU |                                                 |         | CCCCCCC |
      +-------------------------------------------------+---------+---------+
```

- **الحسابات:**
    
    - $T_{\text{turnaround}}(A) = 100 - 0 = 100s$
        
    - $T_{\text{turnaround}}(B) = 110 - 0 = 110s$ _(انتظرت 100 ثانية كاملة لتبدأ!)_
        
    - $T_{\text{turnaround}}(C) = 120 - 0 = 120s$
        
    - **متوسط زمن الإنجاز:**
        
        $$\frac{100 + 110 + 120}{3} = \mathbf{110s}$$
        

> ⚠️ **ظاهرة القافلة (Convoy Effect):**
> 
> تسمى هذه المشكلة المأساوية بـ Convoy Effect. تحدث عندما تتكدس العمليات الصغيرة والتفاعلية خلف عملية واحدة ضخمة تستهلك المعالج لفترة طويلة.
> 
> **من زاوية DevOps:** كأن تقوم بإرسال طلب واحد ثقيل يتطلب معالجة ملف PDF ضخم على سيرفر ويب مضبوط على Worker واحد بدلاً من نمط غير متزامن، مما يؤدي للـ Timeout لبقية المستخدمين الذين يريدون مجرد جلب بيانات بسيطة.

## 7.4 خوارزمية SJF (Shortest Job First)

لحل مشكلة Convoy Effect، نستخدم خوارزمية **Shortest Job First (SJF)**: تشغيل العملية الأكثر قصراً أولاً.

### السيناريو الأول: الوصول في نفس اللحظة (تحقيق الفرضية 2)

- **البيانات:** نفس العمليات السابقة ($A=100s, B=10s, C=10s$) وصلت جميعها عند $t=0$.
- **السلوك:** المجدول يرى أن $B$ و $C$ أسرع، فيرتب التنفيذ: $B$ ثم $C$ ثم $A$.
    

#### الرسم التوضيحي (Figure 7.3: SJF With Concurrent Arrival)

```
      0         10        20                                                 120
      +---------+---------+--------------------------------------------------+
A/CPU |         |         | AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA |
B/CPU | BBBBBBB |         |                                                  |
C/CPU |         | CCCCCCC |                                                  |
      +---------+---------+--------------------------------------------------+
```

- **الحسابات:**
    
    - $T_{\text{turnaround}}(B) = 10 - 0 = 10s$
        
    - $T_{\text{turnaround}}(C) = 20 - 0 = 20s$
        
    - $T_{\text{turnaround}}(A) = 120 - 0 = 120s$
        
    - **متوسط زمن الإنجاز:**
        
        $$\frac{10 + 20 + 120}{3} = \mathbf{50s}$$
        
        _(انخفض متوسط زمن الإنجاز من $110s$ إلى $50s$ - تحسن أداء بأكثر من ضعف!)._
        

### السيناريو الثاني: إسقاط الفرضية (2) - العمليات تصل في أوقات مختلفة

- **البيانات:**
    
    - العملية $A$ أطول عملية ($100s$) ووصلت عند $t=0$.
        
    - العمليات $B$ و $C$ قصيرة ($10s$ لكل منهما)، ولكنهما وصلتا متأخرتين عند **$t=10$**.
        

#### الرسم التوضيحي (Figure 7.4: SJF With Late Arriving Jobs)

```
      0    10                                           100       110       120
      +----+--------------------------------------------+---------+---------+
A/CPU | AA | AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA |         |         |
B/CPU |    | (B arrives at t=10)                        | BBBBBBB |         |
C/CPU |    | (C arrives at t=10)                        |         | CCCCCCC |
      +----+--------------------------------------------+---------+---------+
```

- **المشكلة:** بما أن SJF خوارزمية **Non-Preemptive** (غير قاطعة)، بدأت العملية $A$ التنفيذ عند $t=0$. عندما وصلت $B$ و $C$ عند $t=10$، لم يتمكن المجدول من قطع $A$، فاضطرت $B$ و $C$ للانتظار حتى انتهاء $A$ تماماً!
    
- **الحسابات:**
    
    - $T_{\text{turnaround}}(A) = 100 - 0 = 100s$
        
    - $T_{\text{turnaround}}(B) = 110 - 10 = 100s$
        
    - $T_{\text{turnaround}}(C) = 120 - 10 = 110s$
        
    - **متوسط زمن الإنجاز:**
        
        $$\frac{100 + 100 + 110}{3} = \mathbf{103.33s}$$
        

## 7.5 خوارزمية STCF (Shortest Time-to-Completion First)

لحل مشكلة الوصول المتأخر في SJF، نلغي **الفرضية (3)** ونسمح بـ **القطع (Preemption)**.

تُسمى الخوارزمية **STCF** وتُعرف أيضاً بـ **PSJF (Preemptive Shortest Job First)**.

- **الآلية:** كلما وصلت عملية جديدة للنظام، يقارن المجدول الوقت **المتبقي** لتنفيذ العملية الحالية مع الوقت المطلوبة للعمليات الجديدة. إذا كانت العملية الجديدة تحتاج وقتاً أقل للانتهاء مما تبقى للعملية الحالية، يُقطع تنفيذ الحالية فوراً وتُعطى السلطة للجديدة.
    

### مثال التعامل مع الوصول المتأخر

- **البيانات:** نفس بيانات الشكل 7.4 ($A$ تصل عند $t=0$ بطول $100s$، $B$ و $C$ تصلان عند $t=10$ بطول $10s$).
    

#### الرسم التوضيحي (Figure 7.5: STCF Simple Example)

```
      0    10        20        30                                           120
      +----+---------+---------+--------------------------------------------+
A/CPU | AA |         |         | AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA |
B/CPU |    | BBBBBBB |         |                                            |
C/CPU |    |         | CCCCCCC |                                            |
      +----+---------+---------+--------------------------------------------+
```

- **خطوات التنفيذ:**
    
    1. عند $t=0$: تبدأ $A$.
    2. عند $t=10$: تصل $B$ و $C$. الوقت المتبقي لـ $A$ هو $90s$. الوقت المطلوب لـ $B$ و $C$ هو $10s$.
    3. يقطع المجدول $A$ ويشغل $B$ حتى تنتهي عند $t=20$.
    4. عند $t=20$: يشغل $C$ حتى تنتهي عند $t=30$.
    5. عند $t=30$: يعود المجدول لإكمال الـ $90s$ المتبقية من $A$.
        
- **الحسابات:**
    
    - $T_{\text{turnaround}}(A) = 120 - 0 = 120s$
    - $T_{\text{turnaround}}(B) = 20 - 10 = 10s$
    - $T_{\text{turnaround}}(C) = 30 - 10 = 20s$
    - **متوسط زمن الإنجاز:**
        
        $$\frac{120 + 10 + 20}{3} = \mathbf{50s}$$
        

## 7.6 مقياس جديد: زمن الاستجابة (Response Time)

مع ظهور أنظمة المشاركة الزمنية (**Time-Sharing Systems**) وأجهزة الكمبيوتر الشخصية، لم يعد التقييم محصوراً بـ Turnaround Time. أصبح المستخدم يريد رؤية استجابة سريعة للضغطات والأوامر على الشاشة!
> Thus, if we knew job lengths, and that jobs only used the CPU, and our
only metric was turnaround time, STCF would be a great policy. 
In fact, for a number of early batch computing systems, these types of scheduling
algorithms made some sense. However, the introduction of time-shared
machines changed all that. Now users would sit at a terminal and demand interactive performance from the system as well. And thus, a new metric was born: response time.

ظهر مقياس **زمن الاستجابة (Response Time)**:

هو الوقت المنقضي من لحظة وصول العملية للنظام وحتى **أول مرة** يتم فيها تشغيلها على المعالج:

$$T_{\text{response}} = T_{\text{firstrun}} - T_{\text{arrival}}$$

حيث $T_{\text{firstrun}}$ هو زمن التشغيل لأول مرة.

## 7.7 خوارزمية Round Robin (RR)

خوارزميات مثل STCF ممتازة لـ Turnaround Time، ولكنها **سيئة جداً في Response Time**.

لذا نستخدم خوارزمية **Round Robin (RR)**:

بدلاً من تشغيل العملية حتى تكتمل، تشغل RR العملية لفترة زمنية محددة تُسمى **الشريحة الزمنية (Time Slice)** أو **Quantum**، ثم تنقل للعملية التالية في طابور العمليات (Round-Robin Queue).

### مقارنة أداء SJF مقابل RR في زمن الاستجابة

- **البيانات:** 3 عمليات ($A, B, C$) طول كل منها **5 ثوانٍ**، وصلت جميعها عند $t=0$.
    

#### أ. استخدام SJF (الشكل 7.6)

```
      0         5         10        15
      +---------+---------+---------+
A/CPU | AAAAAAA |         |         |
B/CPU |         | BBBBBBB |         |
C/CPU |         |         | CCCCCCC |
      +---------+---------+---------+
```

- **حساب زمن الاستجابة (Response Time):**
    
    - $T_{\text{response}}(A) = 0 - 0 = 0s$
        
    - $T_{\text{response}}(B) = 5 - 0 = 5s$
        
    - $T_{\text{response}}(C) = 10 - 0 = 10s$
        
    - **المتوسط:** $\frac{0 + 5 + 10}{3} = \mathbf{5s}$
        

#### ب. استخدام Round Robin بشريحة زمنية 1s (الشكل 7.7)

```
      0   1   2   3   4   5   6   7   8   9   10  11  12  13  14  15
      +---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+
A/CPU | A |   |   | A |   |   | A |   |   | A |   |   | A |   |   |
B/CPU |   | B |   |   | B |   |   | B |   |   | B |   |   | B |   |
C/CPU |   |   | C |   |   | C |   |   | C |   |   | C |   |   | C |
      +---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+
```

- **حساب زمن الاستجابة (Response Time):**
    
    - $T_{\text{response}}(A) = 0 - 0 = 0s$
        
    - $T_{\text{response}}(B) = 1 - 0 = 1s$
        
    - $T_{\text{response}}(C) = 2 - 0 = 2s$
        
    - **المتوسط:** $\frac{0 + 1 + 2}{3} = \mathbf{1s}$ _(تحسن خيالي!)._
        

### المقايدة الكبرى: Turnaround vs. Response Time

يركز الكاتب على حقيقة هندسية صارمة:

- إذا وضعت شريحة زمنية صغيرة جداً، سيكون **Response Time ممتازاً** ولكن **Turnaround Time سيكون سيئاً للغاية** لأن العمليات ستتطاول مدة إنجازها جميعاً حتى النهاية.
    
- بالإضافة إلى ذلك، لو صغرت الشريحة الزمنية أكثر من اللازم، سيضيع معظم وقت المعالج في تكلفة **تبديل السياق (Context Switching Overhead)**.
    

> 💡 **تقنية الاستهلاك المتكافئ (Amortization):**
> 
> تجعل النواة طول الـ Time Slice أطول بكثير من زمن الـ Context Switch (مثلاً $10ms$ للـ Time Slice مقابل $10\mu s$ للـ Context Switch)، بحيث لا تزيد تكلفة التبديل عن 1% من إجمالي قدرة المعالج.




> As you can see, the length of the time slice is critical for RR. The shorter
it is, the better the performance of RR under the response-time metric.

> RR, with a reasonable time slice, is thus an excellent scheduler if response time is our only metric.

> It is not surprising, then, that RR is indeed one of the worst policies if
turnaround time is our metric. 

> Intuitively, this should make sense: what RR is doing is stretching out each job as long as it can, by only running
each job for a short bit before moving to the next.

> Because turnaround time only cares about when jobs finish, RR is nearly pessimal, even worse
than simple FIFO in many cases.



> Note that the cost of context switching does not arise solely from the
OS actions of saving and restoring a few registers. When programs run,
they build up a great deal of state in CPU caches, TLBs, branch predictors,
and other on-chip hardware. Switching to another job causes this state
to be flushed and new state relevant to the currently-running job to be
brought in, which may exact a noticeable performance cost [MB91].

**الترجمة العملية الهندسية:**

> **«يُرجى ملاحظة أن التكلفة الفعلية لتبديل السياق (Context Switching) لا تقتصر فقط على الإجراءات البرمجية التي يقوم بها نظام التشغيل لحفظ واسترجاع سجلات المعالج (Registers). فعندما تعمل البرامج، فإنها تبني كمية هائلة من الحالات والبيانات المؤقتة داخل الذاكرة التخزينية السريعة للمعالج (CPU Caches)، ومُحاصصات الترجمة (TLBs)، ومتنبئات التفرع (Branch Predictors)، وغيرها من الوحدات المادية المدمجة بالشريحة.**
> 
> **وبالتالي، فإن الانتقال للعمل على مهمة أخرى يتسبب في تفريغ وطرد هذه البيانات (Flushing)، واجتلاب بيانات جديدة خاصة بالمهمة الحالية، وهو ما يفرض ضريبة أداء ملموسة وكبيرة.»**

 💡**التفكيك الهندسي المتعمق (Senior OS & DevOps Insight):**

هذه الفقرة توضح الفرق بين **التكلفة المباشرة (Direct Overhead)** و **التكلفة غير المباشرة (Indirect / Hidden Overhead)** لعملية التبديل:

 **1. التكلفة المباشرة (Direct Cost)**

هي الخطوات البسيطة السريعة التي ينفذها نظام التشغيل:

- حفظ الـ Registers للعملية القديمة في الـ Kernel Stack (عبر مجدول OS).
    
- استرجاع الـ Registers للعملية الجديدة.
    
- تغيير إشارة الـ Page Table Pointer (الـ $CR3$ register في معماريات x86).
    
- _هذه الخطوات عادة تستغرق جزءاً ضئيلاً جداً من الميكروثانية ($1-2\,\mu s$)._
    

 **2. التكلفة الخفية / الضريبة الكبرى (Indirect / Cache Pollution Cost)**

وهي المقصودة في المقطع، وتأخذ الوقت الأطول بكثير:

- **فقدان الـ CPU Cache (L1/L2/L3 Cold Cache):** عندما تعمل العملية أ، فإن بياناتها تُصبح محملة في ذاكرة الـ Cache السريعة جداً. وعند الانتقال للعملية ب، تُطرد هذه البيانات. وعندما تعود العملية أ مجدداً، تواجه ما يسمى بـ **Cache Misses** متكررة، مما يجبر المعالج على الانتظار والذهاب للـ RAM البطيئة لجلب البيانات!
    
- **تفريغ الـ TLB (Translation Lookaside Buffer):** الـ TLB هو الـ Cache الخاص برسم الخرائط بين العناوين الوهمية والفيزيائية (Virtual to Physical Memory). التبديل بين العمليات يلغي هذه الترجمات (إلا إذا استخدم المعالج تقنيات حديثة مثل PCID/ASID)، مما يجعل الوصول للذاكرة أبطأ لفترة.
    
- **إرباك الـ Branch Predictor:** المعالج الحديث يخمن المسارات البرمجية القادمة ليعالجها مسبقاً (Speculative Execution). تبديل العملية ينسخ مسارات جديدة تماماً فيلغي فائدة هذا التخمين.
    

 🛠️ **كيف تنعكس هذه المعلومة على عملك كـ DevOps؟**

1. **لا تبالغ في تقليل الـ Time Slice / Quantum:**
    
    لو جعلت الـ Quantum صغيراً جداً (مثلاً $100\,\mu s$) بهدف تحسين زمن الاستجابة، فإن المعالج سينفق معظم طاقته في انتظار الـ RAM لجلب بيانات الـ Caches المطرودة جراء التبديل المستمر، وسينهار الـ Throughput الخاص بالسيرفر.
    
2. **ضبط تقنية الـ CPU Affinity (أو Thread/Core Pinning):**
    
    في التطبيقات عالية الأداء (مثل قواعد البيانات كـ Redis/PostgreSQL أو المبدلات مثل Nginx)، نقوم بربط الـ Worker بنفس كور المعالج (CPU Core Pinning) باستمرار عبر أداة `taskset`.
    
    - **السبب الهندسي:** ضمان أن تظل بيانات العملية مستقرة في الـ L1/L2 Caches الخاصة بهذا الكور ولا تُمحى أو تُنقل لكور آخر (شاهد مفهوم الـ NUMA Architecture).
        
3. **اختيار Threads مقابل Processes:**
    
    الـ Context Switch بين الـ Threads التابعة لـ **نفس العملية** أخف بكثير وأسرع من التبديل بين Process وأخرى مختلفة، لأن الـ Threads تتشارك نفس المساحة العنوانية (Address Space) وبالتالي لا نحتاج لتفريغ الـ TLB بالكامل.


## 7.8 إدخال عمليات المدخلات والمخرجات (Incorporating I/O)

> We have developed two types of schedulers. The first type (SJF, STCF) optimizes turnaround time, but is bad for response time. The second type (RR) optimizes response time but is bad for turnaround. And we still have two assumptions which need to be relaxed: assumption 4 (that jobs do no I/O), and assumption 5 (that the run-time of each job is known).
> Let’s tackle those assumptions next.

إلغاء **الفرضية 4** (العمليات لا تقوم بـ I/O).

عندما تبدأ العملية طلب I/O (مثل قراءة ملف من القرص الصلب أو استقبال طلب عبر الشبكة)، يُحظر المعالج عنها وتتحول لـ **Blocked State**. ترك المعالج عطلاً خلال وقت الـ I/O يُعد أداءً كارثياً!

يقوم المجدول بتطبيق مبدأ **التداخل (Overlap)**: عند حظر العملية الحالية للـ I/O، يختار المجدول عملية أخرى جاهزة (**Ready**) لتنفيذها على المعالج.

### مقارنة عدم استغلال I/O مقابل الاستغلال الذكي

- **البيانات:**
    
    - العملية $A$: تحتاج **50ms من الـ CPU**، ولكنها مقسمة إلى 5 أجزاء (كل جزء 10ms) وبين كل جزء والآخر تقوم بعملية **I/O تستغرق 10ms**.
        
    - العملية $B$: عملية CPU عادية تحتاج **50ms**.
        

#### أ. بدون استغلال الـ I/O (الشكل 7.8: Poor Use of Resources)

```
      0        10        20        30                            100       150
      +---------+---------+---------+                            +---------+
A/CPU | AAAAAAA | [ I/O ] | AAAAAAA | ... (A finishes at t=100)  |         |
B/CPU |         |         |         |                            | BBBBBBB |
      +---------+---------+---------+                            +---------+
```

- **المشكلة:** يظل المعالج عاطلاً أثناء قيام $A$ بالـ I/O، وتنتظر $B$ لمدة $100ms$ دون سبب.
    

#### ب. استغلال الـ I/O بأسلوب Overlap (الشكل 7.9: Overlap Allows Better Utilization)

يعامل المجدول كل فترة معالجة (**CPU Burst**) كأنها عملية مستقلة ذات حجم $10ms$.

```
      0        10        20        30        40        50        60
      +---------+---------+---------+---------+---------+---------+
A/CPU | AAAAAAA |         | AAAAAAA |         | AAAAAAA |         |
B/CPU |         | BBBBBBB |         | BBBBBBB |         | BBBBBBB |
      +---------+---------+---------+---------+---------+---------+
```

- **النتيجة:** أثناء قيام $A$ بالـ I/O، تعمل $B$ على المعالج. تم استغلال الموارد بنسبة 100% وانتهت العمليتان بأسرع وقت ممكن!
    

> TIP: OVERLAP ENABLES HIGHER UTILIZATION 
> When possible, overlap operations to maximize the utilization of systems. Overlap is useful in many different domains, including when performing disk I/O or sending messages to remote machines; in either case, starting the operation and then switching to other work is a good idea, and improves the overall utilization and efficiency of the system.

**الترجمة العملية الهندسية:**

> **«نصيحة محورية: التداخل (Overlap) يرفع معدل استغلال الموارد إلى أقصى حد.**
> 
> **عندما يكون ذلك ممكناً، قم بإجراء العمليات بشكل متداخل لمكسَبة وحصد أقصى استغلال ممكن لأنظمة التشغيل. إن مفهوم التداخل محوري ومفيد في العديد من المجالات البرمجية المختلفة، بما في ذلك إجراء عمليات إدخال وإخراج القرص الصلب (Disk I/O) أو إرسال الرسائل عبر الشبكة للأجهزة البعيدة (Network I/O).**
> 
> **في كلتا الحالتين، فإن بدء العملية ثم الانتقال فوراً لإنجاز مهام أخرى يُعد ممارسة ممتازة، ويحسن من الكفاءة ومعدل الاستغلال الإجمالي للنظام.»**



---

تعال نتخيل الكمبيوتر كأنه **مطبخ مطعم كبير جداً**:

1. **المعالج (CPU):** هو "الشف الرئيسي" (سريع جداً، ذكي جداً، وقته ثمين جداً).
2. **القرص الصلب / الشبكة (I/O Devices):** هي "المخزن الخارجي" أو "عامل التوصيل" (بطيء جداً مقارنة بالشف).
3. **الذاكرة (RAM):** هي "طاولة التحضير" التي يضع عليها الشف المكونات ليعمل عليها.
    

**1/ما هو الـ DMA (Direct Memory Access)؟**

**الطريقة القديمة (بدون DMA) - تسمى PIO (Programmed I/O):**

تخيل أن الشف (CPU) يريد 1 كجم من الطماطم من المخزن (Disk) لكي يضعها على طاولة التحضير (RAM):

- الشف يترك المطبخ، يذهب بنفسه للمخزن، يحمل طماطماية طماطماية بيديه، ويمشي بها خطوة بخطوة ويضعها على الطاولة!
    
- **المشكلة الكبرى:** طوال هذا الوقت (وهو يحمل البيانات بنفسه)، المعالج محجوز بنسبة 100% في نقل البيانات، ولا يستطيع طبخ أي شيء آخر!
    

**الطريقة الحديثة (مع الـ DMA):**

اخترع مهندسو العتاد شريحة إلكترونية صغيرة بجانب المعالج اسمها **DMA Controller** (نعتبرها "مساعد الشف لشؤون النقل").

**كيف تعطي النواة (OS) الأمر للـ DMA؟**

1. **الشف (CPU)** يكتب أمراً قصيراً جداً للـ DMA: _"يا مساعد، اذهب للمخزن (Disk)، خذ منه 1 megabyte بيانات، وضعها في الذاكرة (RAM) في العنوان X. عندما تنتهي بالكامل، اضرب لي الجرس (Interrupt)."_
    
2. **الشف (CPU)** يلتفت فوراً ويرجع للمطبخ ليكمل تقطيع الخضار أو طبخ أكلة أخرى!
    
3. **الـ DMA** هو من يقوم بنقل البيانات من الـ Disk للـ RAM **مباشرة دون أن يتدخل المعالج في نقل أي بايت واحد!**
    
4. عندما ينهي الـ DMA النقل، يرسل إشارة كهرومغناطيسية للمعالج (تسمى **Interrupt** / جرس التنبيه) ليقول له: _"البيانات جاهزة على الطاولة يا شف!"_.
    

> **الـ DMA باختصار:** تقنية في العتاد تسمح للـ Disk أو كارت الشبكة بنقل البيانات مباشرة إلى الـ RAM **دون إشغال المعالج (CPU) بنقلها**.

**2/ ما هو الـ Overlap (التداخل)؟**

الآن بعد أن فهمنا الـ DMA، يصبح فهم الـ **Overlap** سهلاً جداً!

**الـ Overlap هو النتيجة المباشرة لاستخدام الـ DMA.** بما أن المعالج أصبح حرّاً ولا ينقل البيانات بنفسه أثناء الـ I/O، ماذا يفعل في هذا الوقت؟

- **بدون Overlap (تضييع الوقت):** المعالج ينتظر الـ DMA وهو يجلس عاطلاً ينظر للساعة حتى تنتهي عملية النقل! (هذا ما حدث في الشكل 7.8 من الكتاب).
    
- **مع الـ Overlap (التداخل الذكي):** أثناء حركة الـ DMA لنقل البيانات من/إلى القرص الصلب أو الشبكة، يستغل المعالج هذه الثواني/الملي ثواني **ليعالج برنامجا آخر تماماً**! (هذا ما حدث في الشكل 7.9).


 💡 **التفكيك الهندسي المتعمق (Senior OS & DevOps Insight):**

هذه النصيحة البسيطة هي الحجر الأساس الذي بُنيت عليه **أنظمة البرمجة الحديثة عالية الأداء (High-Performance Asynchronous Architecture)** بالكامل!

 1. **الفرق بين المنهجين على مستوى المعالج والتطبيقات:**

- **المنهج المتزامن التقليدي (Blocking / Synchronous I/O):**
    
    - تبدأ العملية طلب I/O (مثلاً: الاستعلام من قاعدة البيانات PostgreSQL أو كتابة ملف على القرص).
        
    - تدخل العملية في حالة انتظار (**Blocked**)، ويتوقف الخيط (Thread) عن العمل تماماً.
        
    - المعالج إما أن ينتظر أو يضطر لعمل **Context Switch** لتشغيل عملية أخرى (وهو ما يحمل تكلفة خفية في الـ Caches كما أشرنا سابقاً).
        
- **المنهج المتداخل غير المتزامن (Non-Blocking / Asynchronous / Overlapped I/O):**
    
    - تصدر العملية طلب الـ I/O إلى النواة عبر الـ DMA (Direct Memory Access)، وتستمر فوراً في معالجة طلبات أخرى دون أن تنتظر.
        
    - عندما تنتهي شريحة الـ Hardware الخاصة بالـ Disk أو الـ Network من نقل البيانات، ترسل تنبيهاً للنواة عبر **Interrupt**.
        
    - تقوم النواة بإشعار التطبيق (عبر آليات مثل `epoll` في Linux)، ليعود التطبيق لمعالجة النتيجة.
        

 🛠️ **كيف تتجلى هذه القاعدة ذهبياً في بيئة الـ DevOps والأنظمة؟**

1. **نموذج الأحداث في Nginx مقابل Apache التقليدي:**
    
    - **Apache (Process-per-Request):** كان ينشئ Process أو Thread لكل مستخدم. عندما ينتظر المستخدم قراءة ملف من القرص، يظل الـ Thread معطلاً ومحجوزاً في الذاكرة.
        
    - **Nginx (Event-Driven / I/O Overlapping):** يعمل بـ Worker واحد لكل core مستخدماً `epoll`. يستقبل آلاف الطلبات، يرسل طلبات الـ I/O للـ Kernel، وينتقل في **نفس الميكروثانية** لمعالجة طلب آخر! لذلك يستطيع Nginx التعامل مع $100,000+$ طلب بنفس كمية الـ RAM التي يحتاجها Apache لـ 1000 طلب فقط.
        
2. **البرمجة غير المتزامنة (Async / Event Loop):**
    
    - هذا هو السر وراء بيئات مثل **Node.js** و **Python (Asyncio/FastAPI)** و **Go (Goroutines with Netpoller)**.
        
    - خيط معالجة واحد (Single Thread) يستطيع خدمة آلاف المستخدمين عن طريق **تداخل (Overlap)** أوقات انتظار الـ I/O بدلاً من التوقف والانتظار.
        
3. **أنظمة الشبكات والتواصل بين الخدمات (Microservices & gRPC):**
    
    - عند إرسال طلب REST API أو gRPC لخدمة أخرى، فإن استخدام الـ **Asynchronous HTTP Clients** يسمح للسيرفر ببدء معالجة طلبات مستخدمين آخرين محلياً بينما ينتظر رد الشبكة القادم من الخدمة البعيدة، بدلاً من استهلاك موارد السيرفر في الانتظار العاطل.

---

## 7.9 غياب العرّاف (No More Oracle)

ينهي الكاتب الفصل بإسقاط **الفرضية الخامسة والأخيرة**:

> "نظام التشغيل يعلم مسبقاً زمن تنفيذ كل عملية!"

**في الواقع الفعلي:** نظام التشغيل لا يملك "بلورة سحرية" ولا يعلم المستقبل؛ عندما يشغل سكريبت Python أو خادم Web، فهو لا يدري هل ينتهي بعد 5 ملي ثانية أم سيمتد لـ 5 ساعات!

- **السؤال المعلق الذي يمهد للفصل الثامن:**
    
    كيف نصمم مجدولاً يحقق أهداف **STCF** في تقليل زمن الإنجاز، وأهداف **RR** في تقليل زمن الاستجابة، **دون أن يعلم مسبقاً طوال العملية؟**
    

الجواب سيكون عبر مجدول **Multi-Level Feedback Queue (MLFQ)** في الفصل الثامن!

## 7.10 الملخص (Summary)

لقد رأينا رحلة تطوير المجدولات من الأساسيات:

1. **FIFO:** بسيطة ولكنها تعاني من Convoy Effect.
    
2. **SJF:** تقلل Turnaround Time بشرط وصول العمليات معاً وعدم وجود قطع.
    
3. **STCF:** الخوارزمية المثالية لتقليل Turnaround Time عبر استخدام القطع (Preemption).
    
4. **Round Robin:** الخوارزمية المثالية للأنظمة التفاعلية لتقليل Response Time عبر تقسيم الوقت إلى شرائح (Time Slices).
    
5. **I/O Overlap:** استغلال الأوقات التي ينتظر فيها البرنامج الـ I/O لتشغيل برامج أخرى.
    

## 🚀 زاوية هندسة الـ DevOps والأنظمة (Senior Perspective)

بصفتك مهندس DevOps، إليك كيف تترجم هذه المفاهيم فوراً في بيئة الإنتاج:

1. **Docker & Kubernetes CPU Throttling (الربط بـ Round Robin & CFS):**
    
    يقوم مجدول Linux CFS بتقسيم الوقت إلى شرائح زمنية default = `100ms`. لو كان تطبيقك يملك `cpu limit: 200m` (أي 20% CPU)، فيحسبها الكيرنل هكذا: يمكنك استخدام المعالج لـ **20ms فقط في كل 100ms**. لو استهلك تطبيقك الـ 20ms في بداية الشريحة، يقطعه نظام التشغيل (**Preemption**) ويجعله ينتظر الـ 80ms المتبقية في حالة **Throttled**، مما يرفع الـ Response Time الخاص بالـ Microservice بشكل خطير جداً!
    
2. **ضبط أسلاك الـ Web Workers (Nginx & Gunicorn):**
    
    - للعمليات المعتمدة على الـ CPU (مثل معالجة الصور والتشفير): اضبط عدد الـ Workers ليساوي عدد الـ CPU Cores لمنع تكلفة الـ Context Switch العالية.
        
    - للعمليات المعتمدة على الـ I/O (مثل تطبيقات الـ Web التي تقرأ من Database): استخدم النمط غير المتزامن (Async/Event-driven مثل Node.js أو Nginx) للاستفادة القصوى من الـ **I/O Overlap** كما في الشكل 7.9.


----
----


# لنقم بحل الأسئلة والتمارين الحسابية (Homework) المرفقة في نهاية الفصل السابع من كتاب OSTEP.


[[Studying_DevOps/Operating Systems - Three Easy Pieces/Virtualization/Ch7 CPU Scheduling/ch7 Related Reads#[Q1.] وانا استفيد ايه لما اكون بعرف احل المسائل دى ؟ كمهندس devops مش كحد بيصمم os|وانا استفيد ايه لما اكون بعرف احل المسائل دى ؟ كمهندس devops مش كحد بيصمم os]]

إليك حل أسئلة وتمارين الفصل السابع (Scheduling: Introduction) من كتاب OSTEP. اعتمدنا في هذه الحسابات على القوانين الأساسية وعلى محاكي `scheduler.py` الخاص بالكتاب.

>أ. زمن الإنجاز (Turnaround Time):
>هو الوقت الإجمالي من لحظة وصول العملية للنظام حتى اكتمال تنفيذها تماماً:

>$$T_{\text{turnaround}} = T_{\text{completion}} - T_{\text{arrival}}$$
>- **الهدف:** تقليل هذا الزمن للحد الأدنى (مقياس ممتاز لعمليات الـ Batch أو الـ Background Jobs).

>ب. زمن الاستجابة (Response Time):

>هو الوقت من لحظة وصول العملية حتى **أول مرة** تأخذ فيها المعالج وتبدأ التنفيذ:
$$T_{\text{response}} = T_{\text{firstrun}} - T_{\text{arrival}}$$
>- **الهدف:** تقليله للحد الأدنى لجعل النظام سريع التفاعل مع المستخدم (Interactive/Time-Sharing).

### السؤال الأول (Question 1)

**المطلوب:** حساب **Response Time** و **Turnaround Time** لثلاث عمليات بأطوال متساوية $(200, 200, 200)$ تصل جميعها في الزمن $t=0$ باستخدام خوارزميتي **FIFO** و **SJF**.

#### الحل:

بما أن جميع العمليات متساوية في الطول وترتيب الوصول، فإن سلوك FIFO و SJF سيكون **مطباقاً تماماً**.

- **الجدول الزمني للتنفيذ:**
    
    - **Job 0:** تبدأ عند $t=0$، تنتهي عند $t=200$.
    - **Job 1:** تبدأ عند $t=200$، تنتهي عند $t=400$.
    - **Job 2:** تبدأ عند $t=400$، تنتهي عند $t=600$.
        
- **حساب زمن الاستجابة (Response Time):**
    
    - $\text{Job 0} = 0 - 0 = 0$
    - $\text{Job 1} = 200 - 0 = 200$
    - $\text{Job 2} = 400 - 0 = 400$
        
    - **المتوسط (Average Response Time):** $\frac{0 + 200 + 400}{3} = \mathbf{200}$
        
- **حساب زمن الإنجاز (Turnaround Time):**
    
    - $\text{Job 0} = 200 - 0 = 200$
    - $\text{Job 1} = 400 - 0 = 400$
    - $\text{Job 2} = 600 - 0 = 600$
        
    - **المتوسط (Average Turnaround Time):** $\frac{200 + 400 + 600}{3} = \mathbf{400}$
        

### السؤال الثاني (Question 2)

**المطلوب:** تنفيذ نفس الحسابات لثلاث عمليات بأطوال مختلفة: $(100, 200, 300)$ مع افتراض وصولها بالترتيب $(100, 200, 300)$.

#### أ. خوارزمية FIFO (تنفذ حسب الترتيب 100 ثم 200 ثم 300):

- **الجدول الزمني:**
    
    - Job 0 (طول 100): تبدأ $t=0$ وتكتمل عند $t=100$.
    - Job 1 (طول 200): تبدأ $t=100$ وتكتمل عند $t=300$.
    - Job 2 (طول 300): تبدأ $t=300$ وتكتمل عند $t=600$.
        
- **Response Time:** $\text{Job 0}=0, \text{Job 1}=100, \text{Job 2}=300 \implies \text{المتوسط} = \frac{0+100+300}{3} = \mathbf{133.33}$
    
- **Turnaround Time:** $\text{Job 0}=100, \text{Job 1}=300, \text{Job 2}=600 \implies \text{المتوسط} = \frac{100+300+600}{3} = \mathbf{333.33}$
    

#### ب. خوارزمية SJF:

بما أن العمليات مرّتبة أصلاً من الأقصر إلى الأطول $(100, 200, 300)$، ستختار SJF نفس الترتيب تماماً.

- **النتائج:** **مطابقة تماماً لـ FIFO** في هذا السيناريو المحدد.
    
    - **متوسط Response Time:** $\mathbf{133.33}$
        
    - **متوسط Turnaround Time:** $\mathbf{333.33}$
        

> **ملاحظة:** إذا كانت العمليات غير مرتبة (مثلاً دخلت 300 أولاً ثم 200 ثم 100)، ستقوم SJF بإعطاء الأولوية للعملية 100 أولاً، مما يقلل متوسط الـ Turnaround بشكل ملحوظ مقارنة بـ FIFO.

### السؤال الثالث (Question 3)

**المطلوب:** حساب التمارين أعلاه للعمليات $(100, 200, 300)$ باستخدام خوارزمية **Round Robin (RR)** بشريحة زمنية **Time-Slice = 1**.

#### الحل:

تتناوب العمليات كل 1ms:

1. عند $t=0$ تعمل Job 0، وعند $t=1$ تعمل Job 1، وعند $t=2$ تعمل Job 2.
    
2. **Response Time (زمن الاستجابة):**
    
    - $\text{Job 0}$ بدأت عند $t=0$
        
    - $\text{Job 1}$ بدأت عند $t=1$
        
    - $\text{Job 2}$ بدأت عند $t=2$
        
    - **المتوسط:** $\frac{0 + 1 + 2}{3} = \mathbf{1.0}$ _(استجابة فورية فائقة!)_
        
3. **Turnaround Time (زمن الإنجاز):**
    
    - تكتمل العمليات الثلاث بالتناوب:
        
        - **Job 0** (طولها 100): تحتاج 100 دورة، وتكتمل عند $t = (100 \times 3) - 2 = \mathbf{298}$.
            
        - **Job 1** (طولها 200): تستمر بعد خروج Job 0 بالتناوب مع Job 2 وتكتمل عند $t = 298 + (100 \times 2) + 1 = \mathbf{499}$.
            
        - **Job 2** (طولها 300): تنفرد بالمعالج في النهاية وتكتمل عند $t = \mathbf{600}$.
            
    - **المتوسط:** $\frac{298 + 499 + 600}{3} = \mathbf{465.67}$
        
        _(لاحظ كيف أن Round Robin حققت زمن استجابة ممتاز 1.0ms، لكنها أسوأ بكثير في Turnaround Time البالغ 465.67ms مقارنة بـ 333.33ms في SJF)._
        

### السؤال الرابع (Question 4)

**السؤال:** في أي الحالات تعطي خوارزمية **SJF** نفس زمن الإنجاز (Turnaround Time) الذي تعطيه **FIFO**؟

**الجواب:**

تعطي الخوارزميتان نفس النتائج في حالتين:

1. عندما تكون **جميع العمليات ذات أطوال متساوية**.
    
2. عندما تصل العمليات للنظام مرتبة تصاعدياً من **الأقصر إلى الأطول** (كما رأينا في السؤال 2).
    

### السؤال الخامس (Question 5)

**السؤال:** في أي الحالات وطول الشرائح الزمنية (Quantum) تعطي خوارزمية **SJF** نفس زمن الاستجابة (Response Time) الذي تعطيه **Round Robin (RR)**؟

**الجواب:**

يتساوى زمن الاستجابة عندما يكون **حجم الشريحة الزمنية (Time-Slice) في RR أكبر من أو يساوي طول أطول عملية في الطابور**.

- عندما تكبر الشريحة الزمنية جداً، تتحول Round Robin فعلياً إلى FIFO/SJF، لأن العملية تستمر حتى تنتهي بالكامل دون أن يُقطع تنفيذها.
    

### السؤال السادس (Question 6)

**السؤال:** ماذا يحدث لـ Response Time في خوارزمية **SJF** عندما تزداد أطوال العمليات؟

**الجواب:**

يزداد متوسط زمن الاستجابة **بشكل طردي (خطّي)** مع زيادة أطوال العمليات.

- **السبب:** في SJF غير القاطعة (Non-Preemptive)، إذا كانت هناك عمليات طويلة تنفذ حالياً، ستضطر العمليات التالية للانتظار وقتاً أطول حتى يأتي دورها لتبدأ.
    

### السؤال السابع (Question 7)

**السؤال:** ماذا يحدث لـ Response Time في **RR** مع زيادة طول الشريحة الزمنية (Quantum)؟ وما هي المعادلة التي تحسب **أسوأ زمن استجابة (Worst-Case Response Time)** لـ $N$ من العمليات؟

**الجواب:**

- **السلوك:** كلما زاد طول الشريحة الزمنية $q$، زاد زمن الاستجابة لسوء التفاعل.
    
- **المعادلة:** إذا كان لدينا عدد $N$ من العمليات وشريحة زمنية طولها $q$، فإن أسوأ زمن انتظرته أخر عملية لتستلم المعالج لأول مرة هو:
    
    $$\text{Worst-Case Response Time} = (N - 1) \times q$$