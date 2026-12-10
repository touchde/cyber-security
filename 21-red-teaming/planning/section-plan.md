# Red Teaming and Adversary Emulation — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 61 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Active Directory Attack and Defense (14). The learner leaves able to explain what a red team proves; plan an engagement with authorisation, deconfliction, and stop rules; build a threat-informed emulation plan from ATT&CK; explain how common behaviours look in telemetry and which controls stop them; run Caldera and Atomic Red Team safely in an isolated lab; run purple-team sessions that improve detections; and report results to leaders.

**Decisions (2026-12-10):**

- **Emulation, not intrusion:** MITRE Caldera 5.3 and Atomic Red Team run only in the isolated lab (`cs-red-*` on 59210–59219) against the reader's own VMs, with the course 25 SOC watching.
- **Public threat profiles:** emulation plans from MITRE's Center for Threat-Informed Defense and ATT&CK group pages.
- **Every behaviour paired with detection:** each simulated behaviour is shown in the SIEM and EDR, then tuned in a purple-team session tracked in VECTR.
- **No public infrastructure:** nothing in the course is reachable from the internet.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic               | Taught in full in                             |
| ------------------- | --------------------------------------------- |
| Network testing     | Network Penetration Testing (13)              |
| Active Directory    | Active Directory Attack and Defense (14)      |
| The SOC             | Security Operations (SOC) (25)                |
| Detections          | Detection Engineering and Threat Hunting (26) |
| Threat intelligence | Cyber Threat Intelligence (30)                |

## Lessons

| #   | Lesson                                   | Outline chapters | Topics |
| --- | ---------------------------------------- | ---------------- | ------ |
| 1   | Red Teams, Planning, and Emulation Plans | 1, 2, 3          | 16     |
| 2   | Behaviours and the Lab Platform          | 4, 5, 6, 7, 8    | 20     |
| 3   | Safety, Detection, and Purple Teaming    | 9, 10, 11        | 14     |
| 4   | Reporting and a Project                  | 12, 13           | 11     |

### Lesson 1 — Red Teams, Planning, and Emulation Plans (chapters 1, 2, 3)

Book sections: 1 What a red team is for; 2 Red team against penetration test; 3 Purple teams; 4 Stakeholders and the white team; 5 Measuring what a red team proves; 6 Written authorisation; 7 Objectives and exclusions; 8 Safety contacts, stop words, and deconfliction; 9 Schedules and change windows; 10 Data handling; 11 Rules-of-engagement templates; 12 Choosing a threat profile from intelligence; 13 Selecting ATT&CK techniques; 14 Emulation plan formats: MITRE CTID plans; 15 Prerequisites and safety review; 16 Limits of ATT&CK mapping.

Steps: red team, pentest, and purple team compared; the white team; what success measures; a rules-of-engagement template filled in for the lab with stop words and deconfliction; a threat profile chosen from a public CTID emulation plan; techniques selected in ATT&CK Navigator; prerequisites and safety review.

### Lesson 2 — Behaviours and the Lab Platform (chapters 4, 5, 6, 7, 8)

Book sections: 1 Common initial-access behaviours in public reports; 2 Simulating delivery safely; 3 Telemetry it leaves; 4 Preventive controls; 5 What C2 is; 6 How C2 traffic is detected on networks; 7 Caldera as an emulation platform; 8 Framework risk review; 9 A non-routable lab topology; 10 Caldera server and agents in the lab; 11 Logging and shutdown; 12 Verifying nothing is reachable from outside; 13 Persistence categories in ATT&CK; 14 Telemetry from startup items, services, and tasks; 15 Benign simulations with Atomic Red Team; 16 Clean-up and recovery; 17 Remote service and authentication signals; 18 Segmentation and least privilege as controls; 19 Simulated movement in the lab; 20 Event correlation.

Steps: initial-access behaviours from public reports and their telemetry; C2 concepts and how network sensors detect them; Caldera installed in the lab with agents on lab VMs; the lab verified as unreachable from outside; persistence and lateral-movement behaviours simulated with safe Atomic tests, each seen in the SIEM and EDR, then cleaned up.

### Lesson 3 — Safety, Detection, and Purple Teaming (chapters 9, 10, 11)

Book sections: 1 Safety logging against stealth; 2 Operator accountability; 3 Data minimisation; 4 Abort and recovery procedures; 5 Endpoint and network data sources; 6 Behaviour analytics; 7 Triage of red team activity; 8 Coverage gaps; 9 Measuring detection precision and recall; 10 Shared objectives; 11 Test cards and VECTR; 12 Running a purple-team session; 13 Detection tuning together; 14 Showing improvement over time.

Steps: safety logging and accountability; abort procedures; data sources and analytics that reveal red team activity; triage; coverage gaps; precision and recall; a purple-team session with test cards in VECTR, detections tuned with defenders, and improvement shown.

### Lesson 4 — Reporting and a Project (chapters 12, 13)

Book sections: 1 Objectives and scope recap; 2 Business impact; 3 Control gaps and measured outcomes; 4 Prioritised actions; 5 Honest limitations; 6 Authorisation and test plan; 7 A bounded behaviour set; 8 Running safe simulations; 9 Collecting defensive evidence; 10 Debrief and remediation; 11 Final report.

Steps: a leadership report with objectives, impact, gaps, outcomes, actions, and limitations; the project: a public threat profile emulated in the lab with defenders, evidence collected, and a final report.

## Promises Between Lessons

| Made in | Promise          | Kept in                                       |
| ------- | ---------------- | --------------------------------------------- |
| 14      | AD behaviours    | 2                                             |
| 3       | Detection tuning | Detection Engineering and Threat Hunting (26) |
| 1       | Threat profiles  | Cyber Threat Intelligence (30)                |
