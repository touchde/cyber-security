# Governance, Risk, and Compliance — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 11 chapters with 60 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Security Fundamentals (01). The learner leaves able to explain GRC roles; write policies; run a risk assessment and register; map NIST CSF 2.0, ISO 27001, and CIS Controls; explain PCI DSS, data protection, and Cambodian legal duties; prepare for audits; manage third-party risk; plan continuity and recovery; run an awareness programme; and report metrics to leaders.

**Decisions (2026-12-10):**

- **Angkor Dental Clinic and Mekong Microfinance** as the organisations; every document is a template the reader fills in.
- **Tools:** spreadsheets and a free GRC tool (CISO Assistant or Eramba Community) in Docker (`cs-grc-*` on 59410).
- **Law:** Cambodian laws and National Bank of Cambodia rules summarised with dates and links, checked when each lesson starts.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                        | Taught in full in                             |
| ---------------------------- | --------------------------------------------- |
| Fundamentals                 | Security Fundamentals (01)                    |
| Incident response            | Incident Response (27)                        |
| Data protection              | Data Security and Backups (33)                |
| Social engineering awareness | Social Engineering and Physical Security (16) |
| Vulnerability management     | Vulnerability Management (24)                 |

## Lessons

| #   | Lesson                                       | Outline chapters | Topics |
| --- | -------------------------------------------- | ---------------- | ------ |
| 1   | GRC, Policies, and Risk                      | 1, 2, 3          | 19     |
| 2   | Frameworks and Compliance                    | 4, 5             | 11     |
| 3   | Audits, Vendors, and Continuity              | 6, 7, 8          | 16     |
| 4   | Awareness, Metrics, and a Security Programme | 9, 10, 11        | 14     |

### Lesson 1 — GRC, Policies, and Risk (chapters 1, 2, 3)

Book sections: 1 Governance; 2 Risk; 3 Compliance; 4 Roles: board, CISO, risk owners; 5 GRC in small organisations; 6 GRC tools; 7 Policies, standards, procedures, and guidelines; 8 Writing a policy people follow; 9 Acceptable use policy; 10 Access control policy; 11 Information classification policy; 12 Approval, exceptions, and reviews; 13 Assets, threats, vulnerabilities, and impact; 14 Risk appetite and tolerance; 15 Qualitative risk assessment; 16 Quantitative risk and FAIR in short; 17 Risk registers; 18 Treatment: avoid, reduce, transfer, accept; 19 Reporting risk.

Steps: GRC roles for a clinic; tools; a policy hierarchy; acceptable use, access control, and classification policies written; approvals and exceptions; a risk assessment for the clinic with appetite, qualitative scoring, FAIR in short, a register, treatments, and a risk report.

### Lesson 2 — Frameworks and Compliance (chapters 4, 5)

Book sections: 1 NIST CSF 2.0 functions and profiles; 2 ISO/IEC 27001:2022 clauses; 3 ISO 27001 Annex A controls; 4 CIS Controls v8.1 and implementation groups; 5 Choosing a framework; 6 Mapping frameworks to each other; 7 PCI DSS 4.0; 8 Data protection laws and GDPR as a reference; 9 Cambodian laws and regulations; 10 National Bank of Cambodia rules for banks; 11 Contracts and customer requirements.

Steps: a CSF 2.0 profile; ISO 27001 clauses and Annex A; CIS implementation groups; choosing and mapping frameworks in a GRC tool; PCI DSS scope for Mekong Microfinance; data protection duties; Cambodian laws and NBC rules; contract requirements.

### Lesson 3 — Audits, Vendors, and Continuity (chapters 6, 7, 8)

Book sections: 1 Internal and external audits; 2 Certification audits; 3 Collecting evidence; 4 Findings and corrective actions; 5 Continuous compliance; 6 Vendor inventories; 7 Tiering vendors; 8 Questionnaires and assessments; 9 Contracts and SLAs; 10 Monitoring suppliers; 11 Cloud and SaaS providers; 12 Business impact analysis; 13 RPO and RTO; 14 Continuity plans; 15 DR strategies; 16 Exercises.

Steps: audit types and a certification audit; evidence collected; corrective actions; continuous compliance; a vendor inventory, tiers, a questionnaire, contract clauses, monitoring, and SaaS providers; a business impact analysis with RPO and RTO, a continuity plan, DR strategies, and an exercise.

### Lesson 4 — Awareness, Metrics, and a Security Programme (chapters 9, 10, 11)

Book sections: 1 What changes behaviour; 2 Programme design; 3 Role-based training; 4 Phishing simulations with consent and care; 5 Measuring awareness; 6 Good and bad metrics; 7 KPIs and KRIs; 8 Dashboards for leaders; 9 Telling a story with data; 10 Assessment; 11 Policies; 12 Risk register; 13 Roadmap; 14 Board report.

Steps: an awareness programme with role-based training and careful phishing simulations; KPIs and KRIs; a leadership dashboard; the project: a security programme for the clinic with policies, a register, a roadmap, and a board report.

## Promises Between Lessons

| Made in | Promise        | Kept in                |
| ------- | -------------- | ---------------------- |
| 01      | Core concepts  | 1                      |
| 3       | Incident plans | Incident Response (27) |
