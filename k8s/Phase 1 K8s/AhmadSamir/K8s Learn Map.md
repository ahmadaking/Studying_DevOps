بص، خلينا نقسم تعلُّم **Kubernetes (K8s)** لمستويات واضحة، من أول ما تعرف تشغّل Container لحد ما تبقى مهندس Kubernetes أو Platform Engineer قادر يدير بيئة Production حقيقية.

هرتّبهولك من منظور سوق العمل، مش مجرد ترتيب كورس، وهقولك في كل مستوى إيه اللي المفروض تعرفه، وإمتى تعتبر نفسك خلصته، وإيه اللي يفتح لك المستوى اللي بعده.

# أولًا: خريطة مستويات تعلُّم Kubernetes

|المستوى|الاسم|النتيجة المطلوبة|الوقت التقريبي|
|---|---|---|---|
|0|Container Fundamentals|تفهم Docker والـ Containers|حسب مستواك|
|1|Kubernetes Fundamentals|تشغّل وتدير تطبيقات بسيطة|2–4 أسابيع|
|2|Kubernetes Administrator|تدير Cluster وتفهم مكوناته|4–8 أسابيع|
|3|Production Workloads|تشغّل تطبيقات بشكل Production-ready|4–8 أسابيع|
|4|Kubernetes Networking & Storage|تفهم الشبكات والتخزين بعمق|3–6 أسابيع|
|5|Production Operations & Troubleshooting|تحل مشاكل حقيقية في Production|6–12 أسبوعًا|
|6|Advanced Kubernetes & Platform Engineering|تصمم منصات تشغيل متكاملة|عدة أشهر|
|7|Kubernetes Specialist|تتخصص في مجال متقدم|حسب التخصص|

**ملحوظة:** الأوقات دي تقديرات للتعلُّم والممارسة، مش ضمان إنك هتبقى جاهز للشغل بعد عدد معين من الأسابيع. المستويات متداخلة، ومش لازم تخلص كل مستوى بالكامل قبل ما تبدأ اللي بعده.

خلينا نفصّل كل مستوى.

---

# المستوى 0: Container Fundamentals

### الهدف

تفهم التطبيق بيتشغّل إزاي داخل Container، وإيه الفرق بين تشغيله على سيرفر عادي وتشغيله داخل Kubernetes.

### المفروض تعرف:

- Linux processes وsignals.
- Docker images وcontainers.
- Dockerfile وimage layers.
- Volumes وnetworks.
- Environment variables.
- Container logs وexit codes.
- Resource limits بصورة مبدئية.
- أساسيات YAML.
- أساسيات Linux networking.

### التطبيق العملي

تشغّل تطبيق مكوّن من:

- Flask أو أي Web Application.
- PostgreSQL.
- Nginx.
- Docker Compose.

وتعرف تحل مشاكل زي:

- التطبيق مش قادر يتصل بقاعدة البيانات.
- الـ Container بيخرج بعد التشغيل.
- الـ Volume مش بيحفظ البيانات.
- التطبيق شغال داخل الـ Container لكن مش متاح من الخارج.

**حدود المستوى:** مش مطلوب تبقى Docker Expert. المطلوب تفهم الـ Containers بما يكفي علشان تستوعب Kubernetes.

---

# المستوى 1: Kubernetes Fundamentals

ده أول مستوى حقيقي في Kubernetes.

### الهدف

تقدر تنشر Application على Cluster وتفهم إزاي Kubernetes بيديرها.

### الموضوعات الأساسية

|المجال|المفاهيم|
|---|---|
|Architecture|Cluster, Control Plane, Worker Nodes|
|Workloads|Pod, ReplicaSet, Deployment|
|Networking|Service, ClusterIP, NodePort|
|Configuration|ConfigMap, Secret|
|Scheduling|Labels, Selectors, Namespaces|
|Storage|PV, PVC, StorageClass|
|CLI|kubectl get, describe, logs, exec, apply|
|Troubleshooting|Events, CrashLoopBackOff, ImagePullBackOff|

