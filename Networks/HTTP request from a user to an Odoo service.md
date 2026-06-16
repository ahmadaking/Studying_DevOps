I'll trace an HTTP request from a user to an Odoo service running via `systemctl`, combining networking, OSTEP process concepts, and DevOps practices. I'll create practical diagrams and production-ready code.

## The Complete Request Journey

plain

```plain
┌─────────────────────────────────────────────────────────────────────────────┐
│                         USER REQUEST TO ODOO                                │
│                    (Network → OS → Process → Application)                     │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   USER      │────►│   NETWORK   │────►│   KERNEL    │────►│   SYSTEMD   │
│  (Browser)  │     │   (TCP/IP)  │     │  (Socket)   │     │   (Odoo)    │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
                                                                   │
                                                                   ▼
                                                            ┌─────────────┐
                                                            │   ODOO      │
                                                            │  (Python)   │
                                                            └─────────────┘
```

---

## Phase 1: Network Layer (Packet Journey)

### The TCP Handshake + HTTP Request

plain

```plain
┌─────────┐                              ┌─────────┐
│  CLIENT │                              │  SERVER │
│ (User)  │                              │ (Odoo)  │
└────┬────┘                              └────┬────┘
     │                                        │
     │  1. SYN ─────────────────────────────► │  ┌────────────────────────┐
     │     seq=100                            │  │ Kernel: tcp_v4_conn_request()
     │                                        │  │ Creates socket in SYN_RECV
     │  2. SYN-ACK ◄───────────────────────── │  │ state. Adds to accept queue.
     │     seq=500, ack=101                   │  │ (net.ipv4.tcp_max_syn_backlog)
     │                                        │  └────────────────────────┘
     │  3. ACK ─────────────────────────────► │
     │     seq=101, ack=501                   │
     │     ════════════════════════           │
     │     TCP CONNECTION ESTABLISHED         │
     │     ════════════════════════           │
     │                                        │
     │  4. HTTP GET /web/login ─────────────► │
     │     Host: odoo.company.com             │
     │     Cookie: session_id=xyz             │
     │                                        │  ┌────────────────────────┐
     │                                        │  │ Kernel: tcp_rcv_established()
     │                                        │  │ • Copies data to socket buffer
     │                                        │  │ • Wakes up waiting process
     │                                        │  │ • (net.core.rmem_max)
     │                                        │  └────────────────────────┘
     │                                        │
     │  5. HTTP 200 OK ◄───────────────────── │
     │     Set-Cookie: session_id=abc         │
     │                                        │
     │  6. ACK ─────────────────────────────► │
     │     (or piggybacked on next request)   │
     │                                        │
     │  ... More requests ...                 │
     │                                        │
     │  N. FIN ─────────────────────────────► │  (Connection close)
     │                                        │
```

---

## Phase 2: OS Layer (Kernel Processing)

### What Happens Inside the Kernel

plain

```plain
┌─────────────────────────────────────────────────────────────────────────────┐
│                         KERNEL NETWORK STACK                                  │
└─────────────────────────────────────────────────────────────────────────────┘

     Network Interface (eth0)
            │
            ▼
     ┌─────────────┐
     │   NIC DMA   │  ←── Hardware copies packet to RAM
     │   (Ring     │      (ixgbe/igb driver)
     │   Buffer)   │
     └──────┬──────┘
            │
            ▼
     ┌─────────────┐
     │  NAPI Poll  │  ←── SoftIRQ triggered
     │  (ksoftirqd)│      (Budget: net.core.netdev_budget)
     └──────┬──────┘
            │
            ▼
     ┌─────────────┐
     │  IP Layer   │  ←── ip_rcv()
     │  (Routing)  │      Check: dest IP matches?
     └──────┬──────┘
            │
            ▼
     ┌─────────────┐
     │  TCP Layer  │  ←── tcp_v4_rcv()
     │  (State     │      Find socket by (src_ip, src_port, dst_ip, dst_port)
     │   Machine)  │      Validate checksum, sequence numbers
     └──────┬──────┘
            │
            ▼
     ┌─────────────┐
     │ Socket      │  ←── tcp_rcv_established() or tcp_rcv_state_process()
     │ Buffer      │      Copy payload to sk_buff queue
     │ (sk_buff)   │      Wake up sleeping process (if any)
     └──────┬──────┘
            │
            ▼
     ┌─────────────┐
     │  epoll_wait │  ←── Odoo worker was blocked here
     │  Wakeup     │      (or select/poll)
     └─────────────┘
            │
            ▼
     ┌─────────────┐
     │  Odoo Worker│  ←── recv() returns with data
     │  (User Mode)│      Now processes HTTP request
     └─────────────┘
```

---

## Phase 3: Process Layer (OSTEP Concepts in Action)

### systemd → Odoo: The fork/exec/wait Dance

plain

```plain
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SYSTEMD MANAGING ODOO SERVICE                              │
│                    (fork() → exec() → wait() cycle)                           │
└─────────────────────────────────────────────────────────────────────────────┘

     systemd (PID 1, Kernel Mode at boot)
            │
            ├── Boot: Set up trap table, start timer
            │   (Chapter 6: Limited Direct Execution)
            │
            ├── Parse /etc/systemd/system/odoo.service
            │
            ├── fork() ───────────────────────────────┐
            │   (Chapter 5.1)                         │
            │                                         │
            │   ┌─────────────────────────────┐       │
            │   │  PARENT (systemd)           │       │
            │   │  • Records child PID        │       │
            │   │  • Sets up cgroup limits    │       │
            │   │  • Configures namespaces    │       │
            │   │  • Sets up socket activation│       │
            │   │                             │       │
            │   │  wait()/SIGCHLD handler     │       │
            │   │  (Chapter 5.2)              │       │
            │   └─────────────────────────────┘       │
            │                                         │
            │   ┌─────────────────────────────┐       │
            │   │  CHILD (before exec)        │◄──────┘
            │   │  (Chapter 5.4: The Gap)     │
            │   │                             │
            │   │  • setuid(odoo)             │  ←── Privilege drop
            │   │  • setgid(odoo)             │
            │   │  • chroot() or namespace    │  ←── Isolation
            │   │  • setenv(PATH, PYTHONPATH) │  ←── Environment
            │   │  • prctl() capabilities     │  ←── Security
            │   │  • open log files           │  ←── I/O setup
            │   │  • dup2() for sockets       │  ←── Socket activation
            │   │                             │
            │   │  execve("/usr/bin/python3",  │
            │   │           ["python3",       │
            │   │            "/opt/odoo/odoo-bin",
            │   │            "--config=/etc/odoo/odoo.conf",
            │   │            "--workers=4"],
            │   │           envp)             │
            │   │                             │
            │   │  (Chapter 5.3: exec())      │
            │   └─────────────────────────────┘
            │                                         │
            │   Process becomes:                      │
            │   /usr/bin/python3 /opt/odoo/odoo-bin   │
            │   PID: 1234 (same PID, new program)     │
            │   UID: odoo (dropped from root)         │
            │   Cgroup: system.slice/odoo.service     │
            │                                         │
            └──► [Odoo Master Process runs]           │
                        │                              │
                        ├── fork() ────────────────────┼──► Worker 1 (PID 1235)
                        ├── fork() ────────────────────┼──► Worker 2 (PID 1236)
                        ├── fork() ────────────────────┼──► Worker 3 (PID 1237)
                        └── fork() ────────────────────┼──► Worker 4 (PID 1238)
                                                           │
                        Master: epoll_wait() ◄─────────────┘
                        (waits for socket activity)
                        
                        On request: wakes worker via
                        socket passing or accept()
```

