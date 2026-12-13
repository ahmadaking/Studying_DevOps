# AWS Solutions Architect Professional + Terraform Engineering Roadmap

**Primary Goal:** Build professional-level AWS architecture and Terraform engineering skills.

**Duration:** 30 weeks  
**Study Load:** 12–15 hours/week  
**Estimated Effort:** 360–450 hours  
**Primary IaC:** Terraform  
**Secondary Tools:** AWS Console, AWS CLI, CloudFormation, GitHub Actions

---

# 1. Learning Strategy

The roadmap has three parallel tracks:

1. AWS Solutions Architecture.
    
2. Terraform Infrastructure Engineering.
    
3. Architecture Design and Engineering Practice.
    

The objective is not to finish courses or memorize AWS services.

The objective is to become capable of:

- Understanding business and technical requirements.
    
- Designing AWS architectures from scratch.
    
- Selecting appropriate AWS services.
    
- Understanding networking, security, availability, and scalability.
    
- Estimating and optimizing infrastructure costs.
    
- Implementing infrastructure using Terraform.
    
- Managing infrastructure lifecycle and state safely.
    
- Troubleshooting distributed systems.
    
- Designing migration and disaster recovery strategies.
    
- Explaining and defending architectural decisions.
    

## Weekly Study Allocation

|Activity|Hours|
|---|---|
|AWS concepts and architecture|3|
|Terraform learning|2|
|Hands-on implementation|5–6|
|Documentation and diagrams|1|
|Review and architecture exercises|1–2|

## Learning Method

For every major AWS service:

1. Understand its purpose.
    
2. Understand its internal components.
    
3. Understand its architecture.
    
4. Study its networking behavior.
    
5. Study its security model.
    
6. Understand its availability and scalability options.
    
7. Understand its monitoring capabilities.
    
8. Study pricing and cost drivers.
    
9. Compare it with alternatives.
    
10. Implement it using Terraform.
    
11. Inspect and troubleshoot it using AWS CLI.
    
12. Document architectural decisions.
    

For every Terraform topic:

1. Understand the HCL syntax.
    
2. Understand the Terraform execution model.
    
3. Write a small independent example.
    
4. Test configuration changes.
    
5. Inspect Terraform Plan.
    
6. Understand State changes.
    
7. Test failure scenarios.
    
8. Document safe operational practices.
    

---

# PHASE 0 — Baseline and Knowledge Assessment

**Duration: Week 1**

The purpose is to identify existing knowledge and avoid repeating completed work.

## AWS Assessment

Review the following topics:

- AWS Global Infrastructure.
    
- Regions and Availability Zones.
    
- Shared Responsibility Model.
    
- IAM.
    
- VPC.
    
- Subnets.
    
- Route Tables.
    
- Internet Gateway.
    
- NAT Gateway.
    
- Security Groups.
    
- Network ACLs.
    
- EC2.
    
- AMI.
    
- EBS.
    
- S3.
    
- Elastic Load Balancing.
    
- Auto Scaling.
    
- RDS.
    
- Lambda.
    
- CloudWatch.
    
- CloudTrail.
    

For each topic, classify your understanding:

- Basic: I recognize the service.
    
- Intermediate: I understand how it works.
    
- Practical: I can implement and troubleshoot it.
    
- Advanced: I can design solutions and explain trade-offs.
    

## Terraform Assessment

Review:

- Providers.
    
- Resources.
    
- Data Sources.
    
- Variables.
    
- Locals.
    
- Outputs.
    
- State.
    
- Remote Backend.
    
- `for_each`.
    
- `count`.
    
- Functions.
    
- Lifecycle.
    
- Dynamic Blocks.
    
- Import.
    
- Modules.
    

## Practical Assessment

Use the existing AWS-SAA-Examples repository.

Do not recreate completed labs.

Audit the existing implementation and identify:

- Completed topics.
    
- Missing documentation.
    
- Incomplete Terraform configurations.
    
- Missing architecture diagrams.
    
- Security gaps.
    
- Cost considerations.
    
- Missing tests.
    

**Deliverable:**

`docs/learning-assessment.md`

---

# PHASE 1 — AWS and Terraform Foundations

**Duration: Weeks 2–7**

This phase builds strong foundations before moving into complex architectures.

# Week 2 — AWS Global Infrastructure and Cloud Fundamentals

## AWS Topics

### AWS Global Infrastructure

- Regions.
    
- Availability Zones.
    
- Edge Locations.
    
- Regional Services.
    
- Global Services.
    
- Fault Isolation.
    
- Regional Resilience.
    

### Cloud Computing

- IaaS.
    
- PaaS.
    
- SaaS.
    
- Public Cloud.
    
- Private Cloud.
    
- Hybrid Cloud.
    
- Shared Responsibility Model.
    

### AWS Account Structure

- AWS Accounts.
    
- Root User.
    
- IAM.
    
- AWS Organizations.
    
- Organizational Units.
    
- Service Control Policies.
    
- Multi-Account Architecture.
    

### Architecture Concepts

- Scalability.
    
- Elasticity.
    
- High Availability.
    
- Fault Tolerance.
    
- Resilience.
    
- Disaster Recovery.
    
- Business Continuity.
    

## Terraform Topics

- Terraform Architecture.
    
- Terraform CLI.
    
- Providers.
    
- Provider Requirements.
    
- Provider Configuration.
    
- Resource Lifecycle.
    
- Terraform Workflow.
    
- `init`, `validate`, `plan`, `apply`.
    
- `fmt`.
    
- `show`.
    
- `output`.
    

## Practical Lab

Build a small AWS environment and inspect its resources using:

- AWS Console.
    
- AWS CLI.
    
- Terraform.
    

Understand how Terraform communicates with AWS APIs.

**Deliverables:**

- AWS Global Infrastructure Notes.
    
- Terraform Workflow Notes.
    
- AWS Account Architecture Diagram.
    

---

# Week 3 — Advanced Networking Fundamentals

Networking is one of the most important skills for a Solutions Architect.

## Networking Topics

