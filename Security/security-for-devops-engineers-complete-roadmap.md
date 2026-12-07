# Security for DevOps Engineers

## خطة شاملة لتقوية مهارات Security لخدمة شغل DevOps وCloud Engineering

> **الهدف:** بناء فهم أمني عملي يساعد مهندس DevOps على تصميم وتشغيل
> وصيانة بنية تحتية وتطبيقات أكثر أماناً.\
> **ليس الهدف:** التحول إلى Cybersecurity Engineer أو DevSecOps
> Specialist متفرغ أو Cloud Security Architect.

------------------------------------------------------------------------

## 1. النتيجة التي نريد الوصول إليها

بنهاية الخطة، يُفترض أن تكون قادراً على:

-   فهم المخاطر الأمنية الشائعة في Linux وCloud وContainers وCI/CD.
-   ضبط الصلاحيات وفق مبدأ Least Privilege بدلاً من استخدام صلاحيات
    واسعة.
-   تأمين الوصول إلى AWS والحسابات والموارد والبيانات.
-   تقوية إعدادات Linux والخدمات والشبكات الأساسية.
-   بناء Docker images وتشغيل Containers بإعدادات أكثر أماناً.
-   تطبيق أساسيات Kubernetes Security في الـ workloads والـ cluster.
-   حماية Terraform State وملفات Infrastructure as Code.
-   منع تسريب الأسرار وفحص الصور والاعتماديات وملفات IaC داخل CI/CD.
-   قراءة نتائج أدوات الفحص، وتحديد الأولويات، ومعالجة المشاكل المهمة.
-   توثيق القرارات الأمنية وشرح سبب اختيار كل Control.

**المعيار العملي للنجاح:** عندما تبني أو تعدّل Infrastructure، تستطيع أن
تسأل: ما الذي يجب حمايته؟ من يستطيع الوصول إليه؟ ما أسوأ خطأ إعداد
محتمل؟ كيف أكتشفه؟ وكيف أمنعه أو أقلل أثره؟

------------------------------------------------------------------------

## 2. كيف تستخدم هذه الخطة؟

الخطة مبنية على أن لديك خلفية DevOps عملية في Linux وDocker وGit وCI/CD،
وتدرس AWS وTerraform وKubernetes، لكنك تبدأ Security من الصفر.

### قواعد الدراسة

1.  ابدأ بالمفاهيم قبل الأدوات.
2.  اربط كل مفهوم بمثال من AWS أو Linux أو Docker أو Kubernetes.
3.  نفّذ Labs في حسابات وبيئات تملكها أو لديك تصريح باستخدامها فقط.
4.  لا تطبق تغييرات Hardening على Production قبل اختبارها ووضع خطة
    Rollback.
5.  لا تضع Secrets حقيقية في Git أو ملفات Terraform أو صور Docker أو
    ملفات YAML.
6.  لا تتعامل مع نتيجة Scanner باعتبارها حقيقة مطلقة؛ افهم سببها،
    وسياقها، وإمكانية استغلالها، وتأثيرها.
7.  لا تشترِ شهادات أو أدوات مدفوعة في البداية. استخدم التوثيق الرسمي
    والأدوات المجانية حيثما أمكن.
8.  حافظ على مسارك الأساسي في DevOps؛ الأمن طبقة إضافية فوقه وليس بديلاً
    عنه.

### توزيع وقت مقترح

إذا كان لديك 10 ساعات أسبوعياً:

  النشاط                                             الوقت
  ---------------------------------------------- ---------
  دراسة المفاهيم والقراءة                          3 ساعات
  Labs وتطبيق عملي                                 4 ساعات
  ربط الأمن بمشاريع AWS وTerraform وKubernetes      ساعتان
  مراجعة وتوثيق                                       ساعة

يمكن تقليل أو زيادة الوقت. لا تتعامل مع الجدول الزمني باعتباره سباقاً؛
الأهم أن تستطيع تنفيذ وشرح ما تعلمته.

------------------------------------------------------------------------

# الجزء الأول: Security Fundamentals

## 3. المرحلة الأولى -- فهم أساسيات الأمن

**المدة المقترحة:** أسبوعان\
**الأولوية:** أساسية -- لا تتجاوزها.

### 3.1 المفاهيم التي يجب فهمها

  -----------------------------------------------------------------------
  المفهوم                 المعنى المبسط           مثال في DevOps
  ----------------------- ----------------------- -----------------------
  Asset                   شيء له قيمة ويجب حمايته AWS account، Database،
                                                  SSH key

  Threat                  شيء قد يسبب ضرراً        سرقة Credentials أو
                                                  استغلال ثغرة

  Vulnerability           نقطة ضعف يمكن استغلالها خدمة قديمة أو S3 bucket
                                                  عامة

  Risk                    احتمال الضرر وتأثيره    احتمال تسريب بيانات
                                                  العملاء

  Security Control        إجراء يقلل خطراً         MFA أو Encryption أو
                                                  Firewall

  Attack Surface          كل النقاط التي يمكن     منافذ مفتوحة وخدمات
                          مهاجمتها                وواجهات API

  Confidentiality         سرية البيانات           منع غير المصرح لهم من
                                                  قراءة DB

  Integrity               سلامة البيانات          منع تعديل إعدادات
                                                  الإنتاج دون تصريح

  Availability            توافر الخدمة            تقليل أثر هجوم أو عطل

  Authentication          التحقق من الهوية        تسجيل الدخول بمفتاح أو
                                                  MFA

  Authorization           تحديد الصلاحيات         السماح بقراءة S3 دون
                                                  حذف الملفات

  Accountability          القدرة على معرفة من فعل CloudTrail وLinux audit
                          ماذا                    logs
  -----------------------------------------------------------------------

