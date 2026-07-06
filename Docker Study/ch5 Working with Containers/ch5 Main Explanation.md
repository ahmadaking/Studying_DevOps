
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

read : ![[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[1] What Are Linux Capabilities?]]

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
> 	- registers the container in its state store, ![[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Q&A#[2] What Is the "State Store"?|ch5 Q&A]]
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


#  Lesson 8: Auto-Restarting a Container

## Three-Level Summary

### ⏱️ 30 Seconds

Docker restart policies automatically resurrect dead containers ==إحياء الحاويات الميتة== so your services recover from crashes without manual intervention.

### ⏱️ 5 Minutes

Docker provides four restart policies (`no`, `always`, `unless-stopped`, `on-failure`) that control whether and when a stopped container is automatically restarted. These policies are declared at **`docker run`** time or in Compose files, and they are enforced by the Docker daemon—not by systemd or an external orchestrator. They are the simplest form of self-healing.

### ⏱️ 30 Minutes — Full Breakdown

---

## The Core Concept

When a container exits (whether because the main process finished, crashed, or was killed), Docker can optionally restart it automatically based on a **restart policy**. This is Docker's built-in, lightweight self-healing mechanism.

### Why This Exists

In production, processes crash. Memory leaks trigger OOM kills, dependencies fail to start, edge-case exceptions terminate applications. Without auto-restart, someone has to manually run `docker start` at 3 AM. Restart policies eliminate that toil.

---

## The Four Restart Policies

Table

| Policy               | Behavior                        | When It Restarts                                                                    | Typical Use Case                                                  |
| :------------------- | :------------------------------ | :---------------------------------------------------------------------------------- | :---------------------------------------------------------------- |
| **`no`**             | Never restart                   | —                                                                                   | One-off jobs, batch scripts, manual debugging                     |
| **`always`**         | Always restart                  | On any exit, **except** explicit `docker stop`                                      | Long-running services you want up 24/7                            |
| **`unless-stopped`** | Restart unless manually stopped | Same as `always`, but **not** after daemon reboot if container was manually stopped | Services you want persistent, but respect intentional admin stops |
| **`on-failure`**     | Restart only on non-zero exit   | If exit code ≠ 0, up to `--restart-max-attempts`                                    | Applications where clean exit (0) is expected behavior            |

### Important Nuances ==الفروق الدقيقة المهمة==

- **`always` vs. `unless-stopped`**: The critical difference is daemon restart behavior. If you stop a container with `docker stop` and then reboot the Docker daemon (or the host), an `always` container will start back up. An `unless-stopped` container will remain stopped.
    
- **`on-failure` with max attempts**: You can limit restart loops: `--restart on-failure:5` will try 5 times, then give up.
    
- **Backoff timer**: Docker implements an exponential backoff for rapid restart loops. If a container crashes immediately, Docker waits 100ms, then 200ms, then 400ms, capping at a maximum delay.
    

#### `always` vs. `unless-stopped`: The Daemon Restart Trap

##### The One-Sentence Difference

> **`always`** forgets that you manually stopped it. **`unless-stopped`** remembers.

---

##### The Scenario

Imagine you have a production database container running. At 2 PM, you intentionally stop it for maintenance:

bash

```bash
docker stop my-database
```

Three hours later, your server reboots for a kernel update. The Docker daemon restarts.

Table

|Policy|What Happens After Reboot|Surprise Level|
|:--|:--|:--|
|**`always`**|Container starts back up automatically|🔴 High — you thought it was down for maintenance|
|**`unless-stopped`**|Container stays stopped|🟢 None — it respects your decision|

---

##### Why This Happens

Docker stores the container's **desired state** in its internal state database.

- With `always`, the desired state is **"should be running"**. A manual `docker stop` is treated as a temporary interruption. When the daemon wakes up after reboot, it says: _"This should be running. Let's start it."_
    
- With `unless-stopped`, the desired state is **"running unless the admin explicitly said stop"**. When you run `docker stop`, Docker flips a flag: _"Admin intentionally stopped this. Don't restart it after I come back from reboot."_
    

---

##### Walkthrough: See It Yourself

bash

```bash
# === Terminal 1: Create two containers ===
docker run -d --name web-always --restart always nginx:alpine
docker run -d --name web-unless --restart unless-stopped nginx:alpine

# === Stop both intentionally ===
docker stop web-always
docker stop web-unless

# Verify both are stopped
docker ps -a | grep web-
# Both show "Exited (0)"

# === Simulate a daemon restart ===
# Linux:
sudo systemctl restart docker

# Docker Desktop:
# Menu → Restart Docker Desktop

# === Check what happened ===
docker ps -a | grep web-

# RESULT:
# web-always    → Status: Up 3 seconds   (AUTO-RESTARTED!)
# web-unless    → Status: Exited (0)     (STAYED STOPPED)
```

---

##### Production Impact

### The Danger of `always`

bash

```bash
# You stop a container for emergency patching
docker stop critical-api

# You patch the image, rebuild, and plan to deploy tomorrow
# But the server reboots overnight for automatic updates...

# With `always`: Old container starts. New deployment fails because port is taken.
# With `unless-stopped`: Port is free. Deployment succeeds.
```

###### When to Use Each

Table

| Use `always`                                    | Use `unless-stopped`                      |
| :---------------------------------------------- | :---------------------------------------- |
| Stateless services that must survive everything | Services where maintenance windows matter |
| CI/CD runners                                   | Databases                                 |
| Background workers                              | Anything with persistent state            |
| Internal microservices                          | Services with scheduled downtime          |
|                                                 |                                           |

**Rule of thumb:** If stopping the container is an **operational decision** (not a failure), use `unless-stopped`.

---

##### How to Check a Container's Policy

bash

```bash
# Inspect the restart policy
docker inspect my-container --format='{{.HostConfig.RestartPolicy}}'

# Output for always:
# {Name:always MaximumRetryCount:0}

# Output for unless-stopped:
# {Name:unless-stopped MaximumRetryCount:0}
```

---

##### How to Change a Policy on a Running Container

bash

```bash
# You can't change restart policy with docker update!
# You must recreate the container.

# Save the current config
docker inspect web-always > web-always.json

# Remove old container
docker rm web-always

# Recreate with new policy
docker run -d --name web-always --restart unless-stopped nginx:alpine
```

> ⚠️ **Gotcha:** `docker update` can change CPU, memory, and labels, but **not** restart policy. You must recreate the container.

---

##### The State Machine

plain

```plain
Container Running
       │
       ▼
docker stop issued
       │
       ├─ always ──► Marked "temporarily stopped"
       │              Daemon reboot ──► AUTO-START
       │
       └─ unless-stopped ──► Marked "intentionally stopped"
                          Daemon reboot ──► STAY STOPPED
```

---

##### Interview Soundbite

> **"I use `unless-stopped` as my default for production services. `always` is too aggressive—it treats a manual stop as a transient failure and will resurrect the container after any daemon restart. That can interfere with maintenance windows, deployments, and disaster recovery drills. I reserve `always` for infrastructure that truly must be up under all circumstances, like background job processors."**
> ==أستخدم خيار `unless-stopped` كخيار افتراضي لخدمات الإنتاج. خيار `always` مفرط في التشدد، إذ يتعامل مع الإيقاف اليدوي كعطل مؤقت، ويعيد تشغيل الحاوية بعد أي إعادة تشغيل للخدمة. قد يتعارض ذلك مع فترات الصيانة، وعمليات النشر، وتدريبات استعادة البيانات في حالات الكوارث. لذا، أحتفظ بخيار `always` للبنية التحتية التي يجب أن تكون جاهزة للعمل في جميع الظروف، مثل معالجات المهام التي تعمل في الخلفية.==

---

## Analogy

> **Restart Policy = CPR Settings for a Patient**
> 
> - `no` = "Do not resuscitate. If the heart stops, let them go."
> - `always` = "Keep resuscitating ==إنعاش== forever, even if they were intentionally put to sleep."
> - `unless-stopped` = "Keep resuscitating, but if a doctor intentionally stopped their heart, don't restart it after the hospital reboots."
> - `on-failure` = "Only resuscitate if they died unexpectedly. If they peacefully passed (exit 0), let them rest."
>     

---

## Hands-On Lab (~15 Minutes)

### Step 1: Create a container that crashes

bash

```bash
# This container exits with code 1 after 2 seconds
docker run -d --name crash-loop --restart on-failure:3 alpine sh -c "sleep 2; exit 1"
```

### Step 2: Watch the restart behavior

bash

```bash
docker ps -a --filter name=crash-loop
# Watch it restart up to 3 times, then stay in Exited state
```

### Step 3: Inspect the restart count

bash

```bash
docker inspect crash-loop --format='{{.RestartCount}}'
```

### Step 4: Compare `always` vs `unless-stopped`

bash

```bash
# Terminal A: Run with always
docker run -d --name always-nginx --restart always nginx

# Stop it manually
docker stop always-nginx

# Restart Docker daemon (or just reboot Docker Desktop)
sudo systemctl restart docker   # Linux
# OR Docker Desktop → Restart

# Check if it came back
docker ps -a | grep always-nginx
# It WILL restart (always policy)

# Now try unless-stopped
docker run -d --name unless-nginx --restart unless-stopped nginx
docker stop unless-nginx
# Restart Docker daemon again
# This one will STAY stopped
```

### Step 5: Clean up

bash

```bash
docker rm -f crash-loop always-nginx unless-nginx
```

---

## Production Deep Dive

### Where This Appears in Production

Table

|Production Scenario|Recommended Policy|Why|
|:--|:--|:--|
|Web server / API|`unless-stopped`|Survives crashes, respects maintenance windows|
|Database|`unless-stopped`|You don't want accidental daemon restarts bringing DBs online unexpectedly|
|CI/CD runner|`always`|Must be available; explicit stop is rare|
|One-off data migration|`no`|Job should run once and exit|
|Health-check sidecar|`on-failure`|If it exits 0 (completed check), don't restart|

### Common Pitfalls ==الأخطاء الشائعة==

1. **Restart loops hide problems**: A container with `always` that crashes every 5 seconds will churn CPU, fill logs, and mask the root cause. Always set up **monitoring + alerting** on restart counts.
    
2. **Data corruption on restart**: If a container crashes mid-write and restarts immediately, it may start with corrupted state. Combine restart policies with **health checks** and **readiness probes**.
    
3. **Startup ordering**: Restart policies don't handle dependency startup. If your app restarts before PostgreSQL is ready, it may crash again. Use `depends_on` + health checks in Compose, or move to Kubernetes for proper orchestration.
    
4. **Resource leaks**: Each restart may leave behind zombie processes or file descriptors if the application doesn't clean up properly. Monitor `docker stats` and host resources.
    

---

## Troubleshooting Scenario

### Scenario: Container restarts every 30 seconds

**Symptoms:**

bash

```bash
docker ps
# STATUS shows "Restarting (1) 10 seconds ago" repeatedly
```

**Diagnosis:**

bash

```bash
# 1. Check restart count
docker inspect <container> --format='{{.RestartCount}}'

# 2. Read logs
docker logs --tail 50 <container>

# 3. Check exit code
docker inspect <container> --format='{{.State.ExitCode}}'

# 4. Check if it's an OOM kill
docker inspect <container> --format='{{.State.OOMKilled}}'
```

**Resolution:**

- Exit code 137 = SIGKILL (OOM or `docker kill`). Check memory limits.
- Exit code 1 = Application error. Read logs and fix the bug.
- If OOMKilled is true, increase `--memory` or fix the memory leak.
    

---

## Docker Interview Questions

### Junior

> **Q:** What's the difference between `always` and `unless-stopped`?  
> **A:** Both restart on crash. But after a Docker daemon restart, `always` will bring back a manually-stopped container, while `unless-stopped` respects the manual stop and keeps it down.

### Mid-Level

> **Q:** A container with `--restart always` is in a crash loop. How do you stop it permanently without deleting it?  
> **A:** You must change the restart policy first: `docker update --restart no <container>`, then `docker stop <container>`. Simply running `docker stop` won't work because `always` will restart it on daemon reboot.

### Senior

> **Q:** Why might relying solely on Docker restart policies be insufficient for production, and what would you add?  
> **A:** Restart policies are node-local and naive—they don't handle dependency ordering, graceful degradation, or distributed failures. In production, you need: (1) health checks to ensure the container is _actually_ healthy, not just running; (2) log aggregation to detect restart patterns; (3) alerting on restart counts; and (4) eventually an orchestrator like Kubernetes with liveness/readiness probes and pod disruption budgets.

---

## Kubernetes Bridge

Table

|Docker Concept|Kubernetes Equivalent|
|:--|:--|
|`--restart always`|`restartPolicy: Always` (default for Deployments)|
|`--restart on-failure`|`restartPolicy: OnFailure` (common for Jobs/CronJobs)|
|`--restart no`|`restartPolicy: Never` (used for one-off Jobs)|
|Docker daemon managing restarts|kubelet managing Pod restarts|
|Exponential backoff|kubelet backoff + Pod crash loop backoff|

**Key insight:** Kubernetes' `restartPolicy` is directly inherited from Docker's model, but Kubernetes adds **liveness probes** (is the app healthy?) on top of simple restart logic. A container can be running but deadlocked—Docker's restart policy won't catch that, but a Kubernetes liveness probe will.

---

## Flashcards

Table

|Q|A|
|:--|:--|
|What restart policy never restarts a container?|`no`|
|What policy restarts on any exit _except_ explicit `docker stop`?|`always`|
|What policy won't restart after a daemon reboot if the container was manually stopped?|`unless-stopped`|
|What policy only restarts on non-zero exit codes?|`on-failure`|
|How do you limit restart attempts with `on-failure`?|`--restart on-failure:N`|
|What Docker field shows how many times a container has restarted?|`.RestartCount`|
|Why is `always` dangerous for databases?|Daemon restarts can bring downed DBs back online unexpectedly|

---

## Mindset Shift

> **Restart policies are your first line of defense, not your last.**  
> They handle transient failures ==إنهم يتعاملون مع الأعطال العابرة==, but they don't fix broken code, resource starvation, or architectural flaws. Treat a high restart count as a **smoke alarm**, not a **solution**.

---

---

# Lesson 9: Stopping a Container

## 9.1 Three-Level Summary

### ⏱️ 30 Seconds

**`docker stop`** politely asks a container to shut down by sending a **SIGTERM** signal, waits up to 10 seconds for a graceful exit, then forcefully sends **SIGKILL** if the process is still running.

### ⏱️ 5 Minutes

Stopping a container is not just flipping a power switch. Docker sends the **SIGTERM** signal to the main process (PID 1), giving it a configurable grace period (default 10 seconds) to close connections, flush buffers, and release resources. If the process ignores the signal or gets stuck, Docker escalates to **SIGKILL**, which the kernel enforces immediately and which the process cannot catch or block. How your application handles SIGTERM determines whether you get zero-downtime shutdowns or corrupted data.

see more about Catch :
- [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[9] "Catching" Signals What Does It Mean?|"Catching" Signals: What Does It Mean?]]
- [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[Q1] in container , who suppose to create/build handller function ? where it suppose to be found?|Signal Handlers in Containers: Who Creates Them and Where?]]]]

