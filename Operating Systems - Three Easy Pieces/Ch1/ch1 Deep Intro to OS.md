 # الفصل الأول: مقدمة في أنظمة التشغيل (Introduction to Operating Systems)

> 📚 OSTEP Code Repository: [GitHub - ostep-code - Intro chapter](https://github.com/remzi-arpacidusseau/ostep-code/tree/master/intro)

![[Studying_DevOps/Operating Systems - Three Easy Pieces/Ch1/OSTEP-ch1.pdf.pdf|OSTEP-ch1.pdf]]
---



## 1. الفكرة الكبيرة (The Big Picture)

هذا الفصل ليس مجرد "مقدمة نظرية". هو يضع **الإطار الذهني الأساسي** الذي ستبني عليه كل ما ستتعلمه لاحقاً.

الفكرة المركزية بسيطة جداً:

> **نظام التشغيل (Operating System) ليس مجرد برنامج يدير الموارد. هو آلة افتراضية (Virtual Machine) تحول العتاد (Hardware) المعقد إلى واجهة سهلة الاستخدام للتطبيقات.**

الفصل يقدم **ثلاثة مواضيع رئيسية** ستشكل عمود الكتاب:

1. **الافتراضية (Virtualization)** — كيف يجعل نظام التشغيل الموارد المحدودة تبدو غير محدودة
2. **التزامن (Concurrency)** — كيف يتعامل النظام مع أشياء كثيرة تحدث في نفس الوقت
3. **الاستمرارية (Persistence)** — كيف يحافظ النظام على البيانات حتى بعد انقطاع الطاقة
    

---

## 2. المشكلة (The Problem)

### ما المشكلة التي يحاول نظام التشغيل حلها؟

تخيل أنك مطور برمجيات. تكتب برنامجاً بلغة C. ما الذي تريده؟

plain

```plain
┌─────────────────────────────────────────────┐
│  أريد أن أكتب برنامجاً يعمل بشكل مستقل       │
│  أريد ذاكرة خاصة بي لا يمسها أحد             │
│  أريد أن أقرأ من ملف وأكتب فيه              │
│  أريد أن أشغل برنامجين في نفس الوقت         │
│  أريد أن لا أفكر في العتاد أبداً              │
└─────────────────────────────────────────────┘
```

**المشكلة:** العتاد الحقيقي لا يعمل هكذا.

- لديك **معالج واحد (CPU)** لكنك تريد تشغيل عشرات البرامج.
- لديك **ذاكرة فعلية (Physical RAM)** محدودة لكن كل برنامج يريد مساحته الخاصة.
- لديك **قرص واحد (Disk)** لكن عدة برامج تريد الكتابة عليه.
- إذا انقطعت الكهرباء، كل شيء في الذاكرة يختفي.

**نظام التشغيل هو الحل.** هو الوسيط بين التطبيق والعتاد.

---

## 3. Intuition: الفهم البديهي

### النموذج الذهني: المكتبة العامة

تخيل أن نظام التشغيل هو **مكتبة عامة ضخمة**:

plain

```plain
┌─────────────────────────────────────────────┐
│              المكتبة العامة                 │
│  (نظام التشغيل - Operating System)          │
├─────────────────────────────────────────────┤
│  • هناك "غرف دراسة" (CPU Time)              │
│    - كل شخص يحصل على فترة في الغرفة         │
│                                             │
│  • هناك "خزائن خاصة" (Memory)               │
│    - كل شخص يظن أن خزانته هي الوحيدة        │
│                                             │
│  • هناك "أرشيف دائم" (Disk/Files)           │
│    - الكتب تُحفظ حتى لو غلقت المكتبة         │
│                                             │
│  • هناك "حارس أمن" (Protection)             │
│    - لا يمكن لأحد أن يفتح خزانة غيره          │
└─────────────────────────────────────────────┘
```

أنت (التطبيق) لا تفكر في كيفية توزيع الغرف أو كيف تُبنى الخزائن. أنت تطلب خدمة، والمكتبة (نظام التشغيل) تدير التفاصيل.

---

## 4. المفاهيم الأساسية (Core Concepts)

Table

|المفهوم|التوضيح|
|:--|:--|
|**نظام التشغيل (Operating System)**|برنامج خاص يدير العتاد ويوفر واجهات للتطبيقات|
|**الآلة الافتراضية (Virtual Machine)**|النظام يحول موارد فعلية إلى أشكال افتراضية أسهل استخداماً|
|**استدعاء النظام (System Call)**|البوابة التي يمر عبرها التطبيق للوصول إلى خدمات النواة|
|**الافتراضية (Virtualization)**|تقنية جعل مورد فعلي واحد يبدو وكأنه عدة موارد|
|**التزامن (Concurrency)**|التعامل مع أحداث متعددة تحدث في نفس الوقت|
|**الاستمرارية (Persistence)**|الحفاظ على البيانات بعد انقطاع الطاقة أو إعادة التشغيل|
|**إدارة الموارد (Resource Manager)**|دور النظام في توزيع CPU وMemory وDisk بشكل عادل وفعال|
|**الحماية (Protection)**|عزل العمليات عن بعضها لمنع التداخل الضار|
|**نمط المستخدم (User Mode)**|وضع تنفيذ مقيد لا يستطيع الوصول المباشر إلى العتاد|
|**نمط النواة (Kernel Mode)**|وضع تنفيذ كامل الصلاحيات يتحكم في كل شيء|

---

## 5. كيف تعمل؟ (How Does It Work?)

### 5.1 افتراضية المعالج (Virtualizing the CPU)

الكتاب يقدم مثالاً بسيطاً ببرنامج `cpu.c`:

c

```c
while (1) {
    Spin(1);           // ينتظر ثانية
    printf("%s\n", str); // يطبع حرف
}
```

عندما تشغل نسخة واحدة:

plain

```plain
prompt> ./cpu "A"
A
A
A
...
```

عندما تشغل **أربع نسخ في نفس الوقت**:

plain

```plain
prompt> ./cpu A & ./cpu B & ./cpu C & ./cpu D &
A
B
D
C
A
B
D
C
...
```

**السؤال:** كيف يعمل أربع برامج على معالج واحد؟

**الإجابة:** نظام التشغيل يقوم بـ **تبديل سريع (Rapid Switching)**. يشغل A لملي ثانية، ثم B، ثم C، ثم D، ثم يعود إلى A. لأن التبديل سريع جداً (ملايين المرات في الثانية)، يبدو لك وكأنهم يعملون في نفس الوقت.

> **هذا هو جوهر افتراضية المعالج (CPU Virtualization):** تحويل CPU واحد إلى ما يبدو وكأنه CPUs لا نهائية.

### 5.2 افتراضية الذاكرة (Virtualizing Memory)

المثال الثاني: برنامج `mem.c`:

c

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main(void)
{
    int *p = malloc(sizeof(int));  // يخصص ذاكرة

    if (p == NULL) {
        return 1;
    }

    printf("address: %p\n", (void *)p);   // يطبع العنوان

    *p = 0;

    while (1) {
        *p = *p + 1;
       // printf("p: %d\n", *p);
        printf("address: %p\n", (void *)p);
        printf("value: %d\n", *p);
        sleep(1);
    }

    free(p);

    return 0;
}
```

عند تشغيل نسختين:

plain

```plain
(24113) address: 0x200000    ← النسخة الأولى
(24114) address: 0x200000    ← النسخة الثانية (نفس العنوان!)
(24113) p: 1
(24114) p: 1
(24113) p: 2
(24114) p: 2
```

**السؤال:** كيف يمكن لعمليتين أن يستخدما **نفس العنوان** 0x200000 دون أن تتداخلا؟

**الإجابة:** العنوان 0x200000 ليس عنواناً فعلياً (Physical). هو **عنوان افتراضي (Virtual Address)**. كل عملية لديها **مساحة عنوان خاصة (Private Address Space)**. النواة تترجم هذا العنوان الافتراضي إلى عنوان فعلي مختلف في الذاكرة الفعلية (RAM).

plain

```plain
┌─────────────────┐         ┌─────────────────┐
│  العملية A      │         │  العملية B      │
│  Virtual:       │         │  Virtual:       │
│  0x200000 ──────┼────┐    │  0x200000 ──────┼────┐
└─────────────────┘    │    └─────────────────┘    │
                       ↓                           ↓
              ┌──────────────┐            ┌──────────────┐
              │ Physical:    │            │ Physical:    │
              │ 0x100000     │            │ 0x200000     │
              └──────────────┘            └──────────────┘
              
              (عنوانان فعليان مختلفان!)
```

> **هذا هو جوهر افتراضية الذاكرة (Memory Virtualization):** كل عملية تظن أن لديها الذاكرة كلها لنفسها.

الموضوع تقريبًا:

```
*p
 │
 ↓
Virtual Address
 │
 ↓
MMU
 │
 ↓
Page Table
 │
 ↓
Physical Address
 │
 ↓
RAM
```

وهنا تدخل مفاهيم مهمة جدًا لاحقًا:

- Pages
- Page Tables
- TLB
- MMU
- Page Fault
- Demand Paging
- Swapping

وكلها مبنية على هذه الفكرة.

### 5.3 التزامن (Concurrency)


هنا OSTEP ينتقل من سؤال:

> كيف نجعل الموارد تبدو أكبر؟

إلى:

> كيف نتعامل مع عدة عمليات تنفيذ تحدث معًا؟

وهنا يجب أن تفرق بين:

#### Parallelism

حاجتان تحدثان **فعليًا في نفس اللحظة**.

مثلاً:

```
Core 1 → Thread A
Core 2 → Thread B
```

#### Concurrency

حاجات متعددة **تتقدم خلال نفس الفترة الزمنية**، وقد يتم التبديل بينها.

على Core واحد:

```
A → B → A → B → A → B
```

إذن:

> **Concurrency لا تعني بالضرورة Parallelism.**

دي نقطة مهمة جدًا.


المثال الثالث: برنامج `threads.c`:
```c
#include <stdio.h>
#include <stdlib.h>
#include "common.h"
#include "common_threads.h"

volatile int counter = 0;
int loops;

void *worker(void *arg) {
int i;
for (i = 0; i < loops; i++) {
 counter++;
 }
 return NULL;
 }

int main(int argc, char *argv[]) {
 if (argc != 2) {
 fprintf(stderr, "usage: threads <value>\n");
 exit(1);
 }
 loops = atoi(argv[1]);
 pthread_t p1, p2;
 printf("Initial value : %d\n", counter);

 Pthread_create(&p1, NULL, worker, NULL);
 Pthread_create(&p2, NULL, worker, NULL);
 Pthread_join(p1, NULL);
 Pthread_join(p2, NULL);
 printf("Final value : %d\n", counter);
 return 0;
 }
```

c

```c
volatile int counter = 0;

void *worker(void *arg) {
    for (int i = 0; i < loops; i++) {
        counter++;  // يبدو بسيطاً...
    }
}
```


الـ Process يمكن أن تحتوي على عدة Threads:

```
Process
│
├── Thread 1
├── Thread 2
├── Thread 3
└── Thread 4
```

والـ Threads داخل نفس Process **تشترك في نفس address space**.

وهنا تبدأ المشكلة.

مثلاً:

```
int counter = 0;
```

Thread A وThread B يستطيعان الوصول إلى:

```
counter
```

لأنهما داخل نفس Process.



عند تشغيل خيطين (Threads) يقوم كل منهما بـ `counter++` مليون مرة:

plain

```plain
loops = 1000000
النتيجة المتوقعة: 2000000
النتيجة الفعلية:  1430292 (أو أي رقم أقل!)
```

**لماذا؟**  
`counter++` ليست عملية واحدة. هي ثلاث تعليمات على مستوى المعالج:

1. **Load:** اقرأ قيمة counter من الذاكرة إلى سجل (Register)
2. **Increment:** زِد السجل
3. **Store:** اكتب السجل مرة أخرى إلى الذاكرة
    

plain

```plain
الخيط A:              الخيط B:
  Load (0)              [ينتظر]
  Increment (1)         [ينتظر]
  [ينقطع]               Load (0)  ← قرأ القيمة القديمة!
  [ينتظر]               Increment (1)
  Store (1)             [ينقطع]
  [ينتظر]               Store (1)  ← الكتابة فوقت قيمة A!
  
النتيجة: counter = 1 بدلاً من 2
```
وهذا يسمى:

> **Race Condition**


> **هذا هو جوهر التزامن (Concurrency):** عندما يتشارك عدة مسارات تنفيذ (Threads/Processes) نفس البيانات، تحدث Race Conditions إذا لم يتم التنسيق.


**ما هي Race Condition؟**

ببساطة:

> النتيجة تعتمد على **ترتيب تنفيذ العمليات**.

وهذا خطير جدًا.

مثلاً:

```
Thread A                  Thread B

read balance = 100        read balance = 100
withdraw 50               withdraw 80
write 50                  write 20
```

النتيجة النهائية:

```
20
```

مع أن المفترض:

```
100 - 50 - 80 = -30
```

طبعًا المثال البنكي يحتاج قواعد إضافية، لكن الفكرة هي أن الاثنين قرآ **نفس الحالة القديمة** ثم كتب كل منهما نتيجة مبنية عليها.

---

#### إذن لماذا نحتاج Synchronization؟

نريد أن نقول:

> عندما يدخل Thread إلى جزء حساس من البيانات، لا تسمح للـ Thread الآخر أن يتدخل بطريقة تكسر العملية.

وهنا يظهر مفهوم:

**Critical Section**

مثلاً:

```
counter++;
```

هو جزء حساس.

نريد:

```
Thread A
   │
   ↓
[ Critical Section ]
counter++
   │
   ↓
   unlock
```

وبينما A داخله:

```
Thread B
   │
   ↓
   WAIT
```

---

#### وهنا يأتي الـ Mutex

أشهر primitive للتزامن:

```
Mutex
```

اختصارًا:

> Mutual Exclusion

الفكرة:

```
              Mutex
                │
       ┌────────┴────────┐
       ↓                 ↓
   Thread A           Thread B
       │                 │
     lock              wait
       │
 counter++
       │
    unlock
                         │
                       lock
                         │
                     counter++
```

النتيجة تصبح صحيحة.

---

**لكن هنا تظهر مفارقة جميلة جدًا في OSTEP**

لاحظ أن:

**Virtual Memory**

تعطي كل Process **illusion** بأنها تملك Memory خاصة بها.

```
Process A → private address space
Process B → private address space
```

أما:

**Concurrency**

في كثير من الحالات، أنت **تريد العكس**.

تريد Threads تشترك في نفس memory:

```
           Shared Memory
               │
       ┌───────┴───────┐
       ↓               ↓
   Thread A         Thread B
```

لكن مشاركة الـ memory تخلق مشاكل:

```
Shared data
     ↓
Race condition
     ↓
Synchronization
     ↓
Mutex / Lock / Semaphore / Condition Variable
```

---

### 5.4 الاستمرارية (Persistence)

المثال الرابع: برنامج `io.c`:

c

```c
int fd = open("/tmp/file", O_WRONLY|O_CREAT|O_TRUNC, S_IRWXU);
write(fd, "hello world\n", 12);
close(fd);
```

**ما الذي يحدث فعلياً؟**

plain

```plain
Application (io.c)
       ↓
System Call: open()
       ↓
Kernel: File System Layer
       ↓
VFS (Virtual File System)
       ↓
ext4 / xfs / btrfs driver
       ↓
Block Layer
       ↓
Storage Driver (SATA/NVMe/SCSI)
       ↓
Hardware: SSD / HDD
```

**لماذا "Persistence" مهمة؟**  
الذاكرة (RAM) **متقلبة (Volatile)**. إذا انقطعت الكهرباء، كل شيء في RAM يختفي. القرص (Disk) **دائم (Persistent)**. نظام الملفات (File System) يضمن أن البيانات تُكتب بطريقة آمنة حتى لو حدث عطل.

> **ملاحظة مهمة:** نظام الملفات لا يكتب على القرص فوراً دائماً. قد يؤجل الكتابة (Buffering) لتحسين الأداء، لكنه يستخدم تقنيات مثل **Journaling** أو **Copy-on-Write** لضمان عدم فقدان البيانات عند الأعطال.

---

## 6. ماذا يحدث فعليًا؟ (What Actually Happens?)

### السيناريو: تشغيل `./cpu "A"`

**التسلسل من الأعلى إلى الأسفل:**

plain

```plain
User Space (مساحة المستخدم)
├─ Shell (bash) يقرأ الأمر
├─ Shell يستدعي fork() ← System Call
│
Kernel Space (مساحة النواة)
├─ fork() ينشئ Process جديد
├─ execve() يحمّل البرنامج cpu.c
├─ Scheduler يضع العملية في Run Queue
├─ Timer Interrupt كل 1ms (HZ=1000)
│  └─ Scheduler يقرر: هل نستمر أم نبدل؟
│
Hardware (العتاد)
├─ CPU ينفذ التعليمات
├─ APIC Timer ينتهي العد
├─ Interrupt يُطلق
└─ CPU ينتقل إلى Kernel Mode
```

**التفاصيل الدقيقة:**

1. **bash** يستدعي `fork()` → النواة تنسخ Process Control Block (PCB)
    
2. **bash** يستدعي `execve("./cpu", ...)` → النواة تُحمّل البرنامج من القرص إلى الذاكرة
    
3. **CPU** يبدأ بتنفيذ `main()` في **User Mode**
    
4. **`Spin(1)`** يستدعي `gettimeofday()` بشكل متكرر → System Calls
    
5. **`printf()`** يستدعي `write(1, ...)` → System Call → Kernel يكتب إلى Terminal
    
6. **Timer Interrupt** يُطلق → CPU ينتقل إلى **Kernel Mode** → Scheduler يقرر
    
7. إذا كان هناك عمليات أخرى تنتظر، يحدث **Context Switch**
    

---

## 7. Linux (Linux Implementation)

### كيف يظهر هذا في لينكس؟

#### افتراضية المعالج (CPU Virtualization)

bash

```bash
# رؤية العمليات التي تعمل حالياً
ps aux

# رؤية الجدولة (Scheduling)
cat /proc/<PID>/sched

# رؤية إحصائيات السياق (Context Switches)
cat /proc/<PID>/status | grep ctxt
# voluntary_ctxt_switches: 42
# nonvoluntary_ctxt_switches: 15
```

#### افتراضية الذاكرة (Memory Virtualization)

bash

```bash
# رؤية مساحة العنوان الافتراضية لعملية
cat /proc/<PID>/maps

# رؤية استخدام الذاكرة
cat /proc/<PID>/status | grep Vm
# VmSize:  15432 kB  (الإجمالي الافتراضي)
# VmRSS:    8234 kB  (الفعلي في RAM)
```

#### الاستمرارية (Persistence)

bash

```bash
# رؤية الملفات المفتوحة
lsof -p <PID>

# رؤية نظام الملفات
df -h
mount | grep ext4

# رؤية I/O على القرص
iostat -x 1
```

#### التزامن (Concurrency)

bash

```bash
# رؤية الخيوط (Threads) لعملية
ps -eLf | grep <PROCESS_NAME>
# LWP = Light Weight Process (Thread ID في لينكس)

# رؤية Locks
cat /proc/locks
```

### System Calls في لينكس

الفصل يذكر أن نظام التشغيل يوفر **مئات استدعاءات النظام (System Calls)**. في لينكس:

bash

```bash
# عدد System Calls
man syscalls | grep -c "^       [a-z]"
# ~300-400 syscall

# أمثلة شائعة:
# fork(), execve(), open(), read(), write(), mmap(), clone(), exit()
```

**الفرق بين System Call و Function Call:**

- **Function Call:** يبقى في نفس مساحة الذاكرة، نفس مستوى الصلاحيات.
    
- **System Call:** ينتقل من **User Mode** إلى **Kernel Mode** عبر **Trap Instruction** (مثل `syscall` في x86_64). يغير مستوى الصلاحيات ويستخدم Kernel Stack منفصل.
    

---

## 8. DevOps Connection: الربط بالبنية التحتية

### لماذا يهمك هذا كمهندس DevOps؟

plain

```plain
┌─────────────────────────────────────────────┐
│           Infrastructure / DevOps           │
├─────────────────────────────────────────────┤
│  • Docker Container = Process + Namespaces  │
│    - CPU Virtualization → cgroup shares     │
│    - Memory Virtualization → cgroup limits  │
│    - Persistence → Volumes                  │
│                                             │
│  • Kubernetes Pod = مجموعة Processes        │
│    - Scheduler يقرر أين يضع الـ Pod         │
│    - Resource Requests = CPU/Memory shares  │
│                                             │
│  • PostgreSQL                               │
│    - Processes (postmaster + workers)       │
│    - Shared Memory (Concurrency)            │
│    - WAL (Write-Ahead Log = Persistence)    │
│                                             │
│  • Nginx                                    │
│    - Master Process + Worker Processes      │
│    - Virtual Memory per worker              │
│    - File descriptors for connections       │
└─────────────────────────────────────────────┘
```

### مثال: Odoo على لينكس

plain

```plain
Client
   ↓
Nginx (Reverse Proxy)
   ↓
Odoo (Python Application)
   ├─ Main Process (PID 1 in container)
   ├─ Worker 1 (handles HTTP request)
   ├─ Worker 2 (handles HTTP request)
   └─ Worker 3 (handles HTTP request)
      ↓
   PostgreSQL (Database)
      ├─ Postmaster Process
      ├─ Background Writer
      ├─ WAL Writer
      └─ Connection Process
         ↓
      Linux Kernel
         ├─ CPU Scheduler (CFS)
         ├─ Memory Manager (VM)
         ├─ File System (ext4)
         └─ Network Stack
            ↓
         Hardware
```

**كل طبقة في هذا المخطط تعتمد على مفاهيم الفصل الأول:**

- **Workers** = CPU Virtualization (النظام يوزع الوقت بينهم)
    
- **PostgreSQL Shared Memory** = Memory Virtualization + Concurrency
    
- **WAL / Data Files** = Persistence
    
- **Docker Container** = Process + Protection (Namespaces + cgroups)
    

---

## 9. Production Example: سيناريو إنتاجي واقعي

### السيناريو

plain

```plain
الخادم: Ubuntu 22.04, 8 Cores, 32GB RAM
التطبيق: Microservices على Kubernetes
المشكلة: أحد الـ Pods يتصرف بشكل غريب
```

### التحقيق

**الخطوة 1: هل هذا Process أم Thread؟**

bash

```bash
# داخل الـ Pod
ps -eLf
# UID   PID  PPID   LWP  C NLWP STIME TTY    TIME CMD
# root    1     0     1  0    5 10:00 ?      00:00:01 python app.py
# root    1     0     2  0    5 10:00 ?      00:00:00 python app.py
# root    1     0     3  0    5 10:00 ?      00:00:00 python app.py
```

NLWP = 5 يعني 5 Threads. PID = 1 هو الـ Main Thread.

**الخطوة 2: هل يتشاركون الذاكرة؟**

bash

```bash
cat /proc/1/maps | head -5
# كل Threads لها نفس الـ maps لأنها في نفس الـ Process
# لكن Stack مختلف لكل Thread
```

**الخطوة 3: هل هناك Race Condition؟**

bash

```bash
# إذا كان التطبيق يستخدم Shared Memory بين Threads
# ولا يستخدم Locks، قد نرى بيانات تالفة
# هذا يظهر في Logs كـ "inconsistent state"
```

**الخطوة 4: Persistence**

bash

```bash
# هل الـ Pod يكتب إلى Disk؟
# في Kubernetes، الـ Container filesystem مؤقت (ephemeral)
# إذا لم يستخدم PersistentVolume، البيانات تُفقد عند إعادة التشغيل

kubectl exec -it <pod> -- ls /app/data
# إذا وجدت ملفات هنا، اسأل: هل هذه Persistent؟
```

---

## 10. Troubleshooting: منهجية التحقيق

### السيناريو: "التطبيق لا يستجيب"

Text

```text
العرض (Symptom): التطبيق لا يستجيب للطلبات
   ↓
الفرضيات (Hypotheses):
   ├─ CPU: هل العملية تستهلك كل CPU؟
   ├─ Memory: هل نفدت الذاكرة؟ (OOM)
   ├─ Disk: هل I/O بطيء؟
   ├─ Network: هل الاتصال مقطوع؟
   └─ Concurrency: هل هناك Deadlock؟
   ↓
مفاهيم نظام التشغيل (OS Concepts):
   ├─ CPU Scheduling (Run Queue)
   ├─ Memory Virtualization (RSS vs VSZ)
   ├─ File System (Open FDs)
   ├─ Network Stack (Sockets)
   └─ Concurrency Primitives (Locks, Mutexes)
   ↓
الأدلة (Evidence):
   ├─ top / htop (CPU%, MEM%)
   ├─ vmstat 1 (r, b, wa, so)
   ├─ cat /proc/<PID>/status (State, FDSize)
   ├─ ss -tlnp (Listening sockets)
   └─ strace -p <PID> (System calls)
   ↓
التفسير (Interpretation):
   "State = D (Uninterruptible Sleep) → ينتظر I/O"
   "wa = 80% → Disk Bottleneck"
   "r = 20 → CPU Saturation"
   ↓
السبب الجذري (Root Cause):
   يعتمد على الأدلة...
   ↓
العلاج (Remediation):
   يعتمد على السبب...
   ↓
التحقق (Verification):
   مراقبة المقاييس بعد التغيير
```

---

## 11. Common Misconceptions: المفاهيم الخاطئة الشائعة

### ❌ الخطأ 1: "نظام التشغيل هو مجرد واجهة رسومية (GUI)"

**لماذا هو خطأ؟**  
الواجهة الرسومية (GNOME, KDE, Windows Desktop) هي **تطبيق** يعمل فوق نظام التشغيل. نظام التشغيل الحقيقي هو النواة (Kernel) التي تعمل حتى في الخوادم بدون شاشة (Headless Servers).

**الفهم الصحيح:**  
النواة (Kernel) هي نظام التشغيل. كل شيء آخر (Shell, GUI, Utilities) هو User Space.

---

### ❌ الخطأ 2: "البرنامج (Program) هو نفسه العملية (Process)"

**لماذا هو خطأ؟**  
البرنامج هو **ملف ثابت** على القرص (Binary). العملية هي **نسخة شغالة** من البرنامج في الذاكرة مع حالتها (Registers, Memory, Open Files).

**الفهم الصحيح:**  
يمكن أن يكون لديك برنامج واحد (`nginx`) وعشرات العمليات الشغالة منه.

---

### ❌ الخطأ 3: "الحاوية (Container) هي آلة افتراضية خفيفة (Lightweight VM)"

**لماذا هو خطأ؟**  
الـ VM تعزل **العتاد** (Hardware Isolation عبر Hypervisor). الـ Container هي **عمليات (Processes)** عادية تستخدم Namespaces للعزل وcgroups للتحكم. لا يوجد Virtual Hardware.

**الفهم الصحيح:**  
Container = Process + Namespaces + cgroups + Layered FS. VM = Hardware Virtualization.

---

### ❌ الخطأ 4: "الذاكرة الحرة (Free Memory) هي الذاكرة المتاحة (Available Memory)"

**لماذا هو خطأ؟**  
لينكس يستخدم الذاكرة غير المستخدمة لـ **Page Cache** (تخزين ملفات مؤقت). `free` يظهر "free" منخفضاً لكن "available" مرتفعاً. Page Cache يُفرغ فوراً عند الحاجة.

**الفهم الصحيح:**  
انظر إلى `available` في `free -h`، ليس `free`.

---

### ❌ الخطأ 5: "System Call هو نفسه Function Call عادي"

**لماذا هو خطأ؟**  
Function Call يبقى في User Space. System Call ينتقل إلى Kernel Mode عبر Trap، ويغير مستوى الصلاحيات، ويستخدم Kernel Stack مختلف.

**الفهم الصحيح:**  
System Call أبطأ بكثير من Function Call بسبب تبديل الوضع (Mode Switch).

---

## 12. Mental Model: النموذج الذهني

### النموذج الأول: الطبقات (The Layer Cake)

plain

```plain
┌─────────────────────────────┐
│     Applications            │
│  (Chrome, Nginx, PostgreSQL)│
├─────────────────────────────┤
│     User Space Libraries    │
│  (libc, glibc, musl)        │
├─────────────────────────────┤
│     System Calls            │
│  (open, read, write, fork)  │
├─────────────────────────────┤
│     Kernel                  │
│  ├─ Scheduler               │
│  ├─ Memory Manager          │
│  ├─ File System             │
│  ├─ Network Stack           │
│  └─ Device Drivers          │
├─────────────────────────────┤
│     Hardware                │
│  (CPU, RAM, Disk, NIC)      │
└─────────────────────────────┘
```

**القاعدة:** كل طبقة تتحدث فقط مع الطبقة التي تحتها. التطبيق لا يتحدث مباشرة مع العتاد.

### النموذج الثاني: الآلة الافتراضية (The Virtual Machine)

plain

```plain
العتاد الفعلي (Physical Hardware)
        ↓
    [Kernel / Hypervisor]
        ↓
┌─────────────────────────────┐
│    الآلة الافتراضية         │
│  • CPUs افتراضية            │
│  • ذاكرة افتراضية           │
│  • أقراص افتراضية           │
│  • شبكات افتراضية           │
└─────────────────────────────┘
        ↓
    [التطبيقات]
```

### النموذج الثالث: المدير (The Manager)

plain

```plain
نظام التشغيل = مدير مكتبة ضخم

├─ يوزع الوقت (CPU Scheduling)
├─ يوزع المساحات (Memory Management)
├─ يدير الأرشيف (File System)
├─ يحمي الخزائن (Protection/Isolation)
└─ يتعامل مع الطوارئ (Interrupts/Exceptions)
```

---

## 13. Interview Questions: أسئلة المقابلات

### السؤال 1: ما هو نظام التشغيل (Operating System)؟

**الإجابة:** نظام التشغيل هو برنامج خاص يعمل كوسيط بين التطبيقات والعتاد. يقوم بثلاثة أدوار رئيسية: (1) افتراضية الموارد (Virtualization) لتسهيل الاستخدام، (2) إدارة الموارد (Resource Management) للعدالة والكفاءة، (3) الحماية (Protection) لعزل العمليات.

---

### السؤال 2: ما الفرق بين Program و Process؟

**الإجابة:** Program هو ملف ثابت على القرص (Binary Executable). Process هو نسخة شغالة من البرنامج في الذاكرة، مع حالتها الخاصة (Registers, Memory, File Descriptors, PID).

---

### السؤال 3: ما هي System Call؟ وكيف تختلف عن Function Call؟

**الإجابة:** System Call هي البوابة التي يستخدمها التطبيق لطلب خدمات من النواة. تختلف عن Function Call لأنها تنتقل من User Mode إلى Kernel Mode عبر Trap Instruction، وتغير مستوى الصلاحيات (Privilege Level)، وتستخدم Kernel Stack منفصل.

---

### السؤال 4: كيف يمكن لتطبيقين استخدام نفس العنوان في الذاكرة دون تداخل؟

**الإجابة:** بفضل **الذاكرة الافتراضية (Virtual Memory)**. كل عملية لديها مساحة عنوان خاصة (Private Address Space). النواة تترجم العناوين الافتراضية إلى عناوين فعلية مختلفة عبر **Page Tables**.

---

### السؤال 5: لماذا قد يعطي برنامج متعدد الخيوط (Multi-threaded) نتيجة خاطئة عندما يتشارك الخيوط في متغير؟

**الإجابة:** بسبب **Race Condition**. عملية مثل `counter++` تتكون من ثلاث تعليمات (Load, Increment, Store). إذا تداخل تنفيذ خيطين، قد يقرأ أحدهما قيمة قديمة ويكتب فوق تحديث الآخر.

---

### السؤال 6: ما الفرق بين Container و VM؟

**الإجابة:** VM تستخدم Hardware Virtualization (Hypervisor) وتشغل Kernel كاملاً لكل VM. Container هي Process عادية تستخدم Linux Namespaces للعزل وcgroups للتحكم في الموارد. Container يشارك Kernel مع الـ Host.

---

## 14. Practice: تمارين عملية

### التمرين 1: راقب افتراضية المعالج

bash

```bash
# 1. افتح طرفيتين (Terminals)

# في الطرفية الأولى:
yes > /dev/null &

# في الطرفية الثانية:
top

# 2. ما الذي تراه؟
# هل الـ yes process تأخذ 100% CPU؟
# افتح 4 نسخ: yes > /dev/null & (أربع مرات)
# ماذا يحدث لاستخدام CPU لكل نسخة؟
# (يجب أن تقترب كل نسخة من 25% على 4-core machine)
```

### التمرين 2: راقب افتراضية الذاكرة

bash

```bash
# 1. شغل هذا البرنامج البسيط:
cat > /tmp/mem_test.c << 'EOF'
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main() {
    int *p = malloc(sizeof(int));
    printf("PID: %d, Address: %p\n", getpid(), p);
    *p = 42;
    while(1) sleep(1);
    return 0;
}
EOF

gcc /tmp/mem_test.c -o /tmp/mem_test
/tmp/mem_test &
/tmp/mem_test &

# 2. راقب العناوين:
# هل العنوانان متطابقان؟
# cat /proc/<PID1>/maps | grep heap
# cat /proc/<PID2>/maps | grep heap

# 3. اكتشف:
# هل العنوان الافتراضي متطابق؟
# هل العنوان الفعلي متطابق؟ (تلميح: /proc/<PID>/pagemap)
```

### التمرين 3: راقب System Calls

bash

```bash
# استخدم strace لرؤية System Calls:
strace -c ls /tmp

# ما هي أكثر System Calls شيوعاً؟
# (غالباً: openat, close, read, write, mmap, mprotect)

# راقب عملية حية:
strace -p <PID_OF_ANY_PROCESS>

# ما الذي تلاحظه؟
```

### التمرين 4: فهم Concurrency

bash

```bash
# اكتب هذا البرنامج وشغله:
cat > /tmp/race.c << 'EOF'
#include <stdio.h>
#include <pthread.h>

volatile int counter = 0;
#define LOOPS 1000000

void *worker(void *arg) {
    for (int i = 0; i < LOOPS; i++) counter++;
    return NULL;
}

int main() {
    pthread_t p1, p2;
    pthread_create(&p1, NULL, worker, NULL);
    pthread_create(&p2, NULL, worker, NULL);
    pthread_join(p1, NULL);
    pthread_join(p2, NULL);
    printf("Expected: %d, Got: %d\n", 2*LOOPS, counter);
    return 0;
}
EOF

gcc /tmp/race.c -o /tmp/race -pthread
/tmp/race

# شغله 10 مرات. ما النتائج؟
# هل تحصل دائماً على 2000000؟
```

---

## الخلاصة النهائية

Table

|الموضوع|الدرس الأساسي|
|:--|:--|
|**الافتراضية (Virtualization)**|تحويل موارد فعلية محدودة إلى موارد افتراضية تبدو غير محدودة|
|**CPU Virtualization**|تبديل سريع بين العمليات يجعل CPU واحداً يبدو وكأنه عدة CPUs|
|**Memory Virtualization**|كل عملية ترى مساحة عنوان خاصة، مع أن الذاكرة الفعلية مشتركة|
|**التزامن (Concurrency)**|عندما يتشارك عدة مسارات تنفيذ في البيانات، تحدث Race Conditions|
|**الاستمرارية (Persistence)**|نظام الملفات يحول الذاكرة المتقلبة إلى تخزين دائم|
|**نظام التشغيل**|آلة افتراضية + مدير موارد + حامي عزل|

> **النظرة الذهنية النهائية:**  
> عندما تنظر إلى أي خادم إنتاجي، تذكر أن كل شيء — من Docker Container إلى PostgreSQL Query — يمر عبر نفس الطبقات: **Application → System Call → Kernel → Hardware**. فهم هذه الطبقات يعني الفرق بين مهندس يخمن، ومهندس يعرف بالضبط ما يجري.