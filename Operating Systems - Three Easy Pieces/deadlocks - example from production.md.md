
## معنى كل صف

```spl


SELECT 
    blocked_locks.pid AS blocked_pid,
    blocking_locks.pid AS blocking_pid,
    blocked_activity.query AS blocked_query,
    blocking_activity.query AS blocking_query
FROM pg_catalog.pg_locks blocked_locks
JOIN pg_catalog.pg_locks blocking_locks 
    ON blocking_locks.locktype = blocked_locks.locktype
    AND blocking_locks.database IS NOT DISTINCT FROM blocked_locks.database
    AND blocking_locks.relation IS NOT DISTINCT FROM blocked_locks.relation
    AND blocking_locks.page IS NOT DISTINCT FROM blocked_locks.page
    AND blocking_locks.tuple IS NOT DISTINCT FROM blocked_locks.tuple
    AND blocking_locks.virtualxid IS NOT DISTINCT FROM blocked_locks.virtualxid
    AND blocking_locks.transactionid IS NOT DISTINCT FROM blocked_locks.transactionid
    AND blocking_locks.classid IS NOT DISTINCT FROM blocked_locks.classid
    AND blocking_locks.objid IS NOT DISTINCT FROM blocked_locks.objid
    AND blocking_locks.objsubid IS NOT DISTINCT FROM blocked_locks.objsubid
    AND blocking_locks.pid != blocked_locks.pid
JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
WHERE NOT blocked_locks.granted;




blocked_pid | blocking_pid |                                                                                     blocked_query                                                                                      |                                                                                                                                                           blocking_query                                                                                                                                                           
-------------+--------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
      811828 |       813182 | UPDATE "account_move" SET "amount_residual"='0.00',"amount_residual_signed"='0.00',"payment_state"='paid',"write_uid"=906,"write_date"=(now() at time zone 'UTC') WHERE id IN (859136) | SELECT "grant_benefit".id FROM "grant_benefit" LEFT JOIN "res_partner" AS "grant_benefit__partner_id" ON ("grant_benefit"."partner_id" = "grant_benefit__partner_id"."id") WHERE (("grant_benefit__partner_id"."active" = true) AND ("grant_benefit"."partner_id" = 364700)) ORDER BY  "grant_benefit"."create_date" DESC  LIMIT 1
      811820 |       811823 | UPDATE "donations_details_lines" SET "write_uid"=8905,"write_date"=(now() at time zone 'UTC') WHERE id IN (151239)                                                                     | UPDATE "donations_details_lines" SET "state"='confirmed',"write_uid"=8905,"write_date"=(now() at time zone 'UTC') WHERE id IN (151319)
(2 rows)

~
~
~
~
~
~
~
~
~
```

### الصف الأول (الأهم لمشكلتك):

Table

| العمود             | القيمة                               | المعنى                                                |
| :----------------- | :----------------------------------- | :---------------------------------------------------- |
| **blocked_pid**    | `811828`                             | العملية اللي **مستنيه** (متعلّقة)                     |
| **blocking_pid**   | `813182`                             | العملية اللي **بتمنعها** (مسكة القفل)                 |
| **blocked_query**  | `UPDATE "account_move" SET ...`      | العملية المتعلّقة عايزة تعدّل فاتورة (`account_move`) |
| **blocking_query** | `SELECT "grant_benefit".id FROM ...` | العملية المسكة القفل شغالة حاليًا على `grant_benefit` |

**المعنى:** فيه transaction شغال على `grant_benefit` (PID 813182) مسك قفل (lock) على `account_move` من خطوة سابقة في نفس الـ transaction، وعملية تانية (PID 811828) عايزة تعدّل `account_move` فاستنيته.

### الصف الثاني:

Table

|العمود|القيمة|المعنى|
|:--|:--|:--|
|**blocked_pid**|`811820`|عملية مستنيه|
|**blocking_pid**|`811823`|عملية مسكة القفل|
|**blocked_query**|`UPDATE "donations_details_lines" ...`|عايزة تعدّل سجل تبرعات|
|**blocking_query**|`UPDATE "donations_details_lines" ...`|عملية تانية بتعدّل **نفس الجدول**|

**المعنى:** update على `donations_details_lines` مستني update تاني على نفس الجدول (غالبًا نفس الصف أو صفوف متقاربة).

---

## العلاقة بمشكلتك (الـ cron)

