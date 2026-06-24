
## Chapter 5 — Lesson List

Table

| #   | Lesson                                | What It Covers                                                   |
| :-- | :------------------------------------ | :--------------------------------------------------------------- |
| 1   | **What Are Containers?**              | OS virtualization vs. VMs; kernel sharing; process wrapper model |
| 2   | **History of Containers**             | chroot → FreeBSD jails → Solaris Zones → LXC → Docker            |
| 3   | **Creating a Container**              | `docker create` vs. `docker run`; naming; labels; basic config   |
| 4   | **Basic Configuration**               | Environment variables, hostname, DNS, networking modes           |
| 5   | **Storage Volumes**                   | Bind mounts, Docker volumes, `tmpfs`, persistence patterns       |
| 6   | **Resource Quotas**                   | CPU limits, memory limits, cgroups, OOM behavior                 |
| 7   | **Starting a Container**              | `docker start`, foreground vs. background, attaching             |
| 8   | **Auto-Restarting a Container**       | Restart policies (`always`, `unless-stopped`, `on-failure`)      |
| 9   | **Stopping a Container**              | `docker stop`, graceful shutdown, signal handling                |
| 10  | **Killing a Container**               | `docker kill`, force termination, SIGKILL vs. SIGTERM            |
| 11  | **Pausing and Unpausing a Container** | Freezing processes with `docker pause` / `docker unpause`        |
| 12  | **Cleaning Up Containers and Images** | `docker rm`, `docker prune`, `docker system df`                  |
| 13  | **Windows Containers**                | Windows container modes, Nano Server, vs. Linux containers       |
| 14  | **Wrap-Up**                           | Chapter summary and transition to Chapter 6                      |

ملخص عن الباب

نحن الآن بصدد الانتقال إلى **الفصل الخامس**، وهو فصل استراتيجي جداً في رحلتك لتعلم دوكر. إذا كانت الفصول السابقة قد علمتك "كيف تبني الحاوية"، فإن هذا الفصل يعلمك **"كيف تضع الحاويات في سياقها الصحيح"** وتحديداً التعامل مع **إدارة التكوين (Configuration Management)** والـ **Daemons** داخل الحاويات.

## ملخص الفصل الخامس: "التحكم في العمليات والبيئة"

في الفصول الماضية، بنينا حاويات تشغل أمراً واحداً وتنتظر. ولكن في عالم التطبيقات الحقيقية، أنت تحتاج إلى:

1. **التحكم في عدة عمليات:** ماذا لو كان تطبيقك يحتاج إلى قاعدة بيانات داخلية، وخادم ويب، ومراقب (Monitor) يعملون جميعاً في نفس الحاوية؟
    
2. **إدارة الإعدادات:** كيف تغير إعدادات التطبيق دون إعادة بناء الصورة بالكامل؟
    
3. **فصل المسؤوليات:** كيف تجعل الصورة "عامة" (Generic) وتمرر لها "الخصوصية" (Configuration) عند وقت التشغيل؟
    

هذا الفصل يركز على استخدام أدوات مثل **Supervisor** (الذي جربناه في تطبيقك) للتحكم في العمليات (Process Control)، وكيفية إدارة متغيرات البيئة والملفات لإنشاء حاويات قابلة لإعادة الاستخدام في بيئات مختلفة (Development vs Production).

## استعراض دروس الفصل الخامس (خارطة الطريق)

سنمر خلال هذا الفصل على أربعة دروس رئيسية:

### 1. إدارة العمليات المتعددة (Managing Multiple Processes)

ستتعلم لماذا لا يفضل تشغيل أكثر من عملية في حاوية واحدة (قاعدة الـ 1:1)، ولكن كيف يمكنك فعل ذلك بأمان باستخدام أدوات مثل `Supervisor` عندما لا يكون هناك بديل، وكيف تمنع الحاوية من الانغلاق المفاجئ إذا فشلت إحدى العمليات الفرعية.

### 2. التكوين الديناميكي (Dynamic Configuration)

هنا ننتقل من "الصور الثابتة" إلى "الصور المرنة". ستتعلم كيف تمرر المتغيرات (`ENV`) والملفات الخارجية (`Volumes`) لتغيير سلوك التطبيق في لحظة التشغيل، بدلاً من حرق القيم داخل الـ `Dockerfile`.

### 3. تقنيات الـ Daemons (العمليات الخلفية)

سنغوص في كيفية تحويل التطبيقات إلى `Daemons` تعمل في الخلفية بشكل صحيح، وكيفية ربط "إشارات النظام" (Unix Signals) بحيث إذا أوقفت الحاوية (`docker stop`)، يتم إغلاق التطبيق بأمان ولا يحدث فقدان للبيانات.

### 4. أفضل الممارسات في الـ Production

سيعلمك الفصل كيف تبني حاويات "نظيفة"؛ لا تحتوي على أدوات إضافية لا يحتاجها التطبيق (Security hardening)، وكيف تتجنب جعل الحاوية تشغل برامج زائدة تستهلك موارد السيرفر.

### كيف سنذاكر هذا الفصل؟

بما أننا أصبحنا "محترفين" في قراءة الـ Logs وتفكيك الـ SHAs، سنتبع في هذا الفصل أسلوب **"التطبيق المباشر"**:

1. سنبني حاوية بسيطة تعمل كخادم.
    
2. سنضيف لها `Supervisor` ليدير العملية.
    
3. سنقوم بـ "تخريب" أحد ملفات الإعدادات لنرى كيف يكتشف السوبرفايزر الخطأ ويعيد تشغيل العملية.


----

# **Lesson 1: What Are Containers?**

In **Chapter 5: Working with Containers**, we move from the "recipe" (the image) to the actual "running process" (the container).

Here is what we will cover:

- **The Container Concept:** Unlike Virtual Machines, containers share the host's kernel, making them much more resource-efficient.
- **Lifecycle Management:** We'll look beyond `docker run` to understand the individual steps of `create`, `start`, `stop`, `pause`, and `kill`.
- **Basic Configuration:** How to set custom names, labels, hostnames, and DNS settings.
- **Resource Quotas:** Using Linux **cgroups** to limit how much CPU and Memory a container can consume.
- **Storage Volumes:** How to use bind mounts and volumes to persist data after a container is destroyed.



----

