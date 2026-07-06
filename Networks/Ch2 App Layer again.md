# Section 2.1: Principles of Network Applications

---

## 2.1.1 Network Application Architectures

### Client-Server Architecture

plain

```plain
┌─────────────────────────────────────────┐
│           CLIENT-SERVER                 │
│                                         │
│    ┌─────────┐         ┌─────────┐     │
│    │ Client 1│◄───────►│         │     │
│    │ (Browser)│        │         │     │
│    └─────────┘         │  Server │     │
│    ┌─────────┐         │ (Always │     │
│    │ Client 2│◄───────►│  on)    │     │
│    │ (Browser)│        │         │     │
│    └─────────┘         │         │     │
│    ┌─────────┐         │         │     │
│    │ Client N│◄───────►│         │     │
│    │ (Browser)│        │         │     │
│    └─────────┘         └─────────┘     │
│                                         │
│  • Server: Always-on, fixed IP          │
│  • Clients: Communicate only with server│
│  • Server handles all requests          │
│  • Examples: Web (HTTP), FTP, Email     │
└─────────────────────────────────────────┘
```

**Key characteristics:**

- **Server**: Always-on host, permanent IP address, data centers for scaling
    
- **Clients**: Communicate with server, may be intermittently connected, dynamic IPs
    
- **No direct client-to-client communication**
    

> **DevOps relevance:** Odoo, Nginx, PostgreSQL, and most production services follow this model. You manage the server side: uptime, scaling, load balancing. The server must be always-on, so you configure systemd for auto-restart, monitor health checks, and plan for high availability. When a client can't connect, your first check is: Is the server process running? (`systemctl status odoo`, `ss -tan | grep :8069`)

---

### P2P (Peer-to-Peer) Architecture

plain

```plain
┌─────────────────────────────────────────┐
│              P2P ARCHITECTURE           │
│                                         │
│    ┌─────────┐         ┌─────────┐     │
│    │ Peer 1  │◄───────►│ Peer 2  │     │
│    │ (Alice) │◄───────►│ (Bob)   │     │
│    │         │◄───────►│         │     │
│    └────┬────┘         └────┬────┘     │
│         │                   │          │
│         └───────┬───────────┘          │
│                 │                      │
│            ┌────┴────┐                 │
│            │  Peer 3 │                 │
│            │ (Carol) │                 │
│            │         │                 │
│            └────┬────┘                 │
│                 │                      │
│    • No always-on server               │
│    • Arbitrary end systems communicate   │
│    • Peers request service from others   │
│    • Self-scalability: new peers add capacity│
│    • Examples: BitTorrent, Skype, Blockchain│
└─────────────────────────────────────────┘
```

**Key characteristics:**

- **No always-on server**
    
- **Arbitrary end systems directly communicate**
    
- **Peers are both clients and servers** (request service and provide service)
    
- **Self-scalability**: Each new peer adds capacity by sharing files
    
- **Challenges**: Peers are intermittently connected, change IP addresses
    

> **DevOps relevance:** You may not run P2P apps daily, but understanding this helps with distributed systems. **`Kubernetes`** uses **`etcd`** (a P2P-like consensus cluster). **`Blockchain nodes`** are P2P. When designing microservices, some patterns (service mesh, gossip protocols) borrow from P2P concepts. The key lesson: P2P scales horizontally without a central bottleneck, but consistency and discovery are harder to manage.

---

## 2.1.2 Processes Communicating

### The Process Concept

> **A process is a program running within an end system.**

This connects directly to your OSTEP knowledge (Chapters 4-6):

plain

```plain
┌─────────────────────────────────────────┐
│         END SYSTEM (Host)               │
│                                         │
│  ┌─────────────┐   ┌─────────────┐      │
│  │  Process A  │   │  Process B  │      │
│  │  (Browser)  │   │  (Odoo App) │      │
│  │             │   │             │    │
│  │  PID: 1234  │   │  PID: 5678  │    │
│  │  User Mode  │   │  User Mode  │    │
│  │             │   │             │    │
│  │  Needs to   │   │  Needs to   │    │
│  │  send data  │   │  receive    │    │
│  │  to Process │   │  from       │    │
│  │  B on       │   │  Process A  │    │
│  │  another    │   │  on another │    │
│  │  host       │   │  host       │    │
│  └──────┬──────┘   └──────┬──────┘    │
│         │                 │            │
│         └───────┬─────────┘            │
│                 │                      │
│            ┌────┴────┐                 │
│            │ KERNEL  │                 │
│            │ (TCP/IP │                 │
│            │ Stack)  │                 │
│            └─────────┘                 │
│                                         │
│  Two processes communicate by sending   │
│  messages to each other through the     │
│  network. They use SOCKETS.             │
└─────────────────────────────────────────┘
```

