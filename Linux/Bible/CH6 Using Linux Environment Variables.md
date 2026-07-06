# IN THIS CHAPTER

- Looking at environment variables  
- Creating your own local variables  
- Removing variables  
- Exploring default shell environment variables Setting the PATH environment variable Locating environment files
- Using variable arrays

**الفصل السادس: Using Linux Environment Variables (استخدام متغيرات البيئة في لينكس)** من الإصدار الرابع للكتاب.

في الفصل الخامس، مررنا سرياً على فكرة المتغيرات، أما في هذا الفصل، فسنغوص في تفاصيلها، لأنها بمثابة "الذاكرة" التي تعتمد عليها كل البرامج والسكريبتات لتحديد سلوكها.

## جوهر الفصل السادس: ما هي متغيرات البيئة؟

تخيل متغيرات البيئة كـ **"مفكرة صغيرة"** يحتفظ بها نظام التشغيل في جيبه، مكتوب فيها معلومات يحتاجها أي برنامج يشتغل، مثل: _من هو المستخدم الحالي؟ أين مجلده الرئيسي؟ أين توجد البرامج التي يمكن تشغيلها؟_

يقسم الكتاب هذه المتغيرات إلى نوعين رئيسيين بناءً على نطاق عملها (Scope):

### 1. المتغيرات المحلية (Local Variables)

- هي متغيرات يتم تعريفها داخل الـ Shell الحالي **فقط**.
    
- البرامج الفرعية (Child Processes) أو الـ Shells الأخرى التي تفتحها لا يمكنها رؤية هذه المتغيرات.
    
- تختفي تماماً بمجرد إغلاق نافذة الـ Terminal الحالية.
    

### 2. متغيرات البيئة العامة (Environment/Global Variables)

- هي متغيرات مرئية للـ Shell الحالي **ولأي برنامج فرعي (Child Process) يتم تشغيله من هذا الـ Shell**.
    
- تُستخدم لتمرير الإعدادات للبرامج (مثل إعدادات اللغة، مسارات النظام، أو مفاتيح الـ API في شغل الـ DevOps).
    

## خارطة طريق الفصل السادس (أهم المفاهيم التي سندرسها):

1. **كيفية إنشاء واستعراض المتغيرات:** (التعمق في `set` و `env` و `printenv` التي رأيناها سابقاً ولكن مع فهم آلية عملها).
    
2. **تصدير المتغيرات (Exporting Variables):** كيف نحول متغير محلي إلى عالمي باستخدام أمر `export`.
    
3. **حذف المتغيرات:** باستخدام أمر `unset`.
    
4. **المتغيرات الافتراضية للنظام (Default System Variables):** فهم المتغيرات الحيوية مثل `$PATH` و `$HOME` و `$USER` و `$LANG`.
    
5. **تعديل متغير الـ `PATH`:** (واحد من أهم الدروس لمهندسي الأنظمة لتشغيل السكريبتات الخاصة بهم من أي مكان).
    
6. **جعل المتغيرات دائمة (Permanency):** أين نكتب المتغيرات لكي لا تختفي عند إعادة تشغيل الجهاز (ملفات الـ Configuration).
    
7. **مصفوفات المتغيرات (Variable Arrays):** ميزة متقدمة في Bash تتيح لك تخزين أكثر من قيمة في متغير واحد.
    

### لنبدأ بالخطوة الأولى: التفريق العملي بين Local و Global

في الـ Terminal الخاص بك (كـ `root` أو كمستخدم عادي):

1. قم بإنشاء متغير محلي:
    
    Bash
    
    ```
    my_local_var="I am local"
    ```
    
2. جرب طباعته في نفس الـ Shell:
    
    Bash
    
    ```
    echo $my_local_var
    ```
    
    _(ستظهر لك الجملة بشكل عادي)._
    
3. الآن، افتح Shell فرعي بالداخل عبر كتابة كلمة:
    
    Bash
    
    ```
    bash
    ```
    
4. جرب طباعة المتغير الآن داخل الـ Shell الفرعي:
    
    Bash
    
    ```
    echo $my_local_var
    ```
    
    _(لن يظهر لك أي شيء! لأن المتغير محلي ولم ينتقل للابن)._
    
5. اخرج من الـ Shell الفرعي للعودة للأصل بكتابة:
    
    Bash
    
    ```
    exit
    ```
    

**هل قمت بتجربة هذه الخطوات؟ لتخبرني بالنتيجة ونرى كيف نستخدم `export` لجعل الابن يرى المتغير في الخطوة التالية؟**


---

[Q]
لماذا السلوك مختلف

$ printenv HOME/home/christine
$
$ env HOME
env: 'HOME': No such file or directory
$

هذا سؤال ذكي جداً ويمس صميم فهم كيفية عمل الأوامر وتمرير العوامل (Arguments) في لينكس!

السبب في اختلاف السلوك هو أن **طريقة عمل وفلسفة الأمر `printenv` تختلف تماماً عن الأمر `env`**، بالرغم من أن كلاهما يتعامل مع متغيرات البيئة.

دعنا نحلل ماذا حدث في كل حالة لتفهم السر:

### 1. الحالة الأولى: `$ printenv HOME`

- **كيف يعمل `printenv`؟** هذا الأمر مصمم خصيصاً لطباعة قيم متغيرات البيئة. وهو يتوقع منك أن تعطيه **"اسم المتغير"** كمجرد نص عادي (String) بدون علامة `$`.
    
- **ماذا حدث هنا؟** أنت مررت له كلمة `HOME` كاسم للمتغير. قام الأمر بالبحث في الذاكرة عن متغير بهذا الاسم، ووجد أن قيمته هي `/home/christine` فقام بطباعتها فوراً.
    

### 2. الحالة الثانية: `$ env HOME`

- **كيف يعمل `env`؟** الوظيفة الأساسية للأمر `env` ليست طباعة متغير محدد، بل له وظيفتان:
    
    1. إذا كتبته بمفرده (`env`)، يعرض **كل** متغيرات البيئة.
        
    2. إذا كتبت بعده اسماً، فهو يتوقع أنك تريد **تشغيل برنامج خارجي** في بيئة مخصصة. الصيغة العامة له هي: `env [Variable=Value] [Command]`.
        
- **ماذا حدث هنا؟** عندما كتبت `env HOME`، اعتبر الـ Shell أن كلمة `HOME` هي **اسم لبرنامج أو أمر خارجي** تريد تشغيله!
    
- لذلك قام النظام بالبحث في مجلدات الـ `$PATH` عن برنامج حقيقي حركي اسمه `HOME` على القرص الصلب ليتنفيذه، وبما أنه لا يوجد برنامج بهذا الاسم، رد عليك النظام بالخطأ الشهير:
    
    > `env: 'HOME': No such file or directory` _(أي: يا مستخدم، أنا بحثت عن برنامج اسمه HOME لكي أشغله لك، ولكني لم أجد هذا الملف أو المجلد في النظام)._
    

### ملخص الفارق السحري:

- `printenv` يرى الكلمة التي بعده كـ **"اسم متغير بيئة"** ليعرض قيمته.
    
- `env` يرى الكلمة التي بعده كـ **"أمر/برنامج خارجي"** تريد تشغيله وتعديل بيئته.
    

### حيلة إضافية: كيف تجعل `env` يعرض متغير واحد؟

أمر `env` لا يستطيع البحث عن متغير بمفرده، ولكي تجعله يفعل ذلك، يجب أن تدمجه مع أمر البحث `grep` باستخدام الأنبوب (Pipe) هكذا:

