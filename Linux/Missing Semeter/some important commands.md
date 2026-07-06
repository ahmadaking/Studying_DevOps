[1] https://missing.csail.mit.edu/2026/course-shell/

›››note 6›››

There are also some very useful tools with a slightly more complicated interface. First among those is `sed`, which is a programmatic file editor. It has its own programming language for making automated edits to files, but the most common use of it is:

```
missing:~$ sed -i 's/pattern/replacement/g' file
```

This replaces all instances of `pattern` with `replacement` in `file`. The `-i` indicates that we want the substitutions to happen inline (as opposed to leaving `file` unmodified and printing the substituted contents). The `s/` is the way to express in the sed programming language that we want to do a substitution. The `/` separates the pattern from the replacement. And the trailing `/g` indicates that we want to replace _all_ occurrences on each line rather than just the first. As with `grep`, `pattern` here is a regular expression, which gives you significant expressive power. Regular expression substitutions also allow `replacement` to refer back to parts of the matched pattern; we’ll see an example of that in a second.


Next, we have `find`, which lets you find files (recursively) that match certain conditions. For example:

```
missing:~$ find ~/Downloads -type f -name "*.zip" -mtime +30
```

Finds ZIP files in the download directory that are older than 30 days.

```
missing:~$ find ~ -type f -size +100M -exec ls -lh {} \;
```

Finds files larger than 100M in your home directory and lists them. Note that `-exec` takes a _command_ terminated with a stand-alone `;` (which we need to escape much like a space) where `{}` is replaced with each matching file path by `find`.

```
missing:~$ find . -name "*.py" -exec grep -l "TODO" {} \;
```

Finds any `.py` files with TODO items in them.

The syntax of `find` can be a little daunting, but hopefully this gives you a sense of how useful it can be!

---

›››note 7›››

Next on the docket is `awk`, which, like `sed`, has its own programming language. Where `sed` is built for editing files, `awk` is built for parsing them. By far the most common use of `awk` is for data files with a regular syntax (like CSV files) where you want to extract only certain parts of every record (i.e., line):

```
missing:~$ awk '{print $2}' file
```

Prints the second whitespace-separated column of every line of `file`. If you add `-F,`, it’ll print the second comma-separated column of every line. `awk` can do much more — filtering rows, computing aggregates, and more — see the exercises for a taste.

Putting these tools together, we can do fancy things like:

```
missing:~$ ssh myserver 'journalctl -u sshd -b-1 | grep "Disconnected from"' \
  | sed -E 's/.*Disconnected from .* user (.*) [^ ]+ port.*/\1/' \
  | sort | uniq -c \
  | sort -nk1,1 | tail -n10 \
  | awk '{print $2}' | paste -sd,
postgres,mysql,oracle,dell,ubuntu,inspur,test,admin,user,root
```

This grabs SSH logs from a remote server (we’ll talk more about `ssh` in the next lecture), searches for disconnect messages, extracts the username from each such message, and prints the top 10 usernames comma-separated. All in one command! We’ll leave dissecting each step as an exercise.

----

[Q] 

اشرحلى الawk وطريقة عمله وامكانياته وكل شئ عنه

[A]
أداة **AWK** ليست مجرد أمر بسيط في Terminal، بل هي لغة برمجة كاملة مصممة خصيصاً لمعالجة النصوص وتحليل البيانات. إذا كنت تتعامل مع ملفات نصية مرتبة في أعمدة (مثل ملفات CSV أو سجلات الخادم Log Files)، فإن `awk` هو صديقك الصدوق.

إليك شرح شامل ومبسط لكل ما تود معرفته عن هذه الأداة القوية:

---

### 1. ما هو AWK؟

الاسم مشتق من الحروف الأولى لمبرمجيها (Aho, Weinberger, Kernighan). فلسفتها تعتمد على مبدأ: **"اقرأ السطر، قسّمه إلى أعمدة، وطبق عليه شروطاً معينة"**.

### 2. كيف يعمل AWK؟ (دورة الحياة)

عند تنفيذ أمر `awk` على ملف ما، فإنه يتبع هذه الخطوات بدقة:

