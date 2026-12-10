# Cyber Threat Intelligence — Lesson Plan

How the 10 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 10 lessons became 10 chapters with 40 topics, merged into 2 lessons.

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

| #   | Lesson                                                     | Outline chapters  | Topics |
| --- | ---------------------------------------------------------- | ----------------- | ------ |
| 1   | Intelligence, the Lifecycle, Indicators, and Sources       | 1, 2, 3, 4        | 16     |
| 2   | Actors, ATT&CK, Sharing, Reports, Detection, and a Project | 5, 6, 7, 8, 9, 10 | 24     |

### Lesson 1 — Intelligence, the Lifecycle, Indicators, and Sources (chapters 1, 2, 3, 4)

Book sections: 1 Data, information, and intelligence; 2 Strategic, operational, and tactical; 3 Who uses intelligence; 4 Intelligence that changes decisions; 5 Requirements; 6 Collection and processing; 7 Analysis and production; 8 Dissemination and feedback; 9 Indicators of compromise; 10 Tactics, techniques, and procedures; 11 The Pyramid of Pain; 12 The Diamond Model; 13 Sources: vendor reports, CERTs, and feeds; 14 Checking reliability; 15 Enriching indicators; 16 Tracking infrastructure.

Steps: three kinds of intelligence with examples for Mekong Microfinance; intelligence requirements written; the lifecycle drawn; indicators and TTPs from a public report; the Pyramid of Pain and a Diamond Model; sources rated for reliability; indicators enriched by API.

### Lesson 2 — Actors, ATT&CK, Sharing, Reports, Detection, and a Project (chapters 5, 6, 7, 8, 9, 10)

Book sections: 1 Actor types and motives; 2 Naming schemes; 3 Campaigns in Southeast Asia; 4 Attribution and its limits; 5 Mapping a report to ATT&CK; 6 Groups and software pages; 7 Comparing actors; 8 ATT&CK in planning defences; 9 STIX 2.1 objects; 10 TAXII feeds; 11 MISP events and attributes; 12 Sharing communities and TLP; 13 Report types; 14 Estimative language; 15 Sourcing and confidence; 16 Reports for leaders and analysts; 17 Indicators into the SIEM; 18 TTPs into detections; 19 Hunting from intelligence; 20 Measuring value; 21 Requirements; 22 Collection; 23 Analysis and ATT&CK mapping; 24 The profile.

Steps: actor types and naming tables; a public campaign in the region summarised with sources; a report mapped to ATT&CK and actors compared in Navigator; MISP events, attributes, and a TAXII feed; STIX 2.1 objects in Python; TLP; a short report with estimative language; indicators into the SIEM and a TTP into a Sigma rule; the project: a public actor profiled.

## Promises Between Lessons

| Made in | Promise              | Kept in                                       |
| ------- | -------------------- | --------------------------------------------- |
| 10      | OSINT tools          | 1                                             |
| 2       | TTPs into detections | Detection Engineering and Threat Hunting (26) |