Bash

```
env | grep HOME
```

هنا سيقوم `env` بطباعة كل شيء، ثم يقوم `grep` بفلترة السطور وإظهار السطر الخاص بـ `HOME` فقط. لذلك، عندما تريد معرفة قيمة متغير واحد مباشرة، **`printenv` هو الخيار الأسهل والأسرع دائمًا.**



----
---
---

# 6.1 Exploring Environment Variables
## 6.1.1 Looking at global environment variables

[Q]

اعطنى مثال على 
env [Variable=Value] [Command]

اعطنى مثال على

env [Variable=Value] [Command]

استخدام الأمر `env [Variable=Value] [Command]` هو واحد من أقوى الأساليب التي يحتاجها مهندسو الـ DevOps ومسؤولو الأنظمة، والفكرة الجوهرية منه هي: **تشغيل برنامج معين ببيئة مخصصة أو مؤقتة دون تعديل متغيرات البيئة الخاصة بنظامك الحالي.**

إليك أمثلة عملية من واقع العمل لتوضيح الفكرة:

### المثال الأول: تغيير لغة مخرجات أمر معين مؤقتاً (مثال حيوي)

تخيل أن لغة السيرفر أو جهازك الحالية هي العربية أو الفرنسية، وتريد تشغيل أمر يعرض لك الوقت والتاريخ باللغة الإنجليزية فقط لنسخ المخرجات في سكريبت آخر، دون تغيير لغة الجهاز بالكامل.

المتغير المسؤول عن اللغة هو `LANG`. سنقوم بتشغيل الأمر `date` بلغة إنجليزية (`en_US.UTF-8`):

Bash

```
env LANG=en_US.UTF-8 date
```

- **ماذا حدث هنا؟** قام `env` بإنشاء بيئة مؤقتة معزولة تحتوي على `LANG=en_US.UTF-8` ثم قام بتشغيل الأمر `date` داخلها.
    
- بمجرد انتهاء أمر `date` وطباعة النتيجة، اختفت هذه البيئة. إذا كتبت `echo $LANG` بعدها، ستجد أن لغة جهازك الأصلية لم تتأثر مطلقاً.
    

### المثال الثاني: سيناريو DevOps حقيقي (تشغيل سكريبت بمفتاح API مؤقت)

تخيل أنك كتبت سكريبت اسمه `deploy.sh` يقوم برفع ملفات إلى خادم سحابي (مثل AWS أو حزمة معينة). هذا السكريبت مبرمج لكي يبحث عن متغير بيئة اسمه `API_KEY`.

بدلاً من عمل `export API_KEY="12345"` في الـ Terminal الخاص بك (مما يجعله مكشوفاً ومتاحاً لأي أمر آخر تكتبه لاحقاً)، يمكنك تمريره بشكل آمن وسري لهذا السكريبت فقط أثناء تشغيله:

Bash

```
env API_KEY="xyz789_secret" ./deploy.sh
```

- **النتيجة:** السكريبت سيعمل بنجاح لأنه سيرى المتغير `API_KEY` داخل بيئته الفرعية، وبمجرد أن ينتهي السكريبت، يختفي المفتاح تماماً من الذاكرة ولا يترك أي أثر في الـ Terminal الحالي.
    

### المثال الثالث: تشغيل برنامج بملف إعدادات مخصص (Custom HOME)

بعض البرامج تبحث تلقائياً عن ملفات إعداداتها داخل المجلد الرئيسي للمستخدم عبر المتغير `$HOME`. إذا كنت تريد تشغيل برنامج (مثلاً أداة تتبع مثل `git` أو تطبيق معين) وتوهمه بأن مجلده الرئيسي هو مجلد مؤقت اسمه `/tmp/fake_home`:

Bash

```
env HOME=/tmp/fake_home git config --list
```

هنا سيبحث برنامج `git` عن الإعدادات داخل مجلد `/tmp/fake_home` بدلاً من مجلدك الأصلي `/home/ahmad`.

### ملاحظة ذكية من الكتاب (إصدار Bash الحديث):

في الـ Bash، يمكنك تحقيق نفس النتيجة تماماً **بدون كتابة كلمة `env`**، بمجرد وضع المتغير قبل الأمر مباشرة هكذا:

Bash

```
LANG=en_US.UTF-8 date
```

ولكن الكتاب يذكر `env` لأنها الطريقة القياسية (POSIX compliant) التي تضمن عمل السناريو على أي Shell أخرى قديمة أو مختلفة في أنظمة Unix المتنوعة.


-----


## 6.1.2 Looking at local environment variables

- In fact, the Linux system also defines standard local environment variables for you by default.
- you can also define your own local variables [user-defined local variables]

---

## 6.2 Setting User-Defined Variables

### 6.2.1 Setting local user-defined variables

- Notice that for the local variable you defined, you used **lowercase letters**, whereas the system environment variables you've seen so far have all used **uppercase letters**.
```
$ my_variable = "Hello World"  
bash: my_variable: command not found... $
```



After you set a local variable, it's available for use anywhere within your shell process. However, if you spawn another shell, it's not available in the child shell:

```
$ my_variable="Hello World"
$ 
$ bash  
$ echo $my_variable

$ exit  
exit  
$ echo $my_variable Hello World  
$
```

- The local variable set within the child shell doesn't exist after a return to the parent shell.

## 6.2.2 Setting global environment variables

- Global environment variables are visible from any child processes created by the parent process that sets the variable.
- The method used to create a global environment variable is to first create a local variable and then export it to the global environment.
- This is done by using the export command and the variable name (minus the dollar sign):
```
$ my_variable="I am Global now" 
$  
$ export my_variable  
$

$ echo $my_variable I am Global now  
$ bash  
$ echo $my_variable I am Global now

$ exit  
exit  
$ echo $my_variable I am Global now  
$
```

- Changing a global environment variable within a child shell does not affect the variable's value in the parent shell:

```
$ export my_variable="I am Global now" 
$ echo $my_variable  
I am Global now  
$
$ bash  
$ echo $my_variable 
I am Global now  
$ my_variable="Null" 
$ echo $my_variable Null  
$ exit  
exit  
$  
$ echo $my_variable 
I am Global now  
$
```

- A child shell cannot even use the export command to change the parent shell's global variable's value:
```
$ echo $my_variable I am Global now  
$  
$ bash
$ export my_variable="Null" 
$ echo $my_variable  
Null  
$ exit
exit  
$  
$ echo $my_variable 
I am Global now  
$
```


---
---

## 6.3 Removing Environment Variables


----
---

## 6.4 Uncovering Default Shell Environment Variables

- The Bash shell uses specific environment variables by default to define the system environment. 
- You can always count on these variables being set or available to be set on your Linux system. 
- Because the Bash shell is a derivative of the original Unix Bourne shell, it also includes environment variables originally defined in that shell



TABLE 6-2 The Bash Shell Environment Variables:

