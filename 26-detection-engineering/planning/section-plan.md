# Detection Engineering and Threat Hunting — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 12 chapters with 59 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Security Operations (SOC) (25). The learner leaves able to run detections as code with review and CI; judge data sources and gaps; write and convert Sigma rules; test them with safe Atomic Red Team tests; tune false positives; hunt from hypotheses on endpoints, networks, and cloud logs; and measure ATT&CK coverage honestly.

**Decisions (2026-12-10):**

- **Detections as code:** a Git repository of Sigma rules (r2026-07-01 rule set), sigma-cli 4.1 and pySigma 2.4 converting to Wazuh/Elastic queries, tested in CI.
- **Safe tests:** Atomic Red Team tests chosen for safety and run only in `win-1` and Ubuntu lab VMs with snapshots; public datasets for hunts.
- **Hunting tools:** Elastic or Wazuh, Zeek with RITA, Velociraptor 0.77, and cloud audit logs from a sandbox account or public samples.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                              | Taught in full in                        |
| ---------------------------------- | ---------------------------------------- |
| The SOC and SIEM                   | Security Operations (SOC) (25)           |
| Incident handling                  | Incident Response (27)                   |
| Threat intelligence for hypotheses | Cyber Threat Intelligence (30)           |
| Cloud logging                      | Cloud Security (34)                      |
| Adversary emulation                | Red Teaming and Adversary Emulation (21) |

## Lessons

| #   | Lesson                                             | Outline chapters | Topics |
| --- | -------------------------------------------------- | ---------------- | ------ |
| 1   | Detection as Code and Data Sources                 | 1, 2, 3          | 15     |
| 2   | Sigma, Testing, and Tuning                         | 4, 5, 6          | 17     |
| 3   | Hunting on Endpoints                               | 7, 8             | 10     |
| 4   | Network and Cloud Hunting, Coverage, and a Project | 9, 10, 11, 12    | 17     |

### Lesson 1 — Detection as Code and Data Sources (chapters 1, 2, 3)

Book sections: 1 From alerts to engineering; 2 The detection lifecycle; 3 Good detections: precise, explained, tested; 4 Who writes detections; 5 Rules in Git; 6 Rule metadata and documentation; 7 Reviews and pull requests; 8 CI for detections; 9 Deploying to a SIEM; 10 Versioning and rollback; 11 What each source can show; 12 ATT&CK data sources and components; 13 Data quality and gaps; 14 Choosing what to collect; 15 Cost and retention trade-offs.

Steps: the detection lifecycle; a rules repository with metadata, review, and a CI check; deploying to the SIEM and rolling back; data sources mapped to ATT&CK components; gaps, collection choices, and cost.

### Lesson 2 — Sigma, Testing, and Tuning (chapters 4, 5, 6)

Book sections: 1 Sigma's format; 2 Log sources; 3 Selections and conditions; 4 Modifiers; 5 Converting with sigma-cli and pySigma; 6 Correlation rules; 7 Rule quality and the SigmaHQ conventions; 8 What Atomic Red Team is; 9 Choosing safe tests; 10 Running a test after a snapshot; 11 Finding its events; 12 Automating detection tests; 13 Why false positives matter; 14 Exclusions done carefully; 15 Thresholds and baselines; 16 Allow lists that age; 17 Retiring rules.

Steps: Sigma rules for process creation and logon events with log sources, selections, and modifiers; conversion with sigma-cli; a correlation rule; SigmaHQ conventions; Atomic Red Team in `win-1`, a safe test after a snapshot, its events found, the rule firing, tests automated; a noisy rule tuned with careful exclusions and thresholds; retiring rules.

### Lesson 3 — Hunting on Endpoints (chapters 7, 8)

Book sections: 1 What hunting is; 2 Hypotheses from intelligence and ATT&CK; 3 The PEAK and TaHiTI models; 4 Recording a hunt; 5 From hunt to detection; 6 Process trees; 7 Persistence locations; 8 Living-off-the-land binaries; 9 Stacking and rare values; 10 Velociraptor hunts.

Steps: hunting defined; a hypothesis from ATT&CK; PEAK and TaHiTI; a hunt recorded; process trees, persistence, LOLBins, and stacking with Velociraptor; a hunt turned into a detection.

### Lesson 4 — Network and Cloud Hunting, Coverage, and a Project (chapters 9, 10, 11, 12)

Book sections: 1 Beaconing; 2 Unusual DNS; 3 Long connections and data leaving; 4 Zeek and RITA; 5 JA4 fingerprints; 6 Cloud audit logs; 7 Identity anomalies; 8 Unusual API calls; 9 Cloud detection rules; 10 Coverage maps; 11 DeTT&CT and Navigator layers; 12 Coverage is not protection; 13 Planning the next detections; 14 Choosing techniques; 15 Writing rules; 16 Testing and tuning; 17 Coverage report.

Steps: beaconing and unusual DNS in Zeek logs with RITA; long connections; JA4; cloud audit log hunts; coverage layers in Navigator and DeTT&CT; the project: a detection set written, tested, tuned, and reported.

## Promises Between Lessons

| Made in | Promise                 | Kept in             |
| ------- | ----------------------- | ------------------- |
| 25      | SIEM and alerts         | 1                   |
| 3       | Hunts become detections | 2                   |
| 4       | Cloud logs              | Cloud Security (34) |
