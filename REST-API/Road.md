![](Attachments/Screenshot%202026-12-03%20at%202.34.25%20AM.png)https://www.youtube.com/playlist?list=PLOldSEMXUdZvOaKtApX9nGMZ1fcT3gBPd

https://youtu.be/7iHl71nt49o?si=5ah7Mfe6h_JD41AR

الـ **REST API موجودة في خطتك بالفعل، لكن مش ظاهرة كمرحلة مستقلة**، وده نقص في طريقة عرض الخطة محتاج نصححه.

لأن هدفك مش Backend Developer؛ هدفك Systems Engineer يجمع بين DevOps وComputer Systems. وبالتالي محتاج تفهم الـ REST APIs بعمق يسمح لك بتصميم وتشغيل وتأمين ومراقبة الأنظمة التي تعتمد عليها.

## **1. أين نضع REST API في خطتك؟**

أقترح توزيعها على 3 مراحل:

![](Attachments/Screenshot%202026-12-03%20at%202.33.58%20AM.png)


## **2. ما نسبة أهمية REST API بالنسبة لمسارك؟**

ده تقييمي لأهمية الموضوع في مسارك المهني، وليس نسبة رسمية:

![](Attachments/Screenshot%202026-12-03%20at%202.34.39%20AM.png)

يعني لو خصصت 100 ساعة لتطوير فهمك للـ Software Engineering، ممكن تخصص 10–15 ساعة منها لـ REST APIs.

أما من إجمالي وقتك الحالي، الذي توزعه بين AWS وTerraform وKubernetes وSystems Engineering، فلا أنصح أن تأخذ REST API نسبة كبيرة على حساب هذه الأساسيات.

## **3. ما الذي يجب أن تتعلمه تحديداً؟**

دي قائمة المهارات التي أرشحها لك:

|الموضوع|الأهمية لمسارك|
|---|---|
|HTTP Methods: GET, POST, PUT, PATCH, DELETE|أساسي|
|HTTP Status Codes|أساسي|
|Request / Response / Headers|أساسي|
|JSON|أساسي|
|REST Principles|أساسي|
|Authentication: Basic, Bearer, JWT, OAuth 2.0|مهم|
|API Authorization|مهم|
|Pagination وFiltering|متوسط|
|Rate Limiting|مهم|
|Idempotency|مهم جداً|
|Timeouts وRetries|مهم جداً|
|API Versioning|مهم|
|API Gateway|مهم|
|OpenAPI / Swagger|مهم|
|API Monitoring وTracing|مهم جداً|
|Webhooks|متوسط|

### **أهم 5 مفاهيم بالنسبة لمهندس Systems Engineer**

**1. Idempotency**

لو حصل Retry لطلب دفع أو إنشاء Order، إزاي تمنع تنفيذ العملية مرتين؟

**2. Timeouts & Retries**

لو Service بتستدعي Service ثانية ولم يصل الرد، متى تعيد المحاولة؟ ومتى تتوقف؟

**3. Rate Limiting**

إزاي تمنع عميل واحد من استهلاك كل موارد النظام؟

**4. Authentication & Authorization**

إزاي تتأكد من هوية العميل، وإيه العمليات المسموح له بتنفيذها؟

**5. Observability**

إزاي تعرف إن API بطيئة؟ وإزاي تتبع Request عبر عدة Microservices؟

هذه المفاهيم تربط REST APIs مباشرة بـ Distributed Systems وSRE وCloud Architecture.

## **4. التطبيق العملي على Customer Portal**

بدلاً من بناء Backend جديد، استخدم Flask الموجود عندك.



![](Attachments/file-20261203023505315.png)


[medium.com](https://medium.com/%40efeemmanuel2030/what-is-an-api-exploring-rest-apis-and-django-rest-framework-6b73a334b03f?utm_source=chatgpt.com)

تخيل عندك:

```
Client
  |
  | HTTP Request
  v
Nginx
  |
  v
Flask REST API
  |
  +------ PostgreSQL
  |
  +------ Redis
```

ابدأ ببناء وفهم Endpoints مثل:

|Endpoint|Method|الوظيفة|
|---|---|---|
|`/api/health`|GET|Health check|
|`/api/users`|GET|عرض المستخدمين|
|`/api/users`|POST|إنشاء مستخدم|
|`/api/users/1`|GET|عرض مستخدم|
|`/api/users/1`|PATCH|تعديل مستخدم|
|`/api/users/1`|DELETE|حذف مستخدم|

ثم أضف تدريجياً:

- Authentication.
    
- Rate Limiting باستخدام Redis.
    
- Request Logging.
    
- API Metrics باستخدام Prometheus.
    
- OpenAPI Documentation.
    
- Timeouts وError Handling.
    

بعدها شغّل التطبيق داخل Kubernetes، واستخدم Helm لإدارة نشره.

## **5. علاقتها بباقي التقنيات**

|التقنية|علاقتها بالـ REST API|
|---|---|
|Nginx|Reverse Proxy وLoad Balancing|
|Docker|تشغيل API داخل Container|
|Kubernetes|تشغيل وتوسيع API|
|Helm|نشر موارد API على Kubernetes|
|Terraform|إنشاء Infrastructure اللازمة|
|AWS API Gateway|إدارة API Gateway على AWS|
|Prometheus|مراقبة API Metrics|
|OpenTelemetry|Distributed Tracing|
|Redis|Caching وRate Limiting|

## **6. الترتيب الذي أرشحه لك**

لا تحتاج إلى دراسة Backend Development بالكامل. تحتاج إلى المسار التالي:

## **REST API Learning Path**

1. HTTP Fundamentals وREST Concepts
    
2. Flask REST API Implementation
    
3. Authentication وAPI Security
    
4. Timeouts وRetries وIdempotency
    
5. API Gateway وReverse Proxy
    
6. Monitoring وTracing
    
7. Deployment على Kubernetes باستخدام Helm
    

**رأيي النهائي:** لا تجعل REST API تخصصاً مستقلاً يشتتك عن AWS وTerraform وKubernetes. لكن لا تتعامل معها باعتبارها مجرد Backend Code أيضاً.

الهدف أن تصبح مهندساً يفهم دورة حياة الطلب بالكامل:

`Client → DNS → Load Balancer → Nginx → API → Database → Response`

ويستطيع تشخيص المشكلة وتحسين الأداء وتأمين الاتصال وتوسيع النظام.

وده بالضبط النوع من الفهم الذي ينقلك من مجرد DevOps ينشر التطبيقات إلى Systems / Platform Engineer يفهم الأنظمة التي يشغّلها.