# Incident Response — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 12 chapters with 62 topics, merged into 4 lessons.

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

| #   | Lesson                                    | Outline chapters | Topics |
| --- | ----------------------------------------- | ---------------- | ------ |
| 1   | Incidents, the Lifecycle, and Preparation | 1, 2, 3          | 16     |
| 2   | Analysis, Containment, and Recovery       | 4, 5, 6          | 16     |
| 3   | Ransomware, Phishing, and Cloud Incidents | 7, 8, 9          | 16     |
| 4   | Communication, Lessons, and a Tabletop    | 10, 11, 12       | 14     |

### Lesson 1 — Incidents, the Lifecycle, and Preparation (chapters 1, 2, 3)

Book sections: 1 Events, alerts, and incidents; 2 Categories of incidents; 3 Severity levels; 4 Who declares an incident; 5 What incidents cost; 6 NIST SP 800-61 Rev. 3 and CSF 2.0; 7 SANS PICERL compared; 8 Roles in an incident team; 9 The incident commander; 10 Decision-making under pressure; 11 The incident response plan; 12 Playbooks and runbooks; 13 Contact lists and out-of-band communication; 14 Tools and access ready in advance; 15 Logging you will need later; 16 Exercises and readiness.

Steps: events rated for severity at Angkor Dental Clinic; categories; who declares; costs; the lifecycle drawn with CSF 2.0; PICERL compared; roles and the incident commander; an incident plan, a phishing playbook, a contact list, and out-of-band channels; tools, access, and logging readied; a readiness check.

### Lesson 2 — Analysis, Containment, and Recovery (chapters 4, 5, 6)

Book sections: 1 Sources of detection; 2 Scoping an incident; 3 Building a timeline; 4 Collecting evidence with Velociraptor; 5 Indicators and pivoting; 6 Documenting as you go; 7 Short-term and long-term containment; 8 Isolating hosts; 9 Disabling accounts and revoking sessions; 10 Preserving evidence while containing; 11 Containment decisions and their costs; 12 Removing the attacker's access; 13 Rebuilding against cleaning; 14 Restoring from backups; 15 Monitoring after recovery; 16 Declaring the incident over.

Steps: detection sources; scoping; Velociraptor collecting from `win-1` and Ubuntu; a timeline; indicators pivoted; notes kept; a host isolated, an account disabled, sessions revoked, evidence preserved first; rebuild against clean; a restore; monitoring after recovery; closing the incident.

### Lesson 3 — Ransomware, Phishing, and Cloud Incidents (chapters 7, 8, 9)

Book sections: 1 How ransomware incidents unfold; 2 The first hours; 3 Scoping encryption and data theft; 4 Backups and restoration; 5 Payment, law enforcement, and decisions; 6 Decryptors and No More Ransom; 7 Triage of reported phishing; 8 Finding who received and clicked; 9 Removing emails from mailboxes; 10 Resetting passwords and revoking sessions; 11 Mailbox rules and OAuth apps; 12 Business email compromise and payments; 13 Cloud logs for responders; 14 Compromised access keys; 15 Containing in the cloud; 16 Cloud evidence and snapshots.

Steps: the harmless ransomware stand-in handled: first hours, scoping, backups, payment and law-enforcement decisions, and No More Ransom; a reported phishing email traced to recipients, removed, passwords reset, sessions revoked, a malicious mailbox rule and an OAuth app removed; a payment-change email checked; a leaked lab cloud key found in audit logs, rotated, and evidence snapshotted.

### Lesson 4 — Communication, Lessons, and a Tabletop (chapters 10, 11, 12)

Book sections: 1 Internal communication; 2 Customers and the public; 3 Regulators and breach notification; 4 Cambodian duties and GDPR as a reference; 5 Working with lawyers and insurers; 6 The post-incident review; 7 Blameless reviews; 8 Turning lessons into changes; 9 Metrics for response; 10 Designing the scenario; 11 Injects and timing; 12 Running the exercise; 13 Capturing decisions; 14 The after-action report.

Steps: internal and public messages; a notification timeline with Cambodian duties and GDPR; lawyers and insurers; a blameless review and its changes; response metrics; the project: a tabletop scenario for Mekong Microfinance with injects, run and reported.

## Promises Between Lessons

| Made in | Promise           | Kept in                        |
| ------- | ----------------- | ------------------------------ |
| 25      | Escalated cases   | 2                              |
| 2       | Evidence handling | Digital Forensics (28)         |
| 3       | Backups           | Data Security and Backups (33) |