|              |                                                                                                                                                  |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Variable** | **Description**                                                                                                                                  |
| BASH         | The full pathname to execute the current instance of the Bash shell                                                                              |
| ENV          | When set, executes the startup file defined before a Bash shell script runs (it is used only when the Bash shell has been invoked in POSIX mode) |
| GROUPS       | A variable array containing the list of groups of which the current user is a member                                                             |
| HISTFILE     | The name of the file in which to save the shell history list (.bash_history by default)                                                          |
| HOSTFILE     | Contains the name of the file that should be read when the shell needs to complete a hostname                                                    |
| HOSTNAME     | The name of the current host                                                                                                                     |
| HOSTTYPE     | A string describing the machine the Bash shell is running on                                                                                     |
| IGNOREEOF    | The number of consecutive EOF characters the shell must receive before exiting (if this value doesn't exist, the default is 1)                   |
| SHELL        | The full pathname to the Bash shell                                                                                                              |

---
---

## 6.5 Setting the PATH Environment Variable


- When you enter an external command (see Chapter 5, “Understanding the Shell”) in the shell CLI, the shell must search the system to find the program. The PATH environment variable defines the directories it searches looking for commands and programs. On this Ubuntu Linux system, the PATH environment variable looks like this:

```
$ echo $PATH /usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin: /sbin:/bin:/usr/games:/usr/local/games:/snap/bin  
$
```



- If a command's or program's location is not included in the PATH variable, the shell cannot find it without an absolute directory reference. If the shell cannot find the command or program, it produces an error message:

```
$ myprog  
myprog: command not found $
```

- The problem is that sometimes applications place their executable programs in directories that aren't in the PATH environment variable. The trick is to ensure your PATH environment variable includes all the directories where your applications reside.

- All you need to do is reference the original PATH value, add a colon (:), and type in the new directory using an absolute directory reference:
```
$ ls /home/christine/Scripts/  
myprog  
$ echo $PATH 
/home/christine/.local/bin:/home/christine/bin:/usr/local/bin:/usr/bin:/usr/local/sbin:/usr/sbin
$  
$ PATH=$PATH:/home/christine/Scripts 
$  
$ myprog  
The factorial of 5 is 120  
$
```

- If you want your program's location to be available to subshells, be sure to export your modified PATH environment variable.


---
---

## 6.6 Locating System Environment Variables

- The trick is in how these environment variables are made persistent.
- When you start a Bash shell by logging into the Linux system, by default Bash checks several files for commands. These files are called **startup files** or **environment files**. Which startup files Bash processes depends on the method you use to start the Bash shell. You can start a Bash shell in three ways:

	- As a default login shell at login time
	- As an interactive shell that is started by spawning a subshell
	- As a noninteractive shell to run a script

The following sections describe the startup files the Bash shell executes in each of these startup methods.

### 6.6.1 Understanding the login shell process

- When you log into the Linux system, the Bash shell starts as a **login shell**. 
- The login shell typically looks for five different startup files to process commands from:


```
/etc/profile
$HOME/.bash_profile
$HOME/.bashrc
$HOME/.bash_login
$HOME/.profile
```

- The `/etc/profile` file is the main **default startup file** for the Bash shell on the system. All users on the system execute this startup file when they log in.
- The other four startup files are **specific for each user**, located in the home (`$HOME`) directory, and can be customized for an individual user's requirements. Let's look more closely at these files.


#### 6.6.1.1 Viewing the /etc/profile file

The `/etc/profile` file is the main default startup file for the Bash shell. Whenever you log into the Linux system, Bash executes the commands in the /etc/profile startup file first. Different Linux distributions place different commands in this file.
On this Ubuntu Linux system, the file looks like this:
```
$ cat /etc/profile  
# /etc/profile: system-wide .profile file for the Bourne shell (sh(1))  
# and Bourne compatible shells (bash(1), ksh(1), ash(1), ...).

   if [ "${PS1-}" ]; then
     if [ "${BASH-}" ] && "$BASH" != "/bin/sh" ]; then
       # The file bash.bashrc already sets the default PS1.
       # PS1='\h:\w\$ '
       if [ -f /etc/bash.bashrc ]; then
         . /etc/bash.bashrc
       fi
     else
       if [ "`id -u`" -eq 0 ]; then
		 PS1='# ' 
	   else
		 PS1='$ ' 
		fi
	  fi
    fi

   if [ -d /etc/profile.d ]; then
     for i in /etc/profile.d/*.sh; do
       if [ -r $i ]; then
         . $i 
       fi
      done
      unset i 
fi
$
```

- Each distribution's /etc/profile file has different settings and commands. For example, notice that a file is mentioned in this Ubuntu distribution's `/etc/profile` file, called `/etc/bash.bashrc` . It contains system environment variables.

- Both distributions' /etc/profile files use a certain feature. It is a for statement that iterates through any files located in the /etc/profile.d directory.
- On this Ubuntu Linux system, the following files are in the /etc/profile.d directory:
```
$ ls /etc/profile.d  
01-locale-fix.sh bash_completion.sh gawk.csh Z97- byobu.sh
```

---

#### 6.6.1.2 Viewing the $HOME startup files

- The remaining startup files are all used for the same function — to provide a user-specific startup file for defining user-specific environment variables

---
---

### 6.6.2 Understanding the interactive shell process

- If you start a Bash shell without logging into a system (if you just type bash at a CLI prompt, for example), you start what's called an **interactive shell**.
- The interactive shell, like the **login shell**, provides a CLI prompt for you to enter commands.

- If Bash is started as an interactive shell, it doesn't process the /etc/profile file. Instead, it checks only for the `.bashrc` file in the user's `$ HOME` directory.

- The `.bashrc` file does two things. **First**, it checks for a common `bashrc` file in the `/etc` directory. **Second**, it provides a place for the user to enter personal command aliases (discussed in Chapter 5) and script functions (described in Chapter 17).



في الإصدار الرابع من كتاب _Linux Command Line and Shell Scripting Bible_، يُعد جزء **"فهم عملية الـ Shell التفاعلي" (Understanding the interactive shell process)** من أعمق الأجزاء التي تشرح كيف تبدأ بيئة عملك وتتشكل منذ لحظة تشغيل الـ Terminal وحتى يصبح جاهزاً لاستقبال أوامرك.

لفهم هذه العملية تماماً، يجب أن نعرف أن الـ Shell عندما يفتح بشكل تفاعلي (Interactive)، فإنه يمر برحلة منظمة جداً للبحث عن "ملفات الإعدادات" وقراءتها وترتيبها لتجهيز المتغيرات والـ Aliases الخاصة بك.

وينقسم الـ Interactive Shell إلى نوعين رئيسيين، تختلف طريقة معالجة النظام للمتغيرات بناءً عليهما:

## 1. الـ Interactive Login Shell (قذيفة تسجيل الدخول التفاعلية)

### متى يحدث هذا؟

عندما تبدأ جلسة Linux من الصفر وتطلب منك الشاشة إدخال اسم المستخدم (Username) وكلمة المرور (Password)، مثل:

- عند الدخول إلى سيرفر عن بعد عبر الـ **SSH**.
- عند الانتقال إلى واجهة سطر الأوامر الافتراضية في لينكس عبر أزرار `Ctrl + Alt + F3`.
- عند كتابة الأمر `bash --login`.
    

### ماذا يفعل النظام خلف الكواليس؟

بمجرد دخولك بنجاح، يبدأ الـ Bash في قراءة ملفات الإعدادات بترتيب صارم جداً لبناء متغيرات البيئة (Environment Variables). هذا الترتيب هو:

1. **`/etc/profile`:** هذا هو الملف الأم (الرئيسي للنظام). يقرأه الـ Shell أولاً لأنه يحتوي على الإعدادات العامة التي تطبق على **جميع المستخدمين** في الجهاز.
    
2. **ملفات المستخدم الخاصة (في المجلد الرئيسي `~`):** بعد الانتهاء من الملف العام، يذهب الـ Shell إلى مجلدك الخاص ويبحث عن **ملف واحد فقط** وينفذه بناءً على الترتيب التالي (بمجرد أن يجد أول ملف منها يتوقف عن البحث عن البقية):
    
    - أ) `~/.bash_profile`
    - ب) `~/.bash_login`
    - ج) `~/.profile`
        

