طبعًا. والأهم إنك **ما تحفظش الأوامر** التي نفذناها؛ افهم الطبقات التي كانت وراءها. بمجرد ما تفهمها، ستقدر تتعامل مع CentOS/RHEL وUbuntu وDebian بشكل أسهل جدًا.

خلينا نبدأ من الصفر، ونبني الصورة من جهازك الحقيقي.

---

# 1. أولًا: ما هو CentOS / RHEL؟

أنت قلت:

> أنا لا أعلم شيئًا عن CentOS.

CentOS هو Linux distribution، مثل:

- Ubuntu
- Debian
- Fedora
- RHEL

والسيرفر عندك ظهر في الحقيقة من الـ output أنه **RHEL 8** وليس CentOS 8:

```
Red Hat Enterprise Linux 8 for x86_64
```

و:

```
rhel-8-for-x86_64-appstream-rpms
rhel-8-for-x86_64-baseos-rpms
```

يعني غالبًا السيرفر عندك **RHEL 8**، أو على الأقل repositories الخاصة به RHEL.

لكن بالنسبة لموضوع الـ storage الذي عملناه، المفاهيم نفسها موجودة في CentOS/RHEL.

---

# 2. أهم شيء: افصل بين 4 أشياء

عندما تتعامل مع Linux storage، لا تفكر في:

> عندي Disk وعايز أكبر `/`.

هناك عدة طبقات.

في جهازك كان عندنا:

```
Physical Disk
     ↓
Partition
     ↓
LVM Physical Volume
     ↓
Volume Group
     ↓
Logical Volume
     ↓
Filesystem
     ↓
Mount Point
```

هذه هي الفكرة الأساسية التي أريدك أن تفهمها.

---

# 3. Physical Disk — القرص الحقيقي

عندك:

```
/dev/sda
```

وحجمه:

```
700G
```

هذا هو الـ physical disk.

تخيله كالتالي:

```
┌──────────────────────────────────────────────┐
│              /dev/sda = 700 GB              │
└──────────────────────────────────────────────┘
```

مثل الهارد الموجود في جهازك.

Linux يسمي أول disk غالبًا:

```
/dev/sda
```

والثاني:

```
/dev/sdb
```

والثالث:

```
/dev/sdc
```

وهكذا.

---

# 4. Partition — تقسيم القرص

الـ disk نفسه يمكن تقسيمه إلى partitions.

عندك:

```
/dev/sda
│
├── /dev/sda1
└── /dev/sda2
```

وكانت:

```
sda = 700G

sda1 = 1G
sda2 = 319G
```

في البداية.

أي:

```
/dev/sda
┌────────────────────────────────────────────────────────┐
│ sda1 │                 sda2             │   UNUSED     │
│ 1G   │                319G              │    ~380G     │
└────────────────────────────────────────────────────────┘
```

**وهنا كانت المشكلة الأساسية.**

السيرفر لديه Disk حجمه 700GB، لكن الـ partition التي تحتوي على LVM كانت فقط 319GB.

يعني Linux كان يرى:

```
Disk = 700G
Partition = 319G
```

والـ 381GB الباقية لم تكن داخل الـ partition.

---

# 5. لماذا `df -h` لم يظهر الـ 700GB؟

هنا نقطة مهمة جدًا.

أنت نفذت:

```
df -h
```

ووجدت:

```
/    70G
/home 241G
```

فممكن تسأل:

> أين الـ 700GB؟

لأن `df` لا يعرض الـ physical disk.

`df` يعرض **filesystems mounted**.

يعني هو مهتم بشيء مثل:

```
/
 /home
 /boot
```

وليس:

```
/dev/sda
```

لذلك عند التعامل مع storage، عندك أدوات مختلفة.

---

# 6. `lsblk`

الأمر:

```
lsblk
```

يعرض لك شجرة الـ block devices.

وكان عندك:

```
sda             700G
├─sda1            1G  /boot
└─sda2          319G
  ├─rhel-root    70G  /
  ├─rhel-swap  7.9G
  └─rhel-home 241.1G  /home
```

وهذا output مهم جدًا لأنه يريك العلاقة بين الطبقات.

