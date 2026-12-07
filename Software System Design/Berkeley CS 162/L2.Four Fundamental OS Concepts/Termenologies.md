ادينى قاموس بكل الtermenologies اللى وردت فى اول جزئين الى الان مع شرحهم

المصطلح و الشرح مرة بالانجليزة و مرة بالعربي

إليك قاموس شامل ومنظّم بجميع المصطلحات التقنية (**Terminologies**) التي وردت في **الجزء الأول والجزء الثاني** من المحاضرة (`[00:00:02]` – `[00:46:13]`)، مقسّمة حسب المحاور الرئيسية، مع تقديم كل مصطلح وشرحه باللغتين **الإنجليزية** و**العربية**.

## 1. أدوار نظام التشغيل والمفاهيم التأسيسية (OS Roles & Foundational Concepts)

### 1. Operating System (OS) — نظام التشغيل

- **English:** The software layer that sits between physical hardware and user programs to manage resources, enforce protection, and provide clean virtual abstractions and common services.
    
- **العربية:** الطبقة البرمجية التي تقع بين العتاد المادي وبرامج المستخدم لإدارة الموارد، وفرض الحماية، وتوفير تجريدات افتراضية نظيفة وخدمات مشتركة.
    

### 2. Referee (OS Role) — دور الحكم

- **English:** The OS role responsible for managing protection and resource isolation, preventing one program from reading, modifying, or interfering with another program, the OS, or unauthorized storage.
    
- **العربية:** دور نظام التشغيل المسؤول عن إدارة الحماية وعزل الموارد، ومنع أي برنامج من قراءة أو تعديل أو التداخل مع برنامج آخر أو مع نظام التشغيل أو وحدات التخزين غير المصرح بها.
    

### 3. Illusionist (OS Role) — دور صانع الوهم

- **English:** The OS role of abstracting away messy, limited physical hardware to give programs the illusion of clean, dedicated, and abundant virtual resources.
    
- **العربية:** دور نظام التشغيل في إخفاء تعقيدات ومحدودية العتاد المادي لمنح البرامج وهماً بامتلاك موارد افتراضية نظيفة ومخصصة ووفيرة.
    

### 4. Glue (OS Role) — دور الرابط

- **English:** The OS role of providing standardized, shared services (such as file systems and windowing systems) that make writing and running programs much easier.
    
- **العربية:** دور نظام التشغيل في توفير خدمات قياسية ومشتركة (مثل أنظمة الملفات وأنظمة النوافذ) تُسهّل كتابة البرامج وتشغيلها.
    

### 5. Virtualization — المحاكاة الافتراضية

- **English:** The technique of transforming raw physical hardware resources (processors, memory, disks, networks) into cleaner, safer virtual abstractions (threads, address spaces, file systems, sockets).
    
- **العربية:** تقنية تحويل موارد العتاد المادية الخام (المعالجات، الذاكرة، الأقراص، الشبكات) إلى تجريدات افتراضية أنظف وأكثر أماناً (الخيوط، مساحات العناوين، أنظمة الملفات، المقابس).
    

### 6. Mechanisms vs. Policies — الآليات مقابل السياسات

- **English:** **Mechanisms** are the low-level hardware/software tools that implement _how_ an action is performed (e.g., registers, privilege modes, translation), 
  while **Policies** are the decision-making rules determining _what_ or _which_ action to take (e.g., which thread runs next).
    
- **العربية:** **الآليات (Mechanisms)** هي الأدوات العتادية أو البرمجية منخفضة المستوى التي تحدد _كيفية_ تنفيذ الفعل (مثل المسجلات أو أوضاع التشغيل أو الترجمة)، بينما **السياسات (Policies)** هي قواعد اتخاذ القرار التي تحدد _ماذا_ أو _أي_ خيار يُنفّذ (مثل تحديد الخيط التالي للتشغيل).
    

## 2. العتاد، التعقيد، والثغرات (Hardware, Complexity & Vulnerabilities)

### 7. Program vs. Process — البرنامج مقابل العملية

- **English:** A **Program** is a static executable file stored on disk, whereas a **Process** is an active, running instantiation of a program with its own isolated state and virtual resources.
    
- **العربية:** **البرنامج (Program)** هو ملف تنفيذي ساكن مخزن على القرص، أما **العملية (Process)** فهي نسخة نشطة قيد التشغيل من البرنامج تمتلك حالتها المعزولة ومواردها الافتراضية الخاصة.
    

### 8. Segmentation Fault (Segfault) & Core Dump — خطأ التجزئة وتفريغ الذاكرة

- **English:** A fault triggered by the OS/hardware when a process attempts an unauthorized memory access, typically terminating the process and saving its memory state (**Core Dump**) for debugging.
    
- **العربية:** خطأ يطلقه نظام التشغيل والعتاد عندما تحاول عملية الوصول إلى ذاكرة غير مصرح لها، ويؤدي عادةً إلى إنهاء العملية وحفظ حالة ذاكرتها (**Core Dump**) لأغراض الفحص والتصحيح.
    