### ⏱️ 30 Minutes — Full Breakdown

---

## 9.2 The Core Concept

When you run `docker stop`, Docker initiates a **graceful shutdown sequence**. The word "stop" implies a request, not an execution. Docker is asking the process to die politely.

### 9.2.1 What Actually Happens (Step by Step)

bash

```bash
docker stop my-container
```

1. **Docker sends SIGTERM** to the container's main process (PID 1)
2. **The process decides what to do**:
    - Catch the signal → run cleanup code → exit with code 0
    - Ignore the signal → keep running
    - Never receive it (if PID 1 is a shell script that doesn't forward signals)
3. **Docker waits** (default: 10 seconds, configurable with `-t` or `--time`)
4. **If still running**, Docker sends **SIGKILL** to the kernel
5. **Kernel terminates the process immediately**
6. **Container transitions to `Exited` state**
    

---

## 9.3 SIGTERM vs. SIGKILL: The Critical Difference

Table

| Signal           | Name        | Catchable? | Purpose                          | Use Case                                   |
| :--------------- | :---------- | :--------- | :------------------------------- | :----------------------------------------- |
| **SIGTERM** (15) | Termination | ✅ Yes      | "Please shut down gracefully"    | **`docker stop`**, Linux shutdown          |
| **SIGKILL** (9)  | Kill        | ❌ No       | "Die immediately, no exceptions" | **`docker kill`**, OOM killer, last resort |

### 9.3.1 Why This Matters

- **SIGTERM** is a _message_. A well-written application can catch it, close database connections, finish in-flight HTTP requests, flush logs to disk, and remove temporary locks.
    
- **SIGKILL** is a _bullet_. The kernel destroys the process. 
	- No cleanup. 
	- Open files may be truncated. 
	- Database transactions may be left half-committed. 
	- TCP connections hang until they time out.
    

---

## 9.4 The PID 1 Problem

Here's the most common Docker pitfall that breaks graceful shutdowns:

### 9.4.1 The Dockerfile Trap

dockerfile

```dockerfile
# SHELL FORM (BAD for signal handling)
CMD python app.py
# Runs as: /bin/sh -c "python app.py"
# PID 1 is /bin/sh, NOT python
# /bin/sh often does NOT forward SIGTERM to child processes
```

dockerfile

```dockerfile
# EXEC FORM (GOOD for signal handling)
CMD ["python", "app.py"]
# Runs as: python app.py
# PID 1 IS python
# python receives SIGTERM directly
```


#### 9.4.1.1 `CMD` in Dockerfile: The Default Command

##### One-Sentence Definition

> **`CMD`** defines the **default command** that runs when you start a container from the image. If you don't specify a command at `docker run`, the container executes whatever `CMD` says.

---

##### What It Actually Does

Think of `CMD` as the container's **default behavior**. It answers: _"If someone runs this image with no instructions, what should it do?"_

dockerfile

```dockerfile
FROM nginx:alpine
CMD ["nginx", "-g", "daemon off;"]
```

When you run:

bash

```bash
docker run my-nginx-image
```

Docker executes:

bash

```bash
nginx -g "daemon off;"
```

---

##### The Two Forms (Syntax)

Table

| Form           | Syntax                         | What Docker Runs             | PID 1?                      |
| :------------- | :----------------------------- | :--------------------------- | :-------------------------- |
| **Shell form** | **`CMD python app.py`**        | `/bin/sh -c "python app.py"` | `/bin/sh` (BAD for signals) |
| **Exec form**  | **`CMD ["python", "app.py"]`** | `python app.py`              | `python` (GOOD for signals) |

> **Rule:** Always use **exec form** unless you specifically need shell features (like `&&`, `|`, `$VAR` expansion).

---

##### `CMD` vs. `ENTRYPOINT`

This is the most common confusion. They work together:

Table

| Instruction      | Purpose                                          | Overrideable?                               |
| :--------------- | :----------------------------------------------- | :------------------------------------------ |
| **`ENTRYPOINT`** | The **fixed executable** that always runs        | Harder to override (use **`--entrypoint`**) |
| **`CMD`**        | The **default arguments** passed to `ENTRYPOINT` | Easily overridden at **`docker run`**       |

###### Example 1: Only `CMD`

dockerfile

```dockerfile
FROM ubuntu
CMD ["echo", "Hello World"]
```

bash

```bash
docker run my-image
# Output: Hello World

docker run my-image echo "Goodbye"
# Output: Goodbye  ← CMD is completely replaced
```

###### Example 2: `ENTRYPOINT` + `CMD` Together

dockerfile

```dockerfile
FROM ubuntu
ENTRYPOINT ["echo"]
CMD ["Hello World"]
```

bash

```bash
docker run my-image
# Output: Hello World  ← ENTRYPOINT + CMD combined

docker run my-image Goodbye
# Output: Goodbye      ← CMD is replaced, but ENTRYPOINT stays
```

**How it works:**

- `ENTRYPOINT` = the program 
- `CMD` = the default arguments to that program
    

---

##### Real-World Patterns

###### Pattern 1: Simple Application (CMD only)

dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]
```

bash

```bash
docker run my-app
# Runs: python app.py
```

###### Pattern 2: Configurable Entry Point (ENTRYPOINT + CMD)

dockerfile

```dockerfile
FROM alpine
ENTRYPOINT ["ping"]
CMD ["-c", "3", "8.8.8.8"]
```

bash

```bash
docker run my-ping
# Runs: ping -c 3 8.8.8.8

docker run my-ping -c 5 google.com
# Runs: ping -c 5 google.com
# CMD was replaced, but ENTRYPOINT (ping) stayed
```

###### Pattern 3: Shell Wrapper (Entrypoint script)

dockerfile

```dockerfile
FROM postgres:15
COPY docker-entrypoint.sh /usr/local/bin/
ENTRYPOINT ["docker-entrypoint.sh"]
CMD ["postgres"]
```

The script does setup, then executes whatever `CMD` provides (usually `postgres`).

see more:
- [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[7] What Is `CMD ["postgres"]` in the Postgres Image?|What Is `CMD ["postgres"]` in the Postgres Image?]]
- [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[8] `gosu` The `su`/`sudo` Replacement for Docker|`gosu`: The `su`/`sudo` Replacement for Docke]]



---

##### Key Rules

Table

|Rule|Explanation|
|:--|:--|
|A Dockerfile can have **only one `CMD`**|If you write multiple, only the **last one** takes effect|
|`CMD` is **overrideable**|`docker run my-image ls` replaces `CMD` entirely|
|If you use `ENTRYPOINT`, `CMD` becomes its **default arguments**|`docker run my-image new-arg` replaces `CMD` but keeps `ENTRYPOINT`|
|`CMD` does **not** run at build time|It only runs when the container **starts**|

---

##### Quick Mental Model

> **`CMD` = "Here's what this container does by default."**

- `nginx` image → `CMD` starts the web server
- `postgres` image → `CMD` starts the database
- `ubuntu` image → `CMD` is `bash` (so `docker run -it ubuntu` drops you into a shell)
    

If you don't specify `CMD` or `ENTRYPOINT`, the container starts and immediately exits because it has nothing to do.

---

##### Interview Soundbite

> **"`CMD` sets the default command for a container. I use the exec form `CMD ['python', 'app.py']` so my application becomes PID 1 and can handle shutdown signals properly. If I need a fixed executable with flexible arguments, I combine `ENTRYPOINT` with `CMD`—`ENTRYPOINT` for the program, `CMD` for its default arguments."**

---

#### 9.4.1.2 Shell Form vs. Exec Form in Dockerfile `CMD`

##### The One-Sentence Difference

> **Shell form** runs your app _inside_ a shell, making the shell PID 1. **Exec form** runs your app _directly_, making your app PID 1. Only PID 1 receives Docker's shutdown signals.

---

##### What Is PID 1?

In Linux, **PID 1** (Process ID 1) is the first process in a container. It has two special responsibilities:

1. **It receives signals** from Docker (like SIGTERM)
2. **It reaps zombie processes** ==إنها تحصد العمليات الزومبي== (orphaned child processes)
    

When Docker wants to stop a container, it sends SIGTERM **to PID 1 only**. If PID 1 is not your application, your application never gets the shutdown message.

---

##### The Shell Form Problem (BAD)

dockerfile

```dockerfile
CMD python app.py
```

###### What Docker Actually Runs

bash

```bash
/bin/sh -c "python app.py"
```

###### Process Tree Inside the Container

plain

```plain
PID 1: /bin/sh          ← Receives SIGTERM from Docker
  └── PID 8: python app.py   ← Your actual app (does NOT receive SIGTERM)
```

###### Step-by-Step: What Happens During `docker stop`

plain

```plain
docker stop my-container
  │
  ▼
Docker sends SIGTERM → PID 1 (/bin/sh)
  │
  ▼
/bin/sh receives SIGTERM... and does nothing with it
  │
  ▼
10 seconds pass (default timeout)
  │
  ▼
Docker sends SIGKILL → PID 1 (/bin/sh)
  │
  ▼
Kernel kills /bin/sh AND all its children (python included)
  │
  ▼
python dies instantly, mid-request, with no cleanup
```

**Why `/bin/sh` doesn't forward the signal:** Standard shell behavior is to ignore SIGTERM when running in *non-interactive* mode, or simply not forward it to background/child processes. Your `python` process is a child of the shell, not the direct recipient.

---

##### The Exec Form Solution (GOOD)

dockerfile

```dockerfile
CMD ["python", "app.py"]
```

###### What Docker Actually Runs

bash

```bash
python app.py
```

###### Process Tree Inside the Container

plain

```plain
PID 1: python app.py    ← Your app receives SIGTERM directly
```

###### Step-by-Step: What Happens During `docker stop`

plain

```plain
docker stop my-container
  │
  ▼
Docker sends SIGTERM → PID 1 (python app.py)
  │
  ▼
python receives SIGTERM directly
  │
  ▼
Your Python code catches the signal, runs cleanup:
  - Stop accepting new HTTP requests
  - Wait for in-flight requests to finish
  - Close database connections
  - Flush logs
  │
  ▼
