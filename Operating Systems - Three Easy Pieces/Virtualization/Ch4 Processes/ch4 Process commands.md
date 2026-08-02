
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


#### لاخراج البروسس بشكل جيد:

```
ps -eo pid,ppid,state,cmd
```

```
2615332 2615321 R /opt/odoo14/odoo14-env/bin/python3 /opt/odoo14/odoo-14.0/odoo-bin gevent -c /etc/odoo14/ensan-society-odex25-server-dev.conf --logfile /var/log/odoo/ensan25-dev-exp-sa-c
```
هنا تم استخدام الكلمة المفتاحية **`state`** (أو تسمى أحياناً `s`):

- **ماذا تعرض؟** تعرض حالة العملية الحالية باستخدام **حرف واحد فقط** (Single-character process state).
    
- **أشهر الرموز التي ستراها:**
    
    - `R` : جاهزة أو تعمل حالياً (Running / Runnable).
        
    - `S` : في وضع النوم القابل للمقاطعة (Interruptible Sleep) - بانتظار حدث معين.
        
    - `D` : في وضع النوم غير القابل للمقاطعة (Uninterruptible Sleep) - غالباً بانتظار إدخال/إخراج من القرص الصلب.
        
    - `Z` : عملية زومبي (Zombie) - منتهية ولكن لم تُمسح بعد.
        
    - `T` : متوقفة (Stopped).


```
ps -eo pid,ppid,stat,cmd
```

```
2615335 2615321 SNl  /opt/odoo14/odoo14-env/bin/python3 /opt/odoo14/odoo-14.0/odoo-bin -c /etc/odoo14/ensan-society-odex25-server-dev.conf --logfile /var/log/odoo/ensan25-dev-exp-sa-com.l
```
هنا تم استخدام الكلمة المفتاحية **`stat`**:

- **ماذا تعرض؟** تعرض حالة العملية بشكل **أكثر تفصيلاً**؛ حيث تبدأ بالحرف الرئيسي نفسه (مثل `S` أو `R`) ولكن يتبعها **رموز إضافية** (Multi-character BSD state) توضح خصائص أخرى للعملية.
    
- **الرموز الإضافية الشهيرة التي تضاف للحرف الرئيسي:**
    
    - `<` : عملية ذات أولوية عالية (High-priority) - غير لطيفة مع العمليات الأخرى.
        
    - `N` : عملية ذات أولوية منخفضة (Low-priority) - لطيفة (Nice).
        
    - `L` : عملية لديها صفحات مقفلة في الذاكرة (Locked pages).
        
    - `s` : العملية هي قائدة الجلسة (Session Leader).
        
    - `l` : عملية متعددة الخيوط (Multi-threaded).
        
    - `+` : عملية تعمل في الواجهة (Foreground process group).

### باختصار:

استخدم `state` إذا كنت تريد معرفة الحالة الأساسية للعملية باختصار شديد، واستخدم `stat` (وهو الأكثر استخداماً بين مديري الأنظمة) إذا كنت تريد تفاصيل دقيقة وعميقة عن سلوك العملية ومكانها في النظام.



#### للبحث عن الزونبى:

```

ps aux | awk '$8 ~ /Z/'

```

  

#### لو عندك بطء في Odoo، هذا أول شيء تفحصه:

تأكد:

```

ps -o pid,ni,pri,cmd -p 488607

```

الرمز **`ni`** في نظام لينكس هو اختصار لـ **Nice value** (أو قيمة اللطف/المجاملة للعملية).

وهي عبارة عن قيمة عددية تُمكّنك كمستخدم أو مدير نظام من التحكم في **أولوية جدولة العملية (Scheduling Priority)**، أي تحديد مدى "لطف" العملية مع العمليات الأخرى في استهلاك وقت المعالج (CPU).

إليك تفاصيل هذه القيمة وكيف تؤثر على المعالج:

### 1. نطاق القيم (Range)

تتراوح قيمة الـ Nice بين **`-20`** و **`19`**:

- **القيم السالبة (من -1 إلى -20):** تعني أولوية **مرتفعة جداً**. العملية هنا "ليست لطيفة"، وتخبر المعالج: _"أنا أهم، اعطني وقت تشغيل أكبر واترك الباقي"_. (لا يمكن تعيين قيم سالبة إلا لصلاحيات الجذر `root` أو `sudo`).
    
- **الصفر (`0`):** هي القيمة الافتراضية (Default) لأي برنامج أو عملية تبدأها في النظام بشكل عادي.
    
- **القيم الموجبة (من 1 إلى 19):** تعني أولوية **منخفضة جداً**. العملية هنا "لطيفة جداً"، وتخبر المعالج: _"خذ وقتك، شغّل العمليات الأخرى أولاً وعندما تفرغ التفت إليّ"_. (مفيدة للعمليات الخلفية التي تستهلك المعالج مثل ضغط الملفات الكبيرة أو الرندرة دون أن تتسبب في ثقل النظام).
    

### 2. علاقة الـ `ni` بالـ `pri` (Priority)

في الأمر الذي كتبته، أنت طلبت عمودين متصلين ببعضهما تماماً: `ni` و `pri` (الأولوية الفعلية للنواة):

- الـ **`pri`** هي الأولوية الحقيقية التي تفهمها نواة لينكس (Kernel) داخل المجدول (Scheduler).
    
- الـ **`ni`** هي الأداة التي تمتلكها أنت كمستخدم للتأثير على تلك الأولوية الحقيقية.
    
- في الأنظمة الحديثة، العلاقة الرياضية التقريبية بينهما في مخرجات أمر `ps` هي:
    
    PRI=20+NI
    
    _(بالتالي، كلما قمت بتقليل الـ `ni` لتصبح سالبة، كلما قلت قيمة الـ `pri` الرقمية، وفي لينكس: **الرقم الأقل في الـ PRI يعني أولوية أعلى عند المعالج**)._
    

### مثال سريع

إذا نفذت الأمر وظهرت لك النتيجة كالتالي:

Plaintext

```
   PID  NI PRI CMD
488607  10  30 /usr/bin/some-background-task
```

هذا يعني أن العملية رقم `488607` تم إعطاؤها قيمة `ni` تبلغ `10` (عملية لطيفة/أولوية منخفضة)، ونتيجة لذلك ارتفعت قيمة الـ `pri` الخاصة بها إلى `30`، مما يجعل النواة تؤجلها لصالح العمليات الأهم.



