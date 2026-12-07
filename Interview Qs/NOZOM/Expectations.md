بص يا أحمد، أنا شايف إن وليد أصبح مرشحًا منطقيًا جدًا إنه يكون الشخص اللي يعمل معاك الـ Technical Interview، خصوصًا إنه Senior DevOps Engineer في نفس الشركة، والوظيفة اللي الـ HR تواصلت معاك بشأنها DevOps Engineer.

لكن لسه مفيش دليل إنه المسؤول عن المقابلات أو إنه هيكون مديرك المباشر.

خلينا نفترض إنه هو اللي هيعمل معاك المقابلة، ونبني تصورًا بناءً على:

1. خبرته المهنية.
    
2. الموضوعات اللي بينشر عنها.
    
3. الأدوات اللي ظهر إنه استخدمها.
    
4. خبرتك الحالية والوظيفة اللي بتقدم عليها.
    

# **1. شكل المقابلة المتوقع**

توقعي إنها تكون مقابلة عملية Technical Discussion أكثر من كونها امتحان نظري.

يعني ممكن يسألك:

- إزاي بتشخّص مشكلة في Linux Server؟
    
- إزاي بتعمل Deployment لتطبيق باستخدام Docker؟
    
- إزاي بتبني CI/CD Pipeline؟
    
- إزاي بتراقب التطبيقات والسيرفرات؟
    
- إيه اللي يحصل لو Container وقع؟
    
- إزاي تتعامل مع مشكلة في Production؟
    

وممكن يديك سيناريو ويطلب منك تفكر بصوت مرتفع وتشرح خطوات التشخيص.

# **2. الموضوعات اللي أتوقع يسألك فيها**

رتبتها بناءً على تداخل خبرته الظاهرة مع طبيعة وظيفة DevOps، مش باعتبارها معلومات مؤكدة عن الـ Job Description.

## **المجال الأول: Linux & System Administration**

أولوية عالية جدًا

ده من أهم أجزاء خبرة وليد السابقة، وهو كمان من نقاط قوتك.

أسئلة محتملة:

1. What happens when a Linux server runs out of memory?
    
2. How do you troubleshoot high CPU utilization?
    
3. What's the difference between a process and a thread?
    
4. How do you investigate disk space issues?
    
5. How do you check which process is listening on a specific port?
    
6. Explain systemd and how you manage services.
    
7. What's the difference between hard links and symbolic links?
    
8. How do you troubleshoot a service that fails to start?
    

أوامر لازم تكون مرتاح فيها:

```
top
htop
free -h
df -h
du -sh
iostat
vmstat
ps aux
ss -tulpn
journalctl
systemctl
```

وسيناريو مهم:

**Your production server is responding very slowly. How would you troubleshoot it?**

عايز يشوف إنك بتفكر بمنهجية، مش مجرد حافظ أوامر.

## **المجال الثاني: Docker & Containerization**

أولوية عالية جدًا

منشوره عن Promtail وLoki بيشير إلى إنه اشتغل على Docker Containers وجمع Logs منها.

الأسئلة المحتملة:

|السؤال|المطلوب منك|
|---|---|
|Image vs Container|فهم الفرق|
|Docker volumes|Persistence|
|Docker networks|Container communication|
|Docker Compose|Multi-container applications|
|Multi-stage builds|Image optimization|
|Docker logs|Troubleshooting|
|Healthcheck|Container health|
|Restart policies|Recovery|
|Resource limits|CPU/Memory|

وسيناريو مهم:

عندك Flask Application شغالة داخل Docker، وفجأة الـ Container بيعمل Restart كل شوية.

هتبدأ تشخّص إزاي؟

المفروض تتكلم عن:

- `docker ps -a`
    
- `docker logs`
    
- `docker inspect`
    
- Exit Code
    
- OOMKilled
    
- Application exceptions
    
- Healthcheck configuration
    

وده مجال عندك فيه خبرة ومشروعك Customer Portal ممكن يكون مثال ممتاز تشرح منه.

## **المجال الثالث: Monitoring & Logging**

أولوية عالية جدًا

ده من أكثر الموضوعات اللي أتوقع إنه يهتم بيها بسبب منشوره عن:



![](Attachments/file-20261203155923484.png)

Docker → Promtail → Loki → Grafana

أسئلة محتملة:

1. What's the difference between Monitoring and Logging?
    
2. What's the difference between Prometheus and Loki?
    
3. How does Promtail collect Docker logs?
    
4. What is a Log Label in Loki?
    
5. Why doesn't Loki index every word in the log?
    
6. How do you monitor CPU, Memory, Disk and Network?
    
7. How would you investigate an application returning HTTP 500?
    

ركز خصوصًا على الفرق بين:

|Tool|Responsibility|
|---|---|
|Prometheus|Metrics|
|Grafana|Visualization|
|Loki|Log storage and querying|
|Promtail|Log collection agent|
|Alertmanager|Alert management|

كمان لازم تفهم الفرق بين:

- Metrics
    
- Logs
    
- Traces
    

لأن ده أساس الـ Observability.

## **المجال الرابع: Kubernetes**

أولوية عالية جدًا

منشوراته عن HPA وVPA وHorizontal Scaling تجعل Kubernetes موضوعًا يستحق استعدادًا جادًا.


![](Attachments/file-20261203155943522.png)



أتوقع أسئلة من النوع ده:

**Kubernetes Fundamentals**

- What is a Pod?
    
- Deployment vs StatefulSet?
    
- Service vs Ingress?
    
- ConfigMap vs Secret?
    
- What are Liveness and Readiness Probes?
    
- What happens when a Pod crashes?
    

**Kubernetes Troubleshooting**

- Pod stuck in Pending.
    
- CrashLoopBackOff.
    