### IP Networking

- IPv4.
    
- IPv6.
    
- CIDR.
    
- Subnetting.
    
- Public and Private IPs.
    
- Private Address Ranges.
    
- Network Interfaces.
    
- Routing.
    
- Default Gateway.
    
- DNS.
    
- DHCP.
    

### Network Protocols

- TCP.
    
- UDP.
    
- HTTP.
    
- HTTPS.
    
- TLS.
    
- DNS.
    
- SSH.
    
- ICMP.
    
- NAT.
    

### Routing

- Static Routing.
    
- Dynamic Routing.
    
- Route Selection.
    
- Longest Prefix Match.
    
- Default Routes.
    
- Asymmetric Routing.
    

### Network Security

- Stateful vs Stateless Firewalls.
    
- Security Groups.
    
- Network ACLs.
    
- Network Segmentation.
    
- Least Privilege.
    

## AWS Topics

- VPC CIDR.
    
- Subnets.
    
- Route Tables.
    
- Main Route Table.
    
- Internet Gateway.
    
- NAT Gateway.
    
- Egress-only Internet Gateway.
    
- Elastic IP.
    
- VPC DNS.
    
- DHCP Options Sets.
    
- VPC Flow Logs.
    

## Terraform Topics

- VPC Resources.
    
- Subnets.
    
- Route Tables.
    
- Route Associations.
    
- Security Groups.
    
- NACLs.
    
- CIDR Functions.
    
- Data Sources.
    
- `for_each`.
    

## Practical Lab

Inspect the existing VPC.

Build an inventory of:

- VPCs.
    
- Subnets.
    
- Route Tables.
    
- Associations.
    
- Security Groups.
    
- Network ACLs.
    
- Internet Gateways.
    
- NAT Gateways.
    
- Network Interfaces.
    

Use Terraform Data Sources and AWS CLI.

Do not import or recreate existing resources unnecessarily.

**Deliverables:**

- VPC Architecture Diagram.
    
- Network Inventory.
    
- Traffic Flow Documentation.
    
- Terraform Data Sources Examples.
    

---

# Week 4 — VPC Advanced Networking

## AWS Topics

### VPC Connectivity

- VPC Peering.
    
- Transit Gateway.
    
- Site-to-Site VPN.
    
- Client VPN.
    
- Direct Connect.
    
- VPC Endpoints.
    
- Gateway Endpoints.
    
- Interface Endpoints.
    
- PrivateLink.
    
- Hybrid Connectivity.
    

### Advanced Routing

- Route Propagation.
    
- Transit Gateway Route Tables.
    
- Centralized Egress.
    
- Network Segmentation.
    
- Hub-and-Spoke Architecture.
    
- Overlapping CIDRs.
    
- Inter-Region Connectivity.
    

### DNS

- Route 53 Hosted Zones.
    
- Public and Private Hosted Zones.
    
- DNS Records.
    
- Alias Records.
    
- Routing Policies.
    
- Health Checks.
    
- Resolver Endpoints.
    
- Split-Horizon DNS.
    

## Terraform Topics

- VPC Peering Resources.
    
- Transit Gateway Resources.
    
- VPC Endpoint Resources.
    
- Route 53 Resources.
    
- Route Associations.
    
- Dynamic Routing Configuration.
    

## Practical Lab

Design two VPCs connected through VPC Peering.

Then design an alternative architecture using Transit Gateway.

Compare:

- Cost.
    
- Complexity.
    
- Scalability.
    
- Routing.
    
- Security.
    
- Operational Overhead.
    

**Deliverables:**

- VPC Peering Architecture.
    
- Transit Gateway Architecture.
    
- Architecture Decision Record comparing both designs.
    

---

# Week 5 — Terraform Language and Engineering

**Main Course:** Piyush Sachdeva Terraform Full Course.

Continue from the completed first six days.

## Terraform Topics

### Type Constraints

- string.
    
- number.
    
- bool.
    
- list.
    
- set.
    
- map.
    
- object.
    
- tuple.
    
- Optional Attributes.
    

### Expressions

- Conditional Expressions.
    
- For Expressions.
    
- Splat Expressions.
    
- Dynamic Blocks.
    
- Type Conversion.
    

### Meta-Arguments

- count.
    
- for_each.
    
- depends_on.
    
- provider.
    
- lifecycle.
    

### Functions

- lookup.
    
- merge.
    
- concat.
    
- flatten.
    
- distinct.
    
- compact.
    
- length.
    
- contains.
    
- keys.
    
- values.
    
- zipmap.
    
- cidrsubnet.
    
- cidrhost.
    
- jsonencode.
    
- jsondecode.
    
- templatefile.
    
- try.
    
- can.
    

## Practical Lab

Build a reusable VPC configuration using complex input variables.

Requirements:

- Multiple Availability Zones.
    
- Public Subnets.
    
- Private Subnets.
    
- Configurable CIDRs.
    
- Configurable Tags.
    
- Configurable Routing.
    
- Security Groups.
    
- Outputs for all important resource IDs.
    

**Deliverables:**

- Reusable VPC Configuration.
    
- Variables and Outputs Documentation.
    
- Terraform Expressions Examples.
    

---

# Week 6 — Terraform State, Backend and Lifecycle

## Terraform Topics

### State Management

- Terraform State.
    
- State Structure.
    
- State Mapping.
    
- State Locking.
    
- State Refresh Behavior.
    
- State Drift.
    
- State Backup.
    
- State Recovery.
    

### Remote Backend

- S3 Backend.
    
- State Encryption.
    
- Locking.
    
- Backend Configuration.
    
- State Migration.
    
- Backend Bootstrap.
    

### Lifecycle

- create_before_destroy.
    
- prevent_destroy.
    
- ignore_changes.
    
- replace_triggered_by.
    
- Preconditions.
    
- Postconditions.
    

### State Commands

- `terraform state list`.
    
- `terraform state show`.
    
- `terraform state mv`.
    
- `terraform state rm`.
    
- `terraform state pull`.
    
- `terraform state push`.
    