الصف الأول مهم لأنه بيوريك إن **جدول `account_move` (الفواتير) تحت ضغط** — فيه transaction بيمنع update عليه. ده من نوع **row-level lock contention** (تنافس على قفل الصف)، مش نفس الـ `SerializationFailure` بالظبط، لكنه **نفس السبب الجذري**: أكتر من عملية بتتنافس على نفس الموارد في نفس اللحظة.

---

## الفرق المهم

Table

|اللي شايفه دلوقتي|الـ error الأصلي (`could not serialize...`)|
|:--|:--|
|**Lock wait** — عملية مستنيه ومش بتتحرك|**Serialization failure** — Postgres رفضت العملية كلها ورمت error|
|بيظهر في الاستعلام ده|ما بيظهرش هنا لأن الـ transaction بتتيرمي فورًا|

يعني الاستعلام ده بيوريك **الحالة الحالية** بس. لو الـ cron فشل من شوية بالـ `SerializationFailure`، الـ transaction اتقفلت فورًا ومش هتظهر في الاستعلام ده.

---

## الخلاصة

ده بيأكد إن فيه **ضغط concurrent** على `account_move` (الفواتير) وعلى `donations_details_lines`. الحل الجذري اللي قلتلك عليه (retry logic في الكرون) هو اللي هيحل ده، لأنه هيخلّي الكرون يستحمل الـ lock contention بدل ما يفشل.



---


# حل جذري لمشكلة SerializationFailure في cron معالجة الدفعات الإلكترونية

## ملخص المشكلة

عند تشغيل cron job **"Post process payment transactions"** (المسؤول عن ترحيل الفواتير تلقائيًا بعد نجاح الدفع الإلكتروني عبر Hyperpay)، يظهر خطأ:

```
could not serialize access due to concurrent update
```

### السبب الجذري

1. **الكرون** يرحّل فواتير العملاء (`account_move`) على `journal_id = 1` (Customer Invoices) بعد تأكيد الدفع.
2. **المستخدمون** يرحّلون فواتير يدويًا على **نفس الـ journal بالظبط** في نفس اللحظة.
3. أودو core (`sequence_mixin.py`) يستخدم `SERIALIZABLE` isolation level لضمان تسلسل أرقام الفواتير بدون فجوات أو تكرار.
4. Postgres يرفض إحدى العمليتين لحماية التسلسل، وأودو لا يعيد المحاولة تلقائيًا — فيفشل الكرون نهائيًا.

> **ملاحظة:** هذا ليس bug في كودكم، بل سلوك متعمد في أودو core يظهر تحت ضغط الاستخدام المتزامن.

---

## لماذا هذا الحل الأنسب؟

| الحل | المشكلة | التقييم |
|------|---------|---------|
| **فصل الـ Journal** | `journal_id = 1` هو "Customer Invoices" — دفتر مركزي لكل فواتير العملاء، لا يمكن فصله قانونيًا/محاسبيًا | ❌ غير عملي |
| **تقليل الـ Interval** | يقلل حجم الـ batch لكن لا يمنع التصادم نهائيًا | ⚠️ تكميلي فقط |
| **Retry Logic موديول** | يمسك `SerializationFailure` ويعيد المحاولة تلقائيًا بدون تعديل core | ✅ **الحل الأنسب** |

---

## الخطوة 1: التأكد من المشكلة (استعلامات تشخيص)

### التأكد من الـ Cron

```sql
SELECT id, name, interval_number, interval_type, numbercall, active
FROM ir_cron
WHERE model_id IN (SELECT id FROM ir_model WHERE model = 'payment.transaction');
```

**المتوقع:**
- الاسم: `Post process payment transactions`
- `interval_number`: 10 (أو 3 إذا تم تعديله)
- `interval_type`: `minutes`

### التأكد من الـ Journal

```sql
SELECT id, name, code, type 
FROM account_journal 
WHERE id = 1;
```

**المتوقع:**
- `name`: Customer Invoices (أو الفواتير)
- `type`: `sale`

### التأكد من الـ Journals المستخدمة في الدفعات الإلكترونية

```sql
SELECT DISTINCT am.journal_id, aj.name, aj.code, pa.name AS acquirer_name
FROM account_move am
JOIN account_payment ap ON ap.move_id = am.id
JOIN payment_transaction pt ON pt.payment_id = ap.id
JOIN payment_acquirer pa ON pa.id = pt.acquirer_id
JOIN account_journal aj ON aj.id = am.journal_id
WHERE pa.provider = 'hyperpay'
LIMIT 5;
```

