الـ **Placement Group في AWS** هي طريقة بتحدد بيها إزاي AWS توزّع مجموعة من الـ **EC2 Instances على الـ Physical Infrastructure** داخل الـ AWS Data Center.

بمعنى أبسط: أنت بتقول لـ AWS إزاي تحط السيرفرات بتاعتك بالنسبة لبعض على مستوى الـ Hardware والـ Network، وده بيأثر على الأداء والـ Availability والـ Fault Tolerance.

عندنا **3 أنواع رئيسية** من Placement Groups:

## **Cluster Placement Group**

*High Network Performance*
![](Attachments/file-20261128222231932.png)
*الفكرة: AWS بتحاول تحط الـ EC2 Instances قريبة جدًا من بعضها على نفس الـ Availability Zone.*

**الهدف:**

- Low Network Latency.
- High Network Throughput.
- High-speed communication between instances.
    

**مثال عملي:**

عندك Distributed Computing Application، وفيه 10 EC2 Instances بتتواصل مع بعضها بشكل مكثف جدًا.

عايز تقلل الـ Network Latency بينهم لأقل درجة ممكنة.

هنا تستخدم Cluster Placement Group.

**العيب:** لو حصلت مشكلة في الـ Rack أو الـ Network ضمن نفس النطاق الفيزيائي، ممكن تأثر على مجموعة كبيرة من الـ Instances.

## **2. Spread Placement Group**

*High Availability*
![](Attachments/file-20261128222256935.png)
*الفكرة: AWS بتوزّع الـ EC2 Instances على Hardware مختلف، بحيث كل Instance تكون على Rack مختلف قدر الإمكان.*


**هدف:**

- تقليل احتمالية تأثر كل السيرفرات بنفس العطل.
    
- High Availability.
- Fault Isolation.
    

**مثال عملي:**

عندك 3 EC2 Instances بتشغّل:

- Application Server 1
- Application Server 2
- Application Server 3
    

لو حصل Hardware Failure في Rack واحد، مش المفروض يأثر على كل السيرفرات.

**معلومة مهمة للامتحان:**

- Maximum 7 running instances per Availability Zone لكل Spread Placement Group.
    
- ممكن توزعها على أكثر من Availability Zone.
    

## **3. Partition Placement Group**

*Large Distributed Systems*
![](Attachments/file-20261128222328571.png)

الفكرة: AWS بتقسّم الـ Instances إلى مجموعات اسمها Partitions.

كل Partition بتكون معزولة عن الـ Partitions الأخرى على مستوى الـ Hardware.

**الهدف:**

- Fault Isolation على نطاق أكبر.
    
- تشغيل Distributed Applications على عدد كبير من السيرفرات.
    

**مثال عملي:**

عندك Big Data Cluster باستخدام:

- Hadoop
- Cassandra
- Kafka
    

بدل ما توزّع كل Instance بشكل عشوائي، بتقسمهم إلى Partitions.

لو حصل Hardware Failure في Partition واحدة، باقي الـ Partitions تقدر تستمر في العمل.

## **مقارنة الأنواع الثلاثة**

|Feature|Cluster|Spread|Partition|
|---|---|---|---|
|الهدف|Performance|Availability|Fault Isolation|
|Latency|منخفضة جدًا|ليست الهدف|ليست الهدف|
|Hardware|قريب من بعضه|منفصل|مجموعات منفصلة|
|Scalability|محدود نسبيًا|محدود|كبير|
|Use Case|HPC|Critical Apps|Hadoop / Cassandra|

## **إزاي تفتكرهم في AWS SAA؟**

احفظ القاعدة دي:

![](Attachments/Screenshot%202026-11-28%20at%2010.24.19%20PM.png)

