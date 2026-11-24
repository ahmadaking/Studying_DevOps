

**Answers 1-8:** 1-C, 2-A, 3-D, 4-B, 5-C, 6-A, 7-D, 8-B.

**9. Written response**

I would run a small set of single-purpose agents, each with a narrow task and read-only access, and keep the decisions with me.

**Evidence collection.** A cost agent queries the billing export in BigQuery and breaks the 30% increase down by SKU, project, cluster, namespace and label, then lines the jumps up against deploys, node-pool changes and autoscaler events. A latency agent pulls Cloud Monitoring metrics, traces, Spring Boot Actuator/Micrometer data and GKE events (CPU throttling, GC pauses, connection-pool saturation, HPA scaling lag, pod restarts, slow downstream calls, cold starts). Each agent must cite the queries and data behind every finding, and I treat any claim without evidence as a hypothesis.

**Task boundaries and access.** Agents investigate and propose only. They use dedicated identities with short-lived credentials and viewer-level roles (billing/BigQuery viewer, monitoring and logging viewer, GKE read-only) scoped to the relevant projects. They get no write permissions, no Secret Manager or Kubernetes Secrets access, and no shell access to production.

**Sensitive data.** Logs and traces are redacted or sampled before the agents see them. They get aggregates and identifiers, not payloads, customer data or credentials, and every agent action is audit-logged.

**Proposals and validation.** Findings become pull requests (Terraform, Kubernetes manifests, JVM and resource settings) and never direct changes. Each PR needs a reviewed `terraform plan` with no unexpected replacements, policy checks, the utilization evidence behind it, a rollback plan, and a test in staging under representative load.

**Verifying savings without harming reliability.** Changes roll out gradually (canary, one node pool or namespace at a time). I compare against SLOs for latency, error rate and saturation, along with the billing data. A saving only counts if the cost drops and the SLOs hold over a full business cycle. I define automatic rollback triggers before rollout starts.

**My direct approval is required for:**

- Any apply or merge to production
- Resource-request, replica or node-pool changes
- Commitment purchases or Spot migrations
- Deletions or replacements of stateful resources
- IAM or network changes
- Widening agent permissions
- Access to unredacted logs or sensitive data

----
----


*******1. A Terraform plan unexpectedly proposes replacing a production Cloud SQL instance. What should you do first?**

A. Apply the plan during a maintenance window.

B. Remove the instance from Terraform state.

C. Investigate the replacement trigger, data impact, and recovery options before approving changes.

D. Add ignore_changes to all database attributes.

*******2. A GKE application needs access to one Google Cloud Storage bucket. Which approach best follows least privilege?**

A. Use Workload Identity with narrowly scoped bucket permissions.

B. Mount a shared project service-account key into the pod.

C. Grant the node service account project-wide storage permissions.

D. Store a developer’s access token in a Kubernetes Secret.

*******3. A deployment succeeds technically, but payment API errors rise sharply. What is the best immediate response?**

A. Increase replicas before assessing the release.

B. Wait for the next monitoring interval to avoid a premature rollback.

C. Restart all pods to clear transient state.

D. Halt promotion, assess customer impact, and follow the recovery plan, accounting for database compatibility.

*******4. Argo CD repeatedly reverses a manual production configuration change. What is the most sustainable resolution?**

A. Permanently disable synchronization for the application.

B. Put the intended change into the Git-managed configuration and reconcile it.

C. Reapply the manual change after each synchronization.

D. Delete and recreate the application in Argo CD.

*******5. Database backups complete successfully every day. What provides the strongest evidence that recovery requirements can be met?**

A. A green backup dashboard over several months.

B. Keeping backups in multiple storage classes.

C. Regular restoration exercises that validate data and measure recovery time and data loss.

D. Increasing backup retention from 30 to 90 days.

*******6. GKE costs increase while customer traffic stays stable. What is the best first investigation?**

A. Compare billing by service and project with workload requests, actual usage, and recent infrastructure changes.

B. Reduce every workload’s CPU request by the same percentage.

C. Purchase committed use discounts for the current capacity.

D. Move all workloads to Spot instances.

*******7. An agent will investigate production incidents. What is the best initial permission model?**

A. Cluster administrator access, with all actions logged.

B. Editor access restricted to the production project.

C. Access to the same credentials used by the on-call engineer.

D. Scoped read-only access, with explicit approval for changes and sensitive operations.

*******8. An agent proposes a Terraform change that could reduce monthly costs. What is the strongest approval evidence?**

A. A detailed explanation of the expected savings.

B. A reviewed plan, policy checks, workload evidence, and a validation and recovery procedure.

C. Successful deployment of the same change in an unrelated environment.

D. Agreement from a second agent reviewing the proposed code.

*******9. Written response — using agentic engineering Ghanem’s GCP bill has increased by 30%, and the Spring Boot API intermittently experiences high latency on GKE. Describe how you would use agents to investigate both issues and propose improvements. Cover evidence collection, task boundaries, access controls, sensitive-data handling, validation, and approval gates. Explain how you would verify savings without harming reliability and which actions would require your direct approval. Suggested length: 200–350 words.**