**المتوقع:**
- الدفعات تترحل على journals أخرى (مثل 7 أو 18)
- لكن **الفواتير** (بعد الدفع) تترحل على `journal_id = 1`

---

## الخطوة 2: إنشاء الموديول

### هيكل الملفات

```
payment_cron_retry/
├── __manifest__.py
├── __init__.py
└── models/
    ├── __init__.py
    └── payment_transaction.py
```

### 1. __manifest__.py

```python
{
    'name': 'Payment Cron Retry',
    'version': '1.0.0',
    'category': 'Accounting',
    'summary': 'Auto-retry payment cron on serialization failure',
    'description': """
        Handles PostgreSQL SerializationFailure in payment transaction cron
        by implementing automatic retry with exponential backoff.

        Problem: When the cron 'Post process payment transactions' runs concurrently
        with users posting invoices manually on the same journal (journal_id = 1),
        Postgres raises SerializationFailure and the cron fails permanently.

        Solution: Catch the exception, rollback the transaction, wait briefly,
        and retry up to 3 times before giving up.
    """,
    'depends': ['payment'],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

### 2. __init__.py (root)

```python
from . import models
```

### 3. models/__init__.py

```python
from . import payment_transaction
```

### 4. models/payment_transaction.py

```python
from odoo import models
from psycopg2.errors import SerializationFailure
import logging
import time

_logger = logging.getLogger(__name__)


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    def _cron_post_process_after_done(self, ids=None, limit=None):
        max_retries = 3

        for attempt in range(max_retries):
            try:
                return super()._cron_post_process_after_done(ids=ids, limit=limit)
                
            except SerializationFailure:
                self.env.cr.rollback()

                if attempt == max_retries - 1:
                    _logger.warning(
                        "Post process payment cron: SerializationFailure persisted after %s retries. "
                        "Cron will fail. Consider checking concurrent invoice postings on journal_id=1.",
                        max_retries
                    )
                    raise

                wait_time = 0.5 * (attempt + 1)

                _logger.info(
                    "Post process payment cron: Serialization conflict detected on attempt %s/%s. "
                    "Rolling back and retrying in %.1fs.",
                    attempt + 1, max_retries, wait_time
                )

                time.sleep(wait_time)
```

---

## الخطوة 3: تركيب الموديول

### الطريقة 1: من سطر الأوامر (الأسرع)

```bash
# 1. أنشئ مجلد الموديول
mkdir -p /path/to/odoo/custom_addons/payment_cron_retry/models

# 2. انسخ الملفات الأربعة في المسارات الصحيحة:
#    - /path/to/odoo/custom_addons/payment_cron_retry/__manifest__.py
#    - /path/to/odoo/custom_addons/payment_cron_retry/__init__.py
#    - /path/to/odoo/custom_addons/payment_cron_retry/models/__init__.py
#    - /path/to/odoo/custom_addons/payment_cron_retry/models/payment_transaction.py

# 3. تأكد أن المسار في odoo.conf:
#    addons_path = ...,/path/to/odoo/custom_addons

# 4. أعد تشغيل أودو
sudo systemctl restart odoo

# 5. نصّب الموديول (update + install)
./odoo-bin -u payment_cron_retry -d YOUR_DATABASE_NAME --stop-after-init
```

### الطريقة 2: من واجهة أودو

1. انسخ مجلد `payment_cron_retry` إلى `custom_addons`
2. أعد تشغيل السيرفر
3. افتح **Apps** → **Update Apps List**
4. ابحث عن `Payment Cron Retry` → **Install**

---

## الخطوة 4: التحقق من التركيب

### التأكد من أن الموديول شغال

```sql
SELECT name, state 
FROM ir_module_module 
WHERE name = 'payment_cron_retry';
```

**المتوقع:**
- `state`: `installed`

### مراقبة اللوج

بعد التركيب، راقب ملف اللوج (`/var/log/odoo/odoo.log` أو المسار الخاص بكم):

```bash
tail -f /var/log/odoo/odoo.log | grep -i "cron\|serializ\|retry"
```

**الرسائل المتوقعة عند نجاح الـ Retry:**
```
INFO ... Post process payment cron: Serialization conflict detected on attempt 1/3. Rolling back and retrying in 0.5s.
```

**الرسائل المتوقعة عند فشل كل المحاولات:**
```
WARNING ... Post process payment cron: SerializationFailure persisted after 3 retries. Cron will fail.
```

---

## الخطوة 5: إجراء تكميلي (تقليل احتمال التصادم)

بعد تركيب الموديول، يمكن تقليل الـ interval من 10 دقائق إلى 3 دقائق لتقليل حجم كل batch:

### من واجهة أودو (الأفضل)

1. **Settings** → **Technical** → **Automation** → **Scheduled Actions**
2. ابحث عن: **"Post process payment transactions"**
3. غيّر **"Execute Every"** إلى: **3 Minutes**
4. **Save**

### من SQL (إذا لم تتمكن من الوصول للواجهة)

```sql
-- 1. أوقف الكرون مؤقتًا
UPDATE ir_cron 
SET active = false 
WHERE id = (SELECT id FROM ir_cron WHERE name ILIKE '%post process payment%');