- ImagePullBackOff.
    
- Service cannot reach Pod.
    
- Pod keeps restarting.
    

**Autoscaling**

- HPA vs VPA?
    
- How does HPA work?
    
- What is Metrics Server?
    
- How does CPU utilization relate to CPU Requests?
    
- When would you use horizontal scaling instead of vertical scaling?
    

نقطة مهمة جدًا: في مثال وليد، `--cpu-percent=50` لا تعني أن الـ Container وصل إلى 50% من CPU Limit.

الـ HPA بيقارن استهلاك CPU بالـ CPU Requests المحددة للـ Pods.

وده سؤال ممكن يكشف الفرق بين شخص فاهم Kubernetes وشخص حافظ الأوامر.

## **المجال الخامس: CI/CD & Infrastructure Automation**

أولوية عالية جدًا

ده جزء أساسي من الوظيفة، وعندك فيه خبرة فعلية.

الأسئلة المحتملة:

- Explain your CI/CD pipeline.
    
- What are the stages of a typical pipeline?
    
- How do you manage secrets?
    
- How do you implement rollback?
    
- How do you handle failed deployments?
    
- What's the difference between Continuous Delivery and Continuous Deployment?
    
- How do you manage different environments?
    

راجع:

- GitHub Actions
    
- Docker build and push
    
- Environment variables and secrets
    
- Deployment strategies
    
- Bash scripting
    
- Terraform fundamentals
    

## **المجال السادس: Networking & Nginx**

أولوية متوسطة إلى عالية

أسئلة محتملة:

1. Explain DNS resolution.
    
2. TCP vs UDP?
    
3. What happens when you open a website?
    
4. What's the difference between a Reverse Proxy and Load Balancer?
    
5. How does Nginx forward requests to an upstream application?
    
6. What causes HTTP 502 and 504?
    
7. How does SSL/TLS work?
    

راجع كمان:

- Subnets
    
- Routing
    
- Security Groups
    
- NAT Gateway
    
- HTTP/HTTPS
    
- Ports
    

## **المجال السابع: AWS**

أولوية متوسطة

مش عندنا دليل إن وليد متخصص AWS، لكن الوظيفة DevOps في شركة خدمات تقنية، فمن الطبيعي نكون مستعدين.

راجع:

- EC2
    
- IAM
    
- VPC
    
- Public vs Private Subnets
    
- Security Groups vs NACLs
    
- S3
    
- CloudWatch
    
- Load Balancers
    
- Auto Scaling Groups
    

بالذات سيناريوهات تشغيل التطبيقات على AWS.

# **3. أهم 10 أسئلة أريدك تستعد لها**

دي الأسئلة اللي أرشح نبدأ بيها في محاكاة المقابلة:

|#|السؤال|المجال|
|---|---|---|
|1|How do you troubleshoot a high CPU Linux server?|Linux|
|2|How would you investigate a container restarting repeatedly?|Docker|
|3|Explain your CI/CD pipeline from code commit to production.|CI/CD|
|4|How do you implement zero-downtime deployment?|Deployment|
|5|What's the difference between Prometheus and Loki?|Monitoring|
|6|How would you troubleshoot a CrashLoopBackOff Pod?|Kubernetes|
|7|Explain HPA and how it calculates scaling decisions.|Kubernetes|
|8|How do you troubleshoot HTTP 502 errors behind Nginx?|Networking|
|9|How would you secure a production AWS environment?|AWS|
|10|Describe a production incident you handled and how you resolved it.|Experience|

# **4. إزاي تقدم نفسك أمام وليد؟**

فيه نقطة مهمة جدًا.

أنت مش محتاج تنافسه في خبرته، ولا تثبت إنك تعرف كل الأدوات اللي هو نشر عنها.

أنت محتاج تثبت إنك مهندس يقدر يعتمد عليه في تشغيل Infrastructure، ويفهم المشاكل، ويقدر يتطور بسرعة.

عندك أمثلة حقيقية تقدر تتكلم عنها:

- Linux production administration.
    
- Docker deployments.
    
- GitHub Actions.
    
- Nginx reverse proxy.
    
- PostgreSQL.
    
- Monitoring.
    
- Bash/Python automation.
    
- AWS fundamentals.
    

لكن خليك صريح في Kubernetes: عندك دراسة وتطبيق عملي، وليس Production experience.

**وأهم شيء:** لما يسألك سؤال مش عارف إجابته، اشرح طريقة تفكيرك بدل ما تخترع إجابة.

# **5. خطة التحضير المقترحة**

أنا أرشح نخصص 5 أيام للتحضير للمقابلة:


![](Attachments/Screenshot%202026-12-03%20at%204.00.15%20PM.png)

# **6. عندي تصور إضافي عن المقابلة**

لو وليد هو اللي هيقابلك، فأنا عايز أختبرك في طريقة تفكيره هو، مش بس المنهج التقليدي.

يعني ممكن نعمل مقابلة تجريبية يكون فيها:

- Interviewer: Senior DevOps Engineer.
    
- Candidate: DevOps Engineer with 4 years of experience.
    
- Level: Mid-level.
    
- Duration: 45–60 minutes.
    
- Language: English.
    
- Style: Practical scenarios + technical deep dive.
    

ونخلي الأسئلة متدرجة: يبدأ من Linux وDocker، ثم Monitoring، وبعدها Kubernetes وProduction Troubleshooting.

**سؤال واحد قبل ما نبدأ التحضير:** هل عايز نستعد على أساس إن الوظيفة Mid-level DevOps Engineer، ولا نرفع مستوى التحضير لـ Senior DevOps Engineer عشان تكون جاهز حتى لو المقابلة طلعت أصعب من المتوقع؟

أنا أميل للثاني، مع الحفاظ على صدق مستوى خبرتك.