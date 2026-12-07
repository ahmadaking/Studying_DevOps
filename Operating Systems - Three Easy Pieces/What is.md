[Online devided Book](https://pages.cs.wisc.edu/~remzi/OSTEP/)

![IMG-20260731043544791](../../Attachment/IMG-20260731043544791.png)

اختر **الإصدار الأحدث المتاح، أي v1.10**.

السبب ليس أن هناك اختلافًا جذريًا في المفاهيم الأساسية (Processes, Threads, Virtual Memory, Scheduling)، فهذه لم تتغير. لكن الإصدارات الأحدث من كتاب Operating Systems: Three Easy Pieces تحتوي عادةً على:

- تصحيحات للأخطاء (Errata)
- تحسينات في الشرح
- تحديث بعض الأمثلة والتمارين
- إعادة تنظيم بعض الفصول
- توضيحات إضافية بناءً على ملاحظات القراء والطلاب

---

## هل ستفوتك معلومات مهمة إذا قرأت v0.80؟

لا.

إذا قرأت v0.80 بالكامل وفهمته جيدًا، فستتعلم تقريبًا 95% من المعرفة الأساسية التي تحتاجها.

لكن بما أن الكتاب مجاني ومتاح بأحدث إصدار، فلا يوجد سبب عملي لاختيار النسخة الأقدم.

---

## نصيحة أهم من اختيار النسخة

بالنسبة لمسارك كـ DevOps، لا تحاول قراءة الكتاب من الغلاف إلى الغلاف في البداية.

ركز أولًا على الفصول التالية:

### الجزء الأول

- Introduction
- Processes
- Process API

### الجزء الثاني

- CPU Scheduling
- Multi-Level Feedback Queue (MLFQ)

### الجزء الثالث

- Threads
- Locks
- Condition Variables

### الجزء الرابع

- Address Spaces
- Memory Virtualization
- Paging
- TLB

هذه الفصول وحدها ستجعلك تفهم بعمق:

- Process vs Thread
- Stack vs Heap
- Context Switching
- CPU Usage
- Memory Usage
- OOM
- Deadlocks
- Performance Problems

وهي أكثر ما ستستخدمه يوميًا كمهندس DevOps.

---

لو سألتني عن الترتيب الأمثل لك تحديدًا بعد OSTEP، فسيكون:

1. Operating Systems: Three Easy Pieces
2. Systems Performance
3. BPF Performance Tools
4. Designing Data-Intensive Applications

هذا الترتيب يبني عقلية **Systems/DevOps/SRE Engineer** بشكل تدريجي ومنطقي.


-----

[Q]

وانا بقرا كتاب 
Operating Systems: Three Easy Pieces
تحديدا الفصل
Processes

وجدت تفاصيل دقيقة 
وشعرت انه يتحدث الى شخص سيقوم ببناء نظام تشغيل

فهل انا محتاج الى كل هذه التفاصيل؟



[A]

هذا سؤال مهم جدًا، والإجابة المختصرة:

**لا، أنت لست محتاجًا لكل التفاصيل الموجودة في فصل Processes إذا كان هدفك أن تصبح Mid-Level DevOps Engineer.**

لكن هناك جزءًا من التفاصيل يجب أن تفهمه بعمق، وجزءًا آخر يكفي أن تعرف أنه موجود.

---

# الخطأ الذي يقع فيه كثير من المهندسين

عندما يقرأون كتابًا أكاديميًا مثل:

Operating Systems: Three Easy Pieces

يحاولون حفظ كل شيء:

- تفاصيل fork()
- تفاصيل exec()
- تفاصيل wait()
- كيف يبني الكيرنل Process Table
- كيف ينسخ Address Space
- تفاصيل PCB

ثم بعد شهر لا يعرفون لماذا PostgreSQL يستهلك 20GB RAM.

---

# ما الذي تحتاجه كـ DevOps؟

عندما تقرأ فصل Processes، اسأل نفسك دائمًا:

> كيف سيساعدني هذا في فهم ما أراه على Linux؟

---

## يجب أن تفهم بعمق

### 1. ما هي الـ Process؟

أنها:

- Address Space مستقلة
- لها PID
- لها Memory خاصة
- لها File Descriptors
- لها Threads

هذه نقطة أساسية.

---

### 2. Process Lifecycle

افهم:

```
New↓Running↓Sleeping↓Stopped↓Zombie
```

لأنك ستراها فعليًا.

مثال:

```
ps aux
```

وترى:

```
Z
```

يجب أن تعرف أنها Zombie Process.

---

### 3. fork()

ليس مطلوبًا حفظ تفاصيل التنفيذ داخل الكيرنل.

لكن يجب أن تفهم:

```
Parent Process        ↓      fork()        ↓Child Process
```

لأن:

- Nginx
- PostgreSQL
- Odoo Workers

كلها تستخدم نماذج مبنية على هذه الفكرة.

---

### 4. exec()

مهم جدًا.

افهم أن:

```
fork()↓exec()
```

تعني:

إنشاء Process جديدة ثم تحميل برنامج جديد داخلها.

---

### 5. Process Memory

هذه أهم نقطة بالنسبة لك.

افهم:

```
CodeDataHeapStack
```

لأن نصف مشاكل Production تتعلق بهذا الموضوع.

---

### 6. Context Switching

افهمه جيدًا.

ليس رياضيًا.

لكن:

- لماذا CPU قد تصبح بطيئة؟
- لماذا كثرة Processes تضر الأداء؟

---

# لا تضيع وقتك كثيرًا في

إذا رأيت شرحًا طويلًا مثل:

```
fork();wait();exec();
```

مع عشرات الأمثلة الأكاديمية.

يكفي أن تفهم الفكرة.

لست بحاجة لأن تصبح مطور Kernel.

---

# كيف أقرأ OSTEP كـ DevOps؟

أنا شخصيًا لو كنت مكانك سأقرأ كل فصل بطريقتين:

---

## القراءة الأولى

اسأل:

> ما المفهوم الرئيسي؟

مثال:

الفصل يتكلم عن Process.

اكتب:

```
Process
- PID
- Memory
- State
- Threads
```

---

## القراءة الثانية

اسأل:

> أين سأرى هذا على Linux؟

مثلاً:

### Process

```
ps
top
htop
```

---

### Memory

```
pmap
cat /proc/PID/status
```

---

### Open Files

```
lsof
```

---

### Threads

```
ps -T
top -H
```

---

# شيء مهم جدًا

عندما تقرأ OSTEP لا تحاول أن تصبح:

> Operating Systems Developer

بل حاول أن تصبح:

> Linux Systems Investigator

أي شخص يستطيع النظر إلى:

```
CPU مرتفعRAM مرتفعةProcess عالقةService بطيئة
```

ثم يفهم ما يحدث داخل النظام.

---

لهذا السبب أقول عادة إن DevOps أو SRE لا يحتاج من OSTEP إلا تقريبًا:

- 20% من التفاصيل
- لكنها تعطيه 80% من الفائدة العملية

أما التفاصيل الدقيقة الخاصة ببناء نظام تشغيل أو كتابة Scheduler أو تطوير Kernel، فهي مفيدة معرفيًا، لكنها ليست ما سيحدد قدرتك على الحصول على وظيفة Mid-Level DevOps خلال الأشهر القادمة.