# Cloud Security — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 67 topics, merged into 4 lessons.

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

| #   | Lesson                                         | Outline chapters  | Topics |
| --- | ---------------------------------------------- | ----------------- | ------ |
| 1   | Shared Responsibility and IAM                  | 1, 2              | 13     |
| 2   | Storage, Networks, and Logging                 | 3, 4, 5           | 18     |
| 3   | Secrets, Misconfigurations, and Attack Paths   | 6, 7, 8           | 14     |
| 4   | IaC, CSPM, Serverless, Response, and a Project | 9, 10, 11, 12, 13 | 22     |

### Lesson 1 — Shared Responsibility and IAM (chapters 1, 2)

Book sections: 1 IaaS, PaaS, and SaaS; 2 Regions and availability zones; 3 The shared responsibility model; 4 Accounts, subscriptions, and projects; 5 Organisation structure and guardrails; 6 AWS, Azure, and Google Cloud compared; 7 Users, groups, and roles; 8 Policies and how they are evaluated; 9 Least privilege and IAM Access Analyzer; 10 Federation and SSO; 11 Workload identities; 12 Root accounts and break-glass access; 13 MFA everywhere.

Steps: service models; regions; the shared responsibility table; an AWS organisation with guardrails; Azure and GCP equivalents; IAM users, groups, and roles; policy evaluation; IAM Access Analyzer; federation and SSO; workload identities; root and break-glass; MFA.

### Lesson 2 — Storage, Networks, and Logging (chapters 3, 4, 5)

Book sections: 1 Buckets and blobs; 2 Block Public Access; 3 Bucket policies; 4 Encryption; 5 Object lock and versioning; 6 Pre-signed URLs; 7 VPCs and subnets; 8 Security groups; 9 Network ACLs; 10 Private endpoints; 11 Egress control; 12 Web application firewalls; 13 CloudTrail, Activity Log, and Audit Logs; 14 Flow logs; 15 Config and resource history; 16 GuardDuty, Defender for Cloud, and SCC; 17 Alerts that matter; 18 Central log accounts.

Steps: Block Public Access, bucket policies, encryption, object lock, and pre-signed URLs; a VPC with private subnets, security groups, NACLs, private endpoints, egress control, and a WAF; CloudTrail, flow logs, and Config on; GuardDuty findings from sample events; a central log account.

### Lesson 3 — Secrets, Misconfigurations, and Attack Paths (chapters 6, 7, 8)

Book sections: 1 KMS and key policies; 2 Secrets Manager and Key Vault; 3 Rotation; 4 Keys in code and images; 5 Public storage; 6 Over-privileged roles; 7 Open management ports; 8 Missing logging; 9 Unencrypted resources; 10 Exposed metadata services; 11 How cloud breaches happen in public reports; 12 Leaked keys and what they allow; 13 Privilege escalation paths in IAM; 14 Detecting and blocking each path.

Steps: KMS key policies and Secrets Manager rotation; keys found in code and images; misconfigurations found with Prowler; IMDSv2; breach patterns from public reports and a training scenario in the reader's sandbox, each with detection and fix.

### Lesson 4 — IaC, CSPM, Serverless, Response, and a Project (chapters 9, 10, 11, 12, 13)

Book sections: 1 Terraform and OpenTofu; 2 Scanning IaC with Checkov and Trivy; 3 Policy as code; 4 State file security; 5 Drift; 6 What CSPM does; 7 Prowler; 8 ScoutSuite; 9 CIS cloud benchmarks; 10 Fixing at scale; 11 Functions and their permissions; 12 Event injection; 13 Dependencies in functions; 14 Monitoring functions; 15 Preparing accounts for response; 16 Containing a compromised key; 17 Collecting cloud evidence; 18 Recovery; 19 Baseline review; 20 Fixes as code; 21 Monitoring; 22 Report.

Steps: OpenTofu code scanned with Checkov and Trivy; policy as code; state security; drift; CSPM with Prowler and ScoutSuite against CIS; a Lambda function's permissions, inputs, and dependencies; a compromised key contained and evidence collected; the project: a sandbox account reviewed, fixed as code, monitored, and reported.

## Promises Between Lessons

| Made in | Promise                    | Kept in                                |
| ------- | -------------------------- | -------------------------------------- |
| 32      | Pipelines and IaC scanning | 4                                      |
| 4       | Kubernetes in the cloud    | Container and Kubernetes Security (35) |
