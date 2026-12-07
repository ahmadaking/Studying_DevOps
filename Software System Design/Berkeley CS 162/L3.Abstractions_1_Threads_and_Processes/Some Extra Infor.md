الأمر:

```
ulimit -s
```

بيعرض **Stack Size Limit**، يعني الحد الأقصى لحجم الـ Stack المسموح به لكل Thread أو Process وفقًا لإعدادات النظام.

النتيجة عندك:

```
8192
```

معناها **8192 KB = 8 MB**.

## **1. يعني إيه Stack؟**

الـ Stack جزء من الذاكرة بيُستخدم أثناء تنفيذ البرامج لتخزين معلومات مؤقتة، مثل:

- Function call frames.
    
- Local variables (بعض المتغيرات المحلية).
    
- Return addresses.
    
- Function parameters وبعض بيانات التنفيذ.
    

مثال Python مبسط:

```
def calculate():    x = 10    y = 20    return x + ycalculate()
```

عند استدعاء `calculate()`، بيتم إنشاء Stack Frame للاستدعاء، وبعد انتهاء الدالة يتم التخلص منه.

![](Attachments/file-20261205133538115.png)

## **2. هل 8 MB رقم كبير أم صغير؟**

8 MB قيمة شائعة كـ Stack Size Limit على أنظمة Linux، وهي غالبًا كافية لمعظم التطبيقات العادية.

لكن ممكن تواجه مشكلة لو عندك:

- Deep recursion (استدعاءات متداخلة بعمق كبير).
    
- Functions بتستخدم Stack memory بكثافة.
    
- برامج C/C++ فيها Local Arrays كبيرة.
    
- Threads تحتاج Stack أكبر من المعتاد.
    

## **3. إزاي تشوف باقي حدود النظام؟**

```
ulimit -a
```

لعرض Stack Size:

```
ulimit -s
```

لتغيير الحد مؤقتًا في الـ Shell الحالي إلى 16 MB:

```
ulimit -s 16384
```

وللتحقق:

```
ulimit -s
```

## **4. علاقتها بالـ DevOps وLinux**

الموضوع مهم لأنك كـ DevOps Engineer محتاج تفهم إن موارد الـ Process مش مقتصرة على RAM وCPU فقط.

فيه Limits أخرى مثل:

|Limit|المعنى|
|---|---|
|`ulimit -s`|Stack size|
|`ulimit -n`|Open file descriptors|
|`ulimit -u`|Maximum user processes|
|`ulimit -c`|Core dump size|
|`ulimit -v`|Virtual memory|

**نقطة مهمة:** قيمة `8192` هنا هي الحد الأقصى للـ Stack بالـ KB، وليست حجم الـ Stack المستخدم حاليًا.

وده فرق مهم جدًا في فهم Linux Process Memory Management.

>[!Note]

```bash
vscode ➜ .../AWS-SAA-Examples/Terraform_scripts/03 - Basics/aws-backend
(docs/aws-architecture-blueprint) $ ulimit -a
real-time non-blocking time  (microseconds, -R) unlimited
core file size              (blocks, -c) 0
data seg size               (kbytes, -d) unlimited
scheduling priority                 (-e) 0
file size                   (blocks, -f) unlimited
pending signals                     (-i) 31323
max locked memory           (kbytes, -l) unlimited
max memory size             (kbytes, -m) unlimited
open files                          (-n) 1048576
pipe size                (512 bytes, -p) 8
POSIX message queues         (bytes, -q) 819200
real-time priority                  (-r) 0
stack size                  (kbytes, -s) 8192
cpu time                   (seconds, -t) unlimited
max user processes                  (-u) unlimited
virtual memory              (kbytes, -v) unlimited
file locks                          (-x) unlimited


vscode ➜ .../AWS-SAA-Examples/Terraform_scripts/03 - Basics/aws-backend
(docs/aws-architecture-blueprint) $ ulimit -u
unlimited


vscode ➜ .../AWS-SAA-Examples/Terraform_scripts/03 - Basics/aws-backend
(docs/aws-architecture-blueprint) $ ulimit -c
0


vscode ➜ .../AWS-SAA-Examples/Terraform_scripts/03 - Basics/aws-backend
(docs/aws-architecture-blueprint) $ ulimit -v
unlimited
```

ممتاز. خلينا نحلل النتائج دي من منظور Linux Systems Engineering، مش مجرد حفظ أوامر.

أنت حاليًا بتفحص **Resource Limits الخاصة بالـ Shell Process** داخل VS Code Dev Container.

## **1. تحليل النتائج**

|Limit|القيمة عندك|معناها|
|---|---|---|
|Stack size (`-s`)|8192 KB|حد الـ Stack هو 8 MB|
|Open files (`-n`)|1,048,576|الحد الأقصى لملفات وFile Descriptors المفتوحة|
|User processes (`-u`)|Unlimited|لا يوجد حد مفروض من `ulimit`|
|Core file size (`-c`)|0|إنشاء Core Dump معطّل|
|Virtual memory (`-v`)|Unlimited|لا يوجد حد مفروض من `ulimit` على Virtual Memory|
|Data segment (`-d`)|Unlimited|لا يوجد حد مفروض على Data Segment|
|CPU time (`-t`)|Unlimited|لا يوجد حد CPU time من هذا الـ Limit|

