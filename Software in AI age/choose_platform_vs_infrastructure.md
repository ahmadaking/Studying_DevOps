# كيف تختار بين Platform Engineering و Infrastructure Engineering

> تحليل واقعي بناءً على خلفيتك وموقعك (مصر/السعودية) وطموحاتك المهنية.

---

## السؤال الحقيقي: "أنا من النوع الذي..."

الاختيار بين Platform Engineering و Infrastructure Engineering ليس عن "أيهما أفضل" — بل عن **"أيهما أنا"**.

### Infrastructure Engineer = "أنا أحب أن أبني الأساسات وأحميها"

| إذا كنت... | فأنت Infrastructure Engineer |
|---|---|
| تستمتع بـ troubleshooting شبكات معقدة | ✅ |
| تُفضل العمل بمفردك أو مع فريق صغير | ✅ |
| تُحب أن تفهم "كيف تعمل الأشياء تحت الغطاء" | ✅ |
| تستمتع بـ Linux kernel tuning و performance optimization | ✅ |
| تُفضل الـ on-call إذا كان لإصلاح infrastructure | ✅ |
| تُحب أن تكون "الشخص الذي يعرف كل شيء" عن البنية التحتية | ✅ |
| تستمتع بـ capacity planning و cost optimization | ✅ |
| تُفضل أن يكون عملك "invisible" — النظام يعمل ولا أحد يدري | ✅ |

### Platform Engineer = "أنا أحب أن أبني أدوات للآخرين"

| إذا كنت... | فأنت Platform Engineer |
|---|---|
| تستمتع بـ building products للمطورين | ✅ |
| تُفضل العمل مع فرق متعددة | ✅ |
| تُحب أن تُقلل الـ friction للآخرين | ✅ |
| تستمتع بـ API design و CLI tools | ✅ |
| تُحب أن ترى adoption metrics ترتفع | ✅ |
| تُفضل أن يكون عملك "visible" — المطورون يستخدمون أدواتك يومياً | ✅ |
| تستمتع بـ product management (roadmaps, prioritization) | ✅ |
| تُحب أن تكون "enabler" — تُمكّن الآخرين من العمل أسرع | ✅ |

---

## اختبار بسيط: أي سيناريو يُشعرك بالحماس؟

### السيناريو 1: Infrastructure

> "فاتورة AWS ارتفعت 40% هذا الشهر. مديرك يطلب منك أن تكتشف السبب. تُحلل CloudWatch metrics، تكتشف أن فريق ML يُشغل GPUs idle 60% من الوقت. تُصمم MIG configuration يُقلل idle time إلى 10% وتُوفر $50K/شهر."

**إذا شعرت بالحماس:** Infrastructure Engineering

### السيناريو 2: Platform

> "فريق من 20 مطور يشتكون أن نشر تطبيق جديد يأخذ 3 أيام. تبني template في Backstage يُنشئ repo + CI/CD + K8s + monitoring في 10 دقائق. بعد شهر، 95% من الفرق تستخدمه وتقلل time-to-deploy من 3 أيام إلى 10 دقائق."

**إذا شعرت بالحماس:** Platform Engineering

---

## الفرق في العمل اليومي — الواقع

### Infrastructure Engineer — يوم نموذجي

```
08:00 - مراجعة alerts الليلة
        - Postgres replica تأخر — investigate
        - Network latency في eu-west-1 — analyze

09:00 - Standup مع فريق Infrastructure (4-6 أشخاص)

09:30 - تحليل root cause لـ incident
        - tcpdump, Wireshark, logs
        - اكتشاف: routing table misconfiguration

11:00 - تصميم Terraform change
        - إضافة redundant path
        - مراجعة مع فريق قبل التطبيق

12:00 - الغداء

13:00 - اجتماع cost optimization
        - Reserved Instances analysis
        - Spot Instances strategy

14:30 - كتابة runbook
        - "كيف نستعيد قاعدة البيانات من backup"

15:30 - مراجعة تصميم شبكة لفريق جديد
        - AI team يحتاج GPUs مع high bandwidth

16:30 - تدريب مهندس جونيور
        - Linux performance debugging
```

