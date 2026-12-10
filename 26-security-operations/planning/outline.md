# SECURITY OPERATIONS (SOC) — TABLE OF CONTENTS

Watching and defending an organisation: what a SOC does, logs and log sources, a SIEM and searching it, network monitoring with Suricata and Zeek, endpoint telemetry with Sysmon, EDR, MITRE ATT&CK, triage, cases and handover, automation, and metrics.

**Before this course:** Network Defense.

## Chapter 1: What a SOC Does

1. SOC services
2. Roles and tiers
3. Shifts and on-call
4. In-house, outsourced, and hybrid SOCs
5. A day in a SOC

## Chapter 2: Logs and Log Sources

1. What to log and why
2. Syslog and journald
3. Windows events
4. Cloud and SaaS logs
5. Application and web server logs
6. Agents and forwarders
7. Time sync, parsing, and retention

## Chapter 3: SIEM Basics

1. What a SIEM does
2. Wazuh
3. The Elastic Stack
4. Normalisation and enrichment
5. Rules and alerts
6. Dashboards

## Chapter 4: Searching Logs

1. Query languages: KQL and Lucene
2. SPL in short
3. Searching by time and field
4. Pivoting between events
5. Saved searches

## Chapter 5: Network Monitoring With Suricata and Zeek

1. Where sensors go
2. Suricata alerts
3. Zeek's logs: conn, dns, http, ssl
4. Reading a suspicious connection
5. Full packet capture and when it is worth it

## Chapter 6: Endpoint Telemetry and Sysmon

1. What endpoints can tell
2. Sysmon events
3. Sysmon configurations
4. Linux telemetry with auditd
5. osquery
6. Shipping endpoint data

## Chapter 7: EDR

1. What EDR adds
2. Detections and responses
3. Isolating a host
4. Working with EDR alerts

## Chapter 8: MITRE ATT&CK

1. Tactics and techniques
2. Sub-techniques and procedures
3. Mapping alerts to ATT&CK
4. ATT&CK Navigator
5. Finding gaps with ATT&CK

## Chapter 9: Triage and Alert Handling

1. Triage questions
2. Enriching an alert
3. True and false positives
4. Escalation
5. Writing up an alert

## Chapter 10: Cases and Shift Handover

1. Case management with TheHive or DFIR-IRIS
2. Evidence and timelines
3. Handover notes
4. Working with other teams

## Chapter 11: Automation and SOAR

1. What to automate
2. Enrichment automation
3. Playbooks with Shuffle
4. Safety in automated response

## Chapter 12: SOC Metrics and Reporting

1. Useful and harmful metrics
2. MTTD and MTTR
3. Alert quality
4. Reports for leaders
5. Improving the SOC

## Chapter 13: Practical Project: A SOC in the Lab

1. Building the SOC
2. Generating activity
3. Handling the alerts
4. The report
