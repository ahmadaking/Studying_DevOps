عندنا الكود:

```
<record id="estate_property_view_form" model="ir.ui.view">
    <field name="name">estate.property.form</field>
    <field name="model">estate.property</field>

    <field name="arch" type="xml">
        <form>
            <sheet>
                <group>
                    <field name="name"/>
                    <field name="expected_price"/>
                    <field name="bedrooms"/>
                </group>
            </sheet>
        </form>
    </field>
</record>
```

## أولاً: الصورة الكبيرة

الكود ده معناه ببساطة:

> **يا Odoo، أنا عايز أعمل View لشاشة الـ Property، والشاشة دي هتعرض بيانات Model اسمه `estate.property`، وشكل الشاشة هيكون بالشكل الـ XML اللي أنا كاتبه.**

يعني عندنا 3 مستويات:

```
Odoo
 │
 └── View
      │
      ├── معلومات عن الـ View
      │
      └── Architecture
           │
           └── XML يحدد شكل الشاشة
```

خلينا نفكها واحدة واحدة.

---

# 1. `<record>`

```
<record id="estate_property_view_form" model="ir.ui.view">
```

ده أهم سطر نبدأ منه.

أنت بتقول لـ Odoo:

> **اعمل Record جديد في Model اسمه `ir.ui.view`.**

يعني `ir.ui.view` هو **Model خاص بالـ Views داخل Odoo**.

زي ما أنت ممكن يكون عندك:

```
estate.property
```

ده Model يمثل العقارات.

Odoo عنده Model آخر:

```
ir.ui.view
```

وده يمثل **الـ Views نفسها**.

إذن:

```
estate.property
    ↓
يمثل Property

ir.ui.view
    ↓
يمثل View
```

---

# 2. `id`

في نفس السطر:

```
<record id="estate_property_view_form" model="ir.ui.view">
```

عندك:

```
id="estate_property_view_form"
```

ده **External ID / XML ID** للـ Record اللي أنت بتنشئه.

يعني أنت بتقول:

> هدي الـ View دي اسم/معرف أقدر أشاور عليها بيه بعدين.

مثلاً بعدين ممكن تقول:

```
<field name="inherit_id" ref="estate_property_view_form"/>
```

فتقول لـ Odoo:

> أنا عايز أعمل inheritance للـ View اللي الـ ID بتاعها `estate_property_view_form`.

---

# 3. `model="ir.ui.view"`

```
model="ir.ui.view"
```

دي معناها:

> الـ Record اللي أنا بعمله دلوقتي موجود في Model اسمه `ir.ui.view`.

يعني:

```
<record>
     │
     └── model="ir.ui.view"
              │
              ▼
        أنا بعمل View
```

---

# 4. أول `<field>`

بعد كده:

```
<field name="name">estate.property.form</field>
```

هنا إحنا **بنملأ Field اسمه `name` داخل Record الـ View**.

يعني `ir.ui.view` عنده Fields.

من ضمنها:

```
name
model
arch
```

وأنت بتحدد قيمتهم.

فالسطر:

```
<field name="name">estate.property.form</field>
```

معناه:

> قيمة الـ `name` الخاصة بالـ View دي هي `estate.property.form`.

**مهم:** ده اسم الـ View داخل Odoo، وليس اسم الـ Model.

---

# 5. السطر التالي

```
<field name="model">estate.property</field>
```

هنا نقطة مهمة جدًا.

أنت بتقول:

> الـ View دي مرتبطة بالـ Model `estate.property`.

يعني:

```
View
 │
 └── model = estate.property
```

بمعنى أن الـ View دي ستعرض بيانات:

```
estate.property
```

مثلاً الـ Model ممكن يكون عنده:

```
class EstateProperty(models.Model):
    _name = "estate.property"

    name = fields.Char()
    expected_price = fields.Float()
    bedrooms = fields.Integer()
```

إذن الـ View تعرف:

```
أنا بتعامل مع:
estate.property

والـ Model ده عنده:
├── name
├── expected_price
└── bedrooms
```

---

# 6. طيب إيه `arch`؟

وصلنا لأهم جزء:

```
<field name="arch" type="xml">
```

ركز هنا.

إحنا ما زلنا داخل:

```
<record model="ir.ui.view">
```

و`ir.ui.view` عنده Field اسمه:

```
arch
```

والـ `arch` اختصار **Architecture**.

يعني:

> **الـ XML الذي يصف شكل الـ View.**

لذلك:

```
<field name="arch" type="xml">
```

معناها:

> قيمة الـ `arch` لهذا الـ View هي الـ XML الموجود بالداخل.

فكل اللي جاي بعده:

```
<form>
    ...
</form>
```

هو **View Architecture**.

---

# 7. `<form>`

داخل الـ `arch` عندنا:

```
<form>
```

ده مش Field في `ir.ui.view`.

ده جزء من **Architecture**.

وهو بيقول لـ Odoo:

> الـ View دي من نوع **Form View**.

يعني الشاشة اللي المستخدم هيشوفها هي شاشة Form.

زي:

```
Property
────────────────────

Name:             Villa
Expected Price:   2,000,000
Bedrooms:         4
```

---

# 8. `<sheet>`

بعدها:

```
<sheet>
```

دي عنصر داخل الـ Form Architecture.

غالبًا بتستخدم لتنظيم محتوى الـ Form داخل شكل الـ sheet المعتاد في Odoo.

يعني:

```
<form>
   │
   └── <sheet>
```

فكر فيها كأنها:

> محتوى الصفحة الرئيسي.

---

# 9. `<group>`

بعدها:

```
<group>
```

ده عنصر Layout.

بيساعد Odoo في ترتيب الـ fields داخل الـ Form.

يعني:

```
<form>
  └── sheet
       └── group
```

---

# 10. `<field name="name"/>`

هنا بقى عندنا نوع مختلف من `field`.

```
<field name="name"/>
```

أنت هنا **مش بتحدد Field داخل `ir.ui.view`**.

أنت داخل الـ Architecture، وبتقول:

> اعرض Field اسمه `name` من الـ Model المرتبط بالـ View.

والـ Model هو:

```
<field name="model">estate.property</field>
```

إذن Odoo يفهم:

```
View
 │
 ├── Model = estate.property
 │
 └── Architecture
      │
      └── field name="name"
```

فيبحث داخل:

```
estate.property
```

عن Field اسمه:

```
name
```

ويعرضه.

---

# 11. نفس الكلام هنا

```
<field name="expected_price"/>
```

معناها:

> اعرض Field اسمه `expected_price` من Model `estate.property`.

وكذلك:

```
<field name="bedrooms"/>
```

تعني:

> اعرض Field اسمه `bedrooms`.

---

# الآن نجمع كل حاجة

الكود كله:

```
<record id="estate_property_view_form" model="ir.ui.view">

    <field name="name">
        estate.property.form
    </field>

    <field name="model">
        estate.property
    </field>

    <field name="arch" type="xml">

        <form>

            <sheet>

                <group>

                    <field name="name"/>
                    <field name="expected_price"/>
                    <field name="bedrooms"/>

                </group>

            </sheet>

        </form>

    </field>

</record>
```

اقرأه كأنه جملة عربية:

> يا Odoo، أنشئ Record في `ir.ui.view`، وخليه بالـ ID `estate_property_view_form`.
> 
> اسم الـ View هو `estate.property.form`.
> 
> والـ View دي مرتبطة بالـ Model `estate.property`.
> 
> والـ Architecture بتاعتها هي Form تحتوي على Sheet تحتوي على Group، والـ Group يعرض Fields اسمها `name` و`expected_price` و`bedrooms`.

---

# وهنا أهم حاجة: عندنا Field باسم `field` مرتين، وده غالبًا سبب اللخبطة

شوف:

### الأولى:

```
<field name="arch" type="xml">
```

دي **Field في Model `ir.ui.view`**.

يعني:

```
ir.ui.view
├── name
├── model
└── arch
```

---

### أما دي:

```
<field name="name"/>
```

فدي **داخل الـ Architecture**.

وهي معناها:

> اعرض Field `name` الموجود في Model `estate.property`.

---

إذن نفس كلمة:

```
<field>
```

لكن السياق مختلف تمامًا.

### خارج الـ Architecture:

```
<field name="model">estate.property</field>
```

ده Field من:

```
ir.ui.view
```

### داخل الـ Architecture:

```
<field name="name"/>
```

ده Field من:

```
estate.property
```

ودي **نقطة مهمة جدًا جدًا**.

---

# ارسمها في دماغك كده