1. **القراءة:** يقرأ الملف سطراً بسطر (يسمى السطر في awk بـ **Record**).
    
2. **التقسيم:** يقسم السطر إلى أعمدة (تسمى **Fields**) بناءً على "فاصل" (عادة ما يكون المسافة أو Tab).
    
3. **التنفيذ:** يبحث عن نمط (Pattern) محدد، وإذا وجده ينفذ أمراً (Action).
    
4. **التكرار:** ينتقل للسطر التالي حتى نهاية الملف.
    

---

### 3. الهيكل الأساسي للأمر

يكتب أمر `awk` دائماً بهذا الشكل:

Bash

```
awk 'pattern { action }' filename
```

- **Pattern (النمط):** هو الشرط (مثلاً: ابحث عن السطور التي تبدأ بكلمة "Error"). إذا تركته فارغاً، سيطبق الأمر على كل السطور.
    
- **Action (الإجراء):** هو ما تفعله بالبيانات (مثلاً: اطبع العمود الأول). يوضع دائماً داخل أقواس متعرجة `{ }`.
    

---

### 4. المتغيرات المدمجة (الأسلحة السرية)

تستخدم `awk` رموزاً خاصة تسهل عليك الوصول للبيانات بسرعة:

|**المتغير**|**الوظيفة**|
|---|---|
|`$0`|يمثل السطر كاملاً.|
|`$1, $2, $n`|تمثل الأعمدة (العمود الأول، الثاني، وهكذا).|
|`NR`|(Number of Records) رقم السطر الحالي.|
|`NF`|(Number of Fields) عدد الأعمدة في السطر الحالي.|
|`FS`|(Field Separator) الفاصل المستخدم بين الأعمدة (افتراضياً هو المسافة).|

---

### 5. الكتل البرمجية الثلاث (Workflow)

تتميز `awk` بوجود ثلاث مناطق زمنية لتنفيذ الكود:

- **كتلة `BEGIN`:** تنفذ **مرة واحدة فقط** قبل قراءة أي سطر (تُستخدم لطباعة العناوين أو تعريف الفواصل).
    
- **كتلة الجسم (Body):** تنفذ **على كل سطر** في الملف.
    
- **كتلة `END`:** تنفذ **مرة واحدة فقط** بعد الانتهاء من معالجة كل الملف (تُستخدم لطباعة النتائج النهائية أو المجاميع).
    

---

### 6. إمكانيات AWK المذهلة

لماذا يفضلها مهندسو النظام؟

1. **العمليات الحسابية:** يمكنك جمع أعمدة الرواتب، حساب المتوسطات، أو حتى إيجاد القيم القصوى والدنيا.
    
2. **التحكم بالتدفق:** تدعم `if`, `else`, `while`, `for` تماماً مثل لغات البرمجة (C أو Python).
    
3. **تنسيق التقارير:** باستخدام `printf` يمكنك تحويل نص فوضوي إلى جدول أنيق ومنسق.
    
4. **التعبيرات النمطية (Regex):** قدرة جبارة على البحث عن أنماط معقدة داخل النصوص.
    

---

### مثال توضيحي شامل:

تخيل أنك تريد طباعة أسماء الموظفين ورقم السطر، وفي النهاية تخبرنا كم عدد السطور الإجمالي:

Bash

```
awk 'BEGIN {print "--- القائمة ---"} {print NR, $2} END {print "الإجمالي:", NR}' file.txt
```

**لماذا `awk` وليس `sed` أو `grep`؟**

- `grep` ممتاز للبحث.
    
- `sed` ممتاز للتعديل والتبديل (Search & Replace).
    
- **`awk`** هو الملك عندما يتعلق الأمر بـ **البيانات المهيكلة والأرقام والتقارير**.


---
[Q]
اعطنى تمارين على الامر awk

[A]
أداة `awk` هي "السكين السويسري" لمعالجة النصوص في بيئة Linux، وقوتها تكمن في قدرتها على التعامل مع البيانات كأعمدة وصفوف.

إليك مجموعة متنوعة من التمارين مقسمة حسب مستوى الصعوبة. لنفترض أن لدينا ملفاً نصياً باسم `employees.txt` يحتوي على البيانات التالية:

Plaintext

```
ID  Name    Department  Salary  Age
101 Ahmed   IT          5000    30
102 Sara    HR          4500    25
103 Omar    IT          7000    35
104 Mona    Marketing   4000    28
105 Ali     IT          5500    32
```

---

### المستوى المبتدئ: التعامل مع الأعمدة والصفوف

**1. طباعة أعمدة محددة:**

- **التمرين:** قم بطباعة أسماء الموظفين فقط (العمود الثاني).
    
- **الحل:** `awk '{print $2}' employees.txt`
    

**2. تخطي السطر الأول (العنوان):**

- **التمرين:** اطبع أسماء الموظفين ورواتبهم بدون طباعة السطر الأول "Name Salary".
    
- **الحل:** `awk 'NR > 1 {print $2, $4}' employees.txt`
    

**3. البحث عن نص محدد:**

- **التمرين:** اطبع بيانات الموظفين الذين يعملون في قسم "IT" فقط.
    
- **الحل:** `awk '$3 == "IT" {print $0}' employees.txt`
    

---

### المستوى المتوسط: العمليات الحسابية والمنطقية

**4. الفلترة بناءً على القيم الرقمية:**

- **التمرين:** اطبع أسماء الموظفين الذين تزيد رواتبهم عن 5000.
    
- **الحل:** `awk '$4 > 5000 {print $2}' employees.txt`
    

**5. الجمع والحساب:**

- **التمرين:** احسب مجموع رواتب جميع الموظفين.
    
- **الحل:** `awk 'NR > 1 {sum += $4} END {print "Total Salary: " sum}' employees.txt`
    

**6. استخدام الشروط المتعددة:**

- **التمرين:** اطبع أسماء الموظفين في قسم "IT" والذين أعمارهم أكبر من 30 سنة.
    
- **الحل:** `awk '$3 == "IT" && $5 > 30 {print $2}' employees.txt`
    

---

### المستوى المتقدم: معالجة البيانات المعقدة

**7. إضافة تسميات وتنسيق:**

- **التمرين:** اطبع الجملة التالية لكل موظف: "Employee [Name] works in [Dept]".
    
- **الحل:** `awk 'NR > 1 {printf "Employee %s works in %s\n", $2, $3}' employees.txt`
    

**8. حساب المعدل (Average):**

- **التمرين:** احسب متوسط أعمار الموظفين في الملف.
    
- **الحل:** `awk 'NR > 1 {sum += $5; count++} END {print "Average Age: " sum/count}' employees.txt`
    

**9. التحقق من طول النص:**

- **التمرين:** اطبع الأسطر التي يحتوي فيها اسم الموظف على أكثر من 4 أحرف.
    
- **الحل:** `awk 'length($2) > 4' employees.txt`
    

---

### تمرين التحدي (بونص) 🏆

**السؤال:** كيف يمكنك استخدام `awk` لطباعة الموظف صاحب **أعلى راتب** في الملف؟

**الحل المقترح:**

Bash

```
awk 'NR > 1 {if ($4 > max) {max = $4; name = $2}} END {print "Highest paid is: " name " with salary " max}' employees.txt
```


----

[Q]
اشرحلى 
2>&1

[A]

هذا الرمز هو أحد أكثر الرموز غموضاً وإثارة للحيرة في عالم Linux، لكن بمجرد فهم "الأرقام" التي يعتمد عليها، سيصبح الأمر في غاية البساطة.

### 1. الأرقام الثلاثة الأساسية (File Descriptors)

في نظام Linux، أي برنامج تشغله يتعامل تلقائياً مع ثلاثة مسارات (جداول) للبيانات، ولكل منها رقم:

- **الرقم 0 (STDIN):** هو المدخلات (لوحة المفاتيح).
    
- **الرقم 1 (STDOUT):** هو المخرجات الطبيعية (الشاشة).
    
- **الرقم 2 (STDERR):** هو مخرجات الأخطاء (الشاشة أيضاً، لكنها مسار منفصل).
    

---

### 2. ماذا يفعل `2>&1` بالتحديد؟

هذا الجزء يقوم بـ **"دمج"** قناة الأخطاء مع قناة المخرجات الطبيعية.

