## الجزء الأول: كود التزامن (Concurrency Code)
c

```c
volatile int counter = 0;

void *worker(void *arg) {
    for (int i = 0; i < loops; i++) {
        counter++;
    }
}
```


### السطر 1: `volatile int counter = 0;`

#### ماذا يعني هذا السطر؟

c

```c
volatile int counter = 0;
```

Table

|العنصر|المعنى|
|:--|:--|
|`volatile`|مؤهل (Qualifier) يخبر المترجم: **"لا تتحسس الذكاء مع هذا المتغير"**|
|`int`|نوع البيانات: عدد صحيح 32 بت|
|`counter`|اسم المتغير|
|`= 0`|القيمة الابتدائية|

#### لماذا نستخدم `volatile`؟

**المشكلة:** المترجم (Compiler) ذكي جداً. إذا رأى متغيراً يتغير في loop، قد يقرر "تحسين" الكود بتخزينه في سجل (Register) بدلاً من قراءته من الذاكرة في كل مرة.

plain

```plain
بدون volatile:
┌─────────────────────────────┐
│  Compiler: "counter ثابت   │
│  في هذه الدالة، سأحفظه     │
│  في register %eax"          │
│                             │
│  النتيجة: كل thread يرى    │
│  نسخته الخاصة في register!  │
└─────────────────────────────┘
```

**مع `volatile`:**  
المترجم **مُجبر** على:

1. قراءة القيمة من الذاكرة في كل مرة (`load`)
    
2. كتابة القيمة إلى الذاكرة في كل مرة (`store`)
    

> **ملاحظة مهمة:** `volatile` **لا يحل** مشكلة Race Condition. هو فقط يضمن أن القراءة/الكتابة تتم فعلاً في الذاكرة، لا في register.

#### ماذا يحدث على مستوى الذاكرة؟

plain

```plain
┌─────────────────────────────────────────────┐
│              Memory Layout                  │
├─────────────────────────────────────────────┤
│  .data segment (Initialized Global Data)    │
│  ┌─────────────────────────────────────┐    │
│  │  counter: 0x00000000                │    │
│  │  (4 bytes, int)                     │    │
│  └─────────────────────────────────────┘    │
│                                             │
│  ملاحظة: هذا المتغير في "مساحة بيانات      │
│  عامة" (Shared Data Segment). كل Threads    │
│  تراه وتتنافس عليه!                         │
└─────────────────────────────────────────────┘
```

---

### السطر 2-5: `void *worker(void *arg) { ... }`

c

```c
void *worker(void *arg) {
    for (int i = 0; i < loops; i++) {
        counter++;
    }
}
```

#### ماذا يفعل هذا الكود؟

- `void *worker(...)`: اسم الدالة `worker`، تُعيد "لا شيء محدد" (`void *`)
- `(void *arg)`: يمكن أن تستقبل مُدخَل واحد، اسمه `arg`

فكّرها كوصفة طبخ: كل مرة تنادي `worker()`، الكمبيوتر يذهب وينفذ الخطوات المكتوبة بداخلها.


هذه **دالة العامل (Worker Function)** التي يُنفذها **خيط (Thread)**. تقوم بزيادة `counter` `loops` مرة.

#### لكن ماذا يحدث فعلياً على مستوى المعالج؟

هذا هو **الجزء الأهم**. الكود يبدو بسيطاً (`counter++`)، لكن المعالج لا يراه كعملية واحدة!

**تفكيك `counter++` إلى تعليمات Assembly:**

asm

```asm
; افترض أن counter موجود في العنوان 0x1000

movl  0x1000, %eax      ; 1. LOAD: اقرأ counter من الذاكرة إلى register %eax
incl  %eax              ; 2. INCREMENT: زِد %eax
movl  %eax, 0x1000      ; 3. STORE: اكتب %eax مرة أخرى إلى الذاكرة
```

**ثلاث تعليمات!** ليست واحدة.

---

#### ماذا يحدث عندما يتنافس خيطان (Thread A و Thread B)؟