### 9. Direct Media Interface (DMI) & South Bridge — واجهة الوسائط المباشرة والجسر الجنوبي

- **English:** Hardware interconnect architecture (e.g., in Intel Skylake) linking the main processor/DRAM subsystem to the chipset controller (**South Bridge**) that manages peripheral I/O buses such as PCIe, USB, Ethernet, audio, RAID, and BIOS.
    
- **العربية:** بنية ربط عتادية (كما في معالجات Intel Skylake) تصل المعالج الرئيسي والذاكرة السريعة بشريحة التحكم (**الجسر الجنوبي**) التي تدير نواقل الإدخال/الإخراج الطرفية مثل PCIe وUSB وEthernet والصوت وRAID ونظام BIOS.
    

### 10. BIOS & Firmware — نظام الإدخال/الإخراج الأساسي والبرمجيات الثابتة

- **English:** Low-level standardized hardware interface and updatable **Firmware** stored on non-volatile chips to initialize hardware and provide basic services before/beneath the OS.
    
- **العربية:** واجهة عتادية قياسية منخفضة المستوى وبرمجيات ثابتة (**Firmware**) قابلة للتحديث مخزنة على شرائح غير متطايرة لتهيئة العتاد وتوفير خدمات أساسية تحت نظام التشغيل.
    

### 11. Third-Party Device Drivers — برامج تشغيل الأجهزة الخارجية

- **English:** Hardware-specific software modules written by external vendors that run with high privileges (Supervisor Mode) to bridge hardware devices and the OS, historically representing a major source of OS crashes.
    
- **العربية:** وحدات برمجية خاصة بالأجهزة تكتبها شركات خارجية وتعمل بصلاحيات عالية (وضع المشرف) للربط بين الأجهزة ونظام التشغيل، وتُعد تاريخياً سبباً رئيسياً لانهيارات النظام.
    

### 12. Speculative Execution (Spectre & Meltdown) — التنفيذ التنبؤي

- **English:** A processor performance optimization that guesses and executes upcoming instructions ahead of time; vulnerabilities like **Spectre** and **Meltdown** exploited side effects of speculative execution to leak protected kernel memory.
    
- **العربية:** تقنية تحسين أداء في المعالجات تتوقع التعليمات القادمة وتنفذها مسبقاً؛ وقد استغلت ثغرتا **Spectre** و**Meltdown** آثارها الجانبية لتسريب بيانات محمية من ذاكرة النواة.
    

### 13. Version Skew & Containers (Docker) — عدم توافق الإصدارات والحاويات

- **English:** **Version Skew** occurs when applications conflict over different required versions of shared libraries; container technologies like **Docker** package dependencies cleanly to avoid these conflicts.
    
- **العربية:** **عدم توافق الإصدارات (Version Skew)** يحدث عند تعارض التطبيقات حول إصدارات مختلفة من المكتبات المشتركة؛ وتحل تقنيات الحاويات مثل **Docker** هذه المشكلة عبر تغليف التبعيات بشكل معزول.
    

## 3. الخيوط وسياق التنفيذ (Threads & Execution Context)

### 14. Thread (Thread of Control) — الخيط (خيط التحكم)

- **English:** A single linear execution context acting as a virtualized processor/core, defined by its Program Counter, registers, execution flags, and stack state.
    
- **العربية:** سياق تنفيذ خطي وحيد يعمل كمعالج/نواة افتراضية، ويتحدد بعداد البرنامج، والمسجلات، وأعلام التنفيذ، وحالة المكدس.
    

### 15. Execution Context — سياق التنفيذ

- **English:** The complete set of state needed to run or resume a thread at a specific point, including the Program Counter, general-purpose registers, stack pointer, and execution flags.
    
- **العربية:** المجموعة الكاملة من البيانات والحالات اللازمة لتشغيل خيط أو استئنافه من نقطة محددة، وتشمل عداد البرنامج، والمسجلات العامة، ومؤشر المكدس، وأعلام التنفيذ.
    

### 16. Program Counter (PC) — عداد البرنامج

- **English:** A processor register that holds the memory address of the next instruction to be fetched and executed.
    
- **العربية:** مسجل داخل المعالج يحتفظ بعنوان الذاكرة الخاص بالتعليمة التالية التي سيتم جلبها وتنفيذها.
    

### 17. Registers — المسجلات

- **English:** Ultra-fast storage locations inside the CPU holding active operands, intermediate computation results, and key pointers (such as the Stack Pointer).
    
- **العربية:** وحدات تخزين فائقة السرعة داخل وحدة المعالجة المركزية تحتفظ بالمعاملات النشطة، والنتائج الوسيطة للعمليات، والمؤشرات الأساسية (مثل مؤشر المكدس).
    