دعنا نحلل الرمز قطعة قطعة:

- **`2`**: تشير إلى قناة الأخطاء (Standard Error).
    
- **`>`**: هي علامة "إعادة التوجيه" (Redirect).
    
- **`&`**: تخبر النظام أن الرقم التالي (1) هو **"رقم قناة"** وليس اسم ملف نصي اسمه "1".
    
- **`1`**: تشير إلى قناة المخرجات الطبيعية (Standard Output).
    

إذن المعنى الكامل: **"يا نظام، خذ أي خطأ يخرج من القناة 2 وأرسله إلى نفس المكان الذي تذهب إليه المخرجات في القناة 1"**.

---

### 3. لماذا نحتاج لهذا الرمز؟ (مثال عملي)

تخيل أنك تشغل أمراً وتريد حفظ نتائجه في ملف، لكنك تريد أيضاً حفظ "رسائل الخطأ" في نفس الملف.

**الحالة الأولى (بدون دمج):**

Bash

```
ls -l /root > output.txt
```

إذا لم تكن تملك صلاحية الوصول لـ `/root` سيظهر الخطأ **على الشاشة** ولن يُكتب في الملف. لماذا؟ لأن الملف يستقبل القناة 1 فقط، بينما الخطأ خرج من القناة 2.

**الحالة الثانية (باستخدام الدمج):**

Bash

```
ls -l /root > output.txt 2>&1
```

هنا، سيذهب كل شيء (النتائج والرسائل والتحذيرات والأخطاء) إلى الملف `output.txt`.

---

### 4. الترتيب مهم جداً!

يجب أن تضع إعادة توجيه الملف **أولاً** ثم الدمج.

- ✅ **صح:** `command > file 2>&1`
    
    (أرسل 1 إلى الملف، ثم أرسل 2 إلى حيث يذهب 1).
    
- ❌ **خطأ:** `command 2>&1 > file`
    
    (سيرسل 2 إلى الشاشة - حيث كان 1 يذهب أصلاً - ثم يرسل 1 إلى الملف. لن يجتمعا!).
    

---

### 5. النسخة المختصرة (في Bash الحديث)

إذا كنت تستخدم Bash، يمكنك اختصار كل هذا الرمز باستخدام `&>`:

Bash

```
ls -l /root &> output.txt
```

هذا الرمز `&>` يقوم بنفس الوظيفة: يرسل القناتين 1 و 2 إلى الملف مباشرة.

---

### تمرين سريع:

إذا كتبت الأمر التالي:

`cat nonexistent_file.txt > results.log 2>&1`

**ماذا ستجد داخل ملف `results.log`؟**

(تلميح: الملف `nonexistent_file.txt` غير موجود أصلاً).

---

[Q]
اشرخ

grep -P '\d+' 

[A]

الأمر:

```
grep -P '\d+'
```

معناه:

ابحث باستخدام Regular Expression عن:

- رقم واحد أو أكثر داخل النص.

التفصيل:

## `grep`

أداة للبحث داخل النصوص والأسطر.

---

## `-P`

يعني استخدم:

- Perl Compatible Regular Expressions (PCRE)

وهي regex متقدمة تدعم:

- `\d`
- lookahead
- lookbehind
- وغيرها

بدون `-P`:  
بعض توزيعات `grep` لا تفهم `\d`.

---

## `'\d+'`

هذا هو الـ regex.

### `\d`

يعني:

- أي رقم digit
- مكافئ لـ:

```
[0-9]
```

---

### `+`

يعني:

- واحد أو أكثر

إذًا:

```
\d+
```

تعني:

> رقم أو مجموعة أرقام متتالية.

---

أمثلة:

```
echo "abc 123 test" | grep -P '\d+'
```

الناتج:

```
abc 123 test
```

لأن السطر يحتوي أرقام.

---

لو تريد استخراج الرقم فقط:

```
echo "abc 123 test" | grep -oP '\d+'
```

الناتج:

```
123
```

---

أمثلة أخرى:

### استخراج كل الأرقام من ملف:

```
grep -oP '\d+' file.txt
```

---

### البحث عن IP جزئيًا:

