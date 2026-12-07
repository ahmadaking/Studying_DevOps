## [تدريبات على العمليات]




[Q]
قرات الفصل process ولخصته وهذا تلخيصه كيف استفيد من ذلك ؟ كيف اطبق علملى على هذه المعرفة؟

[A]
### أول تطبيق عملي: انظر إلى أي Process وكأنها كائن حي

قبل قراءة الفصل ربما كنت ترى:

```
ps aux
```

```
From man ps :

NAME  
	  ps - report a snapshot of the current processes.

SYNOPSIS                                                                         
       ps [options]

DESCRIPTION                                                                      
       ps displays information about a selection of the active processes.  If you want a repetitive update of the selection and the displayed information, use top instead.                

       This version of ps accepts several kinds of options:                     
       1   UNIX options, which may be grouped and must be preceded by a dash.    
       2   BSD options, which may be grouped and must not be used with a dash.   
       3   GNU long options, which are preceded by two dashes.
       
    Options of different types may be freely mixed, but conflicts can appear.  There are some synonymous options, which are functionally identical, due to the many standards and ps implementations that this ps is compatible with.                   
                                                                             
       Note that ps -aux is distinct from ps aux.  The POSIX and UNIX standards require that ps -aux print all processes owned by a user named x, as well as printing all processes that would be selected by the -a option.  If the user named x does not exist, this ps may interpret the command as ps aux instead and print a warning.  This behavior is intended to aid in transitioning old scripts and habits.  It is fragile, subject to change, and thus should not be relied upon.
       
       
SIMPLE PROCESS SELECTION
		a      An alternate description is that this option causes ps to list all processes with a terminal (tty), or to list all processes when used together with the x option.
		(العمليات المرتبطة بطرفية)
		يعرض العمليات الخاصة بجميع المستخدمين، ولكن بشرط أن تكون هذه العمليات مرتبطة بمحطة طرفية (TTY).

بمعنى آخر: سيعرض البرامج التي قام المستخدمون بتشغيلها يدويًا وتتفاعل مع واجهة سطر الأوامر (مثل أدوات النصوص، أو النانو، أو أمر تشغيل برنامج معين).

ما يتجاهله: يتجاهل تماماً العمليات التي تعمل في الخلفية دون طرفية.


		-e     Select all processes.  Identical to -A.
		T      Select all processes associated with this terminal.  Identical to the t option without any argument.
		x      An alternate description is that this option causes ps to list all processes owned by you (same EUID as ps), or to list all processes when used together with the a option.
		    (العمليات غير المرتبطة بطرفية)
		    يعرض العمليات التي لا ترتبط بمحطة طرفية (Without a TTY).

بمعنى آخر: يعرض العمليات والخدمات التي تعمل في خلفية النظام (Background Services / Daemons)، والتي تبدأ عادةً تلقائياً مع إقلاع النظام (مثل خوادم الويب، خدمات الشبكة، تعريفات الصوت، وغيرها). في مخرجات هذا الأمر، ستلاحظ وجود علامة استفهام ? في خانة الـ TTY لأنها لا تملك طرفية.




STANDARD FORMAT SPECIFIERS                                                       
       Here are the different keywords that may be used to control the output format (e.g., with option -o) or to sort the selected processes with the GNU-style --sort option.            

       For example: ps -eo pid,user,args --sort user 
                                   
       This version of ps tries to recognize most of the keywords used in other implementations of ps.                                                           
       The following user-defined format specifiers may contain spaces: args, cmd, comm, command, fname, ucmd, ucomm, lstart, bsdstart, start.                                             

       Some keywords may not be available for sorting.                                                                                                                                     
       CODE        HEADER    DESCRIPTION                                                                                                                         
       %cpu        %CPU      cpu utilization of the process in "##.#" format.  Currently, it is the CPU time used divided by the time the process has been running (cputime/realtime       

                             ratio), expressed as a percentage.  It will not add up to 100% unless you are lucky.  (alias pcpu).                                                           

       %mem        %MEM      ratio of the process's resident set size  to the physical memory on the machine, expressed as a percentage.  (alias pmem).                                    

       args        COMMAND   command with all its arguments as a string.  Modifications to the arguments may be shown.  The output in this column may contain spaces.  A process marked  is partly dead, waiting to be fully destroyed by its parent.  Sometimes the process args will be unavailable; when this happens, ps will instead print the executable name in brackets.  (alias cmd, command).  See also the comm format keyword, the -f option, and the c option. When specified last, this column will extend to the edge of the display.  If ps can not determine display width, as when output is redirected (piped) into a file or another command, the output width is undefined (it may be 80, unlimited, determined by the TERM variable, and so on).  The COLUMNS environment variable or --cols option may be used to exactly determine the width in this case.  The w or -w option may be also be used to adjust width.       

       blocked     BLOCKED   mask of the blocked signals, see signal(7).  According to the width of the field, a 32 or 64-bit mask in hexadecimal format is displayed.  (alias sig_block, sigmask).                                                                                                                                          

       bsdstart    START     time the command started.  If the process was started less than 24 hours ago, the output format is " HH:MM", else it is " Mmm:SS" (where Mmm is the three  letters of the month).  See also lstart, start, start_time, and stime.
```

> # الاستخدام الشائع والمشترك: `ps ax` أو `ps aux`

> في الحياه العملية، نادراً ما يُستخدم كل خيار لوحده. لكي تحصل على **صورة كاملة** لكل ما يدور في جهازك، يتم دمج الخيارين معاً:
>
> - **`ps ax`:** يعرض (كل العمليات التي لها طرفية `a` + كل العمليات التي ليس لها طرفية `x`) لجميع المستخدمين.
>    
> - **`ps aux`:** هو الأمر الأشهر، حيث يدمج `ax` ويضيف إليهما الخيار `u` لعرض معلومات تفصيلية عن كل عملية (مثل اسم المستخدم الذي يشغلها، ونسبة استهلاك المعالج CPU والذاكرة RAM).