### Advanced Workflow

- `terraform plan`.
    
- `terraform apply`.
    
- `terraform destroy`.
    
- `terraform refresh` behavior in modern Terraform.
    
- `terraform import`.
    
- Import Blocks.
    
- `terraform graph`.
    

## Practical Lab

Create an isolated Terraform project with:

- Remote S3 Backend.
    
- State Locking.
    
- Separate Environment State.
    
- State Backup.
    
- Import of an existing test resource.
    

Understand how Terraform detects differences between Configuration, State, and Real Infrastructure.

**Deliverables:**

- Remote Backend Configuration.
    
- State Management Documentation.
    
- Import Lab.
    
- Drift Detection Lab.
    

---

# Week 7 — Compute, Storage and IAM Foundations

## AWS Compute

### EC2

- Instance Families.
    
- Instance Types.
    
- AMIs.
    
- Custom AMIs.
    
- User Data.
    
- Instance Metadata.
    
- EBS.
    
- Instance Store.
    
- EBS Snapshots.
    
- Placement Groups.
    
- Dedicated Hosts.
    
- Dedicated Instances.
    
- Elastic IP.
    
- ENIs.
    
- Instance Profiles.
    

### Storage

- EBS.
    
- EFS.
    
- FSx.
    
- S3.
    
- Storage Classes.
    
- Object Lifecycle.
    
- Replication.
    
- Encryption.
    

### IAM

- Users.
    
- Groups.
    
- Roles.
    
- Policies.
    
- Trust Policies.
    
- Permission Policies.
    
- STS.
    
- AssumeRole.
    
- Instance Profiles.
    
- Cross-Account Access.
    
- Least Privilege.
    
- Policy Evaluation.
    

## Terraform Topics

- EC2 Resources.
    
- EBS Resources.
    
- IAM Resources.
    
- S3 Resources.
    
- EFS Resources.
    
- Launch Templates.
    
- Data Sources.
    

## Practical Lab

Build:

- EC2 Instance.
    
- Custom IAM Role.
    
- Instance Profile.
    
- Encrypted EBS Volume.
    
- Private S3 Bucket.
    
- Restricted S3 Access.
    

Test access using the EC2 Role instead of hardcoded credentials.

**Deliverables:**

- EC2 Architecture.
    
- IAM Access Diagram.
    
- Storage Comparison.
    
- Terraform Implementation.
    

---

# PHASE 2 — Core AWS Services and Production Architecture

**Duration: Weeks 8–14**

# Week 8 — Load Balancing and Auto Scaling

## AWS Topics

- Application Load Balancer.
    
- Network Load Balancer.
    
- Gateway Load Balancer.
    
- Target Groups.
    
- Listeners.
    
- Listener Rules.
    
- Health Checks.
    
- Cross-Zone Load Balancing.
    
- Launch Templates.
    
- Auto Scaling Groups.
    
- Scaling Policies.
    
- Scheduled Scaling.
    
- Predictive Scaling.
    
- Instance Refresh.
    

## Architecture Topics

- Stateless Applications.
    
- Horizontal Scaling.
    
- Vertical Scaling.
    
- Session Persistence.
    
- Health Checks.
    
- Fault Isolation.
    
- Multi-AZ Architecture.
    

## Terraform Topics

- aws_lb.
    
- aws_lb_listener.
    
- aws_lb_listener_rule.
    
- aws_lb_target_group.
    
- aws_launch_template.
    
- aws_autoscaling_group.
    
- aws_autoscaling_policy.
    

## Practical Lab

Deploy a highly available web application.

Architecture:

- VPC.
    
- Two Availability Zones.
    
- Public Load Balancer.
    
- Private EC2 Instances.
    
- Auto Scaling Group.
    
- Restricted Security Groups.
    

Test:

- Instance Failure.
    
- Health Check Failure.
    
- Scaling.
    
- Target Registration.
    
- Load Balancer Routing.
    

---

# Week 9 — S3, CloudFront and Content Delivery

## AWS Topics

### S3

- Bucket Architecture.
    
- Objects.
    
- Versioning.
    
- Lifecycle.
    
- Replication.
    
- Encryption.
    
- Bucket Policies.
    
- Access Points.
    
- Object Lock.
    
- Event Notifications.
    
- Presigned URLs.
    
- Multipart Upload.
    
- Storage Classes.
    

### CloudFront

- Edge Locations.
    
- Origins.
    
- Origin Access Control.
    
- Cache Behaviors.
    
- TTL.
    
- Cache Invalidation.
    
- HTTPS.
    
- Origin Failover.
    
- Signed URLs.
    
- Signed Cookies.
    

### AWS Storage Architecture

- S3 vs EBS vs EFS.
    
- Backup and Archive.
    
- Data Durability.
    
- Cross-Region Replication.
    
- Data Transfer Costs.
    

## Terraform Topics

- S3 Resources.
    
- CloudFront Distribution.
    
- Origin Access Control.
    
- Bucket Policies.
    
- Replication Configuration.
    
- Lifecycle Configuration.
    

## Practical Lab

Build a private S3-backed static website using CloudFront and OAC.

Then implement:

- Versioning.
    
- Lifecycle Policies.
    
- Encryption.
    
- Access Restrictions.
    
- Logging.
    

---

# Week 10 — Databases and Data Architecture

## AWS Database Services

### Relational

- RDS.
    
- Aurora.
    
- Multi-AZ.
    
- Read Replicas.
    
- DB Subnet Groups.
    
- Parameter Groups.
    
- Option Groups.
    
- Automated Backups.
    
- Snapshots.
    
- RDS Proxy.
    

### NoSQL

- DynamoDB.
    
- Partition Keys.
    
- Sort Keys.
    
- Secondary Indexes.
    
- On-Demand Capacity.
    
- Provisioned Capacity.
    
- DAX.
    
- DynamoDB Streams.
    
- Global Tables.
    

### Caching

- ElastiCache.
    
- Redis.
    
- Memcached.
    
- Caching Strategies.
    
