---
title: Backend / DevOps Engineer Roadmap 
aliases: [Backend Roadmap, Python Backend Plan, خطة Backend] 
tags:
- roadmap
- backend
- devops
- python
- fastapi
- career/saudi-market status: in-progress created: 2026-09-28 duration: 5-7 months weekly-hours: 10-12 current-phase: 0 cssclasses: [rtl]
---


# 🚀 Backend / DevOps Engineer Roadmap

> [!abstract] الهدف مش مجرد تعلم Python، لكن التحول إلى **Backend + Cloud + DevOps Engineer** قابل للتقديم على **السوق السعودي**. كل مرحلة بتنتج جزء من **مشروع حقيقي واحد** بيثبت الـ Stack كله في النهاية.

> [!tip] الفكرة الأساسية أضيف **Development حقيقي** إلى خبرتي الحالية في DevOps، بدل ما أبدأ مسار جديد من الصفر. (مش هدفي Full Stack، فـ JavaScript/React **خارج المسار الأساسي** دلوقتي.)

---

## 📌 Table of Contents

- [الشكل النهائي](#🏗️%20الشكل%20النهائي)
- [المدة والتوزيع](#⏱️%20المدة%20والتوزيع)
- [خريطة المراحل](#🗺️%20خريطة%20المراحل)
- المراحل: [0](#المرحلة%200%20—%20Python%20Refresh) · [1](#المرحلة%201%20—%20HTTP%20+%20REST) · [2](#المرحلة%202%20—%20FastAPI) · [3](#المرحلة%203%20—%20Pydantic) · [4](#المرحلة%204%20—%20PostgreSQL) · [5](#المرحلة%205%20—%20SQLAlchemy) · [6](#المرحلة%206%20—%20Authentication%20&%20Authorization) · [7](#المرحلة%207%20—%20Redis) · [8](#المرحلة%208%20—%20Celery%20+%20Background%20Jobs) · [9](#المرحلة%209%20—%20pytest) · [10](#المرحلة%2010%20—%20Docker) · [11](#المرحلة%2011%20—%20Kubernetes) · [12](#المرحلة%2012%20—%20GitHub%20Actions) · [13](#المرحلة%2013%20—%20AWS)
- [المشروع النهائي](#🎯%20المشروع%20النهائي)
- [الجدول الزمني](#📅%20الجدول%20الزمني%20الواقعي)
- [Progress Tracker](#✅%20Progress%20Tracker)

---

## 🏗️ الشكل النهائي

```mermaid
flowchart TD
    A[React - optional] -->|HTTPS| B[Nginx]
    B --> C[FastAPI<br/>REST API · Pydantic · Auth/RBAC]
    C --> D[(PostgreSQL)]
    C --> E[(Redis)]
    E --> F[Celery Workers]
```

**Pipeline التسليم:**

```mermaid
flowchart LR
    Docker --> Kubernetes --> GH[GitHub Actions] --> AWS
```

---

## ⏱️ المدة والتوزيع

|البند|القيمة|
|---|---|
|**المدة**|5–7 شهور بدوام جزئي|
|**الساعات الأسبوعية**|10–12 ساعة|
|**60%**|Coding|
|**25%**|Architecture / Reading|
|**15%**|DevOps (عندي أساس جيد أصلًا)|

> [!warning] مش "ذاكر كورسات" المسار مبني على **بناء مشروع حقيقي**، مش مشاهدة كورسات.

---

## 🗺️ خريطة المراحل

```mermaid
flowchart TD
    P0[0. Python] --> P1[1. HTTP / REST]
    P1 --> P2[2. FastAPI]
    P2 --> P3[3. Pydantic]
    P3 --> P4[4. PostgreSQL]
    P4 --> P5[5. SQLAlchemy]
    P5 --> P6[6. Auth / RBAC]
    P6 --> P7[7. Redis]
    P7 --> P8[8. Celery / Jobs]
    P8 --> P9[9. pytest]
    P9 --> P10[10. Docker]
    P10 --> P11[11. Kubernetes]
    P11 --> P12[12. GitHub Actions]
    P12 --> P13[13. AWS]
```

|#|المرحلة|المدة|مخرَج المشروع|
|---|---|---|---|
|0|Python Refresh|2–3 أسابيع|Production-quality Python|
|1|HTTP + REST|1–2 أسبوع|API بدون Framework|
|2|FastAPI|3–4 أسابيع|Layered API|
|3|Pydantic|1 أسبوع|Schemas & Settings|
|4|PostgreSQL|3 أسابيع|Database Design|
|5|SQLAlchemy|2–3 أسابيع|ORM + Alembic|
|6|Auth & RBAC|2–3 أسابيع|JWT + Roles|
|7|Redis|1–2 أسبوع|Cache + Rate limit|
|8|Celery|2 أسبوع|Background jobs|
|9|pytest|2 أسبوع|Test suite + CI|
|10|Docker|2 أسبوع|Compose stack|
|11|Kubernetes|4–6 أسابيع|K8s manifests|
|12|GitHub Actions|1–2 أسبوع|CI/CD + OIDC|
|13|AWS|3–4 أسابيع|EKS + RDS + ElastiCache|

---

## المرحلة 0 — Python Refresh

**⏳ المدة:** 2–3 أسابيع

> [!info] مبدأ درست Python قبل كده → **مش هبدأ من الصفر**. الهدف: أقرأ codebase حقيقي وأكتب production-quality Python (مش أبقى language expert).

### ✅ Checklist

**Core:**

- [ ] Syntax & Functions
- [ ] Classes & Inheritance
- [ ] Exceptions
- [ ] Modules / Packages
- [ ] Virtual environments
- [ ] Type hints
- [ ] Dataclasses
- [ ] Decorators
- [ ] Context managers
- [ ] Iterators / Generators
- [ ] `async` / `await`

**Standard library:**

- [ ] `typing` · `pathlib` · `logging` · `json`
- [ ] `datetime` · `uuid` · `os` · `subprocess`

**Typing متقدم (مهم جدًا):**

- [ ] `Optional` · `Union` · `Literal`
- [ ] `TypedDict` · `Protocol` · `Generic`

```python
def create_user(name: str, age: int) -> User:
    ...
```

---

## المرحلة 1 — HTTP + REST

**⏳ المدة:** 1–2 أسبوع

### ✅ Checklist

- [ ] Request / Response
- [ ] Methods: `GET` `POST` `PUT` `PATCH` `DELETE`
- [ ] Headers · Query params · Path params · Request body
- [ ] JSON · Cookies · `Content-Type` · `Authorization`
- [ ] CORS
- [ ] Idempotency

**Status codes:**

|Code|المعنى|
|---|---|
|200 / 201 / 204|نجاح / تم الإنشاء / بدون محتوى|
|400 / 401 / 403 / 404|خطأ عميل / غير مصادَق / ممنوع / غير موجود|
|409 / 422 / 429|تعارض / بيانات غير صالحة / Rate limit|
|500 / 502 / 503|أخطاء سيرفر|

### 🛠️ تطبيق

اكتب API بسيط **بدون Framework**:

```
GET    /users
GET    /users/{id}
POST   /users
PATCH  /users/{id}
DELETE /users/{id}
```

> [!success] الهدف أفهم **ما الذي يفعله FastAPI خلف الكواليس**.

---

## المرحلة 2 — FastAPI

**⏳ المدة:** 3–4 أسابيع

### ✅ Checklist

- [ ] Routing · Path/Query params · Request body
- [ ] Response models
- [ ] Dependency Injection
- [ ] Middleware
- [ ] Exception handling
- [ ] Background tasks
- [ ] Configuration
- [ ] OpenAPI / Swagger
- [ ] `APIRouter`
- [ ] Service Layer
- [ ] Repository Layer

### 📁 هيكل المشروع

```
app/
├── main.py
├── api/
│   └── users.py
├── services/
│   └── user_service.py
├── repositories/
│   └── user_repository.py
├── models/
├── schemas/
└── core/
```

> [!note] هنا بتتعلم **Software Architecture** وليس Framework فقط.

---

## المرحلة 3 — Pydantic

**⏳ المدة:** 1 أسبوع

### ✅ Checklist

- [ ] `BaseModel` · `Field`
- [ ] Validation · Custom validators
- [ ] Nested models
- [ ] Serialization / Deserialization
- [ ] Settings + Environment variables

```python
class CreateUserRequest(BaseModel):
    name: str
    email: EmailStr
    age: int = Field(gt=18)
```

> [!important] مفهوم أساسي الفرق بين: **Input schema** ≠ **Database model** ≠ **Output schema**

---

## المرحلة 4 — PostgreSQL

**⏳ المدة:** 3 أسابيع

> [!info] الانتقال المطلوب من: _"أقدر أدير PostgreSQL"_ → إلى: _"أقدر **أصمم Application Database**"_.

### ✅ Checklist

- [ ] Tables · PK · FK · Constraints
- [ ] Indexes
- [ ] Transactions · Isolation levels · Locks
- [ ] Joins · Aggregations · Views
- [ ] `EXPLAIN` / `EXPLAIN ANALYZE`
- [ ] Normalization / Denormalization
- [ ] Pagination
- [ ] N+1 problem
- [ ] Connection pooling

### 🛠️ مشروع

```
Users · Organizations · Projects · Tasks · Comments
```

مع relationships حقيقية.

---

## المرحلة 5 — SQLAlchemy

**⏳ المدة:** 2–3 أسابيع

### ✅ Checklist

- [ ] SQLAlchemy **2.x**
- [ ] Engine · Session · `AsyncSession`
- [ ] ORM Models · Relationships
- [ ] Queries · Transactions
- [ ] **Alembic** (Migrations)

> [!warning] Production rule مفيش `CREATE TABLE` يدوي. `Migration → Database version → Alembic`

---

## المرحلة 6 — Authentication & Authorization

**⏳ المدة:** 2–3 أسابيع

### ✅ Checklist

- [ ] Authentication vs Authorization
- [ ] Password hashing
- [ ] JWT · Access tokens · Refresh tokens
- [ ] OAuth2
- [ ] RBAC · Permissions

### 🛠️ تطبيق

**Models:** `User` · `Role` · `Permission` **Roles:** `Admin` · `Manager` · `Employee`

**Endpoints:**

```
POST /auth/login
POST /auth/refresh
GET  /users/me
GET  /admin/users      ← Admin only
```

---

## المرحلة 7 — Redis

**⏳ المدة:** 1–2 أسبوع

> [!info] مش هدفي أحفظ commands، هدفي أفهم **استخداماته في الـ Architecture**.

### ✅ Checklist

- [ ] Cache
- [ ] Session
- [ ] Rate limiting
- [ ] Distributed locks
- [ ] Counters
- [ ] Temporary data
- [ ] Pub/Sub
- [ ] TTL
- [ ] Cache invalidation
- [ ] Cache-aside pattern

```mermaid
flowchart LR
    Client --> FastAPI --> Redis
    Redis -->|cache hit| Response
    Redis -->|cache miss| PG[(PostgreSQL)]
```

> [!tip] System Design نقطة مهمة جدًا في المقابلات.

---

## المرحلة 8 — Celery + Background Jobs

**⏳ المدة:** 2 أسبوع

هنا بداية **Distributed Systems** عمليًا.

```mermaid
flowchart TD
    API[FastAPI] -->|enqueue job| R[(Redis)]
    R --> W[Celery Worker]
    W --> E[Send Email]
    W --> G[Generate Report]
    W --> F[Process File]
    W --> X[Call External API]
```

### ✅ Checklist

- [ ] Task · Worker · Broker · Result backend
- [ ] Retries · Timeouts
- [ ] Periodic tasks (Celery Beat)
- [ ] Failure handling
- [ ] Idempotency

> [!question] سؤال مقابلة **ليه مش بنفذ كل حاجة جوه الـ HTTP request؟**

---

## المرحلة 9 — pytest

**⏳ المدة:** 2 أسبوع

> [!quote] التحول من _Developer_ → إلى _Professional Software Engineer_

### ✅ Checklist

- [ ] fixtures · parametrize · mocking
- [ ] Unit tests
- [ ] Integration tests
- [ ] API tests (`httpx` + `TestClient`)
- [ ] Database tests
- [ ] CI: `git push → GitHub Actions → pytest → build`

```
tests/
├── unit/
├── integration/
└── api/
```

---

## المرحلة 10 — Docker

**⏳ المدة:** 2 أسبوع (عندي خبرة، لكن **من منظور Developer**)

### ✅ Checklist

- [ ] Multi-stage builds
- [ ] Non-root containers
- [ ] Environment variables · Secrets
- [ ] Healthchecks
- [ ] Graceful shutdown
- [ ] Networking · Volumes
- [ ] Image optimization

### 🛠️ Compose Stack

- [ ] FastAPI
- [ ] PostgreSQL
- [ ] Redis
- [ ] Celery worker
- [ ] Celery beat

---

## المرحلة 11 — Kubernetes

**⏳ المدة:** 4–6 أسابيع

> [!info] أستفيد من دراستي الحالية لـ K8s، لكن أعمل deploy **لتطبيق أنا كتبته**.

### ✅ Checklist

**أساسيات:**

- [ ] Pod · Deployment · Service
- [ ] ConfigMap · Secret

**متقدم:**

- [ ] Ingress
- [ ] Probes · Resources
- [ ] HPA
- [ ] PersistentVolume · StatefulSet

**Operations:**

- [ ] Rolling Update
- [ ] Rollback
- [ ] Autoscaling

**Deploy:** FastAPI · Celery Worker · Redis · PostgreSQL

> [!warning] مهم أتعلم **إيه اللي ما أشغّلوش جوه الـ cluster بنفسي**. PostgreSQL و Redis غالبًا أفضل كـ **AWS managed services** (RDS / ElastiCache) في سيناريو production بسيط.

---

## المرحلة 12 — GitHub Actions

**⏳ المدة:** 1–2 أسبوع

```mermaid
flowchart LR
    Dev --> Push[Git Push] --> GHA[GitHub Actions]
    GHA --> Lint --> Test --> Scan[Security Scan] --> Build[Build Image] --> Push2[Push Image]
    Push2 --> Reg[Container Registry] --> K8s[Kubernetes]
```

### ✅ Checklist

- [ ] CI / CD
- [ ] Artifacts
- [ ] Secrets · Environments
- [ ] Deployment strategies
- [ ] **OIDC**

> [!success] هدف خاص **GitHub Actions → AWS بدون static AWS credentials** عن طريق OIDC.

---

## المرحلة 13 — AWS

**⏳ المدة:** 3–4 أسابيع

> [!info] لا أدرس AWS كلها. أركز على اللي محتاجه لـ Backend في السوق السعودي.

### ✅ Checklist

- [ ] IAM
- [ ] VPC
- [ ] EC2
- [ ] ALB
- [ ] ECR
- [ ] S3
- [ ] RDS
- [ ] ElastiCache
- [ ] CloudWatch
- [ ] Route 53
- [ ] Secrets Manager
- [ ] **EKS** (بعد ما أبقى مرتاح مع Kubernetes)

### 🏛️ Architecture النهائية

```mermaid
flowchart TD
    Internet --> R53[Route 53] --> ALB
    ALB --> EKS
    subgraph EKS[EKS Cluster]
        FA[FastAPI]
        CW[Celery]
    end
    EKS --> RDS[(RDS PostgreSQL)]
    EKS --> EC[(ElastiCache Redis)]
    EKS --> S3[(S3)]
```

---

## 🎯 المشروع النهائي

> [!important] قاعدة **مش 10 مشاريع صغيرة.** مشروع واحد يكبر معايا.

### **Enterprise Service Management Platform**

نظام لإدارة: `Organizations` · `Users` · `Teams` · `Tickets` · `Projects` · `Tasks` · `Comments` · `Attachments` · `Notifications`

|مرحلة المشروع|المحتوى|
|---|---|
|1|FastAPI · PostgreSQL · SQLAlchemy · Pydantic|
|2|Authentication · Authorization · RBAC|
|3|Redis · Caching · Rate limiting|
|4|Celery · Background jobs · Email · Reports|
|5|pytest|
|6|Docker · Docker Compose|
|7|Kubernetes|
|8|GitHub Actions|
|9|AWS|

### 📦 هيكل الـ Repo (Portfolio)

```
enterprise-service-platform/
│
├── app/
├── tests/
├── migrations/
├── Dockerfile
├── compose.yaml
├── k8s/
├── .github/
│   └── workflows/
│
├── README.md
├── ARCHITECTURE.md
├── ROADMAP.md
└── ADRs/
```

### 📝 ADRs (Architecture Decision Records)

- [ ] ADR-001 — Why PostgreSQL?
- [ ] ADR-002 — Why Redis?
- [ ] ADR-003 — Why Celery?
- [ ] ADR-004 — Why Kubernetes?
- [ ] ADR-005 — Why AWS RDS?
- [ ] ADR-006 — Why asynchronous processing?

> [!note] متوافق مع طريقة بنائي الحالية لـ **Customer Portal**، لكن الهدف هنا إثبات **Software Engineering / Backend competency** وليس DevOps فقط.

---

## 📅 الجدول الزمني الواقعي

> بمعدل **10–12 ساعة أسبوعيًا**

|الشهر|التركيز|
|---|---|
|**1**|Python + HTTP + REST + FastAPI|
|**2**|Pydantic + PostgreSQL + SQLAlchemy|
|**3**|Auth + Redis + Celery|
|**4**|pytest + Docker|
|**5**|Kubernetes + التطبيق|
|**6**|GitHub Actions + AWS|
|**7**|تحسين المشروع + System Design + Interview|

> [!warning] توقعات واقعية بعد الشهر السادس **مش معناه** إني بقيت Senior Backend Developer، لكن أقدر بشكل معقول أقدم نفسي كـ **Backend/DevOps Engineer** لو التطبيق فعليًا جيد وعندي فهم حقيقي لما بنيته.

---

## ✅ Progress Tracker

- [ ] Phase 0 — Python Refresh
- [ ] Phase 1 — HTTP + REST
- [ ] Phase 2 — FastAPI
- [ ] Phase 3 — Pydantic
- [ ] Phase 4 — PostgreSQL
- [ ] Phase 5 — SQLAlchemy
- [ ] Phase 6 — Auth & RBAC
- [ ] Phase 7 — Redis
- [ ] Phase 8 — Celery
- [ ] Phase 9 — pytest
- [ ] Phase 10 — Docker
- [ ] Phase 11 — Kubernetes
- [ ] Phase 12 — GitHub Actions
- [ ] Phase 13 — AWS
- [ ] 🏁 Final: Portfolio + ADRs + System Design + Interview prep

---

## 🔗 Related Notes

- [Customer Portal](Customer%20Portal)
- [Kubernetes Study Notes](Kubernetes%20Study%20Notes)
- [System Design Notes](System%20Design%20Notes)
- [Interview Prep](Interview%20Prep)

## 📓 Weekly Log

```dataview
TABLE week, hours, phase
FROM "Backend Log"
SORT file.name DESC
```