---

## Phase 4: Application Layer (Odoo Processing)

### Inside the Odoo Worker

plain

```plain
┌─────────────────────────────────────────────────────────────────────────────┐
│                         ODOO WORKER PROCESS                                   │
│                    (Python → WSGI → Odoo Framework → DB)                      │
└─────────────────────────────────────────────────────────────────────────────┘

     Worker Process (PID 1235, User Mode)
            │
            ├── Socket readable (epoll_wait returned)
            │
            ├── accept() or recv()  ←── Kernel copies data from socket buffer
            │   (System call trap → kernel mode → tcp layer → back to user)
            │
            ├── HTTP Parser (werkzeug)
            │   Parse: GET /web/login HTTP/1.1
            │   Headers: Host, Cookie, User-Agent...
            │
            ├── WSGI Application
            │   odoo.http.root.dispatch(environ, start_response)
            │
            ├── Routing
            │   Match: /web/login → Controller: web_login()
            │
            ├── Session Management
            │   Check: session_id cookie
            │   Load from: redis/filesystem/postgres
            │
            ├── Authentication (if required)
            │   Check: ir.session table or cache
            │
            ├── Business Logic
            │   Execute: res.users, ir.ui.view rendering
            │   Load QWeb templates
            │   Compile to HTML
            │
            ├── Database Queries
            │   psycopg2.connect() → PostgreSQL
            │   SELECT * FROM ir_ui_view WHERE ...
            │   (Another socket, another kernel journey)
            │
            ├── Render Response
            │   HTML + CSS + JS bundle
            │
            ├── HTTP Response
            │   200 OK
            │   Content-Type: text/html
            │   Set-Cookie: session_id=...
            │
            └── send() / write()  ←── Kernel copies to socket buffer
                                    TCP sends, waits for ACKs
```

---

## Complete System Diagram

plain

```plain
┌─────────────────────────────────────────────────────────────────────────────┐
│                              COMPLETE ARCHITECTURE                            │
└─────────────────────────────────────────────────────────────────────────────┘

     INTERNET
        │
        ▼
   ┌─────────┐
   │   CDN   │  (Optional: CloudFlare, AWS CloudFront)
   │         │  Cache static assets, DDoS protection
   └────┬────┘
        │
        ▼
   ┌─────────┐
   │  Nginx  │  (Reverse Proxy, SSL termination)
   │ :443    │  • ssl_certificate, ssl_certificate_key
   │         │  • proxy_pass http://odoo_workers
   │         │  • location /static/ { root /opt/odoo; }
   └────┬────┘
        │
        ▼
   ┌─────────┐
   │  Nginx  │  (Load Balancer - upstream)
   │ upstream│  • least_conn or ip_hash
   │         │  • server 127.0.0.1:8069;
   │         │  • server 127.0.0.1:8070;
   │         │  • server 127.0.0.1:8071;
   │         │  • server 127.0.0.1:8072;
   └────┬────┘
        │
        ├──► :8069 ──► Odoo Worker 1 (PID 1235) ──┐
        ├──► :8070 ──► Odoo Worker 2 (PID 1236)    │
        ├──► :8071 ──► Odoo Worker 3 (PID 1237)    ├──► All in same
        └──► :8072 ──► Odoo Worker 4 (PID 1238) ──┘    cgroup/namespace
                                                         
        (Each worker: fork() from master, exec() not needed
         because Odoo uses prefork model - workers are clones)
         
        │
        ▼
   ┌─────────┐
   │ PostgreSQL│  (Database)
   │ :5432   │  • Separate process, separate cgroup
   │         │  • systemd service: postgresql.service
   └─────────┘
   
   ┌─────────┐
   │  Redis  │  (Optional: Session store, cache, queue)
   │ :6379   │  • odoo.session.redis
   │         │  • odoo.queue_job
   └─────────┘
```

---

## Production Configuration Files

### 1. Odoo Systemd Service

ini

```ini
# /etc/systemd/system/odoo.service
[Unit]
Description=Odoo 16.0
Documentation=https://www.odoo.com/
After=network.target postgresql.service redis.service
Wants=postgresql.service redis.service

[Service]
Type=simple
User=odoo
Group=odoo
ExecStart=/opt/odoo/venv/bin/python3 /opt/odoo/odoo/odoo-bin \
    --config=/etc/odoo/odoo.conf \
    --logfile=/var/log/odoo/odoo-server.log

# Security Hardening (OSTEP Chapter 6 concepts)
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/odoo /var/log/odoo /opt/odoo/.local
ProtectKernelTunables=true
ProtectKernelModules=true
ProtectControlGroups=true
RestrictRealtime=true
RestrictSUIDSGID=true
LockPersonality=true
MemoryDenyWriteExecute=true

# Resource Limits (cgroup v2)
CPUQuota=80%
MemoryMax=2G
MemorySwapMax=0
TasksMax=100

# Capability dropping (Chapter 6: restricted operations)
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
AmbientCapabilities=CAP_NET_BIND_SERVICE

# Restart policy
Restart=always
RestartSec=5
StartLimitInterval=60s
StartLimitBurst=3

[Install]
WantedBy=multi-user.target
```

### 2. Odoo Configuration

ini

```ini
# /etc/odoo/odoo.conf
[options]
admin_passwd = $pbkdf2-sha512$600000$...
db_host = localhost
db_port = 5432
db_user = odoo
db_password = strong_password_here
db_name = odoo_production
db_maxconn = 64

; Workers = (2 * CPU cores) + 1
; For 4-core server: 2*4 + 1 = 9
; But limited by memory. Each worker ~500MB RSS
workers = 4
max_cron_threads = 2

; Network
http_interface = 127.0.0.1
http_port = 8069
longpolling_port = 8072
proxy_mode = True

; Performance
limit_memory_hard = 2147483648      ; 2GB (Chapter 6: resource limits)
limit_memory_soft = 1677721600      ; 1.6GB
limit_request = 8192
limit_time_cpu = 120                ; 2 minutes CPU time
limit_time_real = 240               ; 4 minutes wall time
limit_time_real_cron = 600          ; 10 minutes for cron

; Logging
logfile = /var/log/odoo/odoo-server.log
log_level = info
log_handler = [':INFO', 'werkzeug:WARNING', 'odoo.http.rpc.request:DEBUG']

; Session
session_cookie_name = odoo_session_id
session_cookie_secure = True
session_cookie_samesite = Lax

; Addons
addons_path = /opt/odoo/odoo/addons,/opt/odoo/custom-addons

; Data
data_dir = /var/lib/odoo
```

