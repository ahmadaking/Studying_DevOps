# IN THIS CHAPTER

- Understanding Linux security 
- Decoding the permissions 
- Working with Linux groups


نحن الآن في **الفصل السابع: فهم صلاحيات ملفات لينكس (Understanding Linux File Permissions)**. هذا الفصل هو "العمود الفقري" لأمن نظام لينكس. إذا لم تفهم هذا الفصل، فلن تستطيع إدارة سيرفر بشكل آمن، ولن تعرف لماذا يرفض النظام تنفيذ أوامرك.

في هذا الفصل، سنقوم بتفكيك شفرة الأذونات التي تراها عند كتابة `ls -l`.

### 1. كيف يرى لينكس الملف (نظام الـ UGO)

لينكس يصنف أي مستخدم يحاول الوصول لملف إلى ثلاثة أصناف (أصناف الـ **UGO**):

1. **U - User (المالك):** الشخص الذي أنشأ الملف.
    
2. **G - Group (المجموعة):** مجموعة من المستخدمين يجمعهم صلاحية واحدة (مثلاً مجموعة المطورين).
    
3. **O - Others (الآخرون):** أي شخص آخر على النظام ليس هو المالك وليس من المجموعة.
    

### 2. رموز الصلاحيات (التي تراها عند كتابة `ls -l`)

عندما تكتب `ls -l` وتظهر لك سلسلة مثل `-rwxr-xr--`، إليك كيف تقرأها:

- **r (Read):** الصلاحية **للقراءة**.
    
- **w (Write):** الصلاحية **للكتابة** (التعديل أو الحذف).
    
- **x (Execute):** الصلاحية **للتنفيذ** (إذا كان ملفاً تشغيلياً أو مجلداً).
    

**التقسيم:**

- المالك (User) يملك أول 3 رموز (مثل `rwx`).
    
- المجموعة (Group) تملك الرموز الثلاثة التالية (مثل `r-x`).
    
- الآخرون (Others) يملكون الرموز الثلاثة الأخيرة (مثل `r--`).
    

### 3. الصلاحيات الرقمية (لغة الآلة)

كمحترف، لن تستخدم الرموز (`rwx`) دائماً، بل ستستخدم الأرقام في أمر `chmod`. كل حرف له قيمة رقمية:

- **r = 4**
    
- **w = 2**
    
- **x = 1**
    
- **لا صلاحية = 0**
    

**مثال:** إذا أردت إعطاء المالك صلاحية `rwx` (أي 4+2+1 = **7**)، والمجموعة `r-x` (أي 4+0+1 = **5**)، والآخرين `r--` (أي 4+0+0 = **4**)، ستكتب: `chmod 754 filename`

### 4. لماذا يرفض النظام تنفيذ سكريبت؟ (أشهر مشكلة للمبتدئين)

هل حدث معك أن كتبت سكريبت، وحاولت تشغيله بـ `./script.sh` فقال لك `Permission denied`؟

- **السبب:** الملف عادة لا يأتي بصلاحية "التنفيذ" (`x`) افتراضياً لأسباب أمنية.
    
- **الحل:** يجب أن تمنحه أنت صلاحية التنفيذ:
    
    Bash
    
    ```
    chmod +x script.sh
    ```
    

### 5. مفهوم الـ `umask` (المعلم الخفي)

عندما تنشئ ملفاً جديداً، كيف يعرف النظام ما هي الصلاحيات الافتراضية؟ هنا يأتي دور الـ **`umask`**، وهو "قناع" يطرح صلاحيات معينة من الصلاحيات القصوى (666 للملفات و777 للمجلدات).

- سنشرح لاحقاً كيف تتحكم في هذا القناع لتفرض سياسة أمنية على كل الملفات التي ينشئها المستخدمون في نظامك.

## 7.1 Exploring Linux Security

The core of the Linux security system is the *user account*. Each individual who accesses a Linux system should have a unique user account assigned. What permissions users have to objects on the system depends on the user account they log in with.

- User permissions are tracked using a *user ID* (often called a `UID`), which is assigned to an account when it's created. 
 - The `UID` is a numerical value, unique for each user. 
 - However, you don't log into a Linux system using your `UID`. 
- Instead, you use a login name. 
- The login name is an alphanumeric text string of eight characters or fewer that the user uses to log into the system (along with an associated password).

