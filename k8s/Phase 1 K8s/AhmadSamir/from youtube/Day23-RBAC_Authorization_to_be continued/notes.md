
# Terminologies

## TLS

**Transport Layer Security**
بروتوكول لتأمين الاتصال بين طرفين عن طريق التشفير (Encryption) والتحقق من الهوية (Authentication).
## CSR
**Certificate Signing Request**
طلب إصدار شهادة رقمية، بيحتوي على معلومات صاحب الشهادة والـ Public Key الخاص به، وبيتم تقديمه إلى جهة إصدار الشهادات (CA) لتوقيعه.

### **علاقتهم ببعض في Kubernetes**

لما نريد إنشاء شهادة لمستخدم اسمه `adam`:

1. ننشئ Private Key.
2. ننشئ CSR يحتوي على الـ Public Key ومعلومات المستخدم.
3. نرسل CSR إلى CA لتوقيعه.
4. نحصل على Certificate موقّعة.
5. نستخدم الشهادة والـ Private Key في `kubeconfig` للاتصال بالـ Cluster.

![IMG-20261121191908606](../../../../../../Attachment/IMG-20261121191908606.png)


**في CKA ركّز على:** Kubernetes CertificateSigningRequest (CSR) Resource، وإزاي تعمل Approve أو Deny للطلب:

```
kubectl get csr
kubectl describe csr adam
kubectl certificate approve adam
kubectl certificate deny adam
```

ملحوظة: الـ CSR هو طلب شهادة، مش الشهادة نفسها.


---
---



# **Groups in K8s**

في Kubernetes، مصطلح **Groups** ممكن يشير لأكثر من حاجة، لكن غالبًا في سياق الـ CKA والمذاكرة هتقابل نوعين مهمين:

1. **API Groups**: تقسيم Kubernetes API إلى مجموعات.
2. **User Groups في RBAC**: مجموعات المستخدمين التي نمنحها Permissions.
    

هشرح الاتنين، لأن الخلط بينهم شائع.

## **أولًا: Kubernetes API Groups**

الـ Kubernetes API مقسّم إلى Groups لتنظيم الـ API Resources.

مثلًا بدل ما كل الموارد تكون تحت API واحد، Kubernetes بيقسمها حسب الوظيفة.

### **1. Core API Group (Legacy Group)**

اسمه في الـ API هو `core`، لكن في YAML بتكتبه من غير اسم Group.

أمثلة:

|Resource|apiVersion|
|---|---|
|Pod|`v1`|
|Service|`v1`|
|ConfigMap|`v1`|
|Secret|`v1`|
|Namespace|`v1`|
|PersistentVolume|`v1`|

مثال:

```
apiVersion: v1
kind: Pod
```

لاحظ إن مفيش `/` بعد `v1`؛ لأن ده Core API Group.

### **Named API Groups**

دي مجموعات لها أسماء، وبتكون مكتوبة بالشكل:

`apiVersion: GROUP/VERSION`

أهم المجموعات اللي تقابلها:

|API Group|وظيفته|أمثلة Resources|
|---|---|---|
|`apps`|إدارة التطبيقات والـ Workloads|Deployment, StatefulSet, DaemonSet, ReplicaSet|
|`batch`|المهام التي تنفذ وتنتهي|Job, CronJob|
|`networking.k8s.io`|الشبكات|NetworkPolicy, Ingress|
|`storage.k8s.io`|التخزين|StorageClass, CSIDriver|
|`rbac.authorization.k8s.io`|الصلاحيات|Role, ClusterRole, RoleBinding, ClusterRoleBinding|
|`autoscaling`|التوسع التلقائي|HorizontalPodAutoscaler|
|`policy`|سياسات الـ Workloads|PodDisruptionBudget|
|`scheduling.k8s.io`|الجدولة|PriorityClass|
|`certificates.k8s.io`|الشهادات|CertificateSigningRequest|
|`admissionregistration.k8s.io`|Admission Webhooks|ValidatingWebhookConfiguration|

مثال Deployment:

```
apiVersion: apps/v1
kind: Deployment
```

مثال Job:

```
apiVersion: batch/v1
kind: Job
```

مثال NetworkPolicy:

```
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
```

### **إزاي تعرف الـ API Groups الموجودة؟**

```
kubectl api-versions
```