## **2. أهم أربع نقاط عندك**

### **A. Open Files = 1,048,576**

```bash
ulimit -n
```

ده رقم مرتفع جدًا.

كل File Descriptor يمثل موردًا مفتوحًا، مثل:

- Files
- Network sockets
- Pipes
    
- بعض أنواع IPC
    

مثال في DevOps:

لو عندك Nginx بيخدم آلاف الاتصالات، كل اتصال ممكن يحتاج File Descriptor.

لو وصلت للحد الأقصى، ممكن تشوف:

```bash
Too many open files
```

لكن خلي بالك: ده Soft Limit للـ Shell الحالي، ومش معناه إن كل Container أو Service عنده نفس الحد.

### **B. User Processes = Unlimited**

```
ulimit -u
```

ده مرتبط بعدد العمليات والـ Threads المسموح بها للمستخدم.

لكن كلمة `unlimited` لا تعني إن النظام يسمح بعدد لا نهائي فعلًا.

فيه قيود أخرى ممكن توقف إنشاء Processes، مثل:

- Linux `kernel.pid_max`
    
- `RLIMIT_NPROC` من حدود أخرى.
    
- cgroups `pids.max`
    
- موارد الذاكرة المتاحة.
    

### **C. Core File Size = 0**

```
ulimit -c
```

دي نقطة مهمة في Troubleshooting.

لما برنامج C/C++ ينهار بسبب Segmentation Fault، ممكن Linux ينشئ Core Dump يحتوي على معلومات عن حالة البرنامج وقت الانهيار.

لكن عندك:

```
core file size = 0
```

يعني الـ Shell الحالي لا يسمح بإنشاء Core Files وفقًا لهذا الحد.

لو عايز تفعّلها مؤقتًا:

```
ulimit -c unlimited
```

وده مفيد أثناء Debugging، لكن في بيئة Production لازم تراعي مساحة التخزين وحماية البيانات الحساسة داخل Core Dumps.

### **D. Virtual Memory = Unlimited**

```
ulimit -v
```

ده لا يعني إن البرنامج عنده RAM غير محدودة.

هو فقط معناه إن `RLIMIT_AS` لا يفرض حدًا على Virtual Address Space للـ Process.

الذاكرة الفعلية ما زالت محدودة بموارد النظام والـ Container، ومنها cgroups.

## **3. نقطة مهمة جدًا: ulimit مش هو cgroups**

دي من أهم المفاهيم اللي محتاج تفرق بينها كـ Systems Engineer.

عندك مستويان مختلفان:

**Process Resource Limits — ulimit**

قيود تُطبّق على العمليات، مثل Stack Size وOpen Files وCore Dump.

**Container Resource Limits — cgroups**

قيود على مجموعة Processes، مثل:

- Memory Limit
    
- CPU Quota
    
- PID Limit
    

يعني ممكن تشوف:

```
ulimit -v
```

والنتيجة `unlimited`، لكن الـ Container نفسه عنده Memory Limit قدرها 4 GB.

## **4. أوامر أنصحك تجربها بعد كده**

نفّذ الأوامر دي داخل الـ Dev Container:

**اعرف الـ Soft وHard Limits:**

```
ulimit -Sn
ulimit -Hn

ulimit -Ss
ulimit -Hs
```

**اعرف إعدادات cgroups:**

```
cat /proc/self/cgroup
```

**اعرف عدد الـ File Descriptors المفتوحة حاليًا للـ Shell:**

```
ls /proc/$$/fd | wc -l
```

**اعرف الحد الأقصى للـ PIDs في cgroup v2، إن كان الملف متاحًا:**

```
cat /sys/fs/cgroup/pids.max 2>/dev/null
```

**اعرف Memory Limit في cgroup v2، إن كان الملف متاحًا:**

```
cat /sys/fs/cgroup/memory.max 2>/dev/null
```

## **5. إيه اللي المفروض تفهمه من التجربة؟**

مش مطلوب تحفظ كل أرقام `ulimit`.

المطلوب إنك لما تواجه مشكلة مثل:

- Nginx مش قادر يفتح اتصالات جديدة.
    
- Application بيقع بسبب Memory Exhaustion.
    
- Container مش قادر ينشئ Processes جديدة.
    
- برنامج بيعمل Crash ومحتاج Core Dump.
    

تعرف تحدد هل المشكلة في:

1. Process Resource Limits؟
    
2. Container cgroups؟
    
3. Kernel/System-wide limits؟
    
4. الموارد الفعلية المتاحة؟
    

**وده بالضبط الفرق بين شخص بيعرف يشغّل Docker وKubernetes، وشخص فاهم الـ Linux operating system اللي بيشغّلهم.**