## 2. الـ Interactive Non-Login Shell (قذيفة تفاعلية بدون تسجيل دخول)

### متى يحدث هذا؟

هذا هو السيناريو الأكثر تكراراً في حياتك اليومية كمهندس أنظمة:

- عندما تكون داخل واجهة رسومية (مثل Ubuntu Desktop) وتضغط على `Ctrl + Alt + T` لفتح نافذة Terminal جديدة.
- عندما تكون داخل الـ Terminal بالفعل وتكتب أمر `bash` لفتح Shell فرعي.
- هنا، النظام يعرف هويتك بالفعل ولم يطلب منك اسم مستخدم وكلمة مرور مجدداً.
    

### ماذا يفعل النظام خلف الكواليس؟

بما أنه ليس Login Shell، فإن الـ Bash يتخطى تماماً قراءة ملف `/etc/profile` والملفات التابعة له، ويذهب مباشرة لقراءة ملفين محددين
1. **`~/.bashrc`:** (الموجود في مجلدك الخاص). هذا هو الملف الأهم على الإطلاق للمستخدم التفاعلي، وهو المكان الذي نضع فيه الـ Aliases والمتغيرات المحلية التي نريدها أن تظهر في كل Terminal نفتحه.
2. **`/etc/bash.bashrc`:** (في بعض التوزيعات) لملفات الإعدادات العامة للـ Non-login.
    

## جدول المقارنة والتأثير على المتغيرات

فهم هذه العملية يفسر لك أكبر لغز يواجه المبتدئين: _"لماذا عندما أكتب متغيراً أو Alias في ملف معين، يظهر لي عندما أتصل بـ SSH ولكنه يختفي عندما أفتح الـ Terminal العادي؟"_

|نوع الـ Shell|هل يطلب كلمة مرور؟|الملفات التي يقرأها (بالترتيب)|فائدته التقنية|
|---|---|---|---|
|**Interactive Login**|نعم (أو عبر مفتاح SSH)|`/etc/profile`<br><br>  <br><br>ثم<br><br>  <br><br>`~/.bash_profile` أو `~/.profile`|بناء البيئة الأساسية للنظام من الصفر وتحديد مسارات الـ `$PATH` العامة.|
|**Interactive Non-Login**|لا (يفتح نافذة جديدة فقط)|`~/.bashrc`|تكرار وتحديث الـ Aliases والإعدادات الشخصية بسرعة مع كل نافذة جديدة دون إعادة تحميل إعدادات النظام بالكامل.|

### نصيحة الكتاب (الإصدار الرابع) لمحترفي الـ DevOps:

بما أن ملفات الـ Login والـ Non-login منفصلة، جرت العادة التقنية في توزيعات مثل Ubuntu و Debian أن يتم وضع كود صغير داخل ملف `~/.profile` أو `~/.bash_profile` يقوم بـ "استدعاء" ملف `.bashrc` تلقائياً.

إذا فتحت ملف `~/.profile` على جهازك الآن، ستجد غالباً هذا الكود بداخله:

Bash

```
# if running bash
if [ -n "$BASH_VERSION" ]; then
    # include .bashrc if it exists
    if [ -f "$~/.bashrc" ]; then
        . "$~/.bashrc"
    fi
fi
```

**معنى هذا الكود:** _"حتى لو كنت Login Shell، اذهب واقرأ ملف `.bashrc` أيضاً لكي تتوحد الإعدادات في الحالتين ولا تضطر لكتابة إعداداتك مرتين"_.


---

[Q]
وكيف استفيد من هذه المعرفة؟

[A]

الاستفادة من فهم عملية **الـ Interactive Shell** وملفات البدء الخاصة بها هي ما يفرّق بين مستخدم لينكس العادي والمحترف (خاصة في مجالات هندسة الأنظمة والـ DevOps). هذا الفهم يمنحك قوة التحكم الكامل في بيئتك الآلية والشخصية.

إليك السيناريوهات العملية والنقاط التي ستستفيد منها مباشرة في عملك اليومي:

## 1. حل مشكلة "الأمر لا يعمل بعد إعادة التشغيل" (Persistence)

من أكثر الأخطاء الشائعة هي أن يقوم المهندس بتعريف متغير بيئة هام (مثل مفتاح للـ API أو رابط لقاعدة بيانات) هكذا:

Bash

```
export DB_URL="mongodb://localhost:27017"
```

الأمر سيعمل معه طوال اليوم، ولكن بمجرد إغلاق السيرفر أو فتح نافذة Terminal جديدة يختفي المتغير وتتوقف البرامج.

- **كيف تستفيد؟** الآن بعد أن عرفت أن الـ Non-Login Shell يقرأ ملف `~/.bashrc` في كل مرة يفتح فيها، ستذهب مباشرة وتضع هذا السطر في نهاية ملف `~/.bashrc`. هكذا تضمن أن المتغير سيتم تحميله **تلقائياً وبشكل دائم** في كل مرة تعمل فيها على السيرفر.
    

## 2. تخصيص بيئة العمل لزيادة إنتاجيتك (Customization)

يمكنك تحويل الـ Terminal الخاص بك إلى أداة ذكية مخصصة لك فقط عبر إضافة الـ Aliases والدوال داخل ملف `~/.bashrc`.

- **أمثلة لما يمكنك إضافته:**
    
    - **اختصار التحديث:** `alias update='sudo apt update && sudo apt upgrade -y'`
    - **تأمين الأوامر الخطيرة:** `'alias rm='rm -i` (هذا الاختصار سيجعل النظام يسألك دائماً "هل أنت متأكد؟" قبل حذف أي ملف، مما يحميك من الكوارث).
        
    - **تغيير شكل سطر الأوامر (Prompt):** يمكنك تعديل المتغير `PS1` لتغيير الألوان وإظهار اسم الفرع الحالي في Git مباشرة على الشاشة.
        

## 3. حل مشاكل السكريبتات المؤتمتة (Cron Jobs & Automation)

في الـ DevOps، نقوم بجدولة سكريبتات لتشتغل تلقائياً في الخلفية باستخدام أداة مثل **Cron**، أو عبر أدوات الـ CI/CD مثل **Jenkins** و **GitHub Actions**.

- **المشكلة الشهيرة:** تكتب سكريبت ويعمل معك بشكل ممتاز عندما تشغله بيدك، ولكن عندما يشتغل تلقائياً عبر الـ Cron يعطيك خطأ مثل `command not found`.
    
- **كيف تستفيد من علمك؟** الآن أنت تعرف السبب! الـ Cron أو الـ CI/CD يفتح الـ Shell كـ **Non-Interactive Shell** (أي قذيفة غير تفاعلية)، وبالتالي **لا يقرأ** ملف `.bashrc` الخاص بك، وبالتالي لا يرى المسارات الموجودة في `$PATH`.
    
- **الحل الاحترافي:** ستعرف أنه لكي يعمل السكريبت المؤتمت بنجاح، يجب عليك إما كتابة المسارات الكاملة للأوامر داخل السكريبت (مثل `/usr/bin/python3` بدلاً من `python3`)، أو أن تقوم بـ "استدعاء" ملف البيئة يدوياً في أول السكريبت باستخدام أمر `source`:
    
    Bash
    
    ```
    #!/bin/bash
    source /home/ahmad/.bashrc
    # الآن السكريبت سيرى كل متغيراتك وأوامرك بأمان
    ```
    