اقرأه من أعلى إلى أسفل:

```
sda
 ↓
sda2
 ↓
LVM
 ↓
root / home / swap
```

---

# 7. ما هو LVM؟

هذه أهم نقطة في الموضوع كله.

LVM =

**Logical Volume Manager**

وهو نظام لإدارة الـ storage بطريقة أكثر مرونة من partitions التقليدية.

بدل أن تقول:

> هذا partition خاص بالـ `/`.

تستطيع أن تعمل:

```
Disk
 ↓
LVM
 ↓
Logical Volumes
```

وتتحكم في حجم الـ volumes بسهولة.

في جهازك كان لدينا:

```
/dev/sda2
      ↓
     LVM
      ↓
    rhel
   / | \
  /  /home swap
```

---

# 8. Physical Volume — PV

عندما جعلنا:

```
/dev/sda2
```

جزءًا من LVM، أصبح:

```
Physical Volume
```

أو:

```
PV
```

ولذلك الأمر:

```
pvs
```

كان يعرض:

```
PV         VG   PSize    PFree
/dev/sda2  rhel <319G      0
```

يعني:

```
/dev/sda2
     ↓
PV
     ↓
VG = rhel
```

---

# 9. Volume Group — VG

الـ VG هو عبارة عن **pool of storage**.

في حالتك:

```
VG = rhel
```

تخيله كأنه صندوق كبير من المساحة:

```
┌──────────────────────────────────────────┐
│             Volume Group: rhel           │
│                                          │
│ root   70G                               │
│ home   241G                              │
│ swap   7.9G                              │
│                                          │
│ Free    0G                               │
└──────────────────────────────────────────┘
```

في البداية:

```
VSize ≈ 319G
VFree = 0
```

أي أن كل مساحة الـ VG كانت مستخدمة.

---

# 10. Logical Volume — LV

داخل الـ VG عندك ثلاثة Logical Volumes:

```
root
home
swap
```

الأمر:

```
lvs
```

أظهر:

```
home  rhel  241.11G
root  rhel   70.00G
swap  rhel    7.89G
```

إذن:

```
VG rhel
│
├── LV root
├── LV home
└── LV swap
```

ويمكن أن ترى الـ device الحقيقي لها:

```
/dev/rhel/root
/dev/rhel/home
/dev/rhel/swap
```

وتظهر أيضًا:

```
/dev/mapper/rhel-root
/dev/mapper/rhel-home
/dev/mapper/rhel-swap
```

وهذه أسماء لنفس الـ logical volumes من منظور الاستخدام هنا.

---

# 11. ما هو Filesystem؟

الـ Logical Volume وحده ليس هو `/`.

نحتاج filesystem.

في جهازك:

```
root → XFS
home → XFS
boot → XFS
```

عرفنا ذلك من:

```
df -Th
```

فكان:

```
/dev/mapper/rhel-root xfs
/dev/mapper/rhel-home xfs
```

إذن عندك:

```
LV root
   ↓
XFS filesystem
   ↓
/
```

و:

```
LV home
   ↓
XFS filesystem
   ↓
/home
```

---

# 12. ما هو Mount Point؟

الـ mount point هو المكان الذي يظهر فيه الـ filesystem داخل Linux.

مثلًا:

```
/dev/mapper/rhel-root
              ↓
              /
```

و:

```
/dev/mapper/rhel-home
              ↓
              /home
```

يعني عندما تكتب:

```
cd /
```

أنت داخل filesystem الـ root.

وعندما:

```
cd /home
```

أنت داخل filesystem الـ home.

---

# 13. الآن نرجع لما حدث عندك

هذه أهم فقرة.

كان عندك:

```
Disk = 700G
```

لكن:

```
Partition sda2 = 319G
```

وبالتالي:

```
/dev/sda
┌─────────────────────────────────────────────────────────────┐
│ sda1 1G │ sda2 319G │       ~380G UNUSED                    │
└─────────────────────────────────────────────────────────────┘
```

داخل `sda2`:

```
LVM = 319G
```

وكلها مستخدمة:

```
root 70G
home 241G
swap 7.9G
```

لذلك:

```
PFree = 0
```