### المفروض تعرف تعمل إيه؟

1. تنشئ Deployment لتطبيق.
2. تشغّل أكثر من Replica.
3. تعرض التطبيق باستخدام Service.
4. تغيّر عدد الـ Replicas.
5. تعمل Update لإصدار جديد.
6. تعمل Rollback.
7. تربط التطبيق بـ ConfigMap وSecret.
8. تربط التطبيق بـ PersistentVolumeClaim.
9. تفهم ليه Pod في حالة Pending.
10. تتتبّع مشكلة باستخدام kubectl describe وkubectl logs.

### إمتى تعتبر نفسك خلصت المستوى ده؟

لما تقدر تنشر تطبيق من الصفر باستخدام ملفات YAML، وتفهم حالة كل Resource، وتحل المشاكل الأساسية من غير ما تنسخ الحل من الإنترنت.

**المستوى ده يؤهلك لإيه؟**

يؤهلك تبدأ تتعامل مع Kubernetes في بيئة تطوير أو معمل عملي، لكنه لوحده مش كفاية علشان تدير Production Cluster.

---

# المستوى 2: Kubernetes Administrator

هنا بتنتقل من مجرد استخدام Kubernetes إلى فهم إزاي الـ Cluster نفسه بيشتغل.

### الهدف

تفهم مكونات Kubernetes الداخلية، وإزاي الـ Control Plane بيتحكم في الـ Workloads.

### الموضوعات

**1. Control Plane**

- API Server.
- etcd.
- Scheduler.
- Controller Manager.
- Reconciliation Loop.

**2. Worker Node**

- kubelet.
- Container Runtime.
- kube-proxy، مع فهم إن بعض الشبكات تستخدم بدائل له.
- علاقة Kubernetes بـ containerd.

**3. Scheduling**

- Requests وLimits.
- Node Selectors.
- Node Affinity.
- Taints وTolerations.
- Pod Affinity وAnti-Affinity.
- Priority Classes.

**4. Access Control**

- ServiceAccounts.
- Roles وClusterRoles.
- RoleBindings وClusterRoleBindings.
- RBAC.
- أساسيات Kubernetes Authentication وAuthorization.

**5. Cluster Management**

- Cluster lifecycle.
- Node maintenance.
- Drain وCordon.
- Version upgrades.
- Backup وRestore لـ etcd.
- Certificate management.
- أساسيات High Availability.

### التطبيق العملي

لازم تقدر:

- تفهم إيه اللي بيحصل من وقت إنشاء Pod لحد ما يشتغل.
- تفسر ليه Pod مش بيتعمله Scheduling.
- تشخّص مشكلة في Node.
- تكتشف نقص صلاحيات ServiceAccount.
- تعمل Drain لـ Node وتفهم تأثيره.
- تشرح إيه اللي يحصل لو الـ Control Plane أو etcd واجه مشكلة.
- تفهم الفرق بين إدارة الـ Cluster وإدارة التطبيقات اللي جواه.

### الحد الفاصل

في المستوى الأول، أنت بتدير الـ Resources اللي Kubernetes بيشغّلها.

في المستوى الثاني، أنت بتفهم وتدير آليات الـ Cluster نفسه.

**مهم:** مش لازم تكون قادر تبني Cluster ضخم من الصفر علشان تقول إنك فهمت أساسيات الإدارة. لكن لو مستهدف Kubernetes Administrator، فلازم يكون عندك تطبيق عملي على إدارة الـ Nodes والـ Access والـ Cluster lifecycle.

---

# المستوى 3: Production Workloads

ده مستوى مهم جدًا لمهندس DevOps؛ لأن تشغيل تطبيق بنجاح مش معناه إنه جاهز للـ Production.

### الهدف

تشغّل تطبيق يقدر يتحمل الأعطال والتحديثات وإعادة التشغيل، مع إدارة موارده بصورة صحيحة.

### الموضوعات