python exits cleanly with code 0
```

---

##### Visual Comparison

Table

| |Shell Form `CMD python app.py`|Exec Form `CMD ["python", "app.py"]`|
|:--|:--|:--|
|**Command executed**|`/bin/sh -c "python app.py"`|`python app.py`|
|**PID 1**|`/bin/sh`|`python`|
|**Who gets SIGTERM?**|`/bin/sh` (ignores it)|`python` (can handle it)|
|**Result after 10s**|SIGKILL to everything|Graceful exit|
|**Exit code**|137 (killed)|0 (success) or app-defined|

---

##### The Workaround: `exec` in Shell Scripts

Sometimes you need a shell script (e.g., for environment variable substitution or setup). You can still make your app PID 1 by using the **`exec`** command:

dockerfile

```dockerfile
# Dockerfile
COPY entrypoint.sh /entrypoint.sh
ENTRYPOINT ["/entrypoint.sh"]
```

bash

```bash
#!/bin/sh
# entrypoint.sh

# Do setup here
echo "Starting application..."

# 'exec' REPLACES the shell process with python
# The shell ceases to exist; python becomes PID 1
exec python app.py
```

**Without `exec`:**

plain

```plain
PID 1: /bin/sh /entrypoint.sh
  └── PID 8: python app.py    ← Same problem as before
```

**With `exec`:**

plain

```plain
PID 1: python app.py          ← Shell is gone, app is PID 1
```

---

##### Quick Test: See It Yourself

bash

```bash
# === Terminal 1: Shell form (BAD) ===
docker run -d --name shell-bad python:3.11-alpine sh -c "python -c 'import time; time.sleep(999)'"

# Try to stop it
time docker stop shell-bad
# Takes ~10 seconds! Because sh ignores SIGTERM

# Check exit code
docker inspect shell-bad --format='{{.State.ExitCode}}'
# 137 = killed by SIGKILL

# === Terminal 2: Exec form (GOOD) ===
docker run -d --name exec-good --entrypoint python python:3.11-alpine -c "import time; time.sleep(999)"

# Try to stop it
time docker stop exec-good
# Takes ~0.5 seconds! Python exits immediately on SIGTERM

# Check exit code
docker inspect exec-good --format='{{.State.ExitCode}}'
# 143 = 128 + 15 = received SIGTERM and exited

# Cleanup
docker rm -f shell-bad exec-good
```


**[Q] same behaior and responce , why?**

```bash


root@ahmadubuntu:/home/ahmad# time docker stop shell-bad 
shell-bad

real    0m10.159s
user    0m0.012s
sys     0m0.013s
root@ahmadubuntu:/home/ahmad# docker inspect shell-bad --format='{{.State.ExitCode}}'
137
root@ahmadubuntu:/home/ahmad# docker run -d --name exec-good --entrypoint python python:3.11-alpine -c "import time; time.sleep(999)"
1899e7a54efb52c4b5bac46c00b7037b8b8ad0e0dfd204f097019b04dd114535
root@ahmadubuntu:/home/ahmad# time docker stop exec-good
exec-good

real    0m10.161s
user    0m0.008s
sys     0m0.017s
root@ahmadubuntu:/home/ahmad# docker inspect exec-good --format='{{.State.ExitCode}}'
137
```

Great catch — my test was flawed. Both took ~10 seconds and exited **137** (SIGKILL), which means **neither container responded to SIGTERM**. Let me explain why, and give you a test that actually works.

---

###### Why My Python Test Failed

The issue isn't that the concept is wrong — the concept is correct. The problem is that **`python -c "import time; time.sleep(999)"` doesn't actually exit on SIGTERM** in that environment.

Python's `time.sleep()` is implemented in C. When SIGTERM arrives during sleep:

- The system call gets interrupted
- Python's C code **retries the sleep** (PEP 475 behavior) instead of letting the process die
- Python never returns to Python-land where it could check signals properly
- Result: Python ignores SIGTERM, Docker waits 10s, then sends SIGKILL
    

So even though `python` was PID 1, it **still didn't respond to SIGTERM** — not because of the shell-form vs exec-form problem, but because of **Python's specific signal behavior during `sleep()`**.

---

###### The Real Concept (Still True)

The actual issue with shell form is this process tree:

dockerfile

```dockerfile
CMD python app.py        # Shell form
# Runs: /bin/sh -c "python app.py"
```

plain

```plain
PID 1: /bin/sh           ← Receives SIGTERM from Docker
  └── PID 8: python      ← Your app (does NOT receive SIGTERM)
```

`/bin/sh` receives SIGTERM but **doesn't forward it to its child `python`**. The shell itself might ignore it or exit without cleaning up children. Docker waits 10s, then SIGKILLs everything.

---

###### A Definitive Test That Actually Works

Use `sleep` — it's a simple binary with no Python signal quirks.

###### Test 1: Shell Form (BAD)

bash

```bash
# sh is PID 1, starts sleep as a child, doesn't forward SIGTERM
docker run -d --name shell-bad alpine sh -c "sleep 999"

time docker stop shell-bad
# real    0m10.xxxs   ← Full timeout! sh ignored SIGTERM
docker inspect shell-bad --format='{{.State.ExitCode}}'
# 137
```

###### Test 2: Exec Form (GOOD)

bash

```bash
# sleep IS PID 1, receives SIGTERM directly
docker run -d --name exec-good alpine sleep 999

time docker stop exec-good
# real    0m0.xxxs    ← Immediate! sleep exits on SIGTERM
docker inspect exec-good --format='{{.State.ExitCode}}'
# 0  (or 143 = 128+15, meaning "terminated by SIGTERM")
```

---

###### Even Clearer: Watch the Process Tree

bash

```bash
# Shell form - two processes
docker run -d --name shell-test alpine sh -c "sleep 999"
docker exec shell-test ps
# PID 1: sh
# PID 8: sleep

# Exec form - one process
docker run -d --name exec-test alpine sleep 999
docker exec exec-test ps
# PID 1: sleep
```

---

###### The Corrected Rule

Table

|Form|Dockerfile|PID 1|Receives SIGTERM?|`docker stop` behavior|
|:--|:--|:--|:--|:--|
|**Shell**|`CMD python app.py`|`/bin/sh`|❌ No (shell gets it, not app)|10s timeout → SIGKILL|
|**Exec**|`CMD ["python","app.py"]`|`python`|✅ Yes (app gets it directly)|Immediate graceful exit*|

* _Assuming the app actually handles SIGTERM. Python's `time.sleep()` doesn't, which is why my original test failed._

---

###### How to Make Python Handle SIGTERM Properly

If you want to test with Python and see it exit gracefully, you need to explicitly catch the signal:

bash

```bash
docker run -d --name python-good python:3.11-alpine python -c "
import signal, sys, time
def handler(s, f): print('SIGTERM caught'); sys.exit(0)
signal.signal(signal.SIGTERM, handler)
time.sleep(999)
"

time docker stop python-good
# real    0m0.xxxs  ← Fast! Python caught SIGTERM and exited
docker inspect python-good --format='{{.State.ExitCode}}'
# 0
```

---

###### Bottom Line

My original test was bad because **Python `time.sleep()` doesn't respond to SIGTERM by default** — it retries the system call instead of dying. The shell-form vs exec-form concept is still 100% correct:

- **Shell form** → `/bin/sh` is PID 1 → your app never sees SIGTERM
    
- **Exec form** → your app is PID 1 → your app receives SIGTERM directly
    

But your app must actually **do something** when it receives SIGTERM. If it ignores the signal (like Python's default `sleep()` behavior), you'll still get the 10-second timeout.

---

##### The Interview Soundbite

> **"I always use the exec form `CMD ["python", "app.py"]` because it makes the application itself PID 1. With the shell form, `/bin/sh` becomes PID 1 and often doesn't forward SIGTERM to child processes. This means `docker stop` waits the full 10-second timeout before sending SIGKILL, forcing an unclean shutdown. If I need a shell script for setup, I use `exec` to replace the shell process with the application."**

---

##### Summary Table

Table

| Situation                           | Solution                                                                |
| :---------------------------------- | :---------------------------------------------------------------------- |
| Simple app, no setup                | `CMD ["python", "app.py"]`                                              |
| Need shell setup first              | `ENTRYPOINT` script with `exec`                                         |
| Using `ENTRYPOINT` + `CMD` together | Both in exec form                                                       |
| Complex initialization              | **`tini`**  or **`dumb-init`** as PID 1 (they forward signals properly) |

---

### 9.4.2 What Happens in the BAD Case

plain

```plain
docker stop my-app
  │
  ▼
Docker sends SIGTERM to PID 1 (/bin/sh)
  │
  ▼
/bin/sh ignores it or doesn't forward it
  │
  ▼
10 seconds pass...
  │
  ▼
Docker sends SIGKILL to PID 1
  │
  ▼
Everything dies instantly. No cleanup.
```

**Result:** Your app had 10 seconds to shut down gracefully but never got the message. It died violently.

---

## 9.5 Analogy

> **Stopping a Container = Evacuating a Building**
> 
> - **SIGTERM** = The fire alarm sounds. _"Please exit in an orderly fashion. Save your work. Close the doors. Use the stairs."_
>     
> - **Grace period** = The time between the alarm and the fire department arriving.
>     
> - **SIGKILL** = The fire department bulldozes the building with everyone still inside because they didn't leave in time.
>     
> 
> If the building manager (PID 1) hears the alarm but doesn't tell the tenants (child processes), the bulldozer kills everyone indiscriminately.

---

[[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Labs#[5] Hands-On Lab (~20 Minutes) (Lesson 9)|Hands-On Lab (~20 Minutes)]]

---
## 9.6 Production Deep Dive

### 9.6.1 The Exit Code Map

Table

|Exit Code|Meaning|Common Cause|
|:--|:--|:--|
|**0**|Success|Graceful shutdown, job completed|
|**1**|General error|Application exception|
|**137**|128 + 9 = SIGKILL|`docker kill`, OOM kill, or `docker stop` timeout|
|**143**|128 + 15 = SIGTERM|Container received SIGTERM and exited (but some apps use this)|

> **Note:** Exit code 137 is your signal that the process was **forcefully killed**. If you see it after `docker stop`, your app ignored SIGTERM.

### 9.6.2 Configuring the Grace Period

bash

```bash
# Give a database 60 seconds to flush and close
docker stop -t 60 my-postgres

# In Compose:
services:
  db:
    image: postgres:15
    stop_grace_period: 60s
```

### 9.6.3 When to Extend the Timeout

Table

|Scenario|Recommended Timeout|Why|
|:--|:--|:--|
|Simple API|10s (default)|Fast connection drain|
|Database|30-60s|Flush WAL, complete transactions|
|File processor|30s|Finish writing current file|
|ML training job|120s+|Save checkpoint, upload model|

---

## 9.7 Troubleshooting Scenario

### 9.7.1 Scenario: `docker stop` takes exactly 10 seconds every time

**Symptoms:**

bash

```bash
time docker stop my-app
# real    0m10.053s
```

**Root Cause:** Your application is not responding to SIGTERM. Docker waits the full default timeout, then sends SIGKILL.

**Diagnosis:**

bash

```bash
# Check if PID 1 is a shell
docker exec my-app ps -p 1 -o comm=
# Output: "sh" or "bash" instead of your application

# Check Dockerfile for CMD format
# BAD:  CMD node server.js
# GOOD: CMD ["node", "server.js"]
```

```bash
root@ahmadubuntu:/home/ahmad# docker exec db-lab ps -p 1 -o comm=
ps: unrecognized option: p
BusyBox v1.37.0 (2026-01-10 15:38:28 UTC) multi-call binary.

Usage: ps [-o COL1,COL2=HEADER] [-T]

Show list of processes

        -o COL1,COL2=HEADER     Select columns for display
        -T                      Show threads
```

BusyBox `ps` doesn't support `-p` (process filter). Here are the fixes:
 **Option 1: The Universal Fix (Works Everywhere)**

bash

```bash
docker exec db-lab cat /proc/1/comm
# root@ahmadubuntu:/home/ahmad# docker exec web-always cat /proc/1/comm           # nginx
```

This reads the kernel's process table directly. No `ps` needed.

**Option 2: BusyBox `ps` Syntax**

bash

```bash
docker exec db-lab ps -o pid,comm
```

Then look for `1` in the PID column. Output looks like:
```bash
root@ahmadubuntu:/home/ahmad# docker exec db-lab ps -o pid,comm
PID   COMMAND
    1 postgres
   26 postgres
   27 postgres
   29 postgres
   30 postgres
   31 postgres
  255 ps
root@ahmadubuntu:/home/ahmad# docker exec web-always ps -o pid,comm
PID   COMMAND
    1 nginx
   22 nginx
   23 nginx
   36 ps
```


---

**Fix:**

dockerfile

```dockerfile
# Use exec form
CMD ["node", "server.js"]

