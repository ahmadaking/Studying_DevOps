كتابة ملف YAML لـ Docker Swarm (واللي غالباً بيكون ملف `docker-compose.yml` عادي بنعمله Deploy كـ Stack) قريبة جداً من ملفات Docker Compose العادية، لكن الاختلاف الجوهري إننا بنضيف قسم اسمه `deploy` تحت كل خدمة (Service) عشان نتحكم في خصائص الـ Swarm زي عدد النسخ (Replicas) وأماكن تشغيلها.

إليك شرح مبسط لمكونات الملف مع مثال عملي تقدر تستخدمه كبداية.

## الهيكل الأساسي للملف

ملف الـ YAML لـ Docker Swarm بيتكون من 4 أجزاء رئيسية:

1. **Version:** إصدار الملف (يُفضل استخدام `3.8` أو أحدث لأنه بيدعم كل خصائص Swarm).
    
2. **Services:** الخدمات أو التطبيقات اللي هتشغلها (زي سيرفر الويب، أو قاعدة البيانات).
    
3. **Networks:** الشبكات اللي هتربط الخدمات ببعض (في Swarm بنستخدم نوع اسمه `overlay` عشان يربط الأجهزة ببعضها).
    
4. **Volumes:** مساحات التخزين لحفظ البيانات بشكل دائم.
    

## مثال عملي (تطبيق Nginx مع Redis)

ده مثال لملف `docker-compose.yml` بيشغل سيرفر ويب (Nginx) وقاعدة بيانات (Redis):

YAML

```
version: '3.8'

services:
  web:
    image: nginx:latest
    ports:
      - "80:80"
    networks:
      - my_overlay_net
    deploy:
      replicas: 3
      update_config:
        parallelism: 1
        delay: 10s
      restart_policy:
        condition: on-failure
      placement:
        constraints:
          - "node.role == worker"

  redis:
    image: redis:alpine
    networks:
      - my_overlay_net
    deploy:
      replicas: 1
      placement:
        constraints:
          - "node.role == manager"

networks:
  my_overlay_net:
    driver: overlay
```

## شرح أهم الإعدادات الخاصة بـ Swarm (قسم الـ `deploy`)

الجزء ده هو اللي بيفرق بين ملف الـ Compose العادي وملف الـ Swarm:

- **`replicas`:** بتحدد عدد النسخ اللي عايز تشغلها من الخدمة. في المثال فوق، طلبنا 3 نسخ من Nginx، فالـ Swarm هيوزعهم على السيرفرات المتاحة عشان يتحملوا ضغط الزيارات.
    
- **`update_config`:** بتنظم إزاي تعمل تحديث للتطبيق بدون ما يقع (Zero Downtime).
    
    - `parallelism: 1` معناها حدّث كونتينر واحد بس في المرة.
        
    - `delay: 10s` معناها استنى 10 ثواني بين تحديث كل كونتينر والتاني.
        
- **`restart_policy`:** بتحدد إمتى الـ Swarm يعيد تشغيل الكونتينر. `condition: on-failure` معناها عيده لو حصل فيه عطل أو قفل فجأة.
    
- **`placement`:** بتتحكم في "مكان" تشغيل الخدمة.
    
    - `node.role == worker`: بتجبر الـ Swarm إنه يشغل الـ Nginx على أجهزة الـ Workers بس.
        
    - `node.role == manager`: بتخلي الـ Redis يشتغل على جهاز الـ Manager الأساسي.
        

## إزاي تشغل الملف ده؟

عكس الـ Compose العادي اللي بنستخدم معاه `docker-compose up`، في الـ Swarm بنستخدم الأمر ده:

Bash

```
docker stack deploy -c docker-compose.yml my_app_stack
```

_(مع تغيير `my_app_stack` لأي اسم تختاره للتطبيق بتاعك)._