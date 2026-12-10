# OT and Industrial Control System Security — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 11 lessons became 11 chapters with 44 topics, merged into 3 lessons.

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
| 1   | OT, Controllers, Protocols, and Purdue          | 1, 2, 3, 4       | 16     |
| 2   | Incidents, Threats, Monitoring, and Securing OT | 5, 6, 7, 8       | 16     |
| 3   | IEC 62443, a Simulated Plant, and an Assessment | 9, 10, 11        | 12     |

### Lesson 1 — OT, Controllers, Protocols, and Purdue (chapters 1, 2, 3, 4)

Book sections: 1 IT against OT; 2 Safety, availability, and integrity; 3 Where OT is used in Cambodia; 4 OT lifecycles; 5 Programmable logic controllers; 6 Ladder logic; 7 SCADA and historians; 8 HMIs; 9 Modbus TCP; 10 DNP3; 11 OPC UA and its security; 12 Why old protocols lack security; 13 Levels 0 to 5; 14 The industrial DMZ; 15 Conduits and zones; 16 Where the model meets reality.

Steps: IT and OT priorities compared; OpenPLC with a ladder program controlling a simulated tank; Modbus registers read with a Python client; DNP3 and OPC UA explained; the Purdue model drawn for a water plant.

### Lesson 2 — Incidents, Threats, Monitoring, and Securing OT (chapters 5, 6, 7, 8)

Book sections: 1 Stuxnet; 2 Ukraine's power grid; 3 TRITON/TRISIS; 4 Lessons for defenders; 5 Threat actors in OT; 6 Ransomware in OT; 7 Safety and consequence-driven risk; 8 Remote access risks; 9 Passive monitoring; 10 Zeek and Suricata for industrial protocols; 11 Asset inventory in OT; 12 Baselines and anomalies; 13 Segmentation and DMZs; 14 Secure remote access; 15 Patching in OT; 16 Backups and recovery for PLCs.

Steps: Stuxnet, Ukraine, and TRITON timelines from public reports; consequence-driven risk; Zeek parsing Modbus in the lab and a baseline; segmentation and an industrial DMZ.

### Lesson 3 — IEC 62443, a Simulated Plant, and an Assessment (chapters 9, 10, 11)

Book sections: 1 The standard's parts; 2 Security levels; 3 Zones and conduits; 4 Using 62443 in projects; 5 OpenPLC; 6 A simulated process with an HMI; 7 Modbus traffic in the lab; 8 Keeping the lab safe; 9 Scope and safety; 10 Inventory and monitoring; 11 Risks and controls; 12 Report.

Steps: IEC 62443 zones and security levels; the simulated plant built; the project: a safety-first assessment with inventory, monitoring, risks, and a report.

## Promises Between Lessons

| Made in | Promise      | Kept in                        |
| ------- | ------------ | ------------------------------ |
| 22      | Segmentation | 2                              |
| 2       | Monitoring   | Security Operations (SOC) (25) |