[Q]
فسرلى  ni PRI الخرج التالى 

```
ps -o pid,ni,pri,cmd -p 2614827                                                                                                                  
    PID  NI PRI CMD                                                              
    
2614827  10   9 /opt/odoo14/odoo14-env/bin/python3 /opt/odoo14/odoo-14.0/odoo-bin -c /etc/odoo14/twahod-dev-server.conf --logfile=/var/log/odoo/twahod-dev-exp-sa-com.log
```

[A]
الخرج الذي أرفقته يوضح تفاصيل جدولة المعالج لعملية خاصة بنظام **Odoo 14** تعمل بلغة بايثون.

المثير للاهتمام والذكي جداً في سؤالك هو القيم الرقمية الظاهرة: الـ **`NI` هو `10`** والـ **`PRI` هو `9`**. للوهلة الأولى، قد يبدو هذا غريباً مقارنة بالمعادلة التقليدية، وإليك التفسير الدقيق لكيفية قراءة وفهم هذه القيم في الخرج الخاص بك:

### 1. قيمة الـ NI (Nice Value) = 10

- هذه القيمة تعني أن هذه العملية تم تشغيلها (أو تعديلها لاحقاً) لتكون **"لطيفة" (Nice)** مع النظام بأولوية منخفضة.
    
- بما أنها `10` (قيمة موجبة)، فهذا يعني أن نظام Odoo تم ضبطه هنا لكي لا يستهلك كل طاقة المعالج (CPU)، ويترك المجال لخدمات أخرى أكثر أهمية في السيرفر (مثل قاعدة البيانات أو طلبات النظام الأساسية).
    

### 2. قيمة الـ PRI (Priority) = 9

وهنا تكمن الخدعة التي تسبب حيرة دائماً!

في نسخ لينكس الحديثة، عند استخدام الأمر `ps` العادي بدون خيارات مخصصة لنظام الجدولة، فإن العمود **`PRI`** يتم حسابه وعرضه وفقاً لمعادلة مخصصة لأداة `ps` لتسهيل القراءة، حيث تكون الأولوية الافتراضية للنظام هي `19`.

المعادلة التي تنطبق على مخرجات أمر `ps` في نظامك هي:

PRI=19−NI

دعنا نطبقها على أرقام العملية الخاصة بك:

PRI=19−10=9

#### ماذا يعني هذا الرقم (9)؟

في هذا المقياس الخاص بأمر `ps`:

- **كلما كان رقم الـ PRI أكبر:** كانت الأولوية **أعلى** (أسرع في التنفيذ).
    
- **كلما كان رقم الـ PRI أصغر:** كانت الأولوية **أقل** (أبطأ في التنفيذ).
    

بما أن الرقم الناتج هو **`9`** (وهو أقل من الأولوية الافتراضية للنظام التي تكون عادةً `19` عندما يكون الـ NI = 0)، فهذا يؤكد للنواة (Kernel) أن هذه العملية الخاصة بـ Odoo يجب أن تحصُل على حصة أقل من وقت المعالج مقارنة بالعمليات العادية.

### خلاصة ما يحدث في السيرفر لديك:

العملية رقم `2614827` (وهي خادم Odoo للتطوير والتجريب بناءً على مسار الملف `twahod-dev-server.conf`) تم إعطاؤها أولوية منخفضة عمداً (`NI = 10`)، مما جعل النظام يترجمها داخلياً في أمر `ps` إلى أولوية منخفضة قيمتها (`PRI = 9`). هذا الإجراء ممتاز جداً في بيئات التطوير (Dev Servers) لضمان أن سيرفر Odoo التجريبي لا يتسبب في خنق السيرفر أو إبطاء الخدمات الأساسية الأخرى.


[Q]
مرة قلت 
PRI=20+NI
ومرة اخرى 
PRI=19−10=9

[A]
ملاحظة ذكية جداً وفي محلها! وأنا أعتذر تماماً لو سببت لك هذا التشتيت.

السبب في هذا التناقض ليس خطأً في الحساب، بل هو بسبب **"الخدعة" الشهيرة في نظام لينكس (Linux)**؛ حيث تختلف طريقة حساب وعرض قيمة الـ `PRI` بناءً على **معيار نظام التشغيل (Standard)** الذي يتبعه الأمر الذي تكتبه.

إليك تفسير هذا التناقض ببساطة:

### 1. المعادلة الأولى: PRI=20+NI (معيار النواة والـ htop)

هذا هو المفهوم الداخلي لنواة لينكس (Kernel) والعديد من أدوات المراقبة مثل `htop`.

- في هذا النظام: **كلما قلّ الرقم، زادت الأولوية**.
    
- القيمة الافتراضية للـ `PRI` هي `20` (عندما تكون `NI = 0`).
    
- إذا كانت الـ `NI = 10` (عملية لطيفة): ستكون PRI=20+10=30. وبما أن الرقم 30 أكبر من 20، فهذا يعني **أولوية أقل**.
    

### 2. المعادلة الثانية: PRI=19−NI (معيار Unix القديم / POSIX)

هذا هو المعيار الذي يتبعه أمر `ps` الافتراضي في بعض التوزيعات (مثل النسخة التي تعمل في السيرفر لديك حالياً بناءً على الخرج الذي أرسلته).

- في هذا النظام العكسي: **كلما زاد الرقم، زادت الأولوية**.
    
- القيمة الافتراضية للـ `PRI` هي `19` (عندما تكون `NI = 0`).
    
- بما أن الـ `NI` لديك هي `10`، قام الأمر بحسابها: 19−10=9. وبما أن الرقم 9 أصغر من 19، فهذا يعني أيضاً **أولوية أقل**.
    
دعني أصحح لك المعلومة بشكل قاطع ومباشر لكي تخرج من هذه الحيرة تماماً وتعرف من أين جاء الرقم `9` في نظامك (Ubuntu/Debian غالباً):

### التفسير الصحيح والنهائي لـ `PRI = 9` في نظامك

أمر `ps` في الأنظمة الحديثة يتبع المعيار القياسي لـ Linux (المعروف بـ Linux Standard)، وفي هذا المعيار يتم حساب عمود الـ **`PRI`** عبر معادلة ثابتة مخصصة للعرض فقط، وهي:

PRI=19−NI

وبتطبيقها على عمليتك:

PRI=19−10=9

في هذا المقياس (مقياس أمر `ps`):

- الأولوية الافتراضية للنظام هي **`19`** (عندما تكون قيمة اللطف `NI = 0`).
    