```
What Are Containers?

You might be familiar with virtualization systems like VMware or KVM that allow you to run a complete Linux kernel and operating system on top of a virtualized layer, commonly known as a hypervisor. This approach provides very strong isolation between workloads because each VM hosts its own operating system kernel that sits in a separate memory space on top of a hardware virtualization layer.

Containers are fundamentally different since they all share a single kernel, and isola‐ tion between workloads is implemented entirely within that one kernel. This is called operating system virtualization.

The libcontainer README provides a good, short definition of a container:  
A container is a self-contained execution environment that shares the kernel of the

host system and is (optionally) isolated from other containers in the system.

One of the major advantages of containers is resource efficiency, because you don’t need a whole operating system instance for each isolated workload. Since you are sharing a kernel, there is one fewer layer of indirection between the isolated task and the real hardware underneath. When a process is running inside a container, there is only a little bit of code that sits inside the kernel managing the container. Contrast this with a VM, where a second layer would be running. In a VM, calls by the process to the hardware or hypervisor would require bouncing in and out of privileged mode on the processor twice, thereby noticeably slowing down many calls.
```

هذا النص يشرح **الفلسفة الأساسية** التي جعلت "الحاويات" (Containers) ثورة في عالم البرمجيات. لفهم الفرق بين الـ Virtual Machines (VMs) والحاويات، دعنا نستخدم التشبيه الذي يفضله المهندسون دائماً: **البيت المستقل مقابل الشقة في عمارة**.

### 1. الـ Virtual Machines (VMs) - "البيوت المستقلة"

تخيل أن الـ VM هي **بيت مستقل** مبني على أرضك (السيرفر الفيزيائي):

- كل بيت يحتاج إلى أساسات، سباكة، كهرباء، وطاقم صيانة خاص به (وهذا يمثل **نظام التشغيل الكامل Kernel** داخل كل VM).
    
- **العزل:** قوي جداً، لأن كل بيت له سور عازل تماماً عن البيت الآخر.
    
- **التكلفة:** استهلاك ضخم للموارد؛ لأنك تضطر لتشغيل 10 أنظمة تشغيل كاملة إذا كان لديك 10 تطبيقات، مما يستهلك الرامات والمعالج.
    

### 2. الحاويات (Containers) - "الشقق في عمارة واحدة"

الحاوية هي **شقة** داخل عمارة واحدة كبيرة (السيرفر):

- كل الشقق تشترك في "نظام التأسيسات" الرئيسي للعمارة (وهذا يمثل **الـ Kernel الواحد**).
    
- **العزل:** يتم العزل داخل النظام نفسه؛ حيث تظن كل شقة أنها مستقلة، لكنها في الحقيقة تعيش فوق نفس النواة (Kernel).
    
- **التكلفة:** كفاءة عالية جداً (Resource Efficiency)؛ لأنك لا تحتاج لتكرار نظام التشغيل، فالحاوية هي مجرد "ملفات وتطبيقات" فوق نواة النظام الأساسي.
    

### لماذا الحاويات أسرع وأكثر كفاءة؟ (نقاط الكتاب الجوهرية)

يشير الكتاب إلى نقطة تقنية عميقة جداً وهي **"الاستغناء عن طبقة الوساطة"**:

1. **في الـ VM:** عندما يطلب تطبيقك داخل الـ VM شيئاً من الهاردوير، يمر الطلب عبر: (نظام التشغيل الخاص بالـ VM) ثم (الـ Hypervisor) ثم (الهاردوير). هذا يسمى **"طبقة وساطة إضافية" (Indirection Layer)**.
    
2. **في الحاوية:** الطلب يخرج مباشرة من التطبيق إلى نواة النظام الأساسي (Host Kernel) ثم إلى الهاردوير. لا يوجد وسيط.
    

#### لماذا يسبب هذا "بطئاً" في الـ VM؟

يوضح النص أن المعالج (Processor) له وضعان:

- **وضع المستخدم (User mode):** حيث تعمل برامجك.
    
- **وضع الصلاحيات (Privileged mode):** حيث يعمل نظام التشغيل ليتحدث مع الهاردوير.
    

في الـ VM، عندما يطلب برنامجك شيئاً، يضطر المعالج للقفز ذهاباً وإياباً بين هذه الأوضاع **مرتين (Bouncing in and out)**، مما يسبب تأخيراً في الأداء. أما في الحاوية، فالقفزة تكون أسرع وأبسط، لأن النواة واحدة والوسيط مفقود.

### التعريف الذي يجب أن تحفظه (من libcontainer):

> **"الحاوية هي بيئة تنفيذ مكتفية ذاتياً تشترك في نواة النظام المضيف (Host Kernel) ومعزولة (اختيارياً) عن الحاويات الأخرى في نفس النظام."**
"A container is a self-contained execution environment that shares the kernel of the host system and is (optionally) isolated from other containers in the system."

----

```
But the container approach does mean that you can only run processes that are compatible with the underlying kernel. For example, unlike hardware virtualization provided by technologies like VMware or KVM, Windows applications cannot run natively inside a Linux container on a Linux host. Windows applications can, how‐ ever, run inside Windows containers on a Windows host. So containers are best thought of as an OS-specific technology where you can run any of your favorite applications or daemons that are compatible with the container server’s kernel. When thinking of containers, you should try very hard to throw out what you might already know about VMs and instead conceptualize a container as a wrapper around a normal process that runs on the server.
```

هذه الفقرة هي **"لحظة التنوير"** في عالم الحاويات. الكاتب هنا يحاول تغيير "عقليتك" (Mindset) لكي تتوقف عن التفكير في الحاويات كأنها "أجهزة كمبيوتر صغيرة" (كما تفعل في الـ VM) وتبدأ في التفكير فيها كأنها **"عمليات (Processes) بملابس تنكرية"**.

دعنا نفكك هذا المبدأ العبقري:

### 1. الحاوية مقيدة بـ "نواة" نظام التشغيل (OS-Specific)

هذا هو العيب (أو القيد) الوحيد والمهم للحاويات:

- **في الـ VM:** يمكنك تشغيل Linux فوق Windows، أو Windows فوق Mac، لأن الـ Hypervisor يوفر عتاداً افتراضياً كاملاً.
    
- **في الحاوية:** بما أنك تشارك "نواة النظام" (Kernel) الخاصة بالمضيف (Host)، فأنت مقيد:
    
    - لا يمكنك تشغيل تطبيق Windows داخل حاوية Linux (لأن الـ Kernel لا يفهم لغة Windows).
        
    - لا يمكنك تشغيل تطبيق Linux داخل حاوية Windows (إلا إذا كنت تستخدم طبقات محاكاة).
        
