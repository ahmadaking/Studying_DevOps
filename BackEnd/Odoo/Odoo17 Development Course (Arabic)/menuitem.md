```
<odoo>
    <menuitem id="real_estate_menu_root" name="Real Estate" />
    <menuitem id="real_estate_menu_properties" name="Properties" parent="real_estate_menu_root"/>
</odoo>

ايه الفرق بين كل سطر
```

آه، خلينا **ننسى الـ Views والـ Models مؤقتًا** ونركز على الكود ده فقط:

```
<odoo>
    <menuitem id="real_estate_menu_root" name="Real Estate" />
    <menuitem id="real_estate_menu_properties" name="Properties" parent="real_estate_menu_root"/>
</odoo>
```

فيه هنا **3 أنواع مختلفة من السطور/العناصر**.

---

## 1. `<odoo>`

```
<odoo>
```

ده **Container / Wrapper**.

يعني بيقول لـ Odoo:

> "الـ XML اللي جوايا ده Odoo data."

هو **مش Menu**.

ومش بيظهر للمستخدم.

ومش بيعمل شاشة.

هو فقط بيحتوي على الـ XML definitions اللي Odoo هيقرأها.

لذلك:

```
<odoo>

    ...

</odoo>
```

فكر فيها كأنها:

```
Odoo XML File
└── definitions
```

---

# 2. أول `<menuitem>`

```
<menuitem
    id="real_estate_menu_root"
    name="Real Estate"
/>
```

ده بقى **Menu حقيقية**.

يعني Odoo هيضيف Menu للمستخدم اسمها:

```
Real Estate
```

### `id`

```
id="real_estate_menu_root"
```

ده **المعرف الداخلي** للـ Menu.

مش اللي المستخدم بيشوفه.

يعني:

```
id
↓
لـ Odoo
```

مثلاً Odoo يقدر بعدين يقول:

```
parent="real_estate_menu_root"
```

---

### `name`

```
name="Real Estate"
```

ده **النص اللي المستخدم هيشوفه**.

يعني:

```
Odoo internal ID:
real_estate_menu_root

User sees:
Real Estate
```

---

### طيب ليه اسمها `root`؟

لأنها **مش تحت Menu تانية**.

لاحظ إنها لا تحتوي:

```
parent="..."
```

فهي Menu رئيسية.

تصورها:

```
Real Estate
```

---

# 3. ثاني `<menuitem>`

```
<menuitem
    id="real_estate_menu_properties"
    name="Properties"
    parent="real_estate_menu_root"
/>
```

ده أيضًا **Menu**.

لكن مختلفة عن الأولى في نقطة مهمة جدًا:

عندها:

```
parent="real_estate_menu_root"
```

يعني:

> اجعل هذه الـ Menu ابنة للـ Menu التي ID بتاعها `real_estate_menu_root`.

وبالتالي:

```
Real Estate
└── Properties
```

---

# خلينا نقارن السطرين جنب بعض

### الأول:

```
<menuitem
    id="real_estate_menu_root"
    name="Real Estate"
/>
```

معناه:

```
أنشئ Menu
│
├── ID = real_estate_menu_root
│
├── الاسم الظاهر = Real Estate
│
└── ليس لها Parent
```

فتصبح:

```
Real Estate
```

---

### الثاني:

```
<menuitem
    id="real_estate_menu_properties"
    name="Properties"
    parent="real_estate_menu_root"
/>
```

معناه:

```
أنشئ Menu
│
├── ID = real_estate_menu_properties
│
├── الاسم الظاهر = Properties
│
└── Parent =
    real_estate_menu_root
```

وبما أن:

```
real_estate_menu_root
        ↓
    Real Estate
```

فهي تصبح:

```
Real Estate
    └── Properties
```

---

# طيب إيه الفرق بين `id` و `name` و `parent`؟

دي أهم حاجة تحفظها:

|Attribute|وظيفته|
|---|---|
|`id`|اسم/معرف داخلي تستخدمه أنت وOdoo للإشارة للعنصر|
|`name`|الاسم الذي يظهر للمستخدم|
|`parent`|يحدد الـ Menu الأب|

مثلاً:

```
<menuitem
    id="abc"
    name="Properties"
    parent="xyz"
/>
```

تقرأها:

> اعمل Menu اسمها **Properties**، معرفها الداخلي **abc**، وحطها تحت الـ Menu اللي معرفها **xyz**.

---

# والأهم: `parent` لا يعني Model

دي نقطة مهمة جدًا لأننا كنا بنتكلم عن `model` قبل كده.

هنا:

```
parent="real_estate_menu_root"
```

لا تعني:

> اربطها بـ Model.

ولا تعني:

> افتح View.

هي فقط تعني:

> **دي القائمة الابنة للقائمة دي.**

---

# إذن الكود كله

```
<odoo>

    <!-- Menu رئيسية -->
    <menuitem
        id="real_estate_menu_root"
        name="Real Estate"
    />

    <!-- Menu داخل Real Estate -->
    <menuitem
        id="real_estate_menu_properties"
        name="Properties"
        parent="real_estate_menu_root"
    />

</odoo>
```

ينتج فقط:

```
Real Estate
└── Properties
```

**ولا يوجد هنا Model ولا View ولا Action.**

ولو ضغطت على `Properties` بالشكل الحالي، **مش بالضرورة تفتح لك شاشة بيانات**؛ لأنك لم تربطها بـ `action`.

يعني حاليًا أنت بنيت فقط **هيكل الـ Menu**.

**ممكن تكون كل القوائم بلا اب** . لكن خلينا نفرّق بين حاجتين:

### Menu بدون `parent`

```
<menuitem id="menu_real_estate" name="Real Estate"/>
<menuitem id="menu_sales" name="Sales"/>
<menuitem id="menu_hr" name="HR"/>
```

كل واحدة ليس لها `parent`، وبالتالي كلها **Menus رئيسية (Root Menus)**:

```
Real Estate

Sales

HR
```

---

### Menu لها `parent`

```
<menuitem id="menu_real_estate" name="Real Estate"/>

<menuitem
    id="menu_properties"
    name="Properties"
    parent="menu_real_estate"
/>
```

النتيجة:

```
Real Estate
└── Properties
```

---

### إذن `parent` اختياري؟

**نعم.**

لو لم تكتب:

```
parent="..."
```

فالـ Menu ليس لها Parent.

لكن في التطبيقات الحقيقية، غالبًا تعمل **hierarchy** بدل ما تعمل عشرات الـ Root Menus.

مثلاً:

```
Real Estate
├── Properties
├── Property Types
├── Property Tags
└── Settings
    ├── Property Types
    └── Property Stages

Sales
├── Quotations
└── Orders

Configuration
├── Users
└── Settings
```

فالـ `parent` ببساطة هو اللي بيبني **الشجرة (Menu hierarchy)**.

**ملحوظة مهمة:** الـ `parent` هنا يشير إلى **Menu ID**، وليس إلى `model` أو `view`.