- The Linux system uses ***special files and utilities to track and manage user accounts*** on the system. 
- Before we can discuss **file permissions**, we need to examine how Linux handles user accounts. 
- This section describes the **files and utilities required for user accounts** so that you can understand how to use them when working with file permissions.

### 7.1.1 The `/etc/passwd` file

- The Linux system uses **a special file to match the login name** to a corresponding `UID` value.
- This file is the `/etc/passwd` file. 
- The` /etc/passwd` file contains several pieces of information about the user.

```
$ cat /etc/passwd
    root:x:0:0:root:/root:/bin/bash
    bin:x:1:1:bin:/bin:/sbin/nologin
    daemon:x:2:2:daemon:/sbin:/sbin/nologin
    adm:x:3:4:adm:/var/adm:/sbin/nologin
    lp:x:4:7:lp:/var/spool/lpd:/sbin/nologin
    sync:x:5:0:sync:/sbin:/bin/sync
    shutdown:x:6:0:shutdown:/sbin:/sbin/shutdown
    halt:x:7:0:halt:/sbin:/sbin/halt

    ...
    rich:x:500:500:Rich Blum:/home/rich:/bin/bash
    mama:x:501:501:Mama:/home/mama:/bin/bash
    katie:x:502:502:katie:/home/katie:/bin/bash
    jessica:x:503:503:Jessica:/home/jessica:/bin/bash
    mysql:x:27:27:MySQL Server:/var/lib/mysql:/bin/bash
    $
```

- The `root` user account is the administrator for the Linux system and is always assigned `UID 0`.
- As you can see, the Linux system creates lots of user accounts for various functions that aren't actual users. These are called ***`system accounts`***.
- A system account is a special account that services running on the system use to gain access to resources on the system.
- All services that run in background mode need to be logged into the Linux system under a system user account.

- Linux reserves UIDs below 500 for system accounts. Some services even require specific UIDs to work properly. 
- When you create accounts for normal users, most Linux systems assign the first available UID starting at 500 (although this is not necessarily true for all Linux distributions, such as Ubuntu, which starts at 1000).


- The fields of the `/etc/passwd` file contain the following information:
	1. The login username  
	2. The password for the user  
	3.  The numerical `UID` of the user account  
	4. The numerical group `ID (GID)` of the user's primary group  
	5. A text description of the user account (called the comment field) 
	6. The location of the `$HOME` directory for the user  
	7. The default shell for the user


- Now, most Linux systems hold user passwords in a separate file (called the shadow file, located at `/etc/shadow`). Only special programs (such as the login program) are allowed access to this file.

---
### 7.1.2 The `/etc/shadow` file

- The `/etc/shadow` file provides more control over how the Linux system manages passwords. 
- Only the `root` user has access to the `/etc/shadow` file, making it more secure than the `/etc/passwd` file.

- The `/etc/shadow` file contains **one record for each user account** on the system. A record looks like this:

    rich:$1$.FfcK0ns$f1UgiyHQ25wrB/hykCn020:11627:0:99999:7:::

- Each `/etc/shadow` file record includes **nine** fields:
	1. The login name corresponding to the login name in the `/etc/passwd` file
	2. The encrypted password
	3. The day the password was last changed, depicted as the number of days since January 1, 1970
	4. The minimum number of days **before** the password ***can*** be changed 
	5. The number of days before the password ***must*** be changed
	6. The number of days before password expiration that the user is warned to change the password
	7. The number of days **after a password expires** before the account will be **disabled**
	8. The date (stored as the number of days since January 1, 1970) since the user account was disabled
	9. A field reserved for future use

- Using the shadow password system, the Linux system has much finer control over user passwords. 
- It can **control how often a user must change** their password and **when to disable the account** if the password hasn't been changed.

---

### 7.1.3 Adding a new user

- The primary tool used to add new users to your Linux system is **`useradd`**. 
- This command provides an easy way to create a new user account and set up the user's **`$HOME`** directory structure all at once. 
- The **`useradd`** command uses a combination of system default values and command-line parameters to define a user account. 
- To see the system default values used on your Linux distribution, enter the **`useradd`** command with the **`-D`** parameter:

	```
	# useradd -D
    GROUP=100
    HOME=/home
    INACTIVE=-1
    EXPIRE=
    SHELL=/bin/bash
    SKEL=/etc/skel
    CREATE_MAIL_SPOOL=yes
    #
	```

