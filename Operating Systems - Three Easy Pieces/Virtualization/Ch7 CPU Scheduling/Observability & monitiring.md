إليك إعداد متكامل وجاهز للتشغيل مباشرة باستخدام **Docker Compose**. يشتمل المكدس على:

1. **Prometheus:** لجمع البيانات وحفظها.
    
2. **Node Exporter:** يقرأ مؤشرات الخادم المباشرة (CPU, RAM, Disk, Context Switches).
    
3. **Grafana:** لعرض اللوحات البيانية (Dashboards).
    

## 1. إنشاء ملف التهيئة `prometheus.yml`

أنشئ ملفاً باسم `prometheus.yml` في نفس مجلد العمل وضع فيه الإعدادات التالية ليتمكن Prometheus من قراءة بيانات Node Exporter:

YAML

```
global:
  scrape_interval: 5s # جمع البيانات كل 5 ثوانٍ لمراقبة فائقة الدقة

scrape_configs:
  - job_name: 'node_exporter'
    static_configs:
      - targets: ['node-exporter:9100']

  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']
```

## 2. ملف `docker-compose.yml`

أنشئ ملف `docker-compose.yml` بجانب ملف `prometheus.yml`:

YAML

```
version: '3.8'

services:
  prometheus:
    image: prom/prometheus:v2.51.0
    container_name: prometheus
    restart: unless-stopped
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.enable-lifecycle'

  node-exporter:
    image: prom/node-exporter:v1.7.0
    container_name: node-exporter
    restart: unless-stopped
    ports:
      - "9100:9100"
    volumes:
      - /proc:/host/proc:ro
      - /sys:/host/sys:ro
      - /:/rootfs:ro
    command:
      - '--path.procfs=/host/proc'
      - '--path.rootfs=/rootfs'
      - '--path.sysfs=/host/sys'
      - '--collector.filesystem.mount-points-exclude=^/(sys|proc|dev|host|etc)($$|/)'

  grafana:
    image: grafana/grafana:10.4.0
    container_name: grafana
    restart: unless-stopped
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_USER=admin
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana_data:/var/lib/grafana
    depends_on:
      - prometheus

volumes:
  prometheus_data:
  grafana_data:
```

## 3. خطوات التشغيل والإعداد السريع

1. **تشغيل الحاويات:**
    
    Bash
    
    ```
    docker compose up -d
    ```
    
2. **الدخول إلى Grafana:**
    
    - افتح المتصفح على `http://<SERVER_IP>:3000`
        
    - تسجيل الدخول: `admin` / `admin`
        
3. **ربط Prometheus مع Grafana:**
    
    - اذهب إلى **Connections** -> **Data Sources** -> **Add data source**.
        
    - اختر **Prometheus**.
        
    - ضع الرابط في خانة URL: `http://prometheus:9090` ثم اضغط **Save & Test**.
        
4. **استيراد Dashboard جاهز لـ Node Exporter:**
    
    - اذهب إلى **Dashboards** -> **New** -> **Import**.
        
    - أدخل المعرف القياسي الشهير **`1860`** (Node Exporter Full Dashboard) واضغط **Load**.
        
    - اختر الـ Data Source الذي أضفته (Prometheus) ثم اضغط **Import**.
        

ستظهر لك فوراً لوحة قيادة متكاملة تعرض الـ CPU Usage, Memory, Disk I/O, **والـ Context Switches** بوضوح.



لإضافة **`postgres-exporter`** لمراقبة أقفال قاعدة البيانات (Locks, Deadlocks, Active Connections, و Slow Queries)، نحتاج لتعديل الإعدادات في 3 أماكن بسيطة:

1. **إضافة خدمة `postgres-exporter` إلى `docker-compose.yml`**.
    
2. **إضافة Job جديد في `prometheus.yml`** ليتولى سحب المؤشرات من الخادم.
    
3. **مراعاة الصلاحيات داخل PostgreSQL** حتى يتمكن الـ Exporter من قراءة جداول النظام (`pg_stat_activity`, `pg_locks`).
    

## 1. تعديل ملف `docker-compose.yml`

أضف خدمة `postgres-exporter` إلى الملف الحالي. لاحظ استخدام المتغير `DATA_SOURCE_NAME` للاتصال بقاعدة البيانات:

