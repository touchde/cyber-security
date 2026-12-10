# NETWORK PENETRATION TESTING — TABLE OF CONTENTS

A full, authorised penetration test of the reader's own isolated lab: rules of engagement, evidence handling, discovery and enumeration, vulnerability validation, Metasploit against a deliberately vulnerable VM, credential hygiene, shells and callbacks as concepts, Linux and Windows privilege boundaries, segmentation tests, clean-up, and a report that drives remediation.

**Before this course:** Web Application Security.

## Chapter 1: The Pentest Process and Rules of Engagement

1. Assessment types
2. Authorisation and named contacts
3. Scope boundaries and exclusions
4. Objectives and success criteria
5. Stop conditions and escalation

## Chapter 2: Lab Scope, Safety, and Evidence Handling

1. Isolated topology and target inventory
2. Test windows and rate limits
3. Evidence logs and timestamps
4. Data minimisation and retention

## Chapter 3: Host Discovery and Nmap Scanning

1. ARP and ICMP discovery
2. TCP and UDP scan trade-offs
3. Port states and filtering
4. Service and version detection limits
5. Scan profiles and rate control
6. Interpreting XML output

## Chapter 4: Service Enumeration

1. Banner and protocol evidence
2. DNS and directory services
3. SMB and file shares
4. SSH and remote administration
5. Web and database exposure
6. Corroborating service identity

## Chapter 5: Vulnerability Assessment and Validation

1. Asset and software inventory
2. Scanner coverage and blind spots
3. CVE and CVSS interpretation
4. False-positive triage
5. Safe manual validation
6. Remediation evidence

## Chapter 6: Metasploit in a Deliberately Vulnerable Lab

1. Framework modules and data model
2. Target selection and scope check
3. Auxiliary validation modules
4. A controlled demonstration on a deliberately vulnerable VM
5. Sessions, clean-up, and the telemetry they leave

## Chapter 7: Password Testing and Credential Hygiene

1. Online guessing against offline auditing
2. Synthetic account setup
3. Lockout and rate-limit risks
4. Password hash formats and salts
5. Password manager and MFA controls
6. Account monitoring

## Chapter 8: Understanding Shell Types and Safe Lab Callbacks

1. Interactive and non-interactive shells
2. Bind and reverse connections as concepts
3. Seeing callbacks in firewall logs
4. Ending sessions and safer ways to validate
5. The lab-only network path

## Chapter 9: Linux Privilege Boundaries

1. Users, groups, and sudo policy
2. File capabilities and permissions
3. Services and scheduled tasks
4. Secrets and environment exposure
5. Patch and configuration checks
6. Audit evidence

## Chapter 10: Windows Privilege Boundaries

1. Tokens and integrity levels
2. Service permissions
3. Scheduled tasks and startup locations
4. Local groups and privileges
5. Local administrator hygiene and LAPS
6. Credential protection controls
7. Event-log evidence

## Chapter 11: Pivoting Concepts and Segmentation Tests

1. Routing against tunnelling
2. Trust boundaries and allowed paths
3. Multi-interface lab topology
4. A reachability matrix with firewall logging
5. Segmentation remediation

## Chapter 12: Post-Assessment Cleanup and Retesting

1. Removing temporary accounts and artefacts
2. Stopping sessions and restoring snapshots
3. Verifying integrity and retesting fixes
4. Keeping minimum evidence

## Chapter 13: Reporting and Remediation

1. Executive summary
2. Finding structure and severity
3. Reproducible evidence
4. Impact without exaggeration
5. Prioritised remediation
6. Retest results and limitations

## Chapter 14: Practical Project: A Full Lab Pentest

1. Rules of engagement
2. Scoped asset list
3. Staged assessment plan
4. Evidence index
5. Findings and remediation
6. Clean-up checklist
7. Final report and debrief