> NOTE :
> The default values for the **`useradd`** command are set using the **`/etc/default/useradd`** file. Also, further security settings are defined in the **`/etc/login.defs`** file. You can tweak these files to change the default security behavior on your Linux system.


- **`INACTIVE=-1`** : The account will not be disabled when the password expires.
- **`EXPIRE=`** : The new account will not be set to expire at a set date.
- **`SKEL=/etc/skel`**: The system will copy the contents of the `/etc/skel` directory to the user's `$HOME` directory.
- **`CREATE_MAIL_SPOOL=yes`**: The system will create a file in the mail directory for the user account to receive mail.

- This ( **`SKEL=/etc/skel`** ) allows you to place default files for the system in every new user's $HOME directory automatically. In the Ubuntu Linux system, the `/etc/skel` directory has the following files:
```
$ ls -al /etc/skel
   total 32
   drwxr-xr-x   2 root root  4096 2010-04-29 08:26 .
   drwxr-xr-x 135 root root 12288 2010-09-23 18:49 ..
   -rw-r--r--   1 root root   220 2010-04-18 21:51 .bash_logout
   -rw-r--r--   1 root root  3103 2010-04-18 21:51 .bashrc
   -rw-r--r--   1 root root   179 2010-03-26 08:31
   examples.desktop
   -rw-r--r--   1 root root   675 2010-04-18 21:51 .profile
   $
```

- These are the standard startup files for the Bash shell environment. 
- The system automatically copies these default files into every user's `$HOME` directory you create.
- For many Linux distributions the useradd command ***doesn't create*** a `$HOME` directory by default, but the **`–m`** command-line option tells it to create the `$HOME` directory. 
- You can change that behavior within the **`/etc/login.defs`** file.

####  TABLE 7-1 The `useradd` Command-Line Parameters

| Parameter               | Description                                                                                        |
| ----------------------- | -------------------------------------------------------------------------------------------------- |
| -c comment              | Add text to the new user's comment field.                                                          |
| -g<br><br>initial_group | Specify the group name or GID of the user's login group.                                           |
| -G group . . .          | Specify one or more supplementary groups the user belongs to.                                      |
| -d home_dir             | Specify a different name for the home directory other than the login name.                         |
| -k                      | Copy the `/etc/skel` directory contents into the user's `$HOME` directory (must use `-m` as well). |
| -m                      | Create the user's $HOME directory.                                                                 |
| -M                      | Don't create a user's $HOME directory (used if the default setting is to create one).              |
| -n                      | Create a new group using the same name as the user's login name.                                   |
| -r                      | Create a system account.                                                                           |
| -p passwd               | Specify a default password for the user account.                                                   |
| -s shell                | Specify the default login shell.                                                                   |
| -u uid                  | Specify a unique UID for the account.                                                              |
As you can see, you can override all the system default values when creating a new user account just by using command-line parameters.



---

### 7.1.4 Removing a user
- By default, the **`userdel`** command removes only the user information from the **`/etc/passwd`** and **`/etc/shadow`** files. It doesn't remove any files the account owns on the system.
- If you use the **`-r`** parameter, **`userdel`** will remove the user's **`$HOME`** directory, along with the user's mail directory. However, there may still be other files owned by the deleted user account on the system. This can be a problem in some environments.

> CAUTION
> Be careful when using the -r parameter in an environment with lots of users. You never know if a user had important files stored in their `$HOME` directory that are used by someone else or another program. Always check before removing a user's $HOME directory!

---

### 7.1.5 Modifying a user

Linux provides a few utilities for modifying the information for existing user accounts. Table 7-3 shows these utilities.

#### TABLE 7-3 User Account Modification Utilities
| Command  | Description                                                                     |
| -------- | ------------------------------------------------------------------------------- |
| usermod  | Edits user account fields, and specifies primary and secondary group membership |
| passwd   | Changes the password for an existing user                                       |
| chpasswd | Reads a file of login name and password pairs, and updates the passwords        |
| chage    | Changes the password's expiration date                                          |
| chfn     | Changes the user account's comment information                                  |
| chsh     | Changes the user account's default shell                                        |
Each utility provides a specific function for changing information about user accounts. The following sections describe each of these utilities.