ويظهر:

```
postgres
odoo
nginx
redis
```

مجرد أسماء.

بعد الفصل يجب أن ترى:

```
Process
├── Address Space
├── Registers
├── Stack
├── Heap
├── Open Files
├── State
└── PID
```

---

جرب الآن:

```
ps -eo pid,ppid,state,cmd
```

سترى شيئًا مثل:

```
PID  PPID S CMD
1000    1 S postgres
2000    1 R odoo
3000    1 S nginx
```

اسأل نفسك:

- من Running؟
- من Sleeping؟
- من Waiting؟

أنت الآن تطبق مفهوم Process State.


مود **STATE** يوضح الحالة الحالية للـ Process داخل نظام التشغيل.

أهم الحالات التي ستراها:
PROCESS STATE CODES                                                                                                                                      Here are the different values that the **`s`**, **`stat`** and **`state`** output specifiers (header "STAT" or "S") will display to describe the state of a process

| State | المعنى                | الوصف                                                                                                                       |
| ----- | --------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| R     | Running               | العملية تعمل حاليًا على CPU أو جاهزة للتنفيذ مباشرة.                                                                        |
| S     | Sleeping              | العملية نائمة (Waiting) وتنتظر حدثًا معينًا مثل وصول بيانات من الشبكة أو انتهاء عملية I/O. يمكن إيقاظها فورًا.              |
| D     | Uninterruptible Sleep | تنتظر I/O من القرص أو الشبكة ولا يمكن إيقاظها بإشارة عادية. إذا رأيت الكثير منها فغالبًا يوجد مشكلة Storage أو NFS أو Disk. |
| T     | Stopped               | العملية متوقفة بواسطة Signal مثل SIGSTOP أو أثناء Debugging.                                                                |
| t     |                       | stopped by debugger during the tracing                                                                                      |
| I     | Idle Kernel Thread    | خيط Kernel خامل ينتظر عملًا جديدًا. يظهر غالبًا مع kworker.                                                                 |
| W     |                       | paging (not valid since the 2.6.xx kernel)                                                                                  |
| X     |                       | dead (should never be seen)                                                                                                 |
| Z     | Zombie                | العملية انتهت لكن الأب (Parent) لم يقرأ حالة خروجها بعد.                                                                    |
       For BSD formats and when the stat keyword is used, additional characters may be displayed:                                                                                          

 

| <                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | high-priority (not nice to other users)                       |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| N                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | low-priority (nice to other users)                            |
| L                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | has pages locked into memory (for real-time and custom IO)    |
| s                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | is a session leader                                           |
| l                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | is multi-threaded (using CLONE_THREAD, like NPTL pthreads do) |
| +                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | s in the foreground process group                             |

---

في مخرجاتك:

```
1729180       1 S /opt/odoo14/...
1730166       1 S /opt/odoo14/...
```

الحالة:

```
S
```

تعني أن عمليات Odoo حاليًا في حالة **Sleeping**.

هذا طبيعي جدًا.

لا يعني أنها متوقفة، بل يعني:

- لا يوجد طلب HTTP حاليًا لمعالجته.
- لا يوجد Job تعمل الآن.
- العملية تنتظر حدثًا ما.
- بمجرد وصول Request ستنتقل إلى Running ثم تعود إلى Sleeping.

---

أما:

```
1730167       2 I [kworker/2:2-events]
1730744       2 I [kworker/u16:0-events_unbound]
```

الحالة:

```
I
```

تعني:

**Idle Kernel Worker**

وهذه Threads خاصة بالـ Linux Kernel.

الـ kworker مسؤول عن تنفيذ أعمال مؤجلة داخل الكيرنل مثل:

- Disk events
- Network events
- USB events
- Filesystem operations

وكونها في حالة `I` معناه أنها لا تنفذ شيئًا الآن وتنتظر عملًا جديدًا.

---

إذا أردت رؤية شرح أكثر تفصيلًا للحالة، استخدم:

```
ps -eo pid,ppid,stat,cmd
```

لاحظ:

```
stat
```

وليس:

```
state
```

سيظهر شيء مثل:

```
SsSlSslS+R+Z
```

وهنا تصبح المعلومات أغنى.

مثال:

```
Ssl
```

تُفسر كالتالي:

- S = Sleeping
- s = Session Leader
- l = Multi-threaded process

وهذا شائع جدًا مع Odoo.

---

كـ DevOps Engineer، أكثر الحالات التي تستحق الانتباه هي:

### R بكثرة

إذا وجدت عددًا كبيرًا من العمليات في `R` لفترة طويلة:

```
ps aux | grep ' R '
```

فغالبًا الـ CPU مشبع.

---

### D بكثرة

إذا وجدت عمليات كثيرة في:

```
D
```

فهذا أخطر عادة من ارتفاع الـ CPU.

غالبًا يشير إلى:

- Storage بطيء
- NFS متوقف
- iSCSI مشكلة
- Disk I/O bottleneck

وهي من أول الأشياء التي أبحث عنها عند تشخيص بطء Odoo أو PostgreSQL.

---

### Z (Zombie)

إذا وجدت:

```
Z
```

فهذا يعني وجود Processes انتهت ولم يقم الأب بجمع نتائجها (reap).

يمكن فحصها بـ:

```
ps aux | awk '$8 ~ /Z/'
```

إذا زاد عددها بشكل ملحوظ فغالبًا يوجد Bug في التطبيق أو الـ Parent Process.

---

في مخرجاتك الحالية لا أرى أي شيء مقلق:

- Odoo Processes → `S` (طبيعي)
- Kernel Workers → `I` (طبيعي)
- لا توجد `D`
- لا توجد `Z`
- لا توجد عمليات عالقة في `R`

لذلك من زاوية حالات العمليات فقط، النظام يبدو طبيعيًا.