## 4. إعداد السيرفرات للمستخدمين الجدد (System Administration)

إذا كنت مسؤولاً عن سيرفر يدخل عليه مجموعة من المطورين، وتريد فرض إعدادات أمان معينة، أو ترحيب بـ البانر (Banner) يظهر لكل شخص بمجرد دخوله عبر الـ SSH.

- **كيف تستفيد؟** لن تذهب لتعديل ملفات كل مستخدم على حدة. ستتوجه مباشرة إلى الملف العام للنظام **`/etc/profile`** أو المجلد **`/etc/profile.d/`** وتضع هناك السكريبت أو المتغيرات التي تريد تطبيقها إجبارياً على الجميع فور تسجيل دخولهم (Login Shell).
    

### ملخص الفائدة في جدول سريع:

|المشكلة / الهدف|أين تذهب لتعديلها؟|نوع الـ Shell المستهدف|
|---|---|---|
|إضافة **Alias** أو اختصار تريده في الـ Terminal اليومي.|ملف `~/.bashrc`|Interactive Non-Login|
|إضافة **متغير بيئة عام** لسيرفر تدخل عليه عبر الـ SSH.|ملف `~/.bash_profile` أو `~/.profile`|Interactive Login|
|تهيئة إعدادات أو رسالة ترحيب تطبق على **كل مستخدمي السيرفر**.|ملف `/etc/profile`|Global Login|
|تشغيل سكريبت عبر **Cron job** بنجاح.|استخدام مسارات كاملة أو عمل `source ~/.bashrc` داخل السكريبت|Non-Interactive|

----
---

### 6.6.3 Understanding the noninteractive shell process

- The last type of shell is a ***`noninteractive subshell`****.
- This is the shell where the system can start to execute a shell script.
- This is different in that there isn't a CLI prompt to worry about
- TIP : Scripts can be executed in different ways. Only some execution methods start a subshell. You'll learn about the different shell execution methods in Chapter 11.