plain

```plain
الزمن →
─────────────────────────────────────────────────────────────

Thread A:                    Thread B:
┌─────────────┐              ┌─────────────┐
│ LOAD (0)    │              │             │
│             │ ← ينقطع      │             │
│             │              │ LOAD (0)    │
│             │              │ INCREMENT   │
│             │              │ STORE (1)   │
│             │ ← يستأنف     │             │
│ INCREMENT   │              │             │
│ STORE (1)   │              │             │
└─────────────┘              └─────────────┘

النتيجة: counter = 1 (بدلاً من 2!)
```

**التسلسل الزمني الكامل:**

Table

|الزمن|Thread A|Thread B|counter في الذاكرة|التفسير|
|:--|:--|:--|:--|:--|
|t1|`movl counter, %eax` (0)|—|0|A يقرأ 0|
|t2|ينقطع (Preempted)|—|0|Scheduler يوقف A|
|t3|—|`movl counter, %eax` (0)|0|B يقرأ 0 أيضاً|
|t4|—|`incl %eax` → 1|0|B يزيد|
|t5|—|`movl %eax, counter`|**1**|B يكتب 1|
|t6|يستأنف|—|1|Scheduler يعيد A|
|t7|`incl %eax` → 1|—|1|A يزيد (لكنه قرأ 0!)|
|t8|`movl %eax, counter`|—|**1**|A يكتب 1 فوق 1|

**خسارة!** زيادتان أدتا إلى 1 فقط.

**بالعربي البسيط:** "لدينا صندوق مشترك اسمه `counter` يبدأ من 0. لدينا دالة (وصفة) اسمها worker، إذا نفذتها، تزيد قيمة الصندوق المشترك `loops` مرة".

**المشكلة:** نحن لن نستدعي `worker` مرة واحدة، بل من **خيطين (Threads) في نفس الوقت** — أي شخصين يفتحان نفس الصندوق المشترك ويحاولان الزيادة **في نفس اللحظة تقريباً**.

#### لماذا هذا خطير؟

`counter++` تبدو خطوة واحدة، لكن المعالج فعلياً ينفذها كـ **3 خطوات منفصلة**:

text

```text
1. اقرأ القيمة الحالية من الصندوق (Load)
2. زدها بواحد في يدك (Increment)
3. ضعها مرة أخرى في الصندوق (Store)
```

الآن تخيل شخصين (Thread A وThread B) عند نفس الصندوق، والقيمة الحالية = 0:

text

```text
الوقت 1:  A يقرأ القيمة (0)
الوقت 2:  B يقرأ القيمة (0)   ← لم يرَ تحديث A بعد لأن A لم يكتب بعد!
الوقت 3:  A يزيد في يده → 1
الوقت 4:  B يزيد في يده → 1
الوقت 5:  A يكتب 1 في الصندوق
الوقت 6:  B يكتب 1 في الصندوق (يمسح كتابة A!)
```

**النتيجة النهائية: 1 فقط، رغم أن شخصين زادا القيمة!** هذا اسمه **Race Condition** — "سباق" غير آمن على مورد مشترك.

هذا بالضبط ما يحدث في السيرفرات: مثلاً عمليتان تحاولان تعديل نفس السجل في قاعدة بيانات في نفس اللحظة بدون حماية → بيانات فاسدة.

عندما شغّلنا البرنامج مرتين، كل نسخة رأت نفس العنوان `0x200000`... لكن **كل واحدة كانت تشير فعلياً لمكان مختلف في الذاكرة الفيزيائية الحقيقية**، لأن نظام التشغيل يترجم العنوان لكل عملية بشكل منفصل (هذا هو مفهوم **الذاكرة الافتراضية** من الفصل الأول).

---

#### كيف يرى Linux هذا؟

bash

```bash
# شغل البرنامج وراقبه
gcc race.c -o race -pthread
time ./race

# النتيجة المتوقعة: 2000000
# النتيجة الفعلية: 1430292 (أو أي رقم عشوائي أقل)

# لماذا؟ لأن 570,708 مرة حدث Race Condition!
```

