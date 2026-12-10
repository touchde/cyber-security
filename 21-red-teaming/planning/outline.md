# RED TEAMING AND ADVERSARY EMULATION — TABLE OF CONTENTS

Authorised, goal-based adversary emulation and purple teaming in the reader's own lab: what red teams are for, planning and rules of engagement, threat-informed emulation plans, how common behaviours look and are detected, emulation platforms, operational safety, detection, purple-team sessions, and reporting to leaders.

**Before this course:** Active Directory Attack and Defense.

## Chapter 1: Red Team, Pentest, and Purple Team

1. What a red team is for
2. Red team against penetration test
3. Purple teams
4. Stakeholders and the white team
5. Measuring what a red team proves
6. Assurance against emulation
7. Lessons learned

## Chapter 2: Planning an Engagement

1. Written authorisation
2. Objectives and exclusions
3. Safety contacts, stop words, and deconfliction
4. Schedules and change windows
5. Data handling
6. Rules-of-engagement templates

## Chapter 3: Threat-Informed Emulation Plans

1. Choosing a threat profile from intelligence
2. Selecting ATT&CK techniques
3. Emulation plan formats: MITRE CTID plans
4. Prerequisites and safety review
5. Limits of ATT&CK mapping
6. Intelligence confidence
7. Behaviour mapping

## Chapter 4: Initial Access

1. Common initial-access behaviours in public reports
2. Simulating delivery safely
3. Telemetry it leaves
4. Preventive controls
5. Safe Atomic tests
6. Endpoint and email telemetry
7. Stop conditions

## Chapter 5: Command and Control Frameworks

1. What C2 is
2. How C2 traffic is detected on networks
3. Caldera as an emulation platform
4. Framework risk review
5. Lab-only simulators
6. Egress monitoring
7. Containment
8. No public infrastructure

## Chapter 6: Building C2 Infrastructure in the Lab

1. A non-routable lab topology
2. Caldera server and agents in the lab
3. Logging and shutdown
4. Verifying nothing is reachable from outside
5. Synthetic identities
6. Allowlisted endpoints

## Chapter 7: Persistence

1. Persistence categories in ATT&CK
2. Telemetry from startup items, services, and tasks
3. Benign simulations with Atomic Red Team
4. Clean-up and recovery
5. Endpoint protections
6. No stealth implementation

## Chapter 8: Lateral Movement

1. Remote service and authentication signals
2. Segmentation and least privilege as controls
3. Simulated movement in the lab
4. Event correlation
5. Isolate and remediate

## Chapter 9: Operational Security

1. Safety logging against stealth
2. Operator accountability
3. Data minimisation
4. Abort and recovery procedures
5. Access control
6. Deconfliction

## Chapter 10: How Defenses Detect Red Teams

1. Endpoint and network data sources
2. Behaviour analytics
3. Triage of red team activity
4. Coverage gaps
5. Measuring detection precision and recall
6. The feedback loop

## Chapter 11: Purple Teaming

1. Shared objectives
2. Test cards and VECTR
3. Running a purple-team session
4. Detection tuning together
5. Showing improvement over time
6. Defender participation
7. Repeatable procedures

## Chapter 12: Reporting to Leaders

1. Objectives and scope recap
2. Business impact
3. Control gaps and measured outcomes
4. Prioritised actions
5. Honest limitations

## Chapter 13: Practical Project: Emulate a Threat Actor in the Lab

1. Authorisation and test plan
2. A bounded behaviour set
3. Running safe simulations
4. Collecting defensive evidence
5. Debrief and remediation
6. Final report