```
admissionregistration.k8s.io/v1
apiextensions.k8s.io/v1
apiregistration.k8s.io/v1
apps/v1
authentication.k8s.io/v1
authorization.k8s.io/v1
autoscaling/v1
autoscaling/v2
batch/v1
certificates.k8s.io/v1
coordination.k8s.io/v1
discovery.k8s.io/v1
events.k8s.io/v1
flowcontrol.apiserver.k8s.io/v1
metrics.k8s.io/v1beta1
networking.k8s.io/v1
node.k8s.io/v1
policy/v1
rbac.authorization.k8s.io/v1
resource.k8s.io/v1
scheduling.k8s.io/v1
storage.k8s.io/v1
v1
```

ولمعرفة الـ API Resources:

```
kubectl api-resources
```

```
NAME                                SHORTNAMES   APIVERSION                      NAMESPACED   KIND
bindings                                         v1                      true         Binding
componentstatuses                   cs           v1                      false        ComponentStatus
configmaps                          cm           v1                      true         ConfigMap
endpoints                           ep           v1                      true         Endpoints
events                              ev           v1                      true         Event
limitranges                         limits       v1                      true         LimitRange
namespaces                          ns           v1                      false        Namespace
nodes                               no           v1                      false        Node
persistentvolumeclaims              pvc          v1                      true         PersistentVolumeClaim
persistentvolumes                   pv           v1                      false        PersistentVolume
pods                                po           v1                      true         Pod
podtemplates                                     v1                      true         PodTemplate
replicationcontrollers              rc           v1                      true         ReplicationController
resourcequotas                      quota        v1                      true         ResourceQuota
secrets                                          v1                      true         Secret
serviceaccounts                     sa           v1                      true         ServiceAccount
services                            svc          v1                      true         Service
mutatingadmissionpolicies                        admissionregistration.k8s.io/v1   false        MutatingAdmissionPolicy
mutatingadmissionpolicybindings                  admissionregistration.k8s.io/v1   false        MutatingAdmissionPolicyBinding
mutatingwebhookconfigurations                    admissionregistration.k8s.io/v1   false        MutatingWebhookConfiguration
validatingadmissionpolicies                      admissionregistration.k8s.io/v1   false        ValidatingAdmissionPolicy
validatingadmissionpolicybindings                admissionregistration.k8s.io/v1   false        ValidatingAdmissionPolicyBinding
validatingwebhookconfigurations                  admissionregistration.k8s.io/v1   false        ValidatingWebhookConfiguration
customresourcedefinitions           crd,crds     apiextensions.k8s.io/v1           false        CustomResourceDefinition
apiservices                                      apiregistration.k8s.io/v1         false        APIService
controllerrevisions                              apps/v1                      true         ControllerRevision
daemonsets                          ds           apps/v1                      true         DaemonSet
deployments                         deploy       apps/v1                      true         Deployment
replicasets                         rs           apps/v1                      true         ReplicaSet
statefulsets                        sts          apps/v1                      true         StatefulSet
selfsubjectreviews                               authentication.k8s.io/v1          false        SelfSubjectReview
tokenreviews                                     authentication.k8s.io/v1          false        TokenReview
localsubjectaccessreviews                        authorization.k8s.io/v1           true         LocalSubjectAccessReview
selfsubjectaccessreviews                         authorization.k8s.io/v1           false        SelfSubjectAccessReview
selfsubjectrulesreviews                          authorization.k8s.io/v1           false        SelfSubjectRulesReview
subjectaccessreviews                             authorization.k8s.io/v1           false        SubjectAccessReview
horizontalpodautoscalers            hpa          autoscaling/v2                    true         HorizontalPodAutoscaler
cronjobs                            cj           batch/v1                      true         CronJob
jobs                                             batch/v1                      true         Job
certificatesigningrequests          csr          certificates.k8s.io/v1            false        CertificateSigningRequest
leases                                           coordination.k8s.io/v1            true         Lease
endpointslices                                   discovery.k8s.io/v1               true         EndpointSlice
events                              ev           events.k8s.io/v1                  true         Event
flowschemas                                      flowcontrol.apiserver.k8s.io/v1   false        FlowSchema
prioritylevelconfigurations                      flowcontrol.apiserver.k8s.io/v1   false        PriorityLevelConfiguration
nodes                                            metrics.k8s.io/v1beta1            false        NodeMetrics
pods                                             metrics.k8s.io/v1beta1            true         PodMetrics
ingressclasses                                   networking.k8s.io/v1              false        IngressClass
ingresses                           ing          networking.k8s.io/v1              true         Ingress
ipaddresses                         ip           networking.k8s.io/v1              false        IPAddress
networkpolicies                     netpol       networking.k8s.io/v1              true         NetworkPolicy
servicecidrs                                     networking.k8s.io/v1              false        ServiceCIDR
runtimeclasses                                   node.k8s.io/v1                    false        RuntimeClass
poddisruptionbudgets                pdb          policy/v1                      true         PodDisruptionBudget
clusterrolebindings                              rbac.authorization.k8s.io/v1      false        ClusterRoleBinding
clusterroles                                     rbac.authorization.k8s.io/v1      false        ClusterRole
rolebindings                                     rbac.authorization.k8s.io/v1      true         RoleBinding
roles                                            rbac.authorization.k8s.io/v1      true         Role
deviceclasses                                    resource.k8s.io/v1                false        DeviceClass
resourceclaims                                   resource.k8s.io/v1                true         ResourceClaim
resourceclaimtemplates                           resource.k8s.io/v1                true         ResourceClaimTemplate
resourceslices                                   resource.k8s.io/v1                false        ResourceSlice
priorityclasses                     pc           scheduling.k8s.io/v1              false        PriorityClass
csidrivers                                       storage.k8s.io/v1                 false        CSIDriver
csinodes                                         storage.k8s.io/v1                 false        CSINode
csistoragecapacities                             storage.k8s.io/v1                 true         CSIStorageCapacity
storageclasses                      sc           storage.k8s.io/v1                 false        StorageClass
volumeattachments                                storage.k8s.io/v1                 false        VolumeAttachment
volumeattributesclasses             vac          storage.k8s.io/v1                 false        VolumeAttributesClass
```

