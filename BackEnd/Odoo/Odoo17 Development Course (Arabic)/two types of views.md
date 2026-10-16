```<odoo>

    <!-- Tree/List View: displays multiple property records -->
    <record id="real_estate_property_tree_view" model="ir.ui.view">

        <!-- View name and the model it displays -->
        <field name="name">real.estate.property.tree</field>
        <field name="model">real.estate.property</field>

        <!-- View Architecture: defines the structure of the list -->
        <field name="arch" type="xml">
            <tree string="Properties">
                <field name="name"/>
                <field name="description"/>
                <field name="expected_price"/>
                <field name="selling_price"/>
                <field name="state"/>
            </tree>
        </field>
    </record>


    <!-- Form View: displays and edits a single property -->
    <!-- The form view allows users to view and edit details of a single property record -->
    <record id="real_estate_property_form_view" model="ir.ui.view">

        <!-- View name and the model it displays -->
        <field name="name">real.estate.property.form</field>
        <field name="model">real.estate.property</field>

        <!-- View Architecture: defines the structure of the form -->
        <field name="arch" type="xml">
            <form string="Property">
                <sheet>
                    <group>
                        <field name="name"/>
                        <field name="description"/>
                        <field name="expected_price"/>
                        <field name="selling_price"/>
                    </group>
                </sheet>
            </form>
        </field>
    </record>


    <!-- Action: connects the menu to the model and its Views -->
    <record id="real_estate_property_action" model="ir.actions.act_window">

        <field name="name">Properties</field>
        <field name="res_model">real.estate.property</field>

        <!-- Open the List first, with Form available -->
        <field name="view_mode">tree,form</field>
    </record>


    <!-- Menu: executes the Action when clicked -->
            <!-- Place this menu under another menu -->
            <!-- Connect the menu to the Action -->
    <menuitem
        id="real_estate_menu_item"
        name="Real Estate"
        parent="real_estate_menu_properties"
        action="real_estate_property_action"
    />

</odoo>



ايه الفرق بين استخدام احدى هاتين
        <field name="arch" type="xml">
            <form string="Property">
                <sheet>
                    <group>
                    </group>
                </sheet>
            </form>
        </field>

او 
        <field name="arch" type="xml">
            <tree string="Properties">
            </tree>
        </field>

وبين استخدامهم مع بعض؟
```


الفرق الأساسي ببساطة هو أن **`<form>` و`<tree>` هما طريقتان مختلفتان لعرض نفس الـ Model**.

وأنت بالفعل تستخدم الاثنين معًا في الكود بتاعك، وده الطبيعي جدًا.

---

## 1. استخدام `<form>` فقط

```
<field name="arch" type="xml">
    <form string="Property">
        <sheet>
            <group>
                <field name="name"/>
                <field name="description"/>
                <field name="expected_price"/>
            </group>
        </sheet>
    </form>
</field>
```

ده اسمه **Form View**.

وظيفته عرض **Record واحد** بالتفصيل.

مثلًا عندك في database:

```
Properties

ID    Name              Price
1     Villa in Cairo    5,000,000
2     Apartment         2,000,000
3     Chalet            3,500,000
```

لو فتحت:

```
Villa in Cairo
```

الـ Form View ممكن يعرض:

```
┌─────────────────────────────┐
│ Property                    │
├─────────────────────────────┤
│ Name:            Villa      │
│ Description:     Large...   │
│ Expected Price:  5,000,000  │
│ Selling Price:   5,200,000  │
└─────────────────────────────┘
```

يعني:

```
Form View
   ↓
One Record
   ↓
Detailed view/edit
```

---

# 2. استخدام `<tree>` فقط

```
<field name="arch" type="xml">
    <tree string="Properties">
        <field name="name"/>
        <field name="expected_price"/>
        <field name="selling_price"/>
    </tree>
</field>
```

ده اسمه **Tree View / List View**.

وظيفته عرض **مجموعة Records** في جدول.

مثلاً:

```
┌──────────────────┬───────────────┬──────────────┐
│ Name             │ Expected      │ Selling      │
├──────────────────┼───────────────┼──────────────┤
│ Villa Cairo      │ 5,000,000     │ 5,200,000    │
│ Apartment Giza   │ 2,000,000     │ 2,100,000    │
│ Chalet Sokhna    │ 3,500,000     │ 3,600,000    │
└──────────────────┴───────────────┴──────────────┘
```

يعني:

```
Tree/List View
      ↓
Many Records
      ↓
Quick overview
```

---

# 3. طيب ليه بنستخدم الاثنين مع بعض؟

هنا النقطة المهمة جدًا.

أنت عندك:

```
<record id="real_estate_property_tree_view" model="ir.ui.view">
```

ده View للـ List.

وعندك:

```
<record id="real_estate_property_form_view" model="ir.ui.view">
```

ده View للـ Form.

وبعدين عندك:

```
<record id="real_estate_property_action" model="ir.actions.act_window">
    <field name="name">Properties</field>
    <field name="res_model">real.estate.property</field>
    <field name="view_mode">tree,form</field>
</record>
```

السطر ده هو اللي **بيربط الاثنين مع بعض**:

```
Action
  │
  │ view_mode = tree,form
  │
  ├───────────────┐
  ▼               ▼
Tree View       Form View
  │               │
Many Records     One Record
```

---

# 4. ماذا يحدث عندما تضغط Properties؟

أنت عندك:

```
Real Estate
└── Properties
```

وتضغط `Properties`.

الـ Menu يشغل:

```
real_estate_property_action
```

والـ Action يقول:

```
<field name="res_model">real.estate.property</field>
<field name="view_mode">tree,form</field>
```

أي:

> افتح Model `real.estate.property` باستخدام List ثم Form.

فتشاهد أولًا:

```
Properties
────────────────────────────────────
Name             Expected Price
Villa Cairo      5,000,000
Apartment        2,000,000
Chalet           3,500,000
```

وده الـ **Tree/List View**.

---

بعد ذلك تضغط على:

```
Villa Cairo
```

Odoo ينتقل إلى:

```
Form View
```

فتشاهد التفاصيل:

```
Property

Name:
Villa Cairo

Description:
Large villa...

Expected Price:
5,000,000

Selling Price:
5,200,000
```

---

# الصورة الكبيرة

احفظ العلاقة دي، لأنها من أهم الحاجات في Odoo:

```
                         ┌──────────────────┐
                         │      Menu        │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │     Action       │
                         │                  │
                         │ res_model       │
                         │ view_mode       │
                         └────────┬─────────┘
                                  │
                         real.estate.property
                                  │
                     ┌────────────┴────────────┐
                     ▼                         ▼
              ┌──────────────┐          ┌──────────────┐
              │ Tree/List    │          │ Form         │
              │ View         │          │ View         │
              └──────────────┘          └──────────────┘
                     │                         │
                     ▼                         ▼
                Many Records              One Record
```

### وبالتالي:

**`<tree>` لا يغني عن `<form>`، و`<form>` لا يغني عن `<tree>`.**

هما View types مختلفة لنفس الـ Model.

والـ Action:

```
<field name="view_mode">tree,form</field>
```

هو اللي بيقول لـ Odoo:

> ابدأ بالـ Tree، ولما المستخدم يختار Record، افتح الـ Form.

---

### ملاحظة أخيرة مهمة

الـ:

```
<field name="arch" type="xml">
```

مش هو اللي بيحدد هل ده List ولا Form.

اللي بيحدد نوع الـ View هنا هو الـ root element الموجود **داخل `arch`**:

```
<arch>
    <tree>...</tree>
</arch>
```

→ Tree/List View

أو:

```
<arch>
    <form>...</form>
</arch>
```

→ Form View.

يعني ممكن تحفظها كده:

```
arch
 │
 ├── tree  → كيف أعرض مجموعة Records؟
 │
 └── form  → كيف أعرض Record واحد؟
```

وده بالضبط سبب إنك كتبت **View record منفصل لكل واحد** في الـ XML بتاعك.