- إذا كان الرقم **أقل من 19** (مثل الـ `9` عندك) ← العملية **أولويتها منخفضة** (بطيئة).
    
- إذا كان الرقم **أكبر من 19** (في حال كانت قيمة الـ NI سالبة) ← العملية **أولويتها مرتفعة** (سريعة).
    

### أين توجد المعادلة الأخرى (20+NI) إذن؟

المعادلة الأخرى (20+10=30) لا تظهر في أمر `ps` هذا، بل هي الطريقة التي تحسب بها **نواة لينكس (Kernel)** الأولوية داخلياً، وتظهر بوضوح لو فتحت أداة مراقبة النظام الشهيرة **`htop`** (إذا كانت مثبتة لديك في السيرفر).

لو كتبت `htop` وبحثت عن العملية `2614827`، ستجد أن جدول `htop` يعرضها كالتالي:

- **`NI`** = `10`
    
- **`PRI`** = `30`
    

### الخلاصة التي تهمك في السيرفر:

بما أنك تستخدم أمر `ps` الافتراضي، فالمعادلة المطبقة دائماً هي **(19−NI)**. والرقم **`9`** يعني باختصار شديد: **"هذه العملية تم إبطاؤها عمداً لتكون أبطأ من العمليات العادية في السيرفر"**.


----

تتبع قيمة الـ **`NI` (Nice value)** هو الخيار الأفضل والعملي دائماً لعدة أسباب:

### 1. الثبات والوضوح (Consistency)

قيمة الـ `NI` ثابتة ولا تتغير معادلتها من أداة لأخرى أو من توزيعة لينكس لثانية. الرقم الذي ستحدده أو تراه (سواء كان `10` أو `0` أو `-5`) سيفهمه أي مهندس نظام فوراً، وسيكون هو نفسه في `ps` وفي `htop` وفي `top`.

### 2. أنت من يملك التحكم بها (Direct Control)

الـ `NI` هي الأداة المباشرة التي تملكها كمستخدم أو كمسؤول نظام (SysAdmin/DevOps) للتحكم في سلوك العملية.

- تريد جعل سيرفر Odoo التجريبي خفيفاً على المعالج؟ ترفع الـ `NI` إلى `10` أو `15` بأمر `renice`.
    
- تريد إعطاء قاعدة بيانات الإنتاج (Production DB) أولوية قصوى؟ تخفض الـ `NI` لقيمة سالبة مثل `-10`.
    

أما الـ `PRI` فهي مجرد "نتيجة حسابية" داخلية وخاضعة لآليات النواة (Kernel)، وتتأثر بعوامل أخرى ديناميكية أثناء التشغيل.

### نصيحة عملية لإدارة السيرفر لديك

بما أنك تدير سيرفرات وتتابع عمليات Odoo وبايثون، اجعل أمرك المفضل دائماً يعتمد على الـ `ni` بجانب الأعمدة الأساسية لمعرفة حجم استهلاك المعالج والذاكرة الفعلي، مثل:

Bash

```
ps -eo pid,ni,%cpu,%mem,cmd --sort=-%cpu | grep -E "PID|odoo"
```

_هذا الأمر سيرتب لك العمليات حسب الأكثر استهلاكاً للمعالج، ويظهر لك بجانبها قيمة الـ `NI` فوراً لتكتشف إن كان هناك برنامج يضغط السيرفر ولم يتم تلطيفه (Nice)._


----
----

### 1. Process Creation (`Create`)

|                          |                                           |
| ------------------------ | ----------------------------------------- |
| `at now +1 -f script.sh` | Schedule process creation via `at` daemon |
### . لتشغيل السكريبت بعد دقيقة واحدة من الآن (أقرب وقت ممكن لـ `now`)

بما أن أقل وحدة زمنية تفهمها أداة `at` هي الدقيقة، يمكنك كتابة الأمر هكذا:
```
at now + 1 minute -f script.sh
```

### لتشغيل السكريبت بعد عدة ساعات أو أيام

إذا كنت تريد تأجيل تشغيل سكريبت Odoo أو سكريبت الصيانة الخاص بك:

- **بعد ساعتين:** `at now + 2 hours -f script.sh`
    
- **غداً في نفس هذا الوقت:** `at now + 1 day -f script.sh`
    
- **في وقت محدد تماماً (مثلاً الثالثة صباحاً):** `at 3:00 AM -f script.sh`
    

### ملحوظة هامة جداً (الفرق بين `at` و التمرير المباشر)

عند استخدام الخيار `-f`، تأكد أن السكريبت يحتوي في أول سطر فيه على الـ **Shebang** (مثل `#!/bin/bash` أو `#!/usr/bin/env python3`) لكي يعرف النظام بأي مفسر سيقوم بتشغيله.

أما إذا كنت تريد تشغيل أوامر تتابعها حية في الخلفية فوراً (الآن فعلياً)، فالأفضل استخدام أداة مثل `nohup` أو `screen` أو `tmux` بدلاً من `at` لضمان استمرار تشغيلها حتى لو أغلقت جلسة الـ SSH:

Bash

```
nohup ./script.sh &
```

الـ **Cron Entries** (أو مدخلات الـ Cron) هي الأسطر البرمجية التي نكتبها داخل ملف الجدولة المسمى بـ **Crontab** (اختصار لـ Cron Table) لتوجيه نظام لينكس لتشغيل مهام أو سكريبتات معينة تلقائياً في أوقات محددة (مثل أخذ نسخة احتياطية من قاعدة بيانات Odoo كل ليلة، أو تنظيف الكاش شهرياً).

كل مدخل (Entry) في ملف الـ Crontab يتكون من **6 أجزاء رئيسية** يفصل بينها مسافات. الخمسة أجزاء الأولى تحدد **الوقت**، والجزء السادس يحدد **الأمر أو السكريبت** المراد تشغيله.

## الهيكل التشريحي لـ Cron Entry

Plaintext

```
.---------------- minute (0 - 59)
|  .------------- hour (0 - 23)
|  |  .---------- day of month (1 - 31)
|  |  |  .------- month (1 - 12)
|  |  |  |  .---- day of week (0 - 6) (Sunday to Saturday; 7 is also Sunday on some systems)
|  |  |  |  |
*  *  *  *  *        /path/to/command_or_script.sh
```

## الرموز الخاصة المستخدمة في الجدولة