# OR use 'exec' in shell scripts
# entrypoint.sh:
#!/bin/sh
exec node server.js
# 'exec' replaces the shell process with node, making node PID 1
```

---

## 9.8 Docker Interview Questions

### Junior

> **Q:** What's the difference between `docker stop` and `docker kill`?  
> **A:** `docker stop` sends SIGTERM first, waits for a grace period, then sends SIGKILL. `docker kill` sends SIGKILL immediately by default. `docker stop` allows graceful shutdown; `docker kill` is forceful.

### Mid-Level

> **Q:** Why does `docker stop` sometimes take 10 seconds?  
> **A:** The default timeout is 10 seconds. If the container's PID 1 process doesn't exit after receiving SIGTERM, Docker waits the full duration before escalating to SIGKILL. This often happens when the Dockerfile uses shell-form `CMD` instead of exec-form, so the shell receives SIGTERM but doesn't forward it to the application.

### Senior

> **Q:** How would you design a containerized application to handle zero-downtime deployments with graceful shutdown?  
> **A:** 
> (1) Use exec-form `CMD` so the app is PID 1 and receives signals directly. 
> (2) Implement a SIGTERM handler that stops accepting new connections, waits for in-flight requests to complete (with a deadline), closes database connections, and exits cleanly. 
> (3) Set **`stop_grace_period`** appropriately in orchestration.
>  (4) Use a reverse proxy or load balancer that drains connections before routing away. 
>  (5) Ensure the health check fails during shutdown so the load balancer stops sending traffic _before_ the container begins draining.

---

## 9.9 Kubernetes Bridge

Table

|Docker Concept|Kubernetes Equivalent|
|:--|:--|
|`docker stop`|Pod termination / `kubectl delete pod`|
|`--time` / `-t`|`terminationGracePeriodSeconds` (default: 30s)|
|SIGTERM to PID 1|kubelet sends SIGTERM to container PID 1|
|SIGKILL after timeout|kubelet sends SIGKILL after grace period expires|
|`docker kill`|`kubectl delete pod --grace-period=0 --force`|

### Kubernetes Termination Flow

bash

```bash
kubectl delete pod my-pod
```

1. API server marks Pod as `Terminating`
2. Endpoint controller removes Pod from Service endpoints (no new traffic)
3. kubelet sends SIGTERM to container PID 1
4. Waits `terminationGracePeriodSeconds` (default 30s)
5. If still running, kubelet sends SIGKILL
6. Pod removed from API server
    

**Key insight:** Kubernetes adds a **pre-stop hook** (`preStop`) that runs _before_ SIGTERM. This is useful for deregistering from service discovery or sending a custom shutdown signal.

yaml

```yaml
lifecycle:
  preStop:
    exec:
      command: ["/bin/sh", "-c", "curl -X POST localhost:8080/drain"]
```

---

## 9.10 Flashcards

Table

|Q|A|
|:--|:--|
|What signal does `docker stop` send first?|SIGTERM (15)|
|What signal does `docker kill` send by default?|SIGKILL (9)|
|What is the default timeout for `docker stop`?|10 seconds|
|How do you set a custom timeout?|`docker stop -t 60` or `--time 60`|
|What exit code indicates SIGKILL?|137 (128 + 9)|
|Why should you use exec-form `CMD`?|So your application is PID 1 and receives signals directly|
|What happens if PID 1 is a shell script?|It may not forward SIGTERM to the application, causing a 10-second delay before SIGKILL|
|What is `stop_grace_period` in Compose?|Configures how long Docker waits before SIGKILL|

---

## 9.11 Mindset Shift

> **"Stopping is not killing. Stopping is a conversation. Killing is a verdict. ==التوقف ليس قتلاً. التوقف حوار. أما القتل فهو حكم.=="**
> 
> In production, every unclean shutdown is a 
> 	- potential data corruption, 
> 	- hung connection, 
> 	- or failed transaction. 
> Design your containers to be good citizens: 
> 	- catch SIGTERM, 
> 	- clean up, 
> 	- and exit quickly. 
> The 10-second default is a safety net, not a target.


---
---

# Lesson 10: Killing a Container

## [Q1] is lesson 10 a repeat of lesson 9?

No — they cover **different things**, but they're closely related. Here's the distinction:

### Lesson 9: **Stopping** (`docker stop`)

- **Sends SIGTERM first**, waits for grace period, then SIGKILL
- **Polite shutdown** — gives the app a chance to clean up
- Exit code: **0** or **143** (graceful)
- Use case: Normal operations, maintenance, deployments
    

### Lesson 10: **Killing** (`docker kill`)

- **Sends SIGKILL immediately** (or any custom signal via `--signal`)
- **Forceful termination** — no cleanup, no warning
- Exit code: **137** (killed)
- Use case: Emergencies, frozen processes, runaway containers

---

### Quick Analogy

Table

| |Real-World Equivalent|
|:--|:--|
|`docker stop`|"Please leave the building. You have 10 minutes."|
|`docker kill`|"Security drags you out right now."|

---

### Why They Feel Similar

Both end with the container dead. The difference is **how** it dies:

plain

```plain
docker stop:  SIGTERM → wait → SIGKILL (if needed)
docker kill:  SIGKILL immediately
              ────────
              This is the only step
```

---

### What Lesson 10 Added That Lesson 9 Didn't

Table

|New in Lesson 10|Explanation|
|:--|:--|
|`--signal` flag|Send custom signals (SIGHUP, SIGUSR1) — not just kill|
|SIGKILL mechanics|Why it's unblockable, kernel-level enforcement|
|Data corruption risks|What happens when you kill mid-write|
|Production emergency scenarios|When killing is actually the right call|
|Signal reloading patterns|`docker kill --signal SIGHUP nginx` for config reload|

---

#### Bottom Line

- **Lesson 9** = How to shut down gracefully
- **Lesson 10** = How to terminate forcefully, and how to use signals as a tool
    
They're two sides of the same coin: **graceful vs. forceful container termination**.

---


## Three-Level Summary

### ⏱️ 30 Seconds

`docker kill` sends **SIGKILL** (signal 9) to a container's main process, forcing immediate termination with no chance for cleanup. It's the nuclear option.

### ⏱️ 5 Minutes

While `docker stop` asks a container to shut down gracefully via SIGTERM, `docker kill` bypasses all politeness and tells the kernel to destroy the process immediately. The process cannot catch, block, or ignore SIGKILL. This is useful for frozen or zombie containers, but dangerous for stateful apps because open files may be truncated, database transactions aborted mid-flight, and network connections left hanging. You can also use `docker kill` to send _other_ signals via the `--signal` flag.

see more about Catch :
- [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[9] "Catching" Signals What Does It Mean?|"Catching" Signals: What Does It Mean?]]
- [[Studying_DevOps/Docker Study/ch5 Working with Containers/ch5 Related Side Reading#[Q1] in container , who suppose to create/build handller function ? where it suppose to be found?|Signal Handlers in Containers: Who Creates Them and Where?]]

### ⏱️ 30 Minutes — Full Breakdown

---

## The Core Concept

`docker kill` is Docker's **emergency brake**. It does not negotiate.

### What Actually Happens

bash

```bash
docker kill my-container
```

1. Docker sends **SIGKILL** to the container's PID 1
2. The **kernel** immediately terminates the process
3. The process has **zero opportunity** to run cleanup code
4. Container transitions to `Exited` state
    

### SIGKILL: The Unblockable Signal

Table

|Signal|Number|Catchable?|Ignorable?|Purpose|
|:--|:--|:--|:--|:--|
|**SIGTERM**|15|✅ Yes|✅ Yes|"Please shut down"|
|**SIGKILL**|9|❌ No|❌ No|"You are terminated"|

SIGKILL is the only signal that the kernel enforces absolutely. It is not delivered to the process's signal handler — the kernel simply removes the process from the scheduling table and reclaims its memory.

---

## `docker kill` vs. `docker stop`

Table

|Aspect|`docker stop`|`docker kill`|
|:--|:--|:--|
|**First signal**|SIGTERM|SIGKILL|
|**Grace period**|Yes (default 10s)|No|
|**Process can clean up**|Yes|No|
|**Exit code**|0 or 143|137|
|**Use case**|Normal shutdown|Emergency, hung process|
|**Data safety**|Safe (flushes, closes)|Risky (mid-write truncation)|

---

## Analogy

> **`docker stop` = A firefighter knocks on your door and says, "The building is evacuating. You have 10 minutes to grab your things and leave."**
> 
> **`docker kill` = A firefighter kicks down your door, drags you out, and leaves your coffee boiling on the stove.**
> 
> The building is empty instantly, but your apartment might be on fire.

---

## Hands-On Lab (~15 Minutes)

### Step 1: Create a container that ignores SIGTERM

bash

```bash
# This script catches SIGTERM but does nothing, simulating a hung process
cat << 'EOF' > stubborn.py
import signal, time

def ignore_sigterm(s, f):
    print("SIGTERM received. Ignoring it. I'm stubborn.")

signal.signal(signal.SIGTERM, ignore_sigterm)
print("Running. I will ignore SIGTERM...")
while True:
    time.sleep(1)
EOF

docker run -d --name stubborn \
  -v $(pwd)/stubborn.py:/app/stubborn.py \
  python:3.11-alpine python /app/stubborn.py
```

### Step 2: Try `docker stop` (it will hang)

bash

```bash
# Terminal A: Watch logs
docker logs -f stubborn

# Terminal B: Try to stop
time docker stop stubborn
# real    0m10.xxxs
# Takes full 10 seconds because the process ignores SIGTERM
```

### Step 3: Check the exit code

bash

```bash
docker inspect stubborn --format='{{.State.ExitCode}}'
# 137  (killed by SIGKILL after timeout)
```

### Step 4: Now test `docker kill` directly

bash

```bash
# Recreate the container
docker run -d --name stubborn2 \
  -v $(pwd)/stubborn.py:/app/stubborn.py \
  python:3.11-alpine python /app/stubborn.py

# Kill it immediately
time docker kill stubborn2
# real    0m0.xxxs   ← Instant!
```

### Step 5: Check exit code

bash

```bash
docker inspect stubborn2 --format='{{.State.ExitCode}}'
# 137  (SIGKILL)
```

### Step 6: Send a custom signal with `--signal`

bash

```bash
# Create a container that responds to SIGUSR1
cat << 'EOF' > custom_signal.py
import signal, sys, time

def handle_usr1(s, f):
    print("Received SIGUSR1. Exiting gracefully.")
    sys.exit(42)

signal.signal(signal.SIGUSR1, handle_usr1)
print("Waiting for SIGUSR1...")
while True:
    time.sleep(1)
EOF

docker run -d --name custom-sig \
  -v $(pwd)/custom_signal.py:/app/custom_signal.py \
  python:3.11-alpine python /app/custom_signal.py

# Send SIGUSR1 instead of SIGKILL
docker kill --signal SIGUSR1 custom-sig

# Check exit code
docker inspect custom-sig --format='{{.State.ExitCode}}'
# 42  ← Our custom exit code!
```

### Step 7: Clean up

bash

```bash
docker rm -f stubborn stubborn2 custom-sig
rm stubborn.py custom_signal.py
```

---

## The `--signal` Flag: Not Just for Killing

**`docker kill`** is poorly named. It can send **any signal**, not just SIGKILL:

bash

```bash
docker kill --signal SIGHUP my-nginx    # Reload config
docker kill --signal SIGUSR1 my-app     # Custom handler (e.g., reopen logs)
docker kill --signal SIGTERM my-app     # Equivalent to `docker stop` without the wait
```

### Common Production Signals

Table
- **SIGUSR1** (42): ==a POSIX user-defined signal sent to processes to trigger custom actions==, such as initiating log rotation, toggling debugging states, or reloading configurations without terminating the application.

| Signal          | Use Case                                              |
| :-------------- | :---------------------------------------------------- |
| `SIGHUP` (1)    | Reload configuration without restart (nginx, haproxy) |
| `SIGUSR1` (10)  | Reopen log files (after log rotation)                 |
| `SIGUSR2` (12)  | Trigger heap dump or debug snapshot                   |
| `SIGWINCH` (28) | Window size change (terminal apps)                    |
### Real Signal Numbers (Linux x86)

Table

|Signal|Number|Purpose|
|:--|:--|:--|
|`SIGHUP`|1|Hang up / reload config|
|`SIGINT`|2|Ctrl+C|
|`SIGQUIT`|3|Ctrl+\ (core dump)|
|`SIGKILL`|9|Force kill (cannot catch)|
|`SIGUSR1`|**10**|User-defined action #1|
|`SIGSEGV`|11|Segmentation fault|
|`SIGUSR2`|**12**|User-defined action #2|
|`SIGTERM`|15|Graceful termination|
|`SIGSTOP`|19|Pause process|

> ⚠️ **Note:** Signal numbers vary by CPU architecture. On x86_64 Linux, `SIGUSR1` is actually **30**, not 10. Use names (`SIGUSR1`) not numbers in scripts.



---

## Production Deep Dive

### When to Use `docker kill`

Table

| Scenario                       | Action        | Why                                                 |
| :----------------------------- | :------------ | :-------------------------------------------------- |
| Container is completely frozen | `docker kill` | SIGTERM won't reach a deadlocked process            |
| Memory leak consuming all RAM  | `docker kill` | OOM killer might beat you to it, but kill is faster |
| Runaway CPU burning cycles     | `docker kill` | Stop the bleeding, then investigate                 |
| Container ignoring SIGTERM     | `docker kill` | Last resort after `docker stop` timeout             |
| Normal maintenance             | `docker stop` | Always prefer graceful shutdown                     |

### The Hidden Danger: Data Corruption

When you `docker kill` a stateful container:

plain

```plain
Container writing to database file
         │
         ▼
    docker kill
         │
         ▼
    SIGKILL arrives mid-write
         │
         ▼
    File is half-written, index corrupted
         │
         ▼
    Container restarts with --restart always
         │
         ▼
    Database fails to start: "corrupted data file"