**Application Reliability**

- Liveness Probes.
- Readiness Probes.
- Startup Probes.
- Graceful Shutdown.
- Rolling Updates.
- Rollbacks.
- Pod Disruption Budgets.

**Resource Management**

- CPU وMemory Requests.
- CPU وMemory Limits.
- OOMKilled.
- ResourceQuota.
- LimitRange.
- HPA.

**Configuration & Security**

- فصل إعدادات التطبيق عن الـ Image.
- إدارة Secrets.
- Security Context.
- Run as Non-root.
- Container capabilities.
- أساسيات Pod Security Standards.

**Deployment Management**

- Helm.
- Helm Charts.
- Values Files.
- فصل إعدادات Development وStaging وProduction.
- أساسيات Kustomize.

### المشروع المطلوب

انشر تطبيقًا يتكوّن من:

- Frontend أو Nginx.
- Backend API.
- PostgreSQL.
- ConfigMaps وSecrets.
- Persistent Storage.
- Health Probes.
- Resource Requests وLimits.
- Helm Chart.
- Monitoring أساسي.

واختبر سيناريوهات مثل:

- موت Pod.
- فشل Health Check.
- إصدار جديد فيه Bug.
- استهلاك الذاكرة بصورة كبيرة.
- زيادة الحمل على التطبيق.

**حدود المستوى:** أنت هنا بتتعلم تشغيل التطبيقات بشكل احترافي، لكن ده لا يعني إنك أصبحت خبيرًا في إدارة Kubernetes على مستوى البنية التحتية بالكامل.

---

# المستوى 4: Kubernetes Networking & Storage

هنا لازم تبدأ تفهم الشبكات والتخزين بصورة أعمق؛ لأنهم من أكثر الأجزاء اللي بتظهر فيها مشاكل معقدة.

## أولًا: Networking

تتعلم:

- Pod Networking.
- CNI.
- CoreDNS.
- Service Discovery.
- ClusterIP وNodePort وLoadBalancer.
- Ingress Controllers.
- Gateway API ومتى تحتاجه.
- Network Policies.
- Service-to-Service Communication.
- أساسيات CNI implementations مثل Cilium أو Calico.

وتفهم الفرق بين:

- Kubernetes Service.
- Ingress Resource.
- Ingress Controller.
- External Load Balancer.

## ثانيًا: Storage

تتعلم:

- Persistent Volumes وPersistentVolumeClaims.
- StorageClasses.
- Dynamic Provisioning.
- Access Modes.
- Reclaim Policies.
- Volume Binding Modes.
- CSI Drivers.
- StatefulSets.
- أساسيات Backup وRestore للبيانات.

### التطبيق العملي

لازم تقدر تشخّص حالات زي:

- Pod لا يستطيع الوصول إلى Service.
- DNS resolution فاشل.
- NetworkPolicy بتمنع الاتصال.
- PVC في حالة Pending.
- StorageClass لا تستطيع توفير Volume.
- StatefulSet لا يستطيع تشغيل Pod.
- التطبيق يفقد البيانات بعد إعادة إنشاء Pod.

### نقطة مهمة مرتبطة باللي بتدرسه حاليًا

أنت لما تراجع StorageClass وPVC وPV، أو تحاول تفهم تأثير ClusterRoleBinding والصلاحيات على الأحداث، فأنت بتتعامل مع أجزاء فعلية من المستوى الأول والثاني.

لكن **فهم الـ YAML وحده مش كفاية**؛ لازم تقدر تربط بين الـ Events والـ Controllers والـ Permissions والـ Resources المتأثرة، وتحدد السبب الحقيقي للمشكلة.

---

# المستوى 5: Production Operations & Troubleshooting

**ده المستوى اللي بيبدأ فيه الفرق الحقيقي بين شخص خلص كورس Kubernetes ومهندس يقدر يتعامل مع مشاكل Production.**

### الهدف