---

# 14. الخطوة الأولى التي فعلناها: `growpart`

نفذنا:

```
growpart /dev/sda 2
```

معناها:

> كبّر partition رقم 2 الموجودة على `/dev/sda` حتى تستفيد من المساحة المتاحة بعدها.

قبل:

```
sda = 700G

sda1 = 1G
sda2 = 319G
FREE = 380G
```

بعد:

```
sda = 700G

sda1 = 1G
sda2 = 699G
FREE ≈ 0
```

لاحظ:

**نحن لم نكبر `/` هنا.**

فقط كبرنا الـ partition.

---

# 15. لماذا `/` لم تكبر بعد `growpart`؟

لأننا كنا ما زلنا في طبقة:

```
Disk
 ↓
Partition
```

وليس:

```
Filesystem
```

كان الوضع:

```
sda
 ↓
sda2 = 699G
 ↓
LVM ما زال يعرف 319G فقط
```

يعني الطبقة التالية لم تكن تعرف أن هناك مساحة جديدة.

---

# 16. لذلك استخدمنا `pvresize`

نفذنا:

```
pvresize /dev/sda2
```

هذا الأمر يقول للـ LVM:

> الـ Physical Volume أصبح أكبر؛ استخدم المساحة الجديدة.

بعدها:

```
pvs
```

أظهر:

```
PSize = 699G
PFree = 380G
```

وهنا حصل شيء مهم جدًا:

```
VG rhel
┌─────────────────────────────────────────────┐
│ root 70G                                    │
│ home 241G                                   │
│ swap 7.9G                                   │
│                                             │
│ FREE 380G                                   │
└─────────────────────────────────────────────┘
```

الـ 380GB أصبحت **متاحة داخل LVM**.

---

# 17. ثم كبرنا root

أنت طلبت:

> root = 250 GB

كان:

```
root = 70G
```

فنفذنا:

```
lvextend -L 250G /dev/rhel/root
```

هذا معناه:

> اجعل Logical Volume `root` حجمه 250GB.

فأصبح:

```
VG rhel
┌─────────────────────────────────────────────┐
│ root 250G                                   │
│ home 241G                                   │
│ swap 7.9G                                   │
│                                             │
│ FREE 200G                                   │
└─────────────────────────────────────────────┘
```

لاحظ:

```
380G - 180G = 200G
```

---

# 18. لكن `lvextend` وحده لم يكن كافيًا

هذه نقطة مهمة جدًا.

بعد:

```
lvextend -L 250G /dev/rhel/root
```

كبرنا الـ **LV**.

لكن الـ XFS filesystem داخل الـ LV كان لا يزال بالحجم القديم.

فكان لدينا تقريبًا:

```
LV = 250G
Filesystem = 70G
```

لذلك نفذنا:

```
xfs_growfs /
```

هذا الأمر يقول لـ XFS:

> لديك مساحة أكبر داخل الـ block device؛ وسّع filesystem ليستخدمها.

فأصبح:

```
LV = 250G
Filesystem = 250G
```

ثم:

```
df -h /
```

أظهر:

```
250G
```

---

# 19. نفس الشيء بالنسبة لـ `/home`

بعد تكبير root كان لدينا:

```
FREE = 200G
```

فنفذنا:

```
lvextend -l +100%FREE /dev/rhel/home
```

وهذا يعني:

> أعطِ `/home` كل الـ free space الموجود في الـ VG.

فأصبح:

```
home:
241G + 200G
≈ 441G
```

ثم:

```
xfs_growfs /home
```

لكي نجعل XFS يستخدم المساحة الجديدة.

---

# 20. الصورة الكاملة التي أريدك أن تحفظها

هذا هو أهم شيء:

```
                   Physical Disk
                  /dev/sda = 700G
                         │
                         ▼
                    Partition
                   /dev/sda2
                     ≈699G
                         │
                         ▼
                  Physical Volume
                     PV /dev/sda2
                         │
                         ▼
                   Volume Group
                      VG rhel
                         │
             ┌───────────┼───────────┐
             ▼           ▼           ▼
          LV root      LV home     LV swap
           250G         441G         7.9G
             │           │
             ▼           ▼
            XFS         XFS
             │           │
             ▼           ▼
             /          /home
```

