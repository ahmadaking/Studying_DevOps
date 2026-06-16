




```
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