### 3. Nginx Reverse Proxy

nginx

```nginx
# /etc/nginx/sites-available/odoo
upstream odoo {
    server 127.0.0.1:8069 weight=1 fail_timeout=0;
    server 127.0.0.1:8070 weight=1 fail_timeout=0;
    server 127.0.0.1:8071 weight=1 fail_timeout=0;
    server 127.0.0.1:8072 weight=1 fail_timeout=0;
}

upstream odoochat {
    server 127.0.0.1:8072 weight=1 fail_timeout=0;
}

server {
    listen 80;
    server_name odoo.company.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name odoo.company.com;

    # SSL
    ssl_certificate /etc/letsencrypt/live/odoo.company.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/odoo.company.com/privkey.pem;
    ssl_session_timeout 30m;
    ssl_session_cache shared:SSL:10m;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Logging
    access_log /var/log/nginx/odoo-access.log;
    error_log /var/log/nginx/odoo-error.log;

    # Proxy settings
    proxy_read_timeout 720s;
    proxy_connect_timeout 720s;
    proxy_send_timeout 720s;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Real-IP $remote_addr;

    # Gzip
    gzip on;
    gzip_min_length 1000;
    gzip_proxied expired no-cache no-store private auth;
    gzip_types text/plain text/css text/xml text/javascript application/json application/javascript application/xml application/xml+rss;

    # Static files (bypass Odoo, serve directly)
    location ~ ^/[^/]+/static/ {
        root /opt/odoo;
        expires 24h;
        add_header Cache-Control "public, immutable";
        access_log off;
    }

    # Long polling (Odoo chat)
    location /longpolling/im/poll {
        proxy_pass http://odoochat;
    }

    # Main application
    location / {
        proxy_pass http://odoo;
        proxy_redirect off;
    }
}
```

### 4. PostgreSQL Configuration

ini

```ini
# /etc/postgresql/15/main/postgresql.conf (key settings)

# Connection
listen_addresses = 'localhost'
port = 5432
max_connections = 200
superuser_reserved_connections = 3

# Memory (tune for your server)
shared_buffers = 1GB                    # 25% of RAM
effective_cache_size = 3GB             # 75% of RAM
work_mem = 4MB                         # Per query operation
maintenance_work_mem = 256MB           # VACUUM, CREATE INDEX
wal_buffers = 16MB

# Write performance
wal_level = replica
max_wal_size = 2GB
min_wal_size = 512MB
checkpoint_completion_target = 0.9
random_page_cost = 1.1                 # For SSD

# Query planner
effective_io_concurrency = 200         # SSD
default_statistics_target = 100

# Logging
log_destination = 'stderr'
logging_collector = on
log_directory = '/var/log/postgresql'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_min_duration_statement = 1000      # Log slow queries (>1s)
log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h '
log_checkpoints = on
log_connections = on
log_disconnections = on
log_lock_waits = on

# For Odoo
lc_messages = 'en_US.UTF-8'
lc_monetary = 'en_US.UTF-8'
lc_numeric = 'en_US.UTF-8'
lc_time = 'en_US.UTF-8'
default_text_search_config = 'pg_catalog.english'
```

### 5. Monitoring Script (Python)

Python

```python
#!/usr/bin/env python3
# /opt/odoo/scripts/monitor.py
# Production monitoring combining OSTEP concepts

import os
import sys
import psutil
import psycopg2
import redis
import json
import logging
from datetime import datetime
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/var/log/odoo/monitor.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('odoo-monitor')

class OdooMonitor:
    def __init__(self):
        self.odoo_pid = self._find_odoo_master()
        
    def _find_odoo_master(self):
        """Find Odoo master PID using /proc (OSTEP Chapter 5 concepts)"""
        for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'ppid']):
            try:
                cmdline = ' '.join(proc.info['cmdline'] or [])
                if 'odoo-bin' in cmdline and proc.info['ppid'] == 1:
                    # Master process: parent is systemd (PID 1)
                    return proc.info['pid']
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return None
    
    def get_process_info(self, pid):
        """Get detailed process info using /proc (OSTEP Chapter 4/5)"""
        try:
            proc = psutil.Process(pid)
            with open(f'/proc/{pid}/status', 'r') as f:
                status = f.read()
            
            return {
                'pid': pid,
                'ppid': proc.ppid(),
                'name': proc.name(),
                'status': proc.status(),
                'cpu_percent': proc.cpu_percent(interval=1),
                'memory_info': {
                    'rss': proc.memory_info().rss,      # RES (Chapter 6)
                    'vms': proc.memory_info().vms,      # VIRT
                    'shared': proc.memory_info().shared, # SHR
                },
                'num_threads': proc.num_threads(),
                'open_files': len(proc.open_files()),
                'connections': len(proc.connections()),
                'create_time': datetime.fromtimestamp(
                    proc.create_time()
                ).isoformat(),
                'status_raw': status,
            }
        except Exception as e:
            logger.error(f"Error reading process {pid}: {e}")
            return None
    
    def get_workers(self):
        """Find Odoo worker processes (children of master)"""
        if not self.odoo_pid:
            return []
        
        workers = []
        master = psutil.Process(self.odoo_pid)
        
        for child in master.children(recursive=False):
            info = self.get_process_info(child.pid)
            if info:
                workers.append(info)
        
        return workers
    
    def check_postgresql(self):
        """Check PostgreSQL connection and stats"""
        try:
            conn = psycopg2.connect(
                host='localhost',
                port=5432,
                database='odoo_production',
                user='odoo',
                password='strong_password_here'
            )
            cur = conn.cursor()
            
            # Active connections
            cur.execute("""
                SELECT count(*), state 
                FROM pg_stat_activity 
                GROUP BY state
            """)
            connections = {row[1]: row[0] for row in cur.fetchall()}
            
            # Database size
            cur.execute("""
                SELECT pg_size_pretty(pg_database_size('odoo_production'))
            """)
            db_size = cur.fetchone()[0]
            
            # Slow queries
            cur.execute("""
                SELECT pid, query, now() - query_start as duration
                FROM pg_stat_activity
                WHERE state = 'active'
                AND now() - query_start > interval '1 second'
            """)
            slow_queries = cur.fetchall()
            
            cur.close()
            conn.close()
            
            return {
                'status': 'healthy',
                'connections': connections,
                'database_size': db_size,
                'slow_queries': len(slow_queries),
                'slow_query_details': [
                    {'pid': q[0], 'duration': str(q[2]), 'query': q[1][:100]}
                    for q in slow_queries
                ]
            }
        except Exception as e:
            logger.error(f"PostgreSQL check failed: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def check_system_resources(self):
        """Check system-level resources"""
        return {
            'cpu': {
                'percent': psutil.cpu_percent(interval=1),
                'per_cpu': psutil.cpu_percent(interval=1, percpu=True),
                'load_avg': os.getloadavg(),  # 1, 5, 15 min
            },
            'memory': {
                'total': psutil.virtual_memory().total,
                'available': psutil.virtual_memory().available,
                'percent': psutil.virtual_memory().percent,
                'used': psutil.virtual_memory().used,
            },
            'disk': {
                'root': {
                    'total': psutil.disk_usage('/').total,
                    'used': psutil.disk_usage('/').used,
                    'free': psutil.disk_usage('/').free,
                    'percent': psutil.disk_usage('/').percent,
                }
            },
            'network': {
                'io_counters': psutil.net_io_counters()._asdict(),
            }
        }
    
    def generate_report(self):
        """Generate complete system health report"""
        report = {
            'timestamp': datetime.utcnow().isoformat(),
            'odoo_master': self.get_process_info(self.odoo_pid) if self.odoo_pid else None,
            'odoo_workers': self.get_workers(),
            'postgresql': self.check_postgresql(),
            'system': self.check_system_resources(),
        }
        
        # Check for issues
        issues = []
        
        # Memory check
        if report['system']['memory']['percent'] > 90:
            issues.append("CRITICAL: Memory usage > 90%")
        
        # Load check
        load_1min = report['system']['cpu']['load_avg'][0]
        cpu_count = psutil.cpu_count()
        if load_1min > cpu_count * 2:
            issues.append(f"WARNING: Load average {load_1min} > {cpu_count * 2}")
        
        # Worker check
        worker_count = len(report['odoo_workers'])
        if worker_count == 0:
            issues.append("CRITICAL: No Odoo workers found")
        elif worker_count < 2:
            issues.append("WARNING: Only 1 worker running")
        
        report['issues'] = issues
        report['health_status'] = 'critical' if any('CRITICAL' in i for i in issues) else \
                                   'warning' if issues else 'healthy'
        
        return report
    
    def run(self):
        """Main monitoring loop"""
        logger.info("Starting Odoo production monitor")
        
        while True:
            try:
                report = self.generate_report()
                
                # Log to file as JSON
                log_file = Path('/var/log/odoo/monitor-metrics.jsonl')
                with open(log_file, 'a') as f:
                    f.write(json.dumps(report, default=str) + '\n')
                
                # Alert on critical issues
                if report['health_status'] == 'critical':
                    for issue in report['issues']:
                        if 'CRITICAL' in issue:
                            logger.error(f"ALERT: {issue}")
                            # TODO: Send to PagerDuty, Slack, etc.
                
                # Print summary
                print(f"[{report['timestamp']}] Status: {report['health_status']}")
                print(f"  Workers: {len(report['odoo_workers'])}")
                print(f"  Memory: {report['system']['memory']['percent']}%")
                print(f"  Load: {report['system']['cpu']['load_avg']}")
                print(f"  Issues: {report['issues']}")
                print("-" * 60)
                
                # Sleep 30 seconds
                import time
                time.sleep(30)
                
            except KeyboardInterrupt:
                logger.info("Monitor stopped")
                break
            except Exception as e:
                logger.exception("Monitor error")
                time.sleep(5)

if __name__ == '__main__':
    monitor = OdooMonitor()
    monitor.run()
```

