# خطة Systems Engineering for DevOps & Cloud Infrastructure

> **الغرض من الملف:** تجميع ما ناقشناه في هذه المحادثة حول تعويض أول
> أربع محاضرات من MIT 6.033، وفهم محتوى Berkeley CS 162، وخطة دراسة
> عملية لمدة 16 أسبوعاً تستهدف بناء أساس يجمع بين DevOps وComputer
> Systems.
>
> **ملاحظة مهمة حول الروابط:** بعض الروابط التي ظهرت في النقاش السابق
> كانت روابط تسجيلات مستضافة على منصات خارجية أو صفحات عامة لم يتم
> التأكد من استمرار إتاحتها. لذلك أفصل هنا بين المصادر الرسمية المعروفة،
> والروابط البديلة التي تحتاج اختباراً قبل الاعتماد عليها. لا تعتبر أي
> رابط خارجي مضموناً لمجرد أنه ذُكر سابقاً.

------------------------------------------------------------------------

## 1. الهدف النهائي

**الهدف:** الوصول تدريجياً إلى مستوى Systems Engineer يجمع بين:

-   DevOps وCloud Infrastructure.
-   Linux وOperating Systems.
-   Computer Systems.
-   Networking وDistributed Systems.
-   Reliability وTroubleshooting وPerformance Analysis.

الخطة ليست نسخة من دراسة Berkeley الأكاديمية، ولا تهدف إلى إنهاء كل
واجبات ومشروعات الكورس الجامعي. إنها مسار مهني عملي يستفيد من موضوعات
Berkeley CS 162، مع تطبيقات مرتبطة بـ Linux وDocker وKubernetes وAWS.

### النتيجة المستهدفة

بنهاية الخطة، يُفترض أن تكون قادراً على:

1.  تفسير سلوك Processes وThreads وMemory وFile Systems في Linux.
2.  تحليل مشاكل Concurrency وRace Conditions وDeadlocks.
3.  تشخيص Memory Pressure وContainer OOM وDisk I/O Bottlenecks.
4.  فهم TCP/IP وSockets وDNS وTimeouts وRetries.
5.  تحليل أعطال الخدمات الموزعة ومشاكل Availability وConsistency.
6.  ربط مفاهيم أنظمة التشغيل بالـ Containers وKubernetes وCloud.
7.  توثيق قرارات التصميم ونتائج تجارب الأعطال في Portfolio عملي.

------------------------------------------------------------------------

## 2. خلفية المحادثة: مشكلة MIT 6.033

بدأت المشكلة بأن أول أربع محاضرات من كورس **MIT 6.033 -- Computer System
Engineering** غير متاحة في النسخة التي تتابعها.

كان المطلوب تعويض **المحتوى التعليمي الفعلي**، وليس الاكتفاء بعناوين
المحاضرات أو شرائح العرض.

### نقطة مهمة

شرائح العرض (Slides) والـ Outlines ليست بديلاً كاملاً عن المحاضرة؛ لأنها
غالباً نقاط مساعدة للشرح وليست شرحاً متصلاً للمفاهيم من الصفر. كذلك، روابط
تسجيلات خارجية قد تطلب صلاحيات وصول أو تتوقف عن العمل، ولذلك لا ينبغي
اعتبارها حلاً مضموناً.

### موضوعات MIT 6.033 التي ظهرت في النقاش

تم تداول الموضوعات التالية كخريطة تقريبية للمحاضرات الأربع:

1.  **Coping with Complexity:** Abstraction، Modularity، Interfaces،
    Client/Server، وفهم تعقيد الأنظمة.
2.  **Naming in Systems:** Namespaces، Indirection، Name Resolution،
    وDNS.
3.  **Virtual Memory / Operating Systems:** Virtual Addressing، Page
    Tables، Memory Isolation، وVirtual Memory.
4.  **Bounded Buffers and Locks:** Concurrency، Producer-Consumer، Race
    Conditions، Locks، وSynchronization.

**تنبيه:** لا تعتمد على هذا الترتيب وحده باعتباره فهرساً نهائياً لنسخة MIT
6.033 التي تستخدمها. راجع صفحة Resource Index الخاصة بالفصل الدراسي
المحدد، لأن أسماء الموضوعات وترقيم المحاضرات قد يختلفان بين الفصول
والنسخ.

### روابط MIT التي ذُكرت