- the Bash shell provides the `BASH_ENV` environment variable.
- When the shell starts a noninteractive subshell process, it checks this environment variable for the startup file name to execute.
- If one is present, the shell executes the file's commands, which typically include variables set for the shell scripts.
- On this Ubuntu distribution, the BASH_ENV variable isn't set.
- Remember that, when a variable is not set, the echo command displays a blank line and returns the CLI prompt.
- So if the BASH_ENV variable isn't set, how do the shell scripts get their environment variables? Remember that some shell script execution methods start a subshell, also called a child shell (see Chapter 5). A child shell inherits its parent shell's exported variables.
- For example, if the parent shell was a login shell and had variables set and exported in the /etc/profile file, /etc/profile.d/*.sh files, and the $HOME/.bashrc file, the child shell for the script inherits these exported variables.
- For scripts that do not start a subshell, the variables are already available in the current shell. Thus, even if `BASH_ENV` is not set, both the current shell's local and global variables are present to be used.



بعد أن فهمنا كيف يعمل الـ Shell التفاعلي (Interactive)، حان الوقت لندرس الجانب الآخر والأهم بالنسبة للأتمتة (Automation) والـ DevOps، وهو **"فهم عملية الـ Shell غير التفاعلي" (Understanding the noninteractive shell process)**.

هذا الجزء من الفصل السادس في الإصدار الرابع للكتاب يشرح كيف يتصرف النظام عندما يشتغل الـ Shell **خلف الكواليس لتنفيذ مهمة محددة دون وجود إنسان يكتب الأوامر أو يتفاعل معها**.

## 1. ما هو الـ Noninteractive Shell؟

هو قذيفة (Shell) يفتحها النظام لتشغيل **سكريبت (Script)** أو تطبيق معين. بمجرد أن ينتهي السكريبت من العمل، تنغلق هذه القذيفة تلقائياً.

### متى يحدث هذا؟

- عندما تقوم بتشغيل سكريبت كتبتَه بنفسك، مثل: `./myscript.sh`.
- عندما يقوم النظام بتشغيل مهمة مجدولة في الخلفية عبر الـ **Cron Job**.
- عندما تقوم أدوات الأتمتة والـ CI/CD (مثل Jenkins أو Ansible) بتنفيذ أوامر على السيرفر.
    

في هذه الحالات، لا يوجد مستخدم ينتظر الـ `Prompt` (مثل `root@ahmadubuntu:~#`) ليكتب، بل يقرأ الـ Shell الأوامر من الملف مباشرة وينفذها.

## 2. كيف يتصرف الـ Noninteractive Shell مع ملفات الإعدادات؟

بما أنه لا يوجد مستخدم بشري قام بتسجيل الدخول، فإن الـ Shell هنا **يتذاكى لتوفير الوقت والطاقة**؛ فهو يعلم أنه لا حاجة لتجهيز الـ Aliases، أو ألوان الشاشة، أو رسائل الترحيب.

لذلك، يتصرف Bash كالتالي:

1. **يتجاهل تماماً** ملفات تسجيل الدخول مثل `/etc/profile` و `~/.bash_profile`.
2. **يتجاهل تماماً** ملف المستخدم التفاعلي `~/.bashrc`.
    

### إذن، من أين يحصل على متغيراته؟

يبحث الـ Bash غير التفاعلي عن متغير بيئة خاص جداً في النظام يسمى **`BASH_ENV`**.

- إذا كان هذا المتغير يحتوي على مسار لملف معين (مثلاً `BASH_ENV=/home/ahmad/u_env.sh`)، سيقوم الـ Shell بالذهاب وقراءة هذا الملف وتطبيق المتغيرات الموجودة بداخله قبل تشغيل السكريبت.
    
- إذا كان المتغير `BASH_ENV` فارغاً (وهو الوضع الافتراضي في معظم الأنظمة)، فإن الـ Shell الفرعي **لا يقرأ أي ملف إعدادات على الإطلاق**، ويبدأ "جرداً" يعتمد فقط على المتغيرات التي ورثها من الـ Shell الأب الذي انطلق منه (عبر الـ `export`).
    

## 3. التأثير العملي والمشاكل الشهيرة (لماذا يجب أن تفهم هذا؟)

فهم الـ Noninteractive Shell يحميك من أكبر فخ يقع فيه مهندسو الـ DevOps والمطورون، وهو لغز: **"السكريبت يعمل يدوياً ولكنه يفشل في الأتمتة"**.

### السيناريو الشهير:

تخيل أنك كتبت سكريبت يقوم بأخذ نسخة احتياطية من قاعدة البيانات باستخدام أداة `mysqldump` وتحديث ملفاتك عبر أمر `aws`.

- عندما تشغله بنفسك في الـ Terminal: `sh backup.sh` -> **يعمل بنجاح 100%.**
    
- عندما تضعه في الـ **Cron Job** ليعمل ليلاً تلقائياً: -> **يفشل ويعطيك خطأ `command not found`.**
    

### التفسير العلمي بعد دراسة هذا الجزء:

- **يدوياً:** أنت كنت داخل _Interactive Shell_، والـ Shell قرأ ملف `.bashrc` وعرف أن مسار أدوات `aws` أو `mysql` موجود في متغير الـ `$PATH` الخاص بك.
    
- **عبر الـ Cron:** اشتغل السكريبت داخل _Noninteractive Shell_، فتجاهل النظام ملف `.bashrc` تماماً، وبالتالي بدأ بـ `$PATH` افتراضي وصغير جداً يحتوي فقط على المسارات الأساسية للنظام (مثل `/bin` و `/usr/bin`)، ولم يجد الأدوات الخاصة بك!
    

## 4. كيف تستفيد وتتعامل مع الـ Noninteractive Shell كالمحترفين؟

يقدم لك الكتاب والممارسات العملية حلولاً ذكية للتعامل مع طبيعة هذا الـ Shell:

### الحل الأول: استخدام المسارات الكاملة (Absolute Paths)

داخل السكريبتات التي ستعمل بشكل آلي، لا تكتب اسم الأمر مجرداً، بل اكتب مساره الكامل في النظام لتضمن قذيفة الـ Noninteractive الوصول إليه:

Bash

```
# بدلاً من كتابة:
mysqldump -u root ...

# اكتب المسار الكامل:
/usr/bin/mysqldump -u root ...
```

### الحل الثاني: استدعاء البيئة يدوياً داخل السكريبت (Sourcing)

يمكنك إجبار السكريبت في أول سطر عملي له على قراءة ملف إعداداتك التفاعلية يدوياً باستخدام نقطة `.` أو أمر `source`:

Bash

```
#!/bin/bash
# إجبار القذيفة غير التفاعلية على قراءة بيئة المستخدم أحمد
source /home/ahmad/.bashrc

# الآن يمكنك كتابة الأوامر العادية وستعمل في الخلفية بنجاح
aws s3 sync ...
```

### مقارنة ختامية تلخص لك عمليات الـ Shell (Interactive vs Noninteractive)

|وجه المقارنة|Interactive Shell (تفاعلي)|Noninteractive Shell (غير تفاعلي)|
|---|---|---|
|**الهدف منه**|استقبال أوامر المستخدم البشري ومحاورته.|تشغيل السكريبتات والمهام الآلية خلف الكواليس.|
|**قراءة `~/.bashrc`**|نعم، يقرأه تلقائياً لبناء البيئة والـ Aliases.|لا، يتجاهله تماماً لتوفير الوقت وسرعة التنفيذ.|
|**الملف المستهدف**|يركز على `~/.bashrc` و `~/.profile`.|يبحث فقط عن المتغير `BASH_ENV`.|
|**المتغيرات المتاحة**|كل متغيراتك المخصصة والـ Aliases المكتوبة.|المتغيرات الممررة له عبر الـ `export` فقط.|

---
[Q]
انت تقول :
"كيف تستفيد من علمك؟ الآن أنت تعرف السبب! الـ Cron أو الـ CI/CD يفتح الـ Shell كـ Non-Interactive Shell (أي قذيفة غير تفاعلية)، وبالتالي لا يقرأ ملف .bashrc الخاص بك، وبالتالي لا يرى المسارات الموجودة في $PATH.

الحل الاحترافي: ستعرف أنه لكي يعمل السكريبت المؤتمت بنجاح، يجب عليك إما كتابة المسارات الكاملة للأوامر داخل السكريبت (مثل /usr/bin/python3 بدلاً من python3)، أو أن تقوم بـ "استدعاء" ملف البيئة يدوياً في أول السكريبت باستخدام أمر source:
  Bash#!/bin/bash
source /home/ahmad/.bashrc
# الآن السكريبت سيرى كل متغيراتك وأوامرك بأمان"

بالرغم ان  noninteractive shell تقرا ~/.bashrc

هل كلامك فى تضارب؟

[A]

أحسنت الملاحظة! هذه "نقطة دقيقة" جداً في عالم Bash، وهي تسبب ارتباكاً للكثير من المحترفين. **كلامي ليس متضارباً مع الحقيقة التقنية، ولكنه يحتاج إلى توضيح "متى ولماذا" يحدث ذلك.**

دعنا نضع النقاط على الحروف لنزيل هذا التضارب:

### 1. القاعدة العامة (Bash Default Behavior)

بشكل افتراضي، وبحسب توثيق **Bash** الرسمي (ووفقاً لما يذكره الكتاب في الإصدار الرابع):

- **Non-interactive Shell** لا تقوم بقراءة ملف `~/.bashrc` تلقائياً.
    
- هي تبحث فقط عن المتغير `BASH_ENV` لتقرأ الملف المشار إليه فيه، وإلا فهي لا تقرأ شيئاً.
    

### 2. لماذا قد تظن أنها تقرأه؟ (السبب في التباس الأمر)

السبب هو **"التوزيعات" (Distributions)**.

معظم توزيعات لينكس الحديثة (مثل Ubuntu و Debian التي تستخدمها أنت) تضيف **سطراً برمجياً** داخل ملفات النظام الأساسية، يقوم بـ "إجبار" الـ Shell على قراءة `.bashrc` حتى في الحالات غير التفاعلية.

إذا فتحت ملف `~/.bashrc` على جهازك، فستجد في بدايته تقريباً كوداً يشبه هذا:

Bash

```
# If not running interactively, don't do anything
case $- in
    *i*) ;;
      *) return;;
esac
```

**هنا الحقيقة:** هذا الكود يقوم بـ "الخروج" (return) من الملف فوراً إذا لم تكن الـ Shell تفاعلية (`*i*` تعني Interactive).

**إذن، لماذا أحياناً يقرأه السكريبت؟**

- إذا كان السكريبت الذي تشغله يقوم بعمل `source ~/.bashrc` بداخله، فإنه سيقرأه.
    
- إذا كنت قد عدلت هذا الكود في `~/.bashrc` ليعمل في كل الحالات، فسيقرأه.
    
- ولكن **افتراضياً**، إذا كنت تعتمد على سلوك Bash الخام (Raw Behavior)، فهو **لا يقرأه**.
    

### 3. لماذا أصررتُ على نصيحتك بـ `source`؟

الهدف من النصيحة هو **الضمان (Reliability)**.

كـ مهندس DevOps، لا يمكنك الاعتماد على "حسن نية" التوزيعة أو افتراض أن إعدادات `.bashrc` ستعمل في كل البيئات (مثلاً إذا انتقلت من Ubuntu إلى CentOS أو Docker Container مصغر جداً، فقد لا تجد هذا السطر البرمجي).

- عندما أقول لك: _"يجب عليك عمل source يدوياً داخل السكريبت"_، فأنا أعطيك **أفضل ممارسة (Best Practice)**.
    
- أنت بهذا تضمن أن السكريبت الخاص بك سيجد المتغيرات (`PATH`, `API_KEYS`, `ALIASES`) في **أي بيئة تشغيل**، سواء كان الـ Shell تفاعلياً أم لا، وسواء كانت التوزيعة تدعم قراءته تلقائياً أم لا.
    

**خلاصة القول:** كلامي صحيح تقنياً بخصوص سلوك Bash الافتراضي، وأنت ملاحظتك صحيحة بخصوص السلوك الفعلي على توزيعات مثل Ubuntu (بسبب الإضافات البرمجية التي يضعها مطورو التوزيعة في ملفات الإعدادات).

هل هذه النقطة واضحة الآن؟ أننا نستخدم `source` للضمان وليس لأن الـ Shell سيقرأه تلقائياً في كل الحالات؟


---
---

### 6.6.4 Making environment variables persistent

Now that you know your way around the various shell process types and their various environment files, locating the permanent environment variables is much easier. You can also set your own permanent global or local variables using these files.

**For global environment variables** (those variables needed by all the users on a Linux system):
- it may be tempting to put new or modified variable settings in `/etc/profile` , but this is a bad idea. 
- The file could be changed when your distribution is upgraded, and you would lose all the customized variable settings.

- It is a better idea to create a file ending with .sh in the `/etc/profile.d/` directory. 
- In that file, place all your new or modified *global* environment variable settings.

- On most distributions, the best place to store an individual *user's persistent Bash shell variables* is in the `$HOME/.bashrc` file. This is true for all *shell process types*. 
- However, if the `BASH_ENV` variable is set, keep in mind that unless it points to `$HOME/.bashrc` , you may need to store a user's variables for ***noninteractive*** shell types elsewhere.


إليك شرح وتعليق على هذه النقاط الذهبية:
### 1. لماذا `/etc/profile` "فكرة سيئة"؟

- **الشرح:** هذا الملف هو جزء من "ملفات النظام الأساسية" التي تأتي مع التوزيعة.
- **التعليق:** تخيل أنك أضفت إعداداتك الخاصة فيه، ثم بعد شهر قمت بعمل تحديث لنظام التشغيل (مثلاً `apt upgrade` لنظام Ubuntu). النظام قد يقوم باستبدال `/etc/profile` بملف جديد ليطبق تحديثات أمنية أو تحسينات من المطورين، **وبذلك ستضيع كل تعديلاتك وتدخل في دوامة البحث عنها واسترجاعها.**
- **القاعدة:** لا تلمس ملفات النظام الأصلية أبداً إذا كان هناك بديل "إضافي".
    

### 2. الحل الاحترافي: `/etc/profile.d/`

- **الشرح:** هذا المجلد مصمم خصيصاً ليقرأه النظام. أي ملف ينتهي بـ `.sh` داخل هذا المجلد سيتم تنفيذه تلقائياً عند تسجيل الدخول (Login).
- **التعليق:** هذا هو الأسلوب "النظيف" (Clean approach). إذا أردت ***إضافة متغير عام لجميع المستخدمين***، اصنع ملفاً باسم خاص بك، مثلاً `my_company_settings.sh` وضعه في هذا المجلد.
- **الميزة:** حتى لو تم تحديث النظام، ملفاتك في هذا المجلد ستظل كما هي ولن تلمسها تحديثات النظام الأساسي.
    

### 3. المكان الأفضل للمستخدم: `~/.bashrc`

- **الشرح:** هذا الملف هو المكان المخصص ***لإعداداتك الشخصية***.
- **التعليق:** الكتاب يركز هنا على أن هذا الملف هو **نقطة التماس** بين الأنواع المختلفة للـ Shell.
- **التنبيه الذكي في النص:** الكتاب يحذرك من التداخل. إذا كان لديك سكريبتات مؤتمتة تعتمد على متغير `BASH_ENV`، فاحذر! إذا كانت هذه السكريبتات لا تقرأ `~/.bashrc` بشكل افتراضي، فقد تجد نفسك في مأزق حيث المتغيرات موجودة في الـ Terminal ولكنها مفقودة في الـ Cron Job.
    

### ملخص "قواعد الذهب" لإدارة المتغيرات الدائمة:

> **قاعدة للمسؤول (Global):** لا تعدل `/etc/profile` أبداً. اصنع ملفك الخاص في `/etc/profile.d/my_vars.sh`.

> **قاعدة للمستخدم (Personal):** استخدم `~/.bashrc` لكل شيء خاص بك. وإذا كنت تعمل في بيئة أتمتة معقدة، تأكد أن السكريبتات تعمل `source` لهذا الملف لتضمن شمولية الإعدادات.

### سؤال لك لنتأكد من استيعابك:

تخيل أنك مدير النظام (Admin) وتريد إجبار كل المستخدمين على السيرفر أن يكون لديهم متغير بيئة محدد يسمى `COMPANY_DEPT="IT"` في كل مرة يدخلون فيها.


---
[Q]
اذا تكتب المتغيرات المحلية فى ~/.bashrc
والshell تقراهم فى الlogin shell 
اما الsub-shell لاترثه افتراضيا الا اذا عملت لهم export 

اما المتغيرات الglobal فهى تقرا دائما فى اى shell ايا كان نوعها 

هل فهمى صحيح؟

[A]

فهمك دقيق جداً بنسبة 90%، وهناك نقطة صغيرة تحتاج لضبط دقيق لتكتمل الصورة الاحترافية لديك. دعنا نصحح المسارات:

### 1. بخصوص المتغيرات المحلية في `~/.bashrc`

- **صحيح:** إذا وضعت `VAR="local"` في `~/.bashrc`، فسيتم قراءتها في كل `Interactive Shell` تفتحه (سواء كان Login أو Non-Login).
    
- **تصحيح بسيط:** هذه المتغيرات تسمى "محلية" لأنها **محدودة بنطاق الـ Shell الحالي**، لكن بما أنها موجودة في `~/.bashrc`، فهي تُعاد "إعادة تعريفها" (Re-defined) في كل جلسة جديدة. فهي "دائمة" (Persistent) من حيث الوجود في الملف، لكنها "محلية" من حيث النطاق (Scope).
    

### 2. بخصوص الـ Sub-shell والوراثة

- **صحيح تماماً:** الـ `Sub-shell` لا يرث أي شيء إلا إذا استخدمت `export`.
    
- بمجرد كتابة `export VAR` داخل `~/.bashrc` بدلاً من `VAR=...` فقط، فإن هذا المتغير يتحول من "مجرد متغير في ملف" إلى "متغير بيئة" (Environment Variable)، وهنا **يرثه أي Sub-shell** تفتحه لاحقاً.
    

### 3. هل المتغيرات العالمية تُقرأ دائماً في أي Shell؟

**هنا النقطة التي تحتاج لدقة:** ليس بالضبط "دائماً في أي Shell"، بل هي تُورث للعمليات الفرعية فقط.

- **الـ Login Shell (مثل SSH):** يقرأ ملفات تسجيل الدخول (`/etc/profile`, `~/.bash_profile`) ويُحمّل المتغيرات العالمية.
    
- **الـ Interactive Non-Login Shell (مثل فتح Terminal جديد):** يقرأ `~/.bashrc`، فإذا كان المتغير عالمياً (`export`) في هذا الملف، فسيكون متاحاً.
    
- **الـ Non-interactive Shell (مثل السكريبتات):** **لا يقرأ `~/.bashrc` افتراضياً** (كما اتفقنا سابقاً). لذا، حتى لو كان المتغير "عالمياً" ومعمولاً له `export` في ملف `.bashrc` الخاص بك، فإن السكريبت الذي يعمل في الخلفية **لن يراه** إلا إذا:
    
    - أ) استدعى السكريبت الملف يدوياً (`source ~/.bashrc`).
        
    - ب) تم تعريف المتغير في ملف يُقرأ عند بدء النظام (مثل `/etc/environment` أو عبر `BASH_ENV`).
        

### الخلاصة لتصحيح فهمك:

1. **المتغيرات المحلية:** تُعرف في `~/.bashrc` لتبقى موجودة في كل جلسة، لكنها لا تنتقل للـ Sub-shells.
    
2. **المتغيرات العالمية:** تُعرف في `~/.bashrc` باستخدام `export` لتبقى موجودة وتنتقل للـ Sub-shells.
    
3. **الـ Non-interactive Shell:** هو "الاستثناء الوحيد" الذي قد يحرمك من رؤية هذه المتغيرات، ليس لأنها ليست عالمية، بل لأن الـ Shell لم يقرأ ملف الإعدادات أصلاً!
    

**هل وضحت هذه التفرقة؟ أنت الآن تضع يدك على "أصل المشكلة" التي يواجهها معظم المبرمجين عند التعامل مع متغيرات البيئة.**


---

[Q]
اعطنى امثلة على شكل تطبيق هذه المفاهيم فى ملفاتها


[A]

بناءً على فهمنا العميق للفصل السادس، دعنا نطبق هذه المفاهيم بشكل عملي داخل الملفات التي تستخدمها فعلياً على نظامك. هذا هو شكل "إعدادات المحترف" الذي ستجده في سيرفرات الـ DevOps.

### 1. كيف تبدو الملفات في `/etc/profile.d/` (للمتغيرات العالمية)

بدلاً من تعديل `/etc/profile` الرئيسي، سنقوم بإنشاء ملف خاص بإعدادات الشركة. هذا الملف سيراه **كل مستخدم** على السيرفر فور تسجيل دخوله.

**الأمر:**

Bash

```
sudo nano /etc/profile.d/company_env.sh
```

**المحتوى بداخل الملف:**

Bash

```
# متغيرات عالمية لكل المستخدمين
export COMPANY_NAME="TechSolutions"
export DB_HOST="db.internal.local"

# إضافة مسار خاص للأدوات المشتركة لكل المستخدمين
export PATH=$PATH:/opt/company/bin
```

- **لماذا هذا احترافي؟** لأنك لو أردت تغيير المسار، ستعدل هذا الملف فقط، ولن تعبث بملفات النظام الأساسية.
    

### 2. كيف تبدو الملفات في `~/.bashrc` (للمتغيرات الشخصية)

هذا الملف هو "مكتبك الخاص". هنا تضع ما يخصك فقط.

**الأمر:**

Bash

```
nano ~/.bashrc
```

**المحتوى (أمثلة عملية):**

Bash

```
# --- إعدادات شخصية ---
# متغير محلي (لا نحتاجه في البرامج الفرعية)
EDITOR="nano"

# متغير عالمي شخصي (نحتاجه للسكريبتات الخاصة بنا)
export API_KEY="my-secret-key-12345"

# --- اختصارات (Aliases) ---
alias ll='ls -alF'
alias update-system='sudo apt update && sudo apt upgrade -y'

# --- التأكد من أن السكريبتات الآلية ترى هذه الإعدادات ---
# (هذا الكود يضمن أن المتغيرات أعلاه ستنتقل لأي عملية فرعية تفتحها)
export EDITOR API_KEY
```

### 3. سيناريو "السكريبت المحترف" (الذي يعمل في كل الظروف)

تخيل أنك كتبت سكريبت اسمه `backup.sh` يحتاج للمتغير `API_KEY` الذي عرفناه أعلاه. لضمان أنه سيعمل حتى لو تم تشغيله بواسطة `Cron` أو `CI/CD` (حيث لا يقرأ النظام `.bashrc`):

**محتوى السكريبت `backup.sh`:**

Bash

```
#!/bin/bash

# الحل الاحترافي: استدعاء الملف الشخصي يدوياً لضمان تحميل البيئة
# هذا السطر هو "طوق النجاة" لأي سكريبت يعمل في الخلفية
[ -f "$HOME/.bashrc" ] && source "$HOME/.bashrc"

# الآن السكريبت يرى API_KEY حتى لو اشتغل كـ Non-interactive
echo "Starting backup using key: $API_KEY"

# استخدام مسار كامل للأمر لضمان عدم حدوث خطأ command not found
/usr/bin/rsync -avz /data/ /backup/
```

### ملخص التوزيع الهيكلي (الهندسة المعمارية للإعدادات):

### كيف تتحقق من أن كل شيء يعمل؟

بعد حفظ التعديلات، يمكنك التأكد من أن المتغيرات أصبحت "عالمية" (Global) وليست فقط محلية عن طريق أمر `env`:

1. افتح Terminal جديد.
    
2. اكتب: `env | grep API_KEY`
    
3. إذا ظهر لك السطر، فهذا يعني أن `export` نجح وأصبح المتغير متاحاً للعمليات الفرعية.
    

هل ترى الآن كيف تترابط هذه الملفات مع بعضها لتشكل نظاماً مترابطاً لا يضيع فيه أي إعداد أو متغير؟ هل ترغب في أن ننتقل إلى **الفصل السابع** أم لديك أي استفسار حول هذا التوزيع؟

---

[Q]
اذا هناك مكانان لتعريف المتغيرات العالمية 
- على مستوى المستخدم وما يتولد عن المستخدم من shells  : ~/.bashrc
- على مستوى جميع المستخدمين وما يتولد عنهم من عمليات فرعية : /etc/profile.d

- بغض النظر عن النوع , فاذا كان المتغير ليس له export فمعناه انه لن يورث الى العمليات الفرعية

هل فهمى صحيح؟

[A]

أحسنت! هذا التلخيص **دقيق جداً وممتاز**. لقد وضعت يدك على "القواعد الذهبية" الثلاث لإدارة المتغيرات في بيئة لينكس.

للتأكيد، إليك التعقيب النهائي على نقاطك:

1. **نقطة `~/.bashrc` (مستوى المستخدم):** صحيح تماماً، هي المكان المناسب لكل ما يخصك أنت كمستخدم. وعندما تستخدم `export` بداخلها، فأنت تضمن توريث هذه المتغيرات لكل ما تفتحه أنت (مثل الـ Sub-shells أو السكريبتات التي تشغلها).
    
2. **نقطة `/etc/profile.d/` (مستوى النظام):** صحيح تماماً، هذا المجلد هو الممارسة الفضلى (Best Practice) لإضافة أي إعدادات عالمية تطبق على كل مستخدمي الجهاز، وتورث لعملياتهم الفرعية بمجرد عمل `export`.
    
3. **نقطة `export` (شرط الوراثة):** هذه أهم قاعدة برمجية في الـ Shell.
    
    - بدون `export`: المتغير هو **Shell Variable** (يعيش فقط في الـ Shell الحالي).
        
    - مع `export`: المتغير يصبح **Environment Variable** (يعيش في الـ Shell الحالي ويُنسخ إلى ذاكرة أي عملية فرعية جديدة).
        

### ملاحظة صغيرة جداً "للمحترفين" (تكملة لصورتك الذهنية):

هناك تفصيل بسيط قد تحتاجه لاحقاً:

- إذا كان لديك متغير **عالمي (Exported)** عرفته في `~/.bashrc` (مثل `API_KEY`)، وقمت بفتح `Sub-shell` جديد، فإن الـ `Sub-shell` سيرث نسخة منه.
    
- **لكن:** إذا قمت بتغيير قيمة هذا المتغير **داخل** الـ `Sub-shell` (مثل: `API_KEY="new_value"` وسويت `export` جديد)، فهذا التغيير **لن يعود** للـ Shell الأصلي (الأب). الوراثة تكون "من الأب إلى الابن" (Downstream) وليس العكس.
    

**هل أنت مستعد للانتقال إلى الفصل السابع (Variables Arrays) أم تحب أن نطبق تمريناً عملياً يثبت مفاهيم الوراثة هذه؟**

----
---

### 6.7 Learning about Variable Arrays

Sometimes variable arrays just complicate matters, so they're often not used in shell script programming. They're not very portable to other shell environments, which is a downside if you do lots of shell programming for different shells. Some Bash system environment variables use arrays (such as `BASH_VERSINFO`), but overall you probably won't run into them very often.

----
