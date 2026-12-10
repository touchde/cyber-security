# Cyber Threat Intelligence — Lesson Plan

How the 10 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 10 chapters with 54 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Security Operations (SOC) (25). The learner leaves able to run the intelligence lifecycle from requirements; tell indicators from TTPs and use the Pyramid of Pain and Diamond Model; collect and judge open sources; describe actors and campaigns without over-claiming attribution; map reports to ATT&CK; share with STIX, TAXII, and MISP under TLP; write reports with estimative language; and feed intelligence into detection.

**Decisions (2026-12-10):**

- **Public sources only:** vendor and government reports (CISA, Cambodia's CamCERT where available, ASEAN CERTs), ATT&CK group pages, and free feeds; dated.
- **Platforms:** MISP 2.5 (`cs-cti-misp` on 59300) and OpenCTI 7 named; STIX 2.1 objects written with Python.
- **Actor profile:** a public, well-documented group, profiled from public reports only.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic            | Taught in full in                             |
| ---------------- | --------------------------------------------- |
| OSINT techniques | OSINT: Open-Source Intelligence (10)          |
| SOC use          | Security Operations (SOC) (25)                |
| Detections       | Detection Engineering and Threat Hunting (26) |
| Malware reports  | Malware Analysis (29)                         |
| Dark web sources | Anonymity, Privacy, and the Dark Web (31)     |

## Lessons

| #   | Lesson                            | Outline chapters | Topics |
| --- | --------------------------------- | ---------------- | ------ |
| 1   | Intelligence and the Lifecycle    | 1, 2             | 13     |
| 2   | Indicators, TTPs, and Sources     | 3, 4             | 12     |
| 3   | Actors, ATT&CK, and Sharing       | 5, 6, 7          | 15     |
| 4   | Reports, Detection, and a Project | 8, 9, 10         | 14     |

### Lesson 1 — Intelligence and the Lifecycle (chapters 1, 2)

Book sections: 1 Data, information, and intelligence; 2 Strategic intelligence; 3 Operational intelligence; 4 Tactical intelligence; 5 Who uses intelligence; 6 Intelligence that changes decisions; 7 Direction and requirements; 8 Priority intelligence requirements; 9 Collection; 10 Processing; 11 Analysis and production; 12 Dissemination; 13 Feedback.

Steps: data against intelligence; strategic, operational, and tactical examples for Mekong Microfinance; users; requirements and PIRs written; collection, processing, analysis, dissemination, and feedback drawn.

### Lesson 2 — Indicators, TTPs, and Sources (chapters 3, 4)

Book sections: 1 Indicators of compromise; 2 Atomic, computed, and behavioural indicators; 3 Tactics, techniques, and procedures; 4 The Pyramid of Pain; 5 The Diamond Model; 6 The cyber kill chain; 7 Vendor reports and blogs; 8 CERTs and government advisories; 9 Free feeds; 10 Rating source reliability: the Admiralty code; 11 Enriching indicators; 12 Tracking infrastructure over time.

Steps: indicators from a public report sorted into atomic, computed, and behavioural; TTPs; the Pyramid of Pain; a Diamond Model; the kill chain; vendor reports, CERT advisories, and free feeds; sources rated with the Admiralty code; indicators enriched by API; infrastructure tracked.

### Lesson 3 — Actors, ATT&CK, and Sharing (chapters 5, 6, 7)

Book sections: 1 Actor types and motives; 2 Naming schemes across vendors; 3 Campaigns in Southeast Asia; 4 Attribution and its limits; 5 Analytic bias; 6 Mapping a report to ATT&CK; 7 Groups and software pages; 8 Comparing actors in Navigator; 9 ATT&CK in planning defences; 10 STIX 2.1 objects and relationships; 11 TAXII feeds; 12 MISP events, attributes, and galaxies; 13 Sharing communities; 14 TLP 2.0; 15 OpenCTI in short.

Steps: actor types and naming tables; a public regional campaign summarised with sources; attribution limits and bias; a report mapped to ATT&CK; actors compared in Navigator; STIX 2.1 objects in Python; a TAXII feed; MISP events, attributes, and galaxies; TLP 2.0; OpenCTI named.

### Lesson 4 — Reports, Detection, and a Project (chapters 8, 9, 10)

Book sections: 1 Report types; 2 Bottom line up front; 3 Estimative language; 4 Sourcing and confidence; 5 Reports for leaders and for analysts; 6 Indicators into the SIEM; 7 Ageing out indicators; 8 TTPs into detections; 9 Hunting from intelligence; 10 Measuring value; 11 Requirements; 12 Collection; 13 Analysis and ATT&CK mapping; 14 The profile.

Steps: report types; BLUF; estimative language; sources and confidence; a short report; indicators into the SIEM with expiry; a TTP into a Sigma rule; a hunt from intelligence; value measured; the project: a public actor profiled.

## Promises Between Lessons

| Made in | Promise              | Kept in                                       |
| ------- | -------------------- | --------------------------------------------- |
| 10      | OSINT tools          | 2                                             |
| 4       | TTPs into detections | Detection Engineering and Threat Hunting (26) |
