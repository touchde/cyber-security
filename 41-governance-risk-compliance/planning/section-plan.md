# Governance, Risk, and Compliance — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 11 lessons became 11 chapters with 44 topics, merged into 3 lessons.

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
| 1   | GRC, Policies, Risk, and Frameworks          | 1, 2, 3, 4       | 16     |
| 2   | Compliance, Audits, Vendors, and Continuity  | 5, 6, 7, 8       | 16     |
| 3   | Awareness, Metrics, and a Security Programme | 9, 10, 11        | 12     |

### Lesson 1 — GRC, Policies, Risk, and Frameworks (chapters 1, 2, 3, 4)

Book sections: 1 Governance, risk, and compliance; 2 Roles: board, CISO, owners; 3 GRC in small organisations; 4 GRC tools; 5 Policies, standards, and procedures; 6 Writing a policy people follow; 7 Acceptable use and access policies; 8 Policy reviews; 9 Assets, threats, and vulnerabilities; 10 Qualitative and quantitative risk; 11 Risk registers; 12 Treatment: avoid, reduce, transfer, accept; 13 NIST CSF 2.0; 14 ISO/IEC 27001:2022 and Annex A; 15 CIS Controls v8.1; 16 Choosing and mapping frameworks.

Steps: GRC roles for a clinic; a policy hierarchy; an acceptable use policy written; a risk assessment and register for the clinic; CSF 2.0 profile, ISO 27001 Annex A, and CIS Controls mapped in a GRC tool.

### Lesson 2 — Compliance, Audits, Vendors, and Continuity (chapters 5, 6, 7, 8)

Book sections: 1 PCI DSS 4.0; 2 Data protection laws and GDPR; 3 Cambodian laws and regulations; 4 Sector rules for banks; 5 Internal and external audits; 6 Collecting evidence; 7 Findings and corrective actions; 8 Continuous compliance; 9 Vendor inventories; 10 Questionnaires and assessments; 11 Contracts and SLAs; 12 Monitoring suppliers; 13 Business impact analysis; 14 Continuity plans; 15 DR strategies; 16 Exercises.

Steps: PCI DSS scope for Mekong Microfinance; data protection duties; evidence collected for an audit; a vendor questionnaire; a business impact analysis and continuity plan.

### Lesson 3 — Awareness, Metrics, and a Security Programme (chapters 9, 10, 11)

Book sections: 1 What changes behaviour; 2 Programme design; 3 Phishing simulations with consent and care; 4 Measuring awareness; 5 Good and bad metrics; 6 KPIs and KRIs; 7 Dashboards for leaders; 8 Telling a story with data; 9 Assessment; 10 Policies and risk register; 11 Roadmap; 12 Board report.

Steps: an awareness programme designed; KPIs and KRIs; a leadership dashboard; the project: a security programme for the clinic with a roadmap and board report.

## Promises Between Lessons

| Made in | Promise        | Kept in                |
| ------- | -------------- | ---------------------- |
| 01      | Core concepts  | 1                      |
| 2       | Incident plans | Incident Response (27) |