```
grep -P '\d+\.\d+\.\d+\.\d+'
```


----

[Q]

اشرح 
ls nonexist 2> /dev/null

[A]

## `/dev/null`

هذا ملف خاص في لينكس/ماك:

أي شيء ترسله إليه يتم التخلص منه فورًا.

يسمى أحيانًا:

> black hole

---

إذًا:

```
2> /dev/null
```

تعني:

> أرسل رسائل الخطأ إلى سلة المهملات.

---

النتيجة النهائية:

```
ls nonexist 2> /dev/null
```
```
cmd > /dev/null 2>&1
```
يعني:

> حاول عرض الملف، وإذا حدث خطأ اخفه تمامًا.

لن ترى أي رسالة.

---

مقارنة:

### بدون redirect

```
ls nonexist
```

سترى:

```
ls: nonexist: No such file or directory
```

---

### مع redirect

```
ls nonexist 2> /dev/null
```

لن يظهر شيء.

---

أمثلة مهمة:

## إخفاء الأخطاء فقط

```
find / -name test 2>/dev/null
```

---

## إخفاء كل شيء

```
command > /dev/null 2>&1
```

هذا يعني:

- stdout → /dev/null
- stderr → نفس مكان stdout

أي:

> تجاهل كل المخرجات تمامًا.

----

[Q]
A lesser known similar feature is process substitution, <( CMD ) will execute CMD and place the output in a temporary file and substitute the <() with that file’s name. This is useful when commands expect values to be passed by file instead of by STDIN. For example, diff <(ls src) <(ls docs) will show differences between files in dirs src and docs.

[A]
هذا يتحدث عن ميزة قوية في Bash اسمها:

# Process Substitution

شكلها:

```
<( command )
```

أو:

```
>( command )
```

والأشهر هو `<(...)`.

---

الفكرة:

بعض البرامج:

- لا تقرأ من stdin
- بل تتوقع اسم ملف

هنا Bash يقوم بخدعة ذكية:

1. يشغّل command
2. يأخذ الـ output
3. يضعه في pipe/file مؤقت
4. يمرر اسم هذا الملف الوهمي للبرنامج

---

مثال المقال:

```
diff <(ls src) <(ls docs)
```

كأن Bash حوّلها داخليًا إلى شيء مشابه:

```
diff /dev/fd/63 /dev/fd/64
```

حيث:

- `/dev/fd/63`
- `/dev/fd/64`

عبارة عن file descriptors مرتبطة بمخرجات الأوامر.

---

## ماذا يفعل المثال؟

### هذا الجزء:

```
<(ls src)
```

يعني:

- شغّل `ls src`
- واجعل الناتج يبدو كأنه ملف

---

ثم:

```
diff file1 file2
```

يصبح:

```
diff <(ls src) <(ls docs)
```

أي:

> قارن قائمة الملفات في `src` مع `docs`.

---

مثال عملي:

لو:

```
src:a.txtb.txt
```

و:

```
docs:a.txtc.txt
```

فالناتج قد يكون:

```
2c2< b.txt---> c.txt
```

---

ميزة مهمة:

بدون process substitution كنت ستحتاج:

```
ls src > /tmp/als docs > /tmp/bdiff /tmp/a /tmp/b
```

أما الآن:

```
diff <(ls src) <(ls docs)
```

أنظف وأسرع.

---

أمثلة قوية أخرى:

# مقارنة outputs

```
diff <(sort file1) <(sort file2)
```

يقارن الملفين بعد الترتيب.

---

# مقارنة JSON

```
diff <(jq . a.json) <(jq . b.json)
```

---

# قراءة عدة streams

```
cat <(echo hello) <(echo world)
```

الناتج:

```
helloworld
```

---

# هل هي ملف حقيقي؟

غالبًا لا.

في Linux/macOS تستخدم:

- pipes
- file descriptors
- `/dev/fd/*`

يمكنك رؤية ذلك:

```
echo <(date)
```

مثال نتيجة:

```
/dev/fd/63
```

---

ملاحظة:  
الميزة تعمل في:

- Bash
- Zsh

لكن لا تعمل في:

- `/bin/sh`
- shells القديمة.


----