تقدر تحافظ على استقرار التطبيقات والـ Cluster، وتحدد سبب المشاكل بدل ما تكتفي بإعادة تشغيل الـ Pods.

### الموضوعات

**Observability**

- Prometheus.
- Grafana.
- Metrics Server.
- Kubernetes Metrics.
- Centralized Logging.
- Alerting.
- Distributed Tracing بصورة مبدئية.

**Troubleshooting**

- Pod Scheduling Failures.
- OOMKilled.
- Node Pressure.
- DNS Failures.
- Network Failures.
- Storage Failures.
- RBAC Issues.
- API Server Availability.
- Certificate Problems.

**Reliability**

- High Availability.
- Failure Domains.
- Availability Objectives.
- Capacity Planning.
- Resource Optimization.
- Disaster Recovery.
- Backup and Restore.

**Security**

- Least Privilege.
- RBAC Design.
- Secrets Management.
- Image Security Scanning.
- Admission Control.
- Network Segmentation.
- Kubernetes Audit Logs.

### التطبيق العملي

تعمل معملًا فيه تطبيق حقيقي، ثم تتعمّد إدخال أعطال مثل:

- سحب صلاحية من ServiceAccount.
- تعطيل DNS.
- وضع Memory Limit منخفض.
- إضافة NetworkPolicy تمنع الاتصال.
- استخدام StorageClass غير مناسبة.
- إيقاف Worker Node.
- نشر إصدار جديد معطوب.

وتكتب Runbook لكل مشكلة يوضح:

1. الأعراض.
2. خطوات التشخيص.
3. السبب الجذري.
4. طريقة الإصلاح.
5. كيفية منع تكرار المشكلة.

### إمتى تعتبر نفسك وصلت للمستوى ده؟

لما تقدر تشخّص مشاكل لم تتدرّب عليها بنفس السيناريو من قبل، باستخدام فهمك للـ Architecture والأدوات المتاحة، وتعرف تقيّم تأثير الإصلاح على باقي النظام.

وده مستوى مهم جدًا لو مستهدف وظائف DevOps أو SRE تتعامل مع Kubernetes فعليًا.

---

# المستوى 6: Advanced Kubernetes & Platform Engineering

في المرحلة دي، أنت مش بس بتشغّل تطبيقات على Kubernetes؛ أنت بتبدأ تصمّم طريقة تشغيل التطبيقات للفرق المختلفة.

### الموضوعات

**CI/CD & GitOps**

- GitHub Actions أو GitLab CI.
- Argo CD.
- Flux.
- GitOps Workflows.
- Automated Deployments.
- Progressive Delivery.
- Canary وBlue-Green Deployments.

**Platform Engineering**

- Internal Developer Platforms.
- Self-Service Deployments.
- Golden Paths.
- Standardized Application Templates.
- Multi-Environment Management.

**Advanced Kubernetes**

- Custom Resource Definitions (CRDs).
- Custom Controllers.
- Operators.
- Admission Webhooks.
- Advanced Scheduling.
- Multi-Cluster Management.
- Multi-Tenancy.
- Advanced Policy Management.

**Security & Service Communication**

- Policy as Code.
- Workload Identity.
- Secrets Management Integrations.
- Service Mesh عند الحاجة، مثل Istio أو Linkerd.

### مشروع المستوى

تصمم منصة تسمح للمطور إنه:

1. يرفع الكود إلى Git.
2. يحصل على CI Pipeline.
3. يتبني Docker Image.
4. تتفحص الصورة أمنيًا.
5. تتنشر الصورة إلى Registry.
6. يتحدّث تعريف التطبيق في Git.
7. يتولى Argo CD النشر إلى Kubernetes.
8. تتراقب حالة التطبيق.
9. يحصل الفريق على Logs وMetrics وAlerts.

مع صلاحيات مناسبة وفصل بين البيئات، وإمكانية Rollback واضحة.

**مش مطلوب تتعلم كل الأدوات دي مع بعض.** اختار الأدوات بناءً على المشكلة اللي بتحلها؛ مثلًا مش كل تطبيق محتاج Service Mesh، ومش كل فريق محتاج يبني Internal Developer Platform.