[Q]
بعض مخرجاتى

فسرها 
```

488607  488604 SNl  /opt/odoo/odoo11_venv/bin/python3.7 /opt/odoo/TAKAFOL-ADDONS/odoo/odoo-bin -c /etc/odoo/takafol-server-dev.conf --logfile=/var/log/odoo/takafol-dev-exp-sa-com.log
 488608  488604 SNl  /opt/odoo/odoo11_venv/bin/python3.7 /opt/odoo/TAKAFOL-ADDONS/odoo/odoo-bin -c /etc/odoo/takafol-server-dev.conf --logfile=/var/log/odoo/takafol-dev-exp-sa-com.log
 488609  488604 SNl  /opt/odoo/odoo11_venv/bin/python3.7 /opt/odoo/TAKAFOL-ADDONS/odoo/odoo-bin -c /etc/odoo/takafol-server-dev.conf --logfile=/var/log/odoo/takafol-dev-exp-sa-com.log
 488610  488604 SNl  /opt/odoo/odoo11_venv/bin/python3.7 /opt/odoo/TAKAFOL-ADDONS/odoo/odoo-bin gevent -c /etc/odoo/takafol-server-dev.conf --logfile=/var/log/odoo/takafol-dev-exp-sa-com.
 488614  488604 SNl  /opt/odoo/odoo11_venv/bin/python3.7 /opt/odoo/TAKAFOL-ADDONS/odoo/odoo-bin -c /etc/odoo/takafol-server-dev.conf --logfile=/var/log/odoo/takafol-dev-exp-sa-com.log



```


## 1) معنى الأعمدة

أنت غالبًا تستخدم:

```
ps -eo pid,ppid,stat,cmd
```

يعني:

- **PID** = رقم العملية (488607)
- **PPID** = الأب (488604)
- **STAT** = حالة العملية (SNl)
- **CMD** = الأمر الذي شغّل العملية

---

## 2) تفكيك الحالة SNl

هذه أهم نقطة:

```
SNl
```

كل حرف له معنى:

### S = Sleeping

- العملية في وضع انتظار
- ليست تستهلك CPU
- تنتظر request / I/O / event

✔ طبيعي جدًا في Odoo

---

### N = Low priority (nice value)

- العملية تعمل بـ priority أقل من الطبيعي
- يعني النظام يعطيها CPU أقل مقارنة بعمليات أخرى

🔹 هذا غالبًا يحدث إذا:

- الخدمة بدأت بـ nice value
- أو systemd/launcher مخصص للـ Odoo

✔ ليس مشكلة غالبًا  
❗ لكن قد يؤثر على الأداء تحت الضغط

---

### l = Multi-threaded process

- العملية تستخدم threads متعددة
- وهذا طبيعي جدًا في Odoo لأنه يعتمد على:
    - workers
    - gevent (async)
    - threads للـ DB / HTTP

✔ هذا طبيعي ومطلوب

---

## 3) ما الذي يعنيه هذا عمليًا في Odoo؟

أنت عندك:

```
PPID = 488604
```

يعني يوجد **Parent process رئيسي** شغال (master Odoo process)

والباقي:

```
488607488608488609488610 (gevent)488614
```

كلهم **children workers**

### هذا الشكل يعني:

### 👉 Odoo running في multi-worker mode

وليس single process

---

## 4) وجود gevent

عندك:

```
odoo-bin gevent
```

هذا مهم جدًا:

### gevent يعني:

- asynchronous event loop
- handling long polling / chat / bus
- تحسين real-time features

✔ يدل أن:

- Odoo عندك فيه real-time features مفعلة
- أو longpolling service شغال

---

## 5) لماذا كلهم SNl وليس R؟

هذا طبيعي جدًا في Odoo production/dev:

- Odoo workers لا تشتغل 100% من الوقت
- أغلب الوقت:
    - تنتظر HTTP request
    - أو DB query
    - أو event من bus

---

## 6) هل يوجد مشكلة هنا؟

من هذه المخرجات فقط:

### ❌ لا يوجد مؤشر مشكلة

لكن نلاحظ:

### ⚠️ point worth checking

#### 1) وجود N (nice)

قد يعني:

```
CPU priority منخفض
```

لو عندك بطء في Odoo، هذا أول شيء تفحصه.

تأكد:

```
ps -o pid,ni,pri,cmd -p 488607
```

---

#### 2) عدد workers قليل أو غير واضح

أنت عندك ~5 processes فقط.

في Odoo 11 هذا غالبًا يعني:

- workers = 2 أو 3 أو 4

ولو السيرفر عليه ضغط (زي enterprise):

👉 هذا ممكن يكون bottleneck

---

## 7) كيف أقرأ الصورة الكاملة؟

هذا هو التفسير الهندسي:

- Parent PID 488604 = Odoo master
- Children = workers
- gevent = async longpolling worker
- S = idle waiting
- N = low priority scheduling
- l = multi-threaded runtime


---

[Q]
ما هو odoo-bin gevent

[A]

`odoo-bin gevent` هو ببساطة **وضع تشغيل داخل Odoo يستخدم مكتبة gevent بدل التنفيذ العادي**.

خلّينا نفهمها بشكل عملي:

---

## 1) ما هو gevent أصلًا؟

gevent هي مكتبة Python تعمل بنظام:

- **Async / Non-blocking I/O**
- تعتمد على **greenlets** (خفيفة جدًا مقارنة بالـ threads)
- تستخدم “event loop” بدل تنفيذ request بشكل متسلسل

يعني بدل ما العملية “تستنى” I/O (زي DB أو HTTP)، تقدر تخدم requests أخرى في نفس الوقت.

---

## 2) ماذا يعني `odoo-bin gevent`؟

داخل Odoo، تشغيل:

```
odoo-bin gevent
```

يعني:

> تشغيل Odoo في وضع يعتمد على gevent لخدمة بعض الخدمات غير المتزامنة (خصوصًا longpolling / bus)

---

## 3) أين يستخدم Odoo gevent فعليًا؟

ليس كل Odoo يعمل بـ gevent، بل يستخدمه غالبًا في:

### 🔹 1) Longpolling / Bus

مثل:

- chat في الـ Discuss
- notifications
- real-time updates
- bus service

### 🔹 2) Real-time features

أي حاجة تحتاج:

- push updates بدل refresh
- connection مفتوحة فترة طويلة

---

## 4) الفرق بين Odoo normal و gevent

### 🔴 الوضع العادي (workers)

- كل request = process/thread
- blocking I/O
- مناسب لمعظم العمليات

### 🟢 gevent mode

- async handling
- connection ممكن تفضل open
- مناسب لـ real-time فقط

---

## 5) لماذا يظهر عندك كـ process منفصل؟

في مخرجاتك:

```
odoo-bin gevent -c ...conf
```

هذا يعني:

👉 عندك **process مستقل شغال كـ longpolling server**

وغالبًا Odoo setup عندك فيه:

- main Odoo workers
- - gevent worker منفصل

---

## 6) هل هو مهم؟

نعم جدًا، لأنه مسؤول عن:

- إشعارات فورية
- chat
- live updates في UI

بدونه:

- Odoo سيظل يعمل
- لكن “real-time features” قد تتعطل أو تبقى بطيئة

---

## 7) هل هو مشكلة أو خطر؟

❌ لا، ليس مشكلة

لكن ممكن يكون غير مضبوط إذا:

### ⚠️ لو منفذ longpolling غلط

- UI notifications تتأخر
- chat لا يعمل realtime

### ⚠️ لو CPU عالي

- gevent loop يتأثر

---

## 8) كيف يتم تشغيله عادة؟

في إعدادات Odoo يكون شيء مثل:

```
longpolling_port = 8072workers = 4
```

ثم يتم تشغيل gevent server على port منفصل غالبًا.

---

## 9) الخلاصة

`odoo-bin gevent` =

> جزء من Odoo مسؤول عن الـ real-time communication باستخدام async event loop بدل التنفيذ التقليدي

---


[Q]
كيف يتم تشغيله

[A]

تشغيل `odoo-bin gevent` يتم كجزء من **تشغيل Odoo في وضع real-time (longpolling server)**، وغالبًا لا يتم تشغيله يدويًا في الإنتاج إلا إذا كنت تدير الـ setup بنفسك.

خليني أوضحها بشكل عملي جدًا:

---

# 1) الفكرة الأساسية

Odoo عادة يعمل بــ 3 أجزاء (في production):

### 1) Odoo main server (workers)

```
odoo-bin -c config.conf
```

### 2) Longpolling / gevent server

```
odoo-bin gevent -c config.conf
```

### 3) PostgreSQL (خارجي)

---

# 2) كيف يتم تشغيل gevent فعليًا؟

## الطريقة المباشرة (Manual)

```
python3 odoo-bin gevent -c /etc/odoo/odoo.conf
```

أو حسب venv:

```
/opt/odoo/venv/bin/python3 odoo-bin gevent -c /etc/odoo/odoo.conf
```

---

# 3) كيف يعمل داخليًا؟

عند تشغيل:

```
odoo-bin gevent
```

هو يقوم بـ:

- تشغيل HTTP server مختلف عن main Odoo
- يستخدم gevent
- يفتح port خاص بـ longpolling (غالبًا 8072)
- يتعامل مع:
    - bus service
    - notifications
    - chat
    - real-time updates

---

# 4) كيف يتم تشغيله في production (الأهم)

عادة لا تشغله يدويًا، بل عبر:

## systemd service

مثال:

```
[Unit]Description=Odoo Gevent Longpolling[Service]User=odooExecStart=/opt/odoo/venv/bin/python3 /opt/odoo/odoo-bin gevent -c /etc/odoo/odoo.confRestart=always
```

ثم:

```
systemctl start odoo-geventsystemctl enable odoo-gevent
```

---

# 5) أو داخل نفس السيرفر لكن منفصل عن Odoo

### Odoo main:

```
odoo-bin -c odoo.conf
```

### Gevent:

```
odoo-bin gevent -c odoo.conf
```

---

# 6) شرط مهم جدًا (Configuration)

لازم في config:

```
workers = 4longpolling_port = 8072
```

---

# 7) كيف يربط بينهما؟

في nginx عادة:

```
location /longpolling {    proxy_pass http://127.0.0.1:8072;}
```

وباقي Odoo:

```
proxy_pass http://127.0.0.1:8069;
```

---

# 8) لماذا يظهر عندك كعملية منفصلة؟

لأن setup عندك فيه:

- Odoo main process (workers)
- - gevent process مستقل

يعني أنت تستخدم:

👉 **multi-process architecture (production-like setup)**

---

# 9) أهم نقطة DevOps

إذا gevent مش شغال:

- chat يتأخر
- notifications لا تعمل real-time
- bus events تفشل

إذا شغال غلط:

- CPU spikes
- memory leaks في long connections

---

# الخلاصة

تشغيله يتم عبر:

```
odoo-bin gevent -c config.conf
```

وغالبًا:

- يُشغل كـ service مستقل
- على port منفصل (8072)
- يستخدم gevent async server
- مسؤول عن real-time features فقط

----

[Q]
أرسم لي architecture كاملة لـ Odoo عندي (workers + gevent + nginx + postgres)

[A]

تمام — بناءً على اللي عندك (Odoo 11 + systemd + gevent process + config file + workers + likely nginx + postgres)، دي صورة **architecture واقعية قريبة جدًا من نظامك الحالي**.

هقسمها لك بشكل DevOps واضح:

---

# 🧱 Odoo Architecture عندك (Full View)
![IMG-20260603165840376](../../../../Attachment/IMG-20260603165840376.png)

