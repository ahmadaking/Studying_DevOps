
# Chapter 5 — Lesson List Overview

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

## كيف سنذاكر هذا الفصل؟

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


# **Lesson 5: Storage Volumes**

## Level 1 — 30 Seconds

> Docker provides three storage types: 
> 	- **bind mounts** (host directory into container), 
> 	- **named volumes** (Docker-managed persistent storage), 
> 	- and **tmpfs** (RAM-only ephemeral storage). 
> Containers are stateless by default — data inside them is lost when they stop unless you use volumes.

---

## Level 2 — 5 Minutes

By default, everything written inside a container goes to its writable layer — which is **deleted when the container is removed**. Docker offers three ways to persist or manage data outside this layer: 
- **bind mounts** link a host directory directly into the container (fast for development, but host-dependent); 
- **named volumes** are Docker-managed directories in `/var/lib/docker/volumes/` that survive container recreation and *can be shared between containers*; 
- and **tmpfs mounts** (RAM-only ephemeral storage) store data in host RAM (fast, lost on stop, perfect for sensitive temp files).
The production rule is: **treat containers as cattle, not pets ==تعامل مع الحاويات كما لو كانت ماشية، وليس كحيوانات أليفة.==** — state goes in volumes, applications go in images.

---

## Level 3 — 30 Minutes Deep Dive

### 1. The Problem: Container Ephemerality

plain

```plain
┌─────────────────────────────────────────┐
│  Container starts                         │
│       │                                   │
│       ▼                                   │
│  App writes to /var/lib/postgresql/data   │
│       │                                   │
│       ▼                                   │
│  Container stops                          │
│       │                                   │
│       ▼                                   │
│  docker rm mycontainer                    │
│       │                                   │
│       ▼                                   │
│  💥 Data gone forever                     │
└─────────────────────────────────────────┘
```

**Without volumes:** Every container restart = fresh filesystem = lost data.

---

### 2. The Three Storage Types

Table

| Type             | Command                         | Persistence                              | Use Case                    |
| :--------------- | :------------------------------ | :--------------------------------------- | :-------------------------- |
| **Bind Mount**   | `-v /host/path:/container/path` | Host filesystem                          | Development, config files   |
| **Named Volume** | `-v myvolume:/container/path`   | Docker-managed, survives container death | Databases, persistent data  |
| **tmpfs**        | `--tmpfs /container/path`       | RAM only, lost on stop                   | Temp files, caches, secrets |

---

### 3. Bind Mounts

bash

```bash
# Mount host directory into container
docker run -d \
  -v /home/ahmad/myapp:/app \
  nginx:alpine
```

**What happens:**

- `/home/ahmad/myapp` on host ↔ `/app` in container
- Changes on host are immediately visible in container
- Changes in container are immediately visible on host
- File ownership and permissions are preserved
    

**Pros:**

- Easy development — edit code on host, see changes instantly
- No Docker volume management needed
- Direct access to files
    

**Cons:**

- Host path must exist
- File permissions can mismatch (host UID vs. container UID)
- Not portable — path is host-specific
- Security risk: container can read/write any host path
    

**Production warning:**

bash

```bash
# DANGEROUS — container can access entire host filesystem
```bash
docker run \
  -v /:/host-root \        # Bind mount host's root filesystem to /host-root in container
  ubuntu \                  # Use Ubuntu image
  ls /host-root/etc/shadow  # List the host's shadow password file
