# Cloud Security — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 13 lessons became 13 chapters with 52 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Secure Development and DevSecOps (32). The learner leaves able to explain shared responsibility; design least-privilege IAM; secure storage and networks; turn on and use cloud logging and threat detection; manage keys and secrets; find and fix common misconfigurations; explain how cloud breaches happen and detect each path; scan infrastructure as code; run CSPM; secure serverless functions; and respond to cloud incidents.

**Decisions (2026-12-10):**

- **AWS first, Azure and Google Cloud compared:** a free-tier AWS sandbox account (the author's decision on cost and account), with LocalStack for offline practice; Azure and GCP shown as equivalents in tables.
- **Attack paths as defence:** how leaked keys and IAM escalation lead to breaches is explained from public incident reports and CloudGoat-style training scenarios in the reader's own sandbox, each with its detection and fix.
- **Tools:** AWS CLI, OpenTofu, Checkov, Trivy, Prowler 5, ScoutSuite, and IAM Access Analyzer.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                     | Taught in full in                      |
| ------------------------- | -------------------------------------- |
| Secure development        | Secure Development and DevSecOps (32)  |
| Containers and Kubernetes | Container and Kubernetes Security (35) |
| Identity                  | Identity and Access Management (36)    |
| Incident response         | Incident Response (27)                 |
| Data protection           | Data Security and Backups (33)         |

## Lessons

| #   | Lesson                                                | Outline chapters  | Topics |
| --- | ----------------------------------------------------- | ----------------- | ------ |
| 1   | Shared Responsibility, IAM, Storage, and Networks     | 1, 2, 3, 4        | 16     |
| 2   | Logging, Secrets, Misconfigurations, and Attack Paths | 5, 6, 7, 8        | 16     |
| 3   | IaC, CSPM, Serverless, Response, and a Project        | 9, 10, 11, 12, 13 | 20     |

### Lesson 1 — Shared Responsibility, IAM, Storage, and Networks (chapters 1, 2, 3, 4)

Book sections: 1 IaaS, PaaS, and SaaS; 2 The shared responsibility model; 3 Accounts, subscriptions, and projects; 4 Organisation structure and guardrails; 5 Users, roles, and policies; 6 Least privilege and policy analysis; 7 Federation and SSO; 8 Workload identities; 9 Buckets and blobs; 10 Public access controls; 11 Encryption and object lock; 12 Pre-signed URLs; 13 VPCs and subnets; 14 Security groups and NACLs; 15 Private endpoints; 16 Egress control.

Steps: shared responsibility table; an AWS organisation with guardrails; IAM policies written and analysed; storage public access blocked and object lock; a VPC with private subnets and egress control.

### Lesson 2 — Logging, Secrets, Misconfigurations, and Attack Paths (chapters 5, 6, 7, 8)

Book sections: 1 CloudTrail, Activity Log, and Audit Logs; 2 Flow logs; 3 GuardDuty, Defender for Cloud, and SCC; 4 Alerts that matter; 5 KMS and key policies; 6 Secrets Manager and Key Vault; 7 Rotation; 8 Keys in code and images; 9 Public storage; 10 Over-privileged roles; 11 Open management ports; 12 Missing logging; 13 How cloud breaches happen in public reports; 14 Leaked keys and what they allow; 15 Privilege escalation paths in IAM; 16 Detecting and blocking each path.

Steps: CloudTrail and flow logs on, GuardDuty findings from sample events; KMS key policies and Secrets Manager rotation; misconfigurations found with Prowler; breach patterns from public reports and a training scenario in the reader's sandbox, each with detection and fix.

### Lesson 3 — IaC, CSPM, Serverless, Response, and a Project (chapters 9, 10, 11, 12, 13)

Book sections: 1 Terraform and OpenTofu; 2 Scanning IaC with Checkov and Trivy; 3 Policy as code; 4 State file security; 5 What CSPM does; 6 Prowler and ScoutSuite; 7 CIS cloud benchmarks; 8 Fixing at scale; 9 Functions and their permissions; 10 Event injection; 11 Dependencies in functions; 12 Monitoring functions; 13 Preparing accounts for response; 14 Containing a compromised key; 15 Collecting cloud evidence; 16 Recovery; 17 Baseline review; 18 Fixes as code; 19 Monitoring; 20 Report.

Steps: OpenTofu code scanned with Checkov; policy as code; CSPM with Prowler and ScoutSuite; a Lambda function's permissions and dependencies; a compromised key contained; the project: a sandbox account reviewed, fixed as code, monitored, and reported.

## Promises Between Lessons

| Made in | Promise                    | Kept in                                |
| ------- | -------------------------- | -------------------------------------- |
| 32      | Pipelines and IaC scanning | 3                                      |
| 3       | Kubernetes in the cloud    | Container and Kubernetes Security (35) |
