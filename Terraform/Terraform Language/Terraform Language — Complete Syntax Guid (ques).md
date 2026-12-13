
>[!question]

# **هل ممكن أعمل Variable من نوع Object أو Tuple؟**

أيوه طبعًا. الأنواع دي مدعومة، وبتستخدم كتير في تنظيم الـ Configuration.

الفرق الأساسي:

- `object`: مجموعة Attributes، وكل Attribute له اسم ونوع بيانات محدد.
    
- `tuple`: مجموعة عناصر مرتبة، وممكن كل عنصر يكون من نوع بيانات مختلف.
    

### **أولاً: Object**

تخيل إنك عايز تعمل Variable واحدة تحتوي على كل إعدادات الـ EC2 بدل ما تعمل Variable منفصلة لكل إعداد.

```
variable "instance_config" {
  description = "EC2 instance configuration"

  type = object({
    ami_id           = string
    instance_type    = string
    instance_count   = number
    enable_monitoring = bool
  })

  default = {
    ami_id            = "ami-123456789"
    instance_type     = "t3.micro"
    instance_count    = 2
    enable_monitoring = false
  }
}
```

لاحظ إننا عرفنا شكل الـ Object باستخدام `object({})`، وحددنا اسم ونوع كل Attribute.

**إزاي نستخدم القيم؟**

```
resource "aws_instance" "web_server" {
  count = var.instance_config.instance_count

  ami           = var.instance_config.ami_id
  instance_type = var.instance_config.instance_type
  monitoring    = var.instance_config.enable_monitoring
}
```

تقدر كمان تستخدم Bracket Notation:

```
var.instance_config["ami_id"]
```

**متى تستخدم Object؟**

لما يكون عندك مجموعة إعدادات مرتبطة ببعض، وعايز تجمعها في Variable واحدة.

مثال آخر:

```
variable "storage_config" {
  type = object({
    size = number
    type = string
    encrypted = bool
  })

  default = {
    size      = 20
    type      = "gp3"
    encrypted = true
  }
}
```

وبالتالي:

```
volume_size = var.storage_config.size
volume_type = var.storage_config.type
```

### **ثانيًا: Tuple**

الـ Tuple مختلفة؛ لأنها تعتمد على ترتيب العناصر، مش أسماء Attributes.

```
variable "instance_config" {
  type = tuple([
    string,
    string,
    number,
    bool
  ])

  default = [
    "ami-123456789",
    "t3.micro",
    2,
    false
  ]
}
```

الوصول للقيم:

```
var.instance_config[0] # AMI ID
var.instance_config[1] # Instance Type
var.instance_config[2] # Instance Count
var.instance_config[3] # Monitoring
```

لاحظ إن أول عنصر Index بتاعه صفر.

**مقارنة مهمة:**

|المقارنة|Object|Tuple|
|---|---|---|
|طريقة التنظيم|أسماء Attributes|ترتيب العناصر|
|أنواع البيانات|ممكن مختلفة|ممكن مختلفة|
|الوصول|`.attribute`|`[index]`|
|سهولة القراءة|أعلى غالبًا|أقل|
|الاستخدام|Configuration منظمة|مجموعة عناصر مرتبة|

توصيتي

في مشاريع Terraform العملية، استخدم `object` لما تجمع إعدادات مختلفة مرتبطة ببعض. غالبًا هيكون أوضح وأسهل في الصيانة من Tuple.



----

>[!question]

# **يعني إيه Required Variables؟**

خلينا نرجع لتعريف الـ Variable:

```
variable "ami_id" {
  description = "AMI ID used by EC2"
  type        = string
}
```

لاحظ إننا لم نكتب:

```
default = "ami-123456789"
```

وده معناه إن Terraform مش عنده قيمة افتراضية للمتغير.

بالتالي، **لازم أنت توفر قيمة للمتغير قبل ما Terraform يقدر ينفذ Plan بنجاح.**

عشان كده اسمه Required Variable.

### **مثال عملي**

افترض إن عندك:

```
variable "instance_type" {
  type    = string
  default = "t3.micro"
}

variable "ami_id" {
  type = string
}
```

هنا:

|Variable|Default|Required?|
|---|---|---|
|instance_type|t3.micro|لا|
|ami_id|لا يوجد|نعم|

لو نفذت:

```
terraform plan
```

Terraform هيطلب منك قيمة `ami_id` لو لم توفرها بأي طريقة أخرى.

ممكن يظهر طلب بالشكل ده:

```
var.ami_id
  AMI ID used by EC2

  Enter a value:
```

### **إزاي أدي Terraform قيمة للـ Required Variable؟**

عندك عدة طرق.

**الطريقة الأولى: terraform.tfvars**

اعمل ملف اسمه `terraform.tfvars`:

```
ami_id = "ami-123456789"
```

وبعدها:

```
terraform plan
```

Terraform بيقرأ الملف ده تلقائيًا.

**الطريقة الثانية: -var**

```
terraform plan -var="ami_id=ami-123456789"
```

**الطريقة الثالثة: -var-file**

اعمل ملف `dev.tfvars`:

```
ami_id = "ami-123456789"
```

وبعدين:

```
terraform plan -var-file="dev.tfvars"
```

**الطريقة الرابعة: Environment Variable**

```
export TF_VAR_ami_id="ami-123456789"

terraform plan
```

### **هل Required معناها إن Terraform لازم يطلب مني القيمة؟**

مش بالضرورة.

المعنى الدقيق هو إنك لازم توفر القيمة من مصدر ما، لكن مش شرط تدخلها يدويًا وقت التنفيذ.

مثلًا، لو موجودة في `terraform.tfvars`، Terraform مش هيطلب منك إدخالها.

## **3. اختبار سريع للتأكد من فهمك**


