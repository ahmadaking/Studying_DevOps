7.2 SHELL BASICS (from "UNIX and Linux System Administration Handbook.pdf")

يتناول هذا النص **"أساسيات الشيل" (Shell Basics)** في نظام يونكس ولينكس. يستعرض تاريخ تطور عائلات "الشيل" المختلفة، ويقارن بينها من حيث كفاءة تشغيل السكربتات وسهولة الاستخدام التفاعلي، ليخلص في النهاية إلى نصيحة جوهرية لكل مسؤول نظام.

إليك شرح مفصل للأفكار الرئيسية التي وردت في النص:

### 1. عائلة بورن شيل (Bourne Shell - `sh`) هي الأصل

- منذ البداية، كان شيل `sh` هو المعيار القياسي الثابت في كل أنظمة UNIX و Linux.
    
- الكود الأصلي لـ Bourne shell اختفى بسبب مشاكل رخص الملكية لشركة (AT&T)، لذلك ظهرت نسخ برمجية أخرى تعوضه وتؤدي نفس دوره، وأشهرها تجسداً اليوم:
    
    - **Almquist shell (ويعرف بـ ash أو dash):** هو إعادة كتابة للشيل الأصلي بدون أي إضافات أو ميزات رفاهية. هو خفيف جداً وسريع، ومصمم فقط لتشغيل سكربتات `sh` بأعلى كفاءة وسرعة، لكنه غير مريح للاستخدام التفاعلي اليومي للمستخدم.
        
    - **Bourne-again shell (ويعرف بـ bash):** ركز مطوروه على سهولة الاستخدام التفاعلي (Interactive). عبر السنين امتص `bash` أفضل الميزات من الشيلات الأخرى. يمكنه تشغيل سكربتات `sh` القديمة، لكنه ليس الأسرع في تشغيل السكربتات مقارنة بـ `dash`.
        

> **ملحوظة للأنظمة:** بعض التوزيعات (مثل عائلة ديبيان وأوبونتو) تتضمن الشيلين معاً: تستخدم `dash` خلف الكواليس لتشغيل سكربتات النظام بسرعة، وتضع `bash` كواجهة تفاعلية للمستخدم. بينما أنظمة أخرى تعتمد على `bash` في كل شيء.

### 2. المتفرعات المتطورة من `sh`

- **ksh (Korn shell):** أحد التفرعات الشهيرة.
    
- **zsh:** وهو النسخة الأكثر تطوراً وقوة، حيث يتوافق مع `sh` و `ksh` و `bash` ويضيف ميزات ذكية جداً مثل التصحيح التلقائي للأخطاء الإملائية للأوامر (Spelling correction) والبحث المتقدم في الملفات (Enhanced globbing). يمتلك شعبية جارفة بين المطورين ومسؤولي الأنظمة.
    

### 3. عائلة السي شيل (C Shell - `csh` / `tcsh`) ومخاطرها

- تاريخياً، كانت الأنظمة المشتقة من BSD تفضل شيل `csh` (والنسخة المحسنة منه حالياً `tcsh`) كواجهة تفاعلية للمستخدم.
    
- **تحذير هام:** على الرغم من جودته كواجهة تفاعلية، **لا يُنصح نهائياً باستخدام `csh` أو `tcsh` لكتابة السكربتات**. يرجع ذلك إلى عيوب تصميمية قاتلة ومشاكل في معالجة الأخطاء وثق بها الخبير "Tom Christiansen" في مقالته الشهيرة _"Csh Programming Considered Harmful"_ (برمجة csh تُعتبر ضارة).
    

### 4. التوصية الذهبية: وحّد بيئتك على `bash`

بما أن الشيلات برمجيات معقدة ولكل منها قواعد نحوية (Syntax) وميزات مختلفة، فليس من الذكاء إضاعة وقتك في تعلم شيل للكتابة وشيل آخر للاستخدام اليومي.

- **النصيحة:** استقر على نسخة حديثة من عائلة `sh` واجعلها تؤدي الوظيفتين معاً (الكتابة والاستخدام اليومي)، ويفضل أن يكون خيارك هو **`bash`** لأنه المعيار العالمي السائد حالياً. توحيدك لبيئتك على `bash` يضمن لك التنقل والعمل بين مختلف الخوادم والأنظمة بسلاسة ودون تشتت.
    

### 5. استثناء نظام FreeBSD وكيفية حله

- نظام FreeBSD لا يزال يشحن نظام التشغيل الأساسي وشيل الروت الافتراضي مستخدماً `tcsh`، ولا يأتي بـ `bash` مدمجاً بشكل تلقائي، بينما يضع المستخدمين الجدد على شيل `ash` البدائي.
    