مثال للبحث عن Deployment:

```
kubectl api-resources | grep deployment
```

## **ثانيًا: User Groups في Kubernetes RBAC**

دي مختلفة تمامًا عن API Groups.

في Kubernetes، الـ RBAC بيستخدم Groups لتنظيم المستخدمين ومنحهم الصلاحيات.

مثلًا عندك:

- Developers
- DevOps
- Administrators
- Auditors
    

بدل ما تمنح كل مستخدم الصلاحيات بشكل منفصل، تقدر تمنح Group صلاحيات معينة.

### **مثال عملي**

عايز تسمح لمجموعة Developers بقراءة Pods في Namespace اسمها `development`.

أولًا تنشئ Role:

```
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: development
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list", "watch"]
```

لاحظ هنا:

```
apiGroups: [""]
```

دي معناها إن الـ Pods تابعة للـ Core API Group.

ثم تنشئ RoleBinding:

```
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: developers-pod-reader
  namespace: development
subjects:
  - kind: Group
    name: developers
    apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: Role
  name: pod-reader
  apiGroup: rbac.authorization.k8s.io
```

هنا:

- `subjects.kind: Group` معناها إننا بنربط الصلاحيات بمجموعة.
    
- `subjects.name: developers` اسم المجموعة.
    
- `roleRef` بيحدد الصلاحيات اللي المجموعة هتاخدها.
    

مهم: Kubernetes لا يدير إنشاء مجموعات المستخدمين بنفسه؛ أسماء المجموعات عادةً تأتي من Authentication Provider أو شهادة المستخدم أو Identity Provider خارجي.

## **الفرق بين API Groups و User Groups**

![IMG-20261118004459523](../../../../../../Attachment/IMG-20261118004459523.png)

## **المطلوب منك في CKA**

ركز خصوصًا على API Groups لأنها هتظهر معاك باستمرار في كتابة YAML، وركز على RBAC Groups عند دراسة Authorization.

**اختبار سريع:**

في الـ YAML التالي:

```
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list"]
```

عندنا نوعان مختلفان من الـ Groups.

1. `rbac.authorization.k8s.io` في `apiVersion` بيمثل إيه؟
    
2. `apiGroups: [""]` بيمثل إيه؟
    

لو فهمت الفرق ده، هتكون استوعبت نقطة أساسية جدًا في Kubernetes RBAC.


---
---

# RoleBinding

خلينا نفهم **RoleBinding** من البداية؛ لأنه من أهم مفاهيم Kubernetes RBAC، وبيظهر كتير في CKA.

## **ما هو RoleBinding؟**

الـ **RoleBinding** هو Kubernetes Resource وظيفته ربط مجموعة من الصلاحيات (Role) بمستخدم أو مجموعة مستخدمين أو ServiceAccount.

بمعنى أبسط:

- **Role:** بيحدد إيه الصلاحيات المسموح بها.
    