- **الخلاصة:** الحاوية هي تقنية "خاصة بنظام التشغيل" (OS-Specific). إذا كان السيرفر الذي تستأجره يعمل بنظام Linux، فكل حاوياتك يجب أن تكون Linux.
    

### 2. "تخلص من عقليتك القديمة عن الـ VM" (The Paradigm Shift)

الكاتب يطلب منك طلباً صعباً: **"تجاهل كل ما تعرفه عن الـ VMs"**. لماذا؟

- **عقلية الـ VM:** هي عقلية "إدارة نظام تشغيل" (إدارة المستخدمين، إدارة التحديثات، ضبط خدمات النظام مثل الـ SSH والـ Cron).
    
- **عقلية الحاوية:** هي عقلية "إدارة عملية" (Process).
    

الكاتب يقول: **"فكر في الحاوية كأنها مجرد غلاف (Wrapper) حول عملية (Process) عادية"**.

### 3. ما المقصود بـ "غلاف حول عملية عادية"؟

تخيل أن لديك تطبيقاً مكتوباً بلغة Node.js أو Python. هذا التطبيق عندما تشغله على جهازك، هو مجرد `Process` لها رقم (PID).

- **بدون حاوية:** هذا التطبيق يرى كل الملفات في جهازك، ويمكنه الوصول لكل المستخدمين، ويستخدم مكتبات النظام المشتركة.
    
- **مع الحاوية:** أنت تضع هذا التطبيق داخل "غلاف" شفاف. هذا الغلاف يقول للـ Kernel:
    
    - "أيها النظام، اجعل هذه العملية تظن أن هذا المجلد (المعزول) هو الـ Root."
        
    - "اجعلها تظن أنها الوحيدة التي تعمل على هذا السيرفر."
        
    - "لا تدعها ترى أي عمليات أخرى غيرها."
        

**المحصلة النهائية:** الحاوية ليست نظام تشغيل، هي مجرد **تطبيق (Process) تم تقييده أمنياً وتنظيمياً** ليعمل في بيئة معزولة تماماً عن بقية العمليات على نفس النظام.

### كيف يغير هذا فهمك للـ DevOps؟

عندما تتعامل مع الحاويات بهذه العقلية، ستتوقف عن محاولة تثبيت خدمات نظام (مثل `systemd` أو `cron` أو `SSH`) داخل الحاوية لأنها ببساطة ليست نظام تشغيل! ستعرف أن مهمتك هي: **"كيف أجعل هذه العملية (Process) تعمل بأفضل كفاءة داخل هذا الغلاف؟"**.



---
---
[Q1]
اشرح لى باستفاضة 
namespaces - cgroups

[A1]

بما أنك أصبحت تفكر في الحاويات كأنها "عمليات (Processes) داخل أغلفة"، فقد حان الوقت لفتح الصندوق الأسود ومعرفة **كيف** يصنع لينكس هذا "الغلاف الشفاف" الذي يجعل العملية تظن أنها وحيدة في النظام.

السر يكمن في تقنيتين مدمجتين في نواة لينكس (Linux Kernel) هما **Namespaces** و **cgroups**. فكر فيهما كالتالي:

- **Namespaces:** هي تقنية **الرؤية والعزل** (تقول للعملية: "هذا هو العالم الخاص بك فقط").
    
- **cgroups:** هي تقنية **التحكم في الموارد** (تقول للعملية: "هذا هو نصيبك فقط من الطعام/الكهرباء").
    

## 1. الـ Namespaces: "سحر التخيّل" (Isolation)

تخيل أنك وضعت شخصاً في غرفة، وأقنعته أن هذه الغرفة هي كل الكون، ولا يوجد عالم خارجها. الـ Namespaces تفعل ذلك للعملية (Process). هناك أنواع عديدة من الـ Namespaces، وأهمها التي يستخدمها دوكر:

- **PID Namespace (عزل العمليات):** تجعل العملية تظن أنها تمتلك رقم PID 1 (أي أنها أول عملية في النظام)، ولا تستطيع رؤية أي عملية أخرى تعمل بجانبها على السيرفر الحقيقي.
    
- **NET Namespace (عزل الشبكة):** تمنح الحاوية كارت شبكة خاص، وعناوين IP خاصة، وجدار حماية خاص. الحاوية لا ترى كروت الشبكة الحقيقية للجهاز.
    
- **MNT Namespace (عزل نظام الملفات):** تجعل الحاوية ترى مجلد `root` الخاص بها فقط. هي لا تعرف شيئاً عن ملفات النظام الحقيقية أو ملفات الحاويات الأخرى.
    
- **UTS Namespace (عزل اسم الجهاز):** تسمح للحاوية بأن يكون لها اسم `hostname` مختلف عن السيرفر الأصلي.
    
- **IPC Namespace (عزل الاتصال):** تمنع الحاوية من الاتصال بـ "ذاكرة العمليات" (Shared Memory) الخاصة بعمليات أخرى.
    

**الخلاصة:** الـ Namespaces هي "النظارة" التي يرتديها التطبيق ليرى العالم بالطريقة التي نريدها نحن (المطورين).

## 2. الـ cgroups (Control Groups): "شرطي المرور" (Resource Management)

إذا كانت الـ Namespaces تمنع الحاوية من "رؤية" الآخرين، فإن الـ **cgroups** تمنع الحاوية من "أكل" موارد السيرفر بالكامل!

تخيل لو أن تطبيقاً داخل حاوية أصابه خلل وبدأ يستهلك 100% من المعالج (CPU) أو كل الرامات (RAM). لولا الـ cgroups، لانهار السيرفر بالكامل. الـ cgroups تقوم بالآتي:

- **القيود (Limits):** يمكنك القول: "هذه الحاوية ممنوع لها أن تستهلك أكثر من 512 ميجابايت من الرام". إذا حاولت الحاوية تجاوز ذلك، يقوم النظام بقتلها (OOM Kill) حمايةً للبقية.
    
- **الأولوية (Prioritization):** يمكنك القول: "هذه الحاوية (قاعدة البيانات مثلاً) لها أولوية قصوى في استخدام المعالج، وتلك الحاوية (تطبيق الـ Logs) لها أولوية منخفضة".
    
- **المراقبة (Accounting):** تقوم الـ cgroups بمراقبة كم استهلكت الحاوية بالضبط (هذا ما تراه عندما تكتب `docker stats`).
    
