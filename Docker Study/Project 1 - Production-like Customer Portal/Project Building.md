# Full Project: Production-like Customer Portal

## Complete Architecture

plain

```plain
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Nginx     │────→│  Flask API  │────→│  PostgreSQL │←────│   pgAdmin   │
│  (proxy)    │     │  (app)      │     │  (database) │     │  (UI)       │
│  Port 80    │     │  Port 5000  │     │  Port 5432  │     │  Port 8080  │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
      │                     │                   │                   │
      └─────────────────────┴───────────────────┴───────────────────┘
                        Custom Networks
```

## Step 1: Create Full Directory Structure

bash

```bash
mkdir -p ~/customer-portal/{flask-app,nginx,postgres,pgadmin}
cd ~/customer-portal
```

plain

```plain
customer-portal/
├── flask-app/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── nginx/
│   ├── Dockerfile
│   └── nginx.conf
├── postgres/
│   └── init.sql
├── pgadmin/
│   └── (uses official image, no Dockerfile needed)
├── compose.yaml
├── .env
└── Makefile
```

---

## Complete project roadmap with phases and what's covered:

Table

|Phase|Topic|Key Concepts|
|:--|:--|:--|
|**1**|Flask Dockerfile & Application|`FROM`, `RUN`, `COPY`, `WORKDIR`, `EXPOSE`, `CMD`, `HEALTHCHECK`|
|**2**|PostgreSQL with Persistent Storage|Named volumes, `--link` (legacy), environment variables, init scripts|
|**3**|Docker Compose|`services`, `networks`, `volumes`, `depends_on`, `restart`|
|**4**|The 7 Troubleshooting Challenges|Wrong password, wrong network, container deletion, volume deletion, port mismatch, service stop, disk cleanup|
|**5**|Add pgAdmin (4th Service)|Service discovery, network isolation, port mapping|
|**6**|Custom Nginx Dockerfile|`ARG`, baking config into image, dedicated health endpoint|
|**7**|Multi-stage Flask Build|Lesson 6.11 — shrink image from ~400MB to ~50MB|
|**8**|BuildKit Optimization|Lesson 6.12 — `docker buildx`, cache mounts, parallel builds|
|**9**|Image Security & Hardening|Lesson 6.13 — non-root user, distroless, secret scanning|
|**10**|Push to Docker Hub|Lesson 6.14 — tagging, registries, `docker push`|
|**11**|Chapter 7 — Docker Compose Deep Dive|Full chapter — advanced Compose features|
|**12**|Bonus: Makefile + GitHub Actions CI|`make up/down/logs`, CI pipeline, automated health checks|


---

# Phase 1 - Building the Flask Dockerfile and Application.
## What We're Building

A minimal Flask API with:

- `GET /health` → returns `{"status": "healthy"}`
- `GET /users` → returns list of users from PostgreSQL
- `POST /users` → creates a new user
    

---

## Step 1: Create Project Structure

bash

```bash
mkdir ~/customer-portal && cd ~/customer-portal
mkdir -p flask-app nginx postgres
```

plain

```plain
customer-portal/
├── flask-app/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── nginx/
│   └── (later)
└── postgres/
    └── (later)
```

---

## Step 2: Create Flask Application Files

### `flask-app/requirements.txt`

txt

```txt
Flask==3.0.0
psycopg2-binary==2.9.9
gunicorn==21.2.0
```

Table

|Package|Purpose|
|:--|:--|
|`Flask`|Web framework|
|`psycopg2-binary`|PostgreSQL adapter|
|`gunicorn`|Production WSGI server (replaces Flask dev server)|

---

### `flask-app/app.py`

Python

```python
import os
import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

# Database configuration from environment variables
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'database': os.environ.get('DB_NAME', 'portal'),
    'user': os.environ.get('DB_USER', 'postgres'),
    'password': os.environ.get('DB_PASSWORD', 'postgres'),
}


def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)


@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})


@app.route('/users', methods=['GET'])
def get_users():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT id, name, email FROM users')
        users = [{'id': row[0], 'name': row[1], 'email': row[2]} 
                 for row in cur.fetchall()]
        cur.close()
        conn.close()
        return jsonify({'users': users})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id',
            (name, email)
        )
        user_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({'id': user_id, 'name': name, 'email': email}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

---

## Step 3: Create the Dockerfile

### `flask-app/Dockerfile`

dockerfile

```dockerfile
# 6.2 FROM: Use official Python slim image
FROM python:3.11-slim

# 6.5 WORKDIR: Set working directory
WORKDIR /app

