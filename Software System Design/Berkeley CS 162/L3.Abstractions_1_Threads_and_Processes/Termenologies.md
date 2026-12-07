### المفاهيم التأسيسية والتزامن (Concurrency, Parallelism & Foundational Abstractions)

1. **MTOA (Multiple Things At Once) — معالجة مهام متعددة في آنٍ واحد**
    

- English: A term coined by the lecturer to describe an operating system handling overlapping events and tasks—such as network traffic, disk storage, user interfaces, and computation—simultaneously.
    
- العربية: مصطلح صاغه المحاضر لوصف تعامل نظام التشغيل مع أحداث ومهام متداخلة—مثل حركة الشبكة، والتخزين على القرص، والواجهات، والحسابات—في الوقت نفسه.
    

2. **Concurrency — التزامن**
    

- English: Interleaved or overlapping execution of multiple tasks over time, even on a single processor core through rapid context switching, enabling progress across multiple activities.
    
- العربية: التداخل أو التراكب في تنفيذ عدة مهام عبر الزمن، حتى على نواة معالجة واحدة عبر التبديل السريع بين السياقات، بما يتيح إحراز تقدم في أنشطة متعددة.
    

3. **Parallelism — التوازي**
    

- English: Simultaneous physical execution of multiple tasks at the exact same instant across multiple processor cores or execution units.
    
- العربية: التنفيذ الفعلي المتزامن لعدة مهام في اللحظة ذاتها عبر أنوية معالجة متعددة أو وحدات تنفيذ متوازية.
    

4. **Amdahl's Law — قانون أمدال**
    

- English: A law showing that the non-parallelizable serial portion of a workload places an upper bound on achievable speedup regardless of how many cores are added.
    
- العربية: قانون يوضح أن الجزء التسلسلي غير القابل للموازاة في حمل العمل يضع حداً أقصى للتسريع الممكن مهما زاد عدد الأنوية.
    

5. **I/O Latency Masking — إخفاء زمن انتظار الإدخال والإخراج**
    

- English: Running other ready threads while one thread waits on slower I/O operations such as disk access or network communication, hiding waiting latency from overall progress.
    
- العربية: تشغيل خيوط جاهزة أخرى بينما ينتظر خيط ما عمليات إدخال وإخراج أبطأ مثل الوصول إلى القرص أو الاتصال بالشبكة، لإخفاء زمن الانتظار عن التقدم الكلي.
    

### الخيوط وحالاتها وذاكرتها (Threads, States & Stack Memory)

6. **Thread — خيط التنفيذ**
    

- English: An independent execution context within a process—comprising its own program counter, registers, stack, and thread control block—that serves as the schedulable unit of concurrency.
    
- العربية: سياق تنفيذ مستقل داخل العملية—يضم عداد البرنامج، والسجلات، والمكدس، وكتلة التحكم بالخيط الخاصة به—ويمثل وحدة التزامن القابلة للجدولة.
    

7. **Running State — حالة قيد التشغيل**
    

- English: The thread state in which a thread is actively executing instructions on a CPU core at that moment.
    
- العربية: حالة الخيط التي يكون فيها منفّذاً فعلياً للتعليمات على نواة المعالج في تلك اللحظة.
    

8. **Ready State — حالة جاهز للتنفيذ**
    

- English: The thread state in which a thread has all needed resources except the CPU and waits in the scheduler queue to be dispatched onto a core.
    
- العربية: حالة الخيط التي يمتلك فيها الخيط جميع الموارد اللازمة باستثناء المعالج وينتظر في طابور المجدول ليُسلَّم إلى نواة.
    

9. **Blocked State — حالة محجوب**
    

- English: The thread state in which a thread cannot run yet because it is waiting for an external event, lock release, or completion of an I/O operation.
    
- العربية: حالة الخيط التي لا يستطيع فيها العمل بعد لأنه ينتظر حدثاً خارجياً، أو تحرير قفل، أو اكتمال عملية إدخال وإخراج.
    

10. **POSIX Threads (`pthreads`) — خيوط POSIX**
    

- English: A standardized C/UNIX thread programming interface providing operations such as thread creation, termination, and joining threads.
    
- العربية: واجهة برمجة قياسية للخيوط في أنظمة UNIX وC توفر عمليات مثل إنشاء الخيوط وإنهائها وانتظار اكتمالها.
    

11. **Fork-Join Pattern — نمط التفرّع والانضمام**
    

- English: A parallel/concurrent execution pattern in which a thread spawns worker threads to perform tasks and later waits for those threads to finish before continuing.
    
- العربية: نمط تنفيذ متزامن/متوازٍ يتفرع فيه خيط لإنشاء خيوط عاملة لتنفيذ مهام ثم ينتظر انتهاءها جميعاً قبل متابعة التنفيذ.
    

12. **Thread Control Block (TCB) — كتلة التحكم بالخيط**
    

- English: The kernel or runtime data structure holding metadata and execution state for an individual thread, such as its scheduling state and saved context.
    
- العربية: بنية بيانات لدى النواة أو بيئة التشغيل تحفظ البيانات الوصفية وحالة التنفيذ الخاصة بخيط مفرد، مثل حالته في الجدولة وسياقه المحفوظ.
    

13. **Stack Frame — إطار المكدس**
    

- English: A per-call activation record pushed onto a thread's stack containing local variables, arguments, and the return address for a function invocation.
    
- العربية: سجل تفعيل لكل استدعاء يُدفع على مكدس الخيط ويحتوي على المتغيرات المحلية، والوسائط، وعنوان العودة عند استدعاء دالة.
    