**كيف تتأكد أن المشكلة هي Race Condition؟**

bash

```bash
# استخدم strace لرؤية System Calls
strace -e futex ./race

# سترى مكالمات futex (Fast Userspace muTEX)
# لكن البرنامج أعلاه لا يستخدم locks، لذا لن ترى futex!
```

---

## الجزء الثاني: كود الذاكرة (Memory Code)

c

```c
int *p = malloc(sizeof(int));
printf("address: %p\n", p);
*p = 0;
while (1) {
    *p = *p + 1;
    printf("p: %d\n", *p);
}
```


الرموز الثلاثة اللي تسبب الالتباس:

|الرمز|المعنى|مثال|
|---|---|---|
|`*` عند التعريف|"هذا متغير سيحمل عنوانًا"|`int *p;` → p يحمل عنوان int|
|`&`|"أعطني عنوان هذا المتغير"|`&x` → عنوان x|
|`*` عند الاستخدام|"اذهب للعنوان الذي أحمله، وأحضر/غيّر القيمة هناك"|`*p = 10;` → غيّر قيمة x إلى 10|

جرّب تتخيلها كـ **GPS**:

- `p` = جهاز GPS يحمل إحداثيات مكان معين
- `*p` = "اذهب فعلياً لهذا المكان وشاهد/غيّر ما فيه"
- `&x` = "أعطني إحداثيات x"

**`malloc` — طلب "قطعة أرض" جديدة من الذاكرة:**

c

```c
int *p = malloc(sizeof(int));
```

هذا يعني: "أعطني مساحة فارغة في الذاكرة تكفي لتخزين رقم واحد (int)، وأعطني عنوانها". النظام (عبر نظام التشغيل) يخصص لك مساحة فعلية في **الكومة (Heap)**، ويعيد لك عنوانها فقط — تضعه في `p`.

text

```text
قبل malloc:            بعد malloc:
                        ┌──────────────┐
                        │[مساحة فارغة] │ ← عنوانها 0x200000
                        └──────────────┘
                              ↑
                       p يحمل هذا العنوان
```

`*p = 0;` تعني: "اذهب إلى العنوان الذي يحمله p، وضع فيه القيمة 0".

---


### السطر 1: `int *p = malloc(sizeof(int));`

#### ماذا يحدث هنا؟

c

```c
int *p = malloc(sizeof(int));
```

Table

|العنصر|المعنى|
|:--|:--|
|`int *p`|مؤشر (Pointer) يخزن عنواناً في الذاكرة يشير إلى int|
|`malloc`|استدعاء نظام (Library Call) يطلب ذاكرة من **الكومة (Heap)**|
|`sizeof(int)`|4 بايت (على معظم الأنظمة)|
|`= ...`|العنوان المُعاد يُخزن في `p`|

#### ماذا يحدث على مستوى الذاكرة؟

plain

```plain
┌─────────────────────────────────────────────┐
│              Process Memory Layout           │
├─────────────────────────────────────────────┤
│  Stack ( grows down ↓ )                     │
│  ┌─────────────────────────────────────┐    │
│  │  p: 0x7fff... (8 bytes on 64-bit)   │    │
│  │  (عنوان يشير إلى Heap)              │    │
│  └─────────────────────────────────────┘    │
│                                             │
│  ... (gap) ...                              │
│                                             │
│  Heap ( grows up ↑ )                        │
│  ┌─────────────────────────────────────┐    │
│  │  [4 bytes allocated]                │    │
│  │  العنوان: 0x55a3... (مثال)          │    │
│  │  القيمة: غير مهيأة (garbage)        │    │
│  └─────────────────────────────────────┘    │
└─────────────────────────────────────────────┘
```

**الفرق بين Stack و Heap:**

Table