```
ir.ui.view
│
│  name
│  └── estate.property.form
│
│  model
│  └── estate.property
│
│  arch
│  │
│  └── XML Architecture
│       │
│       └── <form>
│            │
│            └── <sheet>
│                 │
│                 └── <group>
│                      │
│                      ├── <field name="name"/>
│                      ├── <field name="expected_price"/>
│                      └── <field name="bedrooms"/>
│
└────────────────────────────────────
```

**بالتالي أهم علاقة في الموضوع كله:**

```
ir.ui.view
    │
    ├── model ───────────────► estate.property
    │
    └── arch
         │
         └── <form>
              │
              └── <field name="name"/>
                            │
                            ▼
                     estate.property.name
```

وده هو الأساس اللي بعده هنفهم منه **`inherit_id` ثم `xpath` ثم `position`**. لكن ما ندخلش فيهم دلوقتي؛ لو ثبتت الصورة دي في دماغك، الـ View Inheritance هيبقى أسهل بكتير.


---
---
---

تمام. بما إن الصورة الأساسية ثبتت، نطلع **خطوة واحدة بس**: إزاي Odoo بيستخدم الـ View دي، وبعدها ندخل على الـ **inheritance** بهدوء.

## 1. إحنا عملنا View، لكن المستخدم هيشوفها إزاي؟

عندنا:

```
<record id="estate_property_view_form" model="ir.ui.view">
    <field name="name">estate.property.form</field>
    <field name="model">estate.property</field>

    <field name="arch" type="xml">
        <form>
            <sheet>
                <group>
                    <field name="name"/>
                    <field name="expected_price"/>
                    <field name="bedrooms"/>
                </group>
            </sheet>
        </form>
    </field>
</record>
```

إحنا قلنا:

```
أنا عندي Model اسمه estate.property
              ↓
وعندي View تعرض بياناته
```

لكن لسه فيه سؤال:

> **إزاي Odoo يعرف إمتى يفتح الـ View دي؟**

هنا يدخل مفهوم اسمه **Action**.

---

# 2. الـ Action

الـ Action بيقول لـ Odoo:

> لما المستخدم يطلب فتح الـ Properties، افتح الـ Model ده باستخدام الـ Views المناسبة.

مثلاً:

```
<record id="estate_property_action" model="ir.actions.act_window">
    <field name="name">Properties</field>
    <field name="res_model">estate.property</field>
    <field name="view_mode">list,form</field>
</record>
```

لاحظ إننا عملنا Record جديد، لكن المرة دي:

```
model="ir.actions.act_window"
```

مش:

```
model="ir.ui.view"
```

يعني:

```
ir.ui.view
    = View

ir.actions.act_window
    = Action
```

---

# 3. العلاقة بينهم

دلوقتي عندنا:

```
Action
  │
  │ res_model
  ▼
estate.property
```

وعندنا:

```
View
  │
  │ model
  ▼
estate.property
```

يعني الاتنين مربوطين بنفس الـ Model:

```
                 estate.property
                 ▲           ▲
                 │           │
              Action        View
```

---

# 4. طيب المستخدم هيوصل للـ Action إزاي؟

عن طريق الـ **Menu** اللي أنت سألت عنه في البداية.

مثلاً:

```
<menuitem id="real_estate_menu_root"
          name="Real Estate"/>

<menuitem id="real_estate_menu_properties"
          name="Properties"
          parent="real_estate_menu_root"
          action="estate_property_action"/>
```

لاحظ آخر سطر:

```
action="estate_property_action"
```

هنا الـ Menu بتقول:

> لما المستخدم يضغط عليا، شغّل الـ Action ده.

---

# 5. أصبحت عندنا السلسلة الكاملة

```
User
 │
 │ يضغط
 ▼
Menu
 │
 │ action
 ▼
Action
 │
 │ res_model
 ▼
estate.property
 │
 │ view
 ▼
Form View
 │
 │ architecture
 ▼
<form>
   <sheet>
      <group>
         <field name="name"/>
         <field name="expected_price"/>
         <field name="bedrooms"/>
      </group>
   </sheet>
</form>
```

وده مهم جدًا.

لأنك قبل كده كنت شايف كل حاجة منفصلة:

```
Menu
View
Model
Action
XML
```

لكن هي في الحقيقة سلسلة واحدة.

---

# 6. دلوقتي نروح للـ View Inheritance

افترض إن الـ View الأصلية بتاعتنا هي:

```
<form>
    <sheet>
        <group>
            <field name="name"/>
            <field name="expected_price"/>
            <field name="bedrooms"/>
        </group>
    </sheet>
</form>
```