### 18. Execution Flags (`EFLAGS`) — أعلام التنفيذ

- **English:** Small 1-bit status/condition registers set automatically by arithmetic/logic operations (e.g., Zero Flag, Greater/Less Than) and read by conditional branch instructions.
    
- **العربية:** بتّات حالة صغيرة (1-بت) تُضبط تلقائياً نتيجة العمليات الحسابية أو المنطقية (مثل علم الصفر أو الأكبر/الأصغر) وتُستخدم لاتخاذ قرارات التفرع الشرطي.
    

### 19. Fetch-Decode-Execute Cycle — دورة الجلب وفك التشفير والتنفيذ

- **English:** The fundamental Von Neumann processor loop: fetch an instruction at `PC`, decode its operation, execute it using registers/ALU, write back results, and advance `PC`.
    
- **العربية:** الحلقة الأساسية لعمل معالج فون نيومان: جلب التعليمة من عنوان `PC`، وفك تشفيرها، وتنفيذها عبر المسجلات ووحدة الحساب والمنطق، وكتابة النتيجة، ثم تحديث `PC`.
    

### 20. Resident vs. Suspended Thread State — الحالة المقيمة مقابل الحالة المعلقة

- **English:** A thread is **Resident** when its execution state is actively loaded in the CPU's registers and pipeline; it is **Suspended** when its state is saved in memory while another thread uses the CPU.
    
- **العربية:** يكون الخيط **مقيماً (Resident)** عندما تكون حالته محمّلة فعلياً في مسجلات المعالج وخط الأنابيب وقيد التنفيذ؛ ويكون **معلقاً (Suspended)** عندما تُحفظ حالته في الذاكرة بينما يستخدم خيط آخر المعالج.
    

### 21. RISC-V vs. x86 Architecture — معمارية RISC-V مقابل x86

- **English:** **RISC-V** is a reduced instruction set architecture with 32 general-purpose integer registers, whereas **Intel x86** has far fewer general execution registers plus segment registers and `EFLAGS`, leading to more memory traffic.
    
- **العربية:** **RISC-V** معمارية ذات مجموعة تعليمات مختزلة تضم 32 مسجلاً عاماً للأعداد الصحيحة، بينما تحتوي **Intel x86** على عدد أقل بكثير من المسجلات العامة مع مسجلات مقاطع ومسجل `EFLAGS`، مما يزيد التعامل مع الذاكرة.
    

### 22. Time-Multiplexing — تعدد الإرسال الزمني

- **English:** Rapidly switching a single physical CPU core among multiple threads over time slices to create the illusion that all threads are running simultaneously.
    
- **العربية:** التبديل السريع لنواة معالج مادية واحدة بين عدة خيوط عبر شرائح زمنية متعاقبة لخلق وهم بأن جميع الخيوط تعمل في الوقت نفسه.
    

### 23. Context Switch — تبديل السياق

- **English:** The OS procedure of saving the registers, `PC`, and `SP` of the currently running thread into memory and loading the saved state of another thread into the CPU to resume it.
    
- **العربية:** عملية يقوم بها نظام التشغيل لحفظ مسجلات وعدّاد برنامج ومؤشر مكدس الخيط الحالي في الذاكرة، وتحميل الحالة المحفوظة لخيط آخر داخل المعالج لاستئناف تنفيذه.
    

### 24. Thread Control Block (TCB) — كتلة التحكم بالخيط

- **English:** A kernel data structure (e.g., `struct thread` in Pintos) that stores a thread's saved execution context (`PC`, `SP`, registers, flags) and metadata when it is not resident on the CPU.
    
- **العربية:** هيكل بيانات في النواة (مثل `struct thread` في نظام Pintos) يخزن سياق التنفيذ المحفوظ للخيط (`PC`، `SP`، المسجلات، الأعلام) وبياناته الوصفية عندما لا يكون مقيماً على المعالج.
    

### 25. Cache & Thrashing — الذاكرة المخبئية وظاهرة التخبط

- **English:** Threads sharing a core share its fast **Cache**; **Thrashing** occurs when context switches happen so frequently that threads continually evict each other's cache data and spend more time switching than doing useful work.
    
- **العربية:** تتشارك الخيوط العاملة على نواة واحدة في **الذاكرة المخبئية (Cache)** السريعة؛ وتحدث ظاهرة **التخبط (Thrashing)** عندما يتم تبديل السياق بتكرار مفرط بحيث يطرد كل خيط بيانات الآخر من الذاكرة المخبئية ويُهدر الوقت في التبديل بدلاً من العمل الفعلي.
    

### 26. Efficiency vs. Responsiveness — الكفاءة مقابل سرعة الاستجابة

- **English:** Running a thread to completion maximizes **Efficiency** (minimal switching overhead) but hurts **Responsiveness** (long wait times for interactive tasks); frequent time-slicing improves responsiveness at some efficiency cost.
    
