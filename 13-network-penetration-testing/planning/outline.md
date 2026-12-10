# NETWORK PENETRATION TESTING — TABLE OF CONTENTS

A course outline for the author’s review. Practical work is bounded to owned or explicitly authorized training labs.

**Before this course:** See the course README and complete its prerequisites. Every lab uses synthetic data and records defensive observations.

## Chapter 1: The Pentest Process and Rules of Engagement

1. assessment types — authorization and named contacts
2. scope boundaries and exclusions
3. objectives and success criteria
4. stop conditions and escalation

## Chapter 2: Lab Scope, Safety, and Evidence Handling

1. isolated topology and routes
2. target inventory
3. test windows and rate limits
4. evidence logs and timestamps
5. data minimization and retention

## Chapter 3: Host Discovery and Nmap Scanning

1. ARP and ICMP discovery
2. TCP and UDP scan trade-offs
3. port states and filtering
4. service/version detection limits
5. scan profiles and rate control
6. interpreting XML output

## Chapter 4: Service Enumeration

1. banner and protocol evidence
2. DNS and directory services
3. SMB and file shares
4. SSH and remote administration
5. web and database exposure
6. corroborating service identity

## Chapter 5: Vulnerability Assessment and Validation

1. asset and software inventory
2. scanner coverage and blind spots
3. CVE and CVSS interpretation
4. false-positive triage
5. safe manual validation — remediation evidence

## Chapter 6: Metasploit in a Deliberately Vulnerable Lab

1. framework modules and data model
2. target selection and scope check
3. auxiliary validation modules
4. controlled exploit demonstration
5. session handling and cleanup
6. defensive telemetry

## Chapter 7: Password Testing and Credential Hygiene

1. online guessing versus offline auditing
2. synthetic account setup — lockout and rate-limit risks
3. password hash formats and salts
4. password manager and MFA controls
5. account monitoring

## Chapter 8: Understanding Shell Types and Safe Lab Callbacks

1. interactive and non-interactive shells
2. bind and reverse connection concepts — lab-only network path
3. callback visibility in firewall logs
4. session termination — safer alternatives for validation

## Chapter 9: Linux Privilege Boundaries

1. users, groups, and sudo policy
2. file capabilities and permissions
3. services and scheduled tasks
4. secrets and environment exposure
5. patch and configuration checks — audit evidence

## Chapter 10: Windows Privilege Boundaries

1. tokens and integrity levels — service permissions
2. scheduled tasks and startup locations
3. local groups and privileges
4. credential protection controls
5. event-log evidence

## Chapter 11: Pivoting Concepts and Segmentation Tests

1. routing versus tunnelling concepts
2. trust boundaries and allowed paths
3. multi-interface lab topology
4. reachability matrix — firewall logging
5. segmentation remediation

## Chapter 12: Post-Assessment Cleanup and Retesting

1. remove temporary accounts and artifacts
2. stop lab services and sessions — restore snapshots
3. verify target integrity — retest fixes
4. preserve minimum evidence

## Chapter 13: Reporting and Remediation

1. executive summary — finding structure and severity
2. reproducible evidence
3. impact without exaggeration
4. prioritized remediation
5. retest results and limitations

## Chapter 14: Practical Project: A Full Lab Pentest

1. rules of engagement
2. scoped asset list
3. staged assessment plan
4. evidence index
5. findings and remediation
6. cleanup checklist
7. final report and debrief
