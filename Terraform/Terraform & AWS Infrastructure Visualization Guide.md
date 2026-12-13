# Terraform & AWS Infrastructure Visualization Guide

دليل إنشاء وتصدير Terraform Dependency Graph، واكتشاف موارد AWS الفعلية، ورسم العلاقات والاعتماديات بينها.

---

# Part 1: Terraform Dependency Graph

## 1. Prerequisites

تأكد من تثبيت Graphviz داخل Linux Dev Container:

```
sudo apt-get update
sudo apt-get install -y graphviz
```

التحقق من التثبيت:

```
dot -V
```

## 2. Generate Terraform Graph

إنشاء الرسم بصيغة DOT:

```
terraform graph -plan=refrievedVPCdata > infrastructure.dot
```

صيغة DOT هي المصدر النصي الذي يحتوي على Nodes وEdges والعلاقات بينها.

## 3. Export Commands

### SVG – Scalable Vector Graphics

```
terraform graph -plan=refrievedVPCdata | dot -Tsvg -o infrastructure.svg
```

**الاستخدام:**

- عرض المخططات الكبيرة.
    
- التكبير دون فقدان الجودة.
    
- تضمين المخططات في Markdown وHTML.
    
- مشاركة Architecture Diagrams.
    

**توصيتي:** أفضل صيغة للاحتفاظ بالرسم الأصلي.

### PNG – Portable Network Graphics

Standard:

```
terraform graph -plan=refrievedVPCdata | dot -Tpng -o infrastructure.png
```

High Resolution – 300 DPI:

```
terraform graph -plan=refrievedVPCdata | dot -Tpng -Gdpi=300 -o infrastructure-300dpi.png
```

Very High Resolution – 600 DPI:

```
terraform graph -plan=refrievedVPCdata | dot -Tpng -Gdpi=600 -o infrastructure-600dpi.png
```

**الاستخدام:**

- Markdown وREADME.
    
- PowerPoint presentations.
    
- التقارير الفنية.
    
- مشاركة الصور بسهولة.
    

**توصيتي:** استخدم 300 DPI للتقارير، و600 DPI للطباعة أو التفاصيل الدقيقة.

### PDF – Portable Document Format

```
terraform graph -plan=refrievedVPCdata | dot -Tpdf -o infrastructure.pdf
```

**الاستخدام:**

- التوثيق الرسمي.
    
- التقارير الهندسية.
    
- الطباعة.
    
- مشاركة المخططات مع فرق العمل.
    

**توصيتي:** أفضل صيغة للمشاركة والطباعة مع الاحتفاظ بجودة Vector.

### JPEG – Joint Photographic Experts Group

```
terraform graph -plan=refrievedVPCdata | dot -Tjpg -o infrastructure.jpg
```

**الاستخدام:**

- مشاركة سريعة.
    
- إدراج الصور في بعض المستندات.
    

**توصيتي:** لا أفضلها لمخططات Infrastructure؛ لأنها تستخدم Lossy Compression، وقد تؤثر على وضوح النصوص والخطوط.

### Plain Text – DOT

```
terraform graph -plan=refrievedVPCdata > infrastructure.dot
```

**الاستخدام:**

- مراجعة العلاقات برمجيًا.
    
- تعديل الرسم باستخدام Graphviz.
    
- الاحتفاظ بالمصدر لإعادة توليد الصور.
    
- Version Control.
    

## 4. Output Formats Comparison

|Format|Quality|Zoom|Best Use|
|---|---|---|---|
|SVG|Vector|Unlimited|Architecture documentation|
|PDF|Vector|Unlimited|Reports and printing|
|PNG 300 DPI|Raster|Limited|Reports and presentations|
|PNG 600 DPI|Raster|Limited|High-resolution printing|
|JPG|Lossy Raster|Limited|Quick sharing|
|DOT|Source|N/A|Editing and automation|

## 5. Recommended Workflow