-- 2. عدّل الـ interval
UPDATE ir_cron 
SET interval_number = 3, interval_type = 'minutes'
WHERE id = (SELECT id FROM ir_cron WHERE name ILIKE '%post process payment%');

-- 3. أعد تفعيله
UPDATE ir_cron 
SET active = true 
WHERE id = (SELECT id FROM ir_cron WHERE name ILIKE '%post process payment%');
```

> **ملاحظة:** إذا ظهرت رسالة "الكرون مازال يعمل"، انتظر حتى ينتهي أو أوقفه مؤقتًا من الواجهة أولًا.

---

## كيف يعمل الحل؟

```
Cron: _cron_post_process_after_done() يرحّل فواتير على journal_id = 1
         │
         ▼
┌──────────────────────────────┐
│  محاولة 1: super()           │
│  هل حصل SerializationFailure?│
└──────────────┬───────────────┘
               │
   ┌───────────┴───────────┐
   │ نعم                  │ لا
   ▼                      ▼
┌──────────────┐      ┌──────────────┐
│ rollback()   │      │ نجاح!        │
│ انتظر 0.5s   │      │ return       │
└──────┬───────┘      └──────────────┘
       │
       ▼
┌──────────────────────────────┐
│  محاولة 2: super()           │
│  هل حصل SerializationFailure?│
└──────────────┬───────────────┘
               │
   ┌───────────┴───────────┐
   │ نعم                  │ لا
   ▼                      ▼
┌──────────────┐      ┌──────────────┐
│ rollback()   │      │ نجاح!        │
│ انتظر 1.0s   │      │ return       │
└──────┬───────┘      └──────────────┘
       │
       ▼
┌──────────────────────────────┐
│  محاولة 3: super()           │
│  هل حصل SerializationFailure?│
└──────────────┬───────────────┘
               │
   ┌───────────┴───────────┐
   │ نعم                  │ لا
   ▼                      ▼
┌──────────────┐      ┌──────────────┐
│ raise Error  │      │ نجاح!        │
│ (فشل نهائي)  │      │ return       │
└──────────────┘      └──────────────┘
```

---

## ملاحظات أمان ونصائح

1. **الـ rollback() آمن:** يحصل على مستوى transaction الكرون كله — لا يؤثر على بيانات المستخدمين أو فواتيرهم.
2. **لا يعدّل core:** الموديول يورث (`_inherit`) فقط — أي update لأودو core لن يكسر الموديول.
3. **اللوق واضح:** كل retry يُسجل في اللوق مع رقم المحاولة ووقت الانتظار — يسهل التتبع.
4. **يمكن إزالته:** إذا أردت إزالة الموديول لاحقًا، فقط uninstall من Apps — الكود الأصلي يعود فورًا.
5. **لا يغيّر سلوك المستخدمين:** الترحيل اليدوي يظل كما هو — الموديول يؤثر على الكرون فقط.

---

## ملخص الخطوات السريعة

| # | الخطوة | الأمر/الإجراء |
|---|--------|---------------|
| 1 | تأكد من المشكلة | شغّل استعلامات التشخيص أعلاه |
| 2 | أنشئ الموديول | انسخ الملفات الأربعة في `payment_cron_retry/` |
| 3 | أعد تشغيل أودو | `sudo systemctl restart odoo` |
| 4 | نصّب الموديول | `./odoo-bin -u payment_cron_retry -d DB_NAME --stop-after-init` |
| 5 | عدّل الـ interval | من الواجهة: 3 Minutes |
| 6 | راقب اللوج | `tail -f odoo.log | grep -i "retry"` |

---

**تاريخ الإعداد:** 2026-07-01  
**الإصدار:** 1.0.0



---

[Q]قارن كودك بالحل دا



![IMG-20260701164524385](../../Attachment/IMG-20260701164524385.jpeg)

![IMG-20260701164524432](../../Attachment/IMG-20260701164524432.jpeg)


[A]


## المقارنة


![IMG-20260701164452173](../../Attachment/IMG-20260701164452173.png)

---

## التحليل: ليه كود أودو Core مش بيحل المشكلة عندك؟

الكود ده موجود في `account_move.py` جوه `action_post()` — بيعمل retry على **مستوى الفاتورة الواحدة** لما تترحّل. لكن المشكلة عندك مش في `action_post()` نفسها، المشكلة في:

1. **الكرون** بيستدعي `invoices._post()` على **batch كبير** من الفواتير
    
2. لو فشلت **أول فاتورة** في الـ batch بـ `SerializationFailure`، الكود ده بيعيد المحاولة على **نفس الفاتورة** فقط
    
3. لكن لو التصادم حصل على **الفاتورة الأخيرة** في الـ batch بعد ما كل اللي قبلها اتترحّلوا، الـ `savepoint` بيحصل rollback للفاتورة دي بس، لكن الـ transaction الكبير بتاع الكرون لسه مفتوح
    
4. **المشكلة الحقيقية:** الكرون بيستخدم `with_env()` أو بيستدعي `action_post()` في loop، والـ `SerializationFailure` ممكن تطلع من **مستوى أعلى** (مش من `action_post()` نفسها) — خصوصًا لو التصادم حصل على `_get_last_sequence()` قبل ما يوصل لـ `action_post()`
    

---

## الحل الأفضل: دمج الأفضل من الاتنين

الموديول اللي قدمته يحتاج تحسين — ندمج savepoint من كود أودو core عشان نكون أدق وأكثر أمانًا:

Python

```python
from odoo import models
from psycopg2 import OperationalError, errorcodes
import logging
import random
import time

