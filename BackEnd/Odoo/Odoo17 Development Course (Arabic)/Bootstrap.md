فهو Framework للـ **Front-end / UI** يساعدك تعمل واجهات ويب بشكل أسرع ومنظمة.

يعني بدل ما تكتب CSS وJavaScript من الصفر عشان تعمل Button أو Form أو Grid، Bootstrap يوفر لك Components وCSS جاهزة.

### مثال بسيط

بدون Bootstrap:

```
<button class="my-button">Save</button>
```

وتحتاج تكتب CSS بنفسك:

```
.my-button {
    background: blue;
    color: white;
    padding: 10px 20px;
    border-radius: 5px;
}
```

مع Bootstrap:

```
<button class="btn btn-primary">
    Save
</button>
```

Bootstrap يعرف بالفعل معنى:

```
btn         → Button
btn-primary → الشكل الأساسي للـ Button
```

### Bootstrap يوفر حاجات مثل:

```
Bootstrap
│
├── Buttons
├── Forms
├── Tables
├── Cards
├── Modals
├── Navbar
├── Alerts
├── Grid System
└── Responsive Design
```

والـ **Responsive Design** مهم جدًا، لأنه يساعد نفس الـ UI يشتغل بشكل مناسب على:

```
Desktop
   ↓
Tablet
   ↓
Mobile
```

### علاقته بـ Odoo

وده غالبًا سبب إنك سمعت عنه أثناء تعلم Odoo.

Odoo يستخدم تقنيات Front-end خاصة به، ومن ضمن تاريخ Odoo وجود **Bootstrap** في الواجهة، بالإضافة إلى نظام الـ web framework الخاص بـ Odoo.

لكن كـ Odoo Developer، أنت مش محتاج تبدأ بدراسة Bootstrap بالكامل الآن.

الأهم بالنسبة لك حاليًا:

```
Python
   ↓
Odoo Models
   ↓
XML Views
   ↓
Actions
   ↓
Menus
   ↓
ORM
```

وبعد ما تثبت الأساسيات، تدخل في:

```
Odoo Web / JavaScript
        ↓
OWL
        ↓
QWeb
        ↓
Bootstrap / CSS
```

**يعني Bootstrap = أداة لتصميم وتنسيق واجهة المستخدم، وليس جزءًا من الـ Backend أو Odoo ORM.**