- Cache Invalidation.
    
- TTL.
    
- Read-Through.
    
- Write-Through.
    

### Database Architecture

- Database Scaling.
    
- Read/Write Separation.
    
- Replication.
    
- Consistency.
    
- Backup and Recovery.
    
- Database Security.
    
- Connection Pooling.
    

## Terraform Topics

- RDS Resources.
    
- Aurora Resources.
    
- DynamoDB Resources.
    
- ElastiCache Resources.
    
- Parameter Groups.
    
- Subnet Groups.
    
- Backup Configuration.
    

## Practical Lab

Design a web application database architecture.

Compare:

- RDS PostgreSQL.
    
- Aurora PostgreSQL.
    
- DynamoDB.
    

Explain when each option is appropriate.

Implement one relational database and one NoSQL example.

---

# Week 11 — Serverless and Event-Driven Architecture

## AWS Topics

### Lambda

- Execution Model.
    
- Runtimes.
    
- Handler.
    
- Layers.
    
- Execution Roles.
    
- Concurrency.
    
- Provisioned Concurrency.
    
- Environment Variables.
    
- VPC Integration.
    
- Event Sources.
    
- Dead Letter Queues.
    

### API Gateway

- REST API.
    
- HTTP API.
    
- WebSocket API.
    
- Authorizers.
    
- Throttling.
    
- Stages.
    
- API Keys.
    
- Integration Types.
    

### Messaging

- SQS.
    
- SNS.
    
- EventBridge.
    
- Kinesis.
    
- Step Functions.
    
- Event-Driven Architecture.
    
- Dead Letter Queues.
    
- Message Ordering.
    
- Retry Strategies.
    
- Idempotency.
    

## Terraform Topics

- Lambda Functions.
    
- API Gateway.
    
- SQS.
    
- SNS.
    
- EventBridge.
    
- Step Functions.
    
- Event Source Mappings.
    
- IAM Permissions.
    

## Practical Lab

Build an event-driven image processing pipeline:

1. User uploads an image to S3.
    
2. S3 generates an event.
    
3. Lambda processes the image.
    
4. Metadata is saved to DynamoDB.
    
5. CloudWatch captures logs and metrics.
    
6. SNS sends notifications.
    

Use the existing image-processing project if its implementation is already complete; audit it before creating another version.

---

# Week 12 — Monitoring, Logging and Operations

## AWS Topics

- CloudWatch Metrics.
    
- CloudWatch Logs.
    
- CloudWatch Alarms.
    
- CloudWatch Dashboards.
    
- Metric Filters.
    
- Log Insights.
    
- CloudTrail.
    
- AWS Config.
    
- VPC Flow Logs.
    
- X-Ray.
    
- Systems Manager.
    
- EventBridge.
    
- SNS.
    

## Observability Concepts

- Metrics.
    
- Logs.
    
- Traces.
    
- Distributed Tracing.
    
- Golden Signals.
    
- SLIs.
    
- SLOs.
    
- SLAs.
    
- Alerting.
    
- Incident Response.
    
- Root Cause Analysis.
    

## Terraform Topics

- CloudWatch Resources.
    
- Log Groups.
    
- Alarms.
    
- SNS Topics.
    
- CloudTrail.
    
- Config Resources.
    
- Monitoring Dashboards.
    

## Practical Lab

Add observability to the previous application.

Create:

- Application Metrics.
    
- Infrastructure Metrics.
    
- Centralized Logs.
    
- Alarms.
    
- Notifications.
    
- Operational Dashboard.
    

Write a short incident report for a simulated failure.

---

# Week 13 — AWS Security Architecture

## AWS Security Topics

### Identity

- IAM.
    
- STS.
    
- IAM Identity Center.
    
- Organizations.
    
- SCPs.
    
- Resource Policies.
    
- Permission Boundaries.
    
- Cross-Account Roles.
    
- Federation.
    
- OIDC.
    

### Data Protection

- KMS.
    
- Customer Managed Keys.
    
- AWS Secrets Manager.
    
- Systems Manager Parameter Store.
    
- Encryption at Rest.
    
- Encryption in Transit.
    
- Key Rotation.
    

### Network Security

- Security Groups.
    
- NACLs.
    
- AWS Network Firewall.
    
- AWS WAF.
    
- AWS Shield.
    
- PrivateLink.
    
- VPC Endpoints.
    
- Network Segmentation.
    

### Security Monitoring

- GuardDuty.
    
- Security Hub.
    
- Inspector.
    
- Macie.
    
- CloudTrail.
    
- AWS Config.
    
- Detective.
    

### Security Architecture

- Least Privilege.
    
- Defense in Depth.
    
- Zero Trust.
    
- Threat Modeling.
    
- Shared Responsibility.
    
- Compliance.
    
- Security Incident Response.
    

## Terraform Topics

- IAM Modules.
    
- KMS Resources.
    
- Secrets Manager Resources.
    
- Security Groups.
    
- WAF Resources.
    
- CloudTrail.
    
- Security Monitoring Resources.
    

## Practical Lab

Build a secure application environment:

- Private Database.
    
- Restricted Application Access.
    
- IAM Roles.
    
- KMS Encryption.
    
- Secrets Manager.
    
- CloudTrail.
    
- CloudWatch Alarms.
    

Perform a security review and document identified risks.

---

# Week 14 — High Availability and Disaster Recovery

## Architecture Topics

- High Availability.
    
- Fault Tolerance.
    
- Resilience.
    
- Multi-AZ.
    
- Multi-Region.
    
- Active-Active.
    
- Active-Passive.
    
- Failover.
    
- Replication.
    
- Backup.
    
- Recovery.
    

## Disaster Recovery Strategies

- Backup and Restore.
    
- Pilot Light.
    
- Warm Standby.
    
- Multi-Site Active/Active.
    

## Recovery Metrics

- RTO.
    
- RPO.
    
- Recovery Testing.
    
- Business Continuity.
    

## AWS Services

- Route 53 Health Checks.
    
- AWS Backup.
    
- S3 Replication.
    