YAML

```
version: '3.8'

services:
  prometheus:
    image: prom/prometheus:v2.51.0
    container_name: prometheus
    restart: unless-stopped
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.enable-lifecycle'

  node-exporter:
    image: prom/node-exporter:v1.7.0
    container_name: node-exporter
    restart: unless-stopped
    ports:
      - "9100:9100"
    volumes:
      - /proc:/host/proc:ro
      - /sys:/host/sys:ro
      - /:/rootfs:ro
    command:
      - '--path.procfs=/host/proc'
      - '--path.rootfs=/rootfs'
      - '--path.sysfs=/host/sys'
      - '--collector.filesystem.mount-points-exclude=^/(sys|proc|dev|host|etc)($$|/)'

  postgres-exporter:
    image: prometheuscommunity/postgres-exporter:v0.15.0
    container_name: postgres-exporter
    restart: unless-stopped
    ports:
      - "9187:9187"
    environment:
      # صيغة الاتصال: postgresql://[user]:[password]@[host]:[port]/[dbname]?sslmode=disable
      # إذا كانت قاعدة البيانات تعمل في حاوية Docker أخرى على نفس الشبكة، استبدل host باسم الحاوية
      - DATA_SOURCE_NAME="postgresql://postgres:your_db_password@host.docker.internal:5432/postgres?sslmode=disable"
      # تفعيل جمع بيانات الأقفال والجلسات بوضوح
      - PG_EXPORTER_AUTO_DISCOVER_DATABASES=true
    extra_hosts:
      - "host.docker.internal:host-gateway" # لتمكين الحاوية من الوصول لـ Postgres إذا كان يعيش على الخادم المحلي (Host)

  grafana:
    image: grafana/grafana:10.4.0
    container_name: grafana
    restart: unless-stopped
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_USER=admin
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana_data:/var/lib/grafana
    depends_on:
      - prometheus

volumes:
  prometheus_data:
  grafana_data:
```

## 2. تحديث ملف `prometheus.yml`

أضف الـ Target الخاص بـ `postgres-exporter` تحت `scrape_configs`:

YAML

```
global:
  scrape_interval: 5s

scrape_configs:
  - job_name: 'node_exporter'
    static_configs:
      - targets: ['node-exporter:9100']

  - job_name: 'postgres_exporter'
    static_configs:
      - targets: ['postgres-exporter:9187']

  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']
```

## 3. منح الصلاحيات داخل PostgreSQL (خطوة حاسمة ⚠️)

لكي يتمكن المستعمل الخاص بـ Exporter من قراءة الجداول الحساسة الخاصة بالأقفال (`pg_locks` و `pg_stat_activity`) دون مشاكل صلاحيات، نَفِّذ الأمر التالي داخل قاعدة بيانات PostgreSQL:

SQL

```
-- منح صلاحيات قراءة مؤشرات الأداء والمراقبة
GRANT pg_read_all_stats TO postgres;
```

## 4. إضافة Dashboard الـ Locks و Deadlocks في Grafana

1. أعد تشغيل الحاويات:
    
    Bash
    
    ```
    docker compose up -d
    ```
    
2. ادخل إلى **Grafana** (`http://<SERVER_IP>:3000`).
    
3. اذهب إلى **Dashboards** -> **Import**.
    
4. استورد أحد أفضل اللوحات المخصصة لقواعد بيانات PostgreSQL عبر إدخال المعرف القياسي:
    
    - **`9628`** (PostgreSQL Database Overview) أو **`455`** (PostgreSQL Metrics).
        
5. اضغط **Load** واختر **Prometheus** كمصدر بيانات.
    

### المؤشرات التي ستراقبها فوراً (Key Metrics):

- **`pg_stat_database_deadlocks`**: لعدّ حالات الـ Deadlocks اللحظية.
    
- **`pg_locks_count`**: لمراقبة توزيع الأقفال المفتوحة وأنواعها (`ExclusiveLock`, `RowShareLock`, الخ).
    
- **`pg_stat_activity_count`**: لمراقبة الجلسات المنتظرة (`waiting`) والجلسات المعلقة داخل Transaction (`idle in transaction`).



