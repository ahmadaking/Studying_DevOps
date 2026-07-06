# Odoo Architecture Diagram

## Overview

Odoo is a full ERP platform built on Python's WSGI stack. It shares the same HTTP plumbing as Flask (Werkzeug) but adds a massive business layer on top.

---

## Architecture Diagram (Mermaid)

```mermaid
flowchart TB
    subgraph CLIENT["📱 CLIENT LAYER"]
        BROWSER["Web Browser"]
        MOBILE["Mobile App"]
        API_CLIENT["REST API Clients"]
        XMLRPC["XML-RPC Clients"]
        CLI["CLI / Scripts"]
    end

    subgraph PROXY["🔒 REVERSE PROXY"]
        NGINX["Nginx / Load Balancer
SSL termination • Static files • Proxy pass"]
    end

    subgraph WSGI_S["⚙️ WSGI SERVER"]
        GUNICORN["Gunicorn OR
Odoo Built-in Workers"]
    end

    subgraph ODOO["🟠 ODOO FRAMEWORK"]
        WERKZEUG["Werkzeug (WSGI Utility)
Request/Response objects • URL Routing • Session handling"]

        subgraph CORE["Odoo Core"]
            CONTROLLERS["Controllers (HTTP routes)"]
            ORM["ORM (Object-Relational Mapping)"]
            QWEB["QWeb (Templating)"]
            SECURITY["Security / Access Rights"]
        end

        subgraph MODULES["Business Modules (Apps)"]
            CRM["CRM"]
            ACC["Accounting"]
            INV["Inventory"]
            SALES["Sales"]
            MFG["Manufacturing"]
            HR["HR / Payroll"]
        end
    end

    subgraph DATA["💾 DATA LAYER"]
        POSTGRES[(PostgreSQL
All business data)]
        FILESTORE[(Filestore
Attachments • Reports • Images)]
    end

    subgraph OPTIONAL["🔧 OPTIONAL"]
        REDIS["Redis (sessions/cache)"]
        LONGPOLL["Longpolling (WebSocket)"]
        CELERY["Celery (background jobs)"]
    end

    BROWSER --> NGINX
    MOBILE --> NGINX
    API_CLIENT --> NGINX
    XMLRPC --> NGINX
    CLI --> NGINX

    NGINX --> GUNICORN
    GUNICORN --> WERKZEUG
    WERKZEUG --> CONTROLLERS

    CONTROLLERS --> ORM
    CONTROLLERS --> QWEB
    ORM --> SECURITY

    CRM --> ORM
    ACC --> ORM
    INV --> ORM
    SALES --> ORM
    MFG --> ORM
    HR --> ORM

    ORM --> POSTGRES
    QWEB --> FILESTORE
    CONTROLLERS --> FILESTORE

    GUNICORN -.-> REDIS
    GUNICORN -.-> LONGPOLL
    ORM -.-> CELERY
```

---

## Layer-by-Layer Breakdown

### 1. Client Layer
| Component | Purpose |
|-----------|---------|
| **Web Browser** | Accesses the Odoo web client (HTML/JS rendered server-side) |
| **Mobile App** | Odoo mobile app or progressive web app |
| **REST API Clients** | External systems calling `/api/` endpoints |
| **XML-RPC Clients** | Legacy integration method (still supported) |
| **CLI / Scripts** | Python scripts using `odoo-bin` or RPC |

### 2. Reverse Proxy (Nginx)
- **SSL termination** — HTTPS certificates live here
- **Static file serving** — Odoo's JS/CSS assets, filestore attachments
- **Load balancing** — distributes across multiple Odoo workers
- **Proxy pass** — forwards dynamic requests to WSGI server

### 3. WSGI Server
| Option | When to use |
|--------|-------------|
| **Gunicorn** | External process manager. Fine-grained control. |
| **Odoo Built-in Workers** | Set `workers = 4` in `odoo.conf`. Odoo manages its own processes. |

> **DevOps note:** Built-in workers are simpler for beginners. Gunicorn gives more control for advanced deployments.

### 4. Werkzeug (WSGI Utility)
Same library Flask uses underneath. It handles:
- Parsing raw HTTP into Python `Request` objects
- URL routing (`/web/login` → Python function)
- Cookies, sessions, form data, file uploads
- Wrapping Python responses back into HTTP