**إذا فهمت الرسم ده، فأنت فهمت 80% من الموضوع.**

---

# 21. طيب ما الفرق بين `df`, `du`, `lsblk`, `pvs`, `vgs`, `lvs`؟

دي أوامر مهمة جدًا لأي DevOps/System Engineer.

### `df`

يخبرك:

> كم مساحة الـ filesystem مستخدمة؟

```
df -h
```

مثلاً:

```
/       250G
/home   441G
```

---

### `du`

يخبرك:

> من الذي يستهلك المساحة داخل filesystem؟

مثلاً:

```
du -sh /*
```

أو:

```
du -sh /var/*
```

لو `/` ممتلئ، `du` غالبًا من أهم أدوات التحقيق.

---

### `lsblk`

يخبرك:

> ما هي الـ disks والـ partitions والـ LVs وعلاقتها ببعض؟

```
lsblk
```

---

### `pvs`

يخبرك:

> ما هي الـ Physical Volumes في LVM وكم بها مساحة حرة؟

```
pvs
```

---

### `vgs`

يخبرك:

> ما هي الـ Volume Groups وكم بها مساحة حرة؟

```
vgs
```

---

### `lvs`

يخبرك:

> ما هي الـ Logical Volumes وأحجامها؟

```
lvs
```

---

# 22. الفرق بين `df` و`lvs` مهم جدًا

مثلاً:

```
lvs
```

قد يقول:

```
root = 250G
```

بينما:

```
df -h /
```

يقول:

```
250G
```

لأن الـ LV والـ filesystem متزامنان.

لكن لو عملت:

```
lvextend ...
```

ولم تعمل:

```
xfs_growfs
```

ممكن يكون:

```
LV = 250G
Filesystem = 70G
```

وهنا ستجد أن `lvs` و`df` يعرضان أحجامًا مختلفة.

---

# 23. XFS تحديدًا

XFS هو filesystem شائع جدًا في RHEL/CentOS.

في حالتك:

```
root = XFS
home = XFS
boot = XFS
```

الميزة المهمة هنا:

**XFS يمكن توسيعه online.**

أي وأنت تعمل على السيرفر:

```
xfs_growfs /
```

بدون:

```
umount /
```

وبدون reboot.

لكن نقطة مهمة:

### XFS يمكن تكبيره، لكنه لا يدعم تصغير filesystem بالطريقة المعتادة.

لذلك:

```
XFS
↑
grow = نعم
↓
shrink = لا
```

وهذه نقطة مهمة جدًا عندما تعمل في production.

---

# 24. لماذا لم نعمل Restart؟

لأن كل العمليات التي عملناها كانت online:

```
grow partition
     ↓
pvresize
     ↓
lvextend
     ↓
xfs_growfs
```

ولا تحتاج إلى reboot في هذه الحالة.

وهذا أحد أسباب قوة Linux + LVM.

---

# 25. طبقة الـ swap

عندك:

```
rhel-swap = 7.9G
```

الـ swap ليست filesystem عادية مثل `/home`.

هي مساحة يستخدمها Linux كامتداد للـ RAM في ظروف معينة.

عندك:

```
RAM
+
Swap
```

لكن الـ swap أبطأ بكثير من RAM.

ولذلك لا تعتبر:

```
8GB RAM + 8GB swap = 16GB RAM
```

هذا غير صحيح.

---

# 26. ما علاقة هذا بـ DevOps؟

هذا الموضوع مهم جدًا بالنسبة لك تحديدًا كـ DevOps Engineer.

لأن مشاكل production كثيرة جدًا تبدأ هكذا:

```
Disk usage = 95%
```

وتحتاج تعرف:

> هل المشكلة filesystem؟

أم:

> partition؟

أم:

> LVM؟

أم:

> log files؟

أم:

> Docker؟

أم:

> PostgreSQL؟

أم:

> deleted files still held open؟

مثلاً عندك Odoo/PostgreSQL، لو `/` امتلأ، ممكن يكون السبب:

```
/var/log
/var/lib/pgsql
/tmp
/opt/odoo
```

