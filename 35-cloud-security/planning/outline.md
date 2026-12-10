# CLOUD SECURITY — TABLE OF CONTENTS

Securing AWS, Azure, and Google Cloud accounts: shared responsibility, IAM, storage, networks, logging and monitoring, secrets and keys, common misconfigurations, how cloud environments are attacked and defended, infrastructure as code, posture management, serverless, and cloud incident response.

**Before this course:** Secure Development and DevSecOps.

## Chapter 1: Cloud Basics and Shared Responsibility

1. IaaS, PaaS, and SaaS
2. Regions and availability zones
3. The shared responsibility model
4. Accounts, subscriptions, and projects
5. Organisation structure and guardrails
6. AWS, Azure, and Google Cloud compared

## Chapter 2: Cloud Identity and IAM

1. Users, groups, and roles
2. Policies and how they are evaluated
3. Least privilege and IAM Access Analyzer
4. Federation and SSO
5. Workload identities
6. Root accounts and break-glass access
7. MFA everywhere

## Chapter 3: Storage Security

1. Buckets and blobs
2. Block Public Access
3. Bucket policies
4. Encryption
5. Object lock and versioning
6. Pre-signed URLs

## Chapter 4: Cloud Network Security

1. VPCs and subnets
2. Security groups
3. Network ACLs
4. Private endpoints
5. Egress control
6. Web application firewalls

## Chapter 5: Logging and Monitoring

1. CloudTrail, Activity Log, and Audit Logs
2. Flow logs
3. Config and resource history
4. GuardDuty, Defender for Cloud, and SCC
5. Alerts that matter
6. Central log accounts

## Chapter 6: Secrets and Key Management

1. KMS and key policies
2. Secrets Manager and Key Vault
3. Rotation
4. Keys in code and images

## Chapter 7: Common Misconfigurations

1. Public storage
2. Over-privileged roles
3. Open management ports
4. Missing logging
5. Unencrypted resources
6. Exposed metadata services

## Chapter 8: Attacking Cloud Environments

1. How cloud breaches happen in public reports
2. Leaked keys and what they allow
3. Privilege escalation paths in IAM
4. Detecting and blocking each path

## Chapter 9: Infrastructure as Code Security

1. Terraform and OpenTofu
2. Scanning IaC with Checkov and Trivy
3. Policy as code
4. State file security
5. Drift

## Chapter 10: Cloud Security Posture Management

1. What CSPM does
2. Prowler
3. ScoutSuite
4. CIS cloud benchmarks
5. Fixing at scale

## Chapter 11: Serverless Security

1. Functions and their permissions
2. Event injection
3. Dependencies in functions
4. Monitoring functions

## Chapter 12: Cloud Incident Response

1. Preparing accounts for response
2. Containing a compromised key
3. Collecting cloud evidence
4. Recovery

## Chapter 13: Practical Project: Secure a Cloud Account

1. Baseline review
2. Fixes as code
3. Monitoring
4. Report
