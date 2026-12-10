# Incident Response — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 12 lessons became 12 chapters with 48 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Security Operations (SOC) (25). The learner leaves able to declare and rate an incident; follow NIST SP 800-61 Rev. 3; write a plan and playbooks; scope and build timelines with Velociraptor; contain, eradicate, and recover; handle ransomware, phishing, account takeover, and cloud incidents; communicate and meet notification duties; run blameless reviews; and run a tabletop exercise.

**Decisions (2026-12-10):**

- **Simulated incidents in the lab:** benign stand-ins (a harmless program that renames copies of test files to imitate ransomware, a lab mailbox with a reported phishing email, a leaked lab cloud key) so every step has real evidence without real malware.
- **Tools:** Velociraptor 0.77, the course 25 SOC, TheHive or DFIR-IRIS, and cloud audit logs.
- **Law:** Cambodia's notification duties in short, dated, with GDPR as a common reference.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic          | Taught in full in                     |
| -------------- | ------------------------------------- |
| SOC and alerts | Security Operations (SOC) (25)        |
| Forensics      | Digital Forensics (28)                |
| Malware        | Malware Analysis (29)                 |
| Backups        | Data Security and Backups (33)        |
| Cloud          | Cloud Security (34)                   |
| Compliance     | Governance, Risk, and Compliance (41) |

## Lessons

| #   | Lesson                                              | Outline chapters | Topics |
| --- | --------------------------------------------------- | ---------------- | ------ |
| 1   | Incidents, the Lifecycle, Preparation, and Analysis | 1, 2, 3, 4       | 16     |
| 2   | Containment, Recovery, Ransomware, and Phishing     | 5, 6, 7, 8       | 16     |
| 3   | Cloud, Communication, Lessons, and a Tabletop       | 9, 10, 11, 12    | 16     |

### Lesson 1 — Incidents, the Lifecycle, Preparation, and Analysis (chapters 1, 2, 3, 4)

Book sections: 1 Events, alerts, and incidents; 2 Severity and categories; 3 Who declares an incident; 4 Costs of incidents; 5 NIST SP 800-61 Rev. 3 and CSF 2.0; 6 SANS PICERL compared; 7 Roles in an incident team; 8 Decision-making under pressure; 9 The incident response plan; 10 Playbooks and runbooks; 11 Tools and access ready in advance; 12 Exercises and readiness; 13 Scoping an incident; 14 Timelines; 15 Collecting evidence with Velociraptor; 16 Indicators and pivoting.

Steps: severity rated for five events at Angkor Dental Clinic; the lifecycle drawn; an incident plan and a phishing playbook written; Velociraptor collecting from `win-1` and Ubuntu; a timeline built.

### Lesson 2 — Containment, Recovery, Ransomware, and Phishing (chapters 5, 6, 7, 8)

Book sections: 1 Short-term and long-term containment; 2 Isolating hosts and accounts; 3 Preserving evidence while containing; 4 Containment decisions; 5 Removing the attacker's access; 6 Rebuilding and restoring; 7 Monitoring after recovery; 8 Declaring the incident over; 9 How ransomware incidents unfold; 10 First hours; 11 Backups and restoration; 12 Payment, law enforcement, and decisions; 13 Triage of reported phishing; 14 Finding who clicked; 15 Resetting and revoking sessions; 16 Mailbox rules and OAuth apps.

Steps: a host isolated and an account disabled; evidence preserved first; a rebuild and restore; the simulated ransomware stand-in handled with backups; a reported phishing email traced to recipients, sessions revoked, and a malicious mailbox rule removed.

### Lesson 3 — Cloud, Communication, Lessons, and a Tabletop (chapters 9, 10, 11, 12)

Book sections: 1 Cloud logs for responders; 2 Compromised keys; 3 Containing in the cloud; 4 Cloud evidence; 5 Internal communication; 6 Customers and the public; 7 Regulators and breach notification; 8 Working with lawyers and insurers; 9 The post-incident review; 10 Blameless reviews; 11 Turning lessons into changes; 12 Metrics for response; 13 Designing the scenario; 14 Running the exercise; 15 Capturing decisions; 16 The after-action report.

Steps: a leaked lab cloud key found in audit logs and rotated; a holding statement and notification timeline; a blameless review; the project: a tabletop scenario for Mekong Microfinance run and reported.

## Promises Between Lessons

| Made in | Promise           | Kept in                        |
| ------- | ----------------- | ------------------------------ |
| 25      | Escalated cases   | 1                              |
| 1       | Evidence handling | Digital Forensics (28)         |
| 2       | Backups           | Data Security and Backups (33) |
