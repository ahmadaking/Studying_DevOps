
---

## Networking [06:28:31]
### Amazon VPC (Virtual Private Cloud)
* **Subnets:** Public (has route to Internet Gateway) vs. Private (isolated).
* **Gateways:** Internet Gateway (IGW) for public internet, NAT Gateway for private subnet outbound access.
### Network Security & Routing
* **Security Groups:** Stateful virtual firewall at the Instance level.
* **Network ACLs (NACLs):** Stateless firewall at the Subnet level.
* **Amazon Route 53:** Scalable DNS and domain registration service.
* **Amazon CloudFront:** Global Content Delivery Network (CDN).

---

## EC2 [06:50:19]
### Amazon Elastic Compute Cloud Deep Dive
* Concept of Virtual Private Servers (Instances).
* **EC2 Instance Families:** General Purpose, Compute Optimized, Memory Optimized, Storage Optimized, Accelerated Computing.
* Amazon Machine Images (AMI) and Instance configuration.

---

## EC2 Pricing Models [07:42:01]
### Purchasing Options Breakdown
* **On-Demand:** Pay per second/minute with no long-term commitment (highest flexibility).
* **Reserved Instances (RI):** 1 or 3-year commitment for significant discount (~72%).
* **Savings Plans:** Flexible usage-based discount committed to $/hour.
* **Spot Instances:** Bid on spare EC2 capacity for up to 90% discount (subject to 2-minute interruption notice).
* **Dedicated Hosts:** Physical server dedicated exclusively to your organization (for compliance/licensing).

---

## Identity [08:01:00]
### AWS IAM (Identity and Access Management)
* **IAM Users:** Entities representing end-users or applications.
* **IAM Groups:** Collections of Users to assign permissions collectively.
* **IAM Roles:** Temporary credentials assigned to users or AWS services.
* **IAM Policies:** JSON documents defining allowed or denied actions (Least Privilege Principle).

---

## Application Integration [08:46:02]
### Messaging & Event Services
* **Amazon SQS (Simple Queue Service):** Message queuing service for decoupling applications (Pull Model).
* **Amazon SNS (Simple Notification Service):** Pub/Sub notification system (Push Model).
* **Amazon EventBridge:** Serverless event bus linking applications with real-time data.

---

## Containers [09:03:03]
### Container Management Platforms
* **Amazon ECS (Elastic Container Service):** AWS-native container orchestration tool.
* **Amazon EKS (Elastic Kubernetes Service):** Managed Kubernetes on AWS.
* **AWS Fargate:** Serverless compute engine for running containers without managing EC2 instances.

---

## Governance [09:13:52]
### Multi-Account & Policy Control
* **AWS Organizations:** Centralized billing and management across multiple AWS accounts.
* **Service Control Policies (SCPs):** Enforce access boundaries across accounts in an Organization.
* **AWS Control Tower:** Automated landing zone setup for governance across multi-account environments.

---

## Provisioning [09:43:10]
### Automated Resource Deployment
* **AWS Service Catalog:** Create and manage approved portfolios of IT services.
* **AWS OpsWorks:** Managed instances of Chef and Puppet for configuration management.
* **AWS Proton:** Automated management for microservice provisioning and deployments.

---

## Serverless Services [10:04:05]
### Serverless Application Architecture
* **AWS Lambda:** Execute code on-demand without managing servers; pay only for execution compute time.
* **AWS Step Functions:** Visual workflow orchestrator to chain serverless functions together.

---

## Windows on AWS [10:08:35]
### Microsoft Workloads Migration & Management
* Deploying Microsoft Windows Server and SQL Server natively on EC2.
* Licensing options: BYOL (Bring Your Own License) vs. License Included.
* AWS Directory Service for Microsoft Active Directory.

---

## Logging [10:17:17]
### Monitoring, Audit & Compliance
* **Amazon CloudWatch:** Monitor performance metrics, collect logs, and set automated alarms.
* **AWS CloudTrail:** Audit API calls, user actions, and changes across AWS infrastructure.
* **AWS Config:** Inventory tracking and continuous compliance auditing of AWS resource configurations.

---

## ML and AI and Big Data [10:31:10]
### Managed AI Services
* **Amazon Rekognition:** Computer vision for image/video analysis.
* **Amazon Polly & Transcribe:** Text-to-Speech and Speech-to-Text conversion.
* **Amazon Comprehend:** Natural Language Processing (NLP).
* **Amazon SageMaker:** End-to-end platform to build, train, and deploy custom ML models.
### Big Data & Analytics Tools
* **Amazon EMR:** Managed Hadoop/Spark framework for big data processing.
* **Amazon Athena:** Serverless interactive SQL queries directly against data stored in S3.

---

## AWS Well-Architected Framework [11:12:40]
### The 6 Pillars of Architectural Design
1. **Operational Excellence:** Run and monitor systems to deliver business value.
2. **Security:** Protect systems, data, and assets.
3. **Reliability:** Ensure workloads perform intended functions consistently and correctly.
4. **Performance Efficiency:** Optimize computing and IT resource utilization.
5. **Cost Optimization:** Run systems at the lowest effective price point.
6. **Sustainability:** Reduce environmental impact of running cloud workloads.

---

## TCO and Migration [11:34:22]
### Cloud Migration Strategies & Costing
* **TCO (Total Cost of Ownership):** Financial assessment comparing On-Premises vs. Cloud migration costs.
* **AWS Migration Hub:** Centralized dashboard tracking migration progress across tools.
* **AWS Database Migration Service (DMS):** Migrate databases securely with minimal downtime.

---

## Billing Pricing and Support [11:47:56]
### Cost Management & Support Options
* **AWS Cost Explorer:** Visualize, understand, and analyze historical AWS costs and usage.
* **AWS Pricing Calculator:** Estimate monthly operational costs for proposed architectures.
* **AWS Support Plans:** Basic (Free), Developer, Business, Enterprise (includes dedicated Technical Account Manager - TAM).

---

## Security [12:43:05]
### Advanced Threat Protection & Encryption
* **AWS WAF (Web Application Firewall):** Filters malicious Layer 7 web traffic (SQLi, XSS).
* **AWS Shield:** DDoS mitigation (Standard free, Advanced paid with 24/7 Response Team).
* **Amazon GuardDuty:** AI-driven intelligent threat detection service.
* **AWS KMS (Key Management Service):** Centrally manage encryption keys.
* **AWS Secrets Manager:** Automatically rotate and secure DB credentials & API keys.

---

## Variation Study [13:31:27]
### Essential Exam Service Comparisons
* **AWS Artifact vs. Amazon Inspector:**
  * *Artifact:* Portal to download AWS compliance & security audit reports (SOC, PCI).
  * *Inspector:* Automated vulnerability scanner for EC2 instances and container images.
* **Elastic Load Balancer (ELB) Comparison:**
  * *ALB (Application Load Balancer):* Layer 7 (HTTP/HTTPS) advanced routing.
  * *NLB (Network Load Balancer):* Layer 4 (TCP/UDP) ultra-high speed & low-latency traffic.
  * *GWLB (Gateway Load Balancer):* Deploy and scale third-party virtual appliances.