# [Q1.] هل هذه تعمل على ان odoo on systemd and also postgres ?

**نعم، تعمل تماماً 100%!**

هذا الإعداد صُمم خصيصاً لهذه الحالة: **أن تظل المراقبة (Grafana / Prometheus) داخل Docker لسهولة إدارتها، بينما يعمل Odoo و PostgreSQL مباشرة على السيرفر الرئيسي كخدمات Systemd.**

إليك كيف يعمل كل جزء منه مع خدمات הـ Systemd على السيرفر الرئيسي (Host):

## 1. كيف يراقب `postgres-exporter` قاعدة البيانات على Systemd؟

في ملف `docker-compose.yml` أضفنا سطرين محوريين:

YAML

```
extra_hosts:
  - "host.docker.internal:host-gateway"
```

- **طريقة العمل:** هذا السطر يخبر حاوية Docker بأن العنوان `host.docker.internal` يشير مباشرة إلى **السيرفر الرئيسي (Host OS)** حيث تعمل خدمة `postgresql.service`.
    
- **النتيجة:** تتصل الحاوية بـ PostgreSQL عبر البورت `5432` الخاص بالسيرفر كأنها تطبيق خارجي متصل بالشبكة.
    

### ⚠️ ملاحظة مهمة لإعدادات PostgreSQL على Host:

لكي تقبل قاعدة البيانات PostgreSQL على Systemd الاتصال من حاوية Docker، تأكد من خطوتين في ملفات التهيئة:

1. **في ملف `/etc/postgresql/XX/main/postgresql.conf`:**
    
    Ini, TOML
    
    ```
    listen_addresses = '*'   # أو إضافة عنوان IP الخاص بـ docker bridge
    ```
    
2. **في ملف `/etc/postgresql/XX/main/pg_hba.conf`:**
    
    أضف هذا السطر لتقبل قاعدة البيانات الاتصال من شبكة Docker الداخلية:
    
    Plaintext
    
    ```
    # Allow Docker containers to connect for monitoring
    host    all             postgres        172.17.0.0/16           md5
    ```
    
    _(ثم أعد تحميل الخدمة: `sudo systemctl reload postgresql`)_
    

## 2. كيف يراقب `node-exporter` الـ CPU والـ RAM والـ Context Switches للسيرفر؟

قد تتساءل: _لو كان `node-exporter` داخل حاوية، هل سيقيس موارد الحاوية أم السيرفر الرئيسي؟_

**سيقيس موارد السيرفر الرئيسي كلياً!** والسر يكمن في مجلدات الـ Volumes التي مررناها له:

YAML

```
volumes:
  - /proc:/host/proc:ro
  - /sys:/host/sys:ro
  - /:/rootfs:ro
```

هذه السطور تجعل الحاوية تقرأ ملفات بالنظام اللحظية (`/proc` و `/sys`) من كيرنل Linux الخاص بالسيرفر الرئيسي، وبالتالي ستعرض لك في Grafana:

- الـ CPU والـ RAM الحقيقي للسيرفر.
    
- الـ Context Switches الخاصة بالـ Linux Kernel بالكامل.
    
- استهلاك خدمات `odoo-web.service` و `odoo-background.service` الحقيقي!
    

## 📊 الخلاصة

هذا التصميم هو **الأفضل والأكثر نضافة (Clean Architecture)**:

- لا نلوث السيرفر الرئيسي بتثبيت حزم وقواعد بيانات إضافية لـ Grafana و Prometheus.
    
- نظام المراقبة معزول داخل Docker ومستقر.
    
- نظام Odoo و Postgres يواصلان عملهما على Systemd بأعلى أداء وبدون أي تغيير في المعمارية.

---

# [Q2.] كيف أضيف أداة cAdvisor إلى docker-compose لمراقبة الحاويات نفسها بجانب السيرفر؟

لإضافة أداة **cAdvisor** (من تطوير Google) إلى المكدس، سنقوم بدمجها للحصول على مراقبة دقيقة لموارد كل حاوية Docker تعمل على السيرفر (مثل استهلاك الـ CPU والـ RAM والـ Network I/O لكل Container بشكل منفصل).

نحتاج إلى 3 خطوات متكاملة:

## 1. تعديل ملف `docker-compose.yml`