- **العربية:** تشغيل الخيط حتى اكتماله يعظّم **الكفاءة (Efficiency)** (تقليل وقت التبديل الضائع) لكنه يضر بـ **سرعة الاستجابة (Responsiveness)** (تأخر المهام التفاعلية)؛ بينما يحسن التبديل الدوري سرعة الاستجابة مقابل تكلفة بسيطة في الكفاءة.
    

### 27. Timer Interrupt & Voluntary Yield — مقاطعة المؤقت والتنازل الطوعي

- **English:** The two main triggers for a context switch: a hardware **Timer Interrupt** forcibly preempts a running thread after a time quantum, whereas a **Voluntary Yield** occurs when a thread willingly gives up the CPU (e.g., while waiting for I/O).
    
- **العربية:** المحفزان الرئيسيان لتبديل السياق: **مقاطعة المؤقت (Timer Interrupt)** العتادية التي تجبر الخيط على التوقف بعد انتهاء حصته الزمنية، و**التنازل الطوعي (Voluntary Yield)** عندما يتخلى الخيط طوعاً عن المعالج (مثل انتظار عمليات الإدخال/الإخراج).
    

### 28. Pipeline Flushing & Precise vs. Imprecise Exceptions — تفريغ خط الأنابيب والاستثناءات الدقيقة وغير الدقيقة

- **English:** **Pipeline Flushing** cancels in-flight instructions during an interrupt so the CPU stops cleanly at a single instruction boundary (**Precise Exception**), avoiding the extreme OS complexity of resuming partially executed pipeline stages (**Imprecise Exception**).
    
- **العربية:** **تفريغ خط الأنابيب (Pipeline Flushing)** يلغي التعليمات قيد التنفيذ عند وقوع مقاطعة ليتوقف المعالج بوضوح عند حدود تعليمة محددة (**استثناء دقيق - Precise Exception**)، متجنباً التعقيد الشديد لاستئناف مراحل جزئية من خط الأنابيب (**استثناء غير دقيق - Imprecise Exception**).
    

## 4. مساحات العناوين ومقاطع الذاكرة (Address Spaces & Memory Segments)

### 29. Address Space — مساحة العناوين

- **English:** The full range of memory addresses visible to and addressable by a processor (e.g., `0` to 232−1232−1 in 32-bit systems, or 264264 in 64-bit systems), along with the access state/behavior associated with each address.
    
- **العربية:** النطاق الكامل لعناوين الذاكرة المرئية والقابلة للعنونة من قِبل المعالج (مثل `0` إلى 232−1232−1 في أنظمة 32-بت، أو 264264 في أنظمة 64-بت)، مصحوباً بالحالة والسلوك المرتبطين بكل عنوان.
    

### 30. Memory-Mapped I/O — الإدخال/الإخراج المربوط بالذاكرة

- **English:** A mechanism where reading from or writing to specific memory addresses triggers input/output operations with hardware devices rather than accessing regular DRAM.
    
- **العربية:** آلية تؤدي فيها القراءة من عناوين ذاكرة معينة أو الكتابة إليها إلى تنفيذ عمليات إدخال/إخراج مع أجهزة عتادية بدلاً من الوصول إلى ذاكرة DRAM العادية.
    

### 31. Page Fault — خطأ الصفحة

- **English:** A hardware exception raised when a program accesses a virtual address not currently backed by physical memory (e.g., unallocated space between stack and heap), allowing the OS to either allocate memory dynamically or terminate an invalid access.
    
- **العربية:** استثناء عتادي يحدث عندما يحاول البرنامج الوصول إلى عنوان افتراضي غير مدعوم حالياً بذاكرة فيزيائية (مثل المنطقة غير المخصصة بين المكدس والكومة)، مما يتيح لنظام التشغيل تخصيص ذاكرة ديناميكياً أو إيقاف الوصول غير الصالح.
    

### 32. Code Segment — مقطع الشيفرة

- **English:** The region of a program's address space containing the compiled machine instructions fetched and executed by the processor via `PC`.
    
- **العربية:** المنطقة في مساحة عناوين البرنامج التي تحتوي على تعليمات الآلة المترجمة التي يجلبها المعالج وينفذها عبر `PC`.
    

### 33. Static Data Segment — مقطع البيانات الثابتة

- **English:** The memory segment holding global variables, static variables, and string constants initialized when the executable is loaded, rather than dynamically allocated at runtime.
    
- **العربية:** مقطع الذاكرة الذي يضم المتغيرات العامة (Global)، والمتغيرات الساكنة (Static)، والثوابت النصية (String Constants) التي تُحمّل عند بدء تشغيل الملف التنفيذي وليس عبر التخصيص الديناميكي.
    

### 34. Stack Segment & Stack Pointer (SP) — مقطع المكدس ومؤشر المكدس

- **English:** A LIFO memory region storing local variables and function call/return frames; it grows and shrinks dynamically as functions are called and return, tracked by the **Stack Pointer (`SP`)**.
    