### 6. Log Analysis Script (Bash)

bash

```bash
#!/bin/bash
# /opt/odoo/scripts/analyze-logs.sh
# Analyze Odoo logs using process concepts from OSTEP

LOGFILE="/var/log/odoo/odoo-server.log"
OUTPUT_DIR="/var/log/odoo/analysis"
mkdir -p "$OUTPUT_DIR"

echo "=== Odoo Log Analysis ==="
echo "Date: $(date)"
echo ""

# 1. Find slow requests (>1 second)
echo "--- Slow Requests (>1s) ---"
grep -E "odoo.* werkzeug:.* [0-9]{4,} " "$LOGFILE" | \
    tail -20 | \
    awk '{print $NF " - " $(NF-1) " " $(NF-2)}'

# 2. Find database query errors
echo ""
echo "--- Database Errors ---"
grep -i "psycopg2\|database\|connection refused" "$LOGFILE" | \
    tail -10

# 3. Find worker restarts (fork/exec cycle)
echo ""
echo "--- Worker Restarts ---"
grep -E "Worker.*(started|stopped|killed)" "$LOGFILE" | \
    tail -10

# 4. Memory-related deaths (OOM patterns)
echo ""
echo "--- Memory Events ---"
grep -i "memory\|oom\|killed process" "$LOGFILE" | \
    tail -10

# 5. Check systemd journal for Odoo service events
echo ""
echo "--- Systemd Service Events ---"
journalctl -u odoo --since "1 hour ago" --no-pager | \
    grep -E "(Started|Stopped|Restart|Failed)" | \
    tail -10

# 6. Current process tree (pstree from OSTEP Chapter 5)
echo ""
echo "--- Current Process Tree ---"
pstree -p $(pgrep -f "odoo-bin" | head -1) 2>/dev/null || \
    echo "Odoo not running"

# 7. /proc inspection (OSTEP Chapter 4/5 concepts)
echo ""
echo "--- Odoo Process /proc Status ---"
for pid in $(pgrep -f "odoo-bin"); do
    echo "PID: $pid"
    echo "  State: $(awk '/State:/ {print $2 " " $3}' /proc/$pid/status)"
    echo "  VmRSS: $(awk '/VmRSS:/ {print $2 $3}' /proc/$pid/status)"
    echo "  Threads: $(awk '/Threads:/ {print $2}' /proc/$pid/status)"
    echo "  FDs: $(ls /proc/$pid/fd/ 2>/dev/null | wc -l)"
    echo ""
done

# 8. Network connections
echo "--- Network Connections ---"
ss -tlnp | grep -E "(8069|8070|8071|8072|5432)"

# 9. Cgroup info (systemd resource limits)
echo ""
echo "--- Cgroup Resource Usage ---"
systemctl show odoo --property=MemoryCurrent,MemoryMax,CPUUsageNSec,TasksCurrent

echo ""
echo "Analysis complete. Output saved to $OUTPUT_DIR"
```

### 7. Deployment Ansible Playbook

yaml