وليس بالضرورة أن تحتاج إلى زيادة disk.

---

# 27. مثال عملي مهم جدًا

لو في المستقبل قلت لك:

> `/` أصبح 95%.

أول شيء:

```
df -h
```

ثم:

```
du -xhd1 / | sort -h
```

لتعرف أين تذهب المساحة.

لو اكتشفت أن `/var` كبير:

```
du -xhd1 /var | sort -h
```

ثم:

```
/var/log
/var/lib
...
```

تبدأ التحقيق.

**لا تبدأ مباشرة بـ `lvextend`.**

لأن زيادة disk ليست دائمًا الحل.

---

# 28. ولو أردت معرفة الـ storage architecture بسرعة

في أي RHEL/CentOS server جديد، نفذ:

```
lsblk
df -Th
pvs
vgs
lvs
```

هذه الخمسة أوامر تعطيك صورة ممتازة.

وأنا أنصحك تحفظهم بهذا الترتيب:

```
lsblk
  ↓
df -Th
  ↓
pvs
  ↓
vgs
  ↓
lvs
```

---

# 29. والأهم: لا تحفظ الأوامر، احفظ السؤال الذي يجيب عنه كل أمر

|الأمر|السؤال|
|---|---|
|`lsblk`|ما هي الـ disks/partitions/LVs؟|
|`fdisk -l`|كيف تم تقسيم الـ disks؟|
|`df -h`|كم مساحة الـ filesystems؟|
|`df -Th`|كم المساحة + نوع filesystem؟|
|`du`|أين تذهب المساحة؟|
|`pvs`|كم مساحة الـ Physical Volumes؟|
|`vgs`|كم مساحة الـ Volume Groups؟|
|`lvs`|ما هي الـ Logical Volumes وأحجامها؟|
|`mount`|ما هو mounted أين؟|
|`findmnt`|ما هي علاقة mount points بالـ devices؟|

---

# 30. وبالنسبة للعملية التي قمنا بها تحديدًا

احفظها كمفهوم، وليس كأوامر:

```
Disk expanded
      ↓
Partition expanded
      ↓
LVM PV expanded
      ↓
VG got free space
      ↓
Root LV expanded
      ↓
Root XFS expanded
      ↓
Home LV expanded
      ↓
Home XFS expanded
```

أي:

```
Hardware
   ↓
Partition
   ↓
LVM
   ↓
Logical Volume
   ↓
Filesystem
   ↓
Mount Point
```

**كل طبقة لازم تعرف بالمساحة الجديدة قبل الطبقة التي فوقها تستفيد منها.**

وده بالضبط سبب أننا لم نستطع أن نقول فقط:

```
lvextend ...
```

من البداية.

---

## 🎯 لو أنت عايز تتعلم Linux/CentOS كـ DevOps

أنا لا أنصحك بدراسة CentOS كـ "أوامر CentOS".

الأفضل أن تتعلم **Linux System Administration**، ثم تعرف الفرق بين عائلات التوزيعات:

```
Linux
│
├── Debian/Ubuntu
│
└── RHEL/CentOS/Fedora
```

ثم تتعلم بالترتيب:

```
1. Linux filesystem
2. Files & directories
3. Permissions
4. Users & groups
5. Processes
6. systemd
7. Networking
8. SSH
9. Disk & partitions
10. LVM
11. Filesystems: XFS/ext4
12. Logs
13. Package management
14. SELinux
15. Firewall
16. Storage troubleshooting
17. Performance troubleshooting
```

وبما أنك أصلًا تتجه للـ **DevOps/System/Infrastructure**، فـ **Linux + Networking + Storage + Processes + systemd + Security** أهم بكثير في المرحلة الحالية من حفظ أوامر CentOS بعينها.

إذا أردت، أقدر أبني لك بعد ذلك **Linux من الصفر إلى مستوى DevOps Engineer** على شكل منهج عملي، ونبدأ بـ **"كيف Linux نفسه من الداخل يتعامل مع Disk → Partition → Filesystem → Mount → `/`"** باستخدام السيرفر الذي اشتغلنا عليه كمثال حقيقي.