14. **Stack Overflow — تجاوز سعة المكدس**
    

- English: A condition where a thread's stack grows beyond its allocated region—often from deep or unbounded recursion—risking corruption or termination.
    
- العربية: حالة يتمدد فيها مكدس الخيط خارج المساحة المخصصة له—غالباً بسبب استدعاء متكرر عميق أو غير محدود—مما يعرّض البيانات للتلف أو يوقف التنفيذ.
    

15. **Guard Pages — صفحات الحماية**
    

- English: Unmapped or protected memory pages placed at boundaries—such as stack limits—to trigger a hardware/kernel trap if accessed illegally.
    
- العربية: صفحات ذاكرة غير معيّنة أو محمية توضع عند الحدود—مثل حدود المكدس—لتوليد مقاطعة/مصيدة عند الوصول إليها بشكل غير مسموح.
    

### المزامنة وحالات السباق والأقفال (Synchronization, Race Conditions & Locks)

16. **Race Condition — حالة سباق**
    

- English: A bug or behavioral flaw in concurrent code where program outcome depends on the non-deterministic interleaving of threads accessing shared data.
    
- العربية: خلل في الشيفرة المتزامنة يجعل نتيجة البرنامج معتمدة على التداخل غير الحتمي للخيوط عند الوصول إلى بيانات مشتركة.
    

17. **Synchronization — المزامنة**
    

- English: Coordination mechanisms used to order or control access among concurrent threads and prevent race conditions on shared state.
    
- العربية: آليات التنسيق المستخدمة لترتيب أو ضبط وصول الخيوط المتزامنة ومنع حالات السباق على الحالة المشتركة.
    

18. **Mutual Exclusion — الاستبعاد المتبادل**
    

- English: A guarantee that at most one thread executes a designated portion of code or accesses a protected resource at any given time.
    
- العربية: ضمان ألا ينفّذ أكثر من خيط جزءاً محدداً من الكود أو يصل إلى مورد محمي في اللحظة نفسها.
    

19. **Critical Section — المقطع الحرج**
    

- English: A code segment accessing shared resources that must execute under mutual exclusion so concurrent threads do not corrupt shared state.
    
- العربية: مقطع برمجي يصل إلى موارد مشتركة ويجب أن يُنفَّذ تحت الاستبعاد المتبادل حتى لا تفسد الخيوط المتزامنة الحالة المشتركة.
    

20. **Lock / Mutex — القفل أو الميوتكس**
    

- English: A synchronization primitive supporting acquire and release operations that enforces mutual exclusion over a critical section and blocks contending threads until released.
    
- العربية: أداة مزامنة تدعم عمليتي الحجز والتحرير وتفرض الاستبعاد المتبادل على المقطع الحرج وتوقف الخيوط المتزاحمة حتى يُحرَّر القفل.
    

### دورة حياة العمليات (Process Lifecycle & Creation/Termination)

21. **`exit` — إنهاء العملية**
    

- English: The system call or operation that terminates the calling process, releases its resources, and passes an exit status code back to its parent process.
    
- العربية: نداء النظام أو العملية التي تُنهي العملية المستدعية، وتحرر مواردها، وتمرر رمز حالة الخروج إلى العملية الأب.
    

22. **Exit Status / Exit Code — رمز حالة الخروج**
    

- English: A numeric status returned when a process exits—conventionally zero for success and non-zero for failure—allowing parent processes or supervisors to inspect outcome.
    
- العربية: قيمة رقمية تُعاد عند خروج العملية—وتكون صفراً للنجاح وغير صفرية للفشل غالباً—لتتيح للعملية الأب أو المراقب معرفة نتيجة التنفيذ.
    

23. **`fork` — استنساخ العملية**
    

- English: A system call that creates a new child process as a clone of the calling parent process with its own address space, returning zero in the child and the child's PID in the parent.
    
- العربية: نداء نظام ينشئ عملية ابنة جديدة كنسخة من العملية الأب المستدعية بمساحة عناوين خاصة بها، ويعيد صفراً في الابن ومعرّف العملية (`PID`) للابن في الأب.
    

24. **`exec` — استبدال البرنامج التنفيذي**
    

- English: A system call family that replaces the current process's address space and program image with a brand-new program to execute.
    
- العربية: عائلة من نداءات النظام تستبدل مساحة العناوين وصورة البرنامج الحالية للعملية ببرنامج جديد بالكامل لتنفيذه.
    

25. **Fork Bomb — قنبلة التفرّع**
    

- English: A pattern or attack where a process repeatedly forks new processes without bound, rapidly exhausting process table entries, memory, or CPU resources.
    
- العربية: نمط أو هجوم تقوم فيه عملية بتوليد عمليات جديدة بشكل متكرر دون قيود، مما يستنزف إدخالات جدول العمليات أو الذاكرة أو موارد المعالج بسرعة.
    

26. **`init` — العملية الأولية**
    

- English: The initial user-level process started by the kernel at boot that serves as the root ancestor of user processes and adopts orphaned child processes.
    
- العربية: العملية الأولى على مستوى المستخدم التي تبدأها النواة عند الإقلاع وتُعد الجذر لعمليات المستخدم وتتبنى العمليات اليتيمة عند انتهاء آبائها.
    

27. **Process Tree — شجرة العمليات**
    

- English: The hierarchical parent-child relationship among processes in an operating system, originating from the initial boot process down to spawned descendants.
    
- العربية: العلاقة الهرمية بين الآباء والأبناء للعمليات في نظام التشغيل، بدءاً من عملية الإقلاع الأولية وصولاً إلى العمليات المتفرعة عنها.