- RDS Replication.
    
- Aurora Global Database.
    
- DynamoDB Global Tables.
    
- Elastic Disaster Recovery.
    

## Practical Lab

Design three architectures for different recovery requirements:

1. RPO 24 hours, RTO 24 hours.
    
2. RPO 1 hour, RTO 4 hours.
    
3. RPO near zero, RTO minutes.
    

Compare cost and complexity.

Do not assume the most expensive architecture is always the best.

---

# PHASE 3 — Advanced Architecture and Terraform Engineering

**Duration: Weeks 15–21**

# Week 15 — Terraform Modules and Reusable Infrastructure

## Terraform Topics

- Module Structure.
    
- Root Modules.
    
- Child Modules.
    
- Module Inputs.
    
- Module Outputs.
    
- Module Sources.
    
- Module Versioning.
    
- Module Composition.
    
- Dependency Management.
    
- Module Contracts.
    
- Reusability.
    
- Naming Conventions.
    
- Documentation.
    

## Advanced Terraform

- `moved` Blocks.
    
- `import` Blocks.
    
- `removed` Blocks.
    
- Preconditions.
    
- Postconditions.
    
- `check` Blocks.
    
- Provider Aliases.
    
- Multiple Providers.
    
- Module Testing.
    

## Practical Lab

Build reusable modules for:

- VPC.
    
- Subnets.
    
- Security Groups.
    
- IAM Roles.
    
- EC2.
    
- Load Balancers.
    
- S3.
    

Use these modules to compose a small application architecture.

---

# Week 16 — Terraform Testing, Quality and CI/CD

## Terraform Testing

- terraform fmt.
    
- terraform validate.
    
- terraform test.
    
- Unit Testing Concepts.
    
- Integration Testing.
    
- Acceptance Testing.
    
- Mock Providers.
    
- Test Fixtures.
    
- Static Analysis.
    

## Tools

- TFLint.
    
- Checkov.
    
- Trivy.
    
- Terratest.
    
- Infracost.
    

## CI/CD

- GitHub Actions.
    
- OIDC Authentication.
    
- Terraform Plan.
    
- Terraform Apply.
    
- Environment Approvals.
    
- Protected Branches.
    
- Secrets Management.
    
- Plan Artifacts.
    
- Drift Detection.
    

## Terraform Operations

- Remote State.
    
- State Locking.
    
- State Migration.
    
- State Recovery.
    
- Concurrent Execution.
    
- Policy as Code.
    

## Practical Lab

Build a production-style Terraform CI/CD pipeline.

Pipeline stages:

1. Checkout.
    
2. Terraform Setup.
    
3. Formatting.
    
4. Validation.
    
5. Security Scanning.
    
6. Terraform Plan.
    
7. Approval.
    
8. Terraform Apply.
    
9. Post-Deployment Validation.
    

---

# Week 17 — AWS Organizations and Multi-Account Architecture

## AWS Topics

- AWS Organizations.
    
- Organizational Units.
    
- Management Account.
    
- Member Accounts.
    
- Service Control Policies.
    
- IAM Identity Center.
    
- Cross-Account Access.
    
- Centralized Logging.
    
- Centralized Security.
    
- Centralized Networking.
    
- Account Factory.
    
- Landing Zones.
    
- Control Tower.
    
- Account Governance.
    

## Architecture Patterns

- Shared Services Account.
    
- Security Account.
    
- Log Archive Account.
    
- Workload Accounts.
    
- Network Account.
    
- Development and Production Separation.
    

## Terraform Topics

- Organizations Resources.
    
- Account Resources.
    
- SCP Policies.
    
- Cross-Account Roles.
    
- Provider Aliases.
    
- Multiple AWS Accounts.
    
- Multi-Account Module Design.
    

## Practical Lab

Design a multi-account AWS organization.

If a second AWS account is unavailable, implement the architecture as a design exercise and deploy only the safe components in the available account.

---

# Week 18 — Containers and Kubernetes on AWS

## Container Fundamentals

- Docker Images.
    
- Registries.
    
- Container Networking.
    
- Container Storage.
    
- Image Security.
    
- Container Runtime.
    
- Container Orchestration.
    

## AWS Container Services

### ECS

- ECS Cluster.
    
- Task Definition.
    
- Task.
    
- Service.
    
- Fargate.
    
- EC2 Launch Type.
    
- Service Discovery.
    
- Load Balancing.
    
- Auto Scaling.
    

### ECR

- Image Repositories.
    
- Image Scanning.
    
- Lifecycle Policies.
    
- Image Tagging.
    

### EKS

- Control Plane.
    
- Managed Node Groups.
    
- Fargate Profiles.
    
- VPC CNI.
    
- IAM Integration.
    
- EKS Access.
    
- Cluster Networking.
    
- Ingress.
    
- Load Balancers.
    
- EBS CSI.
    
- EFS CSI.
    

## Terraform Topics

- ECS Resources.
    
- ECR Resources.
    
- EKS Resources.
    
- IAM Roles.
    
- Cluster Modules.
    
- Container Deployment.
    

## Practical Lab

Build a containerized application on ECS Fargate.

Then design the equivalent EKS architecture.

Compare:

- Operational Complexity.
    
- Cost.
    
- Scalability.
    
- Control.
    
- Maintenance.
    
- Networking.
    
- Security.
    

ECS/Fargate is the primary deployment lab; EKS is the comparative advanced architecture.

---

# Week 19 — Migration and Hybrid Cloud

## AWS Topics

- AWS Migration Hub.
    
- Application Discovery Service.
    
- AWS Application Migration Service.
    
- Database Migration Service.
    
- DataSync.
    
- Storage Gateway.
    
- Snow Family.
    
- Direct Connect.
    
- Site-to-Site VPN.
    
- AWS Transfer Family.
    

## Migration Strategies

- Rehost.
    
- Replatform.
    
- Refactor.
    
- Repurchase.
    
- Retain.
    
- Retire.
    
- Relocate.
    

## Architecture Topics

- Discovery.
    