```yaml
# odoo-deployment.yml
---
- name: Deploy Odoo Production Server
  hosts: odoo_servers
  become: yes
  vars:
    odoo_version: "16.0"
    odoo_user: "odoo"
    odoo_home: "/opt/odoo"
    odoo_port: 8069
    workers: 4
    postgres_version: "15"

  tasks:
    # System preparation
    - name: Update system packages
      apt:
        update_cache: yes
        upgrade: dist

    - name: Install dependencies
      apt:
        name:
          - python3-pip
          - python3-venv
          - python3-dev
          - libxml2-dev
          - libxslt1-dev
          - libevent-dev
          - libsasl2-dev
          - libldap2-dev
          - libpq-dev
          - libpng-dev
          - libjpeg-dev
          - nodejs
          - npm
          - nginx
          - postgresql-{{ postgres_version }}
          - redis-server
          - git
          - htop
          - strace
          - lsof
        state: present

    # User and directories
    - name: Create odoo user
      user:
        name: "{{ odoo_user }}"
        home: "{{ odoo_home }}"
        shell: /bin/bash
        system: yes

    - name: Create required directories
      file:
        path: "{{ item }}"
        state: directory
        owner: "{{ odoo_user }}"
        group: "{{ odoo_user }}"
        mode: '0755'
      loop:
        - "{{ odoo_home }}"
        - "{{ odoo_home }}/odoo"
        - "{{ odoo_home }}/custom-addons"
        - "{{ odoo_home }}/venv"
        - "/var/log/odoo"
        - "/var/lib/odoo"
        - "/etc/odoo"

    # PostgreSQL setup
    - name: Create PostgreSQL user
      postgresql_user:
        name: "{{ odoo_user }}"
        password: "{{ vault_postgres_password }}"
        role_attr_flags: CREATEDB
      become_user: postgres

    # Odoo source
    - name: Clone Odoo repository
      git:
        repo: https://github.com/odoo/odoo.git
        dest: "{{ odoo_home }}/odoo"
        version: "{{ odoo_version }}"
        depth: 1
      become_user: "{{ odoo_user }}"

    # Python virtual environment
    - name: Create virtual environment
      pip:
        virtualenv: "{{ odoo_home }}/venv"
        virtualenv_command: python3 -m venv
        requirements: "{{ odoo_home }}/odoo/requirements.txt"
      become_user: "{{ odoo_user }}"

    # Configuration files
    - name: Deploy Odoo configuration
      template:
        src: odoo.conf.j2
        dest: /etc/odoo/odoo.conf
        owner: "{{ odoo_user }}"
        group: "{{ odoo_user }}"
        mode: '0640'

    - name: Deploy systemd service
      template:
        src: odoo.service.j2
        dest: /etc/systemd/system/odoo.service
      notify: reload systemd

    - name: Deploy Nginx configuration
      template:
        src: nginx-odoo.j2
        dest: /etc/nginx/sites-available/odoo
      notify: reload nginx

    - name: Enable Nginx site
      file:
        src: /etc/nginx/sites-available/odoo
        dest: /etc/nginx/sites-enabled/odoo
        state: link
      notify: reload nginx

    # Security
    - name: Configure firewall
      ufw:
        rule: allow
        port: "{{ item }}"
        proto: tcp
      loop:
        - "22"
        - "80"
        - "443"

    # Start services
    - name: Start and enable PostgreSQL
      service:
        name: postgresql
        state: started
        enabled: yes

    - name: Start and enable Odoo
      service:
        name: odoo
        state: started
        enabled: yes

    - name: Start and enable Nginx
      service:
        name: nginx
        state: started
        enabled: yes

  handlers:
    - name: reload systemd
      systemd:
        daemon_reload: yes

    - name: reload nginx
      service:
        name: nginx
        state: reloaded
```

---

## Key OSTEP Concepts Applied

Table

|OSTEP Chapter|Concept|Where It Appears in Odoo|
|:--|:--|:--|
|**Ch 4**|Process components (PID, PPID, UID, GID)|`systemd` manages Odoo as PID 1 child; workers have PPID = master|
|**Ch 5**|`fork()`/`exec()`/`wait()`|systemd `fork()`+`exec()`s Odoo; Odoo `fork()`s workers|
|**Ch 5**|Environment setup between fork/exec|`setenv()` in systemd service; `PATH`, `PYTHONPATH`|
|**Ch 5**|Privilege dropping|`User=odoo` in systemd; `setuid()` before exec|
|**Ch 5**|Namespace setup|`PrivateTmp=true`, `ProtectSystem=strict`|
|**Ch 6**|User mode vs kernel mode|Odoo runs user mode; syscalls trap to kernel for I/O|
|**Ch 6**|System calls (`read`, `write`, `accept`)|Every HTTP request involves `accept()`, `recv()`, `send()`|
|**Ch 6**|Timer interrupts|Scheduler switches between Odoo workers|
|**Ch 6**|Context switches|`vmstat` `cs` column; worker switching|
|**Ch 6**|Trap table|Hardware routes syscalls to kernel handlers|

---

## The Complete Request Flow (One Diagram)

plain

```plain
USER BROWSER
     │
     ▼
┌─────────────────┐
│  DNS Resolution │  ←── UDP query to 8.8.8.8 (or local resolver)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   TCP SYN       │  ←── Kernel: tcp_v4_conn_request()
│   192.168.1.100:54321 → 203.0.113.10:443
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   TLS Handshake │  ←── Nginx: ssl_certificate
│   (ECDHE + RSA) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  HTTP GET /web  │  ←── Nginx: proxy_pass to upstream
│  Host: odoo.com │
│  Cookie: sess=..│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Nginx Upstream │  ←── Round-robin to :8069-:8072
│  Load Balancer  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Odoo Worker    │  ←── accept() returns (kernel → user mode transition)
│  (PID 1235)     │      epoll_wait woke up, now recv() gets HTTP data
│  User Mode      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Werkzeug WSGI  │  ←── Parse HTTP, route to controller
│  HTTP Parser    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Odoo Framework │  ←── Session check, auth, business logic
│  Controller     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  PostgreSQL     │  ←── psycopg2.connect() → socket → kernel → TCP → :5432
│  Query          │      Another full network/kernel journey!
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  QWeb Render    │  ←── Template compilation, HTML generation
│  HTML Response  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  send()         │  ←── Kernel: copy to socket buffer, TCP transmission
│  HTTP 200 OK    │      Nginx → TLS encrypt → TCP → User browser
└─────────────────┘
```

Every arrow involves **system calls** (traps to kernel), **mode switches** (user ↔ kernel), and potentially **context switches** (timer interrupts). The OSTEP concepts are not theoretical — they are the mechanics of every request you serve.

explain in details Phase 1: Network Layer (Packet Journey) and The TCP Handshake i have studied ch2 and ch3 on book network topdown approatch

Edit

Copy

Share

I'll explain the Network Layer and TCP Handshake in detail, connecting your Top-Down Network book knowledge (Chapters 2 & 3) with the OSTEP process concepts we've studied. This bridges application-layer networking down to kernel system calls.

---

# Phase 1: Network Layer (Packet Journey) & TCP Handshake

## The Complete Stack Context

From your Top-Down book, you know the layers:

plain