```

#### What It Does

Table

|Part|Meaning|
|:--|:--|
|`-v /:/host-root`|Mount the **host's entire root filesystem** (`/`) at `/host-root` inside the container|
|`ubuntu`|The container image|
|`ls /host-root/etc/shadow`|Read the host's password hashes|

**Result:** The container — which should be isolated — can now read **any file on the host**, including sensitive system files.

#### Why It's Dangerous

plain

```plain
┌─────────────────────────────────────────┐
│  Container (should be isolated)         │
│                                         │
│  /host-root/etc/shadow  ← Host's       │
│  /host-root/root/.ssh   ← actual       │
│  /host-root/home/*      ← files!       │
│                                         │
│  The container sees EVERYTHING          │
└─────────────────────────────────────────┘
```

**An attacker with this could:**

- Read `/etc/shadow` (password hashes)
    
- Steal SSH keys from `/root/.ssh/`
    
- Modify host system files
    
- Install persistence mechanisms on the host

#### The Principle Demonstrated

> **Bind mounts are not sandboxed.** Whatever path you mount, the container gets full access (read-write by default).

bash

```bash
# Even worse — read-write access to entire host
docker run -v /:/host-root ubuntu rm /host-root/etc/passwd

# Or backdoor the host
docker run -v /:/host-root ubuntu sh -c "echo 'backdoor' >> /host-root/etc/crontab"
```

---

#### How to Protect Against This

Table

|Measure|How|
|:--|:--|
|**Never mount `/` or `/etc` or `/root`**|Use specific paths only|
|**Use read-only mounts when possible**|`-v /host/path:/container/path:ro`|
|**Run containers as non-root**|`--user 1000:1000`|
|**Use named volumes instead of bind mounts**|`-v mydata:/data`|
|**Enable Docker user namespace remapping**|Maps container root to unprivileged host user|
|**Audit bind mounts**|Review all `-v` flags in your environment|

---

#### Safe vs. Dangerous Bind Mounts

Table

|Safe|Dangerous|
|:--|:--|
|`-v $(pwd)/src:/app/src:ro`|`-v /:/host-root`|
|`-v /home/user/data:/data`|`-v /etc:/etc`|
|`-v /tmp/logs:/var/log:ro`|`-v /root:/root`|


---

### 4. Named Volumes

bash

```bash
# Create explicitly
docker volume create pg-data

# Use in container
docker run -d \
  -v pg-data:/var/lib/postgresql/data \
  postgres:15-alpine
```

**What happens:**

- Docker creates `/var/lib/docker/volumes/pg-data/_data/` on host
- Mounts it into container at `/var/lib/postgresql/data`
- Data persists even if container is removed
- Can be attached to new containers

**Inspect the volume:**

bash

```bash
docker volume inspect pg-data
```

JSON

```json
{
  "CreatedAt": "2026-06-25T10:00:00Z",
  "Driver": "local",
  "Labels": null,
  "Mountpoint": "/var/lib/docker/volumes/pg-data/_data",
  "Name": "pg-data",
  "Options": null,
  "Scope": "local"
}
```

**Pros:**

- Docker-managed — no host path dependencies
- Portable across systems
- Can be shared between containers
- Backup and restore via `docker volume` commands
    

**Cons:**

- Less transparent ==أقل شفافية== — files hidden in Docker's directory
- Slightly more complex than bind mounts
    

---

### 5. tmpfs Mounts

bash

```bash
docker run -d \
  --tmpfs /tmp:rw,noexec,nosuid,size=100m \
  nginx:alpine
```

**What happens:**

- `/tmp` inside container is backed by host RAM
- Extremely fast reads/writes
- Data is lost when container stops
- No disk I/O

**Use cases:**

- Session caches
- Temporary build artifacts
- Sensitive data (never touches disk)
- PID files, lock files

**Pros:**

- Fastest possible I/O
- Secure — no disk trace
- No cleanup needed

**Cons:**

- Limited by available RAM
- Data lost on container stop
- Not for persistent data

---

### 6. The Analogy: Moving Boxes

Table

| Storage Type                 | Analogy ==التشبيه==                                                           |
| :--------------------------- | :---------------------------------------------------------------------------- |
| **Container writable layer** | Writing on the apartment walls — landlord repaints when you leave             |
| **Bind mount**               | Bringing your own furniture from home — it's yours, but tied to your house    |
| **Named volume**             | A storage unit you rent — managed by the building, survives apartment changes |
| **tmpfs**                    | A whiteboard in your apartment — fast, easy, erased when you leave            |

---

### 7. Production Patterns

```bash
root@ahmadubuntu:/home/ahmad# docker volume --help
Usage:  docker volume COMMAND

Manage volumes

Commands:
  create      Create a volume
  inspect     Display detailed information on one or more volumes
  ls          List volumes
  prune       Remove unused local volumes
  rm          Remove one or more volumes

Run 'docker volume COMMAND --help' for more information on a command.
```

#### Pattern 1: Database with Persistent Volume


```bash
docker volume create postgres-data

docker run -d \
  --name db \
  --network my-app-network \
  -v postgres-data:/var/lib/postgresql/data \
  --env POSTGRES_USER=app \
  --env POSTGRES_PASSWORD=secret123 \
  --env POSTGRES_DB=mydb \
  postgres:15-alpine
```

**What survives container recreation:**

bash

```bash
docker rm -f db

docker run -d \
  --name db-new \
  --network my-app-network \
  -v postgres-data:/var/lib/postgresql/data \
  postgres:15-alpine

# Data is still there!
```

---

#### Pattern 2: Read-Only Root with Writable Volumes

bash

```bash
docker run -d \
  --name secure-db \
  --read-only \
  -v postgres-data:/var/lib/postgresql/data \
  --tmpfs /var/run/postgresql:rw,noexec,nosuid,size=10m \
  --tmpfs /tmp:rw,noexec,nosuid,size=50m \
  postgres:15-alpine
```

Table

|Path|Storage|Why|
|:--|:--|:--|
|`/` (root)|Read-only image|Immutable, secure|
|`/var/lib/postgresql/data`|Named volume|Persistent database files|
|`/var/run/postgresql`|tmpfs|PID file, socket|
|`/tmp`|tmpfs|Temporary operations|

---

#### Pattern 3: Development with Bind Mount

bash

```bash
docker run -d \
  --name dev-api \
  -v $(pwd)/src:/app/src \
  -v $(pwd)/config:/app/config \
  -p 3000:3000 \
  node:18-alpine \
  npm run dev
```

**Code changes on host → instant reload in container.**

---

### 8. Volume Commands Reference

bash

```bash
# List volumes
docker volume ls

# Inspect a volume
docker volume inspect myvolume

# Create a volume
docker volume create myvolume

# Remove unused volumes
docker volume prune

# Remove specific volume
docker volume rm myvolume

# Backup a volume
docker run --rm -v myvolume:/data -v $(pwd):/backup alpine tar cvf /backup/backup.tar /data

# Restore a volume
docker run --rm -v myvolume:/data -v $(pwd):/backup alpine tar xvf /backup/backup.tar -C /
```

---

### 9. Interview Questions

**Junior:** What's the difference between a bind mount and a named volume?

> A bind mount maps a specific host directory into a container. 
> A named volume is managed by Docker in its own storage area, is more portable, and survives container recreation.

**Mid-Level:** When would you use `tmpfs` over a named volume?

> `tmpfs` is for ephemeral data that must not touch disk — session caches, temporary files, or sensitive data like decryption keys. Named volumes are for persistent data like databases.

**Mid-Level:** How do you back up a Docker volume?

> Run a temporary container that mounts both the volume and a host directory, then use `tar` to archive the volume contents to the host.

**Senior:** A container with a named volume is running out of disk space. How do you diagnose and fix?

> Check `docker system df -v` to see volume usage. 
> Inspect the volume's mountpoint. 
> If the application is logging inside the volume, redirect logs to stdout or a separate logging system. 
> If data is growing, implement retention policies or scale storage.

---
---
---


# **Lesson 6: Resource Quotas**

---

## Level 1 — 30 Seconds

> Resource quotas limit what a container can consume — CPU, memory, disk I/O, and PIDs — using Linux cgroups. Without limits, a single container can exhaust the host.

---

## Level 2 — 5 Minutes

Docker uses Linux **cgroups** (control groups) to enforce resource limits. The most common are
- `--memory` (RAM limit, triggers OOM kill if exceeded) 
- and `--cpus` (CPU quota, throttles instead of killing). 
- You can also limit PIDs (`--pids-limit` to prevent fork bombs), 
- block I/O, 
- and swap. 
These map directly to Kubernetes `requests` and `limits`. The key production insight: **always set limits** — without them, one misbehaving container can destabilize the entire host.

---

## Level 3 — 30 Minutes Deep Dive

### 1. Why Resource Limits Matter

plain

```plain
┌─────────────────────────────────────────┐
│  Host with 8GB RAM, 4 CPU cores         │
│                                         │
│  ┌─────────┐  ┌─────────┐  ┌────────┐   │
│  │ App A   │  │ App B   │  │ App C  │   │
│  │ No limit│  │ No limit│  │ No limit│  │
│  │         │  │         │  │        │   │
│  │ Memory  │  │ Memory  │  │ Memory │   │
│  │ leak!   │  │ leak!   │  │ leak!  │   │
│  │         │  │         │  │        │   │
│  │ 7GB     │  │ 0.5GB   │  │ 0.5GB  │   │
│  └─────────┘  └─────────┘  └────────┘   │
│                                         │
│  App A consumes almost all RAM          │
│  Host starts swapping (slow)            │
│  OOM killer randomly kills processes    │
│  Entire system unstable                 │
└─────────────────────────────────────────┘
```

**With limits:**

plain

```plain
┌─────────────────────────────────────────┐
│  Host with 8GB RAM, 4 CPU cores         │
│                                         │
│  ┌─────────┐  ┌─────────┐  ┌────────┐ │
│  │ App A   │  │ App B   │  │ App C  │ │
│  │ --memory│  │ --memory│  │ --memory│ │
│  │ 2g      │  │ 2g      │  │ 2g     │ │
│  │         │  │         │  │        │ │
│  │ OOM!    │  │ Stable  │  │ Stable │ │
│  │ Killed  │  │         │  │        │ │
│  └─────────┘  └─────────┘  └────────┘ │
│                                         │
│  App A hits 2GB limit → OOM killed      │
│  Apps B and C unaffected                │
│  Host remains stable                    │
└─────────────────────────────────────────┘
```

---

### 2. CPU Limits

#### `--cpus` (Simple)

bash

```bash
docker run -d --cpus 1.5 nginx:alpine
```

Table

|Value|Meaning|
|:--|:--|
|`0.5`|Half a CPU core (50%)|
|`1.0`|One full CPU core (100%)|
|`2.0`|Two CPU cores|
|`1.5`|One and a half cores|

**What happens when exceeded:** Container is **throttled** — it runs slower, not killed.

#### `--cpu-shares` (Relative Weight)

bash

```bash
docker run -d --cpu-shares 512 nginx:alpine
docker run -d --cpu-shares 1024 nginx:alpine
```

Table

|Value|Meaning|
|:--|:--|
|`1024`|Default weight|
|`512`|Half the priority of default|
|`2048`|Double the priority|

**Only matters when CPU is contended.** If the host has spare CPU, both containers use what they need. If CPU is saturated, weights determine allocation.

#### `--cpu-period` and `--cpu-quota` (Advanced)

bash

```bash
docker run -d --cpu-period 100000 --cpu-quota 50000 nginx:alpine
# → 50ms of CPU time per 100ms period = 0.5 CPU
```

Table

|Flag|Meaning|
|:--|:--|
|`--cpu-period`|Time window in microseconds (default 100,000 = 100ms)|
|`--cpu-quota`|CPU time allowed per period|

**`--cpus` is just a shorthand for these.**

---

### 3. Memory Limits

#### `--memory` (Hard Limit)

bash

```bash
docker run -d --memory 512m nginx:alpine
```

Table

|Value|Meaning|
|:--|:--|
|`256m`|256 megabytes|
|`512m`|512 megabytes|
|`1g`|1 gigabyte|
|`2g`|2 gigabytes|

**What happens when exceeded:** Container is **OOM killed** — the Linux kernel terminates the process.

#### `--memory-swap` (Swap Limit)

bash

```bash
docker run -d --memory 512m --memory-swap 1g nginx:alpine
```

Table

|Setting|Behavior|
|:--|:--|
|`--memory 512m --memory-swap 1g`|512MB RAM + 512MB swap = 1GB total|
|`--memory 512m --memory-swap 512m`|No swap allowed|
|`--memory 512m --memory-swap -1`|Unlimited swap|

**Production tip:** Set `--memory-swap` equal to `--memory` to disable swap. Swap is slow and unpredictable.

---

### 4. PID Limits

bash

```bash
docker run -d --pids-limit 100 nginx:alpine
```

**Prevents fork bombs:**

bash

```bash
# Without limit:
:(){ :|:& };:
# → Spawns unlimited processes, crashes host

# With --pids-limit 100:
# → Fails at 100 processes, container contained
```

---

### 5. Block I/O Limits

bash

```bash
docker run -d \
  --device-read-bps /dev/sda:10mb \
  --device-write-bps /dev/sda:10mb \
  nginx:alpine
```

**Prevents one container from saturating disk I/O.**

---

### 6. Inspecting Resource Usage

bash

```bash
# Real-time stats
docker stats

# Container-specific
docker stats secure-nginx

# Inspect limits
docker inspect secure-nginx --format='{{json .HostConfig}}' | jq '.Memory, .CpuQuota, .CpuPeriod, .PidsLimit'
```

---

### 7. Production Patterns

#### Pattern 1: Web Application

bash

```bash
docker run -d \
  --name web \
  --memory 512m \
  --memory-swap 512m \
  --cpus 0.5 \
  --pids-limit 100 \
  --restart unless-stopped \
  -p 8080:80 \
  nginx:alpine
```

#### Pattern 2: Database

bash

```bash
docker run -d \
  --name db \
  --memory 2g \
  --memory-swap 2g \
  --cpus 1.0 \
  --pids-limit 200 \
  --oom-kill-disable \          # Don't OOM kill database (risky)
  --restart unless-stopped \
  -v postgres-data:/var/lib/postgresql/data \
  postgres:15-alpine
```

**Warning:** `--oom-kill-disable` prevents OOM kill but can cause the host to swap heavily. Use with monitoring.

#### Pattern 3: Batch Job

bash

```bash
docker run -d \
  --name batch \
  --memory 1g \
  --cpus 2.0 \
  --pids-limit 50 \
  --rm \                        # Auto-remove when done
  my-batch-image
```

---

### 8. The Kubernetes Mapping

Table

|Docker Flag|Kubernetes Equivalent|
|:--|:--|
|`--memory`|`resources.limits.memory`|
|`--cpus`|`resources.limits.cpu`|
|`--memory` (without limit)|`resources.requests.memory`|
|`--cpus` (without limit)|`resources.requests.cpu`|

yaml

```yaml
# Kubernetes
resources:
  requests:
    memory: "256Mi"
    cpu: "250m"
  limits:
    memory: "512Mi"
    cpu: "500m"
```

**Requests** = guaranteed minimum (scheduling). **Limits** = maximum allowed (enforcement).

---

### 9. Interview Questions

**Junior:** What happens when a container exceeds its memory limit?

> The Linux OOM killer terminates the container process. Docker may restart it depending on the restart policy.

**Mid-Level:** What's the difference between `--cpus` and `--cpu-shares`?

> `--cpus` is an absolute hard limit (throttling). `--cpu-shares` is a relative weight only effective when CPU is contended.

**Mid-Level:** Why disable swap for containers?

> Swap is disk-based and extremely slow. A container swapping appears to hang while the host thrashes. Better to OOM kill and restart quickly.

**Senior:** A container has `--memory 1g` but `docker stats` shows it using 1.2g. How?

> The container might be using cached pages, shared memory, or kernel memory not counted against the cgroup limit. Or the limit isn't being enforced (check cgroup driver).

**Senior+:** How would you prevent a container from causing a fork bomb?

> Use `--pids-limit` to cap the number of processes. Also use `--ulimit nproc` for additional protection at the user level.


### [Q1] **`--cpus` vs. `--cpu-shares` Deep Dive**


---

#### The Core Difference

Table

| |`--cpus`|`--cpu-shares`|
|:--|:--|:--|
|**Type**|Absolute limit|Relative weight|
|**Behavior when exceeded**|**Throttled** (capped, cannot go higher)|**Re-prioritized** (can still use 100% if no one else wants it)|
|**When it matters**|Always|Only when CPU is 100% saturated|
|**Analogy**|Speed limit on a highway|Priority lane at a toll booth|

---

#### `--cpus` — Absolute Hard Limit

bash

```bash
docker run -d --cpus 0.5 myapp
```

**What happens:**

- Container gets **exactly 50% of one CPU core**, maximum
    
- Even if the host has 32 idle cores, this container **cannot** use more than 0.5 CPU
    
- The kernel **actively throttles** it
    

plain

```plain
Host CPU: 4 cores (400% total capacity)
          │
          ▼
┌─────────────────────────────────────────┐
│  Container A: --cpus 0.5               │
│  ┌─────────┐                            │
│  │   50%   │ ← Hard cap, never exceeds  │
│  │  (0.5)  │                            │
│  └─────────┘                            │
│                                         │
│  Container B: --cpus 2.0                │
│  ┌─────────────────┐                    │
│  │      200%       │ ← Hard cap         │
│  │      (2.0)      │                    │
│  └─────────────────┘                    │
│                                         │
│  Unused capacity: 150%                  │
│  (A cannot use it — throttled)          │
└─────────────────────────────────────────┘
```

**Use case:** Guaranteed resource isolation, predictable billing, noisy neighbor prevention.

---

#### `--cpu-shares` — Relative Weight

bash

```bash
docker run -d --cpu-shares 512 myapp
docker run -d --cpu-shares 1024 myapp2
```

**What happens:**

- Both containers can use **100% CPU** if the host is idle
    
- Only when CPU is **saturated** (all cores busy) do shares matter
    
- The scheduler divides CPU proportionally
    

plain

```plain
Scenario 1: Host CPU idle
┌─────────────────────────────────────────┐
│  Container A: --cpu-shares 512          │
│  ┌─────────────────┐                    │
│  │      100%       │ ← Uses what it needs│
│  └─────────────────┘                    │
│                                         │
│  Container B: --cpu-shares 1024         │
│  ┌─────────────────┐                    │
│  │      100%       │ ← Uses what it needs│
│  └─────────────────┘                    │
│                                         │
│  No contention — shares irrelevant      │
└─────────────────────────────────────────┘

Scenario 2: Host CPU saturated (both want 100%)
┌─────────────────────────────────────────┐
│  Total shares: 512 + 1024 = 1536        │
│                                         │
│  Container A: 512/1536 = 33% of CPU     │
│  ┌─────────┐                            │
│  │   33%   │                            │
│  └─────────┘                            │
│                                         │
│  Container B: 1024/1536 = 67% of CPU    │
│  ┌─────────────────┐                    │
│  │       67%       │                    │
│  └─────────────────┘                    │
│                                         │
│  Shares determine allocation under load │
└─────────────────────────────────────────┘
```

**Use case:** Flexible sharing, burst capacity, development environments.

---

#### Visual Comparison

plain

```plain
┌─────────────────────────────────────────────────────────────┐
│  TIME ──────────────────────────────────────────────►        │
│                                                             │
│  --cpus 0.5                                                 │
│  ████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │
│  ↑ Always capped at 50%, even when host is idle            │
│                                                             │
│  --cpu-shares 512 (with another container at 1024)         │
│  ████████████████████████████████░░░░░░░░░░░░░░░░░░░░░░░░  │
│  ↑ Uses 100% when idle, drops to ~33% when host saturated │
│                                                             │
│  Host CPU usage:                                            │
│  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │
│  ↑ Idle                                                     │
│  ████████████████████████████████████████████████████████  │
│  ↑ Saturated                                                │
└─────────────────────────────────────────────────────────────┘
```

---

#### Real-World Example

#### Scenario: Two containers on a 4-core host

bash

```bash
# Container A: Batch processing (needs burst, but low priority)
docker run -d --name batch --cpu-shares 256 batch-job

# Container B: Web server (needs consistent response time)
docker run -d --name web --cpus 1.5 web-server

# Container C: Background worker (medium priority)
docker run -d --name worker --cpu-shares 512 worker-job
```

Table

|Situation|Behavior|
|:--|:--|
|Web traffic spike|`web` gets guaranteed 1.5 CPUs, never throttled|
|Batch + worker both busy|`batch` gets 1/3 of remaining CPU, `worker` gets 2/3|
|Web idle, batch running|`batch` can burst to use all available CPU|
|All three saturated|`web` = 1.5 (hard limit), `worker` = ~1.67, `batch` = ~0.83|

---

#### When to Use Which

Table

|Use `--cpus` (hard limit)|Use `--cpu-shares` (relative)|
|:--|:--|
|Production services with SLAs|Development environments|
|Multi-tenant hosts (prevent noisy neighbors)|CI/CD runners|
|Billing based on CPU usage|Batch jobs that can wait|
|Databases (predictable performance)|Background processing|
|When you need **guaranteed** capacity|When you want **flexible** capacity|

---

#### The Kubernetes Parallel

Table

|Docker|Kubernetes|
|:--|:--|
|`--cpus 1.5`|`resources.limits.cpu: "1500m"`|
|`--cpu-shares 512`|`resources.requests.cpu: "500m"`|

**K8s `requests`** = "I need at least this much" (scheduling, relative weight). **K8s `limits`** = "I cannot exceed this much" (hard cap, throttling).

yaml

```yaml
resources:
  requests:
    cpu: "500m"      # Like --cpu-shares (guaranteed minimum, relative weight)
  limits:
    cpu: "1500m"     # Like --cpus (hard maximum)
```

---

#### Bottom Line

> **`--cpus` is a speed limit — you can never exceed it. `--cpu-shares` is a priority ticket — you get more when traffic is heavy, but you can speed when the road is empty.**


---
---

### [Q2] Does `docker run -d --cpus 0.5 myapp` means if 4 cpu there so myapp will use only 2?

No. `--cpus 0.5` means **0.5 CPU cores total**, not 0.5 of available cores.

---

#### The Math

Table

|Host CPUs|`--cpus 0.5` Means|Max Usage|
|:--|:--|:--|
|1 CPU|0.5 of 1 core|50%|
|4 CPUs|0.5 of 1 core|12.5% of total|
|8 CPUs|0.5 of 1 core|6.25% of total|
|32 CPUs|0.5 of 1 core|~1.5% of total|

**It's an absolute value, not a percentage.**

---

#### Visual

plain

```plain
Host: 4 CPU cores (400% total capacity)
       │
       ▼
┌─────────────────────────────────────────┐
│  Container: --cpus 0.5                  │
│  ┌─────────┐                            │
│  │   50%   │ ← Hard cap: half of 1 core │
│  │  (0.5)  │                            │
│  └─────────┘                            │
│                                         │
│  Remaining 350%: unused or other apps  │
│                                         │
│  Container CANNOT use 2 cores (200%)    │
│  Even if host is completely idle        │
└─────────────────────────────────────────┘
```

---

#### If You Want Proportional

Table

|What You Want|Docker Flag|
|:--|:--|
|Half of 1 core|`--cpus 0.5`|
|2 full cores|`--cpus 2.0`|
|All 4 cores|`--cpus 4.0`|
|Half of total cores (on 4-core host)|`--cpus 2.0`|

---

#### The Confusion

You might be thinking of `--cpu-quota` with `--cpu-period`:

bash

```bash
--cpu-period 100000 --cpu-quota 50000
# → 50ms per 100ms = 0.5 CPU (same as --cpus 0.5)
```

Still absolute. Still 0.5 of one core.

---

#### Bottom Line

> **`--cpus 0.5` = exactly 50% of one CPU core, regardless of how many cores the host has. It's not "half of available" or "half of total." It's a fixed number.**

---



# **Lesson 7: Starting a Container**

## Level 1 — 30 Seconds

> `docker start` launches a previously created container. `docker run` does both `create` + `start`. Foreground (`-a`) attaches your terminal; background (`-d`) detaches it.

---

## Level 2 — 5 Minutes

After `docker create` prepares the container (filesystem, namespaces, cgroups, config), `docker start` actually invokes the runtime (`runc`) to execute the process. 
You can start in :
- **foreground** (`docker start -a`, attaches stdout/stderr to your terminal, blocks until exit) 
- or **background** (default, returns immediately).
`docker run` is just shorthand for `create` + `start`. 
The key production insight: orchestrators like Kubernetes separate these phases — the Pod spec is the "create" equivalent, and the kubelet "starts" it on a node.

---

## Level 3 — 30 Minutes Deep Dive

### 1. The Two Commands

Table

|Command|What It Does|Use Case|
|:--|:--|:--|
|`docker create IMAGE`|Prepares container, does NOT start|Pre-staging, inspecting config|
|`docker start CONTAINER`|Starts an existing stopped/created container|Restart after stop, waking up paused containers|
|`docker run IMAGE`|`create` + `start` in one|Standard development workflow|

bash

```bash
# Create only
docker create --name mynginx nginx:alpine
# → Returns container ID, status "Created"

# Start it
docker start mynginx
# → Status changes to "Up"

# Or do both at once
docker run -d --name mynginx nginx:alpine
```

---

### 2. Foreground vs. Background

#### Foreground (`docker start -a` or `docker run` without `-d`)

bash

```bash
docker run nginx:alpine
# → Terminal shows nginx logs
# → Blocks until you press Ctrl+C
# → Container stops when you interrupt
```

**What happens:**

- Docker attaches your terminal's stdin/stdout/stderr to the container
- You see the application output in real-time
- Signals (Ctrl+C = SIGINT) are forwarded to the container's PID 1
- When the process exits, the container stops
    

#### Background (`docker run -d` or `docker start` without `-a`)

bash

```bash
docker run -d nginx:alpine
# → Returns container ID immediately
# → Container runs in background
# → You get your shell back
```

**What happens:**

- Container's stdout/stderr are captured to Docker's logging system
- You can check logs later with `docker logs`
- Container survives your terminal session
    

---

### 3. Attaching to a Running Container

bash

```bash
# Start a container in background
docker run -d --name myapp nginx:alpine

# Attach your terminal to it (foreground)
docker attach myapp
# → You see nginx output
# → Ctrl+C stops the container!

# Detach without stopping: Ctrl+P, Ctrl+Q (not Ctrl+C!)
```

```bash
root@ahmadubuntu:/home/ahmad# docker ps
CONTAINER ID   IMAGE                COMMAND                  CREATED        STATUS        PORTS                                 NAMES
7454d5d8b6a0   postgres:15-alpine   "docker-entrypoint.s…"   39 hours ago   Up 39 hours   5432/tcp                              db-lab
1d735dd05987   nginx:alpine         "/docker-entrypoint.…"   2 days ago     Up 2 days     0.0.0.0:80->80/tcp, [::]:80->80/tcp   secure-nginx
9e5ecbe0aa17   nginx:alpine         "/docker-entrypoint.…"   3 days ago     Up 2 days     80/tcp                                defult-nginx


root@ahmadubuntu:/home/ahmad# docker run -d --name myapp nginx:alpine
bb04dc7297d21e19d43da2995c84e2b4d68632b3b36f88cfc506059579e9b650

# `docker attach myapp `  did not print any logs
# Nginx was running silently (no new requests, no errors)
# but with Ctrl+c this appears:
root@ahmadubuntu:/home/ahmad# docker attach myapp 
^C2026/06/27 11:18:59 [notice] 1#1: signal 2 (SIGINT) received, exiting
2026/06/27 11:18:59 [notice] 31#31: exiting
2026/06/27 11:18:59 [notice] 30#30: exiting
2026/06/27 11:18:59 [notice] 31#31: exit
2026/06/27 11:18:59 [notice] 30#30: exit
2026/06/27 11:18:59 [notice] 1#1: signal 17 (SIGCHLD) received from 30
2026/06/27 11:18:59 [notice] 1#1: worker process 30 exited with code 0
2026/06/27 11:18:59 [notice] 1#1: signal 29 (SIGIO) received
2026/06/27 11:18:59 [notice] 1#1: signal 17 (SIGCHLD) received from 31
2026/06/27 11:18:59 [notice] 1#1: worker process 31 exited with code 0
2026/06/27 11:18:59 [notice] 1#1: exit
```

 **Why No Logs Appeared Before Ctrl+C**

Nginx only logs when:
- It starts/restarts
- It receives a request
- An error occurs
    

When you attached, nginx was already running and idle. No new logs were being generated.

**To see logs in real-time, you need to generate traffic:**

bash

```bash
# Terminal 1: Attach
docker attach myapp

# Terminal 2: Make a request
curl http://localhost:80

# Terminal 1: You'd see the access log appear
```

**Warning:** `docker attach` forwards signals. Ctrl+C sends SIGINT to the container's PID 1, which may stop it.

**Safer alternative:**

bash

```bash
# View logs without attaching
docker logs -f myapp
# → Follows output like `tail -f`
# → Ctrl+C only stops log viewing, NOT the container
```

---

### 4. The `-a` Flag (Attach Streams)

bash

```bash
docker run -a stdout -a stderr myapp
# → Attach only stdout and stderr, NOT stdin

docker run -a stdout myapp
# → Attach only stdout
```

Table

|Stream|Flag|Use Case|
|:--|:--|:--|
|`stdin`|`-a stdin`|Interactive input (shell, REPL)|
|`stdout`|`-a stdout`|Output viewing|
|`stderr`|`-a stderr`|Error logging|

**Default with `docker run`:** All three attached (interactive mode).

**Default with `docker run -d`:** None attached (detached mode).


#### The Signal Forwarding

plain

```plain
Your Terminal
     │
     ├──► docker attach myapp
     │         │
     │         ▼
     │    Container's stdin/stdout/stderr
     │         │
     Ctrl+C ───┤──► SIGINT sent to nginx PID 1
               │
               ▼
          Nginx receives SIGINT
               │
               ├──► Logs: "signal 2 (SIGINT) received, exiting"
               │
               ├──► Worker processes exit
               │
               └──► Master process exits
                    │
                    ▼
               Container stops
```

---

### The Key Lesson

Table

|Command|Behavior with Ctrl+C|
|:--|:--|
|`docker attach`|**Sends SIGINT to container** — may stop it|
|`docker logs -f`|**Only stops log viewing** — container keeps running|

**This is why `docker logs -f` is safer for monitoring.**

---
---

### 5. Interactive Mode (`-i` and `-t`)

bash

```bash
docker run -it ubuntu bash
```

Table

|Flag|Meaning|Use Case|
|:--|:--|:--|
|`-i`|**Interactive** — keep stdin open|Shell sessions, commands needing input|
|`-t`|**Tty** — allocate pseudo-terminal|Proper terminal rendering (colors, cursor, etc.)|

**Together (`-it`):** Full interactive terminal experience.

bash

```bash
# Without -t: no prompt, no colors, raw output
docker run -i ubuntu bash
root@abc123:/#    ← no proper prompt rendering

# With -it: proper terminal
docker run -it ubuntu bash
root@abc123:/#    ← fully functional terminal
```

---

### 6. Restarting a Container

bash

```bash
# Container exited
docker ps -a | grep myapp
# → Exited (0) 5 minutes ago

# Start it again
docker start myapp
# → Reuses same filesystem, same config, same container ID

# Check it restarted
docker ps | grep myapp
```

**What persists across restart:**

- Container ID and name
- Filesystem changes (unless `--rm` was used)
- Environment variables
- Network settings
- Port mappings
    

**What does NOT persist:**

- Process state (PID 1 restarts fresh)
- tmpfs contents
- Memory contents
- Open network connections
    

---

### 7. The `--rm` Flag (Auto-Remove)

bash

```bash
docker run --rm nginx:alpine
# → Container is automatically removed when it stops
```

Table

|Without `--rm`|With `--rm`|
|:--|:--|
|Container stays after exit (`docker ps -a`)|Container deleted immediately|
|Can restart with `docker start`|Cannot restart — gone forever|
|Filesystem persists for inspection|Lost immediately|
|Good for debugging, long-running services|Good for one-off tasks, CI/CD|

---

### 8. Production Patterns

#### Pattern 1: One-Off Task

bash

```bash
docker run --rm alpine sh -c "echo 'Hello from container'"
# → Runs, prints, exits, container removed
# → Clean, no cleanup needed
```

#### Pattern 2: Interactive Debugging

bash

```bash
docker run -it --rm --network my-app-network alpine sh
# → Interactive shell inside container network
# → `--rm` cleans up when you exit
```

#### Pattern 3: Service with Logs

bash

```bash
docker run -d --name api -p 3000:3000 myapp
docker logs -f api
# → Follow logs in real-time
# → Container keeps running if you Ctrl+C
```

#### Pattern 4: Restart Policy (Self-Healing)

bash

```bash
docker run -d --name api --restart unless-stopped myapp
# → Auto-restarts on crash
# → Unless manually stopped
```

Table

|Policy|Behavior|
|:--|:--|
|`no`|Never restart (default)|
|`on-failure`|Restart if exit code ≠ 0|
|`always`|Always restart|
|`unless-stopped`|Always restart, except manual stop|

---

### 9. Interview Questions

**Junior:** What's the difference between `docker run` and `docker start`?

> `docker run` creates a new container and starts it. `docker start` only starts an existing container that was previously created or stopped.

**Mid-Level:** What happens when you press Ctrl+C in `docker attach`?

> Ctrl+C sends SIGINT to the container's PID 1 process. If that process handles it by exiting (like nginx, shell), the container stops. To *detach* without stopping, use Ctrl+P, Ctrl+Q.

**Mid-Level:** Why use `docker logs -f` instead of `docker attach`?

> `docker logs -f` only follows the output stream without forwarding signals. You can safely Ctrl+C to stop viewing logs without affecting the running container. `docker attach` forwards signals and can accidentally stop the container.

**Senior:** A container with `--restart always` keeps restarting in a crash loop. How do you stop it?

> `docker stop` or `docker update --restart no mycontainer` then `docker stop`. `unless-stopped` is better for production because it respects manual stops.

**Senior+:** How would you start 100 containers simultaneously for a load test?

> Use `docker create` for all 100 to pre-stage filesystems and configs, then script `docker start` in parallel. This avoids the filesystem setup latency during the critical start window.

---

## Lab: Container Lifecycle

### Step 1: Create, Inspect, Start

bash

```bash
# Create but don't start
docker create --name lifecycle-demo nginx:alpine

# Inspect — status is "Created"
docker inspect lifecycle-demo --format='{{.State.Status}}'
# → Created

# Start it
docker start lifecycle-demo

# Check status
docker inspect lifecycle-demo --format='{{.State.Status}}'
# → running

# Stop it
docker stop lifecycle-demo

# Check status
docker inspect lifecycle-demo --format='{{.State.Status}}'
# → exited

# Start again
docker start lifecycle-demo
# → Reuses same container, same ID
```

### Step 2: Foreground vs. Background

bash

```bash
# Background
docker run -d --name bg-demo nginx:alpine
# → Returns immediately, container runs

# Foreground
docker run --name fg-demo nginx:alpine
# → Blocks, shows logs, Ctrl+C stops it

# Attach to background container
docker attach bg-demo
# → Now you see logs
# → Ctrl+P, Ctrl+Q to detach without stopping
```

### Step 3: Interactive Shell

bash

```bash
# Get a shell inside a container
docker run -it --rm alpine sh

# Inside container:
/ # ps aux
/ # hostname
/ # exit
# → Container removed automatically (--rm)
```

### Step 4: Auto-Remove One-Off

bash

```bash
# Run a task, auto-cleanup
docker run --rm alpine echo "Task complete"
docker ps -a | grep "Task complete"
# → Nothing — container already removed
```

---

## Summary Table

Table

|Command|Creates?|Starts?|Attaches?|Auto-Removes?|
|:--|:--|:--|:--|:--|
|`docker create`|✅ Yes|❌ No|❌ No|❌ No|
|`docker start`|❌ No|✅ Yes|❌ No|❌ No|
|`docker start -a`|❌ No|✅ Yes|✅ Yes|❌ No|
|`docker run`|✅ Yes|✅ Yes|✅ Yes|❌ No|
|`docker run -d`|✅ Yes|✅ Yes|❌ No|❌ No|
|`docker run -it`|✅ Yes|✅ Yes|✅ Yes|❌ No|
|`docker run --rm`|✅ Yes|✅ Yes|✅ Yes|✅ Yes|

---