أنصح بالاحتفاظ بثلاث نسخ أساسية:

```
# 1. Original source
terraform graph -plan=refrievedVPCdata > infrastructure.dot

# 2. Vector image
dot -Tsvg infrastructure.dot -o infrastructure.svg

# 3. High-resolution raster image
dot -Tpng -Gdpi=300 infrastructure.dot -o infrastructure.png

# 4. PDF documentation
dot -Tpdf infrastructure.dot -o infrastructure.pdf
```

### Recommended Directory Structure

```
docs/
└── architecture/
    └── terraform-graph/
        ├── infrastructure.dot
        ├── infrastructure.svg
        ├── infrastructure.png
        └── infrastructure.pdf
```

## 6. Important Notes

1. SVG وPDF صيغ Vector، لذلك لا تحتاج إلى DPI لزيادة دقتها.
    
2. PNG وJPG صيغ Raster، وتتأثر جودتها بالأبعاد وعدد Pixels.
    
3. زيادة DPI تؤدي إلى زيادة حجم الصورة وعدد Pixels عند ثبات حجم الطباعة.
    
4. احتفظ دائمًا بملف DOT لإعادة توليد الصور دون الحاجة لإعادة بناء الرسم من البداية.
    
5. ملف Terraform Plan قد يحتوي على معلومات حساسة؛ لا ترفع ملفات Plan أو مخرجاتها غير المنقحة إلى GitHub.
    

## 7. Terraform Graph Limitation

Terraform Graph يعرض العلاقات والاعتماديات التي يعرفها Terraform من Configuration والـ Plan.

لا يعتبر خريطة شاملة لكل موارد AWS أو كل العلاقات الفعلية بينها.

على سبيل المثال:

- Resource تم إنشاؤه من AWS Console وليس Terraform لن يظهر تلقائيًا.
    
- العلاقة الفعلية بين Subnet وRoute Table قد لا تظهر بالشكل المتوقع إذا لم تكن ممثلة في Terraform configuration.
    
- الموارد التي لا يديرها Terraform ليست بالضرورة جزءًا من الرسم.
    

---

# Part 2: Actual AWS Infrastructure Visualization

## 8. Overview

للحصول على خريطة فعلية للبنية التحتية الموجودة في AWS، نحتاج إلى اكتشاف الموارد الموجودة في الحساب، ثم استخراج العلاقات بينها.

هناك ثلاثة حلول رئيسية:

1. AWS VPC Resource Map.
    
2. AWS Resource Explorer.
    
3. AWS Config + AWS APIs / AWS CLI.
    

كل حل له غرض مختلف.

|Tool|Main Purpose|Visualization|
|---|---|---|
|VPC Resource Map|Visualize VPC networking|Native graphical map|
|AWS Resource Explorer|Discover and inspect resources|Resource relationships|
|AWS Config|Inventory and configuration history|Relationships and history|
|AWS APIs / CLI|Collect resource details and relationships|Build custom diagrams|

---

# 9. AWS VPC Resource Map

## 9.1 What Is It?

الـ AWS VPC Resource Map هي ميزة مدمجة داخل AWS Management Console، تعرض الموارد الأساسية داخل VPC والعلاقات بينها في شكل خريطة رسومية.

تساعدك على فهم Network Architecture دون الحاجة إلى إنشاء Terraform resources أو Import.

Official documentation:

[https://docs.aws.amazon.com/vpc/latest/userguide/view-vpc-resource-map.html](https://docs.aws.amazon.com/vpc/latest/userguide/view-vpc-resource-map.html)

## 9.2 Supported Resources

تستطيع عرض:

|Resource|Information|
|---|---|
|VPC|IPv4 and IPv6 CIDR ranges|
|Subnets|Subnet IDs, CIDR blocks, Availability Zones|
|Route Tables|Routes and subnet associations|
|Internet Gateway|Internet connectivity|
|Egress-only Internet Gateway|Outbound IPv6 connectivity|
|NAT Gateway|Network interfaces and Elastic IPs|
|Gateway Endpoints|S3 and DynamoDB connectivity|

## 9.3 Relationships

الخريطة تساعدك على فهم العلاقات التالية:

```
VPC
│
├── Public Subnet
│   └── Route Table
│       └── Internet Gateway
│
└── Private Subnet
    └── Route Table
        └── NAT Gateway
```

وتوضح:

- أي Subnet مرتبطة بأي Route Table.
    
- أي Route Table تحتوي على Route إلى Internet Gateway.
    
- أي Route Table تحتوي على Route إلى NAT Gateway.
    
- ارتباط Gateway Endpoints بالـ VPC.
    

الخطوط المتصلة تمثل العلاقات بين الموارد، والخطوط المنقطة تمثل حركة المرور إلى Network Connections.

## 9.4 How to Access

1. افتح Amazon VPC Console:
    
    [https://console.aws.amazon.com/vpc/](https://console.aws.amazon.com/vpc/)
    
2. من القائمة الجانبية اختر VPCs.
    
3. حدد الـ VPC المطلوبة.
    
4. افتح Resource map.
    
5. اختر Show details.
    
6. مرر مؤشر الماوس فوق الموارد لرؤية العلاقات بينها.
    

## 9.5 Limitations

الـ Resource Map ليست خريطة شاملة لكل موارد AWS.

لا تعرض بشكل كامل:

- Transit Gateway.
    
- VPC Peering Connections.
    
- Virtual Private Gateways.
    
- كل أنواع VPC Endpoints.
    
- EC2 Instances.
    
- Security Groups.
    
- Network ACL Rules.
    

لذلك استخدمها لفهم VPC Networking، وليس كبديل عن Infrastructure Discovery شامل.

الـ **Recommendation:** أفضل نقطة بداية لفهم الـ VPC الحالية قبل بناء موارد جديدة عليها باستخدام Terraform.

---

# 10. AWS Resource Explorer

## 10.1 What Is It?

الـ AWS Resource Explorer هي خدمة لاكتشاف موارد AWS والبحث عنها باستخدام:

- Resource Name.
    
- Resource Type.
    
- Resource ID.
    
- Tags.
    
- AWS Region.
    

كما تعرض تفاصيل إضافية عن الموارد وعلاقاتها مع موارد أخرى عندما تكون هذه العلاقات مدعومة.

Official documentation:

[https://docs.aws.amazon.com/resource-explorer/latest/userguide/](https://docs.aws.amazon.com/resource-explorer/latest/userguide/)

## 10.2 Main Capabilities

|Feature|Description|
|---|---|
|Resource Search|Search for resources across indexed Regions|
|Resource Details|View resource type, ARN, Region, Account|
|Relationships|View supported relationships with other resources|
|Tags|Inspect resource tags|
|Cost Information|View resource-level cost when integration is available|
|Security Findings|View Security Hub findings when integrated|
|Configuration History|View AWS Config history when enabled|

## 10.3 Relationships

مثال توضيحي:

```
EC2 Instance
│
├── VPC
│
├── Subnet
│
├── Security Group
│
└── EBS Volume
```

عند تحديد Resource، يمكنك فتح Relationships لرؤية الموارد المرتبطة به، بشرط دعم نوع المورد لهذه الخاصية.

## 10.4 Setup

1. افتح AWS Resource Explorer:
    
    [https://console.aws.amazon.com/resource-explorer/](https://console.aws.amazon.com/resource-explorer/)
    
2. فعّل Resource Explorer في الـ Regions التي تريد البحث فيها.
    
3. أنشئ أو فعّل Index لكل Region.
    
4. إذا كنت تريد البحث عبر عدة Regions، استخدم Aggregator Index.
    
5. افتح Resources وابدأ البحث.
    

## 10.5 Required Permissions

تحتاج صلاحيات قراءة للموارد والخدمات التي تريد استعراضها.

AWS توصي بصلاحيات ReadOnlyAccess العامة لعرض العلاقات المدعومة.

لا تمنح هذه الصلاحيات إلا بعد مراجعة سياسة الوصول المطلوبة لحسابك.

## 10.6 Limitations

- العلاقات المعروضة Single-Level Relationships وليست بالضرورة خريطة كاملة لكل Dependency Chain.
    
- العلاقات متاحة فقط لأنواع الموارد المدعومة.
    
- اكتشاف الموارد يعتمد على تفعيل الفهارس في الـ Regions المطلوبة.
    
- بعض التفاصيل الإضافية تعتمد على صلاحيات وخدمات AWS الأخرى.
    

**Recommendation:** استخدم Resource Explorer للبحث عن موارد حسابك وفهم خصائصها وعلاقاتها، خاصة عندما يكون لديك موارد كثيرة موزعة على أكثر من Region.

---

# 11. AWS Config

## 11.1 What Is It?

الـ AWS Config خدمة تكتشف موارد AWS المدعومة وتحتفظ بسجل لتكوينها وتغيراتها بمرور الوقت.

تستطيع من خلالها:

- معرفة الموارد الموجودة في الحساب.
    
- استعراض Configuration لكل Resource.
    
- اكتشاف العلاقات المدعومة بين الموارد.
    
- متابعة تغييرات الموارد.
    
- مراجعة Configuration History.
    
- استخدام Rules لفحص Compliance.
    

Official documentation:

[https://docs.aws.amazon.com/config/latest/developerguide/](https://docs.aws.amazon.com/config/latest/developerguide/)

## 11.2 Resource Relationships

مثال توضيحي:

```
VPC
│
├── Subnet
│   │
│   └── EC2 Instance
│       │
│       ├── Network Interface
│       ├── Security Group
│       └── EBS Volume
│
├── Route Table
│
└── Network ACL
```

AWS Config يحتفظ بعلاقات الموارد التي يستطيع اكتشافها ضمن أنواع الموارد المدعومة.

## 11.3 How to Enable

1. افتح AWS Config Console:
    
    [https://console.aws.amazon.com/config/](https://console.aws.amazon.com/config/)
    
2. ابدأ إعداد AWS Config.
    
3. حدد الـ Region.
    
4. اختر أنواع الموارد التي تريد تسجيلها، أو استخدم تسجيل جميع أنواع الموارد المدعومة حسب احتياجاتك.
    
5. أنشئ Configuration Recorder.
    
6. فعّل Recording.
    
7. راجع Resources وRelationships.
    

## 11.4 Important Considerations

- الـ AWS Config ليس بديلًا عن AWS Resource Explorer.
    
- يجب تفعيل Configuration Recorder لكي يبدأ تسجيل التغييرات.
    
- سجل التاريخ يبدأ من وقت تفعيل التسجيل، وليس بأثر رجعي.
    
- بعض أنواع الموارد أو العلاقات غير مدعومة.
    
- قد تكون هناك تكاليف مرتبطة بتسجيل الموارد وعناصر Configuration.
    

**Recommendation:** مناسب للبيئات التي تحتاج إلى Inventory مستمر، Configuration History، Compliance، وتتبع التغييرات.

---

# 12. AWS APIs and AWS CLI

## 12.1 Why Use AWS APIs?

AWS Console توفر واجهات رسومية جاهزة، لكن AWS APIs تمنحك القدرة على جمع تفاصيل الموارد وعلاقاتها وتحويلها إلى أي شكل تريده.

يمكنك استخدام AWS CLI كواجهة عملية لهذه APIs.

أمثلة:

- `describe-vpcs`
    
- `describe-subnets`
    
- `describe-route-tables`
    
- `describe-network-acls`
    
- `describe-security-groups`
    
- `describe-instances`
    
- `describe-network-interfaces`
    
- `describe-internet-gateways`
    
- `describe-nat-gateways`
    

Official documentation:

[https://docs.aws.amazon.com/cli/latest/reference/ec2/](https://docs.aws.amazon.com/cli/latest/reference/ec2/)

## 12.2 Configure Variables

في Linux Dev Container:

```
export AWS_PROFILE=aws-saa
export AWS_REGION=eu-central-1
export VPC_ID="vpc-xxxxxxxxxxxxxxxxx"
```

تأكد من الهوية والحساب:

```
aws sts get-caller-identity
```

تأكد من الـ Region:

```
aws configure get region --profile "$AWS_PROFILE"
```

## 12.3 Collect VPC Information

```
aws ec2 describe-vpcs \
  --vpc-ids "$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > vpcs.json
```

## 12.4 Collect Subnets

```
aws ec2 describe-subnets \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > subnets.json
```

## 12.5 Collect Route Tables

```
aws ec2 describe-route-tables \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > route-tables.json
```

هذه البيانات تشمل:

- Route Table IDs.
    
- Routes.
    
- Subnet Associations.
    
- Main Route Table information.
    

## 12.6 Collect Network ACLs

```
aws ec2 describe-network-acls \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > network-acls.json
```

تتضمن:

- Ingress Rules.
    
- Egress Rules.
    
- Rule Numbers.
    
- Allow / Deny.
    
- CIDR Blocks.
    
- Subnet Associations.
    

## 12.7 Collect Security Groups

```
aws ec2 describe-security-groups \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > security-groups.json
```

تتضمن:

- Group IDs.
    
- Group Names.
    
- Inbound Rules.
    
- Outbound Rules.
    
- Referenced Security Groups.
    
- VPC Associations.
    

## 12.8 Collect EC2 Instances

```
aws ec2 describe-instances \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > instances.json
```

تتضمن:

- Instance IDs.
    
- Instance Types.
    
- Subnet IDs.
    
- VPC IDs.
    
- Private and Public IPs.
    
- Attached Security Groups.
    
- Network Interfaces.
    

## 12.9 Collect Network Interfaces

```
aws ec2 describe-network-interfaces \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > network-interfaces.json
```

تساعد هذه البيانات في ربط:

- EC2 Instances.
    
- ENIs.
    
- Security Groups.
    
- Subnets.
    
- Private IP Addresses.
    

## 12.10 Collect Internet Gateways

```
aws ec2 describe-internet-gateways \
  --filters "Name=attachment.vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > internet-gateways.json
```

## 12.11 Collect NAT Gateways

```
aws ec2 describe-nat-gateways \
  --filter "Name=vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > nat-gateways.json
```

## 12.12 Collect VPC Endpoints

```
aws ec2 describe-vpc-endpoints \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --region "$AWS_REGION" \
  --output json \
  > vpc-endpoints.json
```

## 12.13 Collect VPC Peering Connections

```
aws ec2 describe-vpc-peering-connections \
  --region "$AWS_REGION" \
  --output json \
  > vpc-peering-connections.json
```

راجع الـ VPC IDs داخل النتائج لتحديد الاتصالات التي تخص الـ VPC المطلوبة.

## 12.14 Organize the Collected Data

```
aws-inventory/
│
├── vpcs.json
├── subnets.json
├── route-tables.json
├── network-acls.json
├── security-groups.json
├── instances.json
├── network-interfaces.json
├── internet-gateways.json
├── nat-gateways.json
├── vpc-endpoints.json
└── vpc-peering-connections.json
```

---

# 13. From AWS APIs to Architecture Diagrams

جمع ملفات JSON وحده لا ينتج Architecture Diagram.

نحتاج إلى مرحلة إضافية تقوم بالآتي:

1. Read JSON files.
    
2. Extract Resource IDs.
    
3. Identify relationships using matching IDs.
    
4. Build a graph of Nodes and Edges.
    
5. Assign resource types and visual styles.
    
6. Export the graph to SVG, PNG, or PDF.
    

## 13.1 Example of Relationship Mapping

|Source Resource|Relationship|Target Resource|
|---|---|---|
|VPC|Contains|Subnet|
|Subnet|Associated with|Route Table|
|Subnet|Associated with|Network ACL|
|Route Table|Routes traffic to|Internet Gateway|
|Route Table|Routes traffic to|NAT Gateway|
|EC2 Instance|Located in|Subnet|
|EC2 Instance|Attached to|Security Group|
|EC2 Instance|Uses|Network Interface|
|Network Interface|Attached to|Security Group|
|NAT Gateway|Located in|Subnet|

## 13.2 Example Architecture

```
                         VPC
                          |
             +------------+------------+
             |                         |
        Public Subnet             Private Subnet
             |                         |
        Route Table               Route Table
             |                         |
        Internet GW               NAT Gateway
             |                         |
        Internet Access          Internet Access
             |
         EC2 Instance
             |
       Security Group
```

هذا رسم توضيحي للعلاقات المحتملة، وليس بالضرورة التصميم الموجود في حسابك.

## 13.3 Recommended Graph Tools

|Tool|Purpose|
|---|---|
|Graphviz|Generate diagrams from Nodes and Edges|
|Python NetworkX|Build and analyze resource relationships|
|PyVis|Interactive HTML network graphs|
|Mermaid|Architecture diagrams in Markdown|
|D3.js|Custom interactive visualizations|

## 13.4 Suggested Architecture Discovery Workflow

```
AWS Account
    |
    v
AWS APIs / AWS CLI
    |
    v
Resource Inventory (JSON)
    |
    v
Relationship Extraction
    |
    v
Graph Model (Nodes + Edges)
    |
    v
Graphviz / NetworkX / PyVis
    |
    v
SVG / PNG / PDF / Interactive HTML
```

## 13.5 Important Accuracy Considerations

- لا تفترض أن كل Subnet مرتبطة بـ Route Table لها Explicit Association؛ إذا لم يوجد Explicit Association فإنها تستخدم Main Route Table.
    
- لا تصنّف Subnet على أنها Public فقط بناءً على `map_public_ip_on_launch`.
    
- يجب فحص Effective Route Table لمعرفة مسار الإنترنت.
    
- Security Groups ترتبط بـ Network Interfaces وليس مباشرةً بالـ Subnet.
    
- Network ACLs ترتبط بالـ Subnets.
    
- قد توجد موارد مرتبطة بالـ VPC عبر خدمات أخرى ولا تظهر في EC2 Describe APIs.
    
- لا تعتبر وجود Route إلى NAT Gateway دليلًا على أن NAT Gateway يعمل أو أن الاتصال الخارجي ناجح.
    
- يجب مراعاة Pagination في AWS CLI/API عند جمع عدد كبير من الموارد.
    
- يجب جمع البيانات من كل Region مطلوب، لأن معظم عمليات EC2 Describe محددة بمنطقة معينة.
    

---

# Part 3: Final Recommendations

## 14. Which Tool Should I Use?

|Goal|Recommended Tool|
|---|---|
|Understand existing VPC|VPC Resource Map|
|Discover resources across Regions|AWS Resource Explorer|
|Track configuration changes|AWS Config|
|Retrieve complete resource properties|AWS APIs / CLI|
|Generate custom architecture diagrams|Python + Graphviz|
|Explore interactive resource relationships|PyVis|
|Visualize Terraform dependencies|Terraform Graph|

## 15. My Recommended Workflow for AWS-SAA-Examples

بالنسبة لمشروع AWS-SAA-Examples، أقترح workflow من أربع مراحل:

### Stage 1 – Existing Infrastructure Discovery

استخدم:

- AWS VPC Resource Map.
    
- AWS CLI.
    
- Terraform Data Sources.
    

الهدف:  
فهم الـ VPC والـ Subnets والـ Route Tables والـ Security Groups والـ Network ACLs الموجودة بالفعل.

### Stage 2 – Resource Inventory

اجمع بيانات الموارد في ملفات JSON.

لا تنشئ Terraform Resources لهذه البنية الموجودة لمجرد اكتشافها.

استخدم Data Sources عندما تريد قراءة موارد موجودة دون إدارتها.

### Stage 3 – Architecture Visualization

استخدم:

- Python.
    
- NetworkX.
    
- Graphviz أو PyVis.
    

لإنشاء خريطة تربط الموارد حسب العلاقات الفعلية المستخرجة من AWS APIs.

### Stage 4 – Terraform Implementation

بعد فهم البنية الحالية:

- استخدم Data Sources لقراءة الموارد الموجودة.
    
- استخدم Resource Blocks لإنشاء الموارد الجديدة.
    
- اربط الموارد الجديدة بالموارد الموجودة باستخدام References.
    
- استخدم Import فقط عندما تقرر أن Terraform يجب أن يتولى إدارة Resource موجودة بالفعل.
    

## 16. Security and Cost Considerations

1. استخدم Read-only IAM permissions لمرحلة Discovery.
    
2. لا تستخدم AWS Access Keys داخل ملفات JSON أو Scripts.
    
3. تجنب رفع Inventory files التي تحتوي على معلومات حساسة إلى GitHub.
    
4. AWS Config قد يترتب عليه رسوم حسب التسجيل والاستخدام.
    
5. Resource Explorer متاح دون رسوم إضافية للخدمة الأساسية، لكن بعض البيانات المتكاملة تعتمد على خدمات أخرى قد تكون مدفوعة.
    
6. راجع صلاحيات IAM قبل تشغيل عمليات Discovery على حسابات Production.
    

---

# 17. Official Documentation

|Topic|Documentation|
|---|---|
|VPC Resource Map|[https://docs.aws.amazon.com/vpc/latest/userguide/view-vpc-resource-map.html](https://docs.aws.amazon.com/vpc/latest/userguide/view-vpc-resource-map.html)|
|VPC Network Inventory|[https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-inventory.html](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-inventory.html)|
|AWS Resource Explorer|[https://docs.aws.amazon.com/resource-explorer/latest/userguide/](https://docs.aws.amazon.com/resource-explorer/latest/userguide/)|
|AWS Config|[https://docs.aws.amazon.com/config/latest/developerguide/](https://docs.aws.amazon.com/config/latest/developerguide/)|
|AWS Config Supported Resources|[https://docs.aws.amazon.com/config/latest/developerguide/resource-config-reference.html](https://docs.aws.amazon.com/config/latest/developerguide/resource-config-reference.html)|
|AWS CLI EC2 Reference|[https://docs.aws.amazon.com/cli/latest/reference/ec2/](https://docs.aws.amazon.com/cli/latest/reference/ec2/)|
|Terraform Graph|[https://developer.hashicorp.com/terraform/cli/commands/graph](https://developer.hashicorp.com/terraform/cli/commands/graph)|

---

# Final Recommendation

احتفظ بهذه الأدوات واستخدم كل واحدة في المكان المناسب:

- **Terraform Graph:** لفهم Terraform dependencies.
    
- **VPC Resource Map:** لفهم VPC networking.
    
- **Resource Explorer:** لاكتشاف موارد AWS وعلاقاتها المدعومة.
    
- **AWS Config:** لتتبع الموارد والتغييرات والعلاقات المدعومة.
    
- **AWS APIs + Python + Graphviz:** لبناء خريطة Architecture شاملة ومخصصة حسب احتياجاتك.
    

الهدف النهائي هو امتلاك AWS Infrastructure Inventory حقيقي، يمكن تحويله إلى Architecture Diagram يوضح الموارد وعلاقاتها، سواء كانت مُنشأة من Terraform أو AWS Console أو أدوات أخرى.