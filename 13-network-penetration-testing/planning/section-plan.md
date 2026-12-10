# Network Penetration Testing — Lesson Plan

The 14 outline chapters contain 72 distinct topics, grouped into 4 book lessons. Planned on 2026-12-10 for author review.

**Book only:** English `en/book.md` and course lab materials. No slides, scripts, or Khmer at this stage.

**Scope:** Every hands-on exercise is limited to the isolated course lab, synthetic data, and authorized systems. Each lesson pairs observations with detection, mitigation, cleanup, and reporting.

## Lessons

| # | Lesson | Outline chapters | Topics |
|---:|---|---|---:|
| 1 | Engagement, Scope, and Reconnaissance | 1–3 | 15 |
| 2 | Services, Scanning, and Validation | 4–6 | 17 |
| 3 | Credential and Privilege Risks | 7–10 | 19 |
| 4 | Reporting and the Full Lab Assessment | 11–14 | 21 |

### Lesson 1 — Engagement, Scope, and Reconnaissance

This lesson covers:
- **Chapter 1: The Pentest Process and Rules of Engagement** (4 topics): assessment types — authorization and named contacts, scope boundaries and exclusions, objectives and success criteria, stop conditions and escalation.
- **Chapter 2: Lab Scope, Safety, and Evidence Handling** (5 topics): isolated topology and routes, target inventory, test windows and rate limits, evidence logs and timestamps, data minimization and retention.
- **Chapter 3: Host Discovery and Nmap Scanning** (6 topics): ARP and ICMP discovery, TCP and UDP scan trade-offs, port states and filtering, service/version detection limits, scan profiles and rate control, interpreting XML output.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 2 — Services, Scanning, and Validation

This lesson covers:
- **Chapter 4: Service Enumeration** (6 topics): banner and protocol evidence, DNS and directory services, SMB and file shares, SSH and remote administration, web and database exposure, corroborating service identity.
- **Chapter 5: Vulnerability Assessment and Validation** (5 topics): asset and software inventory, scanner coverage and blind spots, CVE and CVSS interpretation, false-positive triage, safe manual validation — remediation evidence.
- **Chapter 6: Metasploit in a Deliberately Vulnerable Lab** (6 topics): framework modules and data model, target selection and scope check, auxiliary validation modules, controlled exploit demonstration, session handling and cleanup, defensive telemetry.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 3 — Credential and Privilege Risks

This lesson covers:
- **Chapter 7: Password Testing and Credential Hygiene** (5 topics): online guessing versus offline auditing, synthetic account setup — lockout and rate-limit risks, password hash formats and salts, password manager and MFA controls, account monitoring.
- **Chapter 8: Understanding Shell Types and Safe Lab Callbacks** (4 topics): interactive and non-interactive shells, bind and reverse connection concepts — lab-only network path, callback visibility in firewall logs, session termination — safer alternatives for validation.
- **Chapter 9: Linux Privilege Boundaries** (5 topics): users, groups, and sudo policy, file capabilities and permissions, services and scheduled tasks, secrets and environment exposure, patch and configuration checks — audit evidence.
- **Chapter 10: Windows Privilege Boundaries** (5 topics): tokens and integrity levels — service permissions, scheduled tasks and startup locations, local groups and privileges, credential protection controls, event-log evidence.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 4 — Reporting and the Full Lab Assessment

This lesson covers:
- **Chapter 11: Pivoting Concepts and Segmentation Tests** (5 topics): routing versus tunnelling concepts, trust boundaries and allowed paths, multi-interface lab topology, reachability matrix — firewall logging, segmentation remediation.
- **Chapter 12: Post-Assessment Cleanup and Retesting** (4 topics): remove temporary accounts and artifacts, stop lab services and sessions — restore snapshots, verify target integrity — retest fixes, preserve minimum evidence.
- **Chapter 13: Reporting and Remediation** (5 topics): executive summary — finding structure and severity, reproducible evidence, impact without exaggeration, prioritized remediation, retest results and limitations.
- **Chapter 14: Practical Project: A Full Lab Pentest** (7 topics): rules of engagement, scoped asset list, staged assessment plan, evidence index, findings and remediation, cleanup checklist, final report and debrief.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

## Cross-Course Boundaries

| Topic | Full treatment |
|---|---|
| Foundational networking, operating systems, and scripting | Courses 02–07 |
| Detection, incident response, and remediation operations | Courses 22–30 |
| Course-specific deeper material | See the course README prerequisites and related courses |