| |Stack|Heap|
|:--|:--|:--|
|**الإدارة**|تلقائية (Compiler)|يدوية (Programmer)|
|**الحجم**|محدود (8MB افتراضياً)|كبير (حتى GBs)|
|**السرعة**|سريع (مجرد تعديل SP)|بطيء (يطلب من Kernel)|
|**المدى**|محلي للدالة|يبقى حتى `free()`|
|**الاستخدام**|المتغيرات المحلية|البيانات الديناميكية|

#### ماذا يحدث على مستوى النظام؟

plain

```plain
Application
    ↓
malloc() ← Library Call (libc)
    ↓
┌─────────────────────────────────────────┐
│  libc Memory Allocator (ptmalloc2)      │
│  • هل هناك ذاكرة حرة في Heap؟           │
│    → نعم: أعطِ chunk منها                │
│    → لا: اطلب من Kernel                  │
└─────────────────────────────────────────┘
    ↓ (إذا لم تكن هناك ذاكرة كافية)
brk() أو mmap() ← System Call
    ↓
Kernel: Memory Manager
    ↓
├─ هل هناك ذاكرة فعلية (Physical RAM) متاحة؟
├─ هل يمكن تخصيص صفحات (Pages) جديدة؟
└─ تحديث Page Tables
    ↓
Physical RAM allocated (على فكرة: Zero Page!)
```

> **ملاحظة مهمة:** `malloc` لا يطلب ذاكرة من Kernel في كل مرة. libc تحتفظ بـ **Heap** خاص بها. إذا طلبت 4 بايت، قد تأخذ من Pool موجود. إذا نفد الـ Pool، تطلب كتلة كبيرة (مثلاً 128KB) عبر `brk()` أو `mmap()`.

---

### السطر 2: `printf("address: %p\n", p);`

c

```c
printf("address: %p\n", p);
```

**ماذا يطبع هذا؟**  
يطبع **العنوان الافتراضي (Virtual Address)** للمؤشر `p`.

plain

```plain
مثال على الإخراج:
address: 0x55a3b2c4a2a0
```

**هذا ليس عنواناً فعلياً (Physical Address)!**  
هو عنوان في **مساحة العنوان الافتراضية (Virtual Address Space)** للعملية. النواة تترجم هذا إلى عنوان فعلي عبر **Page Tables**.

#### كيف ترى الترجمة في Linux؟

bash

```bash
# العثور على PID
pgrep -f "mem_test"

# رؤية خريطة الذاكرة (Memory Map)
cat /proc/<PID>/maps

# مثال على الإخراج:
# 55a3b2c4a000-55a3b2c4b000 rw-p 00000000 00:00 0   [heap]
# ^^^^^^^^^^^^ ^^^^^^^^^^^^
#  start        end

# العنوان 0x55a3b2c4a2a0 يقع ضمن نطاق [heap]!
```

---

### السطر 3: `*p = 0;`

c

```c
*p = 0;
```

**ماذا يحدث؟**  
**تفكيك المرجع (Dereference)** المؤشر `p`، ثم كتابة القيمة 0 في العنوان المشار إليه.

plain

```plain
قبل:
┌─────────┐     ┌─────────────────┐
│    p    │────→│  [garbage]      │
│0x55a3...│     │  4 bytes (Heap) │
└─────────┘     └─────────────────┘

بعد:
┌─────────┐     ┌─────────────────┐
│    p    │────→│  0x00000000     │
│0x55a3...│     │  (int = 0)      │
└─────────┘     └─────────────────┘
```

---

### السطر 4-7: `while (1) { *p = *p + 1; printf(...); }`

c

```c
while (1) {
    *p = *p + 1;
    printf("p: %d\n", *p);
}
```

#### التفكيك على مستوى Assembly:

asm

```asm
loop:
    ; *p = *p + 1
    movl  (%rdi), %eax      ; LOAD: اقرأ القيمة من العنوان في %eax
    incl  %eax              ; INCREMENT
    movl  %eax, (%rdi)      ; STORE: اكتب القيمة مرة أخرى
    
    ; printf("p: %d\n", *p)
    movl  (%rdi), %esi      ; LOAD: حمل الوسيط الثاني لـ printf
    movl  $format, %edi     ; LOAD: حمل الوسيط الأول (string)
    call  printf            ; System Call (write) داخلياً
    
    jmp   loop              ; كرر إلى ما لا نهاية
```

