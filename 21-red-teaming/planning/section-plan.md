# Red Teaming and Adversary Emulation — Lesson Plan

The 13 outline chapters contain 65 distinct topics, grouped into 4 book lessons. Planned on 2026-12-10 for author review.

**Book only:** English `en/book.md` and course lab materials. No slides, scripts, or Khmer at this stage.

**Scope:** Every hands-on exercise is limited to the isolated course lab, synthetic data, and authorized systems. Each lesson pairs observations with detection, mitigation, cleanup, and reporting.

## Lessons

| # | Lesson | Outline chapters | Topics |
|---:|---|---|---:|
| 1 | Authorization, Planning, and ATT&CK | 1–3 | 15 |
| 2 | Safe Emulation and Lab Infrastructure | 4–6 | 15 |
| 3 | Behavior Detection and Purple Teaming | 7–10 | 20 |
| 4 | Measurement and Executive Reporting | 11–13 | 15 |

### Lesson 1 — Authorization, Planning, and ATT&CK

This lesson covers:
- **Chapter 1: Red Team, Pentest, and Purple Team** (4 topics): engagement purpose, assurance versus emulation, stakeholder roles — measurement goals, limits of ATT&CK mapping — lessons learned.
- **Chapter 2: Planning an Engagement** (5 topics): written authorization, objectives and exclusions, safety contacts and stop words, schedule and change windows, data handling — deconfliction.
- **Chapter 3: Threat-Informed Emulation Plans** (6 topics): intelligence confidence, ATT&CK technique selection, behavior mapping, emulation plan format, test prerequisites, safety review.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 2 — Safe Emulation and Lab Infrastructure

This lesson covers:
- **Chapter 4: Initial Access** (4 topics): initial-access behaviors at high level, safe Atomic tests — delivery simulation boundaries, endpoint and email telemetry, prevention controls — stop conditions.
- **Chapter 5: Command and Control Frameworks** (5 topics): C2 concepts and network indicators, framework risk review, lab-only simulators, egress monitoring — containment, no public infrastructure.
- **Chapter 6: Building C2 Infrastructure in the Lab** (6 topics): non-routable topology, simulator configuration, synthetic identities, allowlisted endpoints, logging and shutdown, verify no external reachability.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 3 — Behavior Detection and Purple Teaming

This lesson covers:
- **Chapter 7: Persistence** (4 topics): persistence behavior categories, startup and service telemetry — benign simulator events, endpoint protections — cleanup and recovery, no stealth implementation.
- **Chapter 8: Lateral Movement** (5 topics): authentication and remote service signals, segmentation controls, synthetic test paths, event correlation — least privilege, isolate and remediate.
- **Chapter 9: Operational Security** (5 topics): safety logging versus stealth, data minimization — access control, operator accountability, deconfliction, abort and recovery procedure.
- **Chapter 10: How Defenses Detect Red Teams** (6 topics): endpoint and network data sources, behavior analytics, alert triage, ATT&CK coverage gaps, measure precision and recall, feedback loop.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 4 — Measurement and Executive Reporting

This lesson covers:
- **Chapter 11: Purple Teaming** (5 topics): shared objectives — test cards, defender participation, repeatable procedures, detection tuning, evidence of improvement.
- **Chapter 12: Reporting to Leaders** (4 topics): objective and scope recap, business impact — control gaps, measured outcomes — prioritized actions, transparent limitations.
- **Chapter 13: Practical Project: Emulate a Threat Actor in the Lab** (6 topics): authorization and test plan, bounded behavior set, safe simulations, collect defensive evidence, debrief and remediation, final report.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

## Cross-Course Boundaries

| Topic | Full treatment |
|---|---|
| Foundational networking, operating systems, and scripting | Courses 02–07 |
| Detection, incident response, and remediation operations | Courses 22–30 |
| Course-specific deeper material | See the course README prerequisites and related courses |