> **DevOps relevance:** Every network application is a process. When you troubleshoot "the website is down," you're really asking: 
> - Is the Odoo process running? 
> - Is it listening on the right port? 
> - Is it blocked in kernel mode (D state)? You use `ps`, `ss`, `lsof`, and `/proc/<pid>/` to inspect these processes. 
> Understanding that a web server is just a process with a socket helps you debug connection issues at the right layer.

---

### Client and Server Processes

Table

|Role|Definition|Example|
|:--|:--|:--|
|**Client process**|Process that initiates the communication|Browser requesting a web page|
|**Server process**|Process that waits to be contacted|Web server waiting for HTTP requests|

> **In P2P, a process can be both client and server.**

> **DevOps relevance:** In microservices, a service is both client and server. 
> Your Odoo app is a server to browsers but a client to PostgreSQL and Redis. 
> When debugging, you must identify which side of a connection is failing. 
> 	- Is Odoo not accepting connections (server problem)? 
> 	- Or is Odoo unable to connect to PostgreSQL (client problem)? 
> **`ss -tan`** shows both listening (server) and established (client) connections.

---

### The Socket: Interface Between Application and Network

plain

```plain
┌─────────────────────────────────────────────────────────────┐
│                    THE SOCKET CONCEPT                         │
└─────────────────────────────────────────────────────────────┘

        APPLICATION LAYER (Your Code)
        ═══════════════════════════════
              │
              │  "Send this HTTP request"
              ▼
        ┌─────────────┐
        │   SOCKET    │  ←── Application Programming Interface (API)
        │  (Door)     │      between application and transport layer
        │             │
        │  • Created by application
        │  • Controlled by application
        │  • But transport layer inside OS
        │    controls what happens on
        │    network side
        └──────┬──────┘
               │
        TRANSPORT LAYER (OS Kernel)
        ═══════════════════════════════
               │
               ├──► TCP: Reliable, connection-oriented
               │    • Connection setup (handshake)
               │    • In-order delivery
               │    • Congestion/flow control
               │
               └──► UDP: Unreliable, connectionless
                    • No setup
                    • No guarantees
                    • Fast, minimal overhead

        NETWORK LAYER (IP)
        ═══════════════════════════════
               │
               └──► IP: Best-effort delivery, host-to-host
```

**The socket is the API between application and network.** You control what goes in, but the OS controls how it gets there.