**الشعور:** "أنا أحمي القلعة. بدوني، كل شيء يسقط."

### Platform Engineer — يوم نموذجي

```
08:00 - مراجعة PRs في repos المنصة
        - Template جديد لـ "إنشاء AI service"

09:00 - Standup مع فريق Platform (5-8 أشخاص)

09:30 - Pair programming مع مطور
        - يواجه مشكلة في النشر على K8s
        - تكتشف أن documentation غير واضح — تُصلحه

11:00 - اجتماع مع فريق ML
        - ما الذي يُبطئهم؟
        - يحتاجون GPU self-service — تضيفه للـ roadmap

12:00 - الغداء

13:00 - تصميم API جديد
        - "create-ai-inference-service" endpoint
        - يُنشئ KServe + vLLM + vector DB تلقائياً

14:30 - مراجعة adoption metrics
        - نسبة استخدام self-service: 78%
        - الهدف: 90% — ما الخطوة التالية؟

15:30 - اجتماع مع فريق الأمان
        - كيف نُدمج security scanning في Golden Path؟

16:30 - كتابة blog post داخلي
        - "كيف تُنشر model على منصتنا في 5 دقائق"
```

**الشعور:** "أنا أُسهّل حياة الناس. كل يوم أبني شيئاً يُوفّر ساعات."

---

## الفرق في الضغط النفسي

| البُعد | Infrastructure Engineer | Platform Engineer |
|---|---|---|
| **الضغط اليومي** | متوسط | منخفض إلى متوسط |
| **الضغط في الحوادث** | عالٍ جداً | منخفض |
| **الـ on-call** | متكرر ومرهق | أقل تكراراً |
| **الشعور بالإنجاز** | "أصلحت المشكلة" | "بنيت شيئاً جديداً" |
| **التقدير** | غير مرئي (حتى يفشل شيء) | مرئي (المطورون يشكرونك) |
| **الإرهاق** | أعلى (burnout شائع) | أقل |

> **الحقيقة:** Infrastructure Engineers يتعرضون لـ burnout أكثر لأنهم "الملاذ الأخير" عندما يسقط الإنتاج. Platform Engineers لديهم buffer — هم يبنون للمطورين، وليس للمستخدمين النهائيين. citeweb_search:14#7

---

## الفرق في المهارات المطلوبة

| المهارة | Infrastructure Engineer | Platform Engineer |
|---|---|---|
| **Linux** | ⭐⭐⭐⭐⭐ عميق جداً | ⭐⭐⭐⭐ عالي |
| **Networking** | ⭐⭐⭐⭐⭐ عميق جداً | ⭐⭐⭐⭐ عالي |
| **Storage** | ⭐⭐⭐⭐⭐ عميق جداً | ⭐⭐⭐ متوسط |
| **Cloud** | ⭐⭐⭐⭐ عالي | ⭐⭐⭐⭐⭐ عميق جداً |
| **Kubernetes** | ⭐⭐⭐⭐ عالي | ⭐⭐⭐⭐⭐ عميق جداً |
| **Programming** | ⭐⭐⭐ متوسط | ⭐⭐⭐⭐⭐ عالي |
| **API Design** | ⭐⭐ أساسي | ⭐⭐⭐⭐⭐ عالي |
| **Product Thinking** | ⭐⭐ أساسي | ⭐⭐⭐⭐⭐ عالي |
| **Communication** | ⭐⭐⭐ متوسط | ⭐⭐⭐⭐⭐ عالي |
| **Documentation** | ⭐⭐⭐⭐ عالي | ⭐⭐⭐⭐⭐ عالي |

---

## الفرق في الراتب والسوق

### الولايات المتحدة (2026)

