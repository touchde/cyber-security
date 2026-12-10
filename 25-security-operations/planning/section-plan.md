# Security Operations (SOC) — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 65 topics, merged into 5 lessons.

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

| #   | Lesson                             | Outline chapters | Topics |
| --- | ---------------------------------- | ---------------- | ------ |
| 1   | The SOC and Logs                   | 1, 2             | 12     |
| 2   | The SIEM and Searching             | 3, 4             | 11     |
| 3   | Network, Endpoint, and EDR         | 5, 6, 7          | 15     |
| 4   | ATT&CK, Triage, and Cases          | 8, 9, 10         | 14     |
| 5   | Automation, Metrics, and a Project | 11, 12, 13       | 13     |

### Lesson 1 — The SOC and Logs (chapters 1, 2)

Book sections: 1 SOC services; 2 Roles and tiers; 3 Shifts and on-call; 4 In-house, outsourced, and hybrid SOCs; 5 A day in a SOC; 6 What to log and why; 7 Syslog and journald; 8 Windows events; 9 Cloud and SaaS logs; 10 Application and web server logs; 11 Agents and forwarders; 12 Time sync, parsing, and retention.

Steps: SOC services and tiers drawn; shifts; sourcing models; log sources listed for Acme Co.; syslog and journald on Ubuntu; Windows events from `win-1`; cloud and web server logs; agents and forwarders; time sync, parsing, and retention.

### Lesson 2 — The SIEM and Searching (chapters 3, 4)

Book sections: 1 What a SIEM does; 2 Wazuh; 3 The Elastic Stack; 4 Normalisation and enrichment; 5 Rules and alerts; 6 Dashboards; 7 Query languages: KQL and Lucene; 8 SPL in short; 9 Searching by time and field; 10 Pivoting between events; 11 Saved searches.

Steps: Wazuh and Elastic compared; normalisation and enrichment; a rule and its alert; a dashboard; KQL and Lucene searches by time and field; SPL in short; pivoting from an IP to a user; saved searches.

### Lesson 3 — Network, Endpoint, and EDR (chapters 5, 6, 7)

Book sections: 1 Where sensors go; 2 Suricata alerts; 3 Zeek's logs: conn, dns, http, ssl; 4 Reading a suspicious connection; 5 Full packet capture and when it is worth it; 6 What endpoints can tell; 7 Sysmon events; 8 Sysmon configurations; 9 Linux telemetry with auditd; 10 osquery; 11 Shipping endpoint data; 12 What EDR adds; 13 Detections and responses; 14 Isolating a host; 15 Working with EDR alerts.

Steps: sensor placement; Suricata alerts and Zeek logs read for a public sample capture; full capture trade-offs; Sysmon events and configurations; auditd and osquery; shipping data; EDR concepts with Defender and Wazuh active response; isolating a host.

### Lesson 4 — ATT&CK, Triage, and Cases (chapters 8, 9, 10)

Book sections: 1 Tactics and techniques; 2 Sub-techniques and procedures; 3 Mapping alerts to ATT&CK; 4 ATT&CK Navigator; 5 Finding gaps with ATT&CK; 6 Triage questions; 7 Enriching an alert; 8 True and false positives; 9 Escalation; 10 Writing up an alert; 11 Case management with TheHive or DFIR-IRIS; 12 Evidence and timelines; 13 Handover notes; 14 Working with other teams.

Steps: tactics, techniques, and procedures; an alert mapped in Navigator; gaps; triage of five alerts from public datasets with enrichment, verdicts, and escalation; a TheHive case with a timeline; a handover note.

### Lesson 5 — Automation, Metrics, and a Project (chapters 11, 12, 13)

Book sections: 1 What to automate; 2 Enrichment automation; 3 Playbooks with Shuffle; 4 Safety in automated response; 5 Useful and harmful metrics; 6 MTTD and MTTR; 7 Alert quality; 8 Reports for leaders; 9 Improving the SOC; 10 Building the SOC; 11 Generating activity; 12 Handling the alerts; 13 The report.

Steps: what to automate; Shuffle enriching an IP; safety limits; MTTD, MTTR, and alert quality; a leadership report; the project: the lab SOC watching safe test activity, alerts handled, and a report.

## Promises Between Lessons

| Made in | Promise             | Kept in                                       |
| ------- | ------------------- | --------------------------------------------- |
| 08      | Wazuh in the lab    | 2                                             |
| 4       | Detection rules     | Detection Engineering and Threat Hunting (26) |
| 4       | Escalated incidents | Incident Response (27)                        |