```plain
┌─────────────────────────────────────────┐
│  Layer 7: Application (HTTP, DNS)       │  ←── Odoo / Werkzeug / Nginx
├─────────────────────────────────────────┤
│  Layer 4: Transport (TCP, UDP)          │  ←── Segments, ports, reliability
├─────────────────────────────────────────┤
│  Layer 3: Network (IP, ICMP)            │  ←── Packets, routing, addressing
├─────────────────────────────────────────┤
│  Layer 2: Link (Ethernet, WiFi)       │  ←── Frames, MAC addresses
├─────────────────────────────────────────┤
│  Layer 1: Physical (Cables, Radio)    │  ←── Bits on wire
└─────────────────────────────────────────┘
```

The **Network Layer (Layer 3)** is where IP operates. The **Transport Layer (Layer 4)** is where TCP operates. Together they deliver packets from host to host (IP) and process to process (TCP).

---

## The TCP Handshake: Three-Way Handshake (Top-Down Ch 3)

### What You Already Know

From your Top-Down book, TCP provides:

- **Connection-oriented**: Handshake before data transfer
    
- **Reliable**: Sequence numbers, acknowledgments, retransmissions
    
- **Flow control**: Sliding window, receiver buffer management
    
- **Congestion control**: Slow start, congestion avoidance
    

### The Handshake Sequence

plain

```plain
┌─────────────┐                              ┌─────────────┐
│   CLIENT    │                              │   SERVER    │
│ (User Browser)│                            │ (Nginx/Odoo)  │
└──────┬──────┘                              └──────┬──────┘
       │                                            │
       │  1. SYN                                  │
       │  ───────────────────────────────────────►  │
       │  seq = x (random ISN)                      │
       │                                            │
       │         ┌─────────────────────────────┐    │
       │         │  KERNEL: tcp_v4_conn_request()│    │
       │         │  • Create socket in SYN_RECV  │    │
       │         │  • Allocate sk_buff           │    │
       │         │  • Add to syn backlog queue   │    │
       │         │    (net.ipv4.tcp_max_syn_backlog)│
       │         │  • Send SYN-ACK               │    │
       │         └─────────────────────────────┘    │
       │                                            │
       │  2. SYN-ACK                                │
       │  ◄───────────────────────────────────────  │
       │  seq = y (random ISN)                      │
       │  ack = x + 1                               │
       │                                            │
       │  ┌─────────────────────────────┐           │
       │  │  KERNEL: tcp_rcv_state_process()       │
       │  │  • Validate SYN-ACK         │           │
       │  │  • Move socket to ESTABLISHED│          │
       │  │  • Send ACK                 │           │
       │  └─────────────────────────────┘           │
       │                                            │
       │  3. ACK                                    │
       │  ───────────────────────────────────────►  │
       │  seq = x + 1                               │
       │  ack = y + 1                               │
       │                                            │
       │         ┌─────────────────────────────┐    │
       │         │  KERNEL: tcp_rcv_state_process()│    │
       │         │  • Validate ACK               │    │
       │         │  • Move socket to ESTABLISHED │    │
       │         │  • Wake up accept() sleeper   │    │
       │         └─────────────────────────────┘    │
       │                                            │
       ════════════════════════════════════════════
              TCP CONNECTION ESTABLISHED
       ════════════════════════════════════════════
       │                                            │
```

### Key TCP Header Fields (Top-Down Ch 3.5)

plain

```plain
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |  ←── Layer 4
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                        Sequence Number                        |  ←── x or y
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Acknowledgment Number                      |  ←── x+1 or y+1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Data |           |U|A|P|R|S|F|                               |
| Offset| Reserved  |R|C|S|S|Y|I|            Window Size          |
|       |           |G|K|H|T|N|N|                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|           Checksum            |         Urgent Pointer        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (if any)                           |
|                             ...                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

**Flags in Handshake:**

- **SYN** = Synchronize sequence numbers
    
- **ACK** = Acknowledgment field is valid
    
- **FIN** = Finish (for closing)
    

---

## The IP Layer: Packet Journey (Top-Down Ch 4)

### What IP Does

IP provides **best-effort, connectionless, unreliable** delivery. It gets the packet from source host to destination host. No guarantees.

### IP Datagram Structure

plain

```plain
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version|  IHL  |Type of Service|          Total Length         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Identification        |Flags|      Fragment Offset    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Time to Live |    Protocol   |         Header Checksum       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                       Source IP Address                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination IP Address                     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (if IHL > 5)                       |
|                             ...                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                        Payload (TCP Segment)                  |
|                             ...                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

**Key Fields:**

- **Version**: IPv4 (4) or IPv6 (6)
    
- **IHL**: Internet Header Length (minimum 5 = 20 bytes)
    
- **TTL**: Time To Live — decremented at each router, discarded at 0
    
- **Protocol**: 6 = TCP, 17 = UDP, 1 = ICMP
    
- **Source/Destination IP**: 32-bit addresses
    

---

## The Complete Packet Journey: From Browser to Server

### Step 1: DNS Resolution (UDP, Layer 4)

Before TCP, the browser needs the server's IP address:

plain

```plain
┌─────────────┐                              ┌─────────────┐
│   CLIENT    │                              │  DNS SERVER │
│  (Browser)  │                              │  (8.8.8.8)  │
└──────┬──────┘                              └──────┬──────┘
       │                                            │
       │  UDP Query                                 │
       │  ───────────────────────────────────────►  │
       │  Source: 192.168.1.100:54321               │
       │  Dest: 8.8.8.8:53                          │
       │  Payload: "odoo.company.com? A"            │
       │                                            │
       │         ┌─────────────────────────────┐    │
       │         │  KERNEL: udp_sendmsg()      │    │
       │         │  • Create UDP socket      │    │
       │         │  • Build IP header (dst=8.8.8.8)│
       │         │  • Route lookup: default gw   │    │
       │         │  • ARP resolution: gw MAC     │    │
       │         │  • Build Ethernet frame       │    │
       │         └─────────────────────────────┘    │
       │                                            │
       │  UDP Response                              │
       │  ◄───────────────────────────────────────  │
       │  "odoo.company.com = 203.0.113.10"         │
       │                                            │
       │  ┌─────────────────────────────┐           │
       │  │  KERNEL: udp_queue_rcv_skb() │           │
       │  │  • Validate checksum        │           │
       │  │  • Match to socket          │           │
       │  │  • Wake up recvmsg()        │           │
       │  │  • Copy to user buffer        │           │
       │  └─────────────────────────────┘           │
       │                                            │
       │  Browser now knows: 203.0.113.10           │
       │                                            │
```

### Step 2: Routing Decision (Layer 3)

The kernel must decide where to send the packet:

plain

```plain
┌─────────────────────────────────────────┐
│           ROUTING TABLE                 │
├─────────────────────────────────────────┤
│  Destination      Gateway       Interface│
│  0.0.0.0/0       192.168.1.1   eth0    │  ←── Default route
│  192.168.1.0/24  0.0.0.0        eth0    │  ←── Local network
│  127.0.0.0/8     0.0.0.0        lo      │  ←── Loopback
└─────────────────────────────────────────┘

For destination 203.0.113.10:
  • No specific match
  • Use default route: 192.168.1.1 via eth0
  • Next hop: 192.168.1.1 (router/gateway)
```