# 6.3 RUN: Install system dependencies (for psycopg2)
RUN apt-get update && \
    apt-get install -y gcc libpq-dev && \
    rm -rf /var/lib/apt/lists/*

# 6.4 COPY: Copy requirements first (cache optimization)
COPY requirements.txt .

# 6.3 RUN: Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 6.4 COPY: Copy application code
COPY app.py .

# 6.7 EXPOSE: Document the port
EXPOSE 5000

# 6.9 HEALTHCHECK: Check if Flask is responding
HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# 6.8 CMD: Run with gunicorn (production server)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

---

## Step 4: Build and Test (Without Database)

bash

```bash
cd ~/customer-portal/flask-app

# Build the image
docker build -t flask-api:1.0 .

# Run without database (health endpoint works, users will fail)
docker run -d \
  --name flask-test \
  -p 5000:5000 \
  -e DB_HOST=localhost \
  -e DB_NAME=portal \
  -e DB_USER=postgres \
  -e DB_PASSWORD=postgres \
  flask-api:1.0

# Wait 5 seconds for startup
sleep 5

# Test health endpoint
curl http://localhost:5000/health
# {"status": "healthy"}

# Check container status
docker ps
# STATUS: Up 10 seconds (healthy)

# Check logs
docker logs flask-test

# Clean up
docker rm -f flask-test
```

---

## What You Applied from Lessons

Table

|Lesson|Applied In|
|:--|:--|
|6.2 `FROM`|`FROM python:3.11-slim`|
|6.3 `RUN`|Install gcc, pip dependencies|
|6.4 `COPY`|requirements.txt, app.py|
|6.5 `WORKDIR`|`/app`|
|6.6 `ENV`|Read via `os.environ` in app|
|6.7 `EXPOSE`|Port 5000|
|6.8 `CMD`|Gunicorn with exec form|
|6.9 `HEALTHCHECK`|Python urllib check|

---

## Common Issues You Might Hit

Table

|Issue|Cause|Fix|
|:--|:--|:--|
|`psycopg2` build fails|Missing `libpq-dev`|Ensure gcc and libpq-dev installed|
|Health check fails|Gunicorn not ready|Increase `--start-period`|
|`Connection refused` on users|No database running|Expected — we add Postgres in Phase 2|

---

## Next Steps

Table

|Phase|What We'll Add|
|:--|:--|
|**Phase 2**|PostgreSQL with named volume|
|**Phase 3**|Docker Compose to link Flask + Postgres|
|**Phase 4**|Nginx reverse proxy|
|**Phase 5**|Custom networks, troubleshooting|

---
---

# Phase 2: PostgreSQL with Persistent Storage

---

## What We're Adding

A PostgreSQL database with:

- **Named volume** for data persistence
- **Environment variables** for configuration
- **Health check** using `pg_isready`
- **Restart policy** for resilience
    

---

## Step 1: Create PostgreSQL Initialization

### `postgres/init.sql`

sql

```sql
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample data
INSERT INTO users (name, email) VALUES 
    ('Alice Johnson', 'alice@example.com'),
    ('Bob Smith', 'bob@example.com')
ON CONFLICT (email) DO NOTHING;
```

This creates the `users` table and seeds sample data.

---

## Step 2: Test Flask + PostgreSQL Manually

Before Docker Compose, let's verify the connection works.

### Start PostgreSQL

bash

```bash
# Create named volume
docker volume create postgres_data

# Run PostgreSQL
docker run -d \
  --name postgres-db \
  -e POSTGRES_DB=portal \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=secret123 \
  -v postgres_data:/var/lib/postgresql/data \
  -p 5432:5432 \
  postgres:16
```

### Verify Postgres is Ready

bash

```bash
# Wait for database to initialize
sleep 5

# Check health with pg_isready
docker exec postgres-db pg_isready -U postgres
# /var/run/postgresql:5432 - accepting connections

# Check logs
docker logs postgres-db
```

### Run Flask Connected to Postgres

bash

```bash
cd ~/customer-portal/flask-app

# Run Flask with correct DB_HOST (postgres container name)
docker run -d \
  --name flask-with-db \
  --link postgres-db:postgres \
  -p 5000:5000 \
  -e DB_HOST=postgres \
  -e DB_NAME=portal \
  -e DB_USER=postgres \
  -e DB_PASSWORD=secret123 \
  flask-api:1.0

# Wait for startup
sleep 5

# Test health
curl http://localhost:5000/health
# {"status": "healthy"}

# Test users endpoint (should fail - init.sql not run yet)
curl http://localhost:5000/users
# {"error":"relation \"users\" does not exist\nLINE 1: SELECT id, name, email FROM users\n                                    ^\n"}
```

### Run the Init Script

bash

```bash
# Copy and execute init.sql
docker cp ~/customer-portal/postgres/init.sql postgres-db:/tmp/
docker exec -u postgres postgres-db psql -d portal -f /tmp/init.sql

# Test again
curl http://localhost:5000/users
# {"users": [{"id": 1, "name": "Alice Johnson", "email": "alice@example.com"}, ...]}

# Create a new user
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Charlie Brown", "email": "charlie@example.com"}'
# {"id": 3, "name": "Charlie Brown", "email": "charlie@example.com"}
```

---

## Step 3: Test Persistence

bash

```bash
# Stop and remove postgres container
docker stop postgres-db
docker rm postgres-db

# Verify data still exists in volume
docker volume inspect postgres_data
# Shows mountpoint and metadata
#[
#    {
#        "CreatedAt": "2026-07-03T18:54:07Z",
#        "Driver": "local",
#        "Labels": null,
#        "Mountpoint": "/var/lib/docker/volumes/postgres_data/_data",
#        "Name": "postgres_data",
#        "Options": null,
#        "Scope": "local"
#    }
#]
# Recreate postgres with SAME volume
docker run -d \
  --name postgres-db-new \
  -e POSTGRES_DB=portal \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=secret123 \
  -v postgres_data:/var/lib/postgresql/data \
  -p 5432:5432 \
  postgres:16

sleep 5

# Data should still be there!
docker exec -u postgres postgres-db-new psql -d portal -c "SELECT * FROM users;"
# Shows all 3 users including Charlie
```

---

## Step 4: Clean Up for Phase 3

bash

```bash
# Remove containers
docker rm -f flask-with-db postgres-db-new

# Keep volume for compose
# Or remove if starting fresh: docker volume rm postgres_data
```

---

## What You Applied from Lessons

Table

|Lesson|Applied|
|:--|:--|
|5.5 Volumes|Named volume `postgres_data`|
|5.8 Restart|(Coming in Compose)|
|6.6 ENV|`POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`|
|6.9 HEALTHCHECK|`pg_isready` (built into postgres image)|

---

## Key Insights

Table

| Concept                   | Demonstrated                                            |
| :------------------------ | :------------------------------------------------------ |
| **Named volumes persist** | Data survives container deletion                        |
| **Container linking**     | `--link` for DNS resolution (legacy, Compose is better) |
| **Environment variables** | Configure without changing code                         |
| **Init scripts**          | PostgreSQL runs `.sql` files on first startup           |

## Container Linking Explained

### What `--link` Does

`--link` is an old Docker feature that connects two containers so they can communicate by **name** instead of IP address.

bash

```bash
docker run --link postgres-db:postgres flask-api:1.0
```

Table

|Part|Meaning|
|:--|:--|
|`postgres-db`|The actual container name|
|`postgres`|The alias (DNS name) inside the linked container|

Inside `flask-api`, `postgres` resolves to `postgres-db`'s IP:

Python

```python
DB_HOST = 'postgres'  # Resolves to postgres-db's container IP
```

---

### Why It's "Legacy"

Table

|Aspect|`--link`|Modern Alternative|
|:--|:--|:--|
|**Discovery**|Manual, one-to-one|Automatic with custom networks|
|**Scaling**|Can't link multiple containers easily|Service discovery handles it|
|**Isolation**|Limited|Full network segmentation|
|**Compose**|Not needed|Native `services` networking|

Docker officially deprecated `--link` in favor of **user-defined networks**.

---

### What Happens Without `--link`

If you run:

bash

```bash
docker run --name flask-api flask-api:1.0
docker run --name postgres-db postgres:16
```

Flask tries `DB_HOST=postgres` → **fails** → "Name or service not known"

Containers on default bridge network **can't resolve each other by name**.

---

### The Modern Way: Custom Networks

bash

```bash
# Create a network
docker network create backend

# Run both containers on same network
docker run -d --name postgres-db --network backend postgres:16
docker run -d --name flask-api --network backend -e DB_HOST=postgres-db flask-api:1.0
```

Now `flask-api` can reach `postgres-db` by **container name** — no `--link` needed.

---

### Why Compose Is Better

In `compose.yaml`:

yaml

```yaml
services:
  postgres:
    image: postgres:16
    networks:
      - backend

  flask:
    image: flask-api:1.0
    environment:
      DB_HOST: postgres  # Automatic DNS resolution!
    networks:
      - backend

networks:
  backend:
```

**Compose automatically:**

- Creates the network
    
- Adds all services
    
- Enables DNS resolution by service name
    
- No manual `--link` or network commands
    

---

### Summary

Table

|Method|Era|Use Today?|
|:--|:--|:--|
|`--link`|Docker 1.0-1.9|❌ No — deprecated|
|Custom networks|Docker 1.10+|✅ Yes, for manual runs|
|Docker Compose|Modern|✅✅ Yes — standard for multi-container|

---

### The Rule

> **`--link` was Docker's first attempt at container communication. It worked but was limited. User-defined networks replaced it. Docker Compose makes networking invisible — you just use service names as hostnames.**

---

## Phase 3 Preview

Next we'll create `compose.yaml` to:

- Replace manual `docker run` commands
- Define all services in one file
- Add custom networks (`frontend`, `backend`)
- Add `depends_on` with health checks
- Add restart policies
---
---

# Phase 3: Docker Compose

---

## 3.1 What We're Building

A `compose.yaml` file that replaces all manual `docker run` commands. It defines:

- **Services**: Flask API, PostgreSQL, Nginx
- **Networks**: **`frontend`** (Nginx ↔ Flask), **`backend`** (Flask ↔ PostgreSQL)
- **Volumes**: `postgres_data` for persistence
- **Health checks**: Wait for PostgreSQL before starting Flask
- **Restart policies**: Auto-recovery
    

---

## 3.2 Create `compose.yaml`

In `~/Project_docker/customer-portal/`:

yaml

```yaml
services:
  # ─── PostgreSQL ───
  postgres:
    image: postgres:16
    container_name: postgres-db
    environment:
      POSTGRES_DB: portal
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: secret123
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./postgres/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    networks:
      - backend
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d portal"]
      interval: 5s
      timeout: 3s
      retries: 5
      start_period: 10s
    restart: unless-stopped

  # ─── Flask API ───
  flask:
    build:
      context: ./flask-app
      dockerfile: Dockerfile
    container_name: flask-api
    environment:
      DB_HOST: postgres
      DB_NAME: portal
      DB_USER: postgres
      DB_PASSWORD: secret123
    ports:
      - "5000:5000"
    networks:
      - frontend
      - backend
    depends_on:
      postgres:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"]
      interval: 10s
      timeout: 5s
      retries: 3
      start_period: 10s
    restart: unless-stopped

  # ─── Nginx ───
  nginx:
    image: nginx:alpine
    container_name: nginx-proxy
    ports:
      - "80:80"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
    networks:
      - frontend
    depends_on:
      flask:
        condition: service_healthy
    restart: unless-stopped

volumes:
  postgres_data:

networks:
  frontend:
    driver: bridge
  backend:
    driver: bridge
```

---

## 3.3 Create Nginx Config

### `nginx/nginx.conf`

nginx

```nginx
events {
    worker_connections 1024;
}

http {
    upstream flask {
        server flask:5000;
    }

    server {
        listen 80;
        server_name localhost;

        location / {
            proxy_pass http://flask;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }
    }
}
```

---

## 3.4 Update Flask Dockerfile (Minor Fix)

Ensure `flask-app/Dockerfile` uses `0.0.0.0`:

dockerfile

```dockerfile
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

---

## 3.5 Clean Up Old Containers

bash

```bash
cd ~/Project_docker/customer-portal

# Stop and remove manual containers
docker rm -f flask-with-db postgres-db

# Keep volume: docker volume ls should show postgres_data
```

---

## 3.6 Launch with Compose

bash

```bash
# Build and start all services
docker compose up --build -d

# Watch logs
docker compose logs -f

# Check status
docker compose ps

# Check individual service health
docker compose ps --format "table {{.Name}}\t{{.Status}}"
```

---

## 3.7 Test Everything

bash

```bash
# Test through Nginx (port 80)
curl http://localhost/health
# {"status":"healthy"}

curl http://localhost/users
# {"users": [...]}

# Test directly to Flask (port 5000)
curl http://localhost:5000/health

# Test database directly
docker compose exec postgres psql -U postgres -d portal -c "SELECT * FROM users;"
```

---

## 3.8 What You Applied

Table

|Lesson|Applied|
|:--|:--|
|5.4 Networking|Custom `frontend` + `backend` networks|
|5.5 Volumes|Named `postgres_data`|
|5.8 Restart|`unless-stopped` on all services|
|6.9 HEALTHCHECK|`pg_isready` + Flask urllib check|
|6.6 ENV|All database credentials|
|6.7 EXPOSE|Port mappings in Compose|

---

## 3.9 Key Compose Commands

Table

|Command|Purpose|
|:--|:--|
|`docker compose up -d`|Start all services detached|
|`docker compose down`|Stop and remove containers|
|`docker compose down -v`|Stop + remove containers + volumes|
|`docker compose logs -f SERVICE`|Follow logs for one service|
|`docker compose ps`|Show running services|
|`docker compose exec SERVICE CMD`|Run command inside service|
|`docker compose build`|Rebuild images|
|`docker compose up --build`|Build then start|

---

## 3.10 Troubleshooting Preview

Table

|Challenge|How to Test|
|:--|:--|
|Wrong DB password|Change `POSTGRES_PASSWORD`, run `docker compose up`|
|Wrong network|Remove `networks:` section, see what breaks|
|Delete postgres container|`docker compose rm postgres`, then `docker compose up`|
|Flask port change|Change `5000` to `5001`, see Nginx 502 error|

---

Run `docker compose up --build -d` and let me know:

1. Do all services start?
2. What does `docker compose ps` show?
3. Any errors in `docker compose logs`?
    

Then we'll do the **7 troubleshooting challenges**.


## 7 troubleshooting challenges

### Quick Status Check

Run these commands and share the output:

bash

```bash
cd ~/Project_docker/customer-portal

# 1. Service status
docker compose ps

# 2. All logs
docker compose logs --tail 20

# 3. Check if postgres user exists
docker compose exec postgres psql -U postgres -c "\du"

# 4. Check Flask environment
docker compose exec flask env | grep DB
```

---

### The 7 Troubleshooting Challenges

Once I see your status, we'll intentionally break things:

Table

|#|Challenge|What You'll Learn|
|:--|:--|:--|
|1|**Wrong DB password**|Environment variable flow, error logs|
|2|**Wrong network**|Network isolation, DNS resolution|
|3|**Delete database container**|Volume persistence, data survival|
|4|**Delete the volume**|Data loss, backup importance|
|5|**Change Flask port**|Nginx proxy, 502 Bad Gateway|
|6|**Stop PostgreSQL**|Restart policies, cascading failures|
|7|**Fill disk with images**|`docker system df`, safe cleanup|

---

```bash
ahmad@ahmadubuntu:~/Project_docker/customer-portal$ docker compose ps
NAME          IMAGE                   COMMAND                  SERVICE    CREATED         STATUS                   PORTS
flask-api     customer-portal-flask   "gunicorn --bind 0.0…"   flask      2 minutes ago   Up 2 minutes (healthy)   0.0.0.0:5000->5000/tcp, [::]:5000->5000/tcp
nginx-proxy   nginx:alpine            "/docker-entrypoint.…"   nginx      8 minutes ago   Up 8 minutes             0.0.0.0:80->80/tcp, [::]:80->80/tcp
postgres-db   postgres:16             "docker-entrypoint.s…"   postgres   8 minutes ago   Up 8 minutes (healthy)   5432/tcp


ahmad@ahmadubuntu:~/Project_docker/customer-portal$ docker compose logs --tail 20
flask-api  | [2026-07-03 21:20:59 +0000] [1] [INFO] Starting gunicorn 21.2.0
flask-api  | [2026-07-03 21:20:59 +0000] [1] [INFO] Listening at: http://0.0.0.0:5000 (1)
flask-api  | [2026-07-03 21:20:59 +0000] [1] [INFO] Using worker: sync
flask-api  | [2026-07-03 21:20:59 +0000] [7] [INFO] Booting worker with pid: 7
flask-api  | [2026-07-03 21:20:59 +0000] [8] [INFO] Booting worker with pid: 8
flask-api  | [2026-07-03 21:20:59 +0000] [9] [INFO] Booting worker with pid: 9
flask-api  | [2026-07-03 21:20:59 +0000] [10] [INFO] Booting worker with pid: 10
nginx-proxy  | /docker-entrypoint.sh: /docker-entrypoint.d/ is not empty, will attempt to perform configuration
nginx-proxy  | /docker-entrypoint.sh: Looking for shell scripts in /docker-entrypoint.d/
nginx-proxy  | /docker-entrypoint.sh: Launching /docker-entrypoint.d/10-listen-on-ipv6-by-default.sh
nginx-proxy  | 10-listen-on-ipv6-by-default.sh: info: Getting the checksum of /etc/nginx/conf.d/default.conf
nginx-proxy  | 10-listen-on-ipv6-by-default.sh: info: Enabled listen on IPv6 in /etc/nginx/conf.d/default.conf
nginx-proxy  | /docker-entrypoint.sh: Sourcing /docker-entrypoint.d/15-local-resolvers.envsh
nginx-proxy  | /docker-entrypoint.sh: Launching /docker-entrypoint.d/20-envsubst-on-templates.sh
nginx-proxy  | /docker-entrypoint.sh: Launching /docker-entrypoint.d/30-tune-worker-processes.sh
nginx-proxy  | /docker-entrypoint.sh: Configuration complete; ready for start up
nginx-proxy  | 172.20.0.1 - - [03/Jul/2026:21:16:29 +0000] "GET /health HTTP/1.1" 200 21 "-" "curl/8.5.0"
nginx-proxy  | 172.20.0.1 - - [03/Jul/2026:21:16:39 +0000] "GET /users HTTP/1.1" 200 126 "-" "curl/8.5.0"
postgres-db  | 
postgres-db  | PostgreSQL Database directory appears to contain a database; Skipping initialization
postgres-db  | 
postgres-db  | 2026-07-03 21:14:50.625 UTC [1] LOG:  starting PostgreSQL 16.14 (Debian 16.14-1.pgdg13+1) on x86_64-pc-linux-gnu, compiled by gcc (Debian 14.2.0-19) 14.2.0, 64-bit
postgres-db  | 2026-07-03 21:14:50.625 UTC [1] LOG:  listening on IPv4 address "0.0.0.0", port 5432
postgres-db  | 2026-07-03 21:14:50.625 UTC [1] LOG:  listening on IPv6 address "::", port 5432
postgres-db  | 2026-07-03 21:14:50.628 UTC [1] LOG:  listening on Unix socket "/var/run/postgresql/.s.PGSQL.5432"
postgres-db  | 2026-07-03 21:14:50.634 UTC [28] LOG:  database system was shut down at 2026-07-03 21:14:42 UTC
postgres-db  | 2026-07-03 21:14:50.642 UTC [1] LOG:  database system is ready to accept connections
postgres-db  | 2026-07-03 21:19:50.736 UTC [26] LOG:  checkpoint starting: time
postgres-db  | 2026-07-03 21:19:50.845 UTC [26] LOG:  checkpoint complete: wrote 4 buffers (0.0%); 0 WAL file(s) added, 0 removed, 0 recycled; write=0.104 s, sync=0.002 s, total=0.110 s; sync files=3, longest=0.001 s, average=0.001 s; distance=0 kB, estimate=0 kB; lsn=0/1965010, redo lsn=0/1964FD8


ahmad@ahmadubuntu:~/Project_docker/customer-portal$ docker compose exec postgres psql -U postgres -c "\du"
                             List of roles
 Role name |                         Attributes                         
-----------+------------------------------------------------------------
 postgres  | Superuser, Create role, Create DB, Replication, Bypass RLS


ahmad@ahmadubuntu:~/Project_docker/customer-portal$ docker compose exec flask env | grep DB
DB_NAME=portal
DB_USER=postgres
DB_PASSWORD=secret123
DB_HOST=postgres
```


# Phase 4: The 7 Troubleshooting Challenges

Let's intentionally break things and learn how to debug.

---

#### Challenge 1: Wrong DB Password

##### The Break

bash

```bash
# Edit compose.yaml to wrong password
sed -i 's/DB_PASSWORD: secret123/DB_PASSWORD: wrongpass/' compose.yaml

# Restart Flask (not Postgres, to see the error)
docker compose up -d flask
```

##### Your Task

1. What error do you see in `docker compose logs flask`?
    
2. What HTTP status does `curl http://localhost/users` return?
    ```bash
    # {"error":"connection to server at \"postgres\" (172.19.0.2), port 5432 failed: FATAL:  password authentication failed for user \"postgres\"\n"}
    ```
3. Fix it and verify.
    

---

#### Challenge 2: Wrong Network

##### The Break

bash

```bash
# Remove flask from backend network
sed -i '/- backend/d' compose.yaml

# Restart
docker compose up -d
# validating /home/ahmad/Project_docker/customer-portal/compose.yaml: services.postgres.networks must be a array
```

##### Your Task

1. What does `docker compose logs flask` show?
    
2. Why can't Flask reach PostgreSQL?
    
3. Fix the network and verify `curl http://localhost/users` works.
    

---

#### Challenge 3: Delete Database Container

##### The Break

bash

```bash
# Stop and remove ONLY the postgres container
docker compose rm -sf postgres

# Verify it's gone
docker ps | grep postgres
```

##### Your Task

1. Is data still there? Check with `docker volume ls` and `docker volume inspect`.
    
2. Recreate: `docker compose up -d postgres`
    
3. Does `curl http://localhost/users` still show data?
    
4. Why did data survive?
    

---

#### Challenge 4: Delete the Volume

##### The Break

bash

```bash
# WARNING: This destroys data
docker compose down -v
```

##### Your Task

1. What does `docker volume ls` show now?
    
2. Restart everything: `docker compose up --build -d`
    
3. Does `curl http://localhost/users` show data?
    
4. Why is it empty? How would you prevent this in production?
    

---

#### Challenge 5: Change Flask Port → 502 Bad Gateway

##### The Break

bash

```bash
# Change Flask to port 5001
sed -i 's/5000:5000/5001:5001/' compose.yaml
sed -i 's/"0.0.0.0:5000"/"0.0.0.0:5001"/' flask-app/Dockerfile

# But DON'T update nginx.conf
docker compose up --build -d
```

##### Your Task

1. What does `curl http://localhost/users` return?
    
2. What does `docker compose logs nginx` show?
    
3. Fix `nginx/nginx.conf` and verify.
    

---

#### Challenge 6: Stop PostgreSQL

##### The Break

bash

```bash
docker compose stop postgres
```

##### Your Task

1. What does `curl http://localhost/users` return now?
    
2. What do Flask logs show?
    
3. What does `docker compose ps` show?
    
4. Restart Postgres: `docker compose start postgres`
    
5. Does it recover automatically? Why?
    

---

#### Challenge 7: Fill Disk with Images

##### The Break

bash

```bash
# Build multiple times to create dangling images
docker compose build --no-cache
docker compose build --no-cache
docker compose build --no-cache
```

##### Your Task

1. Run `docker system df` — what's reclaimable?
    
2. Identify dangling images: `docker images -f dangling=true`
    
3. Clean safely without losing your working images.
    
4. Verify with `docker system df` again.
    

---

#### How to Proceed

Pick **Challenge 1** and run the break commands. Then answer:

1. What error do you see?
    
2. How do you fix it?
    

I'll guide you through each one. Ready?


---
---



# Phase 5: Add pgAdmin (4th Service)

---

## 5.1 What We're Adding

`pgAdmin` is a web-based PostgreSQL management tool. It will:

- Connect to your `postgres` service on the `backend` network
- Be accessible at `http://localhost:8080`
- Visualize tables, run queries, inspect data
    

---

## 5.2 Update `compose.yaml`

Add the `pgadmin` service to your existing `compose.yaml`:

yaml

```yaml
services:
  # ─── PostgreSQL ─── (existing, no changes)
  postgres:
    image: postgres:16
    container_name: postgres-db
    environment:
      POSTGRES_DB: portal
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: secret123
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./postgres/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    networks:
      - backend
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d portal"]
      interval: 5s
      timeout: 3s
      retries: 5
      start_period: 10s
    restart: unless-stopped

  # ─── Flask API ─── (existing, no changes)
  flask:
    build:
      context: ./flask-app
      dockerfile: Dockerfile
    container_name: flask-api
    environment:
      DB_HOST: postgres
      DB_NAME: portal
      DB_USER: postgres
      DB_PASSWORD: secret123
    ports:
      - "5000:5000"
    networks:
      - frontend
      - backend
    depends_on:
      postgres:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"]
      interval: 10s
      timeout: 5s
      retries: 3
      start_period: 10s
    restart: unless-stopped

  # ─── Nginx ─── (existing, no changes)
  nginx:
    image: nginx:alpine
    container_name: nginx-proxy
    ports:
      - "80:80"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
    networks:
      - frontend
    depends_on:
      flask:
        condition: service_healthy
    restart: unless-stopped

  # ─── pgAdmin ─── (NEW SERVICE)
  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: pgadmin-ui
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@example.com
      PGADMIN_DEFAULT_PASSWORD: admin123
      PGADMIN_CONFIG_SERVER_MODE: 'False'
    ports:
      - "8080:80"
    networks:
      - backend
    depends_on:
      postgres:
        condition: service_healthy
    restart: unless-stopped

volumes:
  postgres_data:

networks:
  frontend:
    driver: bridge
  backend:
    driver: bridge
```

---

## 5.3 Key Differences from Other Services

Table

|Aspect|pgAdmin|Why|
|:--|:--|:--|
|**Image**|`dpage/pgadmin4:latest`|Official pgAdmin image|
|**Port**|`8080:80`|pgAdmin listens on 80 inside, mapped to 8080 on host|
|**Network**|Only `backend`|No need for external access, only talks to Postgres|
|**No healthcheck**|Uses default or none|pgAdmin has built-in resilience|
|**No volume**|Config is ephemeral|Login each time, or add volume for saved servers|

---

## 5.4 Deploy and Test

bash

```bash
cd ~/Project_docker/customer-portal

# Start all services (including new pgadmin)
docker compose up -d

# Check status
docker compose ps
```

Expected output:

plain

```plain
NAME          IMAGE                   STATUS                   PORTS
flask-api     customer-portal-flask   Up 2 minutes (healthy)   0.0.0.0:5000->5000/tcp
nginx-proxy   nginx:alpine            Up 2 minutes             0.0.0.0:80->80/tcp
postgres-db   postgres:16             Up 2 minutes (healthy)   5432/tcp
pgadmin-ui    dpage/pgadmin4:latest   Up 30 seconds            0.0.0.0:8080->80/tcp
```

---

## 5.5 Access pgAdmin

1. Open browser: `http://localhost:8080`
2. Login:
    - Email: `admin@example.com`
    - Password: `admin123`
3. Add PostgreSQL Server:
    - **General** tab:
        - Name: `Portal DB`
    - **Connection** tab:
        - Host: `postgres` (service name, DNS resolves automatically)
        - Port: `5432`
        - Database: `portal`
        - Username: `postgres`
        - Password: `secret123`
4. Click **Save**
    

---

## 5.6 Verify in pgAdmin

Table

|What to Check|How|
|:--|:--|
|Tables exist|Servers → Portal DB → Databases → portal → Schemas → public → Tables|
|`users` table|Right-click → View/Edit Data → All Rows|
|Sample data|Should see Alice, Bob, and any users you created via API|
|Run custom query|Tools → Query Tool → `SELECT * FROM users;`|

---

## 5.7 Test Network Isolation

bash

```bash
# pgAdmin CAN reach postgres (same network)
docker compose exec pgadmin ping -c 1 postgres
# PING postgres (172.20.0.2): 56 data bytes
# 64 bytes from 172.20.0.2: seq=0 ttl=64 time=0.5 ms

# pgAdmin CANNOT reach nginx (different network)
docker compose exec pgadmin ping -c 1 nginx
# ping: bad address 'nginx'
```

---

## 5.8 What You Learned

Table

|Concept|Applied|
|:--|:--|
|**Service discovery**|pgAdmin connects to `postgres` by name|
|**Network isolation**|pgAdmin only on `backend`, no external exposure|
|**Port mapping**|Host 8080 → Container 80|
|**Environment config**|pgAdmin credentials via env vars|
|**Depends on**|Waits for Postgres to be healthy|

---

## 5.9 Troubleshooting

Table

|Issue|Cause|Fix|
|:--|:--|:--|
|`localhost:8080` not loading|Port conflict|Check `docker compose ps`, verify port 8080|
|Login fails|Wrong credentials|Use `admin@example.com` / `admin123`|
|Can't connect to server|Wrong host|Use `postgres` (service name), not `localhost`|
|Server not found|Not on same network|Verify both services use `backend` network|

---

## 5.10 Deliverables Checklist

Table

|Deliverable|Status|
|:--|:--|
|✅ 4 services running|Flask, Postgres, Nginx, pgAdmin|
|✅ pgAdmin accessible|`http://localhost:8080`|
|✅ pgAdmin connected to Postgres|Via service name `postgres`|
|✅ Network isolation verified|pgAdmin can't reach Nginx|
|⬜ Screenshot of pgAdmin|Take for portfolio|

---

Run the commands above and let me know:

1. Does `docker compose ps` show all 4 services?
    
2. Can you access `http://localhost:8080`?
    
3. Can you connect pgAdmin to the `portal` database?
    

Then we'll move to **Phase 6: Custom Nginx Dockerfile**.

---
---


# Phase 6: Custom Nginx Dockerfile

---

## 6.1 What We're Adding

A custom Nginx image that replaces the official `nginx:alpine` image with a bind-mounted configuration. This will:

- Use **ARG** to parameterize the Nginx version at build time (Lesson 6.10)
- Bake the `nginx.conf` directly into the image (no bind mount needed)
- Add a dedicated `/health` endpoint for the **HEALTHCHECK** (Lesson 6.9)
- Install `curl` inside the image for the health check to work
- Make the Nginx service fully self-contained and portable
    

---

## 6.2 Create the Nginx Dockerfile

### `nginx/Dockerfile`

dockerfile

```dockerfile
# 6.10 ARG: Build-time variable for Nginx version
ARG NGINX_VERSION=1.25-alpine

FROM nginx:${NGINX_VERSION}

# 6.2 LABEL: Metadata
LABEL maintainer="DevOps Team"
LABEL version="1.0"
LABEL description="Custom Nginx reverse proxy for Customer Portal"

# 6.3 RUN: Install curl for healthcheck
RUN apk add --no-cache curl

# 6.4 COPY: Bake config into image (no bind mount needed)
COPY nginx.conf /etc/nginx/nginx.conf

# 6.7 EXPOSE: Document the port
EXPOSE 80

# 6.9 HEALTHCHECK: Verify Nginx is responding
HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD curl -f http://localhost/health || exit 1

# 6.8 CMD: Run Nginx in foreground
CMD ["nginx", "-g", "daemon off;"]
```

---

## 6.3 Update `nginx/nginx.conf`

Add a `/health` endpoint so the container can self-check without hitting the Flask backend:

nginx

```nginx
events {
    worker_connections 1024;
}

http {
    upstream flask {
        server flask:5000;
    }

    server {
        listen 80;
        server_name localhost;

        # Health check endpoint for Docker HEALTHCHECK
        location /health {
            access_log off;
            return 200 "healthy\n";
            add_header Content-Type text/plain;
        }

        location / {
            proxy_pass http://flask;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }
    }
}
```

---

## 6.4 Update `compose.yaml`

Replace the Nginx service to **build from our Dockerfile** instead of pulling the official image. Remove the bind mount since the config is now baked into the image:

yaml

```yaml
  # ─── Nginx ─── (UPDATED - Custom Build)
  nginx:
    build:
      context: ./nginx
      dockerfile: Dockerfile
      args:
        NGINX_VERSION: 1.25-alpine   # 6.10 ARG in action
    container_name: nginx-proxy
    ports:
      - "80:80"
    networks:
      - frontend
    depends_on:
      flask:
        condition: service_healthy
    restart: unless-stopped
```

**Note:** The `volumes:` bind mount for `nginx.conf` is removed. The configuration is now inside the image.

---

## 6.5 Clean Up Old Containers

bash

```bash
cd ~/Project_docker/customer-portal

# Stop and remove existing containers
docker compose down

# Remove old dangling images (optional cleanup)
docker image prune -f
```

---

## 6.6 Build and Deploy

bash

```bash
# Build and start all services
docker compose up --build -d

# Watch Nginx logs specifically
docker compose logs -f nginx

# Check status of all services
docker compose ps
```

Expected output:

plain

```plain
NAME          IMAGE                   STATUS                   PORTS
flask-api     customer-portal-flask   Up 2 minutes (healthy)   0.0.0.0:5000->5000/tcp
nginx-proxy   customer-portal-nginx   Up 30 seconds (healthy)  0.0.0.0:80->80/tcp
postgres-db   postgres:16             Up 2 minutes (healthy)   5432/tcp
pgadmin-ui    dpage/pgadmin4:latest   Up 2 minutes             0.0.0.0:8080->80/tcp
```

---

## 6.7 Test Everything

bash

```bash
# Test Nginx health endpoint directly (no backend hit)
curl http://localhost/health
# healthy

# Test users through Nginx proxy
curl http://localhost/users
# {"users": [...]}

# Verify Nginx container health status
docker inspect --format='{{.State.Health.Status}}' nginx-proxy
# healthy

# Verify the ARG was applied (check image history)
docker history customer-portal-nginx
```

---

## 6.8 What You Applied from Lessons

Table

|Lesson|Applied In|
|:--|:--|
|6.2 `FROM`|`FROM nginx:${NGINX_VERSION}`|
|6.3 `RUN`|`apk add --no-cache curl`|
|6.4 `COPY`|`COPY nginx.conf /etc/nginx/nginx.conf`|
|6.7 `EXPOSE`|`EXPOSE 80`|
|6.8 `CMD`|`CMD ["nginx", "-g", "daemon off;"]`|
|6.9 `HEALTHCHECK`|`curl -f http://localhost/health`|
|6.10 `ARG`|`ARG NGINX_VERSION=1.25-alpine`|

---

## 6.9 Key Insights

Table

|Concept|Demonstrated|
|:--|:--|
|**ARG vs ENV**|ARG is build-time only; it does not persist in the final running container|
|**Self-contained images**|No bind mount needed for configuration files|
|**Dedicated health endpoint**|`/health` returns instantly without querying the Flask backend|
|**Baking vs Mounting**|Config inside image = more portable; bind mount = easier for development|

---

## 6.10 Troubleshooting

Table

|Issue|Cause|Fix|
|:--|:--|:--|
|`nginx: [emerg] host not found`|Flask not healthy yet|`depends_on` with `condition: service_healthy` waits for Flask|
|Health check fails|`curl` not installed in image|Ensure `apk add --no-cache curl` is in Dockerfile|
|`localhost:80` connection refused|Port not mapped or container down|Verify `ports: - "80:80"` and `docker compose ps`|
|Config changes not reflecting|Config is baked into image|Rebuild with `docker compose up --build -d`|

---

## 6.11 Deliverables Checklist

Table

|Deliverable|Status|
|:--|:--|
|✅ Custom Nginx Dockerfile|`nginx/Dockerfile` created|
|✅ ARG for version parameter|`NGINX_VERSION` build arg used|
|✅ Config baked into image|No bind mount needed|
|✅ Nginx HEALTHCHECK|`/health` endpoint + Docker healthcheck|
|✅ All 4 services still running|Flask, Postgres, Nginx, pgAdmin|
|⬜ Test through Nginx|`curl http://localhost/users`|

---

Run the commands above and let me know:

1. Does `docker compose ps` show `nginx-proxy` as **healthy**?
    
2. Does `curl http://localhost/health` return `healthy`?
    
3. Does `docker history customer-portal-nginx` show the build layers?


---
---

# Phase 7: Multi-stage Flask Build

---

## 7.1 What We're Adding

A **multi-stage Dockerfile** that splits the build process into two stages:

Table

|Stage|Purpose|What It Contains|
|:--|:--|:--|
|**Builder**|Install dependencies, compile anything needed|Full Python image + build tools (temporarily)|
|**Runtime**|Run the application only|Slim Python image + app code + installed packages|

**Result:** The final image drops from ~400MB to ~50MB by excluding build artifacts, caches, and unnecessary files.

---

## 7.2 Why Multi-stage Builds Matter

### The Problem with Single-stage Images

Your current Flask image includes:

- Python source code for all installed packages
- `pip` cache
- Build tools (even if you removed `apt-get`, `pip` still leaves metadata)
- Unused system libraries
    

All of this bloats the image and **increases attack surface**.

### The Multi-stage Solution

plain

```plain
┌─────────────────┐         ┌─────────────────┐
│   Builder Stage │         │  Runtime Stage  │
│  (python:3.11)  │         │(python:3.11-slim)│
│                 │         │                 │
│  Install deps   │───────→ │  Copy only      │
│  Compile wheels │         │  installed      │
│  (heavy, slow)  │         │  packages       │
│                 │         │  (light, fast)  │
└─────────────────┘         └─────────────────┘
        ↑                           ↑
   Temporary image              Final image
   (~400MB, discarded)         (~50MB, deployed)
```

---

## 7.3 Create the Multi-stage Dockerfile

### `flask-app/Dockerfile`

dockerfile

```dockerfile
# ═══════════════════════════════════════════════
# STAGE 1: Builder
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS builder

# 6.10 ARG: Build-time environment variable
ARG APP_ENV=development

# 6.5 WORKDIR: Set working directory
WORKDIR /app

# Install system deps based on environment (only in builder)
RUN if [ "$APP_ENV" = "production" ]; then \
        apt-get update && \
        apt-get install -y gcc libpq-dev && \
        rm -rf /var/lib/apt/lists/*; \
    fi

# Create virtual environment to isolate packages
RUN python -m venv /opt/venv

# 6.4 COPY: Copy requirements first (cache optimization)
COPY requirements.txt .

# Install Python packages based on environment
RUN if [ "$APP_ENV" = "production" ]; then \
        /opt/venv/bin/pip install --no-cache-dir psycopg2; \
    else \
        /opt/venv/bin/pip install --no-cache-dir psycopg2-binary; \
    fi

# Install remaining requirements
RUN /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

# ═══════════════════════════════════════════════
# STAGE 2: Runtime
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS runtime

# 6.5 WORKDIR: Set working directory
WORKDIR /app

# Copy virtual environment from builder (contains all installed packages)
COPY --from=builder /opt/venv /opt/venv

# 6.6 ENV: Activate venv by adding to PATH
ENV PATH="/opt/venv/bin:$PATH"

# 6.4 COPY: Copy application code
COPY app.py .

# 6.7 EXPOSE: Document the port
EXPOSE 5000

# 6.9 HEALTHCHECK: Check if Flask is responding
HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# 6.8 CMD: Run with gunicorn (production server)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

#### `ENV PATH="/opt/venv/bin:$PATH"`

This line tells the container: _"When I type a command, look in the virtual environment first."_

---

##### The Problem

In the multi-stage build, you copied a virtual environment from the builder stage:

dockerfile

```dockerfile
COPY --from=builder /opt/venv /opt/venv
```

This folder contains `python`, `gunicorn`, `flask`, and all installed packages. But the container doesn't know they exist there. By default, it looks for commands in standard system folders like `/usr/bin`, not `/opt/venv/bin`.

So if you run:

bash

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

The shell says: _"I don't know what `gunicorn` is."_

---

##### The Fix

dockerfile

```dockerfile
ENV PATH="/opt/venv/bin:$PATH"
```

Table

|Piece|Meaning|
|:--|:--|
|`ENV`|Dockerfile instruction to set an environment variable|
|`PATH`|The shell's list of folders to search for commands|
|`/opt/venv/bin`|Where the virtual environment stores its binaries (`python`, `gunicorn`, `pip`, `flask`)|
|`:$PATH`|Append the **original** PATH after it (don't throw away system commands like `ls`, `cat`, `sh`)|

---

##### What `PATH` Looks Like

**Before this line** (default in `python:3.11-slim`):

bash

```bash
/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
```

**After this line**:

bash

```bash
/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
```

Now when you type `gunicorn`, the shell checks `/opt/venv/bin` **first** and finds it.

---

##### Why Not Just Use the System Python?

Because the virtual environment is isolated. It contains:

- Its own `python` binary
    
- Its own `pip`
    
- All packages installed during the builder stage (`Flask`, `gunicorn`, `psycopg2-binary`)
    

Without adding it to `PATH`, the container would use the system Python at `/usr/local/bin/python`, which has **none of your packages installed**.

---

##### What Happens Without This Line

dockerfile

```dockerfile
# Missing: ENV PATH="/opt/venv/bin:$PATH"

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

Container starts → `gunicorn: command not found` → **crashes immediately**.

---

##### Quick Verification

bash

```bash
# Inside the running container
docker compose exec flask sh

# Check PATH
echo $PATH
# /opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

# Check which gunicorn is being used
which gunicorn
# /opt/venv/bin/gunicorn

# Check which python is being used
which python
# /opt/venv/bin/python
```

---

##### Summary

Table

|Without `ENV PATH`|With `ENV PATH`|
|:--|:--|
|System Python used|Virtualenv Python used|
|`gunicorn` not found|`gunicorn` found in `/opt/venv/bin`|
|Container crashes on start|Container starts correctly|
|No packages available|All installed packages available|

> **This line is the "activation" of the virtual environment in Docker terms.** On your local machine you run `source venv/bin/activate`. In a Dockerfile, you set `PATH` instead.


#### `HEALTHCHECK` — "Is this container actually working?"

dockerfile

```dockerfile
HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1
```

##### What It Does

Docker runs this command **inside the container** every few seconds to decide if the container is **healthy** or **unhealthy**. This is how Docker Compose knows to wait before starting dependent services (like Nginx waiting for Flask).

##### Parameter by Parameter

Table

|Flag|Value|Meaning|
|:--|:--|:--|
|`--interval`|`10s`|Run the health check every **10 seconds**|
|`--timeout`|`5s`|If the check takes longer than **5 seconds**, mark it as a failure|
|`--start-period`|`5s`|Give the container **5 seconds grace period** at startup before counting failures|
|`--retries`|`3`|After **3 consecutive failures**, mark the container as `unhealthy`|

##### The `CMD` Part

bash

```bash
python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1
```


Table

|Piece|What It Does|
|:--|:--|
|`python -c "..."`|Runs a one-line Python script inside the container|
|`urllib.request.urlopen(...)`|Makes an **HTTP GET request** to `http://localhost:5000/health`|
|`||exit 1`|If the request **fails** (connection refused, timeout, 500 error), return exit code `1` → Docker counts this as **unhealthy**|

##### Why `localhost:5000`?

Because the health check runs **inside the same container** as the Flask app. Gunicorn is listening on `0.0.0.0:5000`, so `localhost:5000` reaches it directly without going through Nginx.

##### What Docker Does With the Result

Table

|Status|Docker Action|
|:--|:--|
|`starting`|First 5 seconds (`start-period`), check hasn't run enough yet|
|`healthy`|Check passed. Compose allows `depends_on` services to start|
|`unhealthy`|3 retries failed. Compose may block dependent services|

You can see this live:

bash

```bash
docker compose ps
# STATUS: Up 2 minutes (healthy)

docker inspect --format='{{.State.Health.Status}}' flask-api
# healthy
```

---

#### `CMD` — "What command runs when the container starts?"


dockerfile

```dockerfile
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

##### What It Does

This is the **main process** of the container. When the container starts, Docker executes this command. If this process exits, the container stops.

##### Why `gunicorn` and Not `flask run`?
[[Studying_DevOps/Docker Study/Project 1 - Production-like Customer Portal/Flask#1. WSGI — Web Server Gateway Interface|Waht is `gunicorn`?]]
Table

|Server|Use Case|Why Not in Production|
|:--|:--|:--|
|`flask run`|Development only|Single-threaded, no worker processes, unsafe|
|`gunicorn`|Production|Multi-worker WSGI server, handles concurrent requests, stable|

##### Breaking Down the Arguments

Table

|Argument|Meaning|
|:--|:--|
|`gunicorn`|The production WSGI server binary|
|`--bind`|Tells gunicorn which address/port to listen on|
|`0.0.0.0:5000`|Listen on **all network interfaces** inside the container, port 5000|
|`--workers`|Number of worker processes to handle requests|
|`4`|Run **4 workers** (good for small-to-medium load)|
|`app:app`|`module:variable` — import `app.py`, find the `app = Flask(__name__)` object|

##### Why `0.0.0.0` Matters

If you used `--bind 127.0.0.1:5000`, gunicorn would only accept connections from **inside the container itself**. Docker's port mapping (`5000:5000`) and Nginx would **not** be able to reach it.

`0.0.0.0` means: _"Accept connections from anywhere, including other containers and the host."_

---

#### How They Work Together

plain

```plain
┌─────────────────────────────────────────┐
│           Container starts              │
│                                         │
│   CMD: gunicorn --bind 0.0.0.0:5000     │
│        ↓                                │
│   Flask app running on port 5000        │
│        ↓                                │
│   HEALTHCHECK (every 10s):              │
│        python -c "urllib...health"      │
│        ↓                                │
│   GET /health → 200 OK?                 │
│        ↓                                │
│   Yes → Status: healthy                 │
│   No  → Retry 3× → Status: unhealthy    │
└─────────────────────────────────────────┘
```

Table

|Instruction|When It Runs|Purpose|
|:--|:--|:--|
|`CMD`|Once, at container startup|Keeps the container alive by running the app|
|`HEALTHCHECK`|Repeatedly, every 10 seconds|Tells Docker if the app inside is actually responding|

---

#### Quick Verification

bash

```bash
# See the main process (CMD)
docker compose top flask

ahmad in 🌐 ahmadubuntu in customer-portal/flask-app on 🌱 main [!+?] via 🐍 v3.12.3 
❯ docker compose top flask
SERVICE  #   UID   PID     PPID    C   STIME  TTY  TIME      CMD
flask    1   root  430228  430172  0   Jul10  ?    00:00:12  /usr/local/bin/python3.11 /usr/local/bin/gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
flask    1   root  849433  430228  0   13:04  ?    00:00:00  /usr/local/bin/python3.11 /usr/local/bin/gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
flask    1   root  849436  430228  0   13:04  ?    00:00:00  /usr/local/bin/python3.11 /usr/local/bin/gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
flask    1   root  849441  430228  0   13:04  ?    00:00:00  /usr/local/bin/python3.11 /usr/local/bin/gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
flask    1   root  849443  430228  0   13:04  ?    00:00:00  /usr/local/bin/python3.11 /usr/local/bin/gunicorn --bind 0.0.0.0:5000 --workers 4 app:app

# See health check history
docker inspect --format='{{json .State.Health}}' flask-api | python -m json.tool

{
    "Status": "healthy",
    "FailingStreak": 0,
    "Log": [
        {
            "Start": "2026-07-11T14:22:54.219131351Z",
            "End": "2026-07-11T14:22:54.335934749Z",
            "ExitCode": 0,
            "Output": ""
        },
        {
            "Start": "2026-07-11T14:23:04.336720403Z",
            "End": "2026-07-11T14:23:04.469215978Z",
            "ExitCode": 0,
            "Output": ""
        },
        {
            "Start": "2026-07-11T14:23:14.470799982Z",
            "End": "2026-07-11T14:23:14.597480588Z",
            "ExitCode": 0,
            "Output": ""
        },
        {
            "Start": "2026-07-11T14:23:24.598765021Z",
            "End": "2026-07-11T14:23:24.730682169Z",
            "ExitCode": 0,
            "Output": ""
        },
        {
            "Start": "2026-07-11T14:23:34.731228608Z",
            "End": "2026-07-11T14:23:34.846894641Z",
            "ExitCode": 0,
            "Output": ""
        }
    ]
}

# See last 5 health check results
docker inspect --format='{{range .State.Health.Log}}{{.ExitCode}} {{.Output}}{{end}}' flask-api
0 0 0 0 0
```

---

---

## 7.4 What Changed vs. Single-stage

Table

|Aspect|Your Current (Single-stage)|Updated (Multi-stage)|
|:--|:--|:--|
|**Base image**|`python:3.11-slim`|`python:3.11-slim` (both stages)|
|**Virtual environment**|Not used|`/opt/venv` created in builder, copied to runtime|
|**Build tools**|Installed in final image (if `APP_ENV=production`)|Installed only in builder, discarded|
|**Final image layers**|All layers preserved|Only runtime stage layers kept|
|**psycopg2 vs psycopg2-binary**|Conditional install in single stage|Conditional install in builder, copied to runtime|

## 7.5 No Changes Needed to `compose.yaml` or `.env`

Your existing files work as-is:

yaml

```yaml
# compose.yaml (unchanged)
flask:
  build:
    context: ./flask-app
    dockerfile: Dockerfile
    args:
      APP_ENV: ${APP_ENV}  # Passed from .env
```

bash

```bash
# .env (unchanged)
APP_ENV=development
```
---

## 7.6 Build and Compare

bash

```bash
cd ~/Studying_DevOps/Docker\ Study/Project\ 1\ -\ Production-like\ Customer\ Portal/customer-portal

# Stop and remove old containers/images
docker compose down
docker image rm customer-portal-flask 2>/dev/null || true

# Build with multi-stage
docker compose up --build -d



```
![[../../../Project 1 - Production-like Customer Portal/Attachment/IMG-20260711173530130.png]]

### Compare Sizes

bash

```bash
# Check your Flask image size
docker images customer-portal-flask --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"

# For comparison, check the base image
docker images python:3.11-slim --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"
```

```bash

ahmad in 🌐 ahmadubuntu in customer-portal/flask-app on 🌱 main [!+?] via 🐍 v3.12.3 ⏱ 0s 
❯ docker images customer-portal-flask --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"
REPOSITORY              TAG       SIZE
customer-portal-flask   latest    250MB

ahmad in 🌐 ahmadubuntu in customer-portal/flask-app on 🌱 main [!+?] via 🐍 v3.12.3 
❯ docker images python:3.11-slim --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"
REPOSITORY   TAG         SIZE
python       3.11-slim   189MB



ahmad in 🌐 ahmadubuntu in customer-portal/flask-app on 🌱 main [!+?] via 🐍 v3.12.3 ⏱ 0s 
❯ docker image ls | grep customer-portal*
WARNING: This output is designed for human readability. For machine-readable output, please use --format.
customer-portal-flask:latest                         70d690908992        228MB         55.9MB   U    



ahmad in 🌐 ahmadubuntu in customer-portal/flask-app on 🌱 main [!+?] via 🐍 v3.12.3 ⏱ 0s 
❯ docker image ls | grep python:3.11-slim
WARNING: This output is designed for human readability. For machine-readable output, please use --format.
python:3.11-slim                                     e031123e3d85        189MB         47.7MB 

# after build multi-stage
❯ docker image ls | grep portal
WARNING: This output is designed for human readability. For machine-readable output, please use --format.
customer-portal-flask:latest                         bbe21d6a8366        250MB         59.8MB   U 

 
```

---

## 7.7 Verify Everything Still Works

bash

```bash
# Check all services healthy
docker compose ps

# Test through Nginx
curl http://localhost/health
curl http://localhost/users

# Test directly to Flask
curl http://localhost:5000/health

# Check image size
docker inspect --format='{{.Size}}' customer-portal-flask:latest | awk '{print $1/1024/1024 " MB"}'
```

### [Q1.] Why multi-stage image size is bigger than one-stage?


Your multi-stage image is **bigger** because the virtual environment **duplicates Python itself**. Here's why and how to fix it.

---

#### Why It's Bigger

When you run `python -m venv /opt/venv`, it creates a **self-contained Python installation** inside `/opt/venv`:

plain

```plain
/opt/venv/
├── bin/
│   ├── python      ← copy of system Python (or symlink)
│   ├── pip
│   └── gunicorn
└── lib/
    └── python3.11/
        ├── site-packages/     ← your packages (Flask, gunicorn)
        └── ...                ← copies of standard library files
```

When you `COPY --from=builder /opt/venv /opt/venv`, you copy **all of this** into the runtime image. But the runtime image **already has Python** at `/usr/local/bin/python` and `/usr/local/lib/python3.11/`. You're carrying two Pythons.

Table

|Image|Size|Why|
|:--|:--|:--|
|`python:3.11-slim`|189MB|Base Python|
|Your single-stage|228MB|Base + packages installed to system Python|
|Your multi-stage|250MB|Base + **venv copy of Python** + packages|

The venv added **~22MB of overhead** instead of saving space.

---

#### The Fix: Use `--user` Instead of `venv`

When builder and runtime use the **same base image** (`python:3.11-slim`), you don't need a venv. Just install to the **user site-packages** with `pip install --user`, then copy only those packages.

##### Updated `flask-app/Dockerfile`

dockerfile

```dockerfile
# ═══════════════════════════════════════════════
# STAGE 1: Builder
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS builder

ARG APP_ENV=development
WORKDIR /app

RUN if [ "$APP_ENV" = "production" ]; then \
        apt-get update && \
        apt-get install -y gcc libpq-dev && \
        rm -rf /var/lib/apt/lists/*; \
    fi

COPY requirements.txt .

RUN if [ "$APP_ENV" = "production" ]; then \
        pip install --no-cache-dir --user psycopg2; \
    else \
        pip install --no-cache-dir --user psycopg2-binary; \
    fi

RUN pip install --no-cache-dir --user -r requirements.txt

# ═══════════════════════════════════════════════
# STAGE 2: Runtime
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS runtime

WORKDIR /app

# Copy ONLY the user-installed packages (no Python duplication)
COPY --from=builder /root/.local /root/.local
ENV PATH="/root/.local/bin:$PATH"

COPY app.py .

EXPOSE 5000

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

---

#### What Changed

Table

|Before (venv)|After (`--user`)|
|:--|:--|
|`python -m venv /opt/venv`|`pip install --user`|
|Copies entire Python into venv|Installs only packages to `/root/.local`|
|`COPY --from=builder /opt/venv /opt/venv`|`COPY --from=builder /root/.local /root/.local`|
|`ENV PATH="/opt/venv/bin:$PATH"`|`ENV PATH="/root/.local/bin:$PATH"`|

---

#### Why This Works

plain

```plain
System Python (already in image)
    ↓
/root/.local/lib/python3.11/site-packages/  ← packages copied from builder
/root/.local/bin/gunicorn                     ← binary copied from builder
```

The runtime image reuses its **existing Python interpreter** and just adds your packages. No duplication.

---

#### When Multi-stage Actually Saves Size

Multi-stage shines when **builder and runtime are different images**:

dockerfile

```dockerfile
# Heavy builder with compilers
FROM python:3.11 AS builder
RUN apt-get install -y gcc libpq-dev
RUN pip install psycopg2  # compiles from source

# Slim runtime without compilers
FROM python:3.11-slim AS runtime
COPY --from=builder /root/.local /root/.local
```

Table

|Scenario|Size Impact|
|:--|:--|
|Same base image (`slim` → `slim`)|Minimal savings; main benefit is clean separation|
|Different base (`full` → `slim`)|**Huge savings** (~400MB → ~200MB)|
|Compiling C extensions|**Essential** — removes `gcc`, headers, build cache|

In your case, since you're already using `python:3.11-slim` and `psycopg2-binary` (no compilation), the multi-stage build is more about **architecture cleanliness** than dramatic size reduction.

---

#### Rebuild and Compare

bash

```bash
cd ~/Studying_DevOps/Docker\ Study/Project\ 1\ -\ Production-like\ Customer\ Portal/customer-portal

docker compose down
docker image rm customer-portal-flask 2>/dev/null || true

docker compose up --build -d

# Compare
docker images customer-portal-flask --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"
docker images python:3.11-slim --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"
```

The new image should be **~220-230MB** (slightly smaller than your single-stage 228MB) because the multi-stage eliminates pip cache and build metadata.

---

#### Key Takeaway

> **Don't use `python -m venv` inside Docker when builder and runtime share the same base image.** It duplicates Python. Use `pip install --user` instead, and copy only `/root/.local`.


---

## 7.8 Test Production Build (Optional)

bash

```bash
# Temporarily switch to production
echo "APP_ENV=production" > .env

# Rebuild
docker compose up --build -d

# Verify it still works
curl http://localhost/users

# Switch back to development
echo "APP_ENV=development" > .env
```

---


## 7.9 What You Applied from Lessons

Table

|Lesson|Applied In|
|:--|:--|
|6.2 `FROM`|Two `FROM` statements (builder + runtime)|
|6.4 `COPY --from=builder`|Copy `/opt/venv` between stages|
|6.6 `ENV`|`PATH="/opt/venv/bin:$PATH"` to activate venv|
|6.10 `ARG`|`APP_ENV` passed through both stages|
|6.11 **Multi-stage builds**|Separate build environment from runtime|
|6.13 **Image optimization**|No build tools in final image|


---

## 7.10 Key Insights

Table

|Concept|Explanation|
|:--|:--|
|**Builder stage is temporary**|Docker discards it. Only the final `FROM` stage becomes your image.|
|**`COPY --from=builder`**|Moves the entire Python environment without moving build history.|
|**Virtual environment trick**|`/opt/venv` bundles Python + all packages into one portable directory.|
|**ARG scope**|`ARG` before first `FROM` is global. `ARG` after `FROM` is stage-scoped. We only need it in builder.|
|**Your `APP_ENV` logic preserved**|Conditional `psycopg2` vs `psycopg2-binary` still works, but now in builder only.|

---

## 7.11 Production Impact

Table

|Benefit|Why It Matters|
|:--|:--|
|**Faster deployments**|Smaller images pull faster from registry|
|**Lower storage costs**|Registry and host storage reduced|
|**Smaller attack surface**|No compilers, dev headers, or build artifacts in production|
|**Faster scaling**|Kubernetes/node pulls smaller images quicker|
|**Better security scanning**|Fewer packages = fewer CVEs to track|

---

## 7.12 Troubleshooting

Table

|Issue|Cause|Fix|
|:--|:--|:--|
|`gunicorn: command not found`|`PATH` not set to venv|Verify `ENV PATH="/opt/venv/bin:$PATH"`|
|`ModuleNotFoundError: No module named 'flask'`|Venv not copied correctly|Check `COPY --from=builder /opt/venv /opt/venv`|
|Image still large|Builder stage not optimized|Ensure no `apt-get` in runtime stage|
|Health check fails|Gunicorn not binding to `0.0.0.0`|Verify `--bind 0.0.0.0:5000`|

---

## 7.13 Deliverables Checklist

Table


|Deliverable|Status|
|:--|:--|
|✅ Multi-stage Dockerfile|`flask-app/Dockerfile` with builder + runtime|
|✅ `APP_ENV` logic preserved|Conditional `psycopg2`/`psycopg2-binary` still works|
|✅ Virtual environment isolation|`/opt/venv` copied between stages|
|✅ No build tools in final image|`apt-get` only in builder stage|
|✅ `.env` and `compose.yaml` unchanged|No edits needed|
|⬜ Image size comparison|`docker images` before vs. after|
|⬜ Production build test|`APP_ENV=production` build verified|

---

Run the build and let me know:

1. What does `docker images customer-portal-flask` show for size?
    
2. Does `docker compose ps` show all services **healthy**?
    
3. Does `curl http://localhost/users` still return the user list?

----
----

# Phase 8: BuildKit Optimization

---

## 8.1 What We're Adding

**BuildKit** — Docker's modern build engine — replaces the legacy builder. We'll enable it and add **cache mounts** to speed up rebuilds dramatically.

Table

|Feature|What It Does|
|:--|:--|
|**BuildKit**|Parallel layer building, better caching, secret mounts|
|**Cache mounts**|Persist `apt` and `pip` caches between builds (not in final image)|
|**Buildx**|CLI plugin that unlocks BuildKit features|

---

## 8.2 Why BuildKit Matters

### The Old Builder (Legacy)

Text

```text
Layer 1: FROM python:3.11-slim
Layer 2: RUN apt-get update && apt-get install -y gcc   ← rebuilds every time
Layer 3: RUN pip install -r requirements.txt            ← rebuilds every time
Layer 4: COPY app.py .
```

If `app.py` changes, layers 2 and 3 **still rebuild** because the cache is invalidated at layer 4. Even worse, `apt-get` and `pip` re-download everything from the internet every time.

### BuildKit with Cache Mounts

Text

```text
Layer 1: FROM python:3.11-slim
Layer 2: RUN --mount=type=cache,target=/var/cache/apt apt-get update ...
       ↑ cache mount persists apt data OUTSIDE the image layer
Layer 3: RUN --mount=type=cache,target=/root/.cache/pip pip install ...
       ↑ cache mount persists pip data OUTSIDE the image layer
Layer 4: COPY app.py .
```

Now `app.py` changes only invalidate layer 4. Layers 2 and 3 reuse their caches instantly.

---

## 8.3 Enable BuildKit

BuildKit is **default in Docker 23.0+**. Verify:

bash

```bash
docker buildx version
# github.com/docker/buildx v0.12.0  (or higher)
```

For Docker Compose, add to your `.env` or shell:

bash

```bash
export DOCKER_BUILDKIT=1
export COMPOSE_DOCKER_CLI_BUILD=1
```

Or permanently in `~/.bashrc`:

bash

```bash
echo 'export DOCKER_BUILDKIT=1' >> ~/.bashrc
source ~/.bashrc
```

---

## 8.4 Update Dockerfile with Cache Mounts

### `flask-app/Dockerfile`

dockerfile

```dockerfile
# ═══════════════════════════════════════════════
# STAGE 1: Builder
# ═══════════════════════════════════════════════
# syntax=docker/dockerfile:1
FROM python:3.11-slim AS builder

ARG APP_ENV=development
WORKDIR /app

# 8.1 Cache mount for apt: packages cached between builds, NOT in final image
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
	--mount=type=cache,target=/var/lib/apt,sharing=locked \
	    if [ "$APP_ENV" = "production" ]; then \
	        apt-get update && \
	        apt-get install -y gcc libpq-dev; \
	    fi

COPY requirements.txt .

# 8.2 Cache mount for pip: wheels cached between builds, NOT in final image
RUN --mount=type=cache,target=/root/.cache/pip \
    if [ "$APP_ENV" = "production" ]; then \
        pip install --no-cache-dir --user psycopg2; \
    else \
        pip install --no-cache-dir --user psycopg2-binary; \
    fi

RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-cache-dir --user -r requirements.txt

# ═══════════════════════════════════════════════
# STAGE 2: Runtime
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS runtime

WORKDIR /app

COPY --from=builder /root/.local /root/.local
ENV PATH="/root/.local/bin:$PATH"

COPY app.py .

EXPOSE 5000

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

#### Explaination:

##### Why Two `--mount` Flags for `apt`?

dockerfile

```dockerfile
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    apt-get update && apt-get install -y gcc libpq-dev
```

`apt` uses **two separate directories** for caching:

Table

|Directory|What It Stores|
|:--|:--|
|`/var/cache/apt`|Downloaded `.deb` package files (the actual binaries)|
|`/var/lib/apt`|Package lists, metadata, and index files (what `apt-get update` fetches)|

Both must be cached together. If you only cache `/var/cache/apt` but not `/var/lib/apt`:

- `apt-get update` re-downloads package lists every build
- `apt-get install` might fail because the package index is stale or missing

`sharing=locked` prevents parallel builds from corrupting the cache.

---

##### Why `pip` Mount Target Differs from `apt`

dockerfile

```dockerfile
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-cache-dir -r requirements.txt
```

Table

|Tool|Default Cache Directory|Why There|
|:--|:--|:--|
|`apt`|`/var/cache/apt` + `/var/lib/apt`|Debian/Ubuntu system package manager convention|
|`pip`|`/root/.cache/pip`|Python's `pip` default when running as root|

Each tool has its own hardcoded cache location. The mount target must match where that tool expects to read and write its cache.

---

##### How to Find the Correct Target for Any Tool

###### Method 1: Check the Tool's Documentation

bash

```bash
# pip cache location
pip cache dir
# /root/.cache/pip

# apt cache location (well-known)
cat /etc/apt/apt.conf.d/* | grep Dir::Cache
# or simply: /var/cache/apt/archives/

# npm cache location
npm config get cache
# /root/.npm

# yarn cache location
yarn cache dir
# /usr/local/share/.cache/yarn
```

###### Method 2: Inspect the Tool's Default Image

bash

```bash
# Run the base image and check
docker run --rm python:3.11-slim pip cache dir
# /root/.cache/pip

docker run --rm python:3.11-slim python -c "import pip; print(pip.locations.user_cache)"
```

###### Method 3: Check the Filesystem After Running the Tool

bash

```bash
docker run --rm python:3.11-slim bash -c "pip install requests && find / -name 'requests*' -type d 2>/dev/null"
# Shows packages land in /usr/local/lib/python3.11/site-packages/
# Cache lands in /root/.cache/pip/
```

---

##### Common Cache Mount Targets

Table

|Tool|Mount Target(s)|Notes|
|:--|:--|:--|
|`apt` / `apt-get`|`/var/cache/apt`, `/var/lib/apt`|Always mount both|
|`pip`|`/root/.cache/pip`|As root user|
|`pip` (non-root)|`/home/<user>/.cache/pip`|If running as non-root|
|`npm`|`/root/.npm`|As root user|
|`yarn`|`/usr/local/share/.cache/yarn`|Global install|
|`go mod`|`/go/pkg/mod`|Go modules cache|
|`maven`|`/root/.m2`|Java dependencies|
|`gradle`|`/root/.gradle`|Java dependencies|

---

##### Why `--no-cache-dir` With a Cache Mount?

dockerfile

```dockerfile
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-cache-dir -r requirements.txt
```

This seems contradictory but is intentional:

Table

|Flag|What It Does|
|:--|:--|
|`--no-cache-dir`|Tells pip **not** to create its own cache directory inside the container filesystem|
|`--mount=type=cache,target=/root/.cache/pip`|Tells BuildKit to mount an **external** cache at that location|

Without `--no-cache-dir`, pip would cache wheels in two places:

1. The BuildKit cache mount (persistent, outside image)
2. Its own internal cache (inside the layer, bloating the image)
    
`--no-cache-dir` ensures pip only uses the BuildKit mount and doesn't duplicate data into the image layer.

---

##### Your Commands Explained

dockerfile

```dockerfile
# apt needs TWO mounts because it splits data across two directories
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    apt-get update && apt-get install -y gcc libpq-dev

# pip needs ONE mount because it uses a single cache directory
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-cache-dir --user -r requirements.txt
```

---

##### Quick Reference: How to Discover Any Cache Target

bash

```bash
# 1. Run the tool in the base image
docker run --rm <image> <tool> <command>

# 2. Check where it stores cache
docker run --rm <image> <tool> cache dir        # pip, npm
docker run --rm <image> <tool> config get cache # npm
docker run --rm <image> find / -name ".cache" 2>/dev/null | head -5

# 3. Use that path as your --mount target
```

---


```
COPY --from=builder /root/.local /root/.local
```

This line copies the **user-installed Python packages** from the builder stage into the runtime stage.

---

##### What `/root/.local` Contains

When you run `pip install --user` in the builder stage, packages are installed to `/root/.local` instead of the system Python directory:

plain

```plain
/root/.local/
├── bin/
│   ├── gunicorn          ← executable
│   ├── flask             ← executable (if installed)
│   └── pip               ← executable
└── lib/
    └── python3.11/
        └── site-packages/
            ├── flask/    ← Flask package
            ├── psycopg2/ ← PostgreSQL adapter
            └── ...       ← all other packages
```

---

##### Why Not Just `pip install` in Runtime?

Because the runtime stage uses `python:3.11-slim` which has **no build tools** (`gcc`, `libpq-dev`). If a package needs compilation (like `psycopg2` in production mode), `pip install` would fail.

The builder stage has those tools and compiles everything. The runtime stage just **reuses the result**.

---

##### The Flow

plain

```plain
Builder stage (has gcc, libpq-dev)
    ↓
pip install --user psycopg2-binary   → installs to /root/.local
    ↓
pip install --user -r requirements.txt → more packages to /root/.local
    ↓
Runtime stage (no gcc, clean)
    ↓
COPY --from=builder /root/.local /root/.local
    ↓
Flask + gunicorn + all packages now available
```

---

##### Why `/root/.local` Specifically?

Because `pip install --user` as the `root` user defaults to `/root/.local`. If you ran as a non-root user, it would be `/home/<user>/.local`.

Table

|User|`--user` Install Path|
|:--|:--|
|`root`|`/root/.local`|
|`ahmad`|`/home/ahmad/.local`|

---

##### What Happens Without This Line?

The runtime stage would have:

- Python interpreter ✅ (from `python:3.11-slim`)
    
- `app.py` ✅ (copied later)
    
- **No Flask, no gunicorn, no psycopg2** ❌
    

Container starts → `gunicorn: command not found` → **crash**

---

##### Quick Verification

bash

```bash
# Inside the running container
docker compose exec flask ls -la /root/.local/bin/
# gunicorn  flask  pip  python

docker compose exec flask ls -la /root/.local/lib/python3.11/site-packages/ | head
# flask  psycopg2  gunicorn  ...
```

---

##### Summary

Table

|Line|Purpose|
|:--|:--|
|`pip install --user` (in builder)|Installs packages to `/root/.local` instead of system Python|
|`COPY --from=builder /root/.local /root/.local`|Brings those installed packages into the runtime image|
|`ENV PATH="/root/.local/bin:$PATH"`|Makes the executables (gunicorn, etc.) discoverable|

> This is the **bridge** between the two stages. The builder does the heavy lifting (downloading, compiling). The runtime just receives the finished products.

---
### `nginx/Dockerfile` (Also Add Cache Mount)

dockerfile

```dockerfile
# syntax=docker/dockerfile:1
ARG NGINX_VERSION=1.25-alpine
FROM nginx:${NGINX_VERSION}

LABEL maintainer="DevOps Team"
LABEL version="1.0"
LABEL description="Custom Nginx reverse proxy for Customer Portal"

# 8.3 Cache mount for apk (Alpine package manager)
RUN --mount=type=cache,target=/var/cache/apk \
    apk add --no-cache curl

COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD curl -f http://localhost/health || exit 1

CMD ["nginx", "-g", "daemon off;"]
```

---

## 8.5 What Changed

Table

|Instruction|Old|New (BuildKit)|
|:--|:--|:--|
|`RUN apt-get`|`RUN apt-get update && apt-get install ...`|`RUN --mount=type=cache,target=/var/cache/apt apt-get ...`|
|`RUN pip install`|`RUN pip install ...`|`RUN --mount=type=cache,target=/root/.cache/pip pip install ...`|
|`RUN apk add`|`RUN apk add --no-cache curl`|`RUN --mount=type=cache,target=/var/cache/apk apk add ...`|

---

## 8.6 Build and Compare

bash

```bash
cd ~/Studying_DevOps/Docker\ Study/Project\ 1\ -\ Production-like\ Customer\ Portal/customer-portal

# First build (populates cache)
docker compose build --no-cache

# Time it
time docker compose build

# Now change app.py (add a comment)
echo "# test" >> flask-app/app.py

# Rebuild — notice how fast layers 2 and 3 are
time docker compose build
```

### Expected Behavior

Table

|Build|Time|Why|
|:--|:--|:--|
|First (cold)|~60-120s|Downloads packages, populates cache mounts|
|Second (warm, no changes)|~5-10s|Everything cached|
|After `app.py` change|~10-15s|Only `COPY app.py` and later layers rebuild. `apt` and `pip` skip entirely.|

---

## 8.7 What You Applied from Lessons

Table

|Lesson|Applied In|
|:--|:--|
|6.12 **BuildKit**|`# syntax=docker/dockerfile:1` directive|
|6.12 **Cache mounts**|`--mount=type=cache,target=/var/cache/apt`|
|6.12 **Parallel builds**|BuildKit builds independent layers concurrently|
|6.13 **Image optimization**|Cache data never enters final image layers|

---

## 8.8 Key Insights

Table

|Concept|Explanation|
|:--|:--|
|**Cache mount ≠ Volume**|Cache mounts live in Docker's build cache, not in the running container. They speed up builds but don't bloat the image.|
|**`sharing=locked`**|Prevents parallel builds from corrupting the apt cache.|
|**`--no-cache-dir` still needed**|Tells pip not to cache inside the container filesystem. The BuildKit cache mount handles caching separately.|
|**`# syntax=docker/dockerfile:1`**|Required at the top of the Dockerfile to unlock BuildKit features. Without it, `--mount` throws an error.|

---

## 8.9 Verify Cache Mounts Work

bash

```bash
# Build and check layer sizes
docker history customer-portal-flask
IMAGE          CREATED          CREATED BY                                      SIZE      COMMENT
476f93119054   51 seconds ago   CMD ["gunicorn" "--bind" "0.0.0.0:5000" "--w…   0B        buildkit.dockerfile.v0
<missing>      51 seconds ago   HEALTHCHECK &{["CMD-SHELL" "python -c \"impo…   0B        buildkit.dockerfile.v0
<missing>      51 seconds ago   EXPOSE [5000/tcp]                               0B        buildkit.dockerfile.v0
<missing>      51 seconds ago   COPY app.py . # buildkit                        12.3kB    buildkit.dockerfile.v0
<missing>      51 seconds ago   ENV PATH=/root/.local/bin:/usr/local/bin:/us…   0B        buildkit.dockerfile.v0
<missing>      3 minutes ago    COPY /root/.local /root/.local # buildkit       18.6MB    buildkit.dockerfile.v0
<missing>      8 days ago       WORKDIR /app                                    8.19kB    buildkit.dockerfile.v0
<missing>      11 days ago      CMD ["python3"]                                 0B        buildkit.dockerfile.v0
<missing>      11 days ago      RUN /bin/sh -c set -eux;  for src in idle3 p…   16.4kB    buildkit.dockerfile.v0
<missing>      11 days ago      RUN /bin/sh -c set -eux;   savedAptMark="$(a…   48.7MB    buildkit.dockerfile.v0
<missing>      11 days ago      ENV PYTHON_SHA256=272179ddd9a2e41a0fc8e42e33…   0B        buildkit.dockerfile.v0
<missing>      11 days ago      ENV PYTHON_VERSION=3.11.15                      0B        buildkit.dockerfile.v0
<missing>      11 days ago      ENV GPG_KEY=A035C8C19219BA821ECEA86B64E628F8…   0B        buildkit.dockerfile.v0
<missing>      11 days ago      RUN /bin/sh -c set -eux;  apt-get update;  a…   4.94MB    buildkit.dockerfile.v0
<missing>      11 days ago      ENV LANG=C.UTF-8                                0B        buildkit.dockerfile.v0
<missing>      11 days ago      ENV PATH=/usr/local/bin:/usr/local/sbin:/usr…   0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      # debian.sh --arch 'amd64' out/ 'trixie' '@1…   87.4MB    debuerreotype 0.17


# You should NOT see apt cache or pip wheels in the layers
# The cache lives separately:
docker buildx du
# Shows build cache usage (including cache mounts)

# Inspect the image — no /var/cache/apt or /root/.cache
docker run --rm customer-portal-flask ls -la /var/cache/apt
# (empty or missing)
drwxr-xr-x 1 root root 4096 Jul  6 21:42 .
drwxr-xr-x 1 root root 4096 Jul  6 21:42 ..
drwxr-xr-x 3 root root 4096 Jul  6 21:42 archives
```

---

## 8.10 Troubleshooting

Table

|Issue|Cause|Fix|
|:--|:--|:--|
|`unknown flag: --mount`|BuildKit disabled or syntax directive missing|Add `# syntax=docker/dockerfile:1` at top of Dockerfile|
|`sharing=locked` not recognized|Old BuildKit version|Update Docker: `sudo apt update && sudo apt install docker-ce`|
|Cache not persisting|`docker system prune` wiped it|Expected — cache mounts are ephemeral, not permanent|
|Image still large|Confusing cache mounts with image layers|Cache mounts don't add to image size; verify with `docker history`|

---

## 8.11 Deliverables Checklist

Table

|Deliverable|Status|
|:--|:--|
|✅ `# syntax` directive added|Both Dockerfiles|
|✅ Cache mount for `apt`|`flask-app/Dockerfile`|
|✅ Cache mount for `pip`|`flask-app/Dockerfile`|
|✅ Cache mount for `apk`|`nginx/Dockerfile`|
|⬜ First build timed|`time docker compose build`|
|⬜ Incremental build timed|Change `app.py`, rebuild, compare|
|⬜ Image size verified|`docker history` shows no cache bloat|

---

Run the builds and let me know:

1. How long did the **first** `docker compose build` take?
    
2. How long did the **second** build take after changing `app.py`?
    
3. Does `docker history customer-portal-flask` show any cache directories in the layers?

---
---

# Phase 9: Image Security & Hardening

---

## 9.1 What We're Adding

Production security hardening for both the Flask and Nginx images:

Table

|Technique|What It Does|Lesson|
|:--|:--|:--|
|**Non-root user**|Run containers as unprivileged user instead of root|6.13|
|**Read-only root filesystem**|Prevent runtime file modifications|6.13|
|**Drop capabilities**|Remove unnecessary Linux privileges|6.13|
|**Security scanning**|Detect vulnerabilities in images|6.13|
|**Distroless/alpine minimization**|Reduce attack surface|6.13|

---

## 9.2 The Security Problem with Current Images

Your current containers run as **root**:

bash

```bash
docker compose exec flask ps aux
# USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
# root         1  0.0  0.1  12345  6789 ?        Ss   10:00   0:00 gunicorn ...
# root         7  0.0  0.1  12345  6789 ?        S    10:00   0:00 gunicorn worker
```

If an attacker exploits Flask, they have **root access** inside the container — and potentially on the host if Docker is misconfigured.

---

## 9.3 Update Flask Dockerfile with Security Hardening

### `flask-app/Dockerfile`

dockerfile

```dockerfile
# syntax=docker/dockerfile:1

# ═══════════════════════════════════════════════
# STAGE 1: Builder
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS builder

ARG APP_ENV=development
WORKDIR /app

RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    if [ "$APP_ENV" = "production" ]; then \
        apt-get update && \
        apt-get install -y gcc libpq-dev; \
    fi

COPY requirements.txt .

# Install psycopg2/psycopg2-binary based on APP_ENV
RUN --mount=type=cache,target=/root/.cache/pip \
    if [ "$APP_ENV" = "production" ]; then \
        pip install --no-cache-dir --user psycopg2; \
    else \
        pip install --no-cache-dir --user psycopg2-binary; \
    fi

# Install remaining requirements
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-cache-dir --user -r requirements.txt

# ═══════════════════════════════════════════════
# STAGE 2: Runtime (Hardened)
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS runtime

# 9.1: Create non-root user
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

WORKDIR /app

# Copy packages from builder
COPY --from=builder /root/.local /home/appuser/.local
RUN chown -R appuser:appgroup /home/appuser/.local

# 9.2: Copy app with correct ownership
COPY --chown=appuser:appgroup app.py .

# 9.3: Set environment for non-root user
ENV PATH="/home/appuser/.local/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 9.4: Switch to non-root user
USER appuser

EXPOSE 5000

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

These four sections work together to make your Flask container run as an unprivileged user instead of root. Here's the breakdown.

---

####  Create Non-Root User

dockerfile

```dockerfile
RUN groupadd -r appgroup && useradd -r -g appgroup appuser
```

Table

|Command|What It Does|
|:--|:--|
|`groupadd -r appgroup`|Creates a system group named `appgroup`. The `-r` flag makes it a system group (GID < 1000, no password, no login).|
|`useradd -r -g appgroup appuser`|Creates a system user named `appuser` assigned to `appgroup`. The `-r` flag makes it a system user (UID < 1000, no home directory by default, no password).|

**Why system user (`-r`)?**  
System users are meant for running services, not for human login. They don't get a `/home` directory or password, reducing attack surface.

**What gets created:**

plain

```plain
/etc/passwd: appuser:x:999:999::/:/bin/sh
/etc/group:  appgroup:x:999:
```

---

#### Copy App with Correct Ownership

dockerfile

```dockerfile
COPY --chown=appuser:appgroup app.py .
```

Table

|Flag|What It Does|
|:--|:--|
|`--chown=appuser:appgroup`|Sets the owner and group of the copied files **at copy time**|

**Without this flag:** `app.py` would be owned by `root` (the user running the build). After `USER appuser`, the app couldn't read its own code.

**With this flag:** `app.py` is owned by `appuser:appgroup` immediately, so the non-root user can read and execute it.

You can verify:

bash

```bash
docker compose exec flask ls -la /app
# -rw-r--r-- 1 appuser appgroup 1234 Jul 18 19:00 app.py
```

---

#### Set Environment for Non-Root User

dockerfile

```dockerfile
ENV PATH="/home/appuser/.local/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
```

Table

|Variable|Purpose|
|:--|:--|
|`PATH="/home/appuser/.local/bin:$PATH"`|Tells the shell where to find `gunicorn`, `flask`, `pip` installed by the non-root user. Without this, `gunicorn` command would fail with "not found" because executables are in `/home/appuser/.local/bin`, not `/usr/local/bin`.|
|`PYTHONDONTWRITEBYTECODE=1`|Prevents Python from writing `.pyc` files. In a read-only container, Python would crash trying to write bytecode. Also keeps the image clean.|
|`PYTHONUNBUFFERED=1`|Forces Python to flush output immediately. In containers, buffered output can delay logs appearing in `docker logs`. Essential for debugging and monitoring.|

##### `PYTHONDONTWRITEBYTECODE=1`

###### What Python Does by Default

When Python runs a `.py` file, it compiles it to bytecode and writes a `.pyc` file to disk:

plain

```plain
app.py          →  Python compiles  →  __pycache__/app.cpython-311.pyc
```

This happens automatically in the same directory as the source file.

###### The Problem in a Read-Only Container

In Phase 9, you set `read_only: true` in `compose.yaml`. This makes the root filesystem read-only at runtime.

If Python tries to write `.pyc` files:

Python

```python
# Python attempts:
open('/app/__pycache__/app.cpython-311.pyc', 'wb')
```

It gets:

plain

```plain
OSError: [Errno 30] Read-only file system: '/app/__pycache__/app.cpython-311.pyc'
```

The application **crashes on startup**.

###### What `PYTHONDONTWRITEBYTECODE=1` Does

It tells Python: _"Compile bytecode in memory, but never write it to disk."_

Table

|Without|With `PYTHONDONTWRITEBYTECODE=1`|
|:--|:--|
|Python writes `.pyc` to disk|Python keeps bytecode in RAM only|
|Crashes in read-only containers|Works fine in read-only containers|
|`__pycache__` directories clutter the image|No `__pycache__` directories created|

###### Verification

bash

```bash
# Without the env var (in a writable container)
docker run --rm python:3.11-slim python -c "import sys; print(sys.dont_write_bytecode)"
# False

# With the env var
docker run --rm -e PYTHONDONTWRITEBYTECODE=1 python:3.11-slim python -c "import sys; print(sys.dont_write_bytecode)"
# True
```

---

##### `PYTHONUNBUFFERED=1`

###### What Buffering Means

By default, Python buffers output:

Table

|Destination|Buffering Behavior|
|:--|:--|
|Terminal (interactive)|Line-buffered — flushes on every newline|
|File or pipe|Block-buffered — flushes when buffer is full (typically 4KB or 8KB)|

In a container, Python's stdout is **not a terminal** — it's a pipe to Docker's logging driver. So Python uses **block buffering**.

###### The Problem in Containers

Your Flask app logs a request:

Python

```python
# app.py
print("User created: alice@example.com")
```

Without `PYTHONUNBUFFERED=1`:

Table

|Time|What Happens|
|:--|:--|
|T+0|Python writes to buffer (in memory)|
|T+30s|Buffer fills to 4KB, finally flushes to stdout|
|T+30s|`docker logs` shows the message|

You see logs **30 seconds late** — or never, if the container crashes before the buffer fills.

###### What `PYTHONUNBUFFERED=1` Does

It forces Python to flush output **immediately** after every `print()` or log write:

Table

|Time|What Happens|
|:--|:--|
|T+0|Python writes and flushes immediately|
|T+0|`docker logs` shows the message|

###### Real-World Impact

Table

|Scenario|Without `PYTHONUNBUFFERED`|With `PYTHONUNBUFFERED=1`|
|:--|:--|:--|
|Container crashes on startup|Last error message trapped in buffer, never seen|Error appears in `docker logs` instantly|
|Health check fails|Can't see why — logs are delayed|Logs show the exact failure|
|Debugging in production|`docker logs -f` shows stale or missing output|`docker logs -f` is real-time|
|CI/CD pipeline|Test failures have no context|Full output available immediately|

###### Verification

bash

```bash
# Default behavior (buffered)
docker run --rm python:3.11-slim python -c "import sys; print(sys.stdout.line_buffering)"
# False

# With unbuffered
docker run --rm -e PYTHONUNBUFFERED=1 python:3.11-slim python -c "import sys; print(sys.stdout.line_buffering)"
# True
```

---

##### Why Both Together in Production

Table

|Variable|Solves|
|:--|:--|
|`PYTHONDONTWRITEBYTECODE=1`|Prevents crashes in read-only containers|
|`PYTHONUNBUFFERED=1`|Ensures logs are real-time and complete|

They are **standard practice** in every production Dockerfile:

dockerfile

```dockerfile
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
```

---

##### Quick Test

bash

```bash
# Build and run your Flask container
docker compose up -d

# Check no __pycache__ exists
docker compose exec flask ls -la /app
# (no __pycache__ directory)

# Check logs appear immediately
docker compose logs -f flask
# Make a request
curl http://localhost/health
# Log line appears instantly in the follow output
```

---

#### Switch to Non-Root User

dockerfile

```dockerfile
USER appuser
```

Table

|What It Does|Why It Matters|
|:--|:--|
|All subsequent instructions (`CMD`, `HEALTHCHECK`) run as `appuser` instead of `root`|If an attacker exploits Flask, they gain `appuser` privileges — not root. `appuser` cannot install packages, modify system files, or escape the container easily.|

**Critical placement:** `USER` must come **after** all operations that need root (installing packages, creating users, copying files with `--chown`). If you put `USER` before `COPY --chown`, the copy would fail because `appuser` cannot change file ownership.

---

#### How They Work Together

plain

```plain
Builder stage (runs as root — needed for apt-get, pip install)
    ↓
Runtime stage starts as root
    ↓
RUN groupadd + useradd          ← Create unprivileged user
    ↓
COPY --chown=appuser:appgroup   ← Give appuser ownership of code
    ↓
ENV PATH=...                    ← Tell appuser where binaries are
    ↓
USER appuser                    ← Drop to unprivileged user
    ↓
HEALTHCHECK runs as appuser     ← Limited privileges
    ↓
CMD gunicorn runs as appuser    ← Limited privileges
```

---

#### Attack Scenario: With vs. Without

Table

|Scenario|Root User|Non-Root User|
|:--|:--|:--|
|Flask RCE vulnerability|Attacker gets **root** inside container|Attacker gets `appuser` — no sudo, no system access|
|Container escape|Root can access host Docker socket, kernel exploits|`appuser` lacks capabilities to escape|
|File system tampering|Can modify any file|Read-only rootfs + no write permissions|

---

#### Quick Verification

bash

```bash
# Check running user
docker compose exec flask ps aux
# USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
# appuser      1  0.0  0.1  12345  6789 ?        Ss   10:00   0:00 gunicorn ...

# Check file ownership
docker compose exec flask ls -la /app
# drwxr-xr-x 1 appuser appgroup 4096 Jul 18 19:00 .
# -rw-r--r-- 1 appuser appgroup 1234 Jul 18 19:00 app.py

# Confirm root is blocked
docker compose exec flask whoami
# appuser
```

---

#### Summary

Table

|Line|Purpose|
|:--|:--|
|`groupadd + useradd`|Create an unprivileged system user|
|`COPY --chown`|Ensure the app code is readable by that user|
|`ENV PATH`|Let the user find installed binaries|
|`ENV PYTHONDONTWRITEBYTECODE`|Prevent crashes in read-only containers|
|`ENV PYTHONUNBUFFERED`|Ensure logs appear immediately|
|`USER appuser`|Drop privileges for all runtime operations|

> **This is defense in depth.** Even if someone breaks into your Flask app, they land in a sandbox with minimal permissions, no root access, and a read-only filesystem.

---

## 9.4 Update Nginx Dockerfile with Security Hardening

### `nginx/Dockerfile`

dockerfile

```dockerfile
# syntax=docker/dockerfile:1
ARG NGINX_VERSION=1.25-alpine
FROM nginx:${NGINX_VERSION}

LABEL maintainer="DevOps Team"
LABEL version="1.0"
LABEL description="Custom Nginx reverse proxy for Customer Portal"

# 9.5: Install curl as root (needed for healthcheck)
RUN --mount=type=cache,target=/var/cache/apk \
    apk add --no-cache curl

COPY nginx.conf /etc/nginx/nginx.conf

# 9.6: Create non-root user for Nginx worker processes
RUN addgroup -S nginxgroup && adduser -S nginxuser -G nginxgroup

EXPOSE 80

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD curl -f http://localhost/health || exit 1

# 9.7: Nginx runs master as root (needs port 80), workers as nginxuser
USER nginxuser

CMD ["nginx", "-g", "daemon off;"]
```

```
# 9.6: Create non-root user for Nginx worker processes
RUN addgroup -S nginxgroup && adduser -S nginxuser -G nginxgroup
```

This line creates a non-root user for the Nginx container. The flags differ from the Debian-based Flask image because Nginx uses **Alpine Linux**, which has different tools and conventions.

---

#### Alpine vs. Debian: User Creation Commands

Table

|Base Image|Command|Tool|
|:--|:--|:--|
|`python:3.11-slim` (Debian)|`groupadd` + `useradd`|`shadow` package|
|`nginx:alpine` (Alpine)|`addgroup` + `adduser`|`busybox` utilities|

Alpine is minimal and doesn't include the full `shadow` suite by default.

---

#### Breaking Down the Alpine Commands

dockerfile

```dockerfile
RUN addgroup -S nginxgroup && adduser -S nginxuser -G nginxgroup
```

Table

|Command|Flag|Meaning|
|:--|:--|:--|
|`addgroup`||Alpine command to create a group|
||`-S`|Create a **system group** (GID < 1000, no password)|
|`nginxgroup`||The group name|
|`&&`||Run second command only if first succeeds|
|`adduser`||Alpine command to create a user|
||`-S`|Create a **system user** (UID < 1000, no password, no home)|
||`-G nginxgroup`|Add user to the `nginxgroup` primary group|
|`nginxuser`||The username|

---

##### What Gets Created

plain

```plain
/etc/group:  nginxgroup:x:101:
/etc/passwd: nginxuser:x:100:101::/:/sbin/nologin
```

Table

|Field|Value|Meaning|
|:--|:--|:--|
|Username|`nginxuser`|Service account name|
|UID|`100`|System user ID (below 1000)|
|GID|`101`|System group ID|
|Home|`/`|No dedicated home directory|
|Shell|`/sbin/nologin`|Cannot log in interactively|

---

#### Why `-S` (System User) for Nginx?

Nginx is a **service**, not a human. System users are designed for this:

Table

|Regular User|System User (`-S`)|
|:--|:--|
|UID ≥ 1000|UID < 1000|
|Has `/home/username`|No home directory|
|Can log in with password|No password, `/sbin/nologin`|
|Appears in login screen|Hidden from user management tools|

This reduces the attack surface — `nginxuser` cannot be used for interactive login even if someone discovers the credentials.

---

#### Why Not Just `USER nginx`?

The official `nginx:alpine` image already has an `nginx` user (UID 101). You could use it:

dockerfile

```dockerfile
USER nginx
```

But creating your own `nginxuser` is **best practice** because:

Table

|Reason|Explanation|
|:--|:--|
|**Explicit control**|You define the UID/GID, not relying on the base image's choice|
|**Consistency across images**|Your `nginxuser` (UID 100) matches your organization's standards|
|**Avoid conflicts**|If the base image changes the `nginx` user in a future version, your config breaks|
|**Security audit clarity**|Custom names make it obvious this is your hardening, not default behavior|

---

#### Quick Verification

bash

```bash
# Check user exists inside container
docker compose exec nginx id nginxuser
# uid=100(nginxuser) gid=101(nginxgroup) groups=101(nginxgroup)

# Check Nginx processes run as this user
docker compose exec nginx ps aux
# USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
# nginxuser    1  0.0  0.0   1234   567 ?        Ss   10:00   0:00 nginx: master process nginx -g daemon off;
# nginxuser    7  0.0  0.0   1234   567 ?        S    10:00   0:00 nginx: worker process
```

---

#### Alpine vs. Debian Flags Comparison

Table

|Task|Debian (`groupadd`/`useradd`)|Alpine (`addgroup`/`adduser`)|
|:--|:--|:--|
|System group|`groupadd -r`|`addgroup -S`|
|System user|`useradd -r`|`adduser -S`|
|Add to group|`useradd -g groupname`|`adduser -G groupname`|
|No home directory|`useradd -M`|Default with `-S`|
|No login shell|`useradd -s /usr/sbin/nologin`|Default with `-S`|

---

#### Summary

Table

|Line|Purpose|
|:--|:--|
|`addgroup -S nginxgroup`|Create a system group for the Nginx service|
|`adduser -S nginxuser -G nginxgroup`|Create a system user assigned to that group|
|`-S`|System account — no password, no home, no interactive login|
|`-G`|Primary group membership|

> This is the Alpine equivalent of Debian's `groupadd -r` + `useradd -r -g`. The goal is identical: run Nginx as an unprivileged service account that cannot be used for interactive access.

---

## 9.5 Update `compose.yaml` with Security Options

yaml

```yaml
services:
  # ---- PostgreSQL ----
  postgres:
    image: postgres:16
    container_name: postgres-db
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: secret123
      POSTGRES_DB: portal
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./postgres/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    networks:
      - backend
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d portal"]
      interval: 5s
      timeout: 3s
      retries: 5
      start_period: 10s
    restart: unless-stopped

  # --- Flask API ---
  flask:
    build:
      context: ./flask-app
      dockerfile: Dockerfile
      args:
        APP_ENV: ${APP_ENV}
    container_name: flask-api
    environment:
      FLASK_ENV: development
      DB_HOST: postgres
      DB_NAME: portal
      DB_USER: postgres
      DB_PASSWORD: secret123
    ports:
      - "5000:5000"
    depends_on:
      postgres:
        condition: service_healthy
    networks:
      - frontend
      - backend
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"]
      interval: 10s
      timeout: 5s
      retries: 5
      start_period: 10s
    restart: unless-stopped
    # 9.8: Security options
    read_only: true
    tmpfs:
      - /tmp:noexec,nosuid,size=100m
    security_opt:
      - no-new-privileges:true
    cap_drop:
      - ALL
    cap_add:
      - NET_BIND_SERVICE

# --- Nginx ---
  nginx:
    build:
      context: ./nginx
      dockerfile: Dockerfile
      args:
        NGINX_VERSION: 1.25-alpine
    container_name: nginx-proxy
    ports:
      - "80:80"
    depends_on:
      flask:
        condition: service_healthy
    networks:
      - frontend
    restart: unless-stopped
    # 9.9: Security options
    read_only: true
    tmpfs:
      - /tmp:noexec,nosuid,size=50m
      - /var/cache/nginx:noexec,nosuid,size=50m
      - /var/run:noexec,nosuid,size=10m
    security_opt:
      - no-new-privileges:true
    cap_drop:
      - ALL
    cap_add:
      - NET_BIND_SERVICE
      - SETGID
      - SETUID


# --- pgAdmin ---
  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: pgadmin-ui
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@example.com
      PGADMIN_DEFAULT_PASSWORD: admin123
      PGADMIN_CONFIG_SERVER_MODE: 'False'
    ports:
      - "8080:80"
    networks:
      - backend
    depends_on:
      postgres:
        condition: service_healthy
    restart: unless-stopped

volumes:
  postgres_data:

networks:
  frontend:
    driver: bridge
  backend:
    driver: bridge
```

These are **Docker Compose security options** that harden containers at runtime. They apply to the container as a whole, not just the process inside. Here's the breakdown.

---

### `read_only: true`

**What it does:** Makes the entire container root filesystem read-only. Nothing can write to `/`, `/usr`, `/bin`, `/app`, or any other directory except explicitly declared writable locations.

**Why it matters:** If an attacker compromises the application, they cannot:

- Install malware
    
- Modify system binaries
    
- Write persistence mechanisms
    
- Tamper with application code
    

**The problem:** Many applications need _some_ writable space for temporary files, PID files, or caches.

**The solution:** `tmpfs` mounts for specific directories.

---

### `tmpfs`

**What it does:** Mounts a temporary in-memory filesystem at a specific path. Data written here exists only in RAM and disappears when the container stops.

**Syntax breakdown:**

yaml

```yaml
tmpfs:
  - /tmp:noexec,nosuid,size=100m
```

Table

|Option|Meaning|
|:--|:--|
|`/tmp`|The mount point inside the container|
|`noexec`|Cannot execute binaries from this mount (prevents malware execution)|
|`nosuid`|Ignores setuid/setgid bits (prevents privilege escalation)|
|`size=100m`|Maximum RAM usage for this tmpfs (100 megabytes)|

#### Why Each Application Needs Different tmpfs Mounts

Table

|Service|tmpfs Mounts|Why|
|:--|:--|:--|
|**Flask**|`/tmp:noexec,nosuid,size=100m`|Python may write temporary files, session data, or upload buffers|
|**Nginx**|`/tmp:noexec,nosuid,size=50m`|Temporary request bodies, cache|
||`/var/cache/nginx:noexec,nosuid,size=50m`|Nginx proxy cache, fastcgi cache|
||`/var/run:noexec,nosuid,size=10m`|PID file (`nginx.pid`), socket files|

Without these, Nginx would fail to start because it cannot write its PID file or cache.

---

### `security_opt: no-new-privileges:true`

**What it does:** Prevents any process in the container from gaining more privileges than it started with.

**How privilege escalation normally works:**

A binary with the `setuid` bit can run as its file owner, not the user who executed it:

bash

```bash
-rwsr-xr-x 1 root root  /usr/bin/sudo   # setuid root — anyone can run as root
```

**The attack:** If an attacker finds a `setuid` binary inside the container, they can exploit it to become root.

**With `no-new-privileges:true`:** Even if a `setuid` binary exists, the kernel ignores the bit. The process runs with the same privileges it already has.

> This is a kernel-level protection applied to the entire container.

---

### `cap_drop: ALL`

**What it does:** Removes **all** Linux capabilities from the container.

**What are capabilities?**

Linux divides root's powers into fine-grained units. Instead of "all or nothing," you can grant specific privileges:

Table

|Capability|What It Allows|
|:--|:--|
|`CAP_NET_BIND_SERVICE`|Bind to ports below 1024|
|`CAP_CHOWN`|Change file ownership|
|`CAP_SETUID`|Change process user ID|
|`CAP_KILL`|Send signals to any process|
|`CAP_SYS_ADMIN`|System administration (mount, pivot_root, etc.)|

By default, Docker containers run with a restricted set, but still more than needed.

**`cap_drop: ALL` strips everything.** The container starts with zero capabilities.

---

### `cap_add`

**What it does:** Re-adds only the specific capabilities the application absolutely needs.

#### Flask: `NET_BIND_SERVICE`

yaml

```yaml
cap_drop:
  - ALL
cap_add:
  - NET_BIND_SERVICE
```

**Why Flask needs this:** It doesn't. Flask binds to port 5000 (above 1024), so no special capability is needed.

**This is actually unnecessary for Flask.** You can remove it:

yaml

```yaml
cap_drop:
  - ALL
# No cap_add needed for Flask
```

#### Nginx: `NET_BIND_SERVICE`, `SETGID`, `SETUID`

yaml

```yaml
cap_drop:
  - ALL
cap_add:
  - NET_BIND_SERVICE
  - SETGID
  - SETUID
```

Table

|Capability|Why Nginx Needs It|
|:--|:--|
|`NET_BIND_SERVICE`|Nginx listens on port 80 (below 1024). Only root or this capability can bind to privileged ports.|
|`SETGID`|Nginx master process (started as root to bind port 80) drops to `nginxuser` group for worker processes.|
|`SETUID`|Nginx master process drops to `nginxuser` user for worker processes.|

**Important:** Nginx starts as root to bind port 80, then **drops privileges** to `nginxuser`. `SETUID`/`SETGID` are needed for this drop.

---

### Visual: Security Layers Applied

plain

```plain
┌─────────────────────────────────────────┐
│         Container Boundary              │
│  ┌─────────────────────────────────┐    │
│  │   read_only: true               │    │
│  │   → Filesystem is immutable     │    │
│  │                                 │    │
│  │   tmpfs: /tmp, /var/cache       │    │
│  │   → Writable only in RAM       │    │
│  │                                 │    │
│  │   no-new-privileges:true        │    │
│  │   → Cannot escalate privileges  │    │
│  │                                 │    │
│  │   cap_drop: ALL                 │    │
│  │   cap_add: [minimal set]        │    │
│  │   → Only specific powers granted│    │
│  │                                 │    │
│  │   USER appuser                  │    │
│  │   → Process runs unprivileged │    │
│  └─────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

---

### Flask vs. Nginx: Why Different Settings?

Table

|Aspect|Flask|Nginx|
|:--|:--|:--|
|**Port**|5000 (unprivileged)|80 (privileged, < 1024)|
|**Needs `NET_BIND_SERVICE`**|❌ No|✅ Yes|
|**Privilege dropping**|Starts as `appuser` directly|Starts as root, drops to `nginxuser`|
|**Needs `SETUID`/`SETGID`**|❌ No|✅ Yes|
|**tmpfs mounts**|`/tmp` only|`/tmp`, `/var/cache/nginx`, `/var/run`|

---

### Verification Commands

bash

```bash
# Check read-only filesystem
docker compose exec flask touch /testfile
# touch: cannot touch '/testfile': Read-only file system

# Check tmpfs is writable
docker compose exec flask touch /tmp/testfile
# Success (in RAM only)

# Check capabilities
docker compose exec flask capsh --print 2>/dev/null || cat /proc/self/status | grep Cap
# CapBnd: 0000000000000400 (only NET_BIND_SERVICE if added, or empty)
CapInh: 0000000000000000
CapPrm: 0000000000000000
CapEff: 0000000000000000
CapBnd: 000001ffffffffff
CapAmb: 0000000000000000

# Check no-new-privileges
docker inspect flask-api --format='{{.HostConfig.SecurityOpt}}'
# [no-new-privileges:true]
```

---

### Summary Table

Table

|Option|Flask|Nginx|Purpose|
|:--|:--|:--|:--|
|`read_only: true`|✅|✅|Immutable root filesystem|
|`tmpfs`|`/tmp`|`/tmp`, `/var/cache/nginx`, `/var/run`|Writable RAM-only directories|
|`no-new-privileges:true`|✅|✅|Block privilege escalation|
|`cap_drop: ALL`|✅|✅|Remove all capabilities|
|`cap_add: NET_BIND_SERVICE`|⬜ (remove)|✅|Bind to privileged ports|
|`cap_add: SETGID`|⬜|✅|Drop to unprivileged group|
|`cap_add: SETUID`|⬜|✅|Drop to unprivileged user|

---

### Recommended Fix for Flask

Remove the unnecessary capability:

yaml

```yaml
  flask:
    # ... other config ...
    cap_drop:
      - ALL
    # Remove cap_add entirely — Flask doesn't need any
```

Nginx keeps all three `cap_add` entries.

---

## 9.6 What Each Security Option Does

Table

|Option|Applied To|Purpose|
|:--|:--|:--|
|`USER appuser`|Flask|Container process runs as unprivileged user|
|`USER nginxuser`|Nginx|Worker processes run as unprivileged user|
|`read_only: true`|Both|Root filesystem is read-only at runtime|
|`tmpfs`|Both|Writable temporary directories (needed for pid files, temp data)|
|`security_opt: no-new-privileges:true`|Both|Prevents processes from gaining more privileges via `setuid` binaries|
|`cap_drop: ALL`|Both|Remove all Linux capabilities|
|`cap_add: NET_BIND_SERVICE`|Both|Re-add only the capability to bind to ports < 1024|
|`cap_add: SETGID, SETUID`|Nginx|Nginx master needs these to spawn worker processes|

---

## 9.7 Build and Verify

bash

```bash
cd ~/Studying_DevOps/Docker\ Study/Project\ 1\ -\ Production-like\ Customer\ Portal/customer-portal

# Stop and rebuild
docker compose down
docker image rm customer-portal-flask customer-portal-nginx 2>/dev/null || true
docker compose up --build -d
```

### Verify Non-Root User

bash

```bash
# Flask should run as appuser, not root
docker compose exec flask ps aux
# USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
# appuser      1  0.0  0.1  12345  6789 ?        Ss   10:00   0:00 gunicorn ...
# appuser      7  0.0  0.1  12345  6789 ?        S    10:00   0:00 gunicorn worker

# Nginx workers should run as nginxuser
docker compose exec nginx ps aux
# USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
# nginxuser    1  0.0  0.0   1234   567 ?        Ss   10:00   0:00 nginx: master process
# nginxuser    7  0.0  0.0   1234   567 ?        S    10:00   0:00 nginx: worker process
```

### Verify Read-Only Filesystem

bash

```bash
# This should fail — cannot write to root filesystem
docker compose exec flask touch /testfile
# touch: cannot touch '/testfile': Read-only file system

# This should work — tmpfs is writable
docker compose exec flask touch /tmp/testfile
```

---

## 9.8 Scan for Vulnerabilities

bash

```bash
# Scan Flask image
docker scout cves customer-portal-flask:latest

# Scan Nginx image
docker scout cves customer-portal-nginx:latest

# Or use Trivy (if installed)
trivy image customer-portal-flask:latest
trivy image customer-portal-nginx:latest
```

---

## 9.9 What You Applied from Lessons

Table

|Lesson|Applied In|
|:--|:--|
|6.13 **Non-root user**|`USER appuser`, `USER nginxuser`|
|6.13 **Read-only rootfs**|`read_only: true` in Compose|
|6.13 **Capability dropping**|`cap_drop: ALL`, `cap_add: NET_BIND_SERVICE`|
|6.13 **No new privileges**|`security_opt: no-new-privileges:true`|
|6.13 **Image scanning**|`docker scout cves`, `trivy image`|

---

## 9.10 Key Insights

Table

|Concept|Why It Matters|
|:--|:--|
|**Non-root user**|Limits damage if container is compromised|
|**Read-only rootfs**|Prevents malware from persisting or modifying system files|
|**Capability dropping**|Principle of least privilege — remove everything, add back only what's needed|
|**tmpfs for writable areas**|Temporary data that disappears when container stops|
|**No new privileges**|Blocks privilege escalation attacks|

---

## 9.11 Troubleshooting

Table

|Issue|Cause|Fix|
|:--|:--|:--|
|`Permission denied` on startup|Files copied as root, user can't read|Use `--chown=appuser:appgroup` in `COPY`|
|`gunicorn: command not found`|`PATH` points to wrong user directory|Verify `ENV PATH="/home/appuser/.local/bin:$PATH"`|
|Nginx fails to bind port 80|`cap_add: NET_BIND_SERVICE` missing|Add to `compose.yaml`|
|Health check fails|`curl` not installed or not in PATH|Install curl as root before `USER` switch|

---

## 9.12 Deliverables Checklist

Table

|Deliverable|Status|
|:--|:--|
|✅ Flask runs as `appuser` (not root)|`ps aux` shows `appuser`|
|✅ Nginx workers run as `nginxuser`|`ps aux` shows `nginxuser`|
|✅ Read-only root filesystem|`touch /testfile` fails|
|✅ Writable tmpfs mounts|`/tmp`, `/var/cache/nginx` work|
|✅ Capabilities dropped|`cap_drop: ALL` applied|
|✅ No new privileges|`security_opt` applied|
|⬜ Vulnerability scan run|`docker scout cves` or `trivy`|
|⬜ All services still healthy|`docker compose ps`|

---

Run the build and verification commands. Let me know:

1. Does `docker compose ps` show all services **healthy**?
    
2. Does `docker compose exec flask ps aux` show `appuser` instead of `root`?
    
3. Does `docker compose exec flask touch /testfile` fail with "Read-only file system"?