- **العربية:** منطقة ذاكرة بنظام (الداخل أخيراً يخرج أولاً) تخزن المتغيرات المحلية وإطارات استدعاء الدوال والعودة منها؛ وتتوسع وتتقلص ديناميكياً مع استدعاء الدوال وعودتها، ويتتبع قمتها **مؤشر المكدس (`SP`)**.
    

### 35. Heap Segment (`malloc`) — مقطع الكومة

- **English:** The memory region used for dynamic runtime memory allocation (such as `malloc` in C, structs with pointers, and linked lists), expanding on demand as the program allocates data.
    
- **العربية:** منطقة الذاكرة المخصصة لحجز الذاكرة ديناميكياً أثناء التشغيل (مثل دالة `malloc` في لغة C، والهياكل ذات المؤشرات، والقوائم المترابطة)، وتتوسع عند الحاجة مع تخصيص البيانات.
    

### ملخص سريع لأهم المصطلحات الإدارية للمقرر (Course Administrivia Terms)

- **Pintos:** نظام التشغيل التعليمي المكتوب بلغة C الذي تُنفّذ عليه مشاريع المقرر (`thread.h`, `thread.c`).
    
- **Slip Days (أيام التأخير المسموحة):** رصيد أيام سماح لتسليم الواجبات أو المشاريع بعد الموعد دون خصم (4 أيام للواجبات و4 للمشاريع).
    
- **Drop Date (موعد الانسحاب المبكر):** الموعد النهائي للانسحاب من المقرر دون إجراءات الانسحاب المتأخر.


---
---
إليك **الجزء الثاني من قاموس المصطلحات التقنية (Terminologies Dictionary)**، استكمالاً للقاموس السابق، ويغطي جميع المصطلحات التي وردت في **الجزء الثالث والجزء الرابع** من المحاضرة (`[00:46:13]` – `[01:22:19]`)، بالإضافة إلى المصطلحات التشغيلية المرتبطة بها في **Linux / Kubernetes / AWS**، مع الشرح باللغتين **الإنجليزية** و**العربية**.

## 5. الحماية وعزل الذاكرة (Protection & Memory Isolation)

### 36. Single Shared Address Space — مساحة العناوين الواحدة المشتركة

- **English:** A model where multiple threads or programs share the exact same memory address space without hardware boundaries, making the system vulnerable to accidental or malicious memory corruption.
    
- **العربية:** نموذج تتشارك فيه عدة خيوط أو برامج في نفس مساحة عناوين الذاكرة دون حواجز عتادية، مما يجعل النظام عرضة لتلف الذاكرة سواء عن طريق الخطأ أو عمداً.
    

### 37. Relocation — إعادة التموضع

- **English:** The ability to load and execute a program at different physical memory locations without recompiling its code or causing address collisions with other running programs.
    
- **العربية:** القدرة على تحميل وتنفيذ برنامج في مواقع مختلفة داخل الذاكرة الفيزيائية دون الحاجة لإعادة ترجمة شيفرته أو حدوث تصادم في العناوين مع البرامج الأخرى.
    

### 38. Protection — الحماية

- **English:** Hardware and OS mechanisms that enforce isolation and access control, ensuring programs cannot interfere with each other, corrupt the OS, or access unauthorized resources.
    
- **العربية:** الآليات العتادية والبرمجية التي تفرض العزل والتحكم بالوصول، لضمان عدم تداخل البرامج مع بعضها، أو إفساد نظام التشغيل، أو الوصول لموارد غير مصرح بها.
    

### 39. Protection Fault (Trap) — خطأ الحماية

- **English:** A hardware exception triggered immediately when a program attempts to access memory outside its permitted bounds or violates access permissions (e.g., writing to read-only memory), transferring control to the OS.
    
- **العربية:** استثناء عتادي ينطلق فوراً عندما يحاول برنامج الوصول إلى ذاكرة خارج حدوده المسموحة أو ينتهك صلاحيات الوصول (مثل الكتابة في ذاكرة للقراءة فقط)، لينقل التحكم إلى نظام التشغيل.
    

### 40. Determinism & Reproducibility — الحتمية وإمكانية التكرار

- **English:** A protection goal aiming to ensure a program behaves consistently and produces predictable results across runs without random interference from external processes.
    
- **العربية:** أحد أهداف الحماية ويهدف إلى ضمان تصرف البرنامج بثبات وإنتاجه نتائج متوقعة عند تكرار تشغيله دون تداخل عشوائي من عمليات خارجية.
    

## 6. آليات ترجمة العناوين وإدارة الذاكرة (Address Translation & Memory Management)

### 41. Virtual Address vs. Physical Address — العنوان الافتراضي مقابل العنوان الفيزيائي

- **English:** A **Virtual Address** is the logical address seen and used by a program, which the hardware translates into an actual **Physical Address** in DRAM.
    