- Dependency Mapping.
    
- Data Migration.
    
- Cutover.
    
- Rollback.
    
- Hybrid Connectivity.
    
- Migration Waves.
    
- Downtime Planning.
    
- Migration Cost.
    

## Practical Lab

Create a migration plan for a traditional three-tier application running on-premises.

Evaluate:

- Rehosting on EC2.
    
- Replatforming to RDS.
    
- Containerizing the application.
    
- Modernizing selected components using Serverless.
    

Deliver a migration strategy and target architecture.

---

# Week 20 — Advanced AWS Architecture Patterns

## Architecture Patterns

- Three-Tier Architecture.
    
- Microservices.
    
- Event-Driven Architecture.
    
- Serverless Architecture.
    
- CQRS.
    
- Event Sourcing.
    
- Decoupled Architecture.
    
- Hub-and-Spoke Networking.
    
- Cell-Based Architecture.
    
- Multi-Region Architecture.
    
- Shared Services Architecture.
    

## Distributed Systems

- CAP Theorem.
    
- Consistency Models.
    
- Eventual Consistency.
    
- Idempotency.
    
- Retries.
    
- Timeouts.
    
- Circuit Breakers.
    
- Backpressure.
    
- Message Ordering.
    
- Distributed Transactions.
    
- Sagas.
    
- Caching.
    
- Service Discovery.
    

## AWS Services

- API Gateway.
    
- Lambda.
    
- SQS.
    
- SNS.
    
- EventBridge.
    
- Step Functions.
    
- DynamoDB.
    
- Aurora.
    
- ElastiCache.
    
- ECS.
    
- EKS.
    
- CloudFront.
    

## Practical Lab

Design two solutions for the same business problem:

1. Traditional three-tier application.
    
2. Event-driven microservices architecture.
    

Compare complexity, cost, resilience, scalability, and operational requirements.

---

# Week 21 — Performance and Cost Optimization

## Performance

- Compute Optimization.
    
- Storage Performance.
    
- Network Performance.
    
- Database Performance.
    
- Caching.
    
- Load Testing.
    
- Bottleneck Analysis.
    
- Scaling Strategies.
    

## Cost Optimization

- AWS Pricing Models.
    
- On-Demand.
    
- Reserved Instances.
    
- Savings Plans.
    
- Spot Instances.
    
- Rightsizing.
    
- Storage Lifecycle.
    
- Data Transfer.
    
- NAT Gateway Costs.
    
- Idle Resources.
    
- Cost Allocation Tags.
    
- AWS Budgets.
    
- Cost Explorer.
    
- Compute Optimizer.
    
- Cost Anomaly Detection.
    

## Architecture Decisions

Evaluate trade-offs between:

- Performance and Cost.
    
- Availability and Cost.
    
- Managed Services and Operational Control.
    
- Serverless and Containers.
    
- Multi-AZ and Multi-Region.
    
- Reserved Capacity and On-Demand.
    

## Practical Lab

Take an existing architecture and create two versions:

- Cost-Optimized.
    
- High-Performance.
    

Explain the trade-offs and estimate the monthly costs.

---

# PHASE 4 — Professional Architecture Practice

**Duration: Weeks 22–27**

This phase focuses on professional-level architecture decisions.

# Week 22 — Architecture Requirements and Design

## Topics

- Business Requirements.
    
- Functional Requirements.
    
- Non-Functional Requirements.
    
- Workload Characteristics.
    
- User Traffic.
    
- Data Volume.
    
- Latency Requirements.
    
- Availability Targets.
    
- Security Requirements.
    
- Compliance.
    
- RTO and RPO.
    
- Budget Constraints.
    

## Architecture Deliverables

For every design:

1. Requirements Document.
    
2. Architecture Diagram.
    
3. Service Selection.
    
4. Network Design.
    
5. Security Design.
    
6. Availability Design.
    
7. Monitoring Design.
    
8. Cost Estimate.
    
9. Disaster Recovery Plan.
    
10. Architecture Decision Records.
    

---

# Week 23 — Organizational Complexity and Governance

## Topics

- Multi-Account Architecture.
    
- Account Governance.
    
- Centralized Identity.
    
- Centralized Logging.
    
- Centralized Security.
    
- Network Governance.
    
- SCPs.
    
- IAM Identity Center.
    
- Control Tower.
    
- Resource Inventory.
    
- Policy as Code.
    
- Compliance.
    
- Organization-Wide Tagging.
    
- Financial Governance.
    

## Practical Lab

Design a landing zone for a company with:

- Development.
    
- Staging.
    
- Production.
    
- Security.
    
- Logging.
    
- Shared Services.
    

Produce a governance and account strategy.

---

# Week 24 — Advanced Security and Compliance Architecture

## Topics

- Threat Modeling.
    
- Security Architecture.
    
- IAM Federation.
    
- Cross-Account Security.
    
- Encryption Strategy.
    
- Key Management.
    
- Secrets Management.
    
- Network Security.
    
- Detection and Response.
    
- Audit.
    
- Compliance Controls.
    
- Data Classification.
    
- Security Incident Response.
    

## Practical Lab

Review an existing architecture and identify:

- Excessive Permissions.
    
- Public Exposure.
    
- Missing Encryption.
    
- Weak Network Segmentation.
    
- Missing Logs.
    
- Inadequate Backup.
    
- Missing Monitoring.
    
- Poor Secret Management.
    

Prepare a prioritized remediation plan.

---

# Week 25 — Reliability and Business Continuity

## Topics

- Reliability Engineering.
    
- Fault Domains.
    
- Failure Modes.
    
- Dependency Analysis.
    
- Multi-AZ.
    
- Multi-Region.
    
- Failover.
    
- Recovery Testing.
    
- Backup Strategy.
    
- Data Replication.
    
- Chaos Engineering.
    
- Fault Injection.
    
- Health Checks.
    
- Graceful Degradation.
    

## Practical Lab

Run architecture failure exercises:

- EC2 Instance Failure.
    
- Availability Zone Failure Scenario.
    
