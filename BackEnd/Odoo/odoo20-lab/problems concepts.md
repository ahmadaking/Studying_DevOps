# 1. model not appears and need terminal upgrade

> **Registry = Python runtime knowledge**
> 
> **`ir.model` = Database metadata about models**

خلينا نفصلهم.

---

## 1. الـ Registry

الـ **Registry** هو structure موجود في **ذاكرة Odoo process**.

لما Odoo يبدأ، يقرأ الـaddons والـPython classes ويعمل منها model registry.

مثلاً عندك:

```
class HospitalPatient(models.Model):
    _name = "hospital.patient"

    name = fields.Char()
```

أثناء تحميل الـmodule، Odoo يسجل الـmodel في الـRegistry.

لذلك:

```
env["hospital.patient"]
```

اشتغل عندك، وكان يرجع:

```
hospital.patient()
```

لأن:

```
hospital.patient
       ↓
    Registry
       ↓
 Python model class
```

### الـRegistry يعرف حاجات مثل:

```
hospital.patient
├── _name
├── _description
├── _fields
├── _inherit
├── methods
├── constraints
├── ORM behavior
└── Python class
```

يعني هو **المصدر الذي يستخدمه ORM أثناء تشغيل Odoo**.

---

# 2. `ir.model`

`ir.model` مختلف.

هو **Model عادي موجود داخل Database**.

يعني عندك جدول مرتبط بـ:

```
ir.model
```

وفيه records تصف الـmodels الموجودة في Odoo.

مثلاً record ممكن يكون:

```
id:   123
name: Patient Master
model: hospital.patient
```

تقدر تشوفه بـ:

```
env["ir.model"].search([
    ("model", "=", "hospital.patient")
])
```

أو:

```
env["ir.model"].search([
    ("model", "=", "hospital.patient")
]).read()
```

فالعلاقة هنا:

```
Database
└── ir.model
      └── hospital.patient
```

---

# 3. الفرق الجوهري

تخيل عندك شركة وعندها موظف.

### Registry

زي **الموظف الموجود فعليًا في المكتب**:

```
Python class
     ↓
loaded in memory
     ↓
Registry
```

Odoo يقدر يقول:

> أنا عندي `hospital.patient` وأعرف methods والfields بتاعته.

---

### `ir.model`

زي **ملف الموظف في HR database**:

```
Database
    ↓
ir.model
    ↓
hospital.patient
```

بيحتوي على metadata عن الـmodel.

---

# 4. وده يفسر الحالة الغريبة اللي حصلت معاك

أنت وصلت لحالة:

```
Registry
    ↓
hospital.patient موجود ✅
```

لكن:

```
ir.model
    ↓
hospital.patient غير موجود ❌
```

يعني Odoo أثناء التشغيل كان **يعرف الـPython model**، لكن الـdatabase metadata لم تكن متزامنة معه.

وده يفسر بالضبط ليه:

```
env["hospital.patient"]
```

اشتغل.

بينما:

```
env["ir.model"].search([
    ("model", "=", "hospital.patient")
])
```

رجع:

```
[]
```

ثم لما عملت:

```
module.button_immediate_upgrade()
```

حصل synchronization/update للـmodule، فظهر record في `ir.model`.

---

# 5. لكن فيه نقطة أعمق

لا تفكر في `ir.model` على أنه **الـsource of truth للـPython models**.

في حالة الـORM:

```
Python Code
     ↓
Model Classes
     ↓
Registry
     ↓
ORM
```

أما:

```
Python Models
     ↓
Module Loading / Initialization / Upgrade
     ↓
Database Metadata
     ↓
ir.model
```

يعني `ir.model` **metadata generated/maintained as part of module loading**، وليس هو الذي يجعل الـPython class موجودة.

---

# 6. مثال عملي

لو كتبت:

```
class HospitalPatient(models.Model):
    _name = "hospital.patient"

    name = fields.Char()
```

ثم شغلت Odoo والـmodule اتloaded:

```
env["hospital.patient"]
```

ممكن يشتغل.

لكن لو الـmodule لم يتم upgrade بشكل صحيح، ممكن تجد:

```
env["ir.model"].search([
    ("model", "=", "hospital.patient")
])
```

فارغ.

---

# 7. والـfields نفس الفكرة تقريبًا

عندك Python:

```
name = fields.Char()
date_ofbirth = fields.Date()
```

الـRegistry يعرف:

```
env["hospital.patient"]._fields
```

وتقدر تعمل:

```
env["hospital.patient"]._fields.keys()
```

وتشوف fields مثل:

```
id
create_uid
create_date
write_uid
write_date
name
date_ofbirth
```

لكن database عندها أيضًا metadata عن الـfields من خلال:

```
ir.model.fields
```

فتقدر تعمل:

```
env["ir.model.fields"].search([
    ("model", "=", "hospital.patient")
])
```

---

# 8. الصورة الكبيرة

احفظ الـarchitecture دي:

```
                 Odoo Source Code
                       │
                       ▼
              Python Model Classes
                       │
                       ▼
                 ┌──────────┐
                 │ Registry │
                 └──────────┘
                       │
                       ▼
                     ORM
                       │
          ┌────────────┴────────────┐
          ▼                         ▼
     PostgreSQL                ir.model
     actual data                metadata
          │                         │
          │                    ir.model.fields
          │
          ▼
   hospital_patient
```

### باختصار شديد:

||Registry|`ir.model`|
|---|---|---|
|مكانه|RAM|PostgreSQL|
|نوعه|Runtime structure|Odoo ORM model/DB metadata|
|المصدر الأساسي|Python code|Module loading/upgrade|
|يحتوي على|Classes, fields, methods|Model metadata|
|يستخدمه ORM؟|**نعم، مباشرة**|كـmetadata|
|`env["hospital.patient"]`|يعتمد عليه|لا يعتمد عليه مباشرة|
|يعيش بعد restart؟|❌|✅|
|يحتاج Upgrade؟|يُبنى أثناء loading|يحتاج synchronization عند تغييرات module|

**أهم جملة تحفظها:**

> **Registry tells Odoo "how this model behaves"; `ir.model` tells Odoo "this model exists as database metadata".**

وده كمان يفسر ليه **restart وupgrade مش نفس الحاجة** في Odoo.