### 7.1.5.1  ***usermod***
- The `usermod` command is **the most robust of the user account modification utilities**. 
- It provides options for changing most of the fields in the `/etc/passwd` file. 
- To do that, you just need to use the command-line parameter that corresponds to the value you want to change. 
- The parameters are mostly the same as the `useradd` parameters (such as `-c` to change the comment field, `-e` to change the expiration date, and `-g` to change the default login group). 
- However, a few additional parameters might come in handy:
	- **`-l`** to change the login name of the user account -L to lock the account so the user can't log in  
	- **`-p`** to change the password for the account  
	- **`-U`** to unlock the account so that the user can log in

The **`-L `** parameter is especially handy. Use it **to lock an accoun**t so that a user can't log-in without having to remove the account and the user's data.

### 7.1.5.2 ***`passwd`*** and ***`chpasswd`***

- **`passwd`** : A quick way to change just the password for a user (The **`-e`** option is a handy way to force a user to change the password on the next login.)
- **`chpasswd`** : reads a list of login name and password pairs (colon-separated) from the standard input, automatically encrypts the password, and sets it for the user account.
```
 # chpasswd < users.txt
 #
```


---
---

## 7.2 Using Linux Groups

**User accounts** are great for controlling security for individual users, but they aren't so good at allowing groups of users to share resources. To accomplish this, the Linux system uses another security concept, called **groups**.

Group permissions allow multiple users to share a common set of permissions for an object on the system, such as a file, directory, or device (more on that later in the “Decoding File Permissions” section).

Linux distributions differ somewhat on how they handle default group memberships. Some Linux distributions create just one group that contains all the user accounts as members. You need to be careful if your Linux distribution does this, because your files may be readable by all other users on the system. Other distributions create a separate user account for each user to provide a little more security.

Each group has a unique `GID`, which, like `UIDs`, is a unique numerical value on the system. Along with the GID, each group has a unique group name. There are a few group utilities you can use to create and manage your own groups on the Linux system. This section discusses how group information is stored and how to use the group utilities to create new groups and modify existing groups.

### 7.2.1 The ***`/etc/group`*** file


---

### 7.2.2 Creating new groups


---

### 7.2.3 Modifying groups



---
---

## 7.3 Decoding File Permissions

### 7.3.1 Using file permission symbols

```
$ ls -l
total 68
-rwxrwxr-x 1 rich rich 4882 2010-09-18 13:58 myprog
-rw-rw-r-- 1 rich rich  237 2010-09-18 13:58 myprog.c
drwxrwxr-x 2 rich rich 4096 2010-09-03 15:12 test1
drwxrwxr-x 2 rich rich 4096 2010-09-03 15:12 test2
```


- The first field in the output listing is a code that describes the permissions for the **files** and **directories**. 
- The first character in the field defines the type of the object:
	- **`-`** for files
	- **`d`** for directories
	- **`l`** for links
	- **`c`** for character devices
	- **`b`** for block devices
	- **`p`** for named pipes
	- **`s`** for network sockets


- After that, there are three sets of three characters. 
- Each set of three characters defines an access permission triplet:
	- **`r`** for read permission for the object
	- **`w`** for write permission for the object
	- **`x`** for execute permission for the object


- If a permission is denied, a dash appears in the location. The three sets relate to the three levels of security for the object:
	- The owner of the object  
	- The group that owns the object 
	- Everyone else on the system

---

### 7.3.2 Default file permissions

You may be wondering about where these file permissions come from. The answer is ***umask***. The **`umask`** command **sets the default permissions** for any file or directory you create:

```
$ touch newfile
    $ ls -al newfile
    -rw-r--r--    1 rich     rich            0 Sep 20 19:16

newfile 
$
```

The **`touch`** command created the file using the default permissions assigned to my user account. The **`umask`** command shows and sets the default permissions:

```
$ umask 0022  
$
```

Unfortunately, the umask command setting isn't overtly clear, and trying to understand exactly how it works makes things even muddier.

The umask value is subtracted from the full permission set for an object.


---
---

## 7.4 Changing Security Settings

This section shows you how to change the existing permissions, the default owner, and the default group settings for a file or directory.

### 7.4.1 Changing permissions

- The **`chmod`** command allows you to change the security settings for files and directories.
- The format of the chmod command is:
	```
	chmod options mode file
	```
- The `mode` parameter allows you to set the security settings using either octal or symbolic mode.
- The octal mode settings are pretty straightforward; just use the standard three-digit octal code you want the file to have:
```
$ chmod 760 newfile
    $ ls -l newfile
    -rwxrw----    1 rich     rich      newfile      0 Sep 20 19:16
```