### Step 3: ARP Resolution (Layer 2)

Need the MAC address of the next hop:

plain

```plain
┌─────────────────────────────────────────┐
│  ARP CACHE                              │
├─────────────────────────────────────────┤
│  IP Address       MAC Address     State   │
│  192.168.1.1      aa:bb:cc:dd:ee:ff  REACHABLE │
└─────────────────────────────────────────┘

If not in cache:
  • Broadcast ARP request: "Who has 192.168.1.1?"
  • Router responds with its MAC
  • Cache entry created (expires in ~60 seconds)
```

### Step 4: Ethernet Frame Construction (Layer 2)

plain

```plain
┌─────────────────────────────────────────┐
│         ETHERNET FRAME                  │
├─────────────────────────────────────────┤
│  Destination MAC:  aa:bb:cc:dd:ee:ff   │  ←── Router/gateway
│  Source MAC:       11:22:33:44:55:66   │  ←── Client NIC
│  EtherType:        0x0800 (IPv4)       │
├─────────────────────────────────────────┤
│         IP DATAGRAM                       │
│  Source: 192.168.1.100                  │
│  Dest:   203.0.113.10                   │
│  Protocol: 6 (TCP)                       │
│  TTL: 64                                │
├─────────────────────────────────────────┤
│         TCP SEGMENT                       │
│  Source Port: 54321                     │
│  Dest Port: 443                         │
│  Flags: SYN                             │
│  Seq: 1234567890 (ISN)                  │
└─────────────────────────────────────────┘
```

### Step 5: Physical Transmission (Layer 1)

plain

```plain
┌─────────────────────────────────────────┐
│  NIC (Network Interface Card)           │
│  • DMA: Copy frame from RAM to NIC ring  │
│    buffer                               │
│  • NIC adds preamble, SFD, CRC           │
│  • Electrical/optical signals on wire    │
│  • 1000BASE-T: 125 MBaud, 4D-PAM5       │
│  • Fiber: 850nm/1310nm laser pulses     │
└─────────────────────────────────────────┘
```

---

## The Journey Through Intermediate Routers

plain

```plain
┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐
│ CLIENT  │────►│  R1     │────►│  R2     │────►│  R3     │────► SERVER
│ 192.168 │     │  ISP    │     │  ISP    │     │  Data   │     │ 203.0.113
│ .1.100  │     │ Router  │     │ Core    │     │ Center  │     │ .10
└─────────┘     └─────────┘     └─────────┘     └─────────┘
    │               │               │               │
    │  TTL=64       │  TTL=63       │  TTL=62       │  TTL=61
    │               │               │               │
    │  Layer 2:     │  Layer 2:     │  Layer 2:     │  Layer 2:
    │  eth0→R1_MAC  │  R1→R2_MAC    │  R2→R3_MAC    │  R3→SRV_MAC
    │               │               │               │
    │  Layer 3:     │  Layer 3:     │  Layer 3:     │  Layer 3:
    │  Src:192.168.1.100│  Src:192.168.1.100│  Src:192.168.1.100│  Src:192.168.1.100
    │  Dst:203.0.113.10 │  Dst:203.0.113.10 │  Dst:203.0.113.10 │  Dst:203.0.113.10
    │               │               │               │
    │  Layer 4:     │  Layer 4:     │  Layer 4:     │  Layer 4:
    │  TCP SYN      │  TCP SYN      │  TCP SYN      │  TCP SYN
    │  Seq=x        │  Seq=x        │  Seq=x        │  Seq=x
    │               │               │               │
    └───────────────┴───────────────┴───────────────┘
    
    At each router:
    1. Receive frame (Layer 2)
    2. Validate Ethernet CRC
    3. Parse IP header (Layer 3)
    4. Decrement TTL
    5. Check checksum
    6. Look up destination in routing table
    7. Determine next hop
    8. ARP for next hop MAC (if needed)
    9. Build new Ethernet frame
    10. Transmit
```

---

## OSTEP Connection: System Calls at Each Layer

Every layer transition involves **system calls** (Chapter 6) and **process state changes**:

plain

```plain
USER SPACE (Browser - Odoo Application)
═══════════════════════════════════════════════════════════════
    │
    │  getaddrinfo("odoo.company.com", "443", ...)  ←── DNS
    │     │
    │     └──► socket(AF_INET, SOCK_DGRAM, 0)      ←── UDP socket
    │          connect() to 8.8.8.8:53
    │          sendto() query
    │          recvfrom() response
    │          close()
    │
    │  socket(AF_INET, SOCK_STREAM, 0)             ←── TCP socket
    │     │
    │     └──► connect(203.0.113.10, 443)          ←── THIS TRIGGERS SYN
    │          │
    │          └──► KERNEL: tcp_v4_connect()
    │               • Create inet_sock
    │               • Set state: TCP_SYN_SENT
    │               • Build SYN segment
    │               • ip_queue_xmit() → IP layer
    │               • Add to retransmit queue
    │               • Start retransmit timer
    │
    │          poll()/select() or blocking wait
    │          │
    │          └──► Process SLEEPING (S state)
    │               Waiting for SYN-ACK
    │
    │          ←─── SYN-ACK arrives
    │          │
    │          └──► Kernel: tcp_rcv_state_process()
    │               • Validate SYN-ACK
    │               • State: TCP_ESTABLISHED
    │               • Wake up process (return from sleep)
    │               • send ACK (automatic, kernel handles)
    │
    │          connect() returns 0 (success)
    │
    │  send() HTTP request
    │  recv() HTTP response
    │  close() or shutdown()

KERNEL SPACE (TCP/IP Stack)
═══════════════════════════════════════════════════════════════
    │
    ├── TCP Layer (net/ipv4/tcp_ipv4.c)
    │   ├── tcp_v4_connect()     ←── Active open (client)
    │   ├── tcp_v4_do_rcv()      ←── Packet received
    │   ├── tcp_rcv_state_process() ←── State machine
    │   ├── tcp_transmit_skb()   ←── Send segment
    │   └── tcp_retransmit_timer() ←── Retransmission
    │
    ├── IP Layer (net/ipv4/ip_output.c)
    │   ├── ip_queue_xmit()      ←── Queue for transmission
    │   ├── ip_route_output_flow() ←── Routing lookup
    │   ├── ip_output()          ←── Build IP header
    │   └── ip_finish_output()   ←── Fragmentation, checksum
    │
    ├── Link Layer (net/ethernet/eth.c)
    │   ├── dev_queue_xmit()     ←── Queue to NIC
    │   ├── eth_header()         ←── Build Ethernet header
    │   └── neigh_resolve_output() ←── ARP resolution
    │
    └── NIC Driver (drivers/net/ethernet/intel/e1000e/)
        ├── e1000e_xmit_frame()   ←── DMA to ring buffer
        └── e1000e_poll()       ←── NAPI receive polling

HARDWARE (NIC)
═══════════════════════════════════════════════════════════════
    │
    ├── Transmit
    │   └── DMA from RAM → NIC internal memory
    │       → Serializer → PHY → Cable/Fiber
    │
    └── Receive
        └── Cable/Fiber → PHY → Deserializer
            → DMA to RAM (ring buffer)
            → MSI-X interrupt → CPU wakes
            → NAPI poll → softirq processing
```