---

# المستوى 7: التخصص المتقدم

هنا مش لازم تتعلم كل حاجة. تختار المسار اللي يناسب نوع الوظائف اللي عايزها.

|التخصص|هتتعمق في إيه؟|الوظائف المحتملة|
|---|---|---|
|Kubernetes Administration|Cluster Lifecycle وetcd وNetworking وUpgrades|Kubernetes Administrator|
|Site Reliability Engineering|Reliability وIncident Response وSLOs|SRE|
|Platform Engineering|Developer Platforms وGitOps وAutomation|Platform Engineer|
|Cloud-Native Networking|CNI وeBPF وCilium وNetwork Troubleshooting|Cloud-Native Network Engineer|
|Kubernetes Security|RBAC وAdmission Control وPolicies وRuntime Security|Cloud-Native Security Engineer|
|Cloud Infrastructure|Cloud Networking وIAM وManaged Kubernetes|Cloud/DevOps Engineer|
|Kubernetes Development|Go وControllers وOperators وCRDs|Kubernetes Engineer|

مش معنى إنك وصلت للمستوى السادس إنك لازم تدرس كل التخصصات دي.

الطبيعي إنك تبني أساسًا قويًا، وبعدها تختار التخصص اللي يخدم مسارك المهني.

---

# ثانيًا: إيه الحد المطلوب للتوظيف في كل مرحلة؟

خلينا نربط مستويات التعلم بالوظائف.

|مستوى التعلم|الوظائف اللي ممكن تبدأ تستهدفها|هل المستوى وحده كفاية؟|
|---|---|---|
|1|Junior DevOps في بيئات بسيطة|غالبًا لا، إلا لو الوظيفة تدريبية أو متطلباتها محدودة|
|2|Junior/Mid DevOps في بعض البيئات|تحتاج Linux وNetworking وCI/CD وخبرة عملية|
|3|DevOps Engineer يتعامل مع Kubernetes Workloads|مستوى عملي جيد كبداية|
|4|DevOps أو Cloud Engineer بمتطلبات Kubernetes أقوى|يعتمد على بقية المهارات والخبرة|
|5|DevOps/SRE يتعامل مع Production Kubernetes|أقوى من ناحية التشغيل والتشخيص|
|6|Platform Engineer أو DevOps متقدم|يحتاج خبرة فعلية في بناء وتشغيل الأنظمة|
|7|Specialist Roles|تعتمد على عمق التخصص والخبرة|

**خلي بالك:** الشركات مش بتوظّفك على أساس إنك خلصت Level 4. الجدول ده بيربط المهارات بالوظائف بصورة تقريبية، وليس تصنيفًا رسميًا لسوق العمل.

---

# ثالثًا: إيه اللي أنصحك بيه أنت تحديدًا؟

بناءً على خلفيتك في DevOps، وشغلك مع Linux وNginx وPostgreSQL وGitHub Actions وMonitoring، فأنا مش شايف إنك محتاج تبدأ رحلة Kubernetes من الصفر وكأنك لسه بتتعلم IT.

أنت محتاج تبني الجزء الناقص عندك: **Kubernetes Architecture، والـ Networking والـ Storage والـ Scheduling والـ Troubleshooting، ثم تشغيل التطبيقات بصورة Production-ready.**

أنصحك تمشي بالترتيب ده:

### المرحلة الأولى: أتقن الأساسيات

- Pods وDeployments وReplicaSets.
- Services.
- ConfigMaps وSecrets.
- Namespaces وLabels وSelectors.
- PV وPVC وStorageClass.
- RBAC وServiceAccounts.

**معيار النجاح:** تقدر تنشر تطبيق كامل وتفسر الـ Events وتحل المشاكل الأساسية.

### المرحلة الثانية: افهم ما وراء الأوامر