### 3.2 مبادئ الأمن الأساسية

-   **Least Privilege:** امنح كل شخص أو خدمة أقل صلاحيات تكفي لأداء
    عملها.
-   **Defense in Depth:** لا تعتمد على وسيلة حماية واحدة.
-   **Secure by Default:** اجعل الإعداد الافتراضي آمناً قدر الإمكان.
-   **Reduce Attack Surface:** قلل الخدمات والمنافذ والصلاحيات غير
    الضرورية.
-   **Separation of Duties:** افصل المهام الحساسة عندما يكون ذلك مناسباً.
-   **Fail Securely:** عند فشل التحقق أو حدوث خطأ، لا تفتح الوصول
    تلقائياً.
-   **Zero Trust:** تحقق من الهوية والصلاحيات والسياق بدلاً من افتراض
    الثقة بسبب موقع الجهاز داخل الشبكة.
-   **Shared Responsibility Model:** افهم ما يؤمّنه مزود Cloud وما تظل
    مسؤولاً عنه أنت.

### 3.3 مفاهيم التشفير

افهم الاستخدام العملي، ولا تبدأ بالرياضيات أو تفاصيل الخوارزميات:

-   Encryption at Rest: تشفير البيانات المخزنة.
-   Encryption in Transit: تشفير البيانات أثناء انتقالها.
-   TLS: حماية الاتصال بين العميل والخادم.
-   Hashing: بصمة أحادية الاتجاه تُستخدم مثلاً للتحقق من سلامة البيانات
    وتخزين كلمات المرور بطريقة صحيحة.
-   Symmetric vs Asymmetric Encryption: فهم الفرق والاستخدام العام.
-   Certificates وPublic/Private Keys.
-   Key Management: حماية المفاتيح وتحديد من يستطيع استخدامها.

### 3.4 أساسيات إدارة المخاطر

تعلّم أن تسأل:

1.  ما الأصل الذي أحميه؟
2.  ما التهديد المحتمل؟
3.  ما نقطة الضعف؟
4.  ما احتمال حدوث المشكلة وتأثيرها؟
5.  ما الضابط الذي يقلل الخطر؟
6.  كيف أتحقق من أن الضابط يعمل؟

### مصادر هذه المرحلة