- **الحل بسيط جداً:** يمكنك تثبيت `bash` فوراً وتغييره ليكون الشيل الافتراضي عبر الأوامر التالية:
    
    1. لتثبيت بايرون شيل: `sudo pkg install bash`
        
    2. لتغيير الشيل الافتراضي لك أو لأي مستخدم آخر: استخدم الأمر `chsh` (Change Shell).
        
    3. لتجعل `bash` هو الشيل الافتراضي لأي مستخدم جديد يتم إنشاؤه مستقبلاً: `adduser -C`.
        

**خلاصة النص:** الأنظمة تعطيك خيارات كثيرة، لكن لكي تكون مسؤول أنظمة فعالاً ومحترفاً، ركز واعتمد على عائلة `sh` وتحديداً **`bash`** في عملك اليومي وفي كتابة السكربتات، وتجنب عائلة `csh` في الأتمتة.


---

## Command editing

يتحدث هذا النص عن مهارة احترافية ومهمة جداً لتوفير الوقت داخل الـ Terminal، وهي **"تعديل الأوامر" (Command Editing)**.

الرسالة الأساسية هنا هي: **توقف عن استخدام الأسهم (Arrow Keys) لتعديل أمر طويل كتبته في سطر الأوامر!** استخدام الأسهم يجعلك بطيئاً، بينما يوفر لك الشيل (Shell) طرقاً خارقة وسريعة للتنقل وتعديل الأوامر باستخدام اختصارات مأخوذة من أشهر محررات النصوص: **Emacs** و **Vim**.

إليك شرح الخيارين المتاحين لك في سطر الأوامر:

### 1. وضع إيماكس (Emacs Mode) - وهو الوضع الافتراضي

إذا كنت لم تغير أي شيء في إعدادات الشيل، فأنت غالباً تستخدم هذا الوضع حالياً. يوفر لك اختصارات سريعة جداً للتنقل داخل السطر الواحد أو التنقل بين الأوامر السابقة (History):

- `Ctrl + A` : الانتقال فوراً إلى **بداية** سطر الأوامر (بدلاً من الضغط المطول على السهم الأيسر).
    
- `Ctrl + E` : الانتقال فوراً إلى **نهاية** سطر الأوامر.
    
- `Ctrl + P` : الرجوع خطوة للخلف في تاريخ الأوامر التي نفذتها مؤخراً (مثل السهم الأعلى).
    
- `Ctrl + R` : ميزة جبارة للبحث الذكي والتدريجي في الأوامر القديمة؛ بمجرد الضغط عليها وكتابة جزء من أمر قديم، سيقوم الشيل باستدعائه لك فوراً.
    

### 2. وضع فيم (Vim Mode) - لعشاق الفأرة المهجورة

إذا كنت تفضل أسلوب محرر Vim القائم على الأوضاع (Modes)، يمكنك تحويل سطر الأوامر بالكامل ليعمل بنفس طريقة Vim تماماً عبر كتابة هذا الأمر في الشيل:

Bash

```
set -o vi
```

#### كيف يعمل سطر الأوامر في وضع Vi؟

عند تحويله، سيعمل السطر بنظام **الأوضاع (Modal)** ولكن مع اختلاف بسيط:

1. تبدأ دائماً في **وضع الكتابة (Input Mode)** لتكتب أمرك بشكل طبيعي.
    
2. إذا أردت تعديل السطر، تضغط على زر **`ESC`** لتنتقل إلى **وضع التعديل (Edit Mode)**.
    
3. بمجرد دخولك وضع التعديل، يمكنك استخدام كل سحر اختصارات Vim للتنقل؛ مثلاً:
    
    - `w` : للانتقال كلمة للأمام.
        
    - `b` : للرجوع كلمة للخلف.
        
    - `fX` : ابحث عن حرف `X` (أو أي حرف تختاره) في السطر وايقاف المؤشر عنده فوراً.
        
    - `k` : للانتقال إلى الأمر السابق في الـ History (مثل زر السهم لأعلى).
        
    - `i` : للعودة إلى وضع الكتابة مجدداً في نفس مكانك.
        

#### كيف تعود لوضع Emacs؟

إذا جربت وضع Vi ولم يعجبك، يمكنك العودة فوراً لوضع إيماكس الافتراضي عبر كتابة:

Bash

```
set -o emacs
```

### الخلاصة:

النص ينصحك بمعاملة سطر الأوامر (Terminal) كمحرر نصوص احترافي. تعلم هذه الاختصارات (سواء اخترت Emacs أو Vi) سيوفر عليك آلاف الضغطات اليدوية على الأسهم يومياً ويجعل حركتك على السيرفر سريعة وخاطفة.




----

## Pipes and redirection

  

  

Pipes and redirection

  

Every process has at least three communication channels available to it: standard input (STDIN),

standard output (STDOUT), and standard error (STDERR). Processes initially inherit these

channels from their parents, so they don’t necessarily know where they lead. They might connect

to a terminal window, a file, a network connection, or a channel belonging to another process, to

name a few possibilities.

  

UNIX and Linux have a unified I/O model in which each channel is named with a small integer

called a file descriptor. The exact number assigned to a channel is not usually significant, but

STDIN, STDOUT, and STDERR are guaranteed to correspond to file descriptors 0, 1, and 2, so

it’s safe to refer to these channels by number. In the context of an interactive terminal window,

STDIN normally reads from the keyboard and both STDOUT and STDERR write their output to

the screen.

  

Many traditional UNIX commands accept their input from STDIN and write their output to

STDOUT. They write error messages to STDERR. This convention lets you string commands

together like building blocks to create composite pipelines.

  

The shell interprets the symbols <, >, and >> as instructions to reroute a command’s input or

output to or from a file. A < symbol connects the command’s STDIN to the contents of an

existing file. The > and >> symbols redirect STDOUT; > replaces the file’s existing contents,

and >> appends to them. For example, the command

  

copies lines containing the word “bash” from /etc/passwd to /tmp/bash-users, creating the file if

necessary. The command below sorts the contents of that file and prints them to the terminal.

  

Truth be told, the sort command accepts filenames, so the < symbol is optional in this context.

It’s used here for illustration.

  

To redirect both STDOUT and STDERR to the same place, use the >& symbol. To redirect

STDERR only, use 2>.

  

The find command illustrates why you might want separate handling for STDOUT and STDERR

because it tends to produce output on both channels, especially when run as an unprivileged user.

For example, a command such as

  

  

  

  

usually results in so many “permission denied” error messages that genuine hits get lost in the

clutter. To discard all the error messages, use

  

In this version, only real matches (where the user has read permission on the parent directory)

come to the terminal window. To save the list of matching paths to a file, use

  

This command line sends matching paths to /tmp/corefiles, discards errors, and sends nothing to

the terminal window.

  

To connect the STDOUT of one command to the STDIN of another, use the | symbol, commonly

known as a pipe. For example:

  

The first command runs the same find operation as the previous example, but sends the list of

discovered files to the less pager rather than to a file. Another example:

  

This one runs ps to generate a list of processes and pipes it to the grep command, which selects

lines that contain the word httpd. The output of grep is not redirected, so the matching lines

come to the terminal window.

  

Here, the cut command picks out the path to each user’s shell from /etc/passwd. The list of

shells is then sent through sort -u to produce a sorted list of unique values.

  

To execute a second command only if its precursor completes successfully, you can separate the

commands with an && symbol. For example,

  

attempts to create a directory called foo, and if the directory was successfully created, executescd. Here, the success of the mkdir command is defined as its yielding an exit code of zero, so the

use of a symbol that suggests “logical AND” for this purpose might be confusing if you’re

accustomed to short-circuit evaluation in other programming languages. Don’t think about it too

much; just accept it as a shell idiom.

  

Conversely, the || symbol executes the following command only if the preceding command fails

(that is, it produces a nonzero exit status). For example,

  

  

  

  

In a script, you can use a backslash to break a command onto multiple lines. This feature can

help to distinguish error-handling code from the rest of a command pipeline:

  

For the opposite effect—multiple commands combined onto one line—you can use a semicolon

as a statement separator:

  

  

  

  

يتناول هذا النص مفهومين من أهم ركائز نظام يونكس ولينكس، وهما: **إعادة التوجيه (Redirection)** و**الأنابيب (Pipes)**.

الفلسفة الأساسية هنا هي أن كل برنامج في لينكس مصمم ليفعل شيئاً واحداً محدداً ويتقنه، ومن خلال دمج هذه البرامج معاً باستخدام القنوات والأنابيب، يمكنك بناء أوامر معقدة وقوية جداً.

إليك شرح تفصيلي ومبسط لكل ما ورد في النص:

### 1. قنوات الاتصال القياسية (Standard Channels)

أي عملية (Process) يتم تشغيلها في النظام تملك تلقائياً 3 قنوات اتصال رئيسية، ويتم التعبير عن كل قناة برقم يُسمى "مُعرّف الملف" (File Descriptor):

1. **STDIN (المُدخل القياسي - رقم 0):** يستقبل البيانات للبرنامج (افتراضياً من لوحة المفاتيح).
    
2. **STDOUT (المُخرج القياسي - رقم 1):** يرسل مخرجات البرنامج الناجحة (افتراضياً إلى الشاشة).
    
3. **STDERR (مُخرج الأخطاء القياسي - رقم 2):** يرسل رسائل الأخطاء بشكل منفصل (افتراضياً إلى الشاشة أيضاً لكي يراها المستخدم).
    

### 2. إعادة التوجيه باستخدام الرموز (`<`, `>`, `>>`)

تُستخدم هذه الرموز لتغيير مسار المدخلات أو المخرجات من وإلى **ملفات** بدلاً من الشاشة ولوحة المفاتيح:

- **الرمز `<`:** لتوجيه محتوى ملف إلى مدخلات البرنامج (STDIN).
    
    - _مثال:_ `sort < file.txt` (جعل أمر الترتيب يقرأ من الملف).
        
- **الرمز `>`:** لتوجيه المخرجات الناجحة (STDOUT) إلى ملف **ومسح محتوياته القديمة** (Over-write).
    
    - _مثال:_ `grep "bash" /etc/passwd > /tmp/bash-users`
        
- **الرمز `>>`:** لتوجيه المخرجات الناجحة إلى ملف مع **إضافة البيانات في آخره** دون مسح القديم (Append).
    

#### التحكم في الأخطاء بشكل منفصل:

- **الرمز `2>`:** لإعادة توجيه الأخطاء (STDERR) فقط إلى مكان آخر.
    
    - _مثال مهم:_ عند البحث عن ملفات باستخدام `find` تظهر أخطاء كثيرة مثل "Permission denied". لإخفاء هذه الأخطاء وإلقائها في سلة مهملات النظام نستخدم:
        
        Bash
        
        ```
        find / -name core 2> /dev/null
        ```
        
- **حفظ النتائج وإخفاء الأخطاء معاً:**
    
    Bash
    
    ```
    find / -name core > /tmp/corefiles 2> /dev/null
    ```
    
    _(هذا الأمر يحفظ النتائج الصحيحة في ملف ويبيد الأخطاء تماماً، ولا يظهر شيء على الشاشة)._
    
- **الرمز `>&`:** لتوجيه المخرجات الناجحة والأخطاء معاً إلى نفس المكان.
    

### 3. الأنابيب (Pipes `|`)

الأنبوب يقوم بـ **ربط مخرجات أمر (STDOUT) ليكون مدخلات للأمر الذي يليه (STDIN)**. هذا يسمح لك بإنشاء "سلسلة إنتاج" متكاملة:

- _مثال 1 (تصفح المخرجات الطويلة):_ `find / -name core 2> /dev/null | less` (يرسل نتائج البحث إلى أداة تصفح النصوص `less` لتتصفحها براحة).
    
- _مثال 2 (البحث في العمليات الحالية):_ `ps ax | grep httpd` (يجلب كل العمليات المشغلة في النظام، ثم يمررها لأمر `grep` لفلترة واستخراج العمليات الخاصة بخادم الويب فقط).
    
- _مثال 3 (استخراج وفرز):_ `cut -d: -f7 /etc/passwd | sort -u` (يستخرج مسارات الشيل لجميع المستخدمين، ثم يمررها لأمر `sort -u` لترتيبها وحذف المكرر منها).
    

### 4. الروابط الشرطية والأوامر المتعددة (`&&`, `||`, `;`)

يمكنك التحكم في تشغيل الأوامر بناءً على نجاح أو فشل الأمر الذي قبلها (علماً بأن النجاح في لينكس يعني أن البرنامج أغلق بكود `0`):

- **الرابط `&&` (تنفذ بشرط النجاح):** ينفذ الأمر الثاني **فقط** إذا نجح الأمر الأول.
    
    - _مثال:_ `mkdir foo && cd foo` (لن يدخل إلى المجلد إلا إذا نجح في إنشائه أولاً).
        
- **الرابط `||` (تنفذ في حال الفشل):** ينفذ الأمر الثاني **فقط** إذا فشل الأمر الأول.
    
    - _مثال:_ `cd foo || echo "عذراً، المجلد غير موجود"`
        
- **الفاصلة المنقوطة `;`:** تستخدم لتشغيل عدة أوامر متتالية وراء بعضها بغض النظر عن النجاح أو الفشل.
    
    - _مثال:_ `ls; pwd; whoami`
        

### 💡 نصيحة كتابة السكربتات (الشرطة المائلة الخلفية `\`)

إذا كانت سلسلة الأنابيب أو الأوامر الشرطية طويلة جداً، يمكنك استخدام الرمز **`\`** في نهاية السطر داخل السكربت لتقسيم الأمر على عدة أسطر لجعل الكود مقروءاً ومنظماً، هكذا:

Bash

```
cd foo \
  || echo "فشل الدخول للمجلد" \
  || exit 1
```

**هل تود تجربة دمج أمرين معاً الآن عبر الـ Terminal لنرى النتيجة سوياً؟**


---