_logger = logging.getLogger(__name__)

# نفس الأكواد اللي أودو بيستخدمها
CONCURRENCY_PGCODES = (
    errorcodes.LOCK_NOT_AVAILABLE,
    errorcodes.SERIALIZATION_FAILURE,
    errorcodes.DEADLOCK_DETECTED
)


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    def _cron_post_process_after_done(self, ids=None, limit=None):
        """
        Override with savepoint-based retry logic matching Odoo core pattern.
        This handles concurrency failures at the cron level with partial rollback.
        """
        max_retries = 5
        
        for attempt in range(max_retries):
            try:
                # نستخدم savepoint زي كود أودو core
                # ده بيسمح بـ rollback جزئي لو فشلت جزئية من العملية
                with self.env.cr.savepoint():
                    return super()._cron_post_process_after_done(ids=ids, limit=limit)
                    
            except OperationalError as e:
                # نفس الشيك اللي أودو بيعمله
                if e.pgcode not in CONCURRENCY_PGCODES or attempt == max_retries - 1:
                    _logger.warning(
                        "Post process payment cron: Non-concurrency error or max retries reached. "
                        "pgcode=%s, attempt=%s/%s",
                        e.pgcode, attempt + 1, max_retries
                    )
                    raise
                
                # نفس backoff random زي أودو
                wait = random.uniform(0, 2 ** attempt)
                
                _logger.info(
                    "Post process payment cron: %s, retry %d/%d posting payment transactions",
                    errorcodes.lookup(e.pgcode), attempt + 1, max_retries
                )
                
                time.sleep(wait)
```

---

## الفرق الرئيسي بين الحلين

![IMG-20260701164509554](../../Attachment/IMG-20260701164509554.png)

---

## الخلاصة

**كود أودو core موجود** — لكنه على مستوى `action_post()` (الفاتورة الواحدة). المشكلة عندك إن الـ `SerializationFailure` بيطلع من **مستوى الكرون** (batch كبير بيترحّل مرة واحدة)، والـ savepoint في `action_post()` مش بيكفي لأن الـ error ممكن يطلع قبل ما يوصل لـ `action_post()` نفسها (من `_get_last_sequence()`).

**الحل الأمثل:** الموديول المُحسّن اللي فوق — بيضيف savepoint على مستوى الكرون، وبيمسك نفس الأخطاء (`CONCURRENCY_PGCODES`) زي أودو core، مع نفس backoff strategy.


----





## [Q] الفرق بين `DEADLOCK_DETECTED` و `SERIALIZATION_FAILURE`
### `DEADLOCK_DETECTED` (كود: `40P01`)

**معناه:** **Deadlock** — اصطدام قفل دائري.

Table

| |التفاصيل|
|:--|:--|
|**السبب**|معاملة A مسكة قفل على صف 1 وعايزة تعدّل صف 2، ومعاملة B مسكة قفل على صف 2 وعايزة تعدّل صف 1. كل واحدة مستنية التانية.|
|**الكشف**|Postgres بيكشف ده **تلقائيًا** (بيفحص كل شوية) وبيرمي error على **واحدة** من المعاملتين عشان يفك الـ deadlock.|
|**مستوى العزل**|بيحصل في **أي** isolation level (READ COMMITTED, REPEATABLE READ, SERIALIZABLE)|
|**الحل**|أعد تشغيل المعاملة اللي اترفضت — غالبًا هتنجح فورًا لأن التانية خلّصت.|

**مثال:**

plain

```plain
Transaction A: UPDATE account_move WHERE id = 100;  (مسك قفل 100)
             → محتاج يعمل UPDATE على id = 200

