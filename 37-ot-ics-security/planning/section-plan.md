# OT and Industrial Control System Security — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 11 chapters with 58 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Network Defense and Security Architecture (22). The learner leaves able to explain OT priorities; describe PLCs, SCADA, and HMIs; read Modbus, DNP3, and OPC UA; apply the Purdue model and zones; draw lessons from major ICS incidents; assess OT risk by consequence; monitor industrial traffic passively; secure OT networks; use IEC 62443; and assess a simulated plant.

**Decisions (2026-12-10):**

- **Simulators only:** OpenPLC, a simulated water-tank process with an HMI (ScadaBR or FUXA), and a Modbus server in Docker (`cs-ot-*` on 59370–59374); never real equipment.
- **Passive and defensive:** monitoring with Zeek and Suricata industrial parsers, asset inventory, and segmentation; incidents taught from public reports.
- **Standards:** IEC 62443 summarised (the standard is paid; public summaries cited), NIST SP 800-82 Rev. 3.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                 | Taught in full in                              |
| --------------------- | ---------------------------------------------- |
| Network defence       | Network Defense and Security Architecture (22) |
| Monitoring            | Security Operations (SOC) (25)                 |
| Hardware and firmware | IoT and Hardware Hacking (20)                  |
| Risk                  | Governance, Risk, and Compliance (41)          |

## Lessons

| #   | Lesson                                          | Outline chapters | Topics |
| --- | ----------------------------------------------- | ---------------- | ------ |
| 1   | OT, Controllers, and Protocols                  | 1, 2, 3          | 17     |
| 2   | Purdue, Incidents, and Risk                     | 4, 5, 6          | 15     |
| 3   | Monitoring and Securing OT                      | 7, 8             | 11     |
| 4   | IEC 62443, a Simulated Plant, and an Assessment | 9, 10, 11        | 15     |

### Lesson 1 — OT, Controllers, and Protocols (chapters 1, 2, 3)

Book sections: 1 IT against OT; 2 Safety, availability, and integrity; 3 Where OT is used: power, water, factories, buildings; 4 OT in Cambodia; 5 Long OT lifecycles; 6 Sensors and actuators; 7 Programmable logic controllers; 8 Ladder logic and IEC 61131-3; 9 RTUs; 10 SCADA and historians; 11 HMIs; 12 Safety instrumented systems; 13 Modbus TCP: function codes and registers; 14 DNP3; 15 OPC UA and its security modes; 16 Profinet and EtherNet/IP in short; 17 Why old protocols lack security.

Steps: IT and OT priorities; sectors and Cambodian examples; lifecycles; sensors, actuators, PLCs, and RTUs; OpenPLC with a ladder program controlling a simulated tank; SCADA, historians, HMIs, and safety systems; Modbus registers read with a Python client; DNP3, OPC UA, Profinet, and EtherNet/IP explained.

### Lesson 2 — Purdue, Incidents, and Risk (chapters 4, 5, 6)

Book sections: 1 Levels 0 to 5; 2 The industrial DMZ; 3 Conduits and zones; 4 Where the model meets reality: cloud and IIoT; 5 Stuxnet; 6 Ukraine's power grid, 2015 and 2016; 7 TRITON/TRISIS; 8 Colonial Pipeline; 9 Water utility incidents; 10 Lessons for defenders; 11 Threat actors in OT; 12 Ransomware in OT; 13 Consequence-driven risk; 14 Remote access and vendors; 15 Insider and accidental risks.

Steps: the Purdue model drawn for a water plant with an industrial DMZ; cloud and IIoT; Stuxnet, Ukraine, TRITON, Colonial Pipeline, and water incidents from public reports; actors; ransomware; consequence-driven risk; vendor remote access.

### Lesson 3 — Monitoring and Securing OT (chapters 7, 8)

Book sections: 1 Passive monitoring; 2 Asset inventory in OT; 3 Zeek and Suricata industrial parsers; 4 Baselines and anomalies; 5 OT alerts in the SOC; 6 Segmentation and DMZs; 7 Secure remote access; 8 Patching in OT; 9 Backups for PLCs and HMIs; 10 Hardening engineering workstations; 11 Incident response in OT.

Steps: passive monitoring; an OT asset inventory; Zeek parsing Modbus in the lab; a baseline and an anomaly; OT alerts in the SOC; segmentation; secure remote access; patching constraints; PLC and HMI backups; engineering workstations; OT incident response.

### Lesson 4 — IEC 62443, a Simulated Plant, and an Assessment (chapters 9, 10, 11)

Book sections: 1 The standard's parts; 2 Security levels; 3 Zones and conduits; 4 Foundational requirements; 5 Using 62443 in projects; 6 OpenPLC; 7 A simulated water tank; 8 An HMI with FUXA or ScadaBR; 9 Modbus traffic in the lab; 10 Keeping the lab safe; 11 Scope and safety; 12 Inventory; 13 Monitoring; 14 Risks and controls; 15 Report.

Steps: IEC 62443 parts, security levels, zones, conduits, and requirements; the simulated plant built with OpenPLC, a tank, and an HMI; safety rules; the project: a safety-first assessment with inventory, monitoring, risks, controls, and a report.

## Promises Between Lessons

| Made in | Promise      | Kept in                        |
| ------- | ------------ | ------------------------------ |
| 22      | Segmentation | 3                              |
| 3       | Monitoring   | Security Operations (SOC) (25) |