#### ماذا يحدث في كل تكرار؟

plain

```plain
┌─────────────────────────────────────────────┐
│  CPU Cycles لكل تكرار:                      │
│                                             │
│  1. LOAD من الذاكرة (L1 Cache hit?)         │
│  2. ADD في ALU                                │
│  3. STORE إلى الذاكرة                        │
│  4. LOAD للـ printf arguments                │
│  5. CALL printf → libc → write() syscall    │
│  6. Kernel: write to stdout (tty/vterm)     │
│  7. RETURN from syscall                      │
│  8. JMP loop                                 │
│                                             │
│  إجمالي: ~100-1000 cycle/iteration          │
│  (معظم الوقت يُهدر في printf/syscall!)      │
└─────────────────────────────────────────────┘
```

---

## ماذا يحدث فعلياً؟ (What Actually Happens?)

### السيناريو الكامل: البرنامج يعمل

plain

```plain
User Space
├─ main() يبدأ
├─ malloc(4) → libc → ربما brk()
├─ brk() → System Call → Kernel
│   └─ Kernel: extend heap segment
│   └─ Page Fault Handler: allocate new page
│   └─ Zero-fill the page (security!)
├─ return from syscall
├─ printf() → libc → write(1, ...)
├─ write() → System Call → Kernel
│   └─ Kernel: copy from user buffer to kernel buffer
│   └─ Kernel: tty_write → terminal driver
│   └─ Kernel: wake up terminal process
├─ return from syscall
├─ loop forever...
```

---

## Linux Investigation: أوامر التحقق

### 1. راقب الذاكرة لعملية معينة

bash

```bash
# افترض أن البرنامج يعمل بـ PID 1234

# رؤية خريطة الذاكرة الكاملة
cat /proc/1234/maps

# رؤية إحصائيات الذاكرة
cat /proc/1234/status | grep -E "Vm|Rss"

# مثال:
# VmPeak:    5432 kB  (أقصى استخدام)
# VmSize:    5432 kB  (الحجم الافتراضي)
# VmRSS:     1234 kB  (الفعلي في RAM)
# VmData:    2345 kB  (Heap + Data)
```

### 2. راقب System Calls

bash

```bash
# تتبع System Calls في الوقت الفعلي
strace -p 1234

# ستشاهد:
# write(1, "p: 1\n", 5)     = 5
# write(1, "p: 2\n", 5)     = 5
# write(1, "p: 3\n", 5)     = 5
# ...

# كل printf() تترجم إلى write() System Call!
```

### 3. راقب CPU Usage

bash

```bash
# في Terminal آخر
top -p 1234

# %CPU: إذا كان البرنامج يستخدم printf بكثرة،
# ستجد %CPU منخفضاً! لماذا؟
# لأن معظم الوقت يُهدر في انتظار Terminal I/O
```

### 4. افهم الفرق بين Virtual و Physical

bash

```bash
# تثبيت أداة pagemap (تحتاج root)
sudo apt install pagemap-tools  # أو بناء من المصدر

# رؤية الترجمة الفعلية
sudo cat /proc/1234/pagemap | ...

# أو باستخدام /proc/<PID>/smaps
cat /proc/1234/smaps | grep -A 5 "\[heap\]"
```

---

## DevOps Connection: الربط بالإنتاج

### لماذا يهمك هذا؟

plain

```plain
┌─────────────────────────────────────────────┐
│           Production Server                 │
├─────────────────────────────────────────────┤
│  • Nginx Worker Process                     │
│    - malloc() لكل Request Buffer            │
│    - إذا لم يُحرر (free) → Memory Leak!     │
│                                             │
│  • PostgreSQL Backend Process               │
│    - Shared Memory بين Processes            │
│    - إذا لم يستخدم locks → Data Corruption!│
│                                             │
│  • Python Application (Odoo/Django)         │
│    - GIL (Global Interpreter Lock)          │
│    - يشبه counter++ في خيط واحد فقط!       │
│                                             │
│  • Docker Container                         │
│    - /proc/<PID>/maps معزول عبر Namespaces  │
│    - لكن Kernel Page Tables مشتركة!         │
└─────────────────────────────────────────────┘
```

