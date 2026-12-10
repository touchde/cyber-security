# Security Operations (SOC) — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 13 lessons became 13 chapters with 52 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Network Defense and Security Architecture (22). The learner leaves able to explain how a SOC works; collect and search logs in a SIEM; read Suricata alerts, Zeek logs, Sysmon events, and EDR detections; map alerts to ATT&CK; triage and escalate; run cases and handovers; automate enrichment safely; and report useful metrics.

**Decisions (2026-12-10):**

- **A SOC on the laptop:** Wazuh 4.14 (from course 08) and an Elastic Stack option, Suricata 8 and Zeek 9 on a sensor, Sysmon on `win-1`, osquery on Linux, TheHive or DFIR-IRIS for cases, Shuffle for SOAR (`cs-soc-*` on 59250–59256).
- **Activity to watch:** benign test activity generated with Atomic Red Team tests chosen for safety and saved public sample datasets (Splunk BOTS, Mordor/OTRF security datasets), so alerts are real.
- **Query languages:** KQL and Lucene used, SPL shown in short.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic               | Taught in full in                              |
| ------------------- | ---------------------------------------------- |
| Network controls    | Network Defense and Security Architecture (22) |
| Writing detections  | Detection Engineering and Threat Hunting (26)  |
| Incident handling   | Incident Response (27)                         |
| Forensics           | Digital Forensics (28)                         |
| Threat intelligence | Cyber Threat Intelligence (30)                 |

## Lessons

| #   | Lesson                                            | Outline chapters  | Topics |
| --- | ------------------------------------------------- | ----------------- | ------ |
| 1   | The SOC, Logs, the SIEM, and Searching            | 1, 2, 3, 4        | 16     |
| 2   | Network, Endpoint, EDR, and ATT&CK                | 5, 6, 7, 8        | 16     |
| 3   | Triage, Cases, Automation, Metrics, and a Project | 9, 10, 11, 12, 13 | 20     |

### Lesson 1 — The SOC, Logs, the SIEM, and Searching (chapters 1, 2, 3, 4)

Book sections: 1 SOC roles and tiers; 2 Shifts and services; 3 In-house, outsourced, and hybrid SOCs; 4 A day in a SOC; 5 What to log; 6 Syslog, Windows events, and cloud logs; 7 Collecting with agents and forwarders; 8 Time, parsing, and retention; 9 What a SIEM does; 10 Wazuh and the Elastic Stack; 11 Normalisation and enrichment; 12 Rules and alerts; 13 Query languages: KQL, Lucene, and SPL in short; 14 Searching by time and field; 15 Pivoting between events; 16 Saved searches and dashboards.

Steps: SOC tiers drawn; log sources listed for Acme Co.; agents on Ubuntu and `win-1`; time sync and parsing; Wazuh rules and alerts; searching by time and field, pivoting, and a dashboard.

### Lesson 2 — Network, Endpoint, EDR, and ATT&CK (chapters 5, 6, 7, 8)

Book sections: 1 Where sensors go; 2 Suricata alerts; 3 Zeek logs; 4 Reading a suspicious connection; 5 What endpoints can tell; 6 Sysmon events; 7 Linux telemetry with auditd and osquery; 8 Shipping endpoint data; 9 What EDR adds; 10 Detections and responses; 11 Isolating a host; 12 Working with EDR alerts; 13 Tactics and techniques; 14 Mapping alerts to ATT&CK; 15 ATT&CK Navigator; 16 Using ATT&CK to find gaps.

Steps: a sensor placed, Suricata alerts and Zeek `conn.log` and `dns.log` read for a sample capture; Sysmon events and osquery; EDR concepts with Defender and Wazuh active response; an alert mapped in ATT&CK Navigator.

### Lesson 3 — Triage, Cases, Automation, Metrics, and a Project (chapters 9, 10, 11, 12, 13)

Book sections: 1 Triage questions; 2 True and false positives; 3 Escalation; 4 Writing up an alert; 5 Case management with TheHive or DFIR-IRIS; 6 Evidence and timelines; 7 Shift handover notes; 8 Working with other teams; 9 What to automate; 10 Enrichment automation; 11 Playbooks with Shuffle; 12 Safety in automated response; 13 Useful and harmful metrics; 14 MTTD and MTTR; 15 Reports for leaders; 16 Improving the SOC; 17 Building the SOC; 18 Generating activity; 19 Handling the alerts; 20 The report.

Steps: triage of five alerts from public datasets; true and false positives; escalation; a TheHive case with a timeline; a handover note; Shuffle enriching an IP address; safety limits for automated response; MTTD and MTTR; the project: the lab SOC watching generated test activity, alerts handled, and a report.

## Promises Between Lessons

| Made in | Promise             | Kept in                                       |
| ------- | ------------------- | --------------------------------------------- |
| 08      | Wazuh in the lab    | 1                                             |
| 2       | Detection rules     | Detection Engineering and Threat Hunting (26) |
| 3       | Escalated incidents | Incident Response (27)                        |