أضف خدمة `cadvisor` إلى الملف الحالي. تعتمد cAdvisor على الوصول لمجلدات محرك Docker والنظام (`/var/run`, `/var/lib/docker`, `/sys`) بقراءة فقط `:ro`:

YAML

```
version: '3.8'

services:
  prometheus:
    image: prom/prometheus:v2.51.0
    container_name: prometheus
    restart: unless-stopped
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.enable-lifecycle'

  node-exporter:
    image: prom/node-exporter:v1.7.0
    container_name: node-exporter
    restart: unless-stopped
    ports:
      - "9100:9100"
    volumes:
      - /proc:/host/proc:ro
      - /sys:/host/sys:ro
      - /:/rootfs:ro
    command:
      - '--path.procfs=/host/proc'
      - '--path.rootfs=/rootfs'
      - '--path.sysfs=/host/sys'
      - '--collector.filesystem.mount-points-exclude=^/(sys|proc|dev|host|etc)($$|/)'

  postgres-exporter:
    image: prometheuscommunity/postgres-exporter:v0.15.0
    container_name: postgres-exporter
    restart: unless-stopped
    ports:
      - "9187:9187"
    environment:
      - DATA_SOURCE_NAME="postgresql://postgres:your_db_password@host.docker.internal:5432/postgres?sslmode=disable"
      - PG_EXPORTER_AUTO_DISCOVER_DATABASES=true
    extra_hosts:
      - "host.docker.internal:host-gateway"

  cadvisor:
    image: gcr.io/cadvisor/cadvisor:v0.49.1
    container_name: cadvisor
    restart: unless-stopped
    ports:
      - "8080:8080"
    volumes:
      - /:/rootfs:ro
      - /var/run:/var/run:ro
      - /sys:/sys:ro
      - /var/lib/docker/:/var/lib/docker:ro
      - /dev/disk/:/dev/disk:ro
    devices:
      - /dev/kmsg

  grafana:
    image: grafana/grafana:10.4.0
    container_name: grafana
    restart: unless-stopped
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_USER=admin
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana_data:/var/lib/grafana
    depends_on:
      - prometheus

volumes:
  prometheus_data:
  grafana_data:
```

## 2. تحديث ملف `prometheus.yml`

أضف Job جديد باسم `cadvisor` حتى يقوم Prometheus بسحب مقاييس الحاوية:

YAML

```
global:
  scrape_interval: 5s

scrape_configs:
  - job_name: 'node_exporter'
    static_configs:
      - targets: ['node-exporter:9100']

  - job_name: 'postgres_exporter'
    static_configs:
      - targets: ['postgres-exporter:9187']

  - job_name: 'cadvisor'
    static_configs:
      - targets: ['cadvisor:8080']

  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']
```

## 3. التشغيل واختيار لوحة Grafana

1. أعد تشغيل المكدس:
    
    Bash
    
    ```
    docker compose up -d
    ```
    
2. ادخل إلى **Grafana** (`http://<SERVER_IP>:3000`).
    
3. اذهب إلى **Dashboards** -> **Import**.
    
4. أدخل إحدى اللوحات الجاهزة الخاصة بـ cAdvisor عبر المعرف:
    
    - **`14282`** (CADVISOR Exporter Dashboard) - تعطي تحليلاً شاملاً لاستخدام الحاويات للموارد.
        
    - **`893`** (Docker and system monitoring) - تمزج بين بيانات Node Exporter و cAdvisor.
        
5. اختر **Prometheus** واضغط **Import**.
    

### الفرق الرئيسي الآن في التغطية الشاملة:

|**الأداة**|**ما تعكسه على الشاشة**|
|---|---|
|**Node Exporter**|الموارد الكلية للسيرفر الفيزيائي/الافتراضي (Host Level).|
|**Postgres Exporter**|الأقفال، الجلسات والـ Deadlocks الخاصة بقاعدة البيانات.|
|**cAdvisor**|الاستهلاك الدقيق لكل حاوية Docker فردية (Grafana, Prometheus, Postgres-exporter, إلخ).|



----

# [Q3.] كيف أضيف Alertmanager ليرسل تنبيهات على تليجرام عند وصول استهلاك الـ CPU أو الـ RAM إلى 90%؟