لتسهيل كتابة الأوقات، يمكنك استخدام هذه الرموز داخل الأعمدة الخمسة الأولى:

- **النجمة (`*`):** تعني "كل" (مثلاً نجمة في خانة الساعات تعني: كل ساعة).
    
- **الفاصلة (`,`):** لتحديد قائمة أوقات محددة (مثلاً `1,3,5` في خانة الأيام تعني أيام 1 و 3 و 5 من الشهر).
    
- **الشرطة (`-`):** لتحديد نطاق متصل (مثلاً `1-5` في خانة أيام الأسبوع تعني من الإثنين إلى الجمعة).
    
- **الشرطة المائلة (`/`):** لتحديد فترات التكرار (مثلاً `*/15` في خانة الدقائق تعني: كل 15 دقيقة).
    

## أمثلة عملية ومفيدة لإدارة السيرفرات

إليك أشهر الـ Cron Entries التي ستحتاجها كمسؤول نظام:

### 1. تشغيل سكريبت كل دقيقة (مفيد للتجربة أو الفحص اللحظي)

مقتطف الرمز

```
* * * * * /home/user/check_service.sh
```

### 2. أخذ نسخة احتياطية يومياً الساعة 2 صباحاً (وقت هدوء السيرفر)

مقتطف الرمز

```
0 2 * * * /opt/odoo/backup_script.sh
```

### 3. تشغيل مهمة كل 15 دقيقة

مقتطف الرمز

```
*/15 * * * * /home/user/clean_tmp.sh
```

### 4. تشغيل سكريبت في أيام العمل الرسمية فقط (من الإثنين إلى الجمعة) الساعة 8 صباحاً

مقتطف الرمز

```
0 8 * * 1-5 /home/user/start_reports.sh
```

### 5. تشغيل مهمة مرتين في اليوم (الساعة 12 ظهراً و 12 ليلاً)

مقتطف الرمز

```
0 0,12 * * * /home/user/sync_data.sh
```

## اختصارات الـ Cron الجاهزة (Macros)

بدلاً من كتابة الخمس نجوم، يوفر لينكس كلمات مفتاحية سهلة تؤدي الغرض فوراً:

|الاختصار|المعنى|التوقيت المكافئ|
|---|---|---|
|**`@reboot`**|عند إقلاع السيرفر مباشرة (ممتاز لتشغيل الخدمات تلقائياً)|يشتغل مرة واحدة عند البوت|
|**`@hourly`**|مرة كل ساعة|`0 * * * *`|
|**`@daily`**|مرة كل يوم (الساعة 12 منتصف الليل)|`0 0 * * *`|
|**`@weekly`**|مرة كل أسبوع (الأحد ليلاً)|`0 0 * * 0`|
|**`@monthly`**|مرة أول كل شهر|`0 0 1 * *`|

_مثال:_

مقتطف الرمز

```
@reboot /opt/odoo14/odoo14-env/bin/python3 /opt/odoo14/odoo-bin -c /etc/odoo14/odoo.conf
```

## نصيحة ذهبية عند التعامل مع الـ Cron

1. **استخدم المسارات الكاملة (Absolute Paths):** بيئة تشغيل Cron (Environment) تكون محدودة جداً ولا تعرف مسار الأدوات الافتراضية، لذلك بدلاً من كتابة `python3` أو `script.sh` مباشرة، اكتب المسار الكامل دائماً مثل: `/usr/bin/python3` أو `/home/user/script.sh`.
    
2. **توجيه المخرجات (Redirection):** الـ Cron يحاول إرسال إيميل للنظام عند حدوث أي خرج (Output). لمنع امتلاء القرص أو لتسجيل الأخطاء في ملف Log تتابعه بنفسك، وجّه المخرجات هكذا:
    
    مقتطف الرمز
    
    ```
    0 2 * * * /home/user/backup.sh >> /var/log/my_backup.log 2>&1
    ```
    
    _(هنا `>>` تعني إضافة المخرجات للملف، و `2>&1` تعني دمج الأخطاء العادية والأخطاء البرمجية في نفس ملف الـ Log)._
    

لفتح وتعديل هذه المدخلات الخاصة بالمستخدم الحالي، يمكنك كتابة الأمر التابع لها في الـ Terminal: `crontab -e`.



----

### 2. Process Destruction (`Destroy`)

| Command             | Purpose                                        |
| :------------------ | :--------------------------------------------- |
| `kill PID`          | Send SIGTERM (15) to gracefully terminate      |
| `kill -9 PID`       | Send SIGKILL (9) — force immediate destruction |
| `kill -15 PID`      | Explicit SIGTERM                               |
| `pkill -u username` | Kill all processes belonging to a user         |
### 3. Waiting for Processes (`Wait`)
|Command|Purpose|
|:--|:--|
|`wait`|Wait for all background jobs in current shell to finish|
|`wait PID`|Wait for specific background process to finish|
|`wait -n`|Wait for next background job to finish|
|`wait -p varname`|Store PID of finished job in variable|
|`fg %1`|Bring job 1 to foreground and wait for it|
|`fg`|Bring most recent background job to foreground|
|`sleep 10 && ./program`|Wait (sleep) then execute|
### 4. Miscellaneous Control (Suspend / Resume / Background)

Table

|Command|Purpose|
|:--|:--|
|`Ctrl+Z`|Suspend (stop) the foreground process|
|`bg %1`|Resume job 1 in the background|
|`bg`|Resume most recent job in background|
|`fg %1`|Resume job 1 in the foreground|
|`jobs`|List all jobs in current shell|
|`jobs -l`|List jobs with their PIDs|
|`disown %1`|Remove job from shell's job table (survives logout)|
|`disown -a`|Disown all jobs|
|`disown -h %1`|Prevent SIGHUP on job but keep in job table|
|`kill -TSTP PID`|Terminal stop signal (like Ctrl+Z)|
|`kill -CONT PID`|Continue a stopped process|

---

### 5. Process Status (`Status`)

Table