- **العربية:** **العنوان الافتراضي (Virtual Address)** هو العنوان المنطقي الذي يراه البرنامج ويستخدمه، ويقوم العتاد بترجمته إلى **عنوان فيزيائي (Physical Address)** حقيقي في شرائح الذاكرة DRAM.
    

### 42. Memory Management Unit (MMU) — وحدة إدارة الذاكرة

- **English:** The hardware component inside the processor responsible for translating virtual addresses to physical addresses and enforcing memory access permissions on every memory reference.
    
- **العربية:** المكون العتادي داخل المعالج المسؤول عن ترجمة العناوين الافتراضية إلى عناوين فيزيائية وفرض صلاحيات الوصول عند كل عملية تعامل مع الذاكرة.
    

### 43. Base and Bound (Base & Limit) — القاعدة والحد

- **English:** A simple hardware address translation scheme using two registers: **Base** (starting physical address) and **Bound/Limit** (size or upper boundary). Physical address = `Base + Virtual Address` if within bounds.
    
- **العربية:** آلية ترجمة عناوين عتادية بسيطة تستخدم مسجلين: **القاعدة (Base)** (عنوان البداية الفيزيائي) و**الحد (Bound/Limit)** (الحجم أو الحد الأقصى المسموح). يُحسب العنوان الفيزيائي بجمع `Base + العنوان الافتراضي` إذا كان ضمن الحدود.
    

### 44. External Fragmentation — التجزئة الخارجية

- **English:** A memory allocation problem where enough total free physical memory exists to satisfy a request, but it is broken into small non-contiguous gaps that cannot hold a large contiguous block or segment.
    
- **العربية:** مشكلة في تخصيص الذاكرة تتوفر فيها مساحة فارغة إجمالية كافية لطلب ما، لكنها مقطعة إلى فجوات صغيرة غير متجاورة لا تكفي لاستيعاب كتلة أو مقطع كبير متصل.
    

### 45. Segmentation — التقسيم إلى مقاطع

- **English:** An address translation mechanism that divides a program's address space into logical variable-sized segments (Code, Data, Heap, Stack), each with its own Base, Limit, and access permissions (`Read/Write/Execute`).
    
- **العربية:** آلية لترجمة العناوين تقسّم مساحة عناوين البرنامج إلى مقاطع منطقية متغيرة الحجم (الشيفرة، البيانات، الكومة، المكدس)، ولكل مقطع قاعدته وحدّه وصلاحيات وصوله الخاصة (`قراءة/كتابة/تنفيذ`).
    

### 46. Paging — التقسيم إلى صفحات

- **English:** A memory management scheme that divides virtual address spaces into fixed-size blocks called **Pages** and physical memory into equal-sized blocks called **Page Frames**, eliminating external fragmentation.
    
- **العربية:** نظام لإدارة الذاكرة يقسّم مساحات العناوين الافتراضية إلى وحدات ثابتة الحجم تسمى **صفحات (Pages)** والذاكرة الفيزيائية إلى وحدات مساوية الحجم تسمى **إطارات صفحات (Page Frames)**، مما يقضي على التجزئة الخارجية.
    

### 47. Page & Page Frame — الصفحة وإطار الصفحة

- **English:** A **Page** is a fixed-size contiguous block of virtual memory (commonly `4 KB`), while a **Page Frame** is the corresponding fixed-size block of physical DRAM holding that page.
    
- **العربية:** **الصفحة (Page)** هي كتلة متصلة ثابتة الحجم من الذاكرة الافتراضية (غالباً `4 KB`)، بينما **إطار الصفحة (Page Frame)** هو الكتلة الفيزيائية المساوية لها في الحجم داخل ذاكرة DRAM الفعلية.
    

### 48. Virtual Page Number (VPN) & Physical Frame Number (PFN) — رقم الصفحة الافتراضية ورقم الإطار الفيزيائي

- **English:** During paging translation, the upper bits of a virtual address (**VPN**) are looked up in a page table to find the corresponding physical frame index (**PFN**), while the lower **Offset** bits remain unchanged.
    
- **العربية:** أثناء الترجمة في نظام الصفحات، تُستخدم البتّات العليا من العنوان الافتراضي (**VPN**) للبحث في جدول الصفحات عن رقم الإطار الفيزيائي المقابل (**PFN**)، بينما تبقى بتّات **الإزاحة (Offset)** السفلية كما هي.
    

### 49. Page Table — جدول الصفحات

- **English:** A per-process data structure managed by the OS and read by the MMU that maps Virtual Page Numbers (**VPN**) to Physical Frame Numbers (**PFN**) along with permission and validity bits.
    
- **العربية:** بنية بيانات لكل عملية يديرها نظام التشغيل وتقرأها وحدة MMU لربط أرقام الصفحات الافتراضية (**VPN**) بأرقام الإطارات الفيزيائية (**PFN**) مع بتّات الصلاحيات والصلاحية.
    

