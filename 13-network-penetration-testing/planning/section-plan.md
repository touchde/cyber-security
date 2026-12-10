# Network Penetration Testing — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 14 chapters with 78 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Web Application Security (11). The learner leaves able to run a scoped lab assessment from rules of engagement to retest: discover and enumerate lab hosts, validate scanner findings, use Metasploit only against a deliberately vulnerable lab VM, review credential and privilege controls, test segmentation, clean up, and write a report whose findings each carry evidence, detection, and remediation.

**Decisions (2026-12-10):**

- **Own lab only:** the course 08 lab on `10.66.0.0/24` with Metasploitable-style training VMs and `cs-netpent-*` containers on 59130–59139; no public IP addresses.
- **Tools:** Nmap, Greenbone/OpenVAS, Metasploit Framework, and Hydra against synthetic lab accounts only; LinPEAS and PrivescCheck used as configuration reviews.
- **Every finding paired:** each observation is shown with the log or alert it creates in the lab SIEM and the fix that closes it.
- **Bounded detail:** the course follows the outline level; no new payloads or evasion.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                    | Taught in full in                        |
| ------------------------ | ---------------------------------------- |
| Networking               | Networking for Security (04)             |
| The lab                  | Building a Home Lab (08)                 |
| Web testing              | Web Application Security (11)            |
| Active Directory         | Active Directory Attack and Defense (14) |
| Vulnerability management | Vulnerability Management (25)            |

## Lessons

| #   | Lesson                                           | Outline chapters | Topics |
| --- | ------------------------------------------------ | ---------------- | ------ |
| 1   | Engagement, Evidence, and Discovery              | 1, 2, 3          | 15     |
| 2   | Enumeration, Validation, and Metasploit          | 4, 5, 6          | 17     |
| 3   | Credentials, Shells, and Privilege Boundaries    | 7, 8, 9, 10      | 24     |
| 4   | Segmentation, Clean-Up, Reporting, and a Project | 11, 12, 13, 14   | 22     |

### Lesson 1 — Engagement, Evidence, and Discovery (chapters 1, 2, 3)

Book sections: 1 Assessment types; 2 Authorisation and named contacts; 3 Scope boundaries and exclusions; 4 Objectives and success criteria; 5 Stop conditions and escalation; 6 Isolated topology and target inventory; 7 Test windows and rate limits; 8 Evidence logs and timestamps; 9 Data minimisation and retention; 10 ARP and ICMP discovery; 11 TCP and UDP scan trade-offs; 12 Port states and filtering; 13 Service and version detection limits; 14 Scan profiles and rate control; 15 Interpreting XML output.

Steps: assessment types; a rules-of-engagement template filled in for the lab with contacts, exclusions, and stop conditions; the isolated topology, target inventory, rate limits, and an evidence log; Nmap discovery and scan trade-offs against lab hosts, with XML output read and the scans seen in the lab's firewall logs.

### Lesson 2 — Enumeration, Validation, and Metasploit (chapters 4, 5, 6)

Book sections: 1 Banner and protocol evidence; 2 DNS and directory services; 3 SMB and file shares; 4 SSH and remote administration; 5 Web and database exposure; 6 Corroborating service identity; 7 Asset and software inventory; 8 Scanner coverage and blind spots; 9 CVE and CVSS interpretation; 10 False-positive triage; 11 Safe manual validation; 12 Remediation evidence; 13 Framework modules and data model; 14 Target selection and scope check; 15 Auxiliary validation modules; 16 A controlled demonstration on a deliberately vulnerable VM; 17 Sessions, clean-up, and the telemetry they leave.

Steps: service evidence for DNS, SMB, SSH, web, and databases on lab hosts; a Greenbone scan; CVSS, blind spots, and false-positive triage; validation and remediation evidence; Metasploit's data model, scope checks, and auxiliary modules; one controlled demonstration on a deliberately vulnerable VM, then sessions closed and the telemetry reviewed.

### Lesson 3 — Credentials, Shells, and Privilege Boundaries (chapters 7, 8, 9, 10)

Book sections: 1 Online guessing against offline auditing; 2 Synthetic account setup; 3 Lockout and rate-limit risks; 4 Password hash formats and salts; 5 Password manager and MFA controls; 6 Account monitoring; 7 Interactive and non-interactive shells; 8 Bind and reverse connections as concepts; 9 Seeing callbacks in firewall logs; 10 Ending sessions and safer ways to validate; 11 The lab-only network path; 12 Users, groups, and sudo policy; 13 File capabilities and permissions; 14 Services and scheduled tasks; 15 Secrets and environment exposure; 16 Patch and configuration checks; 17 Audit evidence; 18 Tokens and integrity levels; 19 Service permissions; 20 Scheduled tasks and startup locations; 21 Local groups and privileges; 22 Local administrator hygiene and LAPS; 23 Credential protection controls; 24 Event-log evidence.

Steps: online guessing against offline auditing on synthetic accounts; lockout and rate limits; hash formats; MFA and password managers; account monitoring; shell types and callbacks as concepts, seen in firewall logs; Linux sudo, capabilities, services, and secrets reviewed; Windows tokens, services, tasks, groups, LAPS, and credential protection reviewed with event-log evidence.

### Lesson 4 — Segmentation, Clean-Up, Reporting, and a Project (chapters 11, 12, 13, 14)

Book sections: 1 Routing against tunnelling; 2 Trust boundaries and allowed paths; 3 Multi-interface lab topology; 4 A reachability matrix with firewall logging; 5 Segmentation remediation; 6 Removing temporary accounts and artefacts; 7 Stopping sessions and restoring snapshots; 8 Verifying integrity and retesting fixes; 9 Keeping minimum evidence; 10 Executive summary; 11 Finding structure and severity; 12 Reproducible evidence; 13 Impact without exaggeration; 14 Prioritised remediation; 15 Retest results and limitations; 16 Rules of engagement; 17 Scoped asset list; 18 Staged assessment plan; 19 Evidence index; 20 Findings and remediation; 21 Clean-up checklist; 22 Final report and debrief.

Steps: routing against tunnelling; trust boundaries; a reachability matrix with firewall logging; segmentation fixes; clean-up, snapshot restore, and retest; a report with summary, severity, evidence, impact, and remediation; the project: a full lab pentest from rules of engagement to debrief.

## Promises Between Lessons

| Made in | Promise                  | Kept in                                  |
| ------- | ------------------------ | ---------------------------------------- |
| 08      | The lab                  | 1                                        |
| 4       | Vulnerability management | Vulnerability Management (25)            |
| 3       | Active Directory         | Active Directory Attack and Defense (14) |