### 5. Odoo Core
| Component | Function |
|-----------|----------|
| **Controllers** | Define HTTP routes (`@http.route('/shop')`) |
| **ORM** | Python classes that map to PostgreSQL tables. You write Python; Odoo writes SQL. |
| **QWeb** | XML-based templating engine for HTML rendering |
| **Security** | Access control lists (ACLs), record rules, groups |

### 6. Business Modules
Everything in Odoo is a **module**:
- CRM, Accounting, Inventory, Sales, Manufacturing, HR, etc.
- Modules declare **models** (ORM classes), **views** (XML UI), **controllers** (HTTP routes), **data** (XML/CSV records).
- Modules can depend on other modules (e.g., `account` depends on `base`).

### 7. Data Layer
| Store | Holds |
|-------|-------|
| **PostgreSQL** | All structured data: partners, invoices, products, moves, config |
| **Filestore** | Binary data: PDF reports, image attachments, exported files |

> **Critical for DevOps:** Odoo is **stateful**. You must persist both PostgreSQL *and* the filestore. Losing the filestore means losing all attachments even if the database is intact.

### 8. Optional Add-ons
| Service | Use case |
|---------|----------|
| **Redis** | Session storage, distributed caching |
| **Longpolling** | Real-time updates (chat, notifications) |
| **Celery** | Background job processing (heavy reports, imports) |

---

## Odoo vs Flask Architecture Comparison

```
Flask:  Nginx → Gunicorn → Werkzeug → Flask app  → SQLAlchemy → PostgreSQL
                                              ↓
                                        (optional S3)

Odoo:   Nginx → Gunicorn → Werkzeug → Odoo Core  → Odoo ORM   → PostgreSQL
                                              ↓
                                        Filestore (required)
```

| Aspect | Flask | Odoo |
|--------|-------|------|
| **HTTP layer** | Werkzeug | Werkzeug (same library!) |
| **Database** | Your choice | PostgreSQL only |
| **ORM** | SQLAlchemy (optional) | Built-in ORM (mandatory) |
| **Admin UI** | You build it | Massive built-in web client |
| **Modularity** | Extensions (plugins) | Native module system |
| **File storage** | Usually external (S3) | Built-in filestore |
| **State** | Stateless | Stateful (needs filestore) |
| **Container size** | ~150 MB | ~500+ MB |
| **Startup time** | Instant | Slow (loads all modules) |

---

## Key DevOps Takeaways

1. **Odoo is stateful** — Back up both PostgreSQL AND the filestore directory.
2. **PostgreSQL is mandatory** — No SQLite, no MySQL. Only PostgreSQL.
3. **Workers matter** — `workers = 0` = single-threaded dev mode. Production needs `workers >= 2`.
4. **Filestore path** — Set `data_dir` in `odoo.conf`. Mount it as a persistent volume.
5. **Longpolling on separate port** — Real-time features need port 8072 (or a separate worker).
6. **Module updates restart the service** — Installing/updating modules requires a restart.

---

## Typical Docker Compose Structure for Odoo

```yaml
services:
  postgres:
    image: postgres:16
    environment:
      POSTGRES_DB: odoo
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: odoo
    volumes:
      - odoo_pg_data:/var/lib/postgresql/data

  odoo:
    image: odoo:17.0
    depends_on:
      - postgres
    environment:
      HOST: postgres
      USER: odoo
      PASSWORD: odoo
    volumes:
      - odoo_filestore:/var/lib/odoo
      - ./custom_addons:/mnt/extra-addons
    ports:
      - "8069:8069"

volumes:
  odoo_pg_data:
  odoo_filestore:
```

---

*Generated for Docker/Flask → Odoo transition study.*


---

# [Q1] do odoo best deploy in containers or on usual systemctl services?

Both work, but **the answer depends on your scale and operational model**. Here's the honest breakdown:

## Quick verdict

Table

|Scenario|Best choice|
|:--|:--|
|**Single company, single server, stable workload**|`systemd` service (traditional)|
|**Development / testing**|Docker Compose|
|**Multi-tenant SaaS, frequent deployments, CI/CD**|Containers (Docker/Kubernetes)|
|**Cloud-native, auto-scaling, microservices mindset**|Containers|
|**Small business, 1 server, minimal DevOps staff**|`systemd`|