- The octal file permissions are automatically applied to the file indicated. 

- The symbolic mode permissions are not so easy to implement.

```
[ugoa...][[+-=][rwxXstugo...]
```

`u` : for the user  
`g` : for the group  
`o` : for others (everyone else) a for all of the above

`X` :  to assign execute permissions only if the object is a directory or if it already had execute permissions

`s` : to set the SUID or SGID on execution  
`t` : to set the sticky bit  
`u` : to set the permissions to the owner's permissions g to set the permissions to the group's permissions o to set the permissions to the others’ permissions

----

[Q]

هل هناك فرق بين الX و ال x ؟

[A]
نعم، هناك فرق جوهري وكبير بين `x` و `X` في عالم أذونات لينكس، وهذا الفرق هو "لمسة ذكاء" يضيفها النظام لتسهيل حياتك كمسؤول أنظمة وتجنب الأخطاء الأمنية.

### 1. الرمز `x` (Small x):
- **الوظيفة:** تعني **التنفيذ (Execute)** بشكل صريح ومباشر.
- **السلوك:** إذا أضفت `x` لأي ملف، فإنه يصبح قابلاً للتنفيذ فوراً، سواء كان هذا الملف هو سكريبت، أو برنامج، أو حتى مجرد ملف نصي. **أنت هنا تأمر النظام بأن يعامل هذا الملف كبرنامج يمكن تشغيله.**
    

### 2. الرمز `X` (Capital X):
- **الوظيفة:** تعني **التنفيذ الشرطي (Conditional Execute)**.
- **السلوك:** هذا الرمز يُستخدم غالباً مع التعديل الجماعي للملفات والمجلدات (`chmod -R`).
- **القاعدة الذكية:**
    - **إذا كان الملف عبارة عن "مجلد" (Directory):** سيقوم النظام بإضافة صلاحية التنفيذ له (لأن المجلدات تحتاج `x` لكي "تدخل" إليها أو تتصفح محتوياتها).
    - **إذا كان الملف "عادياً" (File):** لن يضيف له صلاحية التنفيذ `x` **إلا إذا كان الملف يمتلك بالفعل صلاحية تنفيذ لأي شخص آخر** (أي إذا كان المالك أو المجموعة أو الآخرون يملكون صلاحية `x` عليه أصلاً).
    
    - **ببساطة:** إذا أردت جعل كل المجلدات قابلة للتصفح، ولكن لا تريد جعل كل ملفات النصوص والصور قابلة للتنفيذ بالخطأ، استخدم `X`.
        

### مثال عملي يوضح الفرق:

تخيل أن لديك مجلداً يحتوي على مجلدات فرعية وملفات نصية:

**لو نفذت هذا الأمر:**

Bash

```
chmod -R +x *
```

- **النتيجة:** سيصبح **كل شيء** قابلاً للتنفيذ (حتى ملفات النصوص والـ `README`)، وهذا قد يكون خطراً أمنياً لأنك جعلت ملفات البيانات غير التنفيذية قابلة للتشغيل كبرامج.
    

**بينما لو نفذت هذا الأمر:**

Bash

```
chmod -R +X *
```

- **النتيجة:**
    
    - المجلدات الفرعية سيتم إضافة `x` لها (لكي تتمكن من دخولها وتصفحها).
        
    - الملفات النصية العادية **لن يتم إضافة `x` لها**، لأنها ليست ملفات تنفيذية في الأساس.
        

### متى تستخدم `X`؟

تستخدمها بكثرة عندما تقوم بنسخ محتويات مجلد كبير (مثلاً مشروع برمجيات) إلى مكان جديد وتريد ضبط الصلاحيات بضربة واحدة:

> "يا نظام، اجعل كل المجلدات قابلة للتصفح (`+X`)، ولا تعبث بصلاحيات الملفات العادية إلا إذا كانت أصلًا ملفات تنفيذية".

**الخلاصة:** الرمز `X` هو "حارس أمن" يمنعك من تحويل ملفات البيانات إلى برامج تنفيذية بالخطأ، مما يجعل نظامك أكثر أماناً وتنظيماً.

----


---

### 7.4.2 Changing ownership



---
---


## 7.5 Sharing Files

---
---
## 7.6 Access Control Lists


---
---