- **التحكم (Control):** يمكنك تجميد الحاوية بالكامل (`docker pause`) عن طريق سحب كل مواردها مؤقتاً عبر الـ cgroups.
    

## جدول المقارنة الفلسفي:

|**الميزة**|**الـ Namespaces (العزل)**|**الـ cgroups (التحكم)**|
|---|---|---|
|**وظيفتها الأساسية**|منع الحاوية من **رؤية** أو **التأثير** على الآخرين.|منع الحاوية من **استهلاك** موارد أكثر مما تستحق.|
|**التشبيه**|"جدران عازلة للصوت" (لا ترى ولا تسمع ما بالخارج).|"حصة الطعام" (محدد لك كمية معينة لا تتجاوزها).|
|**النتيجة**|أمان واستقلالية.|استقرار وعدالة في توزيع الموارد.|

### كيف يربط دوكر بينهما؟

عندما تكتب `docker run -d --memory 512m --name my-app my-image`:

1. **دوكر يطلب من الـ Namespaces:** "اصنع غلافاً لهذه العملية بحيث لا ترى أي عمليات أخرى (PID) ولا ترى شبكة السيرفر الحقيقية".
    
2. **دوكر يطلب من الـ cgroups:** "ضع هذه العملية داخل حزمة تحكم محدودة بـ 512 ميجابايت من الرام".
    

**الآن يا أحمد، هل أصبحت الصورة واضحة؟ الحاوية ليست "سحراً"، هي مجرد تطبيق عادي قيدناه بـ "نظارة خادعة" (Namespaces) و "نظام حصص" (cgroups). هل تريد أن نتطرق لكيف نرى هذه الـ Namespaces على جهازك الـ Ubuntu الآن بأمر بسيط؟**



---

[Q2]
هل هذا كل ما احتاج معرفته ؟
الا احتاج ان اعرف عنهم من زاوية os بالتفاصيل؟

[A2]

سؤالك ينم عن عقلية باحث لا يكتفي بالقشور!

الإجابة المختصرة هي: **ما شرحته لك سابقاً هو "ما تحتاج معرفته لتكون مهندس DevOps محترف"، أما الزاوية التي تسأل عنها الآن فهي "ما تحتاج معرفته لتكون مطور Kernel أو مهندس أنظمة (System Architect)".**

إذا كنت تريد الغوص في أعماق الـ OS (نظام التشغيل)، فأنت هنا تدخل في منطقة **"استدعاءات النظام" (System Calls)**. إليك كيف ينظر نظام التشغيل (Linux) لهذه الأمور بالتفصيل الممل:

### 1. في مستوى الـ Namespaces (المستوى التقني البحت)

لينكس لا "يصنع" حاوية، لينكس لديه استدعاء نظام (Syscall) شهير جداً يسمى **`clone()`**. عندما يطلب دوكر من لينكس إنشاء حاوية، هو لا يستخدم أمراً سحرياً، بل يستدعي `clone()` مع **"أعلام" (Flags)** محددة.

- **الأعلام (Flags):**
    
    - `CLONE_NEWPID`: أخبر النظام أن هذه العملية الجديدة يجب أن تبدأ بنطاق PID جديد (لتصبح هي PID 1).
        
    - `CLONE_NEWNET`: أخبر النظام أن هذه العملية تحتاج لمكدس شبكي (Network Stack) مستقل.
        
    - `CLONE_NEWNS`: أخبر النظام بإنشاء نطاق تحميل (Mount Namespace) جديد.
        

**المستوى الذي يجب أن تبحث فيه (إذا أردت التفاصيل):** ابحث عن الاستدعاء `unshare()`. هذا الأمر هو الذي يقوم بـ "فك ارتباط" العملية عن الـ Namespaces الحالية لتدخل في نطاق جديد. أي مبرمج نظام يستخدم `unshare` يمكنه صنع حاويته الخاصة بدون دوكر!

### 2. في مستوى الـ cgroups (المستوى الهيكلي)

الـ cgroups في لينكس ليست مجرد أداة، بل هي **نظام ملفات افتراضي (Virtual Filesystem)**. إذا دخلت في جهازك الـ Ubuntu إلى هذا المسار:

Bash

```
cd /sys/fs/cgroup/
```

ستجد ملفات حقيقية! نعم، لينكس يدير الموارد عن طريق القراءة والكتابة في هذه الملفات.

- إذا أردت تحديد الرام لحاوية، دوكر يقوم حرفياً بكتابة رقم معين داخل ملف يسمى `memory.limit_in_bytes` في هذا المسار.
    
- نظام التشغيل يراقب هذا الملف باستمرار؛ فإذا تجاوزت العملية القيمة المكتوبة فيه، يقوم الـ Kernel فوراً بإرسال إشارة `SIGKILL` للعملية.
    

### هل يجب عليك تعلم هذا بالتفصيل؟

لكي تقرر، اسأل نفسك:

1. **هل أنت مهتم ببناء أدوات تشبه دوكر (Container Engines)؟**
    
    - إذا كانت الإجابة **نعم**: نعم، يجب أن تدرس الـ `man pages` الخاصة بـ `cgroups` و `namespaces` وتعرف كيف تتعامل مع الـ `syscalls` بلغة C أو Go.
        
2. **هل أنت مهتم بـ Troubleshooting (حل المشاكل المعقدة في الإنتاج)؟**
    
    - إذا كانت الإجابة **نعم**: فالمعرفة التي أخذتها مني تكفي، لكنك ستحتاج لتعلم **أدوات المراقبة** مثل `htop`، `nsenter` (لدخول الـ namespace الخاصة بحاوية معينة)، و `cgroup-tools`.
        

### نصيحتي لك كزميل:

لا تغرق في تفاصيل الـ Kernel الآن. عالم الحاويات واسع، والتعمق الزائد في الـ OS قد يشتت انتباهك عن تعلم **"الـ Orchestration"** (مثل Kubernetes) وهي المهارة المطلوبة في سوق العمل.

**المستوى التالي الذي أنصحك به بدلاً من الـ Kernel:** تعلم كيف تتفاعل الحاوية مع **Storage Drivers** (كيف يتم تخزين الطبقات على القرص مثل Overlay2)، وكيف تدار **الشبكات** (Networking) تحت غطاء `iptables` و `bridge networks`. فهذه هي المنطقة التي يقع فيها 90% من مشاكل الحاويات في الواقع العملي.