| الدور | Junior | Mid | Senior | Staff |
|---|---|---|---|---|
| **Infrastructure Engineer** | $70K - $100K | $100K - $140K | $130K - $170K | $180K - $280K |
| **Platform Engineer** | $80K - $110K | $110K - $150K | $160K - $220K | $200K - $350K |

> **Platform Engineer يتقاضى 10-20% أكثر** في المتوسط لأن programming skills نادرة في هذا المجال. citeweb_search:14#0

### مصر والسعودية (2026)

| الدور | مصر (Remote US/EU) | السعودية (On-site) |
|---|---|---|
| **Infrastructure Engineer (Senior)** | $60K - $90K | $80K - $120K (tax-free) |
| **Platform Engineer (Senior)** | $70K - $100K | $90K - $140K (tax-free) |
| **AI Infrastructure Engineer (Senior)** | $80K - $120K | $100K - $160K (tax-free) |

> **الملاحظة:** العمل مع عملاء أمريكيين/أوروبيين يُضاعف الراتب مقارنة بالسوق المحلي.

---

## أنت في مصر/السعودية — ما الفرق؟

### السوق المحلي (مصر/السعودية)

| البُعد | Infrastructure Engineer | Platform Engineer |
|---|---|---|
| **الطلب** | عالٍ (كل شركة تحتاج) | متوسط (شركات كبيرة فقط) |
| **الفرص** | Banks, Telecoms, Government | Fintech, SaaS, Startups |
| **النمو** | مستقر | نامي بسرعة |
| **الراتب** | $40K - $80K | $50K - $100K |

### العمل Remote مع أمريكا/أوروبا

| البُعد | Infrastructure Engineer | Platform Engineer |
|---|---|---|
| **الطلب** | عالٍ | عالٍ جداً |
| **الفرص** | SaaS, Fintech, AI Companies | SaaS, Fintech, AI Companies |
| **الراتب** | $80K - $150K | $100K - $180K |
| **الفرصة الأفضل** | ✅ | ✅✅ |

> **الخلاصة:** إذا كنت تستهدف Remote مع أمريكا/أوروبا — Platform Engineering أفضل بكثير. إذا كنت تستهدف السوق المحلي — Infrastructure Engineering أكثر أماناً.

---

## علامات تُخبرك أنك بحاجة للتخصص

### علامات أنك بحاجة لـ Infrastructure Engineering

| العلامة | التوضيح |
|---|---|
| تُحب أن تعرف "لماذا" كل شيء يعمل | تستمتع بـ strace, tcpdump, kernel logs |
| تستمتع بـ capacity planning | تحسب: "كم سيرفر نحتاج بعد 6 أشهر؟" |
| تُفضل العمل في شركة تقليدية | Banks, Telecoms, Manufacturing |
| تريد أن تكون "الشخص الوحيد الذي يعرف" | Expertise نادرة = job security |
| تستمتع بـ on-call إذا كان لإصلاح infrastructure | "القلعة تحتاج حارس" |

### علامات أنك بحاجة لـ Platform Engineering

| العلامة | التوضيح |
|---|---|
| تستمتع بـ building tools للآخرين | "أريد أن أُسهّل حياة الناس" |
| تُحب أن ترى metrics تتحسن | Adoption, time-to-deploy, developer satisfaction |
| تريد أن تعمل في شركة تقنية ناشئة | SaaS, Fintech, AI |
| تستمتع بـ product management | Roadmaps, prioritization, user feedback |
| تريد أن تكون "visible" | "المطورون يعرفون اسمي" |

---

## مسارات التحول من DevOps

### من DevOps إلى Infrastructure Engineer

```
DevOps Engineer
    ↓ (إضافة عمق)
Linux Deep Dive (systemd, kernel, eBPF)
    ↓
Networking Deep Dive (BGP, service mesh, DDoS)
    ↓
Storage Deep Dive (distributed storage, backup strategies)
    ↓
Senior Infrastructure Engineer
    ↓
Staff Infrastructure Engineer / Infrastructure Architect
```