-   [MIT 6.033 -- Spring 2018 Resource
    Index](https://ocw.mit.edu/courses/6-033-computer-system-engineering-spring-2018/pages/resource-index/)
-   [MIT 6.033 -- Spring 2018 course
    home](https://ocw.mit.edu/courses/6-033-computer-system-engineering-spring-2018/)
-   [MIT 6.033 -- Spring 2009 Video
    Lectures](https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/6-033-computer-system-engineering-spring-2009/video-lectures/)

نسخة Spring 2009 قد تساعد في مشاهدة شرح موضوعات متقاربة، لكنها ليست
بديلاً مطابقاً لترتيب ومحتوى Spring 2018.

### بخصوص روابط الفيديو التي ظهرت سابقاً

ظهرت روابط Dropbox وBilibili في النقاش، لكن روابط Dropbox طلبت صلاحية
وصول، ولذلك لا تعتمد عليها. كما أن رابط Bilibili لم يتم إثبات أنه متاح
لك أو أنه يغطي المحاضرات الأربع كاملة. لا أدرج هذه الروابط كمواد أساسية
للخطة.

------------------------------------------------------------------------

## 3. ما هو Berkeley CS 162؟

**الاسم:** Operating Systems and System Programming\
**الجامعة:** University of California, Berkeley

الكورس يدرس كيف تعمل أنظمة التشغيل والأنظمة الحاسوبية من الداخل، وكيف
تدير الموارد وتتعامل مع العمليات المتزامنة والذاكرة والتخزين والتواصل
بين الأنظمة.

### أهدافه التعليمية -- بصياغة عملية

-   فهم دور نظام التشغيل في إدارة CPU وMemory وStorage وI/O.
-   فهم Processes وThreads وContext Switching.
-   دراسة Concurrency وSynchronization وDeadlocks.
-   فهم Virtual Memory وAddress Translation وPaging.
-   فهم File Systems وFile Descriptors وStorage.
-   دراسة Networking وIPC وDistributed Systems.
-   فهم Reliability وFault Tolerance وSecurity وResource Management.

### الفرق بين MIT 6.033 وBerkeley CS 162

  المجال                MIT 6.033          Berkeley CS 162
  --------------------- ------------------ -------------------
  System Design         محور أساسي         موجود
  Operating Systems     موجود              أعمق وأكثر مركزية
  Concurrency           موجود              دراسة وتطبيق أعمق
  Virtual Memory        موجود              دراسة أعمق
  Distributed Systems   محور مهم           موضوعات ذات صلة
  Networking            موجود              موجود
  File Systems          حسب المنهج         محور مهم
  System Programming    أقل تركيزاً نسبياً   محور أساسي

**الخلاصة:** الكورسان متكاملان، وليسا بديلين متطابقين. MIT 6.033 يميل
إلى مبادئ هندسة الأنظمة وتصميمها، بينما Berkeley CS 162 يركز بصورة أكبر
على Operating Systems وSystem Programming.

------------------------------------------------------------------------

## 4. المصادر التعليمية

### المصدر الأساسي: Berkeley CS 162

-   [CS 162 -- Berkeley Official Website](https://cs162.org/)
-   [Berkeley EECS CS 162 course
    website](https://www-inst.eecs.berkeley.edu/~cs162/)

- https://github.com/thecuongthehieu/CS162-Operating-Systems-and-System-Programming
استخدم الموقع الرسمي للفصل الدراسي المتاح، وتحقق من صفحة Schedule
وLectures وReadings وProjects. قد تتغير المحاضرات والروابط من فصل إلى
آخر.

### الكتاب الأساسي: Operating Systems: Three Easy Pieces (OSTEP)

-   [OSTEP -- الموقع الرسمي والكتاب
    المجاني](https://pages.cs.wisc.edu/~remzi/OSTEP/)

استخدمه كمرجع يشرح المفاهيم بعمق، وليس مطلوباً قراءة الكتاب كاملاً. ركّز
على الفصول ذات الصلة بـ:

-   Virtualization.
-   Concurrency.
-   Persistence.

### مرجع إضافي

-   **Operating Systems: Principles and Practice** -- Anderson and
    Dahlin.

استخدمه عند الحاجة إلى توضيح إضافي، وليس كمصدر يجب إنهاؤه بالكامل.

### قاعدة اختيار المصادر

1.  محاضرة Berkeley ذات الصلة.
2.  فصل OSTEP يشرح المفهوم.
3.  Lab عملي على Linux أو Docker أو Kubernetes.
4.  توثيق النتيجة في ملاحظاتك.

لا تجمع عدة كورسات كاملة لنفس الموضوع. اختر شرحاً رئيسياً واحداً، واستخدم
بقية المصادر لسد الفجوات.

------------------------------------------------------------------------

# 5. خطة الدراسة -- 16 أسبوعاً

**المدة:** 16 أسبوعاً.\
**الجهد:** 8--10 ساعات أسبوعياً.\
**الإجمالي التقريبي:** 128--160 ساعة.

هذه مدة تخطيطية وليست وعداً بإتقان جميع الموضوعات. يمكن تمديدها حسب صعوبة
التطبيقات والوقت المتاح.

## Phase 1 -- Operating Systems Fundamentals

**الأسبوعان 1--2 \| 16--20 ساعة**

### الأسبوع 1: OS Fundamentals

الموضوعات:

-   What is an Operating System?
-   Kernel Space vs User Space.
-   OS Abstractions.
-   System Calls.
-   Interrupts.
-   Privilege Levels.
-   Protection and Isolation.

التطبيق:

-   استخدام `ps`, `top`, `htop`, `pstree`.
-   استكشاف `/proc`.
-   استخدام `strace` لملاحظة System Calls.
-   التعرف إلى Kernel وUser Space عملياً.

### الأسبوع 2: Processes and Threads

الموضوعات:

-   Process vs Thread.
-   Process Lifecycle.
-   Context Switching.
-   Parent and Child Processes.
-   Inter-Process Communication (IPC).

التطبيق:

-   تجربة `fork()`, `exec()`, `wait()` باستخدام C.
-   استكشاف Process Tree.
-   مقارنة Process وThread.
-   استخدام GDB بشكل أساسي.

### Mini Project 01 -- Linux Process Explorer

اكتب أداة بسيطة بـ Python أو Bash تعرض:

-   PID وPPID.
-   CPU وMemory Usage.
-   Process State.
-   Parent/Child Relationships.

**المخرج:** فهم عملي لـ Linux Process Model.

------------------------------------------------------------------------

## Phase 2 -- Concurrency and Synchronization

**الأسبوعان 3--4 \| 16--20 ساعة**

### الأسبوع 3

-   Concurrency.
-   Race Conditions.
-   Critical Sections.
-   Mutual Exclusion.
-   Mutexes and Locks.

### الأسبوع 4

-   Semaphores.
-   Condition Variables.
-   Deadlocks.
-   Scheduling.
-   Producer-Consumer Problem.

التطبيق:

-   إنشاء Race Condition متعمدة في Python.
-   إصلاحها باستخدام Locks.
-   مقارنة النتائج قبل وبعد المزامنة.
-   بناء Producer-Consumer باستخدام Threads.
-   تجربة Deadlock ثم تحليل طريقة منعه.

### Mini Project 02 -- Concurrent Job Queue

أنشئ Job Queue تتضمن:

-   Multiple Producers.
-   Multiple Consumers.
-   Shared Queue.
-   Thread Synchronization.
-   Graceful Shutdown.

**الربط المهني:** Background Workers وCelery وApplication Servers.

------------------------------------------------------------------------

## Phase 3 -- Memory Management

**الأسبوعان 5--6 \| 16--20 ساعة**

### الأسبوع 5

-   Virtual Memory.
-   Physical Memory.
-   Paging.
-   Page Tables.
-   Address Translation.

### الأسبوع 6

-   TLB.
-   Page Faults.
-   Demand Paging.
-   Memory Allocation.
-   Memory Pressure.
-   Memory Protection.

التطبيق:

-   قراءة `/proc/meminfo`.
-   استخدام `free`, `vmstat`, `pmap`.
-   مراقبة استهلاك Memory لتطبيق Python.
-   فهم cgroups وMemory Limits.
-   تجربة OOM Killer في بيئة اختبار معزولة.

### Mini Project 03 -- Container Memory Investigation

شغّل تطبيقاً داخل Docker بحدود Memory مختلفة، وراقب:

-   Memory Usage.
-   Container OOM Events.
-   Exit Code 137.
-   الفرق بين Memory Usage وMemory Limit.

ثم اربط النتائج بـ Kubernetes Requests وLimits.

**تنبيه:** نفّذ تجارب OOM على بيئة محلية أو معزولة، وليس على Production.

------------------------------------------------------------------------

## Phase 4 -- Storage and I/O

**الأسبوعان 7--8 \| 16--20 ساعة**

### الأسبوع 7

-   File Systems.
-   Files and Directories.
-   Inodes.
-   File Descriptors.
-   Permissions.

### الأسبوع 8

-   Disk I/O.
-   Buffering.
-   Caching.
-   Storage Reliability.
-   Journaling.

التطبيق:

-   استخدام `df`, `du`, `lsblk`, `iostat`.
-   استكشاف Inodes باستخدام `stat`.
-   تتبع Open File Descriptors.
-   تجربة Disk I/O Benchmark.
-   دراسة أثر Disk Bottlenecks على PostgreSQL.

### Mini Project 04 -- Storage Performance Lab

شغّل PostgreSQL واختبر تأثير:

-   Disk I/O.
-   Cache.
-   Concurrent Queries.
-   Storage Latency.

**الهدف:** فهم لماذا قد تكون Database بطيئة رغم أن CPU Usage منخفض.

------------------------------------------------------------------------

## Phase 5 -- Networking and Distributed Systems

**الأسابيع 9--12 \| 32--40 ساعة**

### الأسبوع 9: Networking Fundamentals

-   TCP/IP.
-   Sockets.
-   Connection Lifecycle.
-   DNS.
-   Ports and Connections.

التطبيق:

-   بناء TCP Client/Server بسيط.
-   استخدام `ss`, `tcpdump`, `dig`, `curl`.
-   تتبع Connection Lifecycle.

### الأسبوع 10: Distributed Communication

-   Client/Server.
-   RPC.
-   Timeouts.
-   Retries.
-   Network Failures.

التطبيق:

-   تجربة Connection Timeout.
-   محاكاة Network Latency وPacket Loss.
-   اختبار تأثير Retry Policies.
-   فهم مخاطر Retry Storms.

### الأسبوع 11: Distributed Data

-   Distributed Storage.
-   Replication.
-   Consistency.
-   Transactions.

التطبيق:

-   دراسة سيناريوهات Database Replication.
-   فهم الفرق بين Replication وConsistency.
-   تحليل مشاكل Stale Reads وConcurrent Updates.

### الأسبوع 12: Scalability and Fault Tolerance

-   Scalability.
-   Load Balancing.
-   Fault Tolerance.
-   Distributed Coordination.

### Mini Project 05 -- Distributed Service Lab

صمم نظاماً يتكون من:

-   Flask API.
-   PostgreSQL.
-   Redis.
-   Nginx Load Balancer.
-   أكثر من Application Instance.

اختبر:

-   توقف Instance.
-   تعطل Redis.
-   بطء Database.
-   انقطاع الاتصال بين الخدمات.

وثّق Failure Scenarios وRecovery Procedures.

------------------------------------------------------------------------

## Phase 6 -- Reliability, Security and Cloud

**الأسبوعان 13--14 \| 16--20 ساعة**

### الأسبوع 13

-   Fault Tolerance.
-   Availability.
-   Reliability.
-   Failure Domains.
-   Security Isolation.
-   Access Control.

### الأسبوع 14

-   Cloud Infrastructure.
-   Virtualization.
-   Containers.
-   Resource Management.
-   Observability.

الربط بالتقنيات:

-   AWS EC2 وVirtualization.
-   IAM وSecurity Boundaries.
-   VPC وNetwork Isolation.
-   ECS/Fargate وContainer Runtime.
-   Kubernetes Scheduling وResource Limits.
-   Prometheus وGrafana.
-   High Availability وDisaster Recovery.

### Mini Project 06 -- Infrastructure Failure Analysis

نفّذ سيناريوهات أعطال في بيئة Kubernetes، وحلل كل حالة من منظور:

1.  Operating System.
2.  Networking.
3.  Memory.
4.  Storage.
5.  Distributed Services.
6.  Reliability.

------------------------------------------------------------------------

## Phase 7 -- Capstone Project

**الأسبوعان 15--16**

### Cloud-Native Distributed Application with Failure Analysis

استخدم تطبيقاً قائماً مثل Customer Portal بدلاً من بناء تطبيق جديد من
الصفر، إذا كان ذلك مناسباً.

  الطبقة             التقنية
  ------------------ ----------------------
  Application        Flask
  Reverse Proxy      Nginx
  Database           PostgreSQL
  Cache              Redis
  Containerization   Docker
  Orchestration      Kubernetes
  Infrastructure     Terraform + AWS
  Monitoring         Prometheus + Grafana
  Automation         GitHub Actions

### متطلبات المشروع

-   Architecture Design.
-   Resource Allocation.
-   Concurrency Handling.
-   Network Failure Handling.
-   Database Reliability.
-   Observability.
-   Failure Injection.
-   Recovery Procedures.
-   Performance Analysis.
-   Technical Documentation.
-   Architecture Decision Records (ADRs).

### سيناريوهات الاختبار

-   Application instance failure.
-   Database unavailability.
-   Redis failure.
-   Memory exhaustion.
-   CPU saturation.
-   Disk pressure.
-   Network latency.
-   Network packet loss.
-   Slow database queries.

### مخرجات Portfolio

-   Architecture diagram.
-   README.
-   Architecture documentation.
-   Failure scenarios and findings.
-   Monitoring dashboards.
-   Runbooks.
-   ADRs.
-   Performance test results.

------------------------------------------------------------------------

# 6. جدول المذاكرة الأسبوعي

  النشاط                    الوقت أسبوعياً
  ------------------ --------------------
  مشاهدة المحاضرات                 ساعتان
  قراءة OSTEP                      ساعتان
  تطبيق عملي                      3 ساعات
  توثيق المفاهيم                     ساعة
  مراجعة واختبار                     ساعة
  **الإجمالي**         **9 ساعات تقريباً**

يمكن زيادة الوقت إلى 10 ساعات عند الحاجة، لكن لا تجعل مشاهدة الفيديوهات
تستهلك معظم وقتك.

## طريقة إنهاء كل موضوع

لا تنتقل للموضوع التالي لمجرد انتهاء الفيديو. تأكد من:

1.  **Conceptual Understanding:** تستطيع شرح الفكرة بأسلوبك.
2.  **Practical Implementation:** نفذت تجربة تثبت فهمك.
3.  **Production Troubleshooting:** تستطيع ربط الفكرة بمشكلة حقيقية في
    Linux أو Docker أو Kubernetes أو AWS.
4.  **Documentation:** كتبت ما تعلمته ونتائج التجربة.

------------------------------------------------------------------------

# 7. متطلبات C وSystem Programming

Berkeley CS 162 يفترض خلفية في البرمجة وهندسة الكمبيوتر. لا تحتاج إلى
التوقف عن دراسة Cloud وDevOps حتى تصبح خبيراً في C، لكن تحتاج أساسيات
عملية.

خصص أول أسبوعين بالتوازي لتعلم:

-   C Basics.
-   Pointers.
-   Memory Allocation.
-   Structs.
-   Processes.
-   Threads.
-   GDB Basics.

المطلوب أن تفهم وتنفذ أمثلة صغيرة، وليس دراسة C بشكل أكاديمي كامل.

------------------------------------------------------------------------

# 8. توزيع الأولويات

### الأولوية الأولى -- دراسة عميقة

-   OS Fundamentals.
-   Processes and Threads.
-   Concurrency and Synchronization.
-   Memory Management.
-   Networking and IPC.

### الأولوية الثانية -- دراسة جيدة

-   File Systems.
-   Scheduling.
-   I/O Systems.
-   Distributed Systems.
-   Reliability and Security.

### الأولوية الثالثة -- حسب الحاجة

-   تفاصيل تنفيذ Kernel.
-   بناء أجزاء كبيرة من Operating System.
-   Assembly المتقدم.
-   مشروعات بناء OS كاملة.

------------------------------------------------------------------------

# 9. ربط الخطة بمسار DevOps وCloud

  مفهوم Computer Systems   تطبيق DevOps/Cloud
  ------------------------ -----------------------------------
  Processes                Linux Process Management
  Threads                  Application Concurrency
  Scheduling               CPU Utilization and Performance
  Virtual Memory           Memory Limits and OOM Killer
  Synchronization          Application Race Conditions
  File Systems             Disk I/O and Persistent Volumes
  Networking               TCP/IP and Sockets
  IPC                      Inter-process Communication
  Security                 Process Isolation and Permissions
  Fault Tolerance          Resilient Infrastructure

### أمثلة على الأسئلة التي يجب أن تستطيع الإجابة عنها

-   لماذا يتم قتل Container بسبب OOM؟
-   ما الفرق بين Process وThread؟
-   كيف يحدث Context Switching؟
-   لماذا قد تكون Database بطيئة رغم انخفاض CPU Usage؟
-   ماذا يحدث عندما يتوقف Service في نظام موزع؟
-   ما الفرق بين Timeout وConnection Refused؟
-   لماذا قد تؤدي Retries غير المدروسة إلى زيادة العطل؟
-   كيف ترتبط Linux cgroups بـ Kubernetes Resource Limits؟
-   ما الفرق بين Replication وConsistency؟

------------------------------------------------------------------------

# 10. ما الذي لا تغطيه الخطة بالكامل؟

هذه الخطة لا تجعل منك متخصصاً في كل مجال من المجالات التالية، ولا تستبدل
دراستها المتخصصة:

-   AWS Solutions Architecture.
-   Kubernetes Administration.
-   Terraform.
-   CI/CD.
-   Advanced Network Engineering.
-   Database Administration.
-   Site Reliability Engineering بشكل كامل.

هي تبني الأساس الهندسي الذي يساعدك على فهم هذه التقنيات وتشخيص مشكلاتها
بصورة أعمق.

لا تؤجل مسارك الحالي في AWS وTerraform وKubernetes بسبب هذه الخطة؛ الهدف
إضافة Computer Systems إلى خبرتك وليس استبدالها.

------------------------------------------------------------------------

# 11. توصية التنفيذ النهائية

**الخطة المقترحة:**

-   60% من وقت الدراسة: Berkeley CS 162 وComputer Systems.
-   25%: Labs مرتبطة بـ Linux وContainers وDistributed Systems.
-   15%: ربط المفاهيم بمشروع AWS وKubernetes.

استخدم Customer Portal كنظام تطبيقي مستمر طوال الخطة، إذا كان مناسباً
لحالة المشروع الحالية. كل موضوع تدرسه اختبره على النظام نفسه، ثم أضف
نتائج الاختبارات والتوثيق إلى Portfolio.

## تعريف النجاح بعد 16 أسبوعاً

النجاح ليس إنهاء عدد معين من المحاضرات، بل القدرة على:

-   فهم Linux Internals الأساسية.
-   تحليل CPU وMemory وDisk وNetwork Bottlenecks.
-   فهم Concurrency وDistributed Systems.
-   تفسير العلاقة بين OS وContainers وKubernetes.
-   تحليل Infrastructure Failures بشكل منهجي.
-   تقديم مشروع Portfolio يثبت الفهم الهندسي والتطبيقي.

------------------------------------------------------------------------

## قائمة روابط مجمعة

### MIT 6.033

-   [MIT 6.033 Spring 2018 -- Resource
    Index](https://ocw.mit.edu/courses/6-033-computer-system-engineering-spring-2018/pages/resource-index/)
-   [MIT 6.033 Spring 2018 -- Course
    Home](https://ocw.mit.edu/courses/6-033-computer-system-engineering-spring-2018/)
-   [MIT 6.033 Spring 2009 -- Video
    Lectures](https://opencw.aprende.org/courses/electrical-engineering-and-computer-science/6-033-computer-system-engineering-spring-2009/video-lectures/)

### Berkeley CS 162

-   [CS 162 Official Website](https://cs162.org/)
-   [Berkeley EECS CS 162](https://www-inst.eecs.berkeley.edu/~cs162/)

### Operating Systems Textbooks

-   [Operating Systems: Three Easy Pieces
    (OSTEP)](https://pages.cs.wisc.edu/~remzi/OSTEP/)
-   Operating Systems: Principles and Practice -- Anderson and Dahlin.

### مصادر إضافية ظهرت في النقاش

-   [UC Davis ECS 150 -- Online
    Lectures](https://lupteach.gitlab.io/courses/ucd-ecs150/online/)
-   [CollegeTube -- OS Course](https://www.collegetube.org/course/os)
-   [Bilibili -- رابط بديل ذُكر لتسجيلات MIT
    6.033](https://www.bilibili.com/video/BV12T4y1R78D/)

**تنبيه:** روابط المصادر الإضافية أعلاه ليست كلها مصادر رسمية، ولم يتم
ضمان استمرار إتاحتها أو تطابقها الكامل مع المنهج. استخدم Berkeley وMIT
وOSTEP كمراجع أساسية، واختبر أي رابط بديل قبل بناء خطة الدراسة عليه.

------------------------------------------------------------------------

## ملاحظة ختامية

هذا الملف هو مرجع الخطة التي اتفقنا عليها: دراسة عملية موجهة لمسار
**Systems Engineer يجمع بين DevOps وComputer Systems**، بجهد تقريبي
8--10 ساعات أسبوعياً ولمدة 16 أسبوعاً، مع التركيز على الفهم والتطبيق
وتحليل الأعطال بدلاً من المشاهدة فقط.