---

## The Complete State Machine (TCP)

From Top-Down Ch 3.5, the TCP states:

plain

```plain
                              +--------+
                    主动打开    | CLOSED |    被动打开
                   (active open) +--------+  (passive open)
                              /          \
                         send SYN        listen()
                            /              \
                           ▼                ▼
                    +-----------+      +-----------+
              +--->| SYN_SENT  |      |  LISTEN   |
              |    +-----------+      +-----------+
              |         | 收到SYN-ACK        | 收到SYN
              |         | send ACK            | send SYN-ACK
              |         ▼                     ▼
              |    +-----------+         +-----------+
              +----| ESTABLISHED |<-------| SYN_RCVD  |
                   +-----------+         +-----------+
                        | 收到FIN                | 收到ACK
                        | send ACK               ▼
                        ▼                   +-----------+
                   +-----------+            | ESTABLISHED |
                   |FIN_WAIT_1 |            +-----------+
                   +-----------+                 |
                        | 收到FIN-ACK              | 收到FIN
                        | (simultaneous close)     | send ACK
                        ▼                          ▼
                   +-----------+              +-----------+
                   |FIN_WAIT_2 |              | CLOSE_WAIT|
                   +-----------+              +-----------+
                        | 收到FIN                  |
                        | send ACK                  | close()
                        ▼                          ▼
                   +-----------+              +-----------+
                   |  TIME_WAIT |              | LAST_ACK  |
                   +-----------+              +-----------+
                        | 2MSL timeout             | 收到ACK
                        |                          ▼
                        ▼                     +--------+
                   +--------+                 | CLOSED |
                   | CLOSED |                 +--------+
                   +--------+

Client Side:                    Server Side:
CLOSED → SYN_SENT → ESTABLISHED    LISTEN → SYN_RCVD → ESTABLISHED
ESTABLISHED → FIN_WAIT_1 → FIN_WAIT_2 → TIME_WAIT → CLOSED
                                    ESTABLISHED → CLOSE_WAIT → LAST_ACK → CLOSED
```

---

## Practical Commands to Observe This

bash

```bash
# 1. Watch TCP connections in real-time
watch -n 1 'ss -tan state established "( dport = :443 or sport = :443 )"'

# 2. See TCP state machine in action
ss -tan | awk '{print $1}' | sort | uniq -c | sort -rn

# 3. Trace TCP state transitions for a specific process
strace -e trace=network -p $(pgrep -f "nginx" | head -1)

# 4. Monitor kernel TCP events
cat /proc/net/tcp

# 5. See retransmissions (indicate packet loss)
netstat -s | grep -i retrans

# 6. TCP congestion window (advanced)
ss -ti | grep -E "(cwnd|ssthresh|rtt)"

# 7. Watch packets at Layer 3 (IP)
tcpdump -i eth0 -n 'tcp port 443' -c 20

# 8. Watch full handshake with sequence numbers
tcpdump -i eth0 -n 'tcp port 443' -S -c 10

# 9. Check routing table
ip route show
ip route get 203.0.113.10

# 10. Check ARP cache
ip neigh show

# 11. See interface statistics (Layer 1/2)
ethtool -S eth0
ip -s link show eth0

# 12. Kernel TCP parameters
sysctl -a | grep tcp | grep -E "(syn_backlog|max_syn_backlog|keepalive)"

# 13. Connection tracking (NAT/firewall)
conntrack -L | grep 443 | head -20

# 14. Socket buffer sizes
cat /proc/sys/net/core/rmem_max
cat /proc/sys/net/core/wmem_max
cat /proc/sys/net/ipv4/tcp_rmem
cat /proc/sys/net/ipv4/tcp_wmem
```

---

## Key sysctl Parameters (Production Tuning)

bash

```bash
# /etc/sysctl.d/99-odoo-tcp.conf

# SYN flood protection (Top-Down Ch 3.9 - DoS attacks)
net.ipv4.tcp_max_syn_backlog = 65536
net.ipv4.tcp_syncookies = 1

# Connection reuse (TIME_WAIT reduction)
net.ipv4.tcp_tw_reuse = 1
net.ipv4.tcp_fin_timeout = 30

# Keepalive for detecting dead connections
net.ipv4.tcp_keepalive_time = 600
net.ipv4.tcp_keepalive_intvl = 30
net.ipv4.tcp_keepalive_probes = 3

# Window scaling (Top-Down Ch 3.5 - Flow Control)
net.ipv4.tcp_window_scaling = 1
net.core.rmem_max = 16777216
net.core.wmem_max = 16777216
net.ipv4.tcp_rmem = 4096 87380 16777216
net.ipv4.tcp_wmem = 4096 65536 16777216

# Congestion control (Top-Down Ch 3.7)
net.ipv4.tcp_congestion_control = bbr

# Connection tracking (for NAT/firewall)
net.netfilter.nf_conntrack_max = 2000000

# Local port range for outbound connections
net.ipv4.ip_local_port_range = 1024 65535
```

---

## Summary: Connecting Top-Down to OSTEP

Table

|Top-Down Concept|OSTEP Equivalent|What You See in Production|
|:--|:--|:--|
|**TCP Handshake** (Ch 3)|`connect()` syscall → `tcp_v4_connect()`|`ss -tan`, `strace -e network`|
|**TCP State Machine** (Ch 3.5)|Process sleeps in `S` state, woken by interrupt|`cat /proc/<pid>/status`, `ss -tan`|
|**IP Datagram** (Ch 4)|`ip_queue_xmit()`, routing table lookup|`ip route`, `tcpdump -n`|
|**ARP** (Ch 5)|`neigh_resolve_output()`|`ip neigh show`|
|**Ethernet Frame** (Ch 5/6)|`dev_queue_xmit()`, NIC DMA|`ethtool -S`, `ip -s link`|
|**Reliable Transfer** (Ch 3.4)|Kernel retransmit timer, ACK processing|`netstat -s|grep retrans`|
|**Flow Control** (Ch 3.5)|`rwnd` in TCP header, socket buffer sizes|`ss -ti`, `/proc/sys/net/...`|
|**Congestion Control** (Ch 3.7)|`cwnd`, `ssthresh`, congestion algorithm|`ss -ti`, `sysctl tcp_congestion_control`|

Every packet your browser sends triggers a **system call trap** (OSTEP Ch 6), transitions the process through **kernel mode**, and may cause a **context switch** if the data isn't immediately available. The network layer is where the OS kernel's process management and the network stack's protocol implementation meet.