وأنت عملت Module جديد.

وعايز تضيف:

```
Selling Price
```

بعد:

```
Expected Price
```

هل ننسخ الـ View كلها؟

**لا.**

Odoo عنده مفهوم:

> **View Inheritance**

يعني:

> خد View موجودة بالفعل، وعدّل جزء صغير منها.

---

# 7. نعمل View جديدة

مثلاً:

```
<record id="estate_property_view_form_inherit" model="ir.ui.view">

    <field name="name">estate.property.form.inherit</field>

    <field name="model">estate.property</field>

    <field name="inherit_id" ref="estate_property_view_form"/>

    <field name="arch" type="xml">

        <field name="expected_price" position="after">
            <field name="selling_price"/>
        </field>

    </field>

</record>
```

ركز على السطر الجديد:

```
<field name="inherit_id" ref="estate_property_view_form"/>
```

---

# 8. يعني إيه `inherit_id`؟

معناه:

> **الـ View الجديدة دي مبنية على View موجودة بالفعل.**

يعني:

```
Original View
estate_property_view_form
        │
        │ inherit
        ▼
New View
estate_property_view_form_inherit
```

لاحظ الفرق:

### قبل:

```
<field name="model">estate.property</field>
```

ده بيقول:

> الـ View بتتعامل مع Model اسمه `estate.property`.

### الآن:

```
<field name="inherit_id" ref="estate_property_view_form"/>
```

ده بيقول:

> الـ View دي **تورث View أخرى**.

---

# 9. طيب إيه اللي بيحصل في الـ `arch` الجديدة؟

عندنا:

```
<field name="arch" type="xml">

    <field name="expected_price" position="after">
        <field name="selling_price"/>
    </field>

</field>
```

هنا الـ XML **مش View كاملة**.

يعني مش بنكتب:

```
<form>
    <sheet>
        ...
    </sheet>
</form>
```

ليه؟

لأننا مش بنبني Form من الصفر.

إحنا بنقول:

> روح للـ Parent View وابحث عن `expected_price`، واعمل عليه تعديل.

---

# 10. `position="after"`

السطر:

```
<field name="expected_price" position="after">
```

معناه:

> لما تلاقي:

```
<field name="expected_price"/>
```

حط المحتوى بتاعي **بعده**.

واللي هنضيفه هو:

```
<field name="selling_price"/>
```

إذن:

### قبل inheritance:

```
name
expected_price
bedrooms
```

### بعد inheritance:

```
name
expected_price
selling_price
bedrooms
```

---

# 11. وهنا يظهر مفهوم XPath

ممكن بدل:

```
<field name="expected_price" position="after">
    <field name="selling_price"/>
</field>
```

نكتب:

```
<xpath expr="//field[@name='expected_price']" position="after">
    <field name="selling_price"/>
</xpath>
```

الاتنين هنا بيعملوا نفس الفكرة.

الـ XPath ببساطة بيقول:

> **إزاي أقول لـ Odoo العنصر اللي أنا عايز أعدله؟**

---

# 12. إذن وصلنا للصورة دي

```
                    Model
               estate.property
                     ▲
                     │
          ┌──────────┴──────────┐
          │                     │
     Original View         Inherited View
          │                     │
          │                     │
          ▼                     ▼
   Architecture            inherit_id
          │                     │
          │                     ▼
          │              "عدّل الأصل"
          │
          ▼
       <form>
          │
          └── expected_price
```

والـ Inherited View تقول:

```
"يا Odoo،

أنا عايز أستخدم الـ View الأصلية دي:

estate_property_view_form

وروح جوه الـ Architecture بتاعتها،

دور على:

expected_price

وحط بعده:

selling_price"
```

---

## احفظ الأربع كلمات دول فقط دلوقتي

```
Model
  ↓
البيانات نفسها

View
  ↓
شكل عرض البيانات

Action
  ↓
يفتح الـ Model باستخدام Views

Menu
  ↓
يوصل المستخدم للـ Action
```

وبعدهم:

```
inherit_id
  ↓
أنا مش هعمل View من الصفر،
أنا هعدل View موجودة

xpath
  ↓
هحدد العنصر اللي عايز أعدله

position
  ↓
هقول أعمل فيه إيه:
before / after / inside / replace / attributes
```

**لو فهمت السلسلة دي، فأنت فعليًا فهمت أساس الـ Odoo XML Views.**