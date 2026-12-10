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

| #   | Lesson                             | Outline chapters | Topics |
| --- | ---------------------------------- | ---------------- | ------ |
| 1   | GRC, Policies, and Risk            | 1, 2, 3          | 19     |
| 2   | Frameworks, Compliance, and Audits | 4, 5, 6          | 16     |
| 3   | Vendors, Continuity, and Awareness | 7, 8, 9          | 16     |
| 4   | Metrics and a Security Programme   | 10, 11           | 9      |

### Lesson 1 — GRC, Policies, and Risk (chapters 1, 2, 3)

Book sections: 1 Governance; 2 Risk; 3 Compliance; 4 Roles: board, CISO, risk owners; 5 GRC in small organisations; 6 GRC tools; 7 Policies, standards, procedures, and guidelines; 8 Writing a policy people follow; 9 Acceptable use policy; 10 Access control policy; 11 Information classification policy; 12 Approval, exceptions, and reviews; 13 Assets, threats, vulnerabilities, and impact; 14 Risk appetite and tolerance; 15 Qualitative risk assessment; 16 Quantitative risk and FAIR in short; 17 Risk registers; 18 Treatment: avoid, reduce, transfer, accept; 19 Reporting risk.

Steps: GRC roles for a clinic; tools; a policy hierarchy; acceptable use, access control, and classification policies written; approvals and exceptions; a risk assessment for the clinic with appetite, qualitative scoring, FAIR in short, a register, treatments, and a risk report.

### Lesson 2 — Frameworks, Compliance, and Audits (chapters 4, 5, 6)

Book sections: 1 NIST CSF 2.0 functions and profiles; 2 ISO/IEC 27001:2022 clauses; 3 ISO 27001 Annex A controls; 4 CIS Controls v8.1 and implementation groups; 5 Choosing a framework; 6 Mapping frameworks to each other; 7 PCI DSS 4.0; 8 Data protection laws and GDPR as a reference; 9 Cambodian laws and regulations; 10 National Bank of Cambodia rules for banks; 11 Contracts and customer requirements; 12 Internal and external audits; 13 Certification audits; 14 Collecting evidence; 15 Findings and corrective actions; 16 Continuous compliance.

Steps: a CSF 2.0 profile; ISO 27001 clauses and Annex A; CIS implementation groups; choosing and mapping frameworks in a GRC tool; PCI DSS scope for Mekong Microfinance; data protection duties; Cambodian laws and NBC rules; contract requirements. Audit types and a certification audit; evidence collected; corrective actions; continuous compliance.

### Lesson 3 — Vendors, Continuity, and Awareness (chapters 7, 8, 9)

Book sections: 1 Vendor inventories; 2 Tiering vendors; 3 Questionnaires and assessments; 4 Contracts and SLAs; 5 Monitoring suppliers; 6 Cloud and SaaS providers; 7 Business impact analysis; 8 RPO and RTO; 9 Continuity plans; 10 DR strategies; 11 Exercises; 12 What changes behaviour; 13 Programme design; 14 Role-based training; 15 Phishing simulations with consent and care; 16 Measuring awareness.

Steps: a vendor inventory, tiers, a questionnaire, contract clauses, monitoring, and SaaS providers; a business impact analysis with RPO and RTO, a continuity plan, DR strategies, and an exercise; an awareness programme with role-based training and careful phishing simulations.

### Lesson 4 — Metrics and a Security Programme (chapters 10, 11)

Book sections: 1 Good and bad metrics; 2 KPIs and KRIs; 3 Dashboards for leaders; 4 Telling a story with data; 5 Assessment; 6 Policies; 7 Risk register; 8 Roadmap; 9 Board report.

Steps: KPIs and KRIs; a leadership dashboard; the project: a security programme for the clinic with an assessment, policies, a register, a roadmap, and a board report.

## Promises Between Lessons

| Made in | Promise        | Kept in                |
| ------- | -------------- | ---------------------- |
| 01      | Core concepts  | 1                      |
| 3       | Incident plans | Incident Response (27) |