**الوقت المطلوب:** 12-18 شهر

### من DevOps إلى Platform Engineer

```
DevOps Engineer
    ↓ (إضافة عرض)
Kubernetes Deep Dive (operators, CRDs, multi-tenancy)
    ↓
Programming (Go/Python — CLIs, APIs, operators)
    ↓
Developer Experience (Backstage, Golden Paths, self-service)
    ↓
Senior Platform Engineer
    ↓
Staff Platform Engineer / Head of Platform
```

**الوقت المطلوب:** 12-18 شهر

---

## التوصية النهائية — بناءً على وضعك

### أنت في مصر/السعودية + تستهدف Remote مع أمريكا/أوروبا

**التوصية: Platform Engineering + AI Infrastructure**

| السبب | التوضيح |
|---|---|
| **الطلب** | AI Infrastructure Engineers نادرون — supply منخفض |
| **الراتب** | 20-40% أكثر من Infrastructure التقليدي |
| **المستقبل** | AI لن يختفي — GPUs و model serving مطلوبان |
| **ميزتك** | خلفية AI + DevOps = combination نادر |

**الخطة:**
1. أكمل Docker → Kubernetes → Terraform (الأساس)
2. أضف GPU Scheduling + Model Serving (AI Infra)
3. ابنِ مشروع "AI Inference Platform" (portfolio)
4. استهدف: "Platform Engineer — AI Infrastructure" أو "ML Platform Engineer"

### أنت في مصر/السعودية + تستهدف السوق المحلي

**التوصية: Infrastructure Engineering (مع مسار إلى AI Infra)**

| السبب | التوضيح |
|---|---|
| **الطلب** | Banks, Telecoms, Government — كلهم يحتاجون Infrastructure |
| **الاستقرار** | وظائف حكومية وبنوك = أمان وظيفي |
| **النمو** | AI يدخل السوق المحلي — تحتاج AI Infra |

**الخطة:**
1. أكمل Docker → Kubernetes → Terraform (الأساس)
2. أضف Networking + Storage deep dive
3. أضف AI Infrastructure (GPU scheduling, model serving)
4. استهدف: "Infrastructure Engineer" ثم "Senior Infra Engineer — AI"

---

## الجدول النهائي: أي دور يناسبك؟

| إذا كنت... | اختر... | السبب |
|---|---|---|
| تُحب troubleshooting و "الغموض التقني" | Infrastructure Engineer | هذا هو عملك |
| تُحب building products للآخرين | Platform Engineer | هذا هو عملك |
| تريد أعلى راتب في shortest time | Platform Engineer + AI Infra | Supply منخفض |
| تريد أكثر استقرار وظيفي | Infrastructure Engineer | الطلب دائم |
| تريد أن تعمل في startup/tech company | Platform Engineer | Culture match |
| تريد أن تعمل في bank/government | Infrastructure Engineer | Culture match |
| تستمتع بـ on-call و incident response | Infrastructure Engineer | "القلعة تحتاج حارس" |
| تستمتع بـ metrics و adoption | Platform Engineer | "أريد أن أرى impact" |
| تُحب Linux kernel و networking | Infrastructure Engineer | Deep technical |
| تُحب APIs و CLIs و developer tools | Platform Engineer | Product-oriented |

---

## الخلاصة

> **لا يوجد "أفضل" — يوجد "أنسب لك".**

- إذا كنت "حارس القلعة" — Infrastructure Engineering
- إذا كنت "باني الطرق" — Platform Engineering
- إذا كنت تستهدف Remote مع أمريكا/أوروبا — Platform + AI Infra = الأعلى راتباً
- إذا كنت تستهدف السوق المحلي — Infrastructure = الأكثر أماناً

**أنت الآن في DevOps بـ 3 سنوات. هذا هو الوقت المثالي للاختيار. لا تنتظر.**

> "The best time to plant a tree was 20 years ago. The second best time is now."