### مثال: Memory Leak في الإنتاج

bash

```bash
# تطبيق يعمل لأيام ويستهلك ذاكرة أكثر فأكثر
# التحقيق:

# 1. هل الـ Heap ينمو؟
cat /proc/<PID>/status | grep VmData
# كل ساعة: VmData يزيد!

# 2. هل هناك ذاكرة غير مُحررة؟
# استخدام valgrind (في بيئة تطوير):
valgrind --leak-check=full ./myapp

# 3. في الإنتاج: استخدم mallopt أو jemalloc stats
MALLOC_CONF=stats_print:true ./myapp
```

---

## Common Misconceptions: مفاهيم خاطئة

### ❌ الخطأ 1: "`volatile` يجعل الكود Thread-Safe"

**لماذا هو خطأ؟**  
`volatile` يمنع Compiler Optimization فقط. هو **لا يضيف Locks** و**لا يجعل العملية Atomic**. `counter++` تبقى ثلاث تعليمات.

**الفهم الصحيح:**  
لجعل `counter++` Thread-Safe، تحتاج إلى:

- **Mutex** (`pthread_mutex_lock`)
    
- **Atomic Operations** (`__atomic_fetch_add`)
    
- **Semaphores**
    

---

### ❌ الخطأ 2: "`malloc` يطلب ذاكرة من Kernel في كل مرة"

**لماذا هو خطأ؟**  
`malloc` يطلب من **libc allocator** أولاً. الـ allocator يحتفظ بـ Pool. إذا كان هناك ذاكرة حرة في الـ Pool، لا يتم System Call. `brk()`/`mmap()` تُستخدم فقط عند الحاجة.

**الفهم الصحيح:**  
`malloc` → libc Heap → ربما `brk()` → Kernel. ليس دائماً System Call.

---

### ❌ الخطأ 3: "العنوان الذي يطبعه `%p` هو العنوان الفعلي في RAM"

**لماذا هو خطأ؟**  
`%p` يطبع **Virtual Address**. العنوان الفعلي (Physical) يختلف ويُترجم عبر Page Tables. نفس العنوان الافتراضي في عمليتين مختلفتين يشيران إلى عنوانين فعليين مختلفين!

**الفهم الصحيح:**  
Virtual Address ≠ Physical Address. النواة تترجم.

---

## Mental Model: النموذج الذهني

### النموذج الأول: المؤشر كعنوان بريدي

plain

```plain
┌─────────────────────────────────────────────┐
│  int *p = malloc(4);                        │
│                                             │
│  p = "عنوان الشقة" (0x55a3...)              │
│  *p = "ما بداخل الشقة" (القيمة)             │
│  &p = "عنوان المكتب الذي يحتفظ بعنوان الشقة"│
│       (في Stack)                            │
└─────────────────────────────────────────────┘
```

### النموذج الثاني: Race Condition كسباق سيارات

plain

```plain
┌─────────────────────────────────────────────┐
│  Thread A و Thread B يتسابقان على خط النهاية│
│  (counter في الذاكرة)                        │
│                                             │
│  A يقرأ: "العداد 0"                         │
│  B يقرأ: "العداد 0" (في نفس اللحظة!)        │
│  A يزيد: "أصبح 1"                           │
│  B يزيد: "أصبح 1" (استخدم القيمة القديمة!)  │
│  A يكتب: 1                                  │
│  B يكتب: 1 (فوق كتابة A!)                   │
│                                             │
│  النتيجة: 1 بدلاً من 2                      │
└─────────────────────────────────────────────┘
```

---

## Interview Questions: أسئلة المقابلات