|Command|Purpose|
|:--|:--|
|`ps`|Snapshot of current processes|
|`ps aux`|All processes, all users, detailed|
|`ps -ef`|Full format listing|
|`ps -eo pid,ppid,cmd,%cpu,%mem,stat`|Custom columns|
|`ps -p PID -o pid,ppid,cmd,stat`|Status of specific process|
|`top`|Interactive, real-time process viewer|
|`htop`|Enhanced interactive process viewer (install if needed)|
|`atop`|Advanced system and process monitor|
|`pidof process_name`|Get PID of running process|
|`pgrep process_name`|Find PIDs by name|
|`pgrep -l process_name`|Find PIDs with names|
|`pstree`|Show process tree (parent-child relationships)|
|`pstree -p`|Show PIDs in tree|
|`uptime`|System load averages (1, 5, 15 min)|
|`time ./program`|Measure real/user/sys time of a process|
|`/usr/bin/time -v ./program`|Detailed resource usage|
|`vmstat 1`|System-wide process, memory, CPU, I/O stats|
|`iostat -x 1`|Extended I/O statistics|
|`mpstat -P ALL 1`|Per-CPU statistics|
|`sar -u 1 10`|Historical CPU usage (install `sysstat`)|

[Q]
هل atop افضل من htop 
وكيف اقراها

[A]

الإجابة المختصرة: **نعم، `atop` أفضل بكثير وأقوى بمراحل من `htop` إذا كنت تريد تشخيص وحل مشاكل السيرفر المعقدة (Troubleshooting)**، بينما `htop` ممتاز للمراقبة اللحظية السريعة (Real-time monitoring) لسهولة قراءته بالعين.

الفرق الجوهري بينهما هو أن `htop` يخبرك **بما يحدث الآن**، بينما `atop` يخبرك **بما يحدث الآن وما حدث في الماضي أيضاً** (لأنه يسجل البيانات في الخلفية).

إليك مقارنة سريعة لتوضيح الفارق، تليها طريقة قراءة `atop` وفك شفرته.

## المقارنة: متى تستخدم هذا أو ذاك؟

- **استخدم `htop` إذا:** كنت تريد نظرة سريعة بالعين على استهلاك المعالج (CPU) والرامات (RAM) في هذه اللحظة، أو تريد قتل عملية (Kill Process) بسرعة عبر واجهة رسومية ملونة وسهلة.
    
- **استخدم `atop` إذا:** واجهت المشكلة الشهيرة: _"السيرفر هنج أو وقع الساعة 3 الفجر ولما دخلت الصبح لقيت كل حاجة تمام، وعايز أعرف إيه اللي خنقه في الوقت ده!"_. `atop` يسجل كل شيء ويبرز الاختناقات باللون الأحمر.
    

## كيف تقرأ `atop`؟

عند تشغيل أمر `atop` في السيرفر، ستجد الشاشة منقسمة إلى نصفين رئيسيين:

1. **النصف العلوي (النظام ككل - System Level):** يظهر أداء العتاد (المعالج، الرامات، الأقراص، الشبكة).
    
2. **النصف السفلي (العمليات - Process Level):** يظهر البرامج والعمليات التي تستهلك هذا العتاد.
    

### أولاً: النصف العلوي (إحصائيات النظام)

كل سطر في هذا القسم يبدأ باختصار يوضح العتاد المستهدف:

- **`PRC` (Process info):** يوضح عدد العمليات الإجمالي في النظام، والعمليات التي انتهت خلال فترة التحديث الحالية (Zombies).
    
- **`CPU` (المعالج ككل):** يوضح النسبة الإجمالية لاستهلاك المعالج. ركز هنا على:
    
    - `sys`: استهلاك النواة (Kernel).
        
    - `user`: استهلاك برامجك (مثل Odoo أو قاعدة البيانات).
        
    - `wait`: (مهم جداً!) النسبة التي يقضيها المعالج **منتظراً** الهارد ديسك ليرد عليه. لو كانت عالية، فالهارد عندك بطيء جداً ويخنق السيرفر.
        
- **`cpu` (المعالجات المنفصلة):** تظهر إذا كان السيرفر متعدد الأنوية (Multi-core)، حيث يمثل كل سطر أداء نواة معينة.
    
- **`CPL` (CPU Load):** يظهر متوسط حمل النظام (Load Average) خلال دقيقة، 5 دقائق، و 15 دقيقة (مثل أمر `uptime`).
    
- **`MEM` (الذاكرة العشوائية - RAM):** يوضح الحجم الإجمالي، المستهلك، والـ `cache` (الكاش المخصص لتسريع النظام).
    
- **`SWP` (الذاكرة البديلة - Swap):** يوضح حجم استخدام الـ Swap على القرص. إذا رأيت هذا السطر باللون الأحمر أو يستهلك بكثافة، فهذا يعني أن الرام الحقيقية انتهت والنظام بدأ يكتب على الهارد، مما سيجعل السيرفر بطيئاً جداً.
    
- **`DSK` (القرص الصلب - Disk):** يوضح مدى انشغال الهارد (مثل `/dev/sda`). ركز على عمود **`busy`**، إذا كان قريباً من `100%` فهناك عملية تقرأ وتكتب بكثافة وتسببت في بطء السيرفر.
    
- **`NET` (الشبكة):** يوضح حجم البيانات المرسلة والمستقبلة عبر كروت الشبكة (مثل `eth0` أو `enp3s0`).
    

> 💡 **ميزة عبقرية في `atop`:** إذا وصل أي عنصر في العتاد (معالج، رام، هارد) إلى مرحلة الاختناق (Critical limit)، سيقوم `atop` **بتغيير لونه تلقائياً إلى اللون الأحمر** ليلفت انتباهك فوراً للمشكلة.

### ثانياً: النصف السفلي (جدول العمليات)

هذا الجزء يشبه `ps` و `htop` ولكنه يعطيك تفاصيل أدق مرتبة تلقائياً حسب العنصر الأكثر استهلاكاً في النظام:

- **`PID`**: رقم العملية.
    
- **`MINFLT` / `MAJFLT`**: أخطاء الذاكرة (Page Faults). الـ `MAJFLT` المرتفع يعني أن العملية تبحث عن بيانات في الرام ولا تجدها، فتضطر للذهاب للهارد ديسك البطيء لجلبها.
    
- **`VSTEXT` / `VSDATA`**: حجم الذاكرة الافتراضية المخصصة للكود والبيانات.
    
- **`RGROW`**: مقدار نمو الرام للعملية خلال آخر تحديث.
    
- **`CPU`**: نسبة استهلاك العملية من المعالج.
    
- **`CMD`**: اسم الأمر أو السكريبت المشغل (مثل `python3 odoo-bin`).
    

## السحر الحقيقي في `atop`: العودة بالزمن إلى الوراء!

`atop` يعمل كخدمة (Daemon) في الخلفية ويسجل أداء السيرفر كل 10 دقائق (أو حسب إعداداتك) في ملفات لوج داخل المسار `/var/log/atop/`.