- Database Failure Scenario.
    
- Application Dependency Failure.
    
- Regional Disaster Scenario.
    

For each scenario, document:

- Expected Behavior.
    
- Detection.
    
- Recovery Mechanism.
    
- RTO.
    
- RPO.
    
- Residual Risk.
    

---

# Week 26 — Migration and Modernization Architecture

## Topics

- Legacy Application Assessment.
    
- Application Dependency Mapping.
    
- Database Migration.
    
- Data Transfer.
    
- Rehosting.
    
- Replatforming.
    
- Refactoring.
    
- Containerization.
    
- Serverless Modernization.
    
- Hybrid Connectivity.
    
- Migration Cutover.
    
- Rollback Strategy.
    

## Practical Lab

Create a migration proposal for an organization moving from on-premises infrastructure to AWS.

Include:

- Current-State Architecture.
    
- Target-State Architecture.
    
- Migration Waves.
    
- Data Migration.
    
- Network Connectivity.
    
- Security Controls.
    
- Cutover Strategy.
    
- Rollback.
    
- Cost Estimate.
    

---

# Week 27 — Architecture Reviews and Well-Architected

## AWS Well-Architected Framework

Study all six pillars:

1. Operational Excellence.
    
2. Security.
    
3. Reliability.
    
4. Performance Efficiency.
    
5. Cost Optimization.
    
6. Sustainability.
    

## Practical Architecture Review

Choose one of your previous projects.

Perform a full Well-Architected review.

For each pillar:

- Identify risks.
    
- Identify missing controls.
    
- Propose improvements.
    
- Prioritize improvements.
    
- Explain cost and operational impact.
    

Deliver:

- Architecture Review.
    
- Risk Register.
    
- Improvement Roadmap.
    
- Updated Architecture Diagram.
    

---

# PHASE 5 — Capstone Projects and Professional Readiness

**Duration: Weeks 28–30**

# Week 28 — Capstone Project 1: Production-Ready AWS Foundation

Build a reusable AWS foundation.

## Architecture

- VPC.
    
- Public and Private Subnets.
    
- Routing.
    
- VPC Endpoints.
    
- Security Groups.
    
- IAM Roles.
    
- S3 Backend.
    
- State Locking.
    
- CloudWatch.
    
- CloudTrail.
    
- Centralized Logging.
    
- Cost Controls.
    

## Terraform Engineering

- Reusable Modules.
    
- Environment Separation.
    
- Remote State.
    
- CI/CD.
    
- Validation.
    
- Security Scanning.
    
- Documentation.
    

## Deliverables

- Architecture Diagram.
    
- Terraform Modules.
    
- README.
    
- Deployment Guide.
    
- Security Review.
    
- Cost Estimate.
    
- Operational Runbook.
    

---

# Week 29 — Capstone Project 2: Highly Available Application

Build a production-oriented application architecture.

## Architecture

- VPC.
    
- Application Load Balancer.
    
- ECS Fargate.
    
- ECR.
    
- RDS PostgreSQL.
    
- S3.
    
- IAM.
    
- Secrets Manager.
    
- CloudWatch.
    
- SNS.
    
- Auto Scaling.
    
- Backup Strategy.
    

## Requirements

- High Availability.
    
- Least Privilege.
    
- Private Database.
    
- Encryption.
    
- Monitoring.
    
- Alerting.
    
- Backup and Recovery.
    
- CI/CD.
    
- Cost Awareness.
    

## Deliverables

- Architecture Diagram.
    
- Terraform Configuration.
    
- CI/CD Pipeline.
    
- Security Documentation.
    
- Monitoring Dashboard.
    
- Cost Analysis.
    
- Failure Testing.
    

---

# Week 30 — Professional Architecture Assessment

Choose three architecture scenarios and solve them independently.

## Scenario 1 — Enterprise Multi-Account

Design a secure multi-account AWS environment for a growing company.

Requirements:

- Centralized Security.
    
- Centralized Logging.
    
- Shared Services.
    
- Network Connectivity.
    
- Account Governance.
    
- Cost Allocation.
    

## Scenario 2 — Highly Available Application

Design an application that requires:

- High Availability.
    
- Horizontal Scaling.
    
- Secure Database Access.
    
- Monitoring.
    
- Disaster Recovery.
    
- Cost Optimization.
    

## Scenario 3 — Migration and Modernization

Design a migration from an on-premises application to AWS.

Requirements:

- Hybrid Connectivity.
    
- Database Migration.
    
- Application Modernization.
    
- Minimal Downtime.
    
- Rollback.
    
- Cost Management.
    

For every scenario, produce:

1. Requirements.
    
2. Architecture Diagram.
    
3. Service Selection.
    
4. Alternative Solutions.
    
5. Trade-Off Analysis.
    
6. Security Design.
    
7. Availability Design.
    
8. Cost Estimate.
    
9. Terraform Implementation Plan.
    
10. Operational Strategy.
    

---

# 2. AWS Service Mastery Matrix

The following matrix defines the expected knowledge level.

|Domain|Services and Technologies|
|---|---|
|Networking|VPC, Subnets, Route Tables, TGW, VPN, Direct Connect, PrivateLink, Route 53|
|Compute|EC2, AMI, EBS, Auto Scaling, Lambda|
|Storage|S3, EBS, EFS, FSx, Storage Gateway|
|Databases|RDS, Aurora, DynamoDB, ElastiCache|
|Containers|ECS, ECR, EKS, Fargate|
|Integration|SQS, SNS, EventBridge, Step Functions|
|Content Delivery|CloudFront, Global Accelerator|
|Security|IAM, STS, KMS, Secrets Manager, WAF, Shield|
|Governance|Organizations, SCP, Control Tower, Config|
|Monitoring|CloudWatch, CloudTrail, X-Ray|
|Migration|DMS, DataSync, Application Migration Service|
|Cost|Budgets, Cost Explorer, Compute Optimizer|
|Analytics|Athena, Glue, Kinesis, Redshift|
|AI/ML|SageMaker, Bedrock|

