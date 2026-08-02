# [1.] `drain` in Docker Swarm

في Docker Swarm، كلمة drain تعني:

إخراج الـ node من استقبال وتشغيل أي مهام (tasks) جديدة، ونقل المهام الحالية منه إلى Nodes أخرى.

فكر فيها كأنك تقول لـ Swarm:

"هذا السيرفر ما زال يعمل، لكن لا تستخدمه لتشغيل الخدمات."

### متى نستخدم drain؟

أكثر سيناريو شائع:

- تريد عمل صيانة للسيرفر.
    
- تحديث النظام.
    
- إعادة تشغيل الجهاز.
    
- تغيير الهاردوير.
    
- أو تريد إخراج السيرفر من الخدمة بدون إيقاف الكلاستر.
    

بدلًا من إطفاء السيرفر مباشرة، تضعه في وضع drain.

### مثال عملي

لنفترض أن لديك:

- `worker1`
    
- `worker2`
    
- `worker3`
    

وخدمة بها 6 replicas.

قبل الـ drain:

|Node|عدد الـ Tasks|
|---|---|
|`worker1`|2|
|`worker2`|2|
|`worker3`|2|

الآن تنفذ:

`docker node update --availability drain worker2`

ماذا يحدث؟

- Swarm يوقف الـ tasks الموجودة على `worker2`.
    
- ثم يعيد تشغيلها على `worker1` و `worker3`.
    

بعدها يصبح:

|Node|عدد الـ Tasks|
|---|---|
|`worker1`|3|
|`worker2`|0 ❌|
|`worker3`|3|

لاحظ أن:

- السيرفر `worker2` ما زال عضوًا في الكلاستر.
    
- لكنه لا يشغل أي خدمات.
    

### كيف أرى حالة الـ nodes؟

`docker node ls`

سترى شيئًا مثل:

```
ID                            HOSTNAME   STATUS    AVAILABILITY   MANAGER STATUS
abc123                        worker1    Ready     Active
def456                        worker2    Ready     Drain
ghi789                        worker3    Ready     Active
```

- `Active` = يمكن تشغيل الخدمات عليه.
    
- `Drain` = لا تشغل خدمات عليه.
    

### الفرق بين Active و Pause و Drain

|الحالة|المعنى|
|---|---|
|`active`|يشغل tasks جديدة وحالية.|
|`pause`|لا يستقبل tasks جديدة، لكن الحالية تبقى تعمل.|
|`drain`|لا يستقبل tasks جديدة، والحالية تُنقل خارجه.|

### pause

إذا وضعت:

`docker node update --availability pause worker2`

فإن:

- الـ tasks الحالية تستمر.
    
- لكن أي replicas جديدة لن توضع على هذا السيرفر.
    

### drain

أما drain:

- يفرغ السيرفر تمامًا من الخدمات.
    

### كيف أرجعه للعمل؟

بعد انتهاء الصيانة:

`docker node update --availability active worker2`

الآن يمكن لـ Swarm استخدامه مجددًا.

### لماذا هذا مهم في الـ Production؟

تخيل أن لديك موقعًا عليه آلاف المستخدمين.

إذا أعدت تشغيل السيرفر مباشرة:

- ستتوقف الحاويات فجأة.
    
- قد يحدث انقطاع خدمة.
    

الطريقة الصحيحة:

- ضع الـ node في `drain`.
    
- انتظر حتى تنتقل الخدمات إلى Nodes أخرى.
    
- اعمل الصيانة.
    
- أعده إلى `active`.
    

وهذا يسمى:

- Graceful maintenance
    
- أو Node evacuation
    

### كيف يتحقق النقل؟

Swarm يحافظ على Desired State.

إذا كانت الخدمة:

`replicas = 6`

وعند وضع Node في drain توقفت 2 tasks، فإن Swarm يرى أن العدد أصبح:

`4`

فيقوم تلقائيًا بإنشاء taskين جديدتين على Nodes أخرى للوصول إلى:

`6`

### الخلاصة التي يجب أن تتذكرها

ما معنى drain؟

وضع الـ Node في حالة إخلاء (Evacuation) بحيث:

- لا تُشغَّل عليه أي مهام جديدة.
    
- وتُنقل المهام الحالية منه إلى Nodes أخرى.
    
- مع بقائه عضوًا في الكلاستر.
    

الأمر الأساسي:

`docker node update --availability drain NODE_NAME`

إعادته للخدمة:

`docker node update --availability active NODE_NAME`

فكّر فيها بهذه الجملة:

**Drain = \"أخرج هذا السيرفر من الخدمة بدون إيقاف الكلاستر أو التأثير على المستخدمين.\"**

وهذه من أكثر الأوامر استخدامًا في بيئات Docker Swarm الحقيقية أثناء الصيانة والتحديثات


---
---