---

# ⚙️ 1) Odoo Main Server (Workers)

هذا عندك فعليًا:

```
odoo-bin -c takafol-server-dev.conf
```

### وظيفته:

- HTTP requests
- business logic
- ORM
- rendering UI

### خصائصه:

- multi-process (workers)
- synchronous
- يعتمد على CPU + DB

---

# ⚡ 2) Gevent Server (Longpolling)

عندك process منفصل:

```
odoo-bin gevent
```

### وظيفته:

- Real-time communication:
    - chat
    - notifications
    - bus events
    - live updates

### يعتمد على:

gevent

### مميزاته:

- async
- long-lived connections
- event-driven

---

# 🌐 3) Nginx Layer (Reverse Proxy)

غالبًا عندك:

```
client → nginx → odoo              → gevent
```

### routing:

## main Odoo:

```
/ → http://127.0.0.1:8069
```

## longpolling:

```
/longpolling → http://127.0.0.1:8072
```

---

# 🗄️ 4) PostgreSQL

PostgreSQL

### وظيفته:

- storage layer
- transactions
- locking
- ORM backend

### يتعامل مع:

- Odoo workers مباشرة
- gevent لا يتعامل مباشرة إلا عبر requests

---

# 🔁 Flow كامل Request

## مثال: User فتح صفحة في Odoo

```
User ↓Nginx ↓Odoo Worker ↓PostgreSQL ↓Response ↓User
```

---

## مثال: Chat / Notification (Real-time)

```
User ↓Nginx ↓Gevenet server (longpolling) ↓Event bus ↓Push update to browser
```

---

# 🧠 أهم نقطة في architecture عندك

أنت عندك **2 execution planes**:

---

## 🟢 1. Synchronous Plane

- Odoo workers
- requests / business logic

---

## 🔵 2. Asynchronous Plane

- gevent server
- events / notifications

---

# ⚠️ نقطة مهمة جدًا (from your setup)

من اللي ظهر عندك قبل كده:

👉 gevent **مش ظاهر في systemd service الأساسي**

يعني محتمل عندك:

### ⚠️ split configuration

- service للـ Odoo
- process منفصل للـ gevent (untracked أو secondary service)

---

# 🚨 المخاطر المحتملة في architecture الحالية

## 1. Port mismatch

لو nginx مش مربوط صح بـ 8072

→ notifications لا تعمل

---

## 2. Orphan gevent process

لو gevent مش managed بـ systemd

→ لا restart + memory leaks

---

## 3. Workers under-provisioned

لو workers قليلة مقارنة بالload

→ slow UI

---

# 📊 تحسين architecture (Best Practice)

الأفضل يكون:

```
systemd ├── odoo.service (workers) └── odoo-gevent.service (longpolling)nginx ├── / → 8069 └── /longpolling → 8072
```

---

# 🧩 الخلاصة

Architecture عندك هي:

✔ Nginx reverse proxy  
✔ Odoo multi-worker backend  
✔ Separate gevent longpolling process  
✔ PostgreSQL backend

لكن يوجد احتمال:

⚠️ gevent مش managed بشكل رسمي في systemd عندك

---


-----

![IMG-20260611160337819](../../../../Attachment/IMG-20260611160337819.png)

هناك عناصر لم تشرحها 
موجودة لدى فى نظامى

لقطة الشاشة التي أرسلتها من السيرفر لديك ممتازة جداً وتوضح واجهة `atop` بكامل تفاصيلها الحقيقية والمتقدمة. هناك بالفعل اختصارات وأعمدة تظهر في لقطة الشاشة لم نتطرق إليها في الشرح العام المبسط.

دعنا نكشف أسرار هذه الرموز المتقدمة في نظامك، مقسمة بين النصف العلوي والسفلي:

## أولاً: النصف العلوي (إحصائيات النظام المتقدمة)

### 1. اختصارات سطور الـ CPU (في أعلى اليسار):

النظام لديك يحتوي على **8 أنوية معالج (8 Cores)**، ولذلك تجد سطر `CPU` العام، يليه 8 أسطر تبدأ بكلمة `cpu` بحروف صغيرة (كل سطر يمثل نواة منفصلة من `cpu000` إلى `cpu007`).

- **`irq`:** النسبة التي يستهلكها المعالج في التعامل مع "طلبات المقاطعة للأجهزة" (Hardware Interrupts) مثل كارت الشبكة أو الهارد ديسك. (عندك قيمتها منخفضة `1%` إلى `2%` وهذا ممتاز).
    
- **`steal`:** تظهر `0%` عندك. وهي مهمة جداً لأن السيرفر لديك عبارة عن **ماكينة افتراضية (VPS / VM)**. الـ `steal` يعبر عن نسبة الوقت الذي يحتاجه سيرفرك من المعالج الحقيقي ولكن "الـ Hypervisor المضيف" يرفض إعطاءه له لأنه مشغول مع سيرفرات مستخدمين آخرين على نفس الجسد المادي. (بما أنها `0%` فالـ Provider المضيف ملتزم بمواردك بالكامل).
    

### 2. سطر الـ PSI (Pressure Stall Information) - ميزة حديثة في لينكس:

هذا السطر يراقب "معدل الاختناق" الفعلي للنظام ويظهر باللون الأخضر `some 27%`:

- **`cpusome`:** يخبرك بأن هناك عمليات تعطلت لبعض الوقت بنسبة `27%` بسبب انتظار المعالج.
    
- **`memsome` / `memfull`:** تعني اختناق العمليات بسبب انتظار الرام. (عندك `0%` الرامات مستقرة جداً).
    
- **`iofull`:** الاختناق بسبب انتظار القراءة والكتابة من الهارد (I/O).
    

### 3. أرقام سطر الـ DSK (القرص الصلب):

- **`vda`:** هذا اسم الهارد ديسك الافتراضي لديك (Virtual Disk A).
    
