# Red Teaming and Adversary Emulation — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 82 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Active Directory Attack and Defense (14). The learner leaves able to explain what a red team proves; plan an engagement with authorisation, deconfliction, and stop rules; build a threat-informed emulation plan from ATT&CK; explain how common behaviours look in telemetry and which controls stop them; run Caldera and Atomic Red Team safely in an isolated lab; run purple-team sessions that improve detections; and report results to leaders.

**Decisions (2026-12-10):**

- **Emulation, not intrusion:** MITRE Caldera 5.3 and Atomic Red Team run only in the isolated lab (`cs-red-*` on 59220–59229) against the reader's own VMs, with the course 26 SOC watching.
- **Public threat profiles:** emulation plans from MITRE's Center for Threat-Informed Defense and ATT&CK group pages.
- **Every behaviour paired with detection:** each simulated behaviour is shown in the SIEM and EDR, then tuned in a purple-team session tracked in VECTR.
- **No public infrastructure:** nothing in the course is reachable from the internet.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic               | Taught in full in                             |
| ------------------- | --------------------------------------------- |
| Network testing     | Network Penetration Testing (13)              |
| Active Directory    | Active Directory Attack and Defense (14)      |
| The SOC             | Security Operations (SOC) (26)                |
| Detections          | Detection Engineering and Threat Hunting (27) |
| Threat intelligence | Cyber Threat Intelligence (31)                |

## Lessons

| #   | Lesson                                              | Outline chapters | Topics |
| --- | --------------------------------------------------- | ---------------- | ------ |
| 1   | Red Teams, Planning, and Emulation Plans            | 1, 2, 3          | 20     |
| 2   | Initial Access, C2, and the Lab Platform            | 4, 5, 6          | 21     |
| 3   | Persistence, Lateral Movement, and Safety           | 7, 8, 9          | 17     |
| 4   | Detection, Purple Teaming, Reporting, and a Project | 10, 11, 12, 13   | 24     |

### Lesson 1 — Red Teams, Planning, and Emulation Plans (chapters 1, 2, 3)

Book sections: 1 What a red team is for; 2 Red team against penetration test; 3 Purple teams; 4 Stakeholders and the white team; 5 Measuring what a red team proves; 6 Assurance against emulation; 7 Lessons learned; 8 Written authorisation; 9 Objectives and exclusions; 10 Safety contacts, stop words, and deconfliction; 11 Schedules and change windows; 12 Data handling; 13 Rules-of-engagement templates; 14 Choosing a threat profile from intelligence; 15 Selecting ATT&CK techniques; 16 Emulation plan formats: MITRE CTID plans; 17 Prerequisites and safety review; 18 Limits of ATT&CK mapping; 19 Intelligence confidence; 20 Behaviour mapping.

Steps: red team, pentest, and purple team compared; assurance against emulation; the white team; what success measures; lessons learned; a rules-of-engagement template filled in for the lab with stop words and deconfliction; TIBER-EU as a reference; a threat profile chosen from a public CTID emulation plan with its intelligence confidence; behaviours mapped and techniques selected in ATT&CK Navigator; prerequisites and safety review.

### Lesson 2 — Initial Access, C2, and the Lab Platform (chapters 4, 5, 6)

Book sections: 1 Common initial-access behaviours in public reports; 2 Simulating delivery safely; 3 Telemetry it leaves; 4 Preventive controls; 5 Safe Atomic tests; 6 Endpoint and email telemetry; 7 Stop conditions; 8 What C2 is; 9 How C2 traffic is detected on networks; 10 Caldera as an emulation platform; 11 Framework risk review; 12 Lab-only simulators; 13 Egress monitoring; 14 Containment; 15 No public infrastructure; 16 A non-routable lab topology; 17 Caldera server and agents in the lab; 18 Logging and shutdown; 19 Verifying nothing is reachable from outside; 20 Synthetic identities; 21 Allowlisted endpoints.

Steps: initial-access behaviours from public reports, simulated with safe Atomic tests inside delivery boundaries, with endpoint and email telemetry, preventive controls, and stop conditions; C2 concepts and how network sensors and egress monitoring detect them; lab-only simulators and containment, with no public infrastructure; Caldera installed in a non-routable lab with agents on lab VMs, synthetic identities, and allowlisted endpoints; logging, shutdown, and the lab verified as unreachable from outside.

### Lesson 3 — Persistence, Lateral Movement, and Safety (chapters 7, 8, 9)

Book sections: 1 Persistence categories in ATT&CK; 2 Telemetry from startup items, services, and tasks; 3 Benign simulations with Atomic Red Team; 4 Clean-up and recovery; 5 Endpoint protections; 6 No stealth implementation; 7 Remote service and authentication signals; 8 Segmentation and least privilege as controls; 9 Simulated movement in the lab; 10 Event correlation; 11 Isolate and remediate; 12 Safety logging against stealth; 13 Operator accountability; 14 Data minimisation; 15 Abort and recovery procedures; 16 Access control; 17 Deconfliction.

Steps: persistence and lateral-movement behaviours simulated with safe Atomic tests, each seen in the SIEM and EDR, with endpoint protections, no stealth implementation, and clean-up; segmentation, least privilege, correlation, and isolation; safety logging, access control, accountability, deconfliction, and abort procedures.

### Lesson 4 — Detection, Purple Teaming, Reporting, and a Project (chapters 10, 11, 12, 13)

Book sections: 1 Endpoint and network data sources; 2 Behaviour analytics; 3 Triage of red team activity; 4 Coverage gaps; 5 Measuring detection precision and recall; 6 The feedback loop; 7 Shared objectives; 8 Test cards and VECTR; 9 Running a purple-team session; 10 Detection tuning together; 11 Showing improvement over time; 12 Defender participation; 13 Repeatable procedures; 14 Objectives and scope recap; 15 Business impact; 16 Control gaps and measured outcomes; 17 Prioritised actions; 18 Honest limitations; 19 Authorisation and test plan; 20 A bounded behaviour set; 21 Running safe simulations; 22 Collecting defensive evidence; 23 Debrief and remediation; 24 Final report.

Steps: data sources and analytics that reveal red team activity; triage; coverage gaps; precision and recall; the feedback loop; a purple-team session with defenders, repeatable procedures, and test cards in VECTR, detections tuned, and improvement shown; a leadership report with objectives, impact, gaps, outcomes, actions, and limitations; the project: a public threat profile emulated in the lab with defenders, evidence collected, and a final report.

## Promises Between Lessons

| Made in | Promise          | Kept in                                       |
| ------- | ---------------- | --------------------------------------------- |
| 14      | AD behaviours    | 2                                             |
| 4       | Detection tuning | Detection Engineering and Threat Hunting (27) |
| 1       | Threat profiles  | Cyber Threat Intelligence (31)                |