- **RoleBinding:** بيحدد مين هياخد الصلاحيات دي.
    

تخيل إن عندك شركة:

- Role = وصف الوظيفة والصلاحيات.
    
- RoleBinding = تعيين موظف في الوظيفة دي.
    

## **العلاقة بين Role و RoleBinding**

![IMG-20261118004759952](../../../../../../Attachment/IMG-20261118004759952.png)



## **مثال عملي**

مطلوب منك تسمح لمستخدم اسمه `ahmed` بقراءة Pods داخل Namespace اسمها `development`.

**الخطوة الأولى: إنشاء Role**

```
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: development
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list", "watch"]
```

معنى الصلاحيات:

|Verb|الوظيفة|
|---|---|
|get|قراءة Pod محدد|
|list|عرض قائمة Pods|
|watch|متابعة التغييرات|

**الخطوة الثانية: إنشاء RoleBinding**

```
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: ahmed-pod-reader
  namespace: development
subjects:
  - kind: User
    name: ahmed
    apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: Role
  name: pod-reader
  apiGroup: rbac.authorization.k8s.io
```

ركز في الجزئين دول:

`subjects` = مين هياخد الصلاحيات؟

`roleRef` = هياخد صلاحيات إيه؟

**الخطوة الثالثة: تطبيق الملفات**

```
kubectl apply -f role.yaml
kubectl apply -f rolebinding.yaml
```

**الخطوة الرابعة: اختبار الصلاحيات**

```
kubectl auth can-i get pods \
  --as=ahmed \
  -n development
```

Expected output:

`yes`

لكن:

```
kubectl auth can-i delete pods \
  --as=ahmed \
  -n development
```

Expected output:

`no`

لأننا لم نمنحه صلاحية `delete`.

## **الفرق بين RoleBinding و ClusterRoleBinding**

دي نقطة مهمة جدًا.

|المقارنة|RoleBinding|ClusterRoleBinding|
|---|---|---|
|نطاق الصلاحيات|Namespace محددة|Cluster بالكامل|
|ربط User|نعم|نعم|
|ربط Group|نعم|نعم|
|ربط ServiceAccount|نعم|نعم|
|يمكنه الإشارة إلى Role|نعم|لا، يشير إلى ClusterRole|

مثال مهم:

لو عملت RoleBinding في Namespace اسمها `development`، فالصلاحيات المرتبطة به تكون داخل `development` فقط.

حتى لو استخدمت `ClusterRole` في `roleRef`، فإن RoleBinding يقيّد أثر الصلاحيات بالـ Namespace التي يوجد فيها.

أما ClusterRoleBinding فيمنح الصلاحيات على مستوى الـ Cluster.

## **أوامر مهمة للـ CKA**

```
# Create a Role
kubectl create role pod-reader \
  --verb=get,list,watch \
  --resource=pods \
  -n development

# Create a RoleBinding for a User
kubectl create rolebinding ahmed-reader \
  --role=pod-reader \
  --user=ahmed \
  -n development

# View Roles
kubectl get roles -A

# View RoleBindings
kubectl get rolebindings -A

# Describe a RoleBinding
kubectl describe rolebinding ahmed-reader -n development

# Check permissions
kubectl auth can-i list pods --as=ahmed -n development
```

## **6. اختبر فهمك**

عندك `ClusterRole` اسمه `pod-reader` يسمح بقراءة Pods.

أنشأت له `RoleBinding` داخل Namespace اسمها `dev`.

هل المستخدم المرتبط بهذا الـ RoleBinding يستطيع قراءة Pods في Namespace اسمها `production`؟

---
---

# `set-credentials`

```
k config set-credentials learner \
  --client-key=../Day21-TLS_in_Kubernetes/exersice/learner.key \
  --client-certificate=../Day21-TLS_in_Kubernetes/exersice/issued_learner.crt \
  --embed-certs=true
```

الأمر ده بيستخدم لإضافة بيانات المصادقة (Credentials) لمستخدم اسمه `learner` داخل ملف **kubeconfig**، بحيث يقدر يستخدم شهادة TLS الموقّعة والـ Private Key الخاص بيه للاتصال بـ Kubernetes Cluster.

وده جزء مهم من موضوع **TLS Authentication وUser Authentication في Kubernetes**.

## **1. نشرح الأمر جزء جزء**

الأمر بعد تصحيح علامة الـ Redirection:

```
k config set-credentials learner \
  --client-key=../Day21-TLS_in_Kubernetes/exersice/learner.key \
  --client-certificate=../Day21-TLS_in_Kubernetes/exersice/issued_learner.crt \
  --embed-certs=true
```