For each service, reach at least an intermediate practical understanding.

For the core services, aim for advanced architecture and troubleshooting skills.

---

# 3. Terraform Mastery Matrix

|Area|Required Skills|
|---|---|
|Language|Types, Expressions, Functions, Dynamic Blocks|
|Resources|Resource Lifecycle and Dependencies|
|Data Sources|Discover Existing Infrastructure|
|State|State Mapping, Locking, Recovery|
|Backend|Remote State and State Migration|
|Modules|Reusable and Versioned Modules|
|Providers|Aliases and Multiple Accounts|
|Import|Import Existing Infrastructure|
|Drift|Detect and Reconcile Changes|
|Testing|Validation, Unit and Integration Testing|
|Security|Secrets, Least Privilege, Scanning|
|CI/CD|Automated Plan and Apply|
|Governance|Policy as Code and Approvals|
|Operations|Safe Changes, Rollbacks, State Recovery|

---

# 4. Weekly Study and Documentation Rules

Every week must produce:

- Technical Notes.
    
- Architecture Diagram.
    
- Terraform Code.
    
- AWS CLI Examples.
    
- At least one troubleshooting exercise.
    
- Cost Considerations.
    
- Security Considerations.
    
- Well-Architected Review.
    

## Documentation Template

```
# Topic

## 1. Overview

## 2. Problem It Solves

## 3. Architecture

## 4. Core Components

## 5. How It Works

## 6. Networking

## 7. Security

## 8. Availability

## 9. Scalability

## 10. Monitoring

## 11. Cost Model

## 12. Terraform Implementation

## 13. AWS CLI

## 14. Troubleshooting

## 15. Alternatives

## 16. Trade-Off Analysis

## 17. Well-Architected Review

## 18. References
```

---

# 5. Recommended Official Resources

## AWS Architecture

- AWS Documentation: [https://docs.aws.amazon.com/](https://docs.aws.amazon.com/)
    
- AWS Architecture Center: [https://aws.amazon.com/architecture/](https://aws.amazon.com/architecture/)
    
- AWS Well-Architected Framework: [https://docs.aws.amazon.com/wellarchitected/latest/framework/framework.html](https://docs.aws.amazon.com/wellarchitected/latest/framework/framework.html)
    
- AWS Well-Architected Tool: [https://aws.amazon.com/well-architected-tool/](https://aws.amazon.com/well-architected-tool/)
    
- AWS Solutions Library: [https://aws.amazon.com/solutions/](https://aws.amazon.com/solutions/)
    

## AWS Certification

- AWS SAA-C03 Exam Guide: [https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/)
    
- AWS SAP-C03 Exam Guide: [https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/)
    
- AWS Certification: [https://aws.amazon.com/certification/](https://aws.amazon.com/certification/)
    

## Terraform

- Terraform Documentation: [https://developer.hashicorp.com/terraform/docs](https://developer.hashicorp.com/terraform/docs)
    
- Terraform Language: [https://developer.hashicorp.com/terraform/language](https://developer.hashicorp.com/terraform/language)
    
- Terraform AWS Provider: [https://registry.terraform.io/providers/hashicorp/aws/latest/docs](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
    
- Terraform Tutorials: [https://developer.hashicorp.com/terraform/tutorials/aws-get-started](https://developer.hashicorp.com/terraform/tutorials/aws-get-started)
    
- Terraform Recommended Practices: [https://developer.hashicorp.com/terraform/cloud-docs/recommended-practices](https://developer.hashicorp.com/terraform/cloud-docs/recommended-practices)
    

## Primary Video Course

- Piyush Sachdeva Terraform Full Course: [https://github.com/piyushsachdeva/Terraform-Full-Course-Aws](https://github.com/piyushsachdeva/Terraform-Full-Course-Aws)
    

Use the course as a practical Terraform learning resource, not as the complete AWS curriculum.

---

# 6. Final Professional Readiness Checklist

## AWS Architecture

- Understand AWS Global Infrastructure.
    
- Design advanced VPC architectures.
    
- Understand Hybrid Connectivity.
    
- Design Multi-Account Architectures.
    
- Design High Availability Systems.
    
- Design Disaster Recovery Solutions.
    
- Select appropriate Database Services.
    
- Design Event-Driven Systems.
    
- Design Container Platforms.
    
- Understand Migration Strategies.
    
- Perform Security Reviews.
    
- Optimize Cost and Performance.
    
- Perform Well-Architected Reviews.
    

## Terraform

- Build Infrastructure from scratch.
    
- Write Reusable Modules.
    
- Manage Remote State.
    
- Import Existing Infrastructure.
    
- Detect and Reconcile Drift.
    
- Build Terraform CI/CD.
    
- Test Infrastructure Code.
    
- Implement Security Scanning.
    
- Manage Multiple Environments.
    
- Manage Multiple AWS Accounts.
    
- Troubleshoot State and Provider Issues.
    

## Architecture Engineering

- Translate Business Requirements into Technical Designs.
    
- Create Architecture Diagrams.
    
- Compare Alternative Designs.
    
- Explain Architectural Trade-Offs.
    
- Estimate Costs.
    
- Identify Risks.
    
- Design Recovery Strategies.
    
- Document Architecture Decisions.
    
- Defend Design Decisions.
    

---

# 7. Important Learning Principles

1. Do not measure progress by videos completed.
    
2. Do not recreate labs that already exist in your portfolio.
    
3. Do not blindly copy Terraform code.
    
4. Always inspect Terraform Plan before Apply.
    
5. Never experiment with destructive commands on existing production-like resources.
    
6. Learn AWS CLI alongside Terraform.
    
7. Use AWS documentation as the technical reference.
    
8. Understand the architecture before writing Terraform.
    
9. Compare multiple solutions before selecting one.
    
10. Review every major architecture against the Well-Architected Framework.
    

**Final Objective:**

Become an engineer who can understand a business problem, design a secure and resilient AWS solution, implement it with Terraform, operate it, troubleshoot it, optimize its cost, and explain every important architectural decision.