```

**Mitigation:** ==التخفيف==

- Use **`docker stop`** for databases, message queues, and anything with disk I/O
- If you must kill, ensure the application uses **journaling** (WAL, transaction logs) that can recover on restart
- Mount volumes with **write barriers** enabled
    

---

## Troubleshooting Scenario

### Scenario: `docker stop` hangs for 10 seconds every time

**Symptoms:**

bash

```bash
time docker stop my-api
# Always takes exactly 10 seconds
```

**Diagnosis:**

bash

```bash
# 1. Check if PID 1 is a shell
docker exec my-api ps

# 2. Check if the app handles SIGTERM
docker kill --signal SIGTERM my-api
# If it doesn't exit, the app ignores SIGTERM

# 3. Inspect the Dockerfile
# Look for: CMD my-app (shell form) or missing signal handler
```

**Resolution:**

- Fix Dockerfile to use exec form: `CMD ["my-app"]`
- Add SIGTERM handler in application code
- As a **temporary workaround**, use `docker kill` but accept the risk
    

---

## Docker Interview Questions

### Junior

> **Q:** What's the difference between `docker stop` and `docker kill`?  
> **A:** `docker stop` sends SIGTERM first, waits for a grace period, then sends SIGKILL. `docker kill` sends SIGKILL immediately by default. `docker stop` is graceful; `docker kill` is forceful.

### Mid-Level

> **Q:** A container has `restart: always` and is in a crash loop. `docker stop` takes 10 seconds and then it restarts. How do you stop it permanently without deleting it?  
> **A:** First, update the restart policy: `docker update --restart no <container>`. Then use `docker kill` to stop it immediately. Without updating the policy, `docker stop` would just trigger the restart policy after the SIGKILL timeout.

### Senior

> **Q:** You need to reload nginx configuration inside a container without dropping active connections. Should you use `docker stop`, `docker kill`, or something else?  
> **A:** Neither. Use `docker kill --signal SIGHUP <container>`. Nginx is designed to catch SIGHUP and reload its configuration while keeping worker processes alive for existing connections. `docker stop` would terminate the master process, and `docker kill` would destroy everything instantly.

---

## Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker kill`|`kubectl delete pod --grace-period=0 --force`|
|`docker kill --signal SIGUSR1`|`kubectl exec pod -- kill -USR1 1`|
|`docker stop`|`kubectl delete pod` (sends SIGTERM, waits `terminationGracePeriodSeconds`)|
|SIGKILL after timeout|kubelet sends SIGKILL after grace period|

### Kubernetes Signal Sending

bash

```bash
# Send SIGTERM to a container (same as kubectl delete)
kubectl exec my-pod -- kill -TERM 1

# Send custom signal for log rotation
kubectl exec my-pod -- kill -USR1 1
```

**Key difference:** In Kubernetes, you don't "kill" a container in isolation — you delete the Pod. The kubelet handles the signal sequence. If you need to send a custom signal to a running container without deleting it, use `kubectl exec` with `kill`.

---

## Flashcards

Table

|Q|A|
|:--|:--|
|What signal does `docker kill` send by default?|SIGKILL (9)|
|Can a process catch or ignore SIGKILL?|No|
|What is the exit code for SIGKILL?|137 (128 + 9)|
|How do you send a custom signal with `docker kill`?|`docker kill --signal SIGUSR1 <container>`|
|What signal does nginx use for config reload?|SIGHUP|
|Why is `docker kill` dangerous for databases?|Mid-write truncation can corrupt data|
|How is `docker kill` different from `docker stop`?|Kill skips SIGTERM and goes straight to SIGKILL|

---

## Mindset Shift

> **`docker kill` is a scalpel ==هو مشرط==, not a hammer.**
> 
> Use it when the patient is already dead (frozen process, runaway resource consumption). Never use it as your default shutdown method. In production, every unclean kill is a potential incident report — corrupted data, hung connections, failed transactions. Treat it like pulling a fire alarm: necessary in emergencies, but disruptive to everything around it.



---
---

# Lesson 11: Pausing and Unpausing a Container

## Three-Level Summary

### ⏱️ 30 Seconds

**`docker pause`** freezes all processes in a container without stopping them. **`docker unpause`** resumes execution. The container stays running but does nothing.

### ⏱️ 5 Minutes

Pausing uses Linux **cgroups freezer** to suspend every process in a container simultaneously. Unlike **`docker stop`**, 
	- no signals are sent — processes are simply frozen in place. 
	- Memory stays allocated, 
	- network connections remain open (but hang), 
	- and file descriptors are preserved. 
This is useful for debugging, consistent snapshots, or temporary resource throttling without the overhead of stop/start cycles.

### ⏱️ 30 Minutes — Full Breakdown

---

## The Core Concept

`docker pause` is like hitting **pause on a video player** — everything stops mid-frame, but nothing is destroyed.

### What Actually Happens

bash

```bash
docker pause my-container
```

1. Docker tells the Linux kernel to **freeze the container's cgroup**
2. The kernel suspends **all processes** in that cgroup simultaneously
3. Processes are frozen in their exact state — mid-calculation, mid-write, mid-request
4. Container status changes to **`Paused`**
5. Memory remains allocated, file handles stay open
    

bash

```bash
docker unpause my-container
```

1. Docker tells the kernel to **thaw ==إلغاء تجميد== the cgroup**
2. All processes resume exactly where they left off
3. Container status returns to **`Up`**
    

---

## Under the Hood: Linux Cgroups Freezer

Docker pause uses the **freezer subsystem** of Linux cgroups v1 (or the equivalent in cgroups v2):

plain

```plain
/sys/fs/cgroup/freezer/docker/<container-id>/
    ├── freezer.state = FROZEN   ← All processes suspended
    └── freezer.state = THAWED   ← All processes running
```

This is **not** sending SIGSTOP to individual processes. It's a **cgroup-level** operation that atomically freezes the entire group.

Table

| Aspect                | `kill -STOP` (per process)         | `docker pause` (cgroup freezer) |
| :-------------------- | :--------------------------------- | :------------------------------ |
| Scope                 | One process                        | All processes in container      |
| Visibility            | Process appears with **`T`** state | Container shows **`Paused`**    |
| Atomicity             | No (one at a time)                 | Yes (all at once)               |
| Parent/child handling | Must manually freeze children      | Automatic                       |
| Docker awareness      | No                                 | Yes (shows in `docker ps`)      |

---

## Analogy

> **Pausing a Container = Freezing a Video Game**
> 
> You're in the middle of a boss fight. You hit **pause**.
> 
> - The game stops mid-animation
> - Your health bar stays where it is
> - The timer stops
> - Nothing is saved, nothing is lost
> - You can resume exactly where you were
>     
> 
> Compare to:
> 
> - **`docker stop`** = Quitting the game (save and exit)
> - **`docker kill`** = Pulling the power cord (lose unsaved progress) 
> - **`docker pause`** = The pause button
>     

---

## Hands-On Lab (~15 Minutes)

### Step 1: Run a container that does work

bash

```bash
docker run -d --name counter alpine sh -c "i=0; while true; do echo \$i; i=\$((i+1)); sleep 1; done"
```

### Step 2: Watch it running

bash

```bash
docker logs -f counter
# 0
# 1
# 2
# 3
# ...
```

### Step 3: Pause it (from another terminal)

bash

```bash
docker pause counter
```

### Step 4: Check status

bash

```bash
docker ps
# STATUS: Up 30 seconds (Paused)
```

Notice the logs **stop** immediately. The counter is frozen at whatever number it reached.

### Step 5: Check the process state inside

bash

```bash
docker exec counter ps
# All processes show state codes:
# S = sleeping, but when paused they show as frozen (kernel-level)
```

### Step 6: Unpause and watch it resume

bash

```bash
docker unpause counter
```

Back in the logs terminal, counting resumes from where it left off:

plain

```plain
# 23
# 24
# 25
```

**No numbers were skipped.** It was truly frozen in time.

### Step 7: Compare with stop/start

bash

```bash
# Stop and start — the loop restarts from 0
docker stop counter
docker start counter
docker logs -f counter
# 0
# 1
# 2
# ... (restarted, not resumed)

# Pause/unpause — the loop continues
docker pause counter
docker unpause counter
docker logs -f counter
# 45
# 46
# 47
# ... (resumed from where it left off)
```

### Step 8: Clean up

bash

```bash
docker rm -f counter
```

---

## What Happens to Resources During Pause?

Table

|Resource|State During Pause|Notes|
|:--|:--|:--|
|**CPU**|0% usage|Processes are frozen|
|**Memory**|Still allocated|Not freed|
|**Network connections**|Open but hanging|Packets queue; timeouts may occur on remote side|
|**File descriptors**|Preserved|Open files stay open|
|**Volumes/bind mounts**|Active|Writes from host can still occur|
|**Timers**|Frozen|`time.sleep()`, `setTimeout()` resume where they left off|

---

## Production Use Cases

Table

|Use Case|Why Pause?|
|:--|:--|
|**Consistent filesystem snapshot**|Freeze container, snapshot volume, resume — no partial writes|
|**Debugging a race condition**|Pause at the exact moment of failure to inspect state|
|**Resource contention relief**|Temporarily freeze non-critical containers during peak load|
|**Hot migration prep**|Pause, copy memory state, resume on new host|
|**Database backup**|Pause app container (not DB!) to ensure consistent app state|

### What NOT to Use It For

Table

|Bad Use Case|Why|
|:--|:--|
|Long-term "shutdown"|Memory is still allocated; it's not free|
|Replacing `docker stop`|Connections hang, clients timeout|
|Load balancing|Paused containers still appear "Up" to naive health checks|

---

## Troubleshooting Scenario

### Scenario: Paused container causes 502 errors

**Symptoms==أعراض==:**

- Load balancer reports backend as healthy
- Requests to container timeout or hang
- `docker ps` shows `Up (Paused)`
    

**Root Cause:** The container is paused but the load balancer's health check hasn't detected it because:

- TCP health checks might still succeed (port is open)
- The container process isn't dead, just frozen
    

**Diagnosis:**

bash

```bash
docker ps --filter status=paused
# Shows all paused containers

docker inspect <container> --format='{{.State.Paused}}'
# true
```

**Resolution:**

bash

```bash
docker unpause <container>
# Or remove from load balancer pool before pausing
```

**Prevention:** Don't pause production containers behind a load balancer. Use `docker stop` or drain connections first.

---

## Docker Interview Questions

### Junior

> **Q:** What's the difference between `docker pause` and `docker stop`?  
> **A:** `docker pause` freezes all processes in place without sending signals — they resume exactly where they left off. `docker stop` sends SIGTERM, terminates the process, and on restart the application begins fresh.

### Mid-Level

> **Q:** You need to take a consistent snapshot of a container's filesystem. Should you use `docker pause`, `docker stop`, or `docker commit`?  
> **A:** Use `docker pause` first to freeze the container and prevent partial writes during the snapshot, then snapshot the volume, then `docker unpause`. `docker stop` would terminate the app, and `docker commit` creates a new image but doesn't guarantee filesystem consistency if the app is mid-write.

### Senior

> **Q:** How does `docker pause` interact with network connections and what risks does it introduce in a microservices architecture?  
> **A:** Paused containers maintain open TCP connections, but no packets are processed. This causes request queuing on the client side, potential TCP retransmissions, and eventually timeouts. In microservices, a paused container can cascade failures — upstream services exhaust connection pools waiting for responses. Never pause containers in active load-balanced pools. Use circuit breakers and proper health checks that detect unresponsiveness, not just process existence.

---

## Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker pause`|**No direct equivalent**|
|Cgroups freezer|Pod-level freeze via `crictl` or kubelet debug (not standard API)|

Kubernetes does **not** have a `kubectl pause` command. The closest concepts:

Table

|Feature|What It Does|
|:--|:--|
|`kubectl debug`|Creates an ephemeral debug container alongside the target|
|`kubectl drain --ignore-daemonsets`|Evicts pods from a node (not pause)|
|`crictl pause <container-id>`|Direct container runtime pause (bypasses Kubernetes)|

**Important:** Pausing a container directly via `crictl` while Kubernetes manages it can confuse the kubelet's state tracking. Don't do this in production.

---

## Flashcards

Table

|Q|A|
|:--|:--|
|What Linux feature does `docker pause` use?|Cgroups freezer subsystem|
|Are signals sent during `docker pause`?|No|
|Does memory get freed during pause?|No, memory stays allocated|
|What happens to network connections?|They remain open but hang (no processing)|
|How do you resume a paused container?|`docker unpause <container>`|
|What's the container status when paused?|`Up (Paused)`|
|Can you exec into a paused container?|No|
|What's the difference from `kill -STOP`?|`docker pause` freezes the entire cgroup atomically; `kill -STOP` is per-process|

---

## Mindset Shift

> **`docker pause` is a scalpel for specific surgical operations ==هو مشرط لإجراء عمليات جراحية محددة== — not a hammer for general control.**
> 
> It preserves exact process state for debugging, snapshots, and migrations. But it introduces silent failures in networked applications because the container looks alive to health checks while being completely unresponsive. Use it sparingly, understand the network implications, and never pause containers that are actively serving traffic.


---
---

# Chapter 5 — Lesson 12: Cleaning Up Containers and Images

## Three-Level Summary

### ⏱️ 30 Seconds

Docker provides **`docker rm`**, **`docker rmi`**, **`docker prune`**, and **`docker system df`** to 
	- remove stopped containers, 
	- unused images,
	- dangling layers, 
	- networks, 
	- and volumes — reclaiming disk space and reducing clutter.

### ⏱️ 5 Minutes

Over time, Docker accumulates stopped containers, untagged images, unused networks, and orphaned volumes. This consumes disk space (often in `/var/lib/docker`) and slows operations.
	- **`docker system df`** shows usage by category.
	- **`docker container prune`** removes stopped containers.
	- **`docker image prune`** removes *dangling* images.
	- **`docker system prune`** removes containers, networks, and images not associated with a running container.
	- **`docker volume prune`** removes *unused* volumes — the most dangerous because it deletes persistent data.
Understanding what is "*dangling*" vs. "*unused*" prevents accidental deletion of needed artifacts.

### ⏱️ 30 Minutes — Full Breakdown

---

## The Core Concept

Docker is **not self-cleaning**. 
Every **`docker run`** that exits leaves a container record. 
Every **`docker build`** creates new image layers. 
Every **`docker network create`** and anonymous  volume ==مجلد مجهول== adds state. 
Over weeks, this accumulates into **Docker disk bloat**.

### What Accumulates

Table

|Artifact|Source|Risk If Deleted|
|:--|:--|:--|
|**Stopped containers**|`docker run` exits, `docker stop`|Low — usually safe|
|**Dangling images**|Failed builds, rebuilt tags|Low — no tag, no container uses them|
|**Unused images**|Old versions, pulled but not running|Medium — might be needed for rollback|
|**Unused networks**|`docker network create`, Compose|Low — easy to recreate|
|**Unused volumes**|Anonymous volumes, old DB data|**High** — contains persistent data|

### What Is a "Dangling" Image?

#### One-Sentence Definition

> A **dangling image** is an image that has **no tag** and **no container** (running or stopped) references it. It exists in Docker's storage but is unreachable by name.

---

#### How Dangling Images Are Created

##### Scenario 1: Rebuilding with the Same Tag

bash

```bash
# Build version 1
docker build -t my-app:1.0 .

# Later, rebuild with the same tag
docker build -t my-app:1.0 .
```

What happens to the **old** image?

plain

```plain
Before rebuild:
my-app:1.0 → image-id-abc123

After rebuild:
my-app:1.0 → image-id-def456   (new)
<none>:<none> → image-id-abc123   (old, now dangling)
```

The old image lost its tag. No container uses it. It's **dangling**.

---

##### Scenario 2: Untagging Manually

bash

```bash
docker rmi my-app:1.0
# But a container was built from it and still exists (stopped)
# Docker refuses to delete the image because it's referenced

# Now remove the container
docker rm my-container

# The image is still there but has no tag → dangling
```

---

#### How to See Them

bash

```bash
docker images -f dangling=true
```

Output:

plain

```plain
REPOSITORY    TAG       IMAGE ID       CREATED         SIZE
<none>        <none>    abc123def456   2 weeks ago     245MB
<none>        <none>    789ghi012jkl   3 days ago      1.2GB
```

The `<none>:<none>` is the telltale sign.

---

#### Dangling vs. Unused

Table

| |Dangling|Unused|
|:--|:--|:--|
|**Has a tag?**|❌ No (`<none>:<none>`)|✅ Yes (`my-app:1.0`)|
|**Referenced by container?**|❌ No|❌ No|
|**Safe to delete?**|✅ Almost always|⚠️ Maybe — could be needed for rollback|
|**Created by**|Rebuilds, failed builds|Old versions, pulled but never run|

bash

```bash
# Dangling only
docker image prune

# Dangling + unused (much more aggressive)
docker image prune -a
```

---

#### Analogy

> **Dangling Image = A Lost Key with No Label**
> 
> You find a key in a drawer. It doesn't have a tag saying "front door" or "office." It's not attached to any keychain you're using. You don't know what it opens.
> 
> It's probably safe to throw away — but you can't be 100% sure.
> 
> Compare to **unused image** = A labeled key for your old apartment. You don't live there anymore, but you might need it if you forget something inside.

---

#### Quick Demo

bash

```bash
# Create a dangling image
mkdir /tmp/dangle && cd /tmp/dangle

cat << 'EOF' > Dockerfile
FROM alpine
RUN echo "build 1"
EOF

docker build -t dangle-test .
# Image: dangle-test:latest

# Now rebuild with different content
cat << 'EOF' > Dockerfile
FROM alpine
RUN echo "build 2"
EOF

docker build -t dangle-test .
# The old "build 1" image is now <none>:<none>

# See it
docker images -f dangling=true
# REPOSITORY    TAG       IMAGE ID       CREATED         SIZE
# <none>        <none>    abc123...      1 minute ago    7.73MB

# Clean it up
docker image prune
# WARNING! This will remove all dangling images.
# Are you sure you want to continue? [y/N] y

# Verify
docker images -f dangling=true
# (empty)

# Cleanup
cd && rm -rf /tmp/dangle
docker rmi dangle-test
```

---

#### Why They Matter

Table

| Problem                                             | Cause                                          |
| :-------------------------------------------------- | :--------------------------------------------- |
| Disk space slowly disappearing                      | Dangling images accumulate after every rebuild |
| `docker system df` shows high " ==قابل للاسترداد==" | Mostly dangling images and build cache         |
| Slow `docker images` output                         | Too many untagged layers                       |

---

## Summary

Table

|Term|Meaning|Safe to Delete?|
|:--|:--|:--|
|**Dangling**|No tag, no container references it|✅ Yes|
|**Unused**|Has a tag, but no container uses it|⚠️ Maybe|
|**Active**|Has a tag and a running container uses it|❌ No|

---

---

## The Cleanup Commands

### `docker rm` — Remove One or More Containers

bash

```bash
# Remove a stopped container
docker rm my-container

# Remove a running container (force)
docker rm -f my-container

# Remove multiple
docker rm container1 container2 container3

# Remove all stopped containers
docker rm $(docker ps -aq -f status=exited)
```

### `docker rmi` — Remove One or More Images

bash

```bash
# Remove an image
docker rmi nginx:alpine

# Force remove (even if used by stopped containers)
docker rmi -f nginx:alpine

# Remove all unused images
docker rmi $(docker images -q -f dangling=true)
```

### `docker system df` — Disk Usage Audit

bash

```bash
docker system df
```

Example output:

plain

```plain
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          15        5         4.234GB   2.891GB (68%)
Containers      8         3         1.2GB     1.2GB (100%)
Local Volumes   12        4         45.6GB    32.1GB (70%)
Build Cache     25        0         890MB     890MB (100%)
```

>  **What It Means**
> **RECLAIMABLE** = The amount of disk space you could recover by removing unused artifacts **without affecting running containers**.

>  **How RECLAIMABLE Is Calculated Per Category**
>  **Images**
>
>plain

>```plain
>TOTAL: 15 images
>ACTIVE: 5 images (used by running containers)
>RECLAIMABLE: 10 images (the other 10 are unused/dangling)
>```
>The 2.891GB is the sum of image layers that are **not referenced by any running container**. These would be removed by:
>
>bash
>
>```bash
>docker image prune -a   # Removes ALL unused images
>```

> **Containers**
>
>plain
>
>```plain
>TOTAL: 8 containers
>ACTIVE: 3 running
>RECLAIMABLE: 5 stopped containers = 1.2GB (100%)
>```
>
>Why **100%**? Because stopped containers don't need to persist anything. Their read/write layers are just sitting there. You can remove them:
>
>bash
>
>```bash
>docker container prune   # Removes all stopped containers
>```


> **Local Volumes**
>
>plain
>
>```plain
>TOTAL: 12 volumes
>ACTIVE: 4 mounted by running containers
>RECLAIMABLE: 8 unused volumes = 32.1GB (70%)
>```
>
>The 8 volumes not attached to running containers are considered reclaimable. But **be careful** — they might contain data you want to keep even if not currently mounted:
>
>bash
>
>```bash
>docker volume prune   # DANGEROUS — deletes data!
>```



> Build Cache
>
>plain
>
>```plain
>TOTAL: 25 cache entries
>ACTIVE: 0
>RECLAIMABLE: 890MB (100%)
>```
>
>Build cache is always 100% reclaimable because it's purely for performance. If you delete it, builds just get slower — nothing breaks:
>
>bash
>
>```bash
>docker builder prune
>```

---

### `docker system prune` — The Nuclear Option

bash

```bash
# Remove stopped containers, dangling images, unused networks, build cache
docker system prune

# Add volumes (DANGEROUS — deletes data)
docker system prune --volumes

# Add all unused images (not just dangling)
docker system prune -a

# Skip confirmation
docker system prune -f
```

### `docker volume prune` — The Dangerous One

bash

```bash
# Remove ALL volumes not mounted by a running container
docker volume prune

# This deletes DATABASE DATA, uploaded files, caches
# ALWAYS check first: docker volume ls
```

---

## Dangling vs. Unused

Table

|Term|Definition|Example|
|:--|:--|:--|
|**Dangling**|Image with no tag, no container references|`<none>:<none>` from a failed rebuild|
|**Unused**|Image with a tag, but no running container uses it|`postgres:14` when you're only running `postgres:15`|

bash

```bash
# Dangling only
docker image prune

# Unused + dangling
docker image prune -a
```

---

## Analogy

> **Docker Cleanup = Cleaning a Workshop**
> 
> - **Stopped containers** = Empty boxes you finished using. Safe to throw away.
>     
> - **Dangling images** = Scrap wood with no label. Probably safe to discard.
>     
> - **Unused images** = Old tools on the shelf. You might need them, but probably not.
>     
> - **Unused volumes** = **The filing cabinet with client records.** Do not throw away unless you are 100% sure.
>     
> 
> `docker system prune --volumes` is like telling someone to "burn everything in the workshop that isn't actively being held." The filing cabinet burns too.

---

## Hands-On Lab (~20 Minutes)

### Step 1: Audit current state

bash

```bash
docker system df
# Note the numbers
```

### Step 2: Create clutter

bash

```bash
# Run and leave stopped containers
docker run --name temp-1 alpine echo "hello"
docker run --name temp-2 alpine echo "world"

# Build a dangling image
mkdir -p /tmp/dangle-test && cd /tmp/dangle-test
cat << 'EOF' > Dockerfile
FROM alpine
RUN echo "build 1"
EOF
docker build -t dangle-test .
# Now change the Dockerfile and rebuild
echo 'RUN echo "build 2"' >> Dockerfile
docker build -t dangle-test .
# The old "build 1" layer is now dangling

# Create an anonymous volume
docker run -v /data --name vol-test alpine touch /data/file.txt
docker rm vol-test
```

### Step 3: Inspect the mess

bash

```bash
docker ps -a
# Shows temp-1, temp-2 stopped

docker images -f dangling=true
# Shows the untagged old layer

docker volume ls
# Shows the anonymous volume
```