- API Server.
- etcd.
- Scheduler.
- Controller Manager.
- kubelet.
- Container Runtime.
- Reconciliation Loop.

**معيار النجاح:** لما تعمل kubectl apply، تقدر تشرح إيه اللي بيحصل من وقت إرسال الطلب لحد ما التطبيق يشتغل.

### المرحلة الثالثة: اتعلم تشغيل التطبيقات بشكل احترافي

- Probes.
- Requests وLimits.
- Rolling Updates.
- HPA.
- Helm.
- Security Context.
- Persistent Storage.

**معيار النجاح:** تقدر تنشر تطبيق، وتحدّثه، وتتعامل مع الأعطال المتوقعة، من غير ما تفقد البيانات أو تكسر الخدمة بسبب إعدادات غير مناسبة.

### المرحلة الرابعة: أتقن التشخيص

- Networking.
- DNS.
- Network Policies.
- RBAC Troubleshooting.
- Storage Troubleshooting.
- Monitoring وLogging.

**معيار النجاح:** تقدر تحلل مشكلة غير مألوفة وتصل إلى Root Cause بدل ما تعتمد على حلول محفوظة.

### المرحلة الخامسة: اربط Kubernetes بخبرتك السابقة

استخدم:

- GitHub Actions للـ CI.
- Container Registry لتخزين الصور.
- Helm لإدارة تعريفات التطبيقات.
- Argo CD لتطبيق GitOps.
- Prometheus وGrafana للمراقبة.
- Nginx أو Ingress Controller لتوجيه الطلبات، حسب تصميم المعمل.

وبعدها نفّذ مشروعًا متكاملًا ووثّق القرارات والمشاكل التي واجهتك.

---

# رابعًا: هل لازم تتعلم Kubernetes كله علشان تشتغل؟

**لا. ودي نقطة مهمة جدًا في وضعك الحالي.**

لو هدفك تلاقي شغل DevOps أفضل في أسرع وقت، فمش منطقي تأجل التقديم على الوظائف لحد ما تخلص كل Kubernetes.

أنا أقترح تقسيم الهدف إلى ثلاثة حدود:

**الحد الأول — Kubernetes Fundamentals**

تقدر تتعامل مع Pods وDeployments وServices وConfigMaps وSecrets وPVCs وRBAC، وتعرف تستخدم kubectl في التشخيص.

ده الحد اللي تبدأ عنده تضيف Kubernetes لمهاراتك، مع توضيح إن خبرتك فيه عملية أو معملية، وليست Production إذا لم تعمل به في Production.

**الحد الثاني — Kubernetes Job-Ready**

تضيف Helm، وProbes، وRequests وLimits، وNetworking، وStorage، وTroubleshooting، وتربط ده بـ CI/CD ومشروع عملي.

ده هدف مناسب لوظائف DevOps اللي تطلب Kubernetes على مستوى عملي، بشرط توافر بقية المتطلبات.

**الحد الثالث — Production-Experienced**

تكون تعاملت مع Cluster حقيقي، وتحديثات وصلاحيات وأعطال ومراقبة وسعة تشغيلية، وتعرف أثر قراراتك على الخدمة.

وده مختلف عن إنك تكون نفّذت مشروعًا على Minikube؛ المعمل مهم جدًا للتعلم، لكنه مش بديل عن خبرة Production.

---

## الخلاصة

لو هختصر لك رحلة Kubernetes كلها في جملة واحدة:

**اتعلم تشغيل التطبيقات أولًا، ثم افهم الـ Cluster، ثم أتقن التشخيص، وبعدها تخصص.**

وبالنسبة لك، مش هدفي إنك تحفظ مئات أوامر kubectl أو تخلص كورس طويل. هدفي إنك تبقى قادر تستلم تطبيقًا، وتنشره، وتراقبه، وتشخّص مشاكله، وتشرح قراراتك الهندسية.

**وده الحد اللي أنصحك تستهدفه قبل ما توسّع رحلتك إلى Advanced Kubernetes وPlatform Engineering.**