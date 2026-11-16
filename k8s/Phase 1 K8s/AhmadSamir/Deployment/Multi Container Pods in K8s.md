Sometimes, a Pod may need more than one container. This is called a Multi-Container Pod.
**👉 Rules for Multi-Container Pods:**

- You can have multiple containers in one Pod, but they should not be of the same kind.
- Example: You can’t run two identical NGINX containers in one Pod, but you can run an NGINX + helper container together.

**📦 Common Helper (Sidecar) Containers**

Multi-Container Pods are often used with sidecar containers, which work alongside the main application container:

- Data Pullers → Download data needed by the main container.
- Data Pushers → Collect logs or data from the main container and push them elsewhere.
- Proxies → Write static data using a helper container, then the main container serves it.

**⚠️ Important Note**

- Multi-Container Pods are considered a rare use-case.
- In most scenarios, you’ll work with single-container Pods, because that’s the core Kubernetes fundamental.


![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Deployment/Screenshot 2026-10-14 at 8.38.28 PM.png]]


![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Deployment/Pasted image 20261014204617.png]]

![[Screenshot 2026-10-14 at 8.38.49 PM.png]]

# Design-patterns Of Multi Containers Pods

### Sidecar Container Pattern
The sidecar container aims to add or augment an existing container's functionality without changing the container. In comparison to the init container from the previous article, the sidecar container starts and runs simultaneously as your application container. The sidecar is just a second container you have in your container list, and the startup order is not guaranteed.

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Deployment/Pasted image 20261015123950.png]]

A simpler idea might be having a sidecar container (`log-collector`) that collects and stores application container's logs. That way, as an application developer, you don't need to worry about collecting and storing logs. You only need to write logs to a location (a volume, shared between the containers) where the sidecar container can collect them and send them to further processing or archive them.

###  Ambassador Design Pattern
The ambassador container pattern aims to hide the primary container's complexity and provide a unified interface through which the primary container can access services outside of the Pod.

![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Deployment/Pasted image 20261015123727.png]]

These outside or external services might present different interfaces and have other APIs. Instead of writing the code inside the main container that can deal with these external services' multiple interfaces and APIs, you implement it in the ambassador container. The ambassador container knows how to talk to and interpret responses from different endpoints and pass them to the main container. The main container only needs to know how to talk to the ambassador container. You can then re-use the ambassador container with any other container that needs to talk to these services while maintaining the same internal interface.

Another example would be where your main containers need to make calls to a protected API. You could design your ambassador container to handle the authentication with the protected API. Your main container will make calls to the ambassador container. The ambassador will attach any needed authentication information to the request and make an authenticated request to the external service.

#### الفكرة

ك**ونتينر وسيط (proxy)** بيمثل الـ application للعالم الخارجي. كل الـ **outbound traffic** اللي طالع من الـ app (طلبات للـ DB، APIs خارجية...) بيعدي على الـ ambassador الأول، وهو اللي بيتكفل بالاتصال الحقيقي.

plain

```plain
┌─────────────────── Pod ───────────────────┐
│  App Container ──► localhost:5432         │
│                    │                      │
│              Ambassador Container ────────┼──► External DB
│              (TLS + retry + routing)      │    (over the network)
└───────────────────────────────────────────┘
```

#### عملياً بيعمل إيه؟

- التطبيق بيتصل على `localhost` عادي — **مش عارف حاجة عن الـ ambassador**
    
- الـ ambassador هو اللي بيفتح الاتصال الحقيقي للـ DB/API الخارجي
    
- زي "سفير" أو "محامي" بيتكلم عن التطبيق في العالم الخارجي
    

#### Use Cases حقيقية

- **Legacy app محتاج TLS** للـ database ومش هتعدل الكود — تحط ambassador container يعمل TLS نيابة عنه
    
- **Retry logic / circuit breaking / client-side load balancing** للطلبات الخارجية من غير ما تلمس كود التطبيق
    