> **DevOps relevance:** Sockets are your primary debugging interface.
> 	- **`ss -tan`** shows all TCP sockets.
> 	- **`lsof -i :8069`** shows which process owns a socket. 
> 	- Socket buffer sizes (`/proc/sys/net/core/rmem_max`, `wmem_max`) directly impact performance. 
> 	- When a service is "slow," check if sockets are piling up in **`SYN-RECV`** or **`TIME-WAIT`** states. 
> look to : ![[Studying_DevOps/Networks/network related reads#[3] The Problem Socket State Bottlenecks|network related reads]]. **In containers**, socket exhaustion (too many connections in `TIME_WAIT`) is a common production issue fixed with `net.ipv4.tcp_tw_reuse`.
> look into:
> ![[Studying_DevOps/Networks/network related reads#[3] Socket Exhaustion in Containers Why `TIME_WAIT` Is Worse|network related reads]]

---

## 2.1.3 Addressing Processes

### How to Identify a Receiving Process?

Two pieces of information needed:

Table

|Information|What It Identifies|Example|
|:--|:--|:--|
|**IP Address**|Which host (end system)|`203.0.113.10`|
|**Port Number**|Which specific process on that host|`80` (HTTP), `443` (HTTPS), `8069` (Odoo)|

plain

```plain
┌─────────────────────────────────────────┐
│         ADDRESSING A PROCESS            │
│                                         │
│  To send a letter, you need:              │
│  • Street address (IP Address)          │
│  • Apartment number (Port Number)         │
│                                         │
│  Full address: 203.0.113.10:443         │
│                │           │              │
│                │           └── Port 443  │
│                │               (HTTPS)    │
│                │                           │
│                └── IP Address             │
│                    (The building)           │
│                                         │
│  Well-known ports (0-1023):             │
│  • 20,21: FTP                            │
│  • 22: SSH                               │
│  • 25: SMTP (email)                      │
│  • 53: DNS                               │
│  • 80: HTTP                              │
│  • 443: HTTPS                            │
│  • 5432: PostgreSQL                     │
│  • 8069,8072: Odoo (HTTP/Longpolling)    │
│                                         │
│  Registered ports (1024-49151):         │
│  • Assigned by IANA for specific services│
│                                         │
│  Dynamic/Private ports (49152-65535):   │
│  • Ephemeral ports for client connections│
└─────────────────────────────────────────┘
```

> **DevOps relevance:** Every connection issue is an addressing issue.
> 	- **`Connection refused`** means the IP is reachable but nothing listens on that port.
> 	- **`No route to host`** means the IP is unreachable. 
> 	- In Kubernetes, Services abstract IP:Port pairs.
> 	- In Docker, port mapping (`-p 8080:8069`) is address translation. 
> 	- Firewall rules (`iptables`, `ufw`, `security groups`) operate on IP:Port. 
> Load balancers distribute traffic based on IP:Port. When Odoo can't connect to PostgreSQL, verify `db_host` and `db_port` in `odoo.conf` — it's an addressing problem.

---

## 2.1.4 Transport Services Available to Applications

The book asks: What transport-layer services does an application need?

### Four Dimensions of Transport Services

Table

|Dimension|Question|TCP Answer|UDP Answer|
|:--|:--|:--|:--|
|**Reliable Data Transfer**|Can bits get corrupted or lost?|Yes, guaranteed|No, best-effort|
|**Throughput**|Minimum guaranteed rate?|No guarantee|No guarantee|
|**Timing**|Timing guarantees?|No guarantee|No guarantee|
|**Security**|Encryption/authentication?|TLS/SSL on top|DTLS on top|

يطرح الكتاب سؤالاً جوهرياً: **ما هي الخدمات التي يحتاجها تطبيقك من طبقة النقل (Transport Layer) لكي يعمل بشكل صحيح؟**

لقياس وتحديد هذه الاحتياجات، يعتمد مهندسو الشبكات على **أربعة أبعاد رئيسية**:

1. **نقل البيانات الموثوق (Reliable Data Transfer):** هل يستطيع تطبيقك تحمل فقدان أو تلف أي جزء من البيانات (Bits) أثناء السفر؟
    
2. **الإنتاجية (Throughput):** هل يحتاج تطبيقك إلى "حد أدنى" ومضمون من السرعة لكي يعمل؟ _(ملاحظة: المرونة "Elastic" تعني أن التطبيق سيستفيد من أي سرعة متاحة، سواء كانت عالية أو منخفضة)._
    
3. **التوقيت (Timing):** هل التطبيق حساس للوقت ويتطلب تسليم البيانات في أجزاء من الثانية (دون تأخير)؟
    
4. **الأمان (Security):** هل يتطلب التطبيق تشفير البيانات وحمايتها من التجسس؟


### Application Requirements

Table

|Application|Data Loss|Throughput|Timing|Transport Protocol|
|:--|:--|:--|:--|:--|
|File transfer (FTP)|No loss|Elastic|No|TCP|
|Web (HTTP/HTTPS)|No loss|Elastic|No|TCP|
|Email (SMTP)|No loss|Elastic|No|TCP|
|DNS|No loss|Elastic|No|UDP (or TCP for large)|
|Streaming video|Loss-tolerant|Audio: few kbps-1Mbps, Video: 10Mbps|Yes, 100s ms|TCP or UDP|
|Internet telephony|Loss-tolerant|Audio: few kbps-1Mbps|Yes, 100s ms|UDP (typically)|
|Online games|Loss-tolerant|few kbps-10kbps|Yes, 100s ms|UDP|
|Financial trading|No loss|Elastic|Yes, very low|TCP + kernel bypass|

> **Elastic**: Application can make use of whatever throughput is available.

> **DevOps relevance:** When you choose a protocol or troubleshoot performance, refer to this table. Odoo uses TCP because it needs reliable data transfer (no corrupted HTTP requests). But TCP's congestion control can cause latency spikes under packet loss. For real-time features (WebRTC, live dashboards), you might need UDP-based protocols. When users complain "Odoo is slow," check if it's TCP congestion (high retransmits) or application-level slowness. **`ss -ti`** shows TCP internals like **cwnd** and **`rtt`** that reveal transport-layer health.
### أهمية هذا الكلام في عالم الـ DevOps والعملي

إذا كنت تدير أنظمة مثل **Odoo** (نظام إدارة موارد المؤسسات)، فإليك كيف تفكر كمهندس:

- **لماذا Odoo يستخدم TCP؟** لأنه لا يمكنه تحمل ضياع حرف واحد في طلب HTTP (تخيل حدوث خطأ في حفظ بيانات فاتورة مالية!). لذا، الموثوقية (Reliability) أهم من السرعة الفائقة.
    
- **مشكلة TCP الشائعة:** ميزة TCP الأساسية هي "التحكم في الازدحام" (Congestion Control). لكن، إذا حدث فقدان بسيط للحزم، يقوم TCP بإعادة إرسالها فوراً، مما يسبب "ارتفاعاً مفاجئاً في زمن التأخير" (Latency Spikes).
    
- **أدواتك للمراقبة:** * عندما يشتكي مستخدم أن النظام بطيء، استخدم `ss -ti` على السيرفر.
    
    - هذا الأمر يظهر لك `cwnd` (حجم النافذة) و `rtt` (زمن الرحلة). إذا كانت الـ retransmits (إعادة الإرسال) عالية، فهذا يعني أن مشكلة البطء في "طبقة النقل" (الشبكة مزدحمة)، وليست في "كود التطبيق".
        
- **الخلاصة:** إذا كان تطبيقك يحتاج "الوقت الحقيقي" (مثل لوحات بيانات حية أو WebRTC)، انتقل إلى UDP. إذا كان تطبيقك يحتاج "دقة البيانات"، التزم بـ TCP وراقب صحته عبر أدوات نظام التشغيل.

---

## 2.1.5 Transport Services Provided by the Internet

### TCP Services

plain

```plain
┌─────────────────────────────────────────┐
│              TCP SERVICES               │
│                                         │
│  1. CONNECTION-ORIENTED                 │
│     • Handshake before data exchange    │
│     • Setup state in client and server  │
│                                         │
│  2. RELIABLE DATA TRANSFER              │
│     • Guaranteed delivery               │
│     • No corruption                     │
│     • No duplication                    │
│     • In-order delivery                 │
│                                         │
│  3. FLOW CONTROL                        │
│     • Sender won't overwhelm receiver   │
│     • Receiver buffer management        │
│                                         │
│  4. CONGESTION CONTROL                  │
│     • Sender throttles when network busy│
│     • Fair sharing among connections    │
│                                         │
│  NOT PROVIDED:                          │
│  • Timing guarantees                    │
│  • Throughput guarantees                │
│  • Security (encryption)                │
│    → TLS/SSL adds this on top           │
└─────────────────────────────────────────┘
```

**المميزات الأساسية:**

- **مبني على الاتصال (Connection-Oriented):** يقوم بعملية "مصافحة" (Handshake) بين العميل والسيرفر لتأسيس الاتصال قبل إرسال أي بيانات.
    
- **نقل بيانات موثوق (Reliable Data Transfer):** يضمن وصول البيانات بدون تلف، بدون تكرار، وبنفس الترتيب الذي أُرسلت به.
    
- **التحكم في التدفق (Flow Control):** يضمن أن المُرسل السريع لن يغرق المُستقبل البطيء ببيانات لا يستطيع معالجتها (إدارة ذاكرة التخزين المؤقت - Buffer).
    
- **التحكم في الازدحام (Congestion Control):** يُبطئ المُرسل من سرعته عندما يكتشف أن الشبكة مزدحمة، مما يضمن مشاركة عادلة للشبكة بين جميع الاتصالات.

**ما لا يوفره TCP:**

- لا يضمن وقت وصول محدد (Timing).
    
- لا يضمن حد أدنى لسرعة النقل (Throughput).
    
- لا يوفر الحماية أو التشفير (يُضاف ذلك لاحقاً عبر TLS).
- 

> **DevOps relevance:** TCP's reliability comes at a cost. The three-way handshake **adds latency** (especially for HTTPS with TLS handshake on top). In production, you enable TCP Fast Open (`net.ipv4.tcp_fastopen`) to reduce this. TCP keepalive (`tcp_keepalive_time`) detects dead connections so your Odoo workers don't hang forever. Flow control prevents a fast sender (browser uploading a large file) from overwhelming a slow receiver (Odoo processing it). Congestion control means TCP backs off during network congestion — this is why `iperf` shows lower throughput on lossy networks. You tune these with `sysctl`.

---

### UDP Services

plain

```plain
┌─────────────────────────────────────────┐
│              UDP SERVICES               │
│                                         │
│  1. CONNECTIONLESS                      │
│     • No handshake                      │
│     • No setup state                    │
│     • Send immediately                  │
│                                         │
│  2. UNRELIABLE DATA TRANSFER            │
│     • No delivery guarantee             │
│     • No order guarantee                │
│     • No congestion control             │
│     • No flow control                   │
│                                         │
│  ADVANTAGES:                            │
│  • Faster (no setup delay)              │
│  • Finer application control            │
│    (you decide when to send,            │
│     what to retransmit)                 │
│  • No head-of-line blocking             │
│                                         │
│  TYPICAL USES:                          │
│  • DNS queries                          │
│  • Streaming media                      │
│  • Online games                         │
│  • IoT sensors                          │
│  • QUIC (HTTP/3)                        │
└─────────────────────────────────────────┘
```

بروتوكول UDP هو عكس TCP؛ فهو يركز على السرعة القصوى متخلياً عن الموثوقية.

**المميزات الأساسية:**

- **بدون اتصال (Connectionless):** لا توجد مصافحة، يُرسل البيانات فوراً.
    
- **نقل غير موثوق:** لا يضمن وصول البيانات، ولا ترتيبها، ولا يحتوي على آليات للتحكم في التدفق أو الازدحام.
    

**المزايا والاستخدامات:**

- **أسرع بكثير:** لعدم وجود تأخير التأسيس.
    
- يمنح التطبيق تحكماً أكبر متى يرسل وماذا يعيد إرساله.
    
- **الاستخدامات الشائعة:** استعلامات DNS، البث المباشر (الفيديو/الصوت)، الألعاب عبر الإنترنت، أجهزة إنترنت الأشياء (IoT)، والجيل الجديد من الويب QUIC (HTTP/3).

> **DevOps relevance:** UDP is the foundation of modern high-performance protocols. DNS uses UDP for fast queries (falls back to TCP for large responses). HTTP/3 uses QUIC, which is UDP-based, to eliminate TCP head-of-line blocking. In microservices, some service meshes use UDP for health checks. But UDP's lack of congestion control means a misbehaving UDP app can flood the network — this is why DDoS amplification attacks often use UDP (DNS, NTP). When you see high UDP traffic, investigate if it's legitimate or an attack.

---

### TLS/SSL: Security on Top of TCP

plain

```plain
┌─────────────────────────────────────────┐
│           TLS/SSL LAYER                 │
│                                         │
│  Application (HTTP)                     │
│       │                                 │
│       ▼                                 │
│  TLS/SSL (Encryption + Authentication)  │
│       │                                 │
│       ▼                                 │
│  TCP (Reliable transport)               │
│       │                                 │
│       ▼                                 │
│  IP (Host-to-host delivery)             │
│                                         │
│  HTTPS = HTTP over TLS over TCP         │
│                                         │
│  What TLS provides:                     │
│  • Encryption: Data unreadable to       │
│    eavesdroppers                        │
│  • Data integrity: Data not modified      │
│    in transit                           │
│  • Authentication: Verify server          │
│    identity (and optionally client)      │
│                                         │
│  TLS Handshake (simplified):            │
│  1. Client Hello (cipher suites)        │
│  2. Server Hello + Certificate          │
│  3. Key exchange (Diffie-Hellman)       │
│  4. Encrypted application data          │
└─────────────────────────────────────────┘
```

بما أن TCP لا يشفر البيانات، تضاف طبقة TLS بين التطبيق (مثل HTTP) والـ TCP لإنشاء HTTPS.

**ترتيب الطبقات:**

1. التطبيق (HTTP)
    
2. **TLS/SSL (للتشفير والمصادقة)**
    
3. النقل (TCP للموثوقية)
    
4. الشبكة (IP لتوصيل الأجهزة)
    

**ماذا يوفر TLS؟**

- **التشفير (Encryption):** البيانات غير مقروءة للمتطفلين.
    
- **سلامة البيانات (Integrity):** ضمان عدم تعديل البيانات في الطريق.
    
- **المصادقة (Authentication):** التحقق من هوية السيرفر (عن طريق الشهادات).


> **DevOps relevance:** TLS is non-negotiable in production. 
> 	- You manage certificates (Let's Encrypt, cert-manager in K8s), 
> 	- configure cipher suites (disable weak ones like RC4, 3DES), 
> 	- and monitor certificate expiry. 
> TLS adds CPU overhead (handshake and encryption), so you may offload it to Nginx or a load balancer. In Odoo, `proxy_mode = True` tells Odoo to trust `X-Forwarded-Proto` from Nginx, which handles TLS termination. TLS 1.3 reduces handshake latency — ensure your Nginx/OpenSSL supports it. Certificate pinning, HSTS headers, and OCSP stapling are production hardening measures you implement at this layer.

---

## Summary Table: Section 2.1

Table

|Subsection|Key Concept|DevOps Relevance|
|:--|:--|:--|
|**2.1.1 Architectures**|Client-Server vs. P2P|Odoo is client-server; know when to use each|
|**2.1.2 Processes**|Programs running on hosts|Connects to OSTEP process concepts|
|**2.1.2 Sockets**|API between app and network|You configure socket options in production|
|**2.1.3 Addressing**|IP + Port identifies process|Firewall rules, service discovery, load balancing|
|**2.1.4 Transport Services**|What apps need vs. what network provides|Choose TCP/UDP based on requirements|
|**2.1.5 Internet Transport**|TCP (reliable) vs. UDP (fast)|Odoo uses TCP; DNS uses UDP; know the tradeoffs|

---

## Practical Commands to See These Concepts

bash

```bash
# 1. See client-server in action (Odoo)
ss -tan | grep -E "(State|8069|443)"

# 2. See processes and their sockets
ss -tanp | grep odoo

# 3. See well-known ports
cat /etc/services | grep -E "^(http|https|ssh|ftp|smtp|dns|postgres|odoo)"

# 4. See socket details for a process
cat /proc/$(pgrep -f "odoo-bin" | head -1)/net/tcp

# 5. See ephemeral ports in use
ss -tan | awk '{print $4}' | cut -d: -f2 | sort -n | uniq -c | tail

# 6. Check TLS/SSL on a connection
openssl s_client -connect odoo.company.com:443 -servername odoo.company.com </dev/null

# 7. See TCP socket options
cat /proc/sys/net/ipv4/tcp_* | head -20

# 8. Monitor socket buffer sizes
ss -tim | grep -E "(skmem|rcv_space|snd_wnd)"

# 9. See UDP sockets (DNS typically)
ss -uan | grep :53

# 10. Check TLS version in use
nmap --script ssl-enum-ciphers -p 443 odoo.company.com
```

---

## The One-Liner Summary

> **Section 2.1 establishes the foundation: Applications are processes that communicate through sockets. Sockets need addresses (IP + Port). The transport layer (TCP/UDP) provides services that applications need. TCP gives reliability at the cost of speed. UDP gives speed at the cost of reliability. TLS adds security on top of TCP. Every design decision in networking starts here.**

يؤسس هذا القسم للقاعدة الأساسية في الشبكات: التطبيقات هي **عمليات (Processes)** تتواصل عبر **منافذ (Sockets)**. هذه المنافذ تحتاج إلى **عناوين (IP + Port)**. طبقة النقل توفر الخدمات التي يحتاجها التطبيق: إما الموثوقية العالية على حساب السرعة (**TCP**)، أو السرعة العالية على حساب الموثوقية (**UDP**). وتأتي طبقة **TLS** لتضيف الأمان فوق TCP. كل قرار هندسي في الشبكات يبدأ من فهم هذه الأساسيات.


----
----

# Section 2.1: The Web and HTTP

## 2.1.1 Overview of HTTP
## 2.1.2 Non-Persistent and Persistent Connections
## 2.1.3 HTTP Message Format
## 2.1.4  User-Server Interaction: Cookies
## 2.1.5 Web Caching
## 2.1.6 HTTP/2


