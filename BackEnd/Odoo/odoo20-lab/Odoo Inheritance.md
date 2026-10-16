


في Odoo فيه 3 أنواع أساسية من Model Inheritance لازم تفهمهم كويس، لأنهم من أهم موضوعات إنترفيو Odoo Developer:

1. Classical Inheritance باستخدام `_name` و`_inherit`.
2. Extension Inheritance باستخدام `_inherit` فقط.
3. Delegation Inheritance باستخدام `_inherits`.
    

خلينا نشرحهم بأمثلة عملية من Odoo 17/18/20.

## 1. Extension Inheritance — تعديل موديل موجود

ده من أكثر الأنواع اللي هتستخدمها في شغل Odoo اليومي.

بتستخدم `_inherit` من غير `_name` علشان توسّع موديل موجود، وتضيف له Fields أو Methods أو تعدّل سلوك دواله.

مثال: عايز تضيف `property_code` لموديل `res.partner` الموجود أصلًا في Odoo.

Extension

الكود

```
from odoo import models, fields

class ResPartner(models.Model):
    _inherit = "res.partner"

    property_code = fields.Char(
        string="Property Code"
    )
```

النتيجة

- مش بتنشئ Model جديد.
    
- بتضيف Field للموديل الموجود `res.partner`.
    
- بتقدر كمان تضيف Methods أو تعمل Override لدوال موجودة.
    
- السجلات الموجودة تفضل تابعة لنفس الموديل.
    

مثال على تعديل Method موجودة:

```
from odoo import models

class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        result = super().action_confirm()
        # Add custom logic after confirmation
        return result
```

هنا بننفّذ السلوك الأصلي الأول باستخدام `super()`، وبعده بنضيف سلوكنا الخاص.

ملحوظة: ترتيب `super()` بيتحدد حسب المنطق المطلوب؛ أحيانًا تحتاج تنفّذ كودك قبل استدعاء الدالة الأصلية.

## 2. Classical Inheritance — إنشاء Model جديد اعتمادًا على Model موجود

هنا بتستخدم `_name` و`_inherit` مع بعض.

بتنشئ موديل جديد يرث الـ Fields والـ Methods من موديل موجود، لكن بيكون له هوية مستقلة وبياناته الخاصة.

مثال: عندك موديل `real.estate.property` وعايز تعمل موديل جديد للعقارات المؤجرة، يستفيد من خصائص العقار الأساسية.

```
from odoo import models, fields

class RentalProperty(models.Model):
    _name = "rental.property"
    _inherit = "real.estate.property"
    _description = "Rental Property"

    monthly_rent = fields.Float(
        string="Monthly Rent"
    )
```

النتيجة:

- عندك Model جديد اسمه `rental.property`.
    
- بيرث الـ Fields والـ Methods من `real.estate.property`.
    
- بيكون له سجلاته المستقلة عن سجلات الموديل الأصلي.
    
- لو الموديل الأصلي بيستخدم جدول PostgreSQL عادي، فالموديل الجديد عادةً بيكون له جدول مستقل أيضًا.
    

يعني إنشاء `rental.property` مش معناه إنك بتحوّل سجلًا موجودًا في `real.estate.property` إلى سجل إيجار؛ دي سجلات مستقلة.

الفرق الأساسي

- `_inherit` فقط: وسّع الموديل الموجود.
    
- `_name` + `_inherit`: أنشئ موديل جديد يرث من موديل موجود.
    

## 3. Delegation Inheritance — الوراثة بالتفويض

هنا بتستخدم `_inherits` بالجمع، وبتربط الموديل الجديد بموديل آخر عن طريق `Many2one`.

مثال: عندك `real.estate.property` وعايز تعمل موديل `property.inspection` يحتفظ ببيانات المعاينة، وفي نفس الوقت يستفيد من بيانات العقار المرتبط به.

```
from odoo import models, fields

class PropertyInspection(models.Model):
    _name = "property.inspection"
    _description = "Property Inspection"

    _inherits = {
        "real.estate.property": "property_id"
    }

    property_id = fields.Many2one(
        "real.estate.property",
        required=True,
        ondelete="cascade",
    )

    inspection_date = fields.Date()
    inspection_notes = fields.Text()
```

إيه اللي بيحصل؟

- `property.inspection` موديل مستقل.
    
- بيانات العقار الأساسية تفضل محفوظة في موديل `real.estate.property`.
    
- تقدر تتعامل مع الـ Fields الموروثة من خلال سجل المعاينة، مثل `inspection.name`، إذا كان `name` موجودًا في الموديل الأب.
    
- حقل `property_id` بيربط سجل المعاينة بسجل العقار.
    

في النوع ده، Odoo بيستخدم Delegation للوصول إلى حقول الموديل المرتبط. الحقول مش بتتنقل فعليًا إلى جدول `property.inspection`.

ملحوظة مهمة: `_inherits` لا يورّث الـ Methods بنفس طريقة `_inherit`، والتركيز الأساسي فيه على إتاحة الحقول من خلال الموديل المرتبط.

## مقارنة سريعة بين الأنواع الثلاثة

|الخاصية|Extension|Classical|Delegation|
|---|---|---|---|
|الصيغة|`_inherit`|`_name` + `_inherit`|`_inherits`|
|Model جديد؟|لا|نعم|نعم|
|مشاركة Fields|توسعة نفس الموديل|وراثة Fields وMethods|إتاحة Fields من موديل مرتبط|
|مشاركة جدول قاعدة البيانات|نفس الموديل|عادةً جدول مستقل|جداول منفصلة مرتبطة|
|الاستخدام الشائع|تخصيص موديلات Odoo|إنشاء موديل متخصص يرث من آخر|تركيب موديل من بيانات موديل آخر|

## 4. اختبر فهمك

السؤال الأول

عايز تضيف حقل `national_id` إلى `res.partner` من غير ما تنشئ Model جديد. تختار إيه؟

`_name` + `_inherit`

`_inherit` فقط

`_inherits`

السؤال الثاني

عايز تنشئ `rental.property` كموديل جديد يرث Fields وMethods من `real.estate.property`. تختار إيه؟

`_inherit` فقط

`_inherits`

`_name` + `_inherit`

السؤال الثالث

عايز موديل معاينة يحتفظ ببياناته، ويرتبط بسجل عقار موجود ويتيح حقوله من خلال العلاقة. تختار إيه؟

`_inherits`

`_inherit` فقط

`_name` + `_inherit`

نصيحتي للإنترفيو: احفظ الفرق بين الصيغ الثلاث، لكن الأهم إنك تقدر تطبّقها عمليًا. ركّز خصوصًا على `_inherit` مع `super()`، لأنك هتقابله كثيرًا لما تخصّص موديلات Odoo الجاهزة.