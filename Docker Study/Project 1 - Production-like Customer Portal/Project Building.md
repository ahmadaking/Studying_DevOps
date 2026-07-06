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

pgAdmin is a web-based PostgreSQL management tool. It will:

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