Transaction B: UPDATE account_move WHERE id = 200;  (مسك قفل 200)
             → محتاج يعمل UPDATE على id = 100

Result: DEADLOCK — Postgres بيرفض واحدة منهم
```

---

### `SERIALIZATION_FAILURE` (كود: `40001`)

**معناه:** **فشل التسلسل** — Postgres مش قادر يضمن إن النتيجة "كأنها حصلت واحدة ورا التانية".

Table

| |التفاصيل|
|:--|:--|
|**السبب**|تحت `SERIALIZABLE` isolation، المعاملة A قريت بيانات، وبعدين المعاملة B عدّلت نفس البيانات وعملت commit. لما المعاملة A تحاول تكتب، Postgres بيلاقي إن لو سمح لها، النتيجة هتكون غير متسلسلة (non-serializable).|
|**الكشف**|Postgres بيكشف **تعارض منطقي** في ترتيب القراءة/الكتابة، مش تعارق قفل فعلي.|
|**مستوى العزل**|بيحصل فقط في **`SERIALIZABLE`** (أو `REPEATABLE READ` في بعض الحالات)|
|**الحل**|أعد تشغيل المعاملة — لكن ممكن تفشل تاني لو التنافس لسه موجود.|

**مثال (مشكلتك بالظبط):**

plain

```plain
Transaction A (Cron): SELECT MAX(sequence) FROM account_move WHERE journal_id = 1;
                    → لقى 858511
                    → Transaction B (User) بتحاول نفس الحاجة في نفس اللحظة
                    
Transaction B (User): SELECT MAX(sequence) FROM account_move WHERE journal_id = 1;
                    → Postgres بيقفل السجل عشان مايطلعش نفس الرقم
                    
Transaction A (Cron): تحاول تكتب الفاتورة الجديدة برقم 858512
                    → Postgres يرفض: "لو سمحتلك، النتيجة مش هتكون متسلسلة"
                    
Result: SERIALIZATION_FAILURE
```

---

## الجدول المقارن

Table

| |`DEADLOCK_DETECTED`|`SERIALIZATION_FAILURE`|
|:--|:--|:--|
|**النوع**|مشكلة **قفل** (Lock)|مشكلة **منطق** (Consistency)|
|**السبب**|دائرة انتظار (A ينتظر B، B ينتظر A)|قراءة قديمة + كتابة متأخرة تحت Serializable|
|**الكشف**|Postgres بيفحص الـ locks كل شوية|Postgres بيتتبع dependencies بين المعاملات|
|**العزل**|أي مستوى|SERIALIZABLE فقط|
|**الحل**|Retry مرة واحدة غالبًا كافي|ممكن يحتاج retry أكتر|
|**العلاقة بالمشكلة**|ممكن يحصل بس نادر|**ده اللي بيحصل عندك** — `_get_last_sequence()` تحت Serializable|

---

## ليه أودو بيمسك الاتنين معًا؟

Python

```python
CONCURRENCY_PGCODES = (
    errorcodes.LOCK_NOT_AVAILABLE,      # القفل مش متاح (مستني)
    errorcodes.SERIALIZATION_FAILURE,     # المشكلة بتاعتك
    errorcodes.DEADLOCK_DETECTED,        # اصطدام دائري
)
```

لأن الـ **3 أخطاء** كلهم نفس النتيجة العملية: "عملية تانية شغالة على نفس البيانات، جرّب تاني". فأودو بيعملهم **retry** بنفس الطريقة.

**مشكلتك بالتحديد:** هي `SERIALIZATION_FAILURE` — لأن أودو بيستخدم `SERIALIZABLE` isolation عشان يضمن أرقام فواتير متسلسلة بدون فجوات.

  