- **`busy 1%`:** القرص مستريح تماماً ولا يعاني من أي ضغط قراءة أو كتابة حالياً.
    

## ثانياً: النصف السفلي (أعمدة جدول العمليات المتقدمة)

هذا الجدول يختلف عن `htop`؛ حيث يفصّل أداء العملية داخل النواة بدقة:

- **`CID` (Container ID):** يظهر عندك `host` أو `?`. هذا العمود يخبرك ما إذا كانت العملية تعمل داخل حاوية (Docker Container) أم تعمل على السيرفر مباشرة (Host). بما أن كلها `host` فعمليات Odoo تعمل مباشرة على النظام الأساسي.
    
- **`SYSCPU` & `USRCPU`:** `atop` يفصل استهلاك المعالج للعملية الواحدة:
    
    - **`USRCPU`:** الوقت الذي قضته العملية في تشغيل كود بايثون وOdoo نفسه (نلاحظ أعلى عمليتين تستهلكان حوالي `5.12s` و `5.01s`).
        
    - **`SYSCPU`:** الوقت الذي طلبته العملية من نواة النظام (Kernel) لخدمتها (مثل فتح ملفات أو اتصالات شبكة).
        
- **`RDELAY` (Run Delay):** الوقت الذي قضته العملية وهي "جاهزة تماماً للعمل" ولكنها كانت **منتظرة في الطابور** حتى يفرغ لها المعالج. العملية رقم `2626034` انتطرت `6.50s` لكي يحين دورها.
    
- **`VGROW` & `RGROW` (Virtual & Resident Growth):** مقدار زيادة استهلاك العملية للذاكرة (الافتراضية والحقيقية) خلال آخر 10 ثوانٍ (فترة التحديث). نلاحظ العملية `2626832` سحبت فجأة `50.0M` رامات حقيقية في هذه اللحظة.
    
- **`RDDSK` & `WRDSK` (Read & Write Disk):** حجم البيانات التي قرأتها أو كتبتها هذه العملية على الهارد ديسك خلال الـ 10 ثوانٍ الماضية. العملية الأولى كتبت `144.0K` والثانية `156.0K`.
    
- **`RUID` & `EUID` (Real & Effective User ID):** اسم المستخدم الذي أطلق العملية والمستخدم الفعلي الصلاحيات (عندك مستخدم اسمه `odoo14` ومستخدم لعمليات أخرى اسمه `odoo`).
    
- **`THR` (Threads):** عدد الخيوط (Threads) التي تفرعت من هذه العملية. نلاحظ أن عمليات بايثون الخاصة بـ Odoo في الأعلى منقسمة إلى `9` خيوط لتعمل بالتوازي.
    
- **`CPUNR`:** رقم النواة المحددة (من الـ 8 أنوية) التي قامت بمعالجة هذه العملية في هذه اللحظة بالذات (مثلاً العملية الأولى تولت أمرها النواة رقم `1` والثانية النواة رقم `3`).
    

### قراءة سريعة لـ "حالة السيرفر" من خلال صورتك:

السيرفر لديك يعمل حالياً تحت **حمل متوسط إلى عالي نسبياً على المعالج**، هناك عمليتان `python3` (تحت مستخدم `odoo14`) تستهلكان معاً أكثر من `100%` من طاقة نواة المعالج (`54%` و `53%`). لكن الرامات والهارد ديسك (`busy 1%`) في حالة راحة تامة ومستقرة جداً.


[Q]

كيف اعرف الbotollneck من البيانات

[A]



حديد **عنق الزجاجة (Bottleneck)** من خلال بيانات `atop` هو المهارة الأساسية لأي مهندس نظام (DevOps / SysAdmin). النواة (Kernel) في لينكس تسهل عليك هذه المهمة جداً عبر أداة `atop` باستخدام **"قاعدة الألوان"**.

إذا كان السيرفر يعاني، سيقوم `atop` بتلوين السطر المسؤول عن المشكلة باللون **الأحمر** (مرحلة خطرة جداً) أو **الأزرق/السيان** (مرحلة تحذيرية).

لكي تحدد "عنق الزجاجة" بنفسك وبشكل علمي من البيانات الموجودة في شاشتك، عليك تتبع **المشتبه بهم الأربعة (The Big Four)** بالترتيب التالي:

## 1. هل المعالج هو عنق الزجاجة؟ (CPU Bottleneck)

انظر إلى السطر الأول `CPU` والأسطر التي تليه:

- **العلامة:** إذا وجدت نسبة الـ `user` أو `sys` مرتفعة جداً وتتخطى (80% إلى 90%)، والـ `idle` قريبة من `0%`.
    
- **التحقق من جدول العمليات:** انزل للنصف السفلي من الشاشة وانظر لعمود **`CPU`** للعمليات. في صورتك مثلاً، أعلى عمليتين يستهلكان `54%` و `53%`. لو ارتفعت هذه الأرقام لتصبح العمليات تستهلك `100%` أو أكثر بشكل مستمر، فهنا المعالج هو عنق الزجاجة.
    
- **الحل:** إما تحسين كود البرمجيات (Odoo/Python)، أو ترقية السيرفر لزيادة عدد الأنوية (Cores).
    

## 2. هل الرامات هي عنق الزجاجة؟ (RAM Bottleneck)

انظر إلى سطري `MEM` و `SWP`:

- **العلامة:** إذا رأيت عمود **`free`** في سطر `MEM` يقل عن قيم صغيرة جداً (بالـ Megabytes)، وتزامن ذلك مع تحول سطر **`SWP` (Swap)** إلى اللون الأحمر وبدأت قيم الـ `SWP` المستهلكة في الارتفاع.
    
- **التحقق من جدول العمليات:** انظر لعمود **`RGROW`** (معدل نمو الرام لحظياً). ستجد العملية التي تلتهم الرام يرتفع رقمها بسرعة (مثل `100M` أو `500M` في التحديث الواحد).
    