-   [NIST Cybersecurity Framework
    2.0](https://www.nist.gov/cyberframework)
-   [Microsoft Learn -- Describe Basic Concepts of
    Cybersecurity](https://learn.microsoft.com/en-us/training/paths/describe-basic-concepts-of-cybersecurity/)
-   [OWASP Top 10](https://owasp.org/www-project-top-ten/)
-   [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)

### Labs

-   ارسم Architecture بسيطة لتطبيق ويب: User → Load Balancer →
    Application → Database.
-   حدد الأصول والبيانات الحساسة.
-   اكتب 5 مخاطر محتملة، مثل Database مكشوفة أو Secret داخل Git.
-   لكل خطر، اكتب Control يمنعه أو يقلل أثره.
-   اشرح الفرق بين Authentication وAuthorization باستخدام مثال IAM.

### معيار إنهاء المرحلة

لا تنتقل قبل أن تستطيع شرح CIA Triad وLeast Privilege
وAuthentication/Authorization وEncryption at Rest/In Transit
وThreat/Vulnerability/Risk بكلماتك وأمثلة عملية.

------------------------------------------------------------------------

# الجزء الثاني: تأمين بيئة العمل الأساسية

## 4. المرحلة الثانية -- Linux Security & Hardening

**المدة المقترحة:** أسبوعان\
**الهدف:** تشغيل وإدارة Linux servers بإعدادات أكثر أماناً.

### 4.1 الموضوعات

#### Users, Groups, Permissions

-   Users وGroups وOwnership.
-   File permissions: read/write/execute.
-   `chmod`, `chown`, `umask`.
-   `sudo` وملفات sudoers.
-   تجنب مشاركة الحسابات.
-   صلاحيات الملفات الحساسة مثل SSH keys وconfiguration files.

#### SSH

-   SSH keys بدلاً من كلمات المرور حيثما أمكن.
-   منع أو تقييد root login المباشر.
-   تقييد المستخدمين المسموح لهم بالدخول.
-   فهم `sshd_config`.
-   حماية Private Keys.
-   عدم فتح SSH للعالم كله إذا كان الوصول يمكن تقييده.

#### Services & Processes

-   مراجعة الخدمات التي تعمل.
-   إيقاف الخدمات غير الضرورية.
-   فهم systemd service permissions.
-   تقليل الصلاحيات التي تعمل بها الخدمات.

#### Firewall & Network

-   فهم host firewall.
-   UFW على Ubuntu أو nftables حسب التوزيعة.
-   السماح بالمنافذ المطلوبة فقط.
-   فهم listening ports باستخدام أدوات النظام.
-   عدم اعتبار Firewall بديلاً عن Authentication أو Patch Management.

#### Logs & Auditing

-   `journalctl` وsystem logs.
-   مراجعة محاولات الدخول.
-   أساسيات `auditd`.
-   الاحتفاظ بالسجلات وحمايتها من العبث.
-   معرفة متى تحتاج إلى central logging.

#### Updates & Hardening

-   Patch Management.
-   إزالة الحزم والخدمات غير اللازمة.
-   مراجعة إعدادات النظام.
-   فهم SELinux وAppArmor على مستوى الاستخدام والهدف.
-   عدم تعطيل آليات الحماية لمجرد أنها تعيق تشغيل تطبيق.

### 4.2 مصادر

-   [Ubuntu Server
    Security](https://ubuntu.com/server/docs/security-introduction)
-   [Red Hat --
    SELinux](https://www.redhat.com/en/topics/linux/what-is-selinux)
-   [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
-   [Linux man-pages](https://man7.org/linux/man-pages/)

### 4.3 Labs

على VM تجريبية تملكها:

1.  أنشئ مستخدم إدارة منفصلاً عن المستخدم العادي.
2.  اضبط SSH باستخدام مفاتيح.
3.  راجع إعدادات root login وPassword Authentication.
4.  فعّل Firewall واسمح فقط بالمنافذ التي تحتاجها.
5.  اعرض الخدمات والمنافذ المفتوحة وحدد غير الضروري.
6.  راجع صلاحيات ملفات حساسة.
7.  افحص Logs لمحاولات الدخول.
8.  وثّق ما غيرته وكيف ستتراجع عنه.

**تنبيه:** لا تطبق إعدادات SSH أو Firewall عن بُعد على خادم مهم دون وجود
Console أو وسيلة استرجاع؛ قد تمنع نفسك من الوصول.

### معيار إنهاء المرحلة

تستطيع تجهيز Linux VM، وتقليل الخدمات والمنافذ غير الضرورية، وضبط
المستخدمين وSSH والصلاحيات، ومراجعة السجلات، مع القدرة على تفسير كل
تغيير.

------------------------------------------------------------------------

## 5. المرحلة الثالثة -- Network & Application Security Basics

**المدة المقترحة:** أسبوع إلى أسبوعين\
**الهدف:** فهم أمن الشبكات والاتصالات الذي تحتاجه عند تشغيل الخدمات.

### 5.1 Networking Security

-   TCP وUDP والمنافذ.
-   DNS ومخاطر الإعدادات الخاطئة.
-   HTTP مقابل HTTPS.
-   TLS certificates وانتهاء صلاحيتها وسلسلة الثقة.
-   Reverse Proxy وTLS Termination.
-   Firewalls وNetwork Segmentation.
-   Public vs Private Network Exposure.
-   Ingress/Egress Traffic.
-   VPN ومفهوم الوصول الإداري الآمن.
-   Rate Limiting ومتى تحتاجه.

### 5.2 Web Application Security Awareness

لا تحتاج أن تصبح Penetration Tester، لكن يجب أن تتعرف على أشهر مخاطر
التطبيقات:

-   Broken Access Control.
-   Injection.
-   Security Misconfiguration.
-   Cryptographic Failures.
-   Authentication Failures.
-   Vulnerable and Outdated Components.
-   SSRF.
-   Logging and Monitoring Failures.

استخدم OWASP Top 10 كقائمة توعية، وركز على ما يؤثر على نشر التطبيق
وتشغيله وتأمينه.

### مصادر

-   [OWASP Top 10](https://owasp.org/www-project-top-ten/)
-   [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
-   [Mozilla SSL Configuration
    Generator](https://ssl-config.mozilla.org/)
-   [Let's Encrypt Documentation](https://letsencrypt.org/docs/)

### Labs

-   اضبط HTTPS على تطبيق تجريبي باستخدام Reverse Proxy.
-   افحص تاريخ انتهاء الشهادة وسلسلة الثقة.
-   تأكد أن الخدمات الداخلية لا تُعرض للإنترنت دون داعٍ.
-   ضع Database في شبكة غير عامة.
-   راجع منافذ التطبيق وحدد ما يجب أن يكون متاحاً من كل طبقة.

### معيار إنهاء المرحلة

تفهم مسار الاتصال من المستخدم إلى التطبيق وقاعدة البيانات، وتستطيع تحديد
أين يجب استخدام TLS وFirewall وNetwork Segmentation.

------------------------------------------------------------------------

# الجزء الثالث: Cloud Security لمهندس DevOps

## 6. المرحلة الرابعة -- AWS Security

**المدة المقترحة:** 3 أسابيع، بالتوازي مع AWS SAA.

### 6.1 Shared Responsibility Model

افهم أن AWS تؤمّن البنية التحتية السحابية الأساسية، بينما تظل مسؤولاً عن
جوانب مثل: - IAM users, roles, policies. - إعدادات الشبكات. - بياناتك
وتشفيرها. - نظام التشغيل الذي تديره على EC2. - إعدادات التطبيقات
والحاويات. - حماية Secrets. - إعدادات S3 وRDS والخدمات التي تنشئها.

المصدر: [AWS Shared Responsibility
Model](https://aws.amazon.com/compliance/shared-responsibility-model/)

### 6.2 IAM -- الأولوية الأولى

ادرس:

-   Users, Groups, Roles.
-   Identity-based Policies.
-   Resource-based Policies.
-   Managed vs Inline Policies.
-   Policy Evaluation Logic.
-   Explicit Deny.
-   STS وTemporary Credentials.
-   Instance Profiles وIAM Roles for EC2.
-   Service Roles.
-   MFA.
-   Access Analyzer.
-   Least Privilege.

**تطبيق مهم:** لا تستخدم Access Keys ثابتة داخل Scripts أو GitHub. افهم
استخدام Roles وTemporary Credentials والـ federation/OIDC عندما تكون
مناسبة.

المصادر: - [AWS IAM User
Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) -
[IAM Best
Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) -
[IAM Policy Evaluation
Logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)

### 6.3 Network Security في AWS

ادرس: - VPC وSubnets. - Route Tables. - Internet Gateway وNAT Gateway. -
Security Groups. - Network ACLs. - VPC Endpoints. - Private
Connectivity. - AWS WAF: متى تحتاج حماية تطبيقات الويب. - AWS Shield:
فهم الحماية من DDoS على مستوى الخدمة.

**تطبيق:** صمم VPC بها Public Subnet لطبقة الدخول وPrivate Subnets
للتطبيق وقاعدة البيانات. لا تجعل Database متاحة مباشرة من الإنترنت.

المصادر: - [Amazon VPC
Documentation](https://docs.aws.amazon.com/vpc/) - [Security
Groups](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) -
[AWS WAF](https://docs.aws.amazon.com/waf/)

### 6.4 Data Protection & Secrets

ادرس: - S3 Block Public Access. - Bucket Policies. - Encryption at
Rest. - KMS Keys. - EBS Encryption. - RDS Encryption. - Secrets
Manager. - Systems Manager Parameter Store. - ACM Certificates. - Key
Rotation ومتى تكون مطلوبة.

المصادر: - [Amazon S3 Security Best
Practices](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html) -
[AWS KMS](https://docs.aws.amazon.com/kms/) - [AWS Secrets
Manager](https://docs.aws.amazon.com/secretsmanager/) - [AWS Systems
Manager Parameter
Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html) -
[AWS Certificate Manager](https://docs.aws.amazon.com/acm/)

### 6.5 Logging, Monitoring & Detection

تعرف على الغرض من كل خدمة، ولا تحتاج إلى التعمق في تشغيلها كمتخصص
Security Operations:

  الخدمة         لماذا تهم DevOps؟
  -------------- --------------------------------------
  CloudTrail     معرفة من نفذ عمليات AWS ومتى
  AWS Config     متابعة تغييرات وإعدادات الموارد
  GuardDuty      اكتشاف نشاطات أو مؤشرات تهديد
  Security Hub   تجميع نتائج الأمن ومتابعة وضع الحساب
  Inspector      فحص ثغرات موارد مدعومة
  Macie          اكتشاف بيانات حساسة في S3

المصادر: - [AWS
CloudTrail](https://docs.aws.amazon.com/awscloudtrail/) - [AWS
Config](https://docs.aws.amazon.com/config/) - [Amazon
GuardDuty](https://docs.aws.amazon.com/guardduty/) - [AWS Security
Hub](https://docs.aws.amazon.com/securityhub/) - [Amazon
Inspector](https://docs.aws.amazon.com/inspector/) - [Amazon
Macie](https://docs.aws.amazon.com/macie/)

**تنبيه التكلفة:** بعض هذه الخدمات تُحاسب حسب الاستخدام أو حجم البيانات
والموارد. راجع الأسعار قبل التفعيل، واستخدم حساب Lab وميزانية وتنبيهات،
وأوقف ما لا تحتاجه.

### 6.6 AWS Well-Architected Security Pillar

اقرأه كمرجع يربط المفاهيم بالقرارات المعمارية: - [AWS Well-Architected
-- Security
Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)

### Labs

1.  أنشئ IAM Role لتطبيق أو EC2 بدلاً من وضع Access Keys داخل النظام.
2.  أنشئ Policy محدودة تسمح بالوصول إلى مورد محدد فقط.
3.  جرّب فهم نتيجة Policy Simulator أو Access Analyzer.
4.  أنشئ S3 Bucket خاصاً مع Block Public Access وEncryption.
5.  صمم Security Groups تسمح فقط بالاتصالات المطلوبة.
6.  فعّل CloudTrail في بيئة Lab وافهم الأحداث المسجلة.
7.  راجع إعدادات مورد باستخدام AWS Config أو قواعده المتاحة.
8.  اكتب صفحة توثيق قصيرة تشرح قراراتك.

### معيار إنهاء المرحلة

تستطيع بناء أساس AWS آمن نسبياً، وشرح IAM وNetwork Segmentation وData
Encryption وSecrets Management وLogging، وتعرف متى تحتاج خدمات الكشف
والمراقبة.

------------------------------------------------------------------------

# الجزء الرابع: Security في أدوات DevOps اليومية

## 7. المرحلة الخامسة -- Docker & Container Security

**المدة المقترحة:** أسبوع إلى أسبوعين.

### الموضوعات

-   استخدام Base Images موثوقة ومحدثة.
-   تقليل عدد الحزم داخل Image.
-   استخدام Multi-stage Builds عند الحاجة.
-   تشغيل التطبيق كمستخدم Non-root.
-   عدم تضمين Secrets داخل Dockerfile أو Image Layers.
-   عدم تشغيل Privileged Containers دون ضرورة واضحة.
-   تقليل Linux Capabilities.
-   Read-only Root Filesystem عندما يكون مناسباً.
-   ضبط CPU وMemory Limits.
-   Image Scanning.
-   Image Provenance وSigning كمفاهيم أولية.
-   تحديث الصور ومعالجة الثغرات.

### الأدوات

-   [Docker Security](https://docs.docker.com/engine/security/)
-   [Trivy](https://trivy.dev/)
-   [Docker Scout](https://docs.docker.com/scout/)
-   [Sigstore Cosign](https://docs.sigstore.dev/)

### Labs

-   افحص Image موجودة لديك باستخدام Trivy.
-   راجع نتائج Critical وHigh وافهم الحزم المتأثرة.
-   عدّل Dockerfile لتشغيل التطبيق كمستخدم غير root.
-   أزل الأدوات والحزم غير اللازمة من Runtime Image.
-   تأكد أن Secrets لا تظهر في Image أو History أو Git.
-   أعد الفحص وقارن النتائج.

### معيار إنهاء المرحلة

تستطيع بناء Image أقل امتيازاً، وفحصها، وفهم نتائج الثغرات، ومنع وضع
الأسرار داخلها.

------------------------------------------------------------------------

## 8. المرحلة السادسة -- Kubernetes Security

**المدة المقترحة:** أسبوعان، بعد فهم Kubernetes fundamentals.

لا تبدأ هذه المرحلة قبل أن تكون مرتاحاً مع Pods وDeployments وServices
وNamespaces وRBAC وNetworking.

### الموضوعات ذات الأولوية

#### Identity & Access

-   Kubernetes RBAC.
-   Roles وClusterRoles.
-   RoleBindings وClusterRoleBindings.
-   Service Accounts.
-   تجنب استخدام Cluster-admin للتطبيقات.

#### Pod & Container Security

-   Pod Security Standards.
-   Security Context.
-   `runAsNonRoot`.
-   `allowPrivilegeEscalation: false`.
-   `readOnlyRootFilesystem`.
-   Linux Capabilities.
-   منع Privileged Containers دون ضرورة.

#### Network Security

-   Network Policies.
-   Ingress Exposure.
-   تقليل الاتصال بين Namespaces وWorkloads.
-   السماح بالاتصالات الضرورية فقط.

#### Secrets & Supply Chain

-   Kubernetes Secrets وحدودها.
-   Encryption at Rest للـ Secrets في cluster عند إعدادها.
-   عدم وضع أسرار حقيقية في Git.
-   Image Scanning.
-   Image Pull Policies وفهم أثرها.
-   Admission Controls كمفهوم.

### مصادر

-   [Kubernetes Security
    Concepts](https://kubernetes.io/docs/concepts/security/)
-   [Securing a
    Cluster](https://kubernetes.io/docs/tasks/administer-cluster/securing-a-cluster/)
-   [Pod Security
    Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
-   [Network
    Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
-   [RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)

### Labs

على Cluster محلي تجريبي مثل kind:

1.  أنشئ Namespace للتطبيق.
2.  أنشئ Service Account بصلاحيات محدودة.
3.  أنشئ Role وRoleBinding تسمحان بأقل صلاحيات مطلوبة.
4.  شغّل Pod كمستخدم غير root.
5.  امنع Privilege Escalation.
6.  جرّب Pod Security Standards.
7.  أضف Network Policy وراقب أثرها على الاتصال.
8.  افحص Image باستخدام Trivy.

### معيار إنهاء المرحلة

تستطيع منع التطبيق من الحصول على صلاحيات cluster غير لازمة، وتقليل
امتيازات الـ Pods، والتحكم في الاتصال الشبكي، وحماية الأسرار بشكل مناسب.

------------------------------------------------------------------------

## 9. المرحلة السابعة -- Terraform & Infrastructure as Code Security

**المدة المقترحة:** أسبوع إلى أسبوعين، بالتوازي مع Terraform.

### الموضوعات

-   عدم تخزين Secrets داخل `.tf` أو `.tfvars` أو Git.
-   فهم أن `sensitive = true` يخفي القيمة في بعض المخرجات لكنه لا يضمن
    عدم وجودها في State.
-   تأمين Terraform State.
-   Remote State Encryption.
-   تقييد الوصول إلى State.
-   State Locking حيثما تدعمه طريقة التخزين المستخدمة.
-   حماية CI credentials.
-   مراجعة Terraform Plan قبل Apply.
-   فصل بيئات Lab وDev وProd.
-   استخدام Modules موثوقة ومراجعتها.
-   IaC Security Scanning.
-   Policy as Code كمفهوم.

### الأدوات

-   [Terraform Security
    Tutorials](https://developer.hashicorp.com/terraform/tutorials/security)
-   [Terraform Sensitive
    Data](https://developer.hashicorp.com/terraform/language/manage-sensitive-data)
-   [Checkov](https://www.checkov.io/)
-   [Trivy IaC Scanning](https://trivy.dev/)
-   [HashiCorp Sentinel](https://developer.hashicorp.com/sentinel)

### Labs

1.  راجع Terraform project وابحث عن قيم سرية مكتوبة مباشرة.
2.  تأكد من أن State محفوظ في مكان آمن ومقيّد الوصول.
3.  شغّل Checkov على مشروع Terraform.
4.  افهم كل Finding قبل تعديل الكود.
5.  أصلح إعدادات مثل Public S3 أو Security Groups المفتوحة دون حاجة.
6.  أضف فحص IaC إلى Pull Request workflow.

### معيار إنهاء المرحلة

تستطيع اكتشاف أخطاء الإعداد الشائعة في Terraform، وحماية State، ومنع
تسريب الأسرار، وتشغيل فحوصات قبل إنشاء الموارد.

------------------------------------------------------------------------

## 10. المرحلة الثامنة -- CI/CD Pipeline Security

**المدة المقترحة:** أسبوع إلى أسبوعين.

### الموضوعات

-   حماية Repository وBranch Protection.
-   مراجعة Pull Requests.
-   Least Privilege في CI tokens.
-   GitHub Actions `permissions`.
-   عدم طباعة Secrets في Logs.
-   Secret Scanning.
-   Dependency Scanning.
-   SAST وDAST: فهم الفرق والاستخدام الأساسي.
-   Container Image Scanning.
-   IaC Scanning.
-   Artifact Integrity وSigning كمفاهيم.
-   حماية Pipeline من تشغيل كود غير موثوق بصلاحيات عالية.
-   تثبيت Actions بإصدارات أو SHAs موثوقة وفق سياسة المشروع.
-   فصل Build وTest وDeploy permissions قدر الإمكان.

### الأدوات المقترحة

  الأداة       الاستخدام
  ------------ --------------------------------------------
  Gitleaks     كشف الأسرار في Git
  Trivy        فحص الصور وملفات IaC والاعتماديات المدعومة
  Checkov      فحص Terraform
  Semgrep      Static Analysis للكود
  OWASP ZAP    Dynamic Testing لتطبيق ويب تجريبي
  Dependabot   تنبيهات وتحديثات الاعتماديات
  Cosign       توقيع والتحقق من الصور

### مصادر

-   [OWASP DevSecOps
    Guideline](https://owasp.org/www-project-devsecops-guideline/)
-   [GitHub Actions Security
    Hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
-   [GitHub Secret
    Scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)
-   [Gitleaks](https://github.com/gitleaks/gitleaks)
-   [Semgrep](https://semgrep.dev/docs/)
-   [OWASP ZAP](https://www.zaproxy.org/)

### Labs

أضف إلى Pipeline في مشروع تجريبي:

1.  Gitleaks لفحص الأسرار.
2.  Trivy لفحص Docker Image.
3.  Checkov لفحص Terraform.
4.  Semgrep لفحص الكود.
5.  اجعل النتائج تظهر بوضوح في Pull Request.
6.  ابدأ بوضع سياسة تمنع نشر النتائج الحرجة المؤكدة، مع آلية مراجعة
    واستثناء موثق.
7.  تأكد أن الـ Pipeline لا يطبع Secrets أو يمنح صلاحيات غير لازمة.

### معيار إنهاء المرحلة

تستطيع إضافة Security Checks إلى CI/CD، وفهم نتائجها، وتحديد ما يجب أن
يوقف النشر وما يحتاج مراجعة، دون تحويل الـ Pipeline إلى مجموعة فحوصات
عشوائية.

------------------------------------------------------------------------

# الجزء الخامس: التطبيق المتكامل

## 11. مشروع التخرج العملي -- Secure DevOps Delivery

**الهدف:** تطوير مشروع DevOps Portfolio الحالي، وليس بناء مشروع Security
منفصل.

يمكن تطبيق المشروع على Customer Portal أو مشروع AWS SAA Portfolio. اختر
واحداً في البداية حتى لا تتشتت.

### 11.1 Architecture مستهدفة

-   تطبيق Web خلف Reverse Proxy أو Load Balancer.
-   Compute أو Container Workload.
-   Database في شبكة خاصة.
-   IAM Roles محدودة الصلاحيات.
-   Secrets مخزنة في Secret Manager أو آلية مناسبة.
-   TLS للاتصالات.
-   Logs وMonitoring.
-   Terraform لإدارة البنية التحتية.
-   CI/CD مع Security Checks.

### 11.2 Controls المطلوب تنفيذها

  -----------------------------------------------------------------------
  الطبقة                  Security Control        كيف تتحقق؟
  ----------------------- ----------------------- -----------------------
  AWS Identity            IAM Least Privilege     راجع Policies والـ
                                                  Access

  Network                 Private Database وقيود  راجع Routes وSecurity
                          Ingress                 Groups

  Data                    Encryption وS3 Block    راجع إعدادات الموارد
                          Public Access           

  Secrets                 عدم تخزينها في Git      شغّل Gitleaks

  Linux                   SSH وFirewall وصلاحيات  راجع الإعدادات والسجلات
                          مناسبة                  

  Container               Non-root وImage         راجع Dockerfile وTrivy
                          Scanning                

  Kubernetes              RBAC وPod Security      اختبر الـ manifests
                          وNetwork Policies       والاتصال

  Terraform               State Protection وIaC   راجع Backend وشغّل
                          Scanning                Checkov

  CI/CD                   Least Privilege         راجع Workflow وصلاحياته
                          وSecurity Gates         

  Observability           Audit Logs              تحقق من وجود الأحداث
                                                  المطلوبة
  -----------------------------------------------------------------------

### 11.3 ملفات التوثيق

أنشئ داخل المستودع:

``` text
docs/
├── SECURITY-OVERVIEW.md
├── THREAT-MODEL.md
├── SECURITY-CONTROLS.md
├── SECURITY-TESTING.md
└── SECURITY-OPERATIONS.md
```

يجب أن يشرح كل ملف:

-   ما الذي نحميه؟
-   ما المخاطر الرئيسية؟
-   ما الضوابط المطبقة؟
-   لماذا اخترنا هذه الضوابط؟
-   كيف اختبرناها؟
-   ما القيود أو المخاطر المتبقية؟
-   كيف نراجع الإعدادات ونحدّثها؟

### 11.4 Definition of Done

يعتبر المشروع مكتملاً عندما:

-   لا توجد Secrets حقيقية داخل Git.
-   صلاحيات التطبيق محدودة.
-   قواعد الشبكة لا تفتح الوصول بلا سبب.
-   البيانات الحساسة مشفرة حيث يلزم.
-   Container تعمل بامتيازات محدودة.
-   Terraform State محمي.
-   CI/CD يشغّل الفحوصات المطلوبة.
-   نتائج الفحوصات مفهومة وموثقة.
-   توجد خطوات واضحة للتعامل مع Finding أو Secret Leak.
-   يوجد توثيق يشرح القرارات الأمنية.

**تنبيه:** لا تستخدم بيانات عملاء حقيقية أو Credentials حقيقية في
Portfolio. استخدم بيانات وهمية وحساباً تجريبياً، وراجع تكلفة الخدمات قبل
تفعيلها.

------------------------------------------------------------------------

# الجزء السادس: خطة زمنية قابلة للتنفيذ

## 12. خطة 16 أسبوعاً

هذه خطة مرنة بمعدل 8--10 ساعات أسبوعياً. قد تحتاج وقتاً أطول إذا كانت بعض
المفاهيم جديدة. يمكن دمج بعض الأسابيع مع دراسة AWS أو Kubernetes
الحالية.

  -----------------------------------------------------------------------
  الأسبوع                 الدراسة                 التطبيق
  ----------------------- ----------------------- -----------------------
  1                       Security Fundamentals   تحديد أصول ومخاطر تطبيق
                          وCIA Triad              بسيط

  2                       Authentication          كتابة Threat Model مبسط
                          وAuthorization وLeast   
                          Privilege وEncryption   

  3                       Linux Users             تأمين حسابات وصلاحيات
                          وPermissions وsudo      VM

  4                       SSH وFirewall وLogs     Hardening عملي وتوثيق
                          وHardening              التغييرات

  5                       Network Security وTLS   تأمين اتصال تطبيق
                          وOWASP awareness        تجريبي

  6                       AWS Shared              IAM Role وPolicy محدودة
                          Responsibility وIAM     

  7                       AWS Network Security    Private VPC/S3 وإعدادات
                          وS3                     وصول سليمة

  8                       KMS وSecrets            حماية البيانات وتفعيل
                          وCloudTrail وConfig     Audit Trail في Lab

  9                       Docker Security         Non-root Image وفحص
                                                  Trivy

  10                      Kubernetes RBAC         تطبيق أقل صلاحيات
                          وService Accounts       

  11                      Pod Security وNetwork   تأمين Workloads في kind
                          Policies                

  12                      Terraform State وIaC    Checkov وإصلاح
                          Security                Misconfigurations

  13                      CI/CD Security          فحص الأسرار وصلاحيات
                          وGitleaks               Workflow

  14                      Semgrep                 دمج الفحوصات في
                          وDependency/Image       Pipeline
                          Scanning                

  15                      تنفيذ Secure DevOps     تطبيق Controls على
                          Project                 مشروعك

  16                      الاختبار والتوثيق       README وThreat Model
                          والمراجعة               وSecurity Evidence
  -----------------------------------------------------------------------

### إذا كان وقتك 5 ساعات أسبوعياً

مدد الخطة إلى 5--7 أشهر، ولا تحذف التطبيق العملي.

### إذا كان وقتك 15 ساعة أسبوعياً

يمكنك إنهاء الأساسيات والتطبيق الأولي أسرع، لكن لا تختصر وقت فهم نتائج
الفحوصات والتأكد من صحة الإعدادات.

------------------------------------------------------------------------

# الجزء السابع: ما الذي لا تحتاج إلى التعمق فيه الآن؟

لأن هدفك هو تقوية DevOps وليس تغيير تخصصك، لا تجعل هذه الموضوعات جزءاً
أساسياً من خطتك الحالية:

-   Penetration Testing المتقدم.
-   Red Team Operations.
-   Malware Analysis.
-   Reverse Engineering.
-   Digital Forensics.
-   SOC Analyst Workflows بالتفصيل.
-   SIEM Engineering كمسار مستقل.
-   Threat Hunting المتقدم.
-   كتابة Exploits.
-   دراسة التشفير من الناحية الرياضية.
-   Enterprise Security Governance كمسار تخصصي.
-   شهادات Cloud Security المتقدمة قبل التطبيق العملي.

**مهم:** لا يعني ذلك تجاهل الأمن أو عدم معرفة متى تستعين بمتخصص. بعض
القرارات مثل Incident Response المعقد أو تصميم Enterprise Security
Controls تحتاج Security Team متخصصة.

------------------------------------------------------------------------

# الجزء الثامن: الشهادات

## 13. هل تحتاج شهادة Security؟

ليس في البداية.

الأولوية:

1.  أكمل AWS Solutions Architect Associate ضمن مسارك الحالي.
2.  طبّق Security Controls في مشاريع AWS وTerraform.
3.  اكتسب خبرة عملية في Kubernetes وCI/CD Security.
4.  بعد ذلك قيّم هل تحتاج Security+ أو شهادة أخرى بناءً على الوظائف التي
    تستهدفها.

### شهادات اختيارية لاحقاً

-   [CompTIA Security+](https://www.comptia.org/certifications/security)
    -- تأسيس عام منظم في الأمن، إذا احتجت منهجاً وشهادة عامة.
-   [AWS Certified Security --
    Specialty](https://aws.amazon.com/certification/certified-security-specialty/)
    -- ليست أولوية الآن؛ تتطلب تعمقاً أكبر في AWS Security.
-   [Certified Kubernetes Security Specialist
    (CKS)](https://www.cncf.io/training/certification/cks/) -- ليست
    أولوية قبل إتقان Kubernetes Administration.

لا تجمع شهادات لمجرد إضافتها إلى CV. الشهادة لا تعوض القدرة على تصميم
وتشغيل وتأمين الأنظمة عملياً.

------------------------------------------------------------------------

# الجزء التاسع: قائمة المصادر حسب الأولوية

## 14. ابدأ بهذه المصادر

### Security Fundamentals

1.  [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
2.  [Microsoft Cybersecurity
    Fundamentals](https://learn.microsoft.com/en-us/training/paths/describe-basic-concepts-of-cybersecurity/)
3.  [OWASP Top 10](https://owasp.org/www-project-top-ten/)
4.  [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)

### Linux & Network

1.  [Ubuntu Server
    Security](https://ubuntu.com/server/docs/security-introduction)
2.  [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
3.  [Red Hat
    SELinux](https://www.redhat.com/en/topics/linux/what-is-selinux)
4.  [Mozilla SSL Configuration
    Generator](https://ssl-config.mozilla.org/)

### AWS

1.  [AWS Shared Responsibility
    Model](https://aws.amazon.com/compliance/shared-responsibility-model/)
2.  [AWS IAM User
    Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)
3.  [AWS Security
    Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
4.  [AWS Security Documentation](https://docs.aws.amazon.com/security/)

### Docker & Kubernetes

1.  [Docker Engine Security](https://docs.docker.com/engine/security/)
2.  [Trivy](https://trivy.dev/)
3.  [Kubernetes Security
    Concepts](https://kubernetes.io/docs/concepts/security/)
4.  [Kubernetes Cluster
    Security](https://kubernetes.io/docs/tasks/administer-cluster/securing-a-cluster/)

### Terraform & CI/CD

1.  [Terraform Security
    Tutorials](https://developer.hashicorp.com/terraform/tutorials/security)
2.  [Terraform Sensitive
    Data](https://developer.hashicorp.com/terraform/language/manage-sensitive-data)
3.  [GitHub Actions Security
    Hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
4.  [OWASP DevSecOps
    Guideline](https://owasp.org/www-project-devsecops-guideline/)
5.  [Checkov](https://www.checkov.io/)
6.  [Gitleaks](https://github.com/gitleaks/gitleaks)
7.  [Semgrep](https://semgrep.dev/docs/)

------------------------------------------------------------------------

# الجزء العاشر: Checklist لمهندس DevOps

## 15. قائمة مراجعة تستخدمها في شغلك

### Identity & Access

-   [ ] هل كل مستخدم وخدمة لديه هوية منفصلة عند الحاجة؟
-   [ ] هل الصلاحيات أقل ما يمكن؟
-   [ ] هل نتجنب استخدام Administrator أو root دون ضرورة؟
-   [ ] هل نستخدم MFA للوصول الإداري؟
-   [ ] هل نتجنب Static Credentials عندما تتوفر آلية أفضل؟

### Secrets & Data

-   [ ] هل توجد Secrets داخل Git أو Logs أو Images؟
-   [ ] هل الأسرار محفوظة في Secret Manager مناسب؟
-   [ ] هل البيانات الحساسة مشفرة أثناء التخزين والنقل؟
-   [ ] هل الوصول إلى النسخ الاحتياطية والبيانات محدود؟

### Network

-   [ ] هل كل Port مفتوح له سبب واضح؟
-   [ ] هل قواعد Security Groups محددة؟
-   [ ] هل قواعد البيانات غير مكشوفة للعامة دون حاجة؟
-   [ ] هل يوجد فصل منطقي بين طبقات التطبيق؟

### Linux & Containers

-   [ ] هل الخدمات تعمل بأقل صلاحيات؟
-   [ ] هل SSH محمي؟
-   [ ] هل النظام والحزم يتم تحديثها؟
-   [ ] هل Containers تعمل كمستخدم غير root عندما يكون ذلك ممكناً؟
-   [ ] هل الصور تُفحص وتُحدّث؟

### Kubernetes

-   [ ] هل التطبيقات تستخدم Service Accounts محدودة؟
-   [ ] هل RBAC مضبوط؟
-   [ ] هل Pods تعمل بامتيازات محدودة؟
-   [ ] هل Network Policies مطبقة حيثما يلزم؟
-   [ ] هل Secrets محمية ولا توجد في Git؟

### Terraform & CI/CD

-   [ ] هل Terraform State محمي؟
-   [ ] هل تتم مراجعة Plan قبل Apply؟
-   [ ] هل ملفات IaC تُفحص؟
-   [ ] هل GitHub Actions لديها Permissions محدودة؟
-   [ ] هل يوجد Secret Scanning؟
-   [ ] هل يتم فحص Images والاعتماديات؟
-   [ ] هل نتائج الفحوصات لها سياسة معالجة واضحة؟

### Monitoring & Operations

-   [ ] هل توجد سجلات كافية لمعرفة ما حدث؟
-   [ ] هل نعرف من غيّر إعدادات Cloud؟
-   [ ] هل توجد تنبيهات للمشاكل الأمنية المهمة؟
-   [ ] هل نعرف كيف نتصرف عند تسريب Secret؟
-   [ ] هل توجد خطة Rollback واستعادة؟

------------------------------------------------------------------------

# الخلاصة النهائية

**أنت لا تدرس Security لتصبح Security Specialist؛ أنت تدرسها لكي تصبح
DevOps / Cloud Engineer أكثر كفاءة ومسؤولية.**

الترتيب الذي نريد الالتزام به:

1.  Security Fundamentals من الصفر.
2.  Linux وNetwork Security.
3.  AWS Security بالتوازي مع AWS SAA.
4.  Docker وKubernetes Security بالتوازي مع دراسة Containers
    وKubernetes.
5.  Terraform وCI/CD Security بالتوازي مع مشاريع Infrastructure as Code.
6.  تطبيق كل ذلك على مشروع DevOps واحد موثق.

لا تؤجل دراسة DevOps الأساسية حتى تنتهي من Security، ولا تجعل Security
تتحول إلى تخصص منفصل يستهلك كل وقتك. ادرس كل موضوع أمني عندما تصل إلى
التقنية المرتبطة به، وطبّقه فوراً.

**النتيجة المستهدفة:** مهندس DevOps يستطيع بناء وتشغيل Infrastructure
آمنة بشكل افتراضي، وتقليل الأخطاء الأمنية الشائعة، واكتشافها مبكراً،
والتعاون بفاعلية مع فريق Security عند الحاجة.
