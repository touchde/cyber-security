# Active Directory Attack and Defense — Lesson Plan

The 15 outline chapters contain 83 distinct topics, grouped into 4 book lessons. Planned on 2026-12-10 for author review.

**Book only:** English `en/book.md` and course lab materials. No slides, scripts, or Khmer at this stage.

**Scope:** Every hands-on exercise is limited to the isolated course lab, synthetic data, and authorized systems. Each lesson pairs observations with detection, mitigation, cleanup, and reporting.

## Lessons

| # | Lesson | Outline chapters | Topics |
|---:|---|---|---:|
| 1 | Domain Structure and Attack-Path Mapping | 1–3 | 15 |
| 2 | Credential and Authentication Risks | 4–6 | 17 |
| 3 | Trust Abuse and Domain-Wide Impact | 7–10 | 23 |
| 4 | Detection, Hardening, and Recovery | 11–15 | 28 |

### Lesson 1 — Domain Structure and Attack-Path Mapping

This lesson covers:
- **Chapter 1: Why Attackers Target Active Directory** (4 topics): identity as control plane — domain assets and trust, common failure patterns — business impact, attack-path versus isolated flaw, defensive objectives.
- **Chapter 2: Domain Architecture and Trust Boundaries** (5 topics): forests, domains, and OUs, users, groups, and computers, domain controllers and replication, authentication flow, trusts and administrative tiers — lab topology.
- **Chapter 3: Safe Domain Enumeration** (6 topics): LDAP object types, users, groups, and computers, SPNs and service accounts, ACL relationships, minimum-privilege collection, audit logging and scope.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 2 — Credential and Authentication Risks

This lesson covers:
- **Chapter 4: Attack-Path Graphs and BloodHound** (6 topics): graph nodes and edges, shortest path versus realistic path, privilege edge meaning, data collection scope, validate graph findings, remove stale exposures.
- **Chapter 5: Credential Exposure and Kerberos Risks** (6 topics): Kerberos tickets and service principals, password storage risks, service account lifecycle, offline cracking cost factors, gMSA and managed identities, detection opportunities.
- **Chapter 6: AS-REP and Service Ticket Risk Models** (5 topics): pre-authentication purpose, service-ticket exposure conditions, synthetic lab-only demonstrations, password strength and rotation, event signals — configuration fixes.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 3 — Trust Abuse and Domain-Wide Impact

This lesson covers:
- **Chapter 7: NTLM Relay Conditions and Defenses** (6 topics): challenge-response flow, signing and channel binding, name-resolution poisoning risk, relay prerequisites, SMB and LDAP protections, disablement planning.
- **Chapter 8: Credential Reuse: Hashes, Tickets, and Detection** (6 topics): hashes versus passwords, ticket types and lifetimes, credential reuse conditions, credential guard and protected users, logon telemetry, reset and containment.
- **Chapter 9: Delegation and Service Account Boundaries** (5 topics): unconstrained, constrained, and resource-based delegation, delegation trust, service account privileges, exposure review, safer configuration — monitoring.
- **Chapter 10: Certificate Services Misconfiguration Risks** (6 topics): CA and template roles, enrollment permissions, EKUs and issuance policy, template review, certificate lifecycle, defensive auditing and remediation.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 4 — Detection, Hardening, and Recovery

This lesson covers:
- **Chapter 11: Replication Rights and Domain-Wide Impact** (5 topics): directory replication model, replication permissions, sensitive privilege assignments, synthetic impact demonstration — event monitoring, recovery and credential rotation.
- **Chapter 12: Hybrid Identity and Entra ID Boundaries** (5 topics): sync architecture, cloud and on-prem identity paths, privileged role separation, token and device trust — conditional access, hybrid incident containment.
- **Chapter 13: Detecting Domain Abuse** (6 topics): Windows event sources, authentication patterns, directory changes, identity sensors, baselining and false positives, detection-to-response workflow.
- **Chapter 14: Tiered Administration and Recovery** (6 topics): administrative tier model, PAW and privileged access, domain controller hardening, backup and recovery, break-glass accounts, continuous review.
- **Chapter 15: Practical Project: Assess and Defend the Lab Domain** (6 topics): scope and rules, domain inventory, prioritized attack paths, validate detections, apply hardening, retest and report.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

## Cross-Course Boundaries

| Topic | Full treatment |
|---|---|
| Foundational networking, operating systems, and scripting | Courses 02–07 |
| Detection, incident response, and remediation operations | Courses 22–30 |
| Course-specific deeper material | See the course README prerequisites and related courses |