- **النتيجة:** عندما تنفد الرام، سيبطء السيرفر تماماً لأن الهارد ديسك يحاول محاكاة الرام (Swapping)، وقد ينتهي الأمر بتدخل النواة وقتل عملية الـ Odoo أو قاعدة البيانات تلقائياً لحماية النظام (OOM Killer).
    

## 3. هل الهارد ديسك هو عنق الزجاجة؟ (I/O Bottleneck)

هذا هو أخطر أنواع عنق الزجاجة وأكثرها خفاءً، ويحدث بكثرة مع قواعد البيانات (PostgreSQL/MySQL):

- **العلامة الأولى (في سطر الـ CPU):** انظر لعمود **`wait`** في سطر المعالج العلوي. إذا وجدته مرتفعاً (مثلاً `30%` أو `50%`)، فهذا يعني أن المعالج "عاطل عن العمل" واقف يضع يده على خده منتظراً الهارد ديسك ليرد عليه.
    
- **العلامة الثانية (في سطر الـ DSK):** انظر لسطر الهارد لديك (مثل `vda` في الصورة)، وركز على عمود **`busy`**. في صورتك النسبة `1%` (ممتازة)، لكن لو رأيتها `90%` أو `100%` باللون الأحمر، فهذا هو عنق الزجاجة قاطعاً.
    
- **التحقق من جدول العمليات:** انظر لعمودي **`RDDSK`** (القراءة من القرص) و **`WRDSK`** (الكتابة على القرص) لتكتشف أي عملية Odoo أو قاعدة بيانات تقوم بعمليات استعلام (Queries) ضخمة وغير محسنة ترهق الهارد.
    

## 4. هل الشبكة هي عنق الزجاجة؟ (Network Bottleneck)

انظر لأسطر الـ `NET`:

- **العلامة:** انظر لعمود السرعة ونسب الاستهلاك لكروت الشبكة المتصلة بالإنترنت (مثل `eth0` أو `eth1`). إذا وجدت معدل نقل البيانات (`si` للاستقبال و `so` للإرسال) يقترب من الحد الأقصى لسرعة كارت السيرفر (مثلاً يستهلك `100 Mbps` كاملة على كارت حدّه الأقصى `100 Mbps`).
    
- **النتيجة:** السيرفر سيرفض أو يؤخر طلبات المستخدمين القادمين من الخارج بسبب اختناق الأنبوب الناقل للبيانات.
    

### ملخص سريع لكيفية قراءة شاشتك الحالية:

إذا طبقنا هذه القواعد على صورتك الحالية، نجد الآتي:

1. **الرامات وهارد ديسك:** مستقرين تماماً (`busy 1%` للقرص، والـ Swap هو `0.0M` يعني لا يوجد أي اختناق ذاكرة).
    
2. **المعالج (CPU):** هو العنصر الوحيد الذي عليه العين حالياً، حيث أن الـ `Load Average` (في سطر `CPL`) هو `2.20` لدقيقة واحدة، وهناك عمليات `python3` تسحب طاقة لا بأس بها، لكنه لم يصل بعد لمرحلة الاختناق (عنق الزجاجة) لأن النواة ما زال لديها `idle` (وقت راحة) بنسبة تفوق `50%` على معظم الأنوية.
    

النظام لديك حالياً يعمل بشكل متزن وصحي!

---


[Q]
وكون PSI cpusome 27% 
ما دلالته واين الخطورة

[A]

ظهور قيمة **`cpusome 27%`** في سطر الـ **PSI** (Pressure Stall Information) هو مؤشر متقدم ومهم جداً. لفهم دلالته وأين تكمن الخطورة، يجب أولاً أن نفهم ما الذي تقيسه هذه الميزة الذكية في نواة لينكس (والتي تم تطويرها في الأصل بواسطة مهندسي فيسبوك لإدارة السيرفرات الضخمة).

### أولاً: ما هي دلالة `cpusome 27%`؟

أنظمة المراقبة التقليدية (مثل `htop` أو سطر الـ `CPU` العادي) تخبرك بنسبة استهلاك المعالج، لكنها لا تخبرك **مدى تأثير هذا الاستهلاك على سرعة البرامج**. وهنا يأتي دور الـ PSI.

- **التعريف الدقيق:** هذه النسبة تعني أنه خلال الـ 10 ثوانٍ الماضية (فترة التحديث)، هناك **بعض (Some)** العمليات أو الخيوط (Threads) في النظام قضت **27% من وقتها عاطلة ومجمدة تماماً**، ليس لأنها تنتظر بيانات من الهارد ديسك أو الشبكة، بل لأنها **تنتظر دورها لتدخل إلى المعالج (CPU)**، حيث كانت كل أنوية المعالج الثمانية مشغولة بالكامل بعمليات أخرى في تلك اللحظات.
    
- **بالمثال العملي:** لو كان هناك طلب (Request) قادم لسيرفر الـ Odoo يستغرق في الوضع الطبيعي ثانية واحدة لمعالجته، فبسبب هذا الاختناق المستمر بنسبة 27%، قد يستغرق هذا الطلب حوالي **1.3 ثانية** لأن بايثون يضطر للتوقف والانتظار في الطابور كثيراً قبل أن يفرغ له المعالج.
    

### ثانياً: أين تكمن الخطورة؟

الرقم الحالي (`27%`) في بيئات العمل يعتبر في **المنطقة الصفراء (مرحلة التحذير/الحمل العالي)** وليس مرحلة الخطر الشديد بعد، وتظهر الخطورة في نقطتين رئيسيتين:

#### 1. بطء استجابة النظام للمستخدمين (Latency / Sluggishness)