|الجزء|وظيفته|
|---|---|
|`k config`|اختصار `kubectl config`|
|`set-credentials`|إضافة أو تعديل Credentials في kubeconfig|
|`learner`|اسم المستخدم داخل kubeconfig|
|`--client-key`|مسار الـ Private Key الخاص بالمستخدم|
|`--client-certificate`|مسار الشهادة الموقّعة الخاصة بالمستخدم|
|`--embed-certs=true`|تضمين محتوى الشهادة والمفتاح داخل kubeconfig بدل الاحتفاظ بمسارات الملفات|

## **2. إيه الفرق بين embed-certs=true وfalse؟**

دي أهم نقطة في الأمر.

**الحالة الأولى: بدون embed-certs**

```
k config set-credentials learner \
  --client-key=learner.key \
  --client-certificate=issued_learner.crt
```

ملف kubeconfig هيحتفظ بمسارات الملفات:

```
users:
  - name: learner
    user:
      client-certificate: learner.crt
      client-key: learner.key
```

يعني Kubernetes يحتاج الملفات تكون موجودة ويمكن الوصول إليها من المسارات المحددة.

**الحالة الثانية: مع embed-certs=true**

```
k config set-credentials learner \
  --client-key=learner.key \
  --client-certificate=issued_learner.crt \
  --embed-certs=true
```

هنا محتوى الملفات بيتحوّل إلى Base64 ويتخزن داخل kubeconfig نفسه:

```
users:
  - name: learner
    user:
      client-certificate-data: LS0tLS1CRUdJTi...
      client-key-data: LS0tLS1CRUdJTi...
```

Self-contained kubeconfig

مش هتحتاج ملفات الشهادة والمفتاح الأصلية عشان تستخدم الـ kubeconfig بعد كده.

**ملحوظة أمنية:** الـ Private Key أصبح موجودًا داخل kubeconfig، وBase64 مش Encryption. لازم تحافظ على سرية الملف وصلاحيات الوصول إليه.

## **3. إمتى نستخدم الأمر ده؟**

تستخدمه لما تكون أنشأت Certificate لمستخدم وتريد تجهيز kubeconfig للمصادقة باستخدام Client Certificate Authentication.

مثلًا في سيناريو المستخدم `learner`:

**Certificate creation workflow**

1. **Generate Private Key**
    
    `learner.key`
    
2. **Generate CSR**
    
    `learner.csr`
    
3. **Submit CSR to CA**
    
    Kubernetes CA أو جهة إصدار شهادات أخرى.
    
4. **Receive signed Certificate**
    
    `issued_learner.crt`
    
5. **Configure kubeconfig**
    
    `kubectl config set-credentials learner ...`
    
6. **Bind permissions using RBAC**
    
    RoleBinding أو ClusterRoleBinding.
    

## **4. هل الأمر ده كفاية عشان المستخدم يتصل بالـ Cluster؟**

لا. هو بيجهز Credentials فقط.

تحتاج كمان تعمل Context يربط المستخدم بالـ Cluster:

```
k config set-context learner-context \
  --cluster=kubernetes \
  --user=learner
```

ثم تستخدمه:

```
k config use-context learner-context
```

وتختبر الاتصال:

```
k get pods
```

لكن لازم تكون أضفت معلومات الـ Cluster والـ Certificate Authority في kubeconfig، ولازم تكون منحت المستخدم الصلاحيات المناسبة باستخدام RBAC.

## **5. نقطة مهمة جدًا للـ CKA**

احفظ الفرق بين الـ Flags دي:

|Flag|المعنى|
|---|---|
|`--client-key`|Private Key للمستخدم|
|`--client-certificate`|شهادة المستخدم الموقّعة|
|`--embed-certs=true`|تضمين الشهادات والمفاتيح داخل kubeconfig|
|`--certificate-authority`|شهادة الـ CA المستخدمة للتحقق من هوية الـ API Server|

لاحظ إن `--certificate-authority` تخص إعدادات الـ Cluster، وليست شهادة المستخدم.

**سؤال مهم للتأكد من فهمك:**

لو نفذت الأمر باستخدام `--embed-certs=true`، وبعدها حذفت الملفين `learner.key` و`issued_learner.crt` من الجهاز، هل سيظل بإمكانك استخدام kubeconfig للمصادقة كمستخدم `learner`؟

فكر في الإجابة قبل ما تكمل.