### Step 4: Safe cleanup — containers only

bash

```bash
docker container prune
# Confirm: removes temp-1, temp-2
```

### Step 5: Safe cleanup — dangling images

bash

```bash
docker image prune
# Removes the untagged build 1 layer
```

### Step 6: Check what `system prune` would remove

bash

```bash
docker system prune --dry-run
# (Note: --dry-run may not be available in all versions)
# Alternative: just run without -f and read the list carefully
docker system prune
# It will ask for confirmation
```

### Step 7: The dangerous one — inspect before pruning volumes

bash

```bash
# See all volumes
docker volume ls

# Inspect a volume before deleting
docker volume inspect <volume_name>

# Only remove specific unused volumes
docker volume rm <specific_volume_name>

# NEVER run this blindly in production:
# docker volume prune
```

### Step 8: Clean up lab artifacts

bash

```bash
docker rmi dangle-test
docker volume prune -f   # Only if you're sure lab data is all that's left
rm -rf /tmp/dangle-test
```

---

## Production Deep Dive

### Automated Cleanup Strategies

Table

|Strategy|Implementation|Risk|
|:--|:--|:--|
|**Cron + `docker system prune -f`**|`0 2 * * * docker system prune -f`|Medium — may delete needed images during deployments|
|**CI/CD pipeline cleanup**|Post-deploy: remove old app versions|Low — controlled, scoped|
|**Retention labels**|Tag images with `build-date`, prune older than N days|Low — explicit policy|
|**Never auto-prune volumes**|Manual volume management only|—|

### Docker Build Cache

BuildKit caches layers aggressively. Over time, this cache grows large.

bash

```bash
# See build cache
docker system df

# Prune build cache only
docker builder prune

# Prune cache older than 24h
docker builder prune --filter type=exec.cachemount --keep-storage 10GB
```

### Log Rotation (Related Cleanup)

Containers can fill disk with logs:

bash

```bash
# Check container log size
docker inspect <container> --format='{{.LogPath}}'
ls -lh /var/lib/docker/containers/<container-id>/*-json.log

# Limit log size in Compose or run:
docker run --log-opt max-size=10m --log-opt max-file=3 my-image
```

---

## Troubleshooting Scenario

### Scenario: "No space left on device" but `df -h` shows plenty

**Symptoms:**

bash

```bash
docker pull my-image
# Error: no space left on device
```

**Diagnosis:**

bash

```bash
# Check Docker's disk usage
docker system df

# Check actual filesystem
df -h /var/lib/docker

# Check inode usage (often the real culprit)
df -i /var/lib/docker
```

**Root Cause:** Docker's storage driver (often `overlay2`) may have hit inode limits or thin-pool limits, even if the volume has free space.

**Resolution:**

bash

```bash
# Aggressive cleanup
docker system prune -a --volumes

# If still full, check for large container logs
du -sh /var/lib/docker/containers/*/*-json.log

# Truncate logs (nuclear option for logs only)
sudo sh -c 'truncate -s 0 /var/lib/docker/containers/*/*-json.log'
```

---

## Docker Interview Questions

### Junior

> **Q:** What's the difference between `docker rm` and `docker rmi`?  
> **A:** `docker rm` removes **containers** (runtime instances). `docker rmi` removes **images** (blueprints/templates). You can't remove an image while a container (even stopped) references it.

### Mid-Level

> **Q:** You ran `docker system prune` and accidentally deleted an image you needed. How do you recover?  
> **A:** If the image was pushed to a registry, pull it again. If it was only local and never pushed, it's gone — Docker prune is destructive. This is why production workflows should always push images to a registry before cleanup. For prevention, use `docker system prune --filter "label!=keep"` or registry-based retention policies.

### Senior

> **Q:** A production server's `/var/lib/docker` is consuming 90% of disk. How do you safely investigate and clean it without affecting running services?  
> **A:** (1) `docker system df` to categorize usage. (2) `docker ps -a` to identify stopped containers for removal. (3) `docker images` to find old, untagged images. (4) Check container log sizes with `du` on `/var/lib/docker/containers`. (5) Never prune volumes without inspecting them first — check `docker volume ls` and `docker volume inspect`. (6) For build cache, use `docker builder prune` instead of full system prune. (7) Always run without `-f` first to review what will be deleted.

---

## Kubernetes Bridge

Table

|Docker|Kubernetes|
|:--|:--|
|`docker system df`|`kubectl describe node` (shows disk pressure)|
|`docker image prune`|Not direct — use kubelet GC or registry cleanup|
|`docker volume prune`|Not direct — PersistentVolumes are managed separately|
|`docker system prune`|Not applicable — cluster-level node cleanup|

### Kubernetes Node Disk Pressure

When a Kubernetes node runs low on disk, the kubelet triggers **evictions**:

bash

```bash
kubectl describe node <node>
# Look for: disk pressure, image garbage collection
```

The kubelet automatically:

- Removes unused images when disk hits 85% (`image-gc-high-threshold`)
    
- Stops removing at 80% (`image-gc-low-threshold`)
    

This is Kubernetes' equivalent of `docker image prune`, but automated.

---

## Flashcards

Table

| Q                                                         | A                                                                                         |
| :-------------------------------------------------------- | :---------------------------------------------------------------------------------------- |
| What removes stopped containers?                          | `docker container prune` or `docker rm`                                                   |
| What removes untagged images?                             | `docker image prune`                                                                      |
| What removes everything (containers, networks, images)?   | `docker system prune`                                                                     |
| What's the most dangerous prune command?                  | `docker volume prune` (deletes persistent data)                                           |
| What's the difference between dangling and unused images? | - Dangling = no tag, no reference; <br>- Unused = tagged but no running container uses it |
| How do you see Docker disk usage?                         | `docker system df`                                                                        |
| Can you recover a pruned local image?                     | No, unless it was pushed to a registry                                                    |
| What exit code does a container have after `docker rm`?   | The container no longer exists — no exit code                                             |

---

## Mindset Shift

> **"Docker cleanup is not housekeeping — it's capacity management."**
> 
> In production, uncontrolled Docker growth causes deployment failures, node evictions, and slow builds. Treat cleanup as infrastructure policy: automate container pruning, monitor image retention, version your images in a registry, and **never automate volume pruning**. Volumes are your data — they outlive containers. Deleting them should require a human decision and a backup verification.

---
---

# Lesson 13: Windows Containers

## Three-Level Summary

### ⏱️ 30 Seconds

Windows Containers run on Windows hosts using either **process isolation** (shares the host kernel, like Linux containers) or **Hyper-V isolation** (runs in a lightweight VM). They use Windows-specific base images like `nanoserver` or `servercore` instead of Alpine/Debian.

### ⏱️ 5 Minutes

Unlike Linux containers which share the host kernel, Windows containers have two runtime modes. **Process isolation** containers share the Windows host kernel (fast, lightweight, but requires matching host/container version). **Hyper-V isolation** containers run inside a lightweight utility VM with their own kernel (slower, more resource overhead, but better security isolation and version flexibility). Windows containers use different base images (`mcr.microsoft.com/windows/nanoserver`, `servercore`) and support Windows-specific APIs, PowerShell, and .NET Framework apps. They are fundamentally incompatible with Linux containers — you cannot run a Windows container on a Linux host or vice versa without an emulator or VM.

### ⏱️ 30 Minutes — Full Breakdown

---

## The Core Concept

Windows containers exist because not all workloads can run on Linux. Legacy .NET Framework apps, Windows-specific services, and PowerShell-based tooling require a Windows environment.

### Two Isolation Modes

Table

|Mode|How It Works|Kernel|Performance|Use Case|
|:--|:--|:--|:--|:--|
|**Process Isolation**|Container processes run directly on host OS|Shares host kernel|Fast, lightweight|Same-version hosts, dev environments|
|**Hyper-V Isolation**|Container runs inside a lightweight VM|Own kernel per container|Slower, more RAM/CPU|Mixed versions, untrusted workloads, production hardening|

### Process Isolation (Default on Windows Server)

bash

```bash
docker run -d --isolation process mcr.microsoft.com/windows/servercore:ltsc2022
```

- Container processes visible on host via `taskmgr` or `Get-Process`
    
- No VM layer overhead
    
- **Requirement:** Container base image must match host OS version exactly (e.g., Windows Server 2022 host → 2022 container)
    
- **Risk:** Less isolation — kernel exploit in container = host compromise
    

### Hyper-V Isolation (Default on Windows 10/11)

bash

```bash
docker run -d --isolation hyperv mcr.microsoft.com/windows/servercore:ltsc2022
```

- Each container gets its own lightweight VM
    
- Host kernel is protected from container
    
- Can run older/newer container versions on the host
    
- **Tradeoff:** Slower startup, more memory (~100MB+ overhead per container)
    

---

## Windows Base Images

Table

|Image|Size|Contains|Use For|
|:--|:--|:--|:--|
|**Nano Server**|~100MB|Minimal Windows API, no PowerShell, no GUI|Modern .NET Core/.NET 5+ apps, microservices|
|**Server Core**|~2GB|PowerShell, WMI, .NET Framework, more APIs|Legacy .NET Framework apps, PowerShell scripts, admin tools|
|**Windows (full)**|~5GB+|Full Windows API, including GUI components|IIS with legacy dependencies, full framework apps|

dockerfile

```dockerfile
# Modern .NET app → Nano Server
FROM mcr.microsoft.com/dotnet/aspnet:8.0-nanoserver-ltsc2022 AS runtime
WORKDIR /app
COPY --from=build /app .
ENTRYPOINT ["dotnet", "MyApp.dll"]

# Legacy .NET Framework → Server Core
FROM mcr.microsoft.com/dotnet/framework/aspnet:4.8-windowsservercore-ltsc2022
COPY . /inetpub/wwwroot
```

---

## Linux vs. Windows Containers: Key Differences

Table

|Aspect|Linux Containers|Windows Containers|
|:--|:--|:--|
|**Kernel sharing**|Yes (host kernel)|Optional (process) or No (Hyper-V)|
|**Image size**|Alpine: ~5MB|Nano Server: ~100MB|
|**Shell**|`sh`, `bash`|`cmd`, `powershell`|
|**Package manager**|`apt`, `apk`, `yum`|`powershell` / manual install|
|**User model**|UID/GID|Windows Security Identifiers (SIDs)|
|**File system**|ext4/overlayfs|NTFS|
|**Networking**|Bridge, host, overlay|NAT, transparent, overlay|
|**Signal handling**|POSIX signals|Windows events (limited)|
|**Docker Desktop switch**|Default mode|Requires explicit switch to Windows containers|

---

## The Docker Desktop Switch

On Windows with Docker Desktop, you **must choose** your container mode:

powershell

```powershell
# Switch to Windows containers
& $Env:ProgramFiles\Docker\Docker\DockerCli.exe -SwitchDaemon

# Switch to Linux containers (default)
& $Env:ProgramFiles\Docker\Docker\DockerCli.exe -SwitchDaemon
```

You **cannot run both simultaneously** without Docker Desktop's WSL2 backend (which runs Linux containers inside WSL2 while Windows containers use the Windows host).

---

## Analogy

> **Linux Containers = Electric Cars**
> 
> - Lightweight, efficient, purpose-built
>     
> - One engine design shared by all
>     
> - The future direction of the industry
>     
> 
> **Windows Containers = Hybrid Trucks**
> 
> - Heavier, but necessary for specific jobs
>     
> - Can run in "direct drive" (process) or "generator mode" (Hyper-V)
>     
> - Needed when you have to haul legacy cargo (.NET Framework, Windows APIs)
>     

---

## Hands-On Lab (~20 Minutes, Windows Required)

### Step 1: Check your Windows container mode

powershell

```powershell
docker info --format '{{ .Isolation }}'
# Output: hyperv or process
```

### Step 2: Pull a Nano Server image

powershell

```powershell
docker pull mcr.microsoft.com/windows/nanoserver:ltsc2022
```

### Step 3: Run a simple command

powershell

```powershell
docker run mcr.microsoft.com/windows/nanoserver:ltsc2022 cmd /c echo Hello from Windows Container
```

### Step 4: Compare process vs Hyper-V isolation

powershell

```powershell
# Process isolation (if supported on your host)
docker run -d --isolation process --name proc-mode mcr.microsoft.com/windows/servercore:ltsc2022 ping -t localhost

# Hyper-V isolation
docker run -d --isolation hyperv --name hyperv-mode mcr.microsoft.com/windows/servercore:ltsc2022 ping -t localhost

# Check host processes (process mode shows on host)
Get-Process | Where-Object {$_.ProcessName -like "*ping*"}
# You'll see the ping from process isolation, but NOT from hyperv-mode
```

### Step 5: Inspect a Windows container

powershell