بما أن العمليات تنتظر في الطابور بنسبة تقارب الثلث (27%)، سيبدأ مستخدمو نظام Odoo أو المواقع المستضافة على السيرفر بالشعور بـ **"ثقل أو تأخير"** أثناء تنقلهم بين الصفحات أو عند استخراج التقارير، لأن المعالج مضغوط ويقوم بعملية تسمى **Context Switching** (تبديل السياق) بكثافة للتنقل بين العمليات المعلقة.

#### 2. خطر "تأثير كرة الثلج" (Snowball Effect)

الخطورة الحقيقية تحدث إذا ارتفع هذا الرقم وتخطى الـ **50% أو 60%** (حيث سيتحول لون السطر في `atop` إلى الأحمر). في تلك الحالة:

- الطلبات الجديدة تأتي للسيرفر (من المتصفح أو الـ Nginx).
    
- المعالج مشغول ولا يستطيع تلبية الطلبات القديمة أصلاً.
    
- تتراكم الطلبات في الطابور (Queue)، مما يؤدي إلى امتلاء الذاكرة العشوائية (RAM) فجأة، وقد ينتهي الأمر بتهنيج السيرفر بالكامل أو سقوط خدمة الـ Odoo وظهور خطأ **502 Bad Gateway**.
    

### كيف تربط هذا الرقم بجدول العمليات في صورتك؟

إذا نظرت لأسفل الشاشة في صورتك، ستجد السبب بوضوح:

- هناك عمليتان `python3` (PIDs: 2620561, 2620562) تستهلكان `54%` و `53%` من المعالج.
    
- انظر لعمود **`RDELAY` (Run Delay)** للعملية رقم `2626034`؛ ستجد مكتوباً أمامه **`6.50s`**! هذا يعني أن هذه العملية وحدها تأخرت وتأجلت لمدة 6.5 ثانية كاملة خلال العشر ثوانٍ الماضية بسبب زحمة المعالج. هذا التأخير هو المتسبب المباشر في ظهور نسبة الـ `27%` في الأعلى.
    

### الخلاصة:

السيرفر حالياً **يعمل بكفاءة مقبولة ولكن تحت ضغط (Under Load)**. الرقم `27%` يخبرك كمهندس نظام: _"انتبه، المعالج بدأ يصبح عنق زجاجة، وإذا زاد عدد المستخدمين أو العمليات في نفس الوقت، قد تبدأ المشاكل الفعلية"_. الوضع يحتاج لمراقبة لمعرفة ما إذا كان هذا الضغط مؤقتاً (بسبب تقرير ضخم مثلاً) أم مستمراً طوال اليوم ويتطلب ترقية المعالج.


[Q]

هل ممكن فى cmd فى atop ان يعرض المشغل بالكامل وليس كلمة 
السطر كامل يكون مشابه لي
/opt/odoo16/odoo16-venv/bin/python3 /opt/odoo16/odoo-16.0/odoo-bin -c /etc/odoo16/ensan-society-odex25-donation-server-preprod.conf 

هل ممكن فى cmd فى atop ان يعرض المشغل بالكامل وليس كلمة

السطر كامل يكون مشابه لي

/opt/odoo16/odoo16-venv/bin/python3 /opt/odoo16/odoo-16.0/odoo-bin -c /etc/odoo16/ensan-society-odex25-donation-server-preprod.conf

نعم، يمكنك فعل ذلك في `atop` وبمنتهى السهولة. بشكل افتراضي، يقوم `atop` باختصار مسار التشغيل (Command line) ليعرض اسم المفسر فقط (مثل `python3`) حتى يحافظ على اتساق الجدول وتوفير مساحة للأعمدة الأخرى.

لكي تجعله يعرض **الأمر كاملاً وبالمسار التفصيلي** (Full Command Line) مثلما يظهر في `ps` تماماً، لديك طريقتان:

### الطريقة 1: أثناء تشغيل البرنامج (اضغط على حرف `c`)

إذا كنت تفتح `atop` حالياً وتنظر إلى الشاشة:

1. اضغط على زر **`c`** (بحروف صغيرة وهو اختصار لـ **Command**) على لوحة المفاتيح.
    
2. ستلاحظ فوراً أن الجدول أعاد ترتيب نفسه، واختفت بعض الأعمدة الرقمية الفرعية لتفسح المجال لعمود الـ **`COMMAND LINE`** ليعرض السطر كاملاً بالمسارات والـ Arguments والمجلدات كما أردت تماماً.
    

> 💡 **نصيحة تنقل:** بما أن السطر قد يكون طويلاً جداً ويتعدى حدود الشاشة، يمكنك استخدام **الأسهم اليمين واليسار (→ و ←)** على لوحة المفاتيح لعمل سكرول (Scroll) أفقي وقراءة بقية السطر والـ Configuration file المتصل بالخدمة.

### الطريقة 2: فتح `atop` مباشرة في هذا الوضع من البداية

إذا كنت تريد فتح البرنامج من سطر الأوامر وهو يعرض المسارات الكاملة مباشرة بدون الضغط على أي أزرار داخلية، أضف الخيار `-c` عند التشغيل:

Bash

```
atop -c
```

وإذا كنت تستخدمه لفتح ملفات اللوج القديمة (العودة بالزمن) وتريد المسارات كاملة:

Bash

```
atop -r /var/log/atop/atop_20260611 -c
```

### طرق إضافية مفيدة للفلترة (بما أن لديك 23 خدمة):

بما أن السطور ستصبح طويلة والخدمات كثيرة، هناك زران سيسهلان عليك حياتك جداً في هذه الشاشة:

- **حرف `P` (Shift + p):** يتيح لك كتابة اسم عملية معينة ليفلتر الشاشة عليها فقط (اكتب `python` أو `odoo` واضغط Enter ليخفي أي شيء آخر).
    
- **حرف `U` (Shift + u):** يتيح لك الفلترة باسم المستخدم (اكتب `odoo14` ليعرض فقط الخدمات التابعة لهذا المستخدم).