### 50. Internal Fragmentation — التجزئة الداخلية

- **English:** Wasted memory inside an allocated fixed-size unit (such as the unused portion of the last `4 KB` page when a program uses less than the full page size).
    
- **العربية:** الذاكرة المهدرة داخل وحدة تخصيص ثابتة الحجم (مثل الجزء غير المستخدم من الصفحة الأخيرة بحجم `4 KB` عندما يحتاج البرنامج أقل من حجم الصفحة الكامل).
    

### 51. Translation Lookaside Buffer (TLB) & HugePages — مخبأ ترجمة العناوين والصفحات الضخمة

- **English:** **TLB** is a fast hardware cache inside the MMU storing recent `VPN -> PFN` translations; **HugePages** (e.g., `2 MB` or `1 GB`) reduce page table entries and TLB misses for memory-intensive workloads.
    
- **العربية:** **TLB** هو مخبأ عتادي سريع داخل وحدة MMU يحفظ أحدث ترجمات `VPN -> PFN`؛ بينما تقلل **الصفحات الضخمة (HugePages)** (مثل `2 MB` أو `1 GB`) من عدد إدخالات جدول الصفحات وإخفاقات TLB في الأحمال كثيفة الذاكرة.
    

## 7. العمليات، التنفيذ مزدوج الوضع، والمقاطعات (Processes, Dual Mode & Interrupts)

### 52. Process — العملية

- **English:** A protected, isolated execution environment for a running program consisting of a protected address space, one or more threads of control, and system resources (open files, sockets, credentials).
    
- **العربية:** بيئة تنفيذ محمية ومعزولة لبرنامج قيد التشغيل تتكون من مساحة عناوين محمية، وخيط تحكم واحد أو أكثر، وموارد النظام (الملفات المفتوحة، المقابس، الصلاحيات).
    

### 53. Multi-threaded Process — العملية متعددة الخيوط

- **English:** A single process containing multiple threads that share the same protected address space, code, static data, heap, and open files, while each thread maintains its own stack, registers, and `PC`.
    
- **العربية:** عملية واحدة تحتوي على عدة خيوط تتشارك في نفس مساحة العناوين المحمية، والشيفرة، والبيانات الثابتة، والكومة، والملفات المفتوحة، بينما يحتفظ كل خيط بمكدسه ومسجلاته وعداد برنامجه الخاص.
    

### 54. Dual Execution Mode (User Mode vs. Kernel / Supervisor Mode) — التنفيذ مزدوج الوضع

- **English:** Hardware privilege separation via a processor mode bit: **User Mode** restricts applications from executing privileged instructions or accessing kernel memory, while **Kernel (Supervisor) Mode** grants full hardware and OS control.
    
- **العربية:** فصل الصلاحيات عتادياً عبر بتّ وضع المعالج: يقيّد **وضع المستخدم (User Mode)** التطبيقات من تنفيذ التعليمات المميزة أو الوصول لذاكرة النواة، بينما يمنح **وضع النواة / المشرف (Kernel / Supervisor Mode)** تحكماً كاملاً بالعتاد والنظام.
    

### 55. Privileged Instructions — التعليمات المميّزة

- **English:** Critical CPU instructions (e.g., modifying page table base registers, disabling interrupts, halting the CPU) executable only in **Kernel Mode**; attempting them in User Mode triggers a trap.
    
- **العربية:** تعليمات معالج حساسة (مثل تعديل مسجلات جداول الصفحات، أو تعطيل المقاطعات، أو إيقاف المعالج) لا يُسمح بتنفيذها إلا في **وضع النواة (Kernel Mode)**؛ ومحاولة تنفيذها في وضع المستخدم تطلق استثناءً فورياً.
    

### 56. System Call (Syscall) — طلب النظام (نداء النظام)

- **English:** A controlled, intentional software interface (such as `open`, `read`, `write`, `fork`, `socket`) allowing a User Mode program to request OS kernel services via a safe transition into Kernel Mode.
    
- **العربية:** واجهة برمجية منضبطة ومتعمدة (مثل `open` و`read` و`write` و`fork` و`socket`) تتيح لبرنامج في وضع المستخدم طلب خدمات من نواة نظام التشغيل عبر انتقال آمن إلى وضع النواة.
    

### 57. Interrupt vs. Exception (Trap / Fault) — المقاطعة مقابل الاستثناء

- **English:** An **Interrupt** is an asynchronous event typically generated by external hardware (timers, disks, NICs), whereas an **Exception** is a synchronous event caused by executing an instruction (e.g., page fault, divide by zero, system call trap).
    
- **العربية:** **المقاطعة (Interrupt)** هي حدث غير متزامن يصدر غالباً عن عتاد خارجي (المؤقت، الأقراص، كروت الشبكة)، بينما **الاستثناء (Exception)** هو حدث متزامن ينتج عن تنفيذ تعليمة معينة (مثل خطأ الصفحة، القسمة على صفر، أو نداء النظام).
    

