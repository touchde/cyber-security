# Detection Engineering and Threat Hunting — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 12 lessons became 12 chapters with 48 topics, merged into 3 lessons.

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
| 1   | Detection as Code, Data, and Sigma                 | 1, 2, 3, 4       | 16     |
| 2   | Testing, Tuning, and Hunting                       | 5, 6, 7, 8       | 16     |
| 3   | Network and Cloud Hunting, Coverage, and a Project | 9, 10, 11, 12    | 16     |

### Lesson 1 — Detection as Code, Data, and Sigma (chapters 1, 2, 3, 4)

Book sections: 1 From alerts to engineering; 2 The detection lifecycle; 3 Good detections: precise, explained, tested; 4 Who writes detections; 5 Rules in Git; 6 Reviews and pull requests; 7 CI for detections; 8 Deploying to a SIEM; 9 What each source can show; 10 Data quality and gaps; 11 ATT&CK data sources; 12 Choosing what to collect; 13 Sigma's format; 14 Selections, conditions, and modifiers; 15 Converting with sigma-cli and pySigma; 16 Sigma rule quality.

Steps: the detection lifecycle; a rules repository with review and a CI check; data sources mapped; Sigma rules written for process creation and logon events, converted with sigma-cli, deployed to the SIEM.

### Lesson 2 — Testing, Tuning, and Hunting (chapters 5, 6, 7, 8)

Book sections: 1 What Atomic Red Team is; 2 Choosing safe tests; 3 Running a test and finding its events; 4 Automating detection tests; 5 Why false positives matter; 6 Exclusions done carefully; 7 Thresholds and baselines; 8 Retiring rules; 9 What hunting is; 10 Hypotheses from intelligence and ATT&CK; 11 The PEAK and TaHiTI models; 12 From hunt to detection; 13 Process trees; 14 Persistence locations; 15 Living-off-the-land binaries; 16 Stacking and rare values.

Steps: Atomic Red Team installed in `win-1`, a safe test run after a snapshot, its events found, the rule firing; tests automated; a noisy rule tuned with careful exclusions; a hypothesis written from ATT&CK; endpoint hunts on process trees, persistence, LOLBins, and stacking with Velociraptor.

### Lesson 3 — Network and Cloud Hunting, Coverage, and a Project (chapters 9, 10, 11, 12)

Book sections: 1 Beaconing; 2 Unusual DNS; 3 Data leaving the network; 4 Zeek and RITA; 5 Cloud audit logs; 6 Identity anomalies; 7 Unusual API calls; 8 Cloud detection rules; 9 Coverage maps; 10 DeTT&CT and Navigator layers; 11 Coverage is not protection; 12 Planning the next detections; 13 Choosing techniques; 14 Writing rules; 15 Testing and tuning; 16 Coverage report.

Steps: beaconing and unusual DNS in Zeek logs with RITA; cloud audit log hunts; coverage layers in Navigator and DeTT&CT; the project: a detection set written, tested, tuned, and reported.

## Promises Between Lessons

| Made in | Promise                 | Kept in             |
| ------- | ----------------------- | ------------------- |
| 25      | SIEM and alerts         | 1                   |
| 2       | Hunts become detections | 1                   |
| 3       | Cloud logs              | Cloud Security (34) |