### السؤال 1: لماذا `counter++` ليست Thread-Safe؟

**الإجابة:** لأنها ثلاث تعليمات على مستوى Assembly (Load, Increment, Store). إذا تداخل تنفيذ خيطين، يمكن أن يقرأ أحدهما قيمة قديمة ويكتب فوق تحديث الآخر.

---

### السؤال 2: ما الفرق بين `volatile` و `atomic`؟

**الإجابة:** `volatile` يمنع Compiler Optimization فقط (يضمن قراءة/كتابة فعلية في الذاكرة). `atomic` يضمن أن العملية تتم كوحدة واحدة غير قابلة للانقسام (Indivisible) على مستوى المعالج.

---

### السؤال 3: ما الفرق بين Stack و Heap؟

**الإجابة:** Stack يُدار تلقائياً، سريع، محدود الحجم، للمتغيرات المحلية. Heap يُدار يدوياً، بطيء، كبير، للبيانات الديناميكية (malloc). Stack ينمو لأسفل، Heap ينمو لأعلى.

---

### السؤال 4: كيف يترجم Linux العنوان الافتراضي إلى فعلي؟

**الإجابة:** عبر **Page Tables**. الـ MMU (Memory Management Unit) في المعالج يقرأ Page Tables لترجمة Virtual Address إلى Physical Address. إذا لم يكن العنوان موجوداً، يحدث **Page Fault** وينتقل التحكم إلى Kernel.

---

## Practice: تمارين عملية

### التمرين 1: شاهد Race Condition بنفسك

bash

```bash
cat > /tmp/race.c << 'EOF'
#include <stdio.h>
#include <pthread.h>

volatile int counter = 0;
#define LOOPS 10000000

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
    printf("Expected: %d\nGot: %d\n", 2*LOOPS, counter);
    return 0;
}
EOF

gcc /tmp/race.c -o /tmp/race -pthread
for i in {1..5}; do /tmp/race; done

# لاحظ أن النتيجة تختلف في كل مرة!
```

### التمرين 2: راقب Heap في الوقت الفعلي

bash

```bash
cat > /tmp/mem_grow.c << 'EOF'
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main() {
    printf("PID: %d\n", getpid());
    getchar();  // انتظر Enter
    
    for (int i = 0; i < 100; i++) {
        malloc(1024 * 1024);  // 1MB كل مرة
        printf("Allocated %d MB\n", i + 1);
        sleep(1);
    }
    
    getchar();
    return 0;
}
EOF

gcc /tmp/mem_grow.c -o /tmp/mem_grow
/tmp/mem_grow &
PID=$!

# في Terminal آخر:
watch -n 1 "cat /proc/$PID/status | grep Vm"

# شاهد VmData و VmSize يزدادان!
```

### التمرين 3: افهم malloc داخلياً

bash

```bash
# استخدم ltrace لرؤية مكالمات malloc
ltrace -e malloc,free ./your_program

# أو strace لرؤية brk/mmap
strace -e brk,mmap,munmap ./your_program
```

---

## الخلاصة: كيف تقرأ أي كود C كمهندس نظام تشغيل؟

plain

```plain
┌─────────────────────────────────────────────┐
│  عندما ترى كود C، اسأل نفسك:               │
├─────────────────────────────────────────────┤
│  1. أين تُخزن البيانات؟ (Stack vs Heap)    │
│  2. هل هذا Shared بين Threads/Processes؟   │
│  3. ما هي تعليمات Assembly المقابلة؟       │
│  4. هل هذه العملية Atomic أم لا؟           │
│  5. ما الـ System Calls التي يستخدمها؟     │
│  6. كيف يظهر هذا في /proc/<PID>/...؟       │
│  7. ما هي نقاط الضعف في الإنتاج؟           │
└─────────────────────────────────────────────┘
```

> **القاعدة الذهبية:** الكود البسيط (`counter++`) قد يخفي تعقيداً هائلاً على مستوى المعالج. لا تثق بما تراه — افهم ما يحدث **تحت الغطاء**.