### 58. File Descriptors (FDs) — واصفات الملفات

- **English:** Integer handles maintained per process by the OS kernel representing open files, sockets, pipes, or I/O streams.
    
- **العربية:** مؤشرات رقمية صحيحة تحتفظ بها نواة نظام التشغيل لكل عملية لتمثيل الملفات المفتوحة، أو مقابس الشبكة، أو الأنابيب، أو تدفقات الإدخال/الإخراج.
    

## 8. مصطلحات DevOps / Linux / K8s / AWS المرتبطة بالمحاضرة (Operational Mapping Terms)

### 59. Linux Namespaces & `cgroups` (Control Groups) — مساحات الأسماء ومجموعات التحكم

- **English:** Core Linux kernel features powering containers: **Namespaces** isolate what a process can _see_ (PIDs, network, mounts), while **cgroups** limit and meter what resources a process can _use_ (CPU, memory, I/O).
    
- **العربية:** ميزات أساسية في نواة Linux تقوم عليها الحاويات: تعزل **Namespaces** ما تستطيع العملية _رؤيته_ (أرقام العمليات، الشبكة، الملفات)، بينما تقيّد **cgroups** وتقيس الموارد التي يمكن للعملية _استهلاكها_ (المعالج، الذاكرة، الإدخال/الإخراج).
    

### 60. `OOMKilled` (`Exit Code 137`) — الإنهاء بسبب نفاد الذاكرة

- **English:** Termination of a process or Kubernetes container (`SIGKILL`, exit code `128 + 9 = 137`) by the Linux Out-Of-Memory killer when memory usage exceeds configured limits (`limits.memory`) or system RAM is exhausted.
    
- **العربية:** إنهاء عملية أو حاوية Kubernetes (بإشارة `SIGKILL` ورمز خروج `128 + 9 = 137`) بواسطة آلية القتل عند نفاد الذاكرة في Linux عندما يتجاوز الاستهلاك الحد المسموح (`limits.memory`) أو تنفد ذاكرة السيرفر.
    

### 61. CPU Throttling (CFS Quota) — اختناق المعالج

- **English:** Forced suspension of a container's threads by the Linux scheduler when the container consumes its allocated CPU quota (`limits.cpu`) within a scheduling period, increasing tail latency (`P95/P99`).
    
- **العربية:** إيقاف قسري لخيوط الحاوية بواسطة مجدول Linux عندما تستهلك الحاوية حصتها الزمنية المحددة من المعالج (`limits.cpu`) خلال فترة الجدولة، مما يرفع زمن الاستجابة (`P95/P99`).
    

### 62. Virtual Memory Size (`VSZ`) vs. Resident Set Size (`RSS`) — الذاكرة الافتراضية مقابل الذاكرة المقيمة الفعلية

- **English:** **VSZ** is the total virtual address space mapped by a process, whereas **RSS** is the portion of that memory actually resident in physical RAM frames.
    
- **العربية:** **VSZ** هي إجمالي مساحة العناوين الافتراضية المحجوزة للعملية، بينما **RSS** هي الجزء الفعلي من تلك الذاكرة الموجود حالياً في إطارات ذاكرة RAM الفيزيائية.
    

### 63. Minor vs. Major Page Faults (`minflt` vs. `majflt`) — أخطاء الصفحات الخفيفة مقابل الثقيلة

- **English:** A **Minor Page Fault** maps a page already in memory or allocates a fresh RAM frame without disk I/O; a **Major Page Fault** requires reading the page from disk/swap, severely impacting performance.
    
- **العربية:** **خطأ الصفحة الخفيف (`minflt`)** يربط صفحة موجودة أصلاً في الذاكرة أو يخصص إطار RAM جديداً دون الرجوع للقرص؛ أما **خطأ الصفحة الثقيل (`majflt`)** فيتطلب قراءة الصفحة من القرص أو Swap، مما يبطئ الأداء بشدة.
    

### 64. User CPU (`%us`), System CPU (`%sy`), SoftIRQ (`%si`), and Steal Time (`%st`) — توزيع استهلاك المعالج

- **English:** Key Linux CPU metrics: **`%us`** (User Mode app execution), **`%sy`** (Kernel Mode syscalls/management), **`%si`** (software interrupt handling like network packets), and **`%st`** (CPU cycles taken by a cloud hypervisor for other tenants).
    
- **العربية:** مقاييس توزيع المعالج في Linux: **`%us`** (تنفيذ التطبيقات في وضع المستخدم)، **`%sy`** (تنفيذ النواة لطلبات النظام)، **`%si`** (معالجة المقاطعات البرمجية مثل حزم الشبكة)، و`%st` (وقت المعالج الذي يأخذه المشرف السحابي لمستأجرين آخرين).