**هل تريد أن نلقي نظرة سريعة على ملفات الـ `/sys/fs/cgroup` على جهازك لنرى كيف يرى النظام الحاويات كملفات؟**

---
---


### Interview Questions

**Junior:** What is the difference between a container and a VM?

> A VM virtualizes hardware and runs a full guest OS with its own kernel. A container virtualizes the OS and shares the host kernel, making it lighter and faster.

**Mid-Level:** What Linux kernel features enable containers?

> Namespaces for isolation, cgroups for resource limits, and union filesystems (like OverlayFS) for layered storage.

**Senior:** When would you choose a VM over a container?

> For untrusted/multi-tenant workloads requiring strong isolation, for running different kernel versions, or for legacy apps requiring full OS control.

---
---
---

# **Lesson 2: History of Containers**

---

## Level 1 — 30 Seconds

> Containers evolved from simple filesystem isolation (`chroot`) to process-level virtualization (FreeBSD jails, Solaris Zones, LXC) before Docker made them portable and developer-friendly in 2013.

---

## Level 2 — 5 Minutes

The idea of isolating processes is not new. In 1979, Unix introduced `chroot`, which changed a process's root directory — the first step toward filesystem isolation. In the 2000s, FreeBSD Jails and Solaris Zones added stronger boundaries: separate users, processes, and networks. But these were tightly coupled to specific operating systems. In 2008, Linux Containers (LXC) brought OS-level virtualization to Linux using namespaces and cgroups. Docker (2013) didn't invent containers — it made them **easy to build, ship, and run** by adding a portable image format, a registry ecosystem, and a simple CLI. The history matters because it explains why containers are lightweight (they reuse the kernel) and why Docker succeeded where earlier technologies stalled (developer experience and portability).

---

## Level 3 — 30 Minutes Deep Dive

### 1. The Timeline

Table

|Year|Technology|What It Introduced|Limitation|
|:--|:--|:--|:--|
|**1979**|`chroot`|Filesystem isolation by changing root directory|No process or network isolation; trivial to escape|
|**1982**|`chroot` in BSD 4.2|Formalized as a system call|Still just filesystem|
|**1998**|FreeBSD Jails|Separate users, processes, filesystems, and network stacks per jail|FreeBSD-only; no image portability|
|**2001**|Linux VServer|Early Linux OS virtualization using patches|Required kernel patches; never mainstream|
|**2004**|Solaris Zones|Full OS-level virtualization with resource controls|Solaris-only; enterprise licensing|
|**2005**|OpenVZ|Linux containers with shared kernel|Required patched kernel; no upstream merge|
|**2006**|Process Containers (Google)|Precursor to cgroups for resource limiting|Renamed to cgroups in 2007|
|**2007**|**cgroups** (merged into Linux 2.6.24)|Resource accounting and limiting|Infrastructure only; no user-friendly tooling|
|**2008**|**LXC**|First mainstream Linux container runtime using namespaces + cgroups|Complex to configure; no image standard|
|**2011**|**systemd-nspawn**|Lightweight container tool from systemd|Tied to systemd; limited ecosystem|
|**2013**|**Docker**|Image format, layered storage, registry, simple CLI|Initially built on LXC; later used libcontainer|
|**2015**|**OCI** (Open Container Initiative)|Standardized image (`runtime-spec`, `image-spec`)|Industry-wide standardization|
|**2015+**|**containerd, runc, CRI-O**|Pluggable, standards-compliant runtimes|Ecosystem fragmentation but standardization|

### 2. Deep Dive into Each Era

#### `chroot` (1979) — The Seed

bash

```bash
# You can still use chroot today
sudo chroot /var/myroot /bin/bash
```

- **What it did:** Changed the perceived root directory (`/`) for a process.
    
- **Analogy:** Like putting blinders on a horse — it can only see what's in front of it, but it's still the same horse on the same track.
    
- **Why it mattered:** Proved that processes could be restricted in what filesystem they see.
    
- **Why it failed as isolation:** A process could `cd ..` out of the chroot if it had root privileges, and it shared everything else (network, processes, users).
    

#### FreeBSD Jails (1998) — The First Real Container

- **What it added:** Virtualized users, processes, filesystems, and network stacks.
    
- **Analogy:** Like a prison cell — inmates have their own bed, toilet, and space, but the building is still one structure.
    
- **Why it stalled:** FreeBSD was niche. No standard image format meant every jail was hand-built.
    

#### Solaris Zones (2004) — Enterprise-Grade Isolation

- **What it added:** Full OS-level virtualization with strict resource controls and "Branded Zones" to run Linux binaries.
    
- **Analogy:** Like a fully furnished condo with its own utilities metered separately, inside a larger building.
    
- **Why it stalled:** Solaris was expensive and proprietary. When Oracle acquired Sun, Solaris declined.
    

#### LXC (2008) — Linux Gets Containers

- **What it added:** The first usable Linux container tool using the newly merged **namespaces** (2002–2008) and **cgroups** (2007).
    
- **Analogy:** Like having all the raw materials to build an apartment (steel, concrete, glass) but no construction crew or blueprint system.
    
- **Why it stalled:** LXC required manual configuration files, root privileges, and deep Linux knowledge. It was a tool for sysadmins, not developers.
    

#### Docker (2013) — The Revolution

- **What Docker added that was new:**
    
    1. **Image format:** A blueprint for containers (immutable, layered, portable)
        
    2. **Dockerfile:** A recipe to build images reproducibly
        
    3. **Registry (Docker Hub):** GitHub for images — `docker push` / `docker pull`
        
    4. **User experience:** One command to go from source to running container
        
    5. **Layered storage (UnionFS/OverlayFS):** Efficient image distribution
        
- **Analogy:** Docker didn't invent the apartment — it invented **IKEA for apartments**. You get a flat-pack blueprint, standardized parts, and instructions anyone can follow. Before Docker, you had to be a construction engineer to build an apartment.
    

### 3. Why This History Matters in Production

Table

|Historical Lesson|Production Impact|
|:--|:--|
|`chroot` taught us filesystem isolation|Modern containers still use `pivot_root` for filesystem isolation|
|Jails/Zones taught us multi-tenancy|Kubernetes namespaces are the spiritual successor|
|cgroups taught us resource control|Kubernetes `requests` and `limits` are cgroups under the hood|
|LXC taught us the kernel was ready|Docker proved developers were ready|
|OCI standardized the format|You can use Docker, containerd, CRI-O, or Podman interchangeably|