---

## Why many Odoo partners still prefer `systemd`

Odoo is **stateful and monolithic** — traits that don't fit containers naturally.

Table

|Factor|Why `systemd` wins|
|:--|:--|
|**Filestore**|Odoo stores attachments on disk. With `systemd`, it's just a directory (`/var/lib/odoo`). In containers, you need persistent volumes — doable but adds complexity.|
|**Long startup**|Odoo loads all modules into memory on start. A container restart is slow. With `systemd`, restart is faster and doesn't pull images.|
|**Custom addons**|Most Odoo deployments have custom Python modules. With `systemd`, you `git pull` into `/opt/odoo/custom-addons` and restart. With containers, you rebuild the image or mount volumes.|
|**Module updates**|Updating modules in Odoo often requires a restart. In `systemd`: `systemctl restart odoo`. In containers: you might need a new image build.|
|**Database migrations**|Odoo runs schema migrations on startup. In containers, this couples your app lifecycle to your database state — tricky in orchestrators.|
|**Operational familiarity**|Most Odoo system administrators are Python/Linux people, not Kubernetes engineers.|

**Typical systemd setup:**

bash

```bash
# /etc/systemd/system/odoo.service
[Service]
ExecStart=/opt/odoo/venv/bin/python /opt/odoo/odoo-bin -c /etc/odoo/odoo.conf
User=odoo
Restart=always
```

---

## When containers make sense for Odoo

Table

|Factor|Why containers win|
|:--|:--|
|**Multiple environments**|Dev, staging, and prod with identical images. No "works on my machine."|
|**CI/CD pipelines**|Build image → test → deploy. Hard to do cleanly with `systemd`.|
|**Multi-tenancy / SaaS**|Running 50 Odoo instances for 50 clients? Containers isolate them perfectly.|
|**Horizontal scaling**|Need 3 Odoo nodes behind a load balancer? Kubernetes or Docker Swarm handles this.|
|**Cloud deployments**|AWS ECS, Azure Container Apps, Google Cloud Run — these expect containers.|
|**Version isolation**|Test Odoo 16 and Odoo 17 on the same host without virtualenv conflicts.|

---

## The real-world compromise

Most modern Odoo operations use a **hybrid**:

plain

```plain
Development:    Docker Compose (easy setup, consistent)
Staging:        Docker Compose or single container
Production:     systemd service OR Docker Compose (single server)
SaaS Scale:     Kubernetes with StatefulSets
```

### Docker Compose for small production (very common)

yaml

```yaml
services:
  postgres:
    image: postgres:16
    volumes:
      - pg_data:/var/lib/postgresql/data

  odoo:
    image: odoo:17.0
    volumes:
      - odoo_filestore:/var/lib/odoo
      - ./custom_addons:/mnt/extra-addons:ro  # <-- key: mount addons, don't bake in
    ports:
      - "8069:8069"
```

**The trick:** Mount custom addons as a volume (`:ro`) instead of baking them into the image. This lets you update addons without rebuilding the container.

---

## If you choose containers, know these pain points

Table

|Pain point|Mitigation|
|:--|:--|
|**Filestore persistence**|Use a named volume or host bind mount. Never store attachments inside the container layer.|
|**Slow startup**|Set a generous healthcheck interval (`start_period: 60s`).|
|**Module updates**|Use `docker exec` to run `odoo-bin -u all`, then restart. Or use an init container.|
|**Database coupling**|Don't auto-run migrations on container start in production. Do it manually or in a job.|
|**Worker config**|Odoo's `workers` setting must match container CPU limits.|

---

## Bottom line

> **If you are a DevOps engineer supporting a single company's Odoo instance on one or two servers, `systemd` is simpler and more robust.**

> **If you are building a multi-tenant Odoo SaaS platform, or your company mandates containerization, use Docker/Kubernetes — but respect Odoo's stateful nature.**

The Odoo community is traditionally Linux-service-oriented. Containers are catching up, but many production Odoo servers in the world still run as plain `systemd` services with a virtualenv — and they run fine for years.