```powershell
docker inspect proc-mode --format '{{ .HostConfig.Isolation }}'
# process

docker inspect hyperv-mode --format '{{ .HostConfig.Isolation }}'
# hyperv
```

### Step 6: Build a simple Windows Dockerfile

powershell

```powershell
# Create Dockerfile
@"
FROM mcr.microsoft.com/windows/nanoserver:ltsc2022
USER ContainerAdministrator
RUN echo Windows Container Built > C:\built.txt
CMD ["cmd", "/c", "type C:\built.txt"]
"@ | Out-File -FilePath Dockerfile -Encoding ascii

docker build -t windows-lab .
docker run windows-lab
```

### Step 7: Clean up

powershell

```powershell
docker rm -f proc-mode hyperv-mode
docker rmi windows-lab
```

---

## Production Deep Dive

### When to Use Windows Containers

Table

|Scenario|Recommendation|
|:--|:--|
|Legacy .NET Framework 4.x app|Windows Container (Server Core)|
|Modern .NET Core / .NET 5+ app|Prefer Linux container; use Windows only if required|
|Windows-specific APIs (WMI, COM)|Windows Container|
|PowerShell-based CI/CD|Windows Container (Server Core)|
|Mixed Linux/Windows cluster|Use Kubernetes with node selectors / taints|

### Version Compatibility Matrix

Table

|Host OS|Process Isolation|Hyper-V Isolation|
|:--|:--|:--|
|Windows Server 2022|Windows Server 2022 containers|Any Windows container|
|Windows Server 2019|Windows Server 2019 containers|Any Windows container|
|Windows 11|Windows 11 containers only|Any Windows container|
|Windows 10|Windows 10 containers only|Any Windows container|

**Process isolation requires matching versions.** Hyper-V isolation is more flexible.

### Security Considerations

Table

|Mode|Container Escape Risk|Recommendation|
|:--|:--|:--|
|Process Isolation|**Higher** — shares kernel|Use only for trusted workloads on same-version hosts|
|Hyper-V Isolation|**Lower** — VM boundary|Use for multi-tenant, untrusted, or mixed-version environments|

---

## Docker Interview Questions

### Junior

> **Q:** Can you run a Windows container on a Linux host?  
> **A:** No. Windows containers require a Windows kernel and Windows APIs. Linux hosts can only run Linux containers natively. You would need a Windows VM on the Linux host to run Windows containers.

### Mid-Level

> **Q:** What's the difference between process isolation and Hyper-V isolation for Windows containers?  
> **A:** Process isolation shares the host Windows kernel, similar to Linux containers. It's fast but requires matching host/container versions and offers less security isolation. Hyper-V isolation runs each container in a lightweight VM with its own kernel. It's slower but provides stronger isolation and supports mixed OS versions.

### Senior

> **Q:** Your organization runs both Linux and Windows workloads. How do you architect a Kubernetes cluster to support both?  
> **A:** I would use a **mixed-node cluster** with node labels and taints: Linux nodes labeled `os=linux`, Windows nodes labeled `os=windows`. Deployments use `nodeSelector` to schedule pods on the correct OS. Windows nodes run Windows containers with Hyper-V isolation for security. I would also consider containerizing Windows workloads on Linux where possible (e.g., .NET Core apps on Linux) to reduce complexity, reserving Windows containers only for legacy dependencies.

---

## Kubernetes Bridge

Table

|Docker Concept|Kubernetes Equivalent|
|:--|:--|
|Windows containers|Windows node pools with `nodeSelector: kubernetes.io/os: windows`|
|Process isolation|Default on Windows Server nodes|
|Hyper-V isolation|Configured via runtime class or annotations|
|Nano Server|Smaller Windows container images = faster pull/startup|

### Kubernetes Windows Pod Example

yaml

```yaml
apiVersion: v1
kind: Pod
spec:
  nodeSelector:
    kubernetes.io/os: windows
  containers:
    - name: windows-app
      image: mcr.microsoft.com/windows/servercore:ltsc2022
      command: ["powershell", "-Command"]
      args: ["while ($true) { Start-Sleep -Seconds 10 }"]
```

**Key requirement:** The cluster must have Windows nodes registered, and the CNI plugin must support Windows networking (e.g., Flannel, Calico).

---

## Flashcards

Table

|Q|A|
|:--|:--|
|What are the two Windows container isolation modes?|Process isolation and Hyper-V isolation|
|Which mode shares the host kernel?|Process isolation|
|Which mode runs in a lightweight VM?|Hyper-V isolation|
|What is the smallest Windows base image?|Nano Server (~100MB)|
|What image would you use for .NET Framework 4.x apps?|Server Core|
|Can Linux containers run on Windows?|Only via WSL2 or Linux VM — not natively on Windows kernel|
|What is the Windows equivalent of `docker stop` signal handling?|Limited — Windows uses events rather than POSIX signals|
|How do you switch Docker Desktop to Windows containers?|DockerCli.exe -SwitchDaemon|

---

## Mindset Shift

> **"Windows containers are a bridge, not a destination."**
> 
> They exist to containerize legacy Windows workloads that cannot be ported to Linux. Every new project should target Linux containers if possible — smaller images, faster startup, better ecosystem, cheaper cloud costs. Use Windows containers strategically: for legacy .NET Framework, Windows-specific APIs, or organizational constraints. Treat them as technical debt to be minimized, not as a default platform choice.



---
----

# Lesson 14: Wrap-Up

## Three-Level Summary

### ⏱️ 30 Seconds

Chapter 5 covered the complete container lifecycle: creating, configuring, running, pausing, stopping, killing, and cleaning up containers — plus the Linux internals (namespaces, cgroups, signals) that make it all work.

### ⏱️ 5 Minutes

We moved from basic commands (`docker run`, `docker stop`) to production realities: how PID 1 affects signal handling, why `exec` form matters in Dockerfiles, the difference between graceful and forceful termination, and how to safely manage Docker disk usage. We learned that containers are not VMs — they are processes wrapped in namespaces and cgroups, and treating them as such is essential for reliable operations.

### ⏱️ 30 Minutes — Full Chapter Retrospective

---

## What We Covered (The Arc of Chapter 5)

Table

|Lesson|Concept|Why It Matters|
|:--|:--|:--|
|**1**|What are containers?|OS-level virtualization, kernel sharing|
|**2**|History|chroot → jails → LXC → Docker|
|**3**|Creating|`docker create` vs `docker run`, naming, labels|
|**4**|Basic config|Env vars, hostname, DNS, networking modes|
|**5**|Storage|Bind mounts, volumes, tmpfs, persistence|
|**6**|Resource quotas|CPU, memory, cgroups, OOM behavior|
|**7**|Starting|Foreground vs. background, attaching|
|**8**|Auto-restart|Policies: `always`, `unless-stopped`, `on-failure`|
|**9**|Stopping|SIGTERM, grace period, PID 1 problem|
|**10**|Killing|SIGKILL, `--signal`, custom signals|
|**11**|Pausing|Cgroups freezer, atomic process suspension|
|**12**|Cleanup|`prune`, dangling images, volume dangers|
|**13**|Windows containers|Process vs. Hyper-V isolation, Nano Server|

---

## The Connecting Threads

### Thread 1: The Container Is a Process

Every lesson reinforces this:

- **Lesson 1**: Containers share the host kernel
    
- **Lesson 6**: Cgroups limit process resources
    
- **Lesson 9-10**: Signals go to PID 1 (the process)
    
- **Lesson 11**: Cgroups freezer suspends the process tree
    

**Mindset:** Stop thinking "mini-VM." Start thinking "wrapped process."

### Thread 2: Signals Are the Lifecycle API

Docker controls containers through signals:

- `docker stop` → SIGTERM → graceful shutdown
    
- `docker kill` → SIGKILL (or custom) → immediate termination
    
- `docker pause` → cgroup freezer → no signals, just suspension
    

**Key insight:** Your application's signal handling determines whether `docker stop` is a 0.5-second operation or a 10-second timeout followed by a crash.

### Thread 3: State vs. Data

- **Containers are ephemeral** (Lessons 9-12)
    
- **Data must be intentional** (Lesson 5)
    
- **Volumes outlive containers** (Lesson 12 warning)
    

**Rule:** If you can't `docker rm` it without losing sleep, you haven't separated state from compute.

### Thread 4: Production Defaults

- Use `unless-stopped` instead of `always` (Lesson 8)
    
- Use `exec` form `CMD` (Lesson 9)
    
- Handle SIGTERM in your app (Lesson 9)
    
- Never auto-prune volumes (Lesson 12)
    
- Prefer Linux containers unless Windows is required (Lesson 13)
    

---

## The Big Picture: Container Lifecycle State Machine

plain

```plain
CREATED
   │
   ▼ docker start / docker run
RUNNING ◄──────────────────┐
   │                        │
   │ docker pause           │ docker restart
   ▼                        │
PAUSED                     │
   │                        │
   │ docker unpause         │
   └────────────────────────┘
   │
   │ docker stop → SIGTERM → SIGKILL
   ▼
STOPPED (Exited)
   │
   │ docker rm
   ▼
DELETED
   │
   │ docker kill → SIGKILL
   └──────────────────┐
                      ▼
                   KILLED
```

---

## Analogy: The Container as a Restaurant

Table

|Concept|Restaurant Equivalent|
|:--|:--|
|**Image**|The restaurant blueprint|
|**Container**|A specific restaurant location open today|
|**docker create**|Lease the building, set up furniture|
|**docker start**|Open the doors, turn on the lights|
|**docker stop**|"Last call" → clean up → close|
|**docker kill**|Fire marshal shuts it down instantly|
|**docker pause**|Freezer breaks — everyone stops mid-task|
|**docker rm**|Demolish the building|
|**Volume**|The bank vault (stays even if building demolished)|
|**Restart policy**|"If we close unexpectedly, reopen automatically"|

---

## What Chapter 6 Likely Covers

Based on the standard Docker curriculum and the book structure, **Chapter 6** will likely shift from **running containers** to **building images**:

Table

|Expected Topic|Why It Follows Chapter 5|
|:--|:--|
|**Dockerfiles deep dive**|You now know how containers run; next is how to build them|
|**Image layers and caching**|Builds on Lesson 12's dangling image discussion|
|**Multi-stage builds**|Optimizes what you learned about image size|
|**Image registries**|Where images live before `docker run`|
|**Build contexts**|What gets sent to the daemon during build|

**The transition:** Chapter 5 was "How do I operate containers?" Chapter 6 will be "How do I create the artifacts that become containers?"

---

## Self-Assessment Checklist

Before moving to Chapter 6, confirm you can:

plain

```plain
□ Explain why containers are not VMs
□ Compare docker create, run, start, stop, kill, rm
□ Describe the difference between bind mounts and volumes
□ Explain CPU/memory limits via cgroups
□ Predict what happens with --restart always vs unless-stopped
□ Explain why shell-form CMD breaks signal handling
□ Write a Python/Node script that catches SIGTERM
□ Explain why docker kill --signal SIGHUP reloads nginx
□ Describe the difference between dangling and unused images
□ Explain when to use Windows containers vs Linux
```

---

## Flashcards (Chapter 5 Review)

Table

|Q|A|
|:--|:--|
|What Linux feature isolates process IDs?|PID namespace|
|What feature limits CPU/memory?|Cgroups|
|What is the default stop signal?|SIGTERM (15)|
|What is the default grace period?|10 seconds|
|What exit code means SIGKILL?|137|
|What restart policy respects manual stops across daemon reboots?|unless-stopped|
|What makes a container PID 1?|exec form CMD or exec in entrypoint|
|What Docker command uses cgroups freezer?|docker pause|
|What is the most dangerous prune command?|docker volume prune|
|What are the two Windows isolation modes?|Process and Hyper-V|

---

## Mindset Shift: The Chapter 5 Takeaway

> **"Operating containers is 80% understanding process behavior and 20% memorizing commands."**
> 
> Anyone can run `docker stop`. The engineer who gets hired is the one who knows:
> 
> - Why it took 10 seconds
>     
> - How to fix the Dockerfile
>     
> - How to handle the signal in application code
>     
> - When to use `kill` instead
>     
> - How to prevent data corruption during shutdown
>     
> 
> Chapter 5 gave you the **operational foundation**. Chapter 6 will give you the **build foundation**. Together, they form the core of production Docker competence.

---

## Recommended Next Steps

1. **Review any lesson** where you couldn't answer the flashcard immediately
    
2. **Build a small project** that demonstrates:
    
    - A container with a SIGTERM handler
        
    - A volume that persists data across `rm`/`run`
        
    - A restart policy test with `unless-stopped`
        
3. **Clean up your local Docker** using `docker system df` and safe pruning
    
4. **Preview Chapter 6** in the book before our next session
    

---

**Chapter 5 Complete.**