### 4. The Docker Architecture Evolution

plain

```plain
2008: LXC
  └── Required manual config, root-only, no images

2013: Docker 0.x
  └── LXC as backend + Docker image format + CLI

2014: Docker 1.x
  └── libcontainer (Go-native, no LXC dependency)

2015: runc + containerd (donated to CNCF)
  └── Standardized runtime, pluggable architecture

2016+: Kubernetes adopts CRI
  └── containerd, CRI-O become the standard in K8s
```

### 5. Key Mindset Shift

> **"Docker didn't invent containers. Docker invented the container _ecosystem_."**

Before Docker, containers were a systems administration trick. After Docker, containers became the standard unit of software deployment.

### 6. Interview Questions

**Junior:** What did Docker invent?

> Docker didn't invent containers — it invented the portable image format, Dockerfile, and registry ecosystem that made containers accessible to developers.

**Mid-Level:** What is the difference between LXC and Docker?

> LXC is a low-level Linux container runtime requiring manual configuration. Docker is a platform with an image format, build system, registry, and runtime that abstracts away complexity.

**Senior:** Why did containers succeed where Solaris Zones and FreeBSD Jails failed?

> Zones and Jails were OS-specific and lacked a portable image format and developer-friendly tooling. Docker provided cross-platform portability (via the kernel compatibility layer), immutable images, and a registry ecosystem that enabled CI/CD workflows.

**Senior+:** What is the OCI and why does it matter?

> The Open Container Initiative standardizes container image and runtime specifications. It matters because it prevents vendor lock-in — a container built with Docker can run with containerd, CRI-O, or Podman.


---
---
---

# **Lesson 3: Creating a Container**

---

## Level 1 — 30 Seconds

> You create a container with `docker create` (prepares but doesn't start) or `docker run` (creates and starts immediately). You can name it, label it, and configure its environment before it ever executes.

---

## Level 2 — 5 Minutes

**`docker create`** instantiates a container from an image without starting it — it's like buying a car but not turning the key.
**`docker run`** does both in one step: it calls **`create`** then **`start`**. 
When creating, you specify: 
	- the image, a name (otherwise Docker generates a random one like `nostalgic_einstein`), 
	- labels (key-value metadata for organization), 
	- environment variables, 
	- port mappings, 
	- volume mounts, 
	- and resource limits. 
The container is configured at creation time; most settings are immutable after creation (though some, like labels, can be updated). 
Understanding **`create`** vs. **`run`** matters for production because orchestrators like Kubernetes separate the **"specification"** phase from the **"execution"** phase, and **`docker create`** mirrors that pattern.

---

## Level 3 — 30 Minutes Deep Dive

### 1. The Two Commands

Table

|Command|What It Does|Use Case|
|:--|:--|:--|
|`docker create IMAGE`|Creates filesystem, network, config; does **not** start the process|Pre-staging containers, setting up before a coordinated start|
|`docker run IMAGE`|`create` + `start` + optionally attaches to output|Interactive development, one-off tasks, standard workflow|

bash

```bash
# Create only — container exists but process is not running
docker create --name mynginx -p 8080:80 nginx
# → Returns container ID, but `docker ps` won't show it (only `docker ps -a`)

# Create and start — the common path
docker run -d --name mynginx -p 8080:80 nginx
# → Container is running immediately
```

### 2. Anatomy of `docker create`

When you run `docker create`, Docker performs these steps internally:

plain

```plain
Docker Client
    │
    ▼
Docker Daemon
    │
    ├── 1. Parse CLI flags (image, name, ports, volumes, env, etc.)
    │
    ├── 2. Pull image from registry (if not local)
    │
    ├── 3. Set up container filesystem (OverlayFS layers)
    │
    ├── 4. Configure Linux namespaces (PID, Network, Mount, etc.)
    │
    ├── 5. Configure cgroups (CPU, memory limits — if specified)
    │
    ├── 6. Generate container config.json (OCI runtime spec)
    │
    ├── 7. Register container in Docker's state store 
    │
    └── 8. Return container ID (process NOT started)
```

### 3. Naming and Identification

bash

```bash
# Docker generates random names if you don't specify one
docker run -d nginx
# → 7f3a2b1c4d5e... (ID) named "nostalgic_einstein"

# Best practice: explicit names for anything non-throwaway
docker run -d --name web-frontend -p 80:80 nginx

# Names must be unique per Docker host
docker run -d --name web-frontend nginx  # ERROR: name already in use
```

**ID vs. Name:**

- **ID** (64-char hex): Globally unique, immutable
    
- **Name**: Human-readable, but host-scoped and mutable
    

### 4. Labels — Metadata for Organization

bash

```bash
# Labels are key-value pairs for filtering and automation
docker run -d \
  --name api-server \
  --label app=todo-api \
  --label env=production \
  --label team=backend \
  -p 3000:3000 \
  node:18

# Query by labels
docker ps --filter "label=env=production"
docker ps --filter "label=team=backend"
```

**Production use:**

- Cost allocation (`label=cost-center=platform`)
- Deployment tracking (`label=version=2.1.3`)
- Automation triggers (`label=restart-policy=critical`)
    

### 5. Basic Configuration Flags

bash

```bash
docker create \
  --name myapp \
  --hostname app-01 \           # UTS namespace — container's own hostname
  --env NODE_ENV=production \    # Environment variables
  --env-file ./secrets.env \     # Load env from file
  --workdir /app \               # Working directory inside container
  --user 1000:1000 \             # Run as non-root (UID:GID)
  --read-only \                  # Make root filesystem read-only
  --restart unless-stopped \     # Auto-restart policy
  --memory 512m \                # Memory limit (cgroups)
  --cpus 1.0 \                   # CPU limit (cgroups)
  --cap-drop ALL \               # Drop all Linux capabilities
  --cap-add NET_BIND_SERVICE \   # Add back specific capability
  -v app-data:/data \            # Named volume
  -p 8080:80 \                   # Port mapping
  nginx:alpine
```

read : ![[Studying/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[1] What Are Linux Capabilities?]]

### 6. The OCI Runtime Spec

When Docker creates a container, it generates a **`config.json`** that conforms to the OCI runtime specification:

JSON

```json
{
  "ociVersion": "1.0.2",
  "process": {
    "terminal": false,
    "user": { "uid": 1000, "gid": 1000 },
    "args": ["nginx", "-g", "daemon off;"],
    "env": ["PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"]
  },
  "root": {
    "path": "/var/lib/docker/overlay2/abc123/merged"
  },
  "mounts": [...],
  "linux": {
    "namespaces": [
      { "type": "pid" },
      { "type": "network" },
      { "type": "ipc" },
      { "type": "uts" },
      { "type": "mount" }
    ],
    "cgroupsPath": "/docker/myapp",
    "resources": {
      "memory": { "limit": 536870912 },
      "cpu": { "quota": 100000, "period": 100000 }
    }
  }
}
```

This file is what **`runc`** (or `containerd`) reads to actually start the container.

### 7. Production Relevance

Table

| Pattern                          | Why It Matters                                                                     |
| :------------------------------- | :--------------------------------------------------------------------------------- |
| `docker create` + `docker start` | Pre-warm containers before a deployment window; coordinate multi-container startup |
| Explicit naming                  | Required for stable service discovery and monitoring                               |
| Labels                           | Enable automation, cost tracking, and filtering at scale                           |
| `--read-only`                    | Security hardening — prevents attackers from modifying application code            |
| `--user`                         | Principle of least privilege — never run as root in production                     |
| Resource limits                  | Prevents noisy neighbor problems on shared hosts                                   |

### 8. Analogy: Ordering a Custom PC

> **`docker create` = Ordering a custom-built PC**
> 
> - You specify the CPU, RAM, storage, case, and OS
> - The shop assembles it but doesn't plug it in
> - It's ready to go when you say "start"
>     
> 
> **`docker run` = Ordering from a pre-built config + immediate power-on**
> 
> - Same customization, but it boots immediately
>     
> 
> The **image** = The PC parts catalog The **container** = The assembled PC The **start command** = Pressing the power button

### 9. Troubleshooting Scenario

**Problem:** You ran **`docker create nginx`** but **`docker ps` **shows nothing.

**Diagnosis:**

bash

```bash
docker ps -a | grep nginx
# → Shows the created container in "Created" state

docker start <container_id>
# → Now it appears in `docker ps`
```

**Lesson:** **`docker create`** does not start the container. Use **`docker ps -a`** to see all containers including stopped/created ones.

### 10. Interview Questions

**Junior:** What's the difference between `docker create` and `docker run`?

> `docker create` sets up a container without starting it. `docker run` is `create` + `start` — it prepares and immediately runs the container.

**Mid-Level:** Can you change a container's port mapping after creation?

> **No** — port mappings are set at creation time and are **immutable**. You must create a new container to change ports. This is why Docker Compose and Kubernetes exist — to manage declarative specs.

**Senior:** What happens under the hood when you run **`docker create`**?

> The Docker daemon:
> 	-  parses the spec, 
> 	- pulls the image if needed, 
> 	- sets up the OverlayFS filesystem, 
> 	- configures Linux namespaces and cgroups, 
> 	- generates an OCI runtime spec (`config.json`), 
> 	- registers the container in its state store, ![[Studying/Docker Study/ch5 Working with Containers/ch5 Q&A#[2] What Is the "State Store"?|ch5 Q&A]]
> 	- and returns the container ID — all without invoking the runtime to start the process.

**Senior+:** How would you pre-stage 100 containers on a host for a zero-downtime deployment?

> Use `docker create` for all 100 containers during a preparation phase. At deployment time, run `docker start` in rapid succession. This avoids image pull latency and filesystem setup time during the critical deployment window.



----
----

# **Lesson 4: Basic Configuration**

## Level 1 — 30 Seconds

> Docker containers are configured at creation time via flags for hostname, DNS, networking, environment variables, and restart behavior — most settings are immutable after creation.

---

## Level 2 — 5 Minutes

Every container is born with a specific runtime configuration: 
- its hostname inside the UTS namespace, 
- DNS servers it queries, 
- network mode (bridge, host, none, or custom), 
- environment variables, 
- and restart policy. 
These are set via `docker create` or `docker run` flags and baked into the container's metadata. The key production insight: **most of these cannot be changed after creation** — you must destroy and recreate the container. 
This immutability is why Docker Compose and Kubernetes use declarative YAML files instead of long CLI commands. 
Understanding basic configuration means understanding what Docker controls at the kernel level (namespaces, cgroups, network interfaces) versus what you pass into the container (env vars, secrets, runtime flags).

---

## Level 3 — 30 Minutes Deep Dive

### 1. Hostname (`--hostname`)

bash

```bash
docker run --hostname web-01 nginx:alpine
```

**What it does:** Sets the container's hostname in the **UTS namespace**.

bash

```bash
docker exec <id> hostname
# → web-01

docker exec <id> cat /etc/hostname
# → web-01
```

**Production use:**

- Log aggregation systems use hostname to identify the source container
    
- Microservices may use hostname for service discovery (though DNS is preferred)
    

**Limitation:** Hostname is set at creation. You cannot change it without recreating the container.

---

### 2. DNS Configuration (`--dns`, `--dns-search`, `--dns-opt`)

bash

```bash
docker run -d \
  --dns 8.8.8.8 \
  --dns 8.8.4.4 \
  --dns-search mycompany.internal \
  --dns-opt ndots:2 \
  nginx:alpine
```

**What it does:** Overrides the DNS settings Docker copies from the host's `/etc/resolv.conf`.

Table

|Flag|Purpose|
|:--|:--|
|`--dns`|Custom DNS servers|
|`--dns-search`|Search domains appended to unqualified names|
|`--dns-opt`|Options passed to the resolver (e.g., `ndots`, `timeout`)|

**Production use:**

- Point containers to internal DNS (e.g., CoreDNS, Consul) instead of public DNS
- Reduce DNS query latency in Kubernetes clusters
    

**Where it lives inside the container:**

bash

```bash
docker exec <id> cat /etc/resolv.conf
# → nameserver 8.8.8.8
# → nameserver 8.8.4.4
# → search mycompany.internal
# → options ndots:2
```

---

### 3. Networking Modes (`--network`)

bash

```bash
docker run -d --network bridge nginx:alpine      # Default
docker run -d --network host nginx:alpine        # Host network namespace
docker run -d --network none nginx:alpine        # No network
docker run -d --network my-custom-net nginx:alpine # User-defined bridge
```

Table

|Mode|Behavior|Use Case|
|:--|:--|:--|
|`bridge` (default)|Container gets its own veth interface, NAT through docker0|Standard isolation|
|`host`|Container shares host's network namespace — no isolation|Performance (zero NAT overhead)|
|`none`|Loopback only|Maximum security, air-gapped|
|`container:<name>`|Shares another container's network namespace|Sidecar pattern|
|Custom bridge|User-defined subnet, DNS resolution by container name|Multi-container apps|

**The bridge network deep dive:**

plain

```plain
┌─────────────────────────────────────────────────────┐
│              Host Machine                           │
│  ┌─────────────┐        ┌─────────────┐   docker0   │
│  │ Container A │        │ Container B │  172.17.0.1 │
│  │ 172.17.0.2  │        │ 172.17.0.3  │             │
│  │ veth0       │        │ veth1       │             │
│  └───┬─────────┘        └───┬─────────┘             │
│      └──────────────────────┘                       │
│              NAT to host eth0                       │
└─────────────────────────────────────────────────────┘
```

**Host networking tradeoff:**

bash

```bash
docker run -d --network host nginx:alpine
# → Container binds directly to host port 80
# → No port mapping (-p) needed
# → No NAT overhead = better performance
# → BUT: Container sees ALL host network interfaces
# → Security risk: Can sniff host traffic, bind to any port
```

---

### 4. Environment Variables (`--env`, `--env-file`)

bash

```bash
# Inline
docker run -d -e NODE_ENV=production -e DB_HOST=postgres myapp

# From file
cat > .env << 'EOF'
NODE_ENV=production
DB_HOST=postgres
DB_PASSWORD=secret123
EOF

docker run -d --env-file .env myapp
```

**What happens inside:**

bash

```bash
docker exec <id> env
# → NODE_ENV=production
# → DB_HOST=postgres
# → DB_PASSWORD=secret123
```

**Production warning:** Environment variables are visible to anyone who can `docker inspect` or `docker exec env`. They appear in process listings (`ps e`) and may be logged.

**Better for secrets:**

bash

```bash
# Use Docker secrets (Swarm) or mount files
docker run -d \
  -e DB_HOST=postgres \
  --mount type=bind,source=/run/secrets/db_password,target=/run/secrets/db_password,readonly \
  myapp
```

---

### 5. Restart Policies (`--restart`)

bash

```bash
docker run -d --restart unless-stopped nginx:alpine
```

Table

|Policy|Behavior|
|:--|:--|
|`no`|Never restart (default)|
|`on-failure`|Restart if exit code ≠ 0, up to max-retries|
|`always`|Always restart, regardless of exit code|
|`unless-stopped`|Always restart, EXCEPT if manually stopped|

**Production behavior:**

bash

```bash
# Scenario: Host reboots
docker run -d --restart always myapp
# → Container starts automatically on boot

# Scenario: You manually stop it for maintenance
docker stop myapp
# --restart always → starts again on daemon restart (annoying!)
# --restart unless-stopped → stays stopped (better for maintenance)
```

**Important:** Restart policies are handled by the Docker daemon, not systemd. If the daemon crashes, restart policies are lost. For production, use systemd or Kubernetes for stronger guarantees.

---

### 6. The Immutability Problem

Most configuration is **locked at creation:**

Table

|Setting|Mutable After Creation?|
|:--|:--|
|Hostname|❌ No|
|DNS|❌ No|
|Network mode|❌ No|
|Port mappings|❌ No|
|Volume mounts|❌ No|
|Environment variables|❌ No|
|Restart policy|✅ Yes (`docker update --restart`)|
|Resource limits (CPU/memory)|✅ Yes (`docker update`)|
|Labels|✅ Yes (`docker update --label`)|

**Why this matters:**

bash

```bash
# You CANNOT do this:
docker run -d --name myapp -p 8080:80 nginx
# Later realize you need port 9090 too
docker update --publish 9090:80 myapp
# → Error: cannot update port bindings
```

**Solution:** Use Docker Compose or Kubernetes for declarative, version-controlled configuration that you destroy and recreate.

---

### 7. Production Configuration Checklist

bash

```bash
docker run -d \
  --name api-server \
  --hostname api-01 \
  --network backend \
  --dns 10.0.0.2 \
  --dns-search internal.corp \
  -e NODE_ENV=production \
  -e LOG_LEVEL=warn \
  --env-file /etc/docker/api.env \
  --restart unless-stopped \
  --read-only \
  --user 1000:1000 \
  --cap-drop ALL \
  --cap-add NET_BIND_SERVICE \
  --memory 512m \
  --cpus 1.0 \
  --pids-limit 100 \
  --log-driver json-file \
  --log-opt max-size=10m \
  --log-opt max-file=3 \
  -v app-data:/data \
  -v /etc/localtime:/etc/localtime:ro \
  -p 8080:80 \
  myapp:v2.1.3
```

Table

|Flag|Why|
|:--|:--|
|`--network backend`|Isolated network, DNS by container name|
|`--dns 10.0.0.2`|Internal DNS, not public|
|`--env-file`|Separate secrets from version control|
|`--restart unless-stopped`|Self-healing but maintenance-friendly|
|`--pids-limit 100`|Fork bomb protection|
|`--log-opt max-size`|Prevent disk exhaustion from logs|
|`-v /etc/localtime:ro`|Sync container timezone with host|

---

### 8. Interview Questions

**Junior:** Can you change a container's port mapping after creation?

> No. Port mappings are set at creation time and are immutable. You must create a new container.

**Mid-Level:** What's the difference between `--network host` and `--network bridge`?

> `bridge` gives the container its own network namespace with a virtual interface and NAT. `host` removes network isolation — the container shares the host's network stack directly. Host mode has better performance but zero network isolation.

**Mid-Level:** When would you use `unless-stopped` vs `always`?

> `unless-stopped` is better for production because it respects manual stops (e.g., maintenance). `always` will restart even after `docker stop`, which is annoying during troubleshooting.

**Senior:** A container needs to resolve internal service names like `db.internal`. How do you configure this?

> Use `--dns-search internal` so unqualified names append the search domain, and `--dns` pointing to the internal DNS server. Alternatively, use a custom bridge network where Docker's embedded DNS resolves container names directly.

**Senior+:** Your container logs are filling the disk. How do you prevent this without recreating the container?

> You can't change the log driver options after creation. For existing containers, configure the Docker daemon's default log options in `/etc/docker/daemon.json` (affects new containers only), or use `docker update` if the driver supports it. For immediate relief, rotate logs manually or switch to a centralized log driver like `fluentd`.

---
---