- **Sharding/routing:** التطبيق بيكتب على localhost، والـ ambassador بيوزع الـ connections على أكتر من DB replica
    
- كل service mesh proxy (زي Envoy sidecar في Istio) هو ambassador في الأساس

### Adapter Design Pattern

#### الفكرة

ك**ونتينر بيحوّل (translate) مخرجات الـ app** للـ format اللي النظام الخارجي (مراقبة/مونيتورينج) متوقعه. مش بيضيف قدرة جديدة — بي**يعيد تقديم** اللي موجود بشكل مفهوم.

plain

```plain
┌─────────────────── Pod ───────────────────┐
│  App Container                            │
│  (metrics في format خاص على :8080/metrics)│
│                    │                      │
│              Adapter Container            │
│              (convert ─► Prometheus fmt)  │
└───────────────────────────────────────────┘
                    │
                    ▼
              Prometheus scrapes adapter
```

#3## عملياً بيعمل إيه؟

- الـ app بيطلع metrics/logs/health data في **format خاص بيه**
    
- الـ adapter بيلف عليها ويحوّلها لـ format القياسي اللي المتوقع (مثلاً **Prometheus exposition format**)
    
- اللي بيستهلك الـ adapter هو **النظام الخارجي** (Prometheus) — والـ app أصلاً مش عارف بوجوده
    

#### Use Cases حقيقية

- **Legacy app** بيطلع metrics بشكل غير قياسي → adapter يحوّلها لـ Prometheus format
    
- **Prometheus exporters** كتير هي adapters بالمنطق ده: `redis_exporter`, `mysql_exporter` جنب container مش بتدعم Prometheus native
    
- **Log normalization:** app بيطلع logs بشكل غريب → fluent-bit sidecar يحوّلها لـ JSON موحد
    

---

### ⚖️ المقارنة المباشرة


| الوجه                 | 🇦🇲 Ambassador                                           | 🔌 Adapter                                                          |
| --------------------- | --------------------------------------------------------- | ------------------------------------------------------------------- |
| **بيتعامل مع إيه؟**   | **Outbound requests** اللي التطبيق بيبعتها للعالم الخارجي | **Output** التطبيق (metrics/logs/health) اللي النظام الخارجي بيقراه |
| **اللي بيستفيد منه**  | **التطبيق نفسه** (بياخد features من غير كود)              | **النظام الخارجي** (Prometheus/monitoring)                          |
| **الاتجاه**           | App → خارج الـ cluster                                    | خارج الـ cluster → (قراءة) App                                      |
| **الدور**             | Proxy: routing, retry, TLS, load balancing                | Translator: format conversion, normalization                        |
| **GoF الأصلي**        | Proxy Pattern                                             | Adapter Pattern                                                     |
| **مثال مباشر**        | Envoy sidecar في service mesh                             | `redis_exporter` كـ sidecar                                         |
| **التطبيق عارف بيه؟** | لأ — بيتصل localhost عادي                                 | لأ — الـ adapter بيقراه من بره                                      |

### الجملة اللي تميزهم في دماغك:

> [!success] القاعدة الذهبية **Ambassador = بيكلم عن التطبيق للعالم الخارجي** (proxy للطلبات الطالعة). **Adapter = بيترجم التطبيق للعالم الخارجي** (formatter للبيانات القادمة للمراقبة).

---

## 🔗 نقطة الالتقاء

- الاتنين **sidecars** في نفس الـ Pod، وبيعزلوا concerns عن التطبيق الرئيسي
- الاتنين بيحققوا مبدأ مهم في K8s: **عدم تعديل كود التطبيق** عشان تضيف قدرات (observability / security / resilience)
- ممكن تلاقيهم **مع بعض** في نفس الـ Pod: ambassador بيدير الـ outbound traffic، وadapter بيقدّم الـ metrics
    
# Communication Inside A  Multi Container Pod

There are 3 ways that containers in the pod communicate with each other 
	- Shared Network Namespace
	- Shared Storage Volumes
	- Shared Process Namespace