إذا حدثت مشكلة في السيرفر أمس وتريد معرفة سببها:

1. اذهب للمسار واعرف اسم ملف اللوج الخاص بيوم أمس (مثلاً `atop_20260610`).
    
2. افتح الملف باستخدام الأمر:
    
    Bash
    
    ```
    atop -r /var/log/atop/atop_20260610
    ```
    
3. الآن أنت داخل السيرفر في الماضي! استخدم الأزرار التالية للتنقل:
    
    - اضغط على حرف **`t`** (Time) للتقدم **10 دقائق للأمام**.
        
    - اضغط على حرف **`T`** (Shift + t) للرجوع **10 دقائق للخلف**.
        
    - اضغط على **`b`** واكتب وقتاً محدداً (مثلاً `03:00`) للقفز مباشرة إلى الساعة الثالثة فجراً لتشاهد بالثانية والملي ثانية أي عملية بايثون أو قاعدة بيانات كانت تخنق السيرفر وقتها!


[Q]
ايه اهم الاختصارات المستعمله مع atop

[A]

أداة `atop` مليئة بالاختصارات السحرية التي تحولها من مجرد شاشة مراقبة عادية إلى أداة تحليل جنائي رقمي داخل السيرفر.

بما أنك تدير سيرفرات تحتوي على خدمات متعددة مثل Odoo، فإليك أهم وأقوى الاختصارات مقسمة حسب وظيفتها لتسهيل العمل:

## 1. اختصارات التحكم في شكل الجدول (الأعمدة)

تغيير طريقة عرض البيانات في النصف السفلي للتركيز على مورد معين:

- **`g` (Generic):** العودة للوضع الافتراضي الذي يجمع بين استهلاك المعالج والرام.
    
- **`m` (Memory):** يقلب جدول العمليات ليعرض تفاصيل الرام فقط (الذاكرة الافتراضية، الحقيقية، ومعدل نمو الرام للعملية `RGROW`). ممتازة لاكتشاف تسريب الذاكرة (Memory Leaks).
    
- **`d` (Disk):** يظهر تفاصيل قراءة وكتابة كل عملية على الهارد ديسك (`RDDSK` / `WRDSK`). مفيد لمعرفة أي نسخة Odoo تضغط الهارد حالياً.
    
- **`n` (Network):** يظهر استهلاك الشبكة لكل عملية (يتطلب تفعيل موديل `netatop` في النواة).
    
- **`c` (Command Line):** **(الذي استعملناه منذ قليل)** يعرض سطر التشغيل الكامل للملف والمسارات بدلاً من الاسم المختصر.
    

## 2. اختصارات الفلترة والترتيب (مهمة جداً للـ 23 خدمة لديك)

بدلاً من التمرير في قائمة طويلة من العمليات، يمكنك قص الجدول ليظهر ما تريده فقط:

- **`P` (Shift + p):** الفلترة حسب اسم العملية (اكتب `python` أو `odoo` واضغط Enter لرؤية خدماتك فقط).
    
- **`U` (Shift + u):** الفلترة بحسب اسم المستخدم (اكتب `odoo14` لترى العمليات التابعة له فقط وتخفي عمليات الـ `root`).
    
- **`C` (Shift + c):** الترتيب التلقائي حسب استهلاك **المعالج (CPU)** (الأعلى فالأقل).
    
- **`M` (Shift + m):** الترتيب التلقائي حسب استهلاك **الرام (Memory)**.
    
- **`D` (Shift + d):** الترتيب التلقائي حسب استهلاك **الهارد ديسك (Disk)**.
    

## 3. اختصارات إدارة العمليات الحية

- **`k` (Kill):** لإنهاء أو قتل عملية مباشرة من داخل `atop`. تضغط `k` ثم يطلب منك كتابة الـ `PID` ونوع الإشارة (مثلاً `9` للقتل الفوري).
    
- **`r` (Renice):** لتعديل أولوية العملية مباشرة. تضغط `r` ثم تكتب الـ `PID` ثم القيمة الجديدة (مثل `-5` أو `10`).
    

## 4. اختصارات التحكم في الوقت والعرض

- **`i` (Interval):** لتغيير وقت تحديث الشاشة. الافتراضي هو 10 ثوانٍ، لو ضغطت `i` وكتبت `2` سيقوم بالتحديث كل ثانيتين لمراقبة أدق.
    
- **مسافة (Spacebar):** لتحديث الشاشة فوراً في نفس اللحظة بدون انتظار وقت التحديث القادم.
    
- **`h` (Help):** يفتح لك لوحة المساعدة الرسمية داخل البرنامج لاستعراض كل الأوامر المتاحة.
    
- **`q` (Quit):** للخروج من البرنامج.
    

## 5. اختصارات "العودة بالزمن" (عند قراءة ملف لوج قديم `atop -r`)

عندما تفتح ملف لوج قديم لتشخيص مشكلة حدثت في الماضي، استخدم هذه الأزرار للتنقل عبر الوقت:

- **`t` (Time forward):** التقدم خطوة واحدة للأمام (حسب وقت حفظ اللوج، عادة 10 دقائق).
    
- **`T` (Shift + t / Time backward):** الرجوع خطوة واحدة للخلف (10 دقائق للوراء).
    
- **`b` (Begin time):** للقفز مباشرة إلى ساعة دقيقة (تضغط `b` ثم تكتب `15:30` ليأخذك للساعة الثالثة والنصف عصراً من ذلك اليوم فوراً).
    

حفظ هذه الاختصارات والتعود عليها سيوفر عليك وقتاً طويلاً جداً أثناء متابعة السيرفر وحل مشاكله.



---

### 6. Inspecting Process States (Running, Ready, Blocked, Zombie)

Table

| Command                                      | What It Shows                                                                                                                                                 |
| :------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `ps aux`                                     | `STAT` column shows state: R (running), S (sleeping/interruptible wait = blocked), D (uninterruptible sleep = blocked I/O), T (stopped), Z (zombie), X (dead) |
| `ps -eo pid,stat,cmd`                        | Custom state view                                                                                                                                             |
| `cat /proc/PID/status`                       | Detailed state: `State:`, `Pid:`, `PPid:`, `Threads:`                                                                                                         |
| `cat /proc/PID/stat`                         | Raw state code in field 3                                                                                                                                     |
| `cat /proc/PID/stack`                        | Kernel stack trace (shows why blocked)                                                                                                                        |
| `cat /proc/PID/wchan`                        | Wait channel (what kernel function it's blocked in)                                                                                                           |
| `watch -n 1 'ps -eo pid,stat,cmd \| grep Z'` | Monitor zombie processes in real-time                                                                                                                         |

**State Codes in `ps`:**

- `R` = Running or runnable (on run queue)
    
- `S` = Interruptible sleep (waiting for event, e.g., I/O)
    
- `D` = Uninterruptible sleep (usually I/O)
    
- `T` = Stopped by job control signal
    
- `t` = Stopped by debugger during trace
    
- `Z` = Zombie (defunct, not reaped by parent)
    
- `X` = Dead (should never be seen)
    

---

### 7. Process Data Structures (`/proc` — The Process List)

Table

|Command|Purpose|
|:--|:--|
|`ls /proc`|List all process directories (named by PID)|
|`ls /proc/PID/`|All kernel data structures for that process|
|`cat /proc/PID/cmdline`|Command that started the process|
|`cat /proc/PID/exe`|Symbolic link to actual executable|
|`cat /proc/PID/environ`|Environment variables (null-separated)|
|`cat /proc/PID/status`|Human-readable process status|
|`cat /proc/PID/stat`|Process statistics (raw numbers)|
|`cat /proc/PID/statm`|Memory usage in pages|
|`cat /proc/PID/maps`|Memory map (address space layout)|
|`cat /proc/PID/smaps`|Detailed memory map with RSS/PSS|
|`cat /proc/PID/fd/`|Open file descriptors (I/O info)|
|`ls -la /proc/PID/fd/`|List open files with targets|
|`cat /proc/PID/fdinfo/0`|Info about specific fd (read/write counts)|
|`cat /proc/PID/io`|I/O statistics (read/write bytes)|
|`cat /proc/PID/limits`|Resource limits (ulimit values)|
|`cat /proc/PID/cgroup`|Control group membership|
|`cat /proc/PID/sched`|Scheduling statistics|
|`cat /proc/PID/task/`|Threads of the process|
|`readlink /proc/PID/cwd`|Current working directory|
|`readlink /proc/PID/root`|Root directory (affected by chroot)|

---

### 8. Resource Limits and Control

Table

| Command                    | Purpose                                                 |
| :------------------------- | :------------------------------------------------------ |
| `ulimit -a`                | Display all resource limits for current shell           |
| `ulimit -u 100`            | Limit max user processes                                |
| `ulimit -v 500000`         | Limit virtual memory (KB)                               |
| `ulimit -t 60`             | Limit CPU time (seconds)                                |
| `nice -n 10 ./program`     | Start with lower priority (higher niceness)             |
| `renice 10 -p PID`         | Change priority of running process                      |
| `renice -n -5 -u username` | Change priority of all user's processes                 |
| `ionice -c 3 -p PID`       | Set I/O scheduling class (idle, best-effort, real-time) |
| `cpulimit -p PID -l 50`    | Limit CPU usage to 50% (install `cpulimit`)             |
| `taskset -c 0,1 ./program` | Pin process to specific CPUs                            |
| `taskset -pc 0 PID`        | Change CPU affinity of running process                  |
| `chrt -f -p 1 PID`         | Set FIFO real-time scheduling priority                  |
| `chrt -r -p 1 PID`         | Set round-robin real-time scheduling                    |
| `chrt -o -p 0 PID`         | Set back to normal (other) scheduling                   |

---

### 9. Tracing and Debugging (Mechanism Inspection)

Table

|Command|Purpose|
|:--|:--|
|`strace -p PID`|Trace system calls of a running process|
|`strace ./program`|Trace system calls from start|
|`strace -e open,read,write ./program`|Trace specific syscalls|
|`strace -f ./program`|Trace with child processes|
|`ltrace -p PID`|Trace library calls|
|`ltrace ./program`|Trace dynamic library calls|
|`gdb -p PID`|Attach debugger to running process|
|`gdb ./program` then `run`|Debug from start|
|`perf top`|Performance profiling|
|`perf record -p PID`|Record performance data for process|
|`perf stat ./program`|Performance counters|
|`cat /proc/PID/syscall`|Current syscall being executed|

---

### 10. I/O and File Descriptors

Table

| Command                 | Purpose                                   |
| :---------------------- | :---------------------------------------- |
| `lsof -p PID`           | List all open files of a process          |
| `lsof -u username`      | List all files opened by a user           |
| `lsof -i :8080`         | Find process using port 8080              |
| `lsof +D /path`         | List processes using files in directory   |
| `fuser -v /path/file`   | Find processes using a specific file      |
| `fuser -k /path/file`   | Kill processes using a file               |
| `fuser -n tcp 8080`     | Find process using TCP port               |
| `ss -tlnp`              | Show listening TCP sockets with processes |
| `netstat -tlnp`         | Legacy socket/process listing             |
| `ls -la /proc/self/fd/` | Inspect your shell's own file descriptors |

---

### 11. Process Environment and Context

Table

|Command|Purpose|
|:--|:--|
|`env`|Display environment variables|
|`env VAR=value ./program`|Run with modified environment|
|`export VAR=value`|Set variable for child processes|
|`unset VAR`|Remove variable from environment|
|`printenv PATH`|Print specific environment variable|
|`echo $$`|PID of current shell|
|`echo $PPID`|PID of parent process|
|`echo $!`|PID of last background command|
|`echo $?`|Exit code of last foreground command|
|`trap "echo done" EXIT`|Set signal handlers in shell scripts|
|`trap - EXIT`|Remove signal handler|

---

### 12. Process Trees and Relationships

Table

| Command                           | Purpose                             |
| :-------------------------------- | :---------------------------------- |
| `pstree`                          | Visual tree of all processes        |
| `pstree -p`                       | With PIDs                           |
| `pstree -u`                       | Show user transitions               |
| `ps -ejH`                         | Process tree with ASCII art         |
| `ps axjf`                         | Forest view (tree)                  |
| `cat /proc/PID/stat`              | Field 4 is PPID                     |
| `cat /proc/PID/task/PID/children` | List child processes (kernel 4.13+) |
| `fuser -v .`                      | Show which processes have cwd here  |

---

### 13. Daemons and Long-Running Processes

Table

|Command|Purpose|
|:--|:--|
|`systemctl status service`|Check daemon status|
|`systemctl start/stop/restart service`|Control daemons|
|`systemctl enable/disable service`|Auto-start configuration|
|`journalctl -u service`|View daemon logs|
|`start-stop-daemon --start --exec /path`|Legacy daemon control|
|`daemonize ./program`|Convert program to daemon (install `daemonize`)|
|`screen -S name`|Create persistent terminal session|
|`screen -r name`|Reattach to session|
|`tmux new -s name`|Alternative to screen|
|`tmux attach -t name`|Reattach to tmux session|
|`dtach -A /tmp/socket ./program`|Minimal session persistence|

---

### 14. Batch and Scheduling

Table

|Command|Purpose|
|:--|:--|
|`atq`|List pending `at` jobs|
|`atrm 1`|Remove `at` job 1|
|`crontab -l`|List cron jobs|
|`crontab -e`|Edit cron jobs|
|`batch`|Run command when system load permits|
|`systemd-run --on-calendar="..." ./program`|systemd timer alternative|

---

### 15. Process Groups and Sessions

Table

|Command|Purpose|
|:--|:--|
|`ps -eo pid,pgid,sid,cmd`|Show PID, process group, session ID|
|`setsid ./program`|Run in new session (new SID)|
|`setpgid()`|(C API) Set process group — relevant to shell job control|
|`kill -9 -PGID`|Kill entire process group (negative PGID)|
|`kill -HUP -1`|Send SIGHUP to all processes in session|

---

> **Troubleshooting workflow:** Mystery process consuming 100% CPU? Don't just `kill` it. Run:
> 
> bash
> 
> ```bash
> ps -eo pid,ppid,comm,args | grep <PID>
> pstree -p <PID>
> cat /proc/<PID>/status | grep PPid
> ```
> 
> Trace the lineage. Is it a cron job? A systemd timer? A Kubernetes sidecar that got orphaned? The PPID tells the story.


---

ما هو dmesg

أمر **`dmesg`** (اختصار لـ **Diagnostic Message** أو **Display Message**) هو واحد من أهم الأدوات الأساسية في نظام لينكس، ووظيفته هي **طباعة وفحص سجل رسائل نواة النظام (Kernel Ring Buffer)**.

عندما يبدأ السيرفر في العمل، تكون النواة (Kernel) هي أول ما يتم تحميله، وهي المسؤولة عن التعرف على العتاد (Hardware) وإدارة العمليات. بما أن خدمات الـ Logging العادية (مثل `syslog` أو `journald`) لا تكون قد بدأت في العمل بعد أثناء ثواني الإقلاع الأولى، تقوم النواة بكتابة كل تشخيصاتها وأخطائها في مساحة ذاكرة مؤقتة دائرية تسمى الـ **Ring Buffer**. أمر `dmesg` هو الأنبوب الذي يقرأ من هذه الذاكرة مباشرة.

## متى تحتاج لاستخدام `dmesg` كمهندس DevOps؟

ستجد نفسك تلجأ لهذا الأمر في ثلاث حالات حرجة جداً:

1. **صيد رصاصات الـ `OOM-Kill`:** عندما تسقط إحدى خدمات Odoo الـ 23 لديك فجأة دون أن تترك أي أثر في لوج الخدمة نفسه، اكتب `dmesg` فوراً لتتأكد ما إذا كانت النواة قد قتلتها بسبب نفاد الرام.
    
2. **تشخيص أخطاء الـ `Segfault`:** إذا انارت مكتبة C متصلة بالبايثون وتسببت في قتل العملية، `dmesg` سيخبرك بالملي ثانية وعنوان الذاكرة المتسبب في الانهيار.
    
3. **مشاكل العتاد والشبكة (Hardware/Network):** إذا سقط كارت الشبكة الافتراضي للسيرفر، أو حدث بطء شديد مفاجئ في الهارد ديسك (`vda`)، أو قمت بتركيب أقراص جديدة وتود رؤية كيف تعرف النظام عليها.
    

## أشهر خيارات (Flags) استخدام `dmesg`

إذا كتبت `dmesg` بمفرده، سيطبع لك آلاف السطور القديمة والجديدة وبأوقات غير مفهومة (عبارة عن ثوانٍ منذ إقلاع السيرفر). لذلك استخدم هذه الخيارات الذكية لجعله مقروءاً:

### 1. عرض الوقت بشكل بشري مفهوم (`-T` أو `--ctime`)

بشكل افتراضي يظهر الوقت هكذا `[ 1234.56789]`. لجعل الوقت يظهر بالتاريخ والساعة والدقيقة الحالية:

Bash

```
sudo dmesg -T
```

### 2. الفلترة حسب مستويات الخطأ (`-l` أو `--level`)

النواة تصنف الرسائل حسب خطورتها (مثل: `err` للخطأ، `crit` للمرحلة الحرجة، `warn` للتحذير). لرؤية الأخطاء والمصائب الحرجة فقط في السيرفر:

Bash

```
sudo dmesg -T -l err,crit
```

### 3. الفلترة الحية (مراقبة السيرفر فوراً `-w` أو `--follow`)

تماماً مثل أمر `tail -f`، هذا الخيار يترك الشاشة مفتوحة ويعرض لك أي رسالة تطلقها النواة في نفس ثانية حدوثها (ممتاز أثناء عمل تجارب ضغط على السيرفر):

Bash

```
sudo dmesg -Tw
```

## حيل عملية لبيئة العمل لديك (البحث السريع)

بما أنك تبحث دائماً عن استقرار خدماتك، يمكنك دمج `dmesg` مع أمر `grep` الشهير للوصول للقاتل فوراً:

- **للبحث عن العمليات التي ماتت بسبب نقص الرام:**
    
    Bash
    
    ```
    sudo dmesg -T | grep -i "oom"
    ```
    
- **للبحث عن أي نسخة Odoo أو بايثون انهارت بسبب خطأ ذاكرة:**
    
    Bash
    
    ```
    sudo dmesg -T | grep -i "segfault"
    ```
    
- **للبحث عن رسائل النواة المتعلقة بالقرص الصلب الافتراضي الخاص بك (`vda`):**
    
    Bash
    
    ```
    sudo dmesg -T | grep "vda"
    ```
    

***باختصار، `dmesg` هو الصندوق الأسود للسيرفر***؛ عندما يعجز الـ `atop` أو لوج البرامج العادية عن تفسير سبب سقوط أو ثقل النظام، فإن الإجابة القاطعة تكون دائماً مخبأة داخل `dmesg`.



