# ACTIVE DIRECTORY ATTACK AND DEFENSE — TABLE OF CONTENTS

How Active Directory is structured, where it commonly fails, and how to detect and fix those failures, in an isolated lab domain: architecture, safe enumeration, attack-path graphs, Kerberos and NTLM risks, credential reuse, delegation, certificate services, replication rights, hybrid identity, detection, and tiered administration and recovery.

**Before this course:** Network Penetration Testing.

## Chapter 1: Why Attackers Target Active Directory

1. Identity as the control plane
2. Common failure patterns and business impact
3. Attack paths against isolated flaws
4. Defensive objectives
5. Domain assets and trust

## Chapter 2: Domain Architecture and Trust Boundaries

1. Forests, domains, and OUs
2. Users, groups, and computers
3. Group Policy
4. Domain controllers and replication
5. Kerberos and NTLM authentication flow
6. Trusts and administrative tiers
7. The lab domain

## Chapter 3: Safe Domain Enumeration

1. LDAP object types
2. SPNs and service accounts
3. ACL relationships
4. Minimum-privilege collection
5. Audit logging and scope
6. Users, groups, and computers in LDAP

## Chapter 4: Attack-Path Graphs and BloodHound

1. Graph nodes and edges
2. Shortest path against realistic path
3. Privilege edge meaning
4. Data collection scope
5. Validating graph findings
6. Removing stale exposures

## Chapter 5: Credential Exposure and Kerberos Risks

1. Kerberos tickets and service principals
2. Password storage risks
3. Service account lifecycle
4. Offline cracking cost factors
5. gMSA and managed identities
6. Detection opportunities

## Chapter 6: AS-REP and Service Ticket Risk Models

1. Pre-authentication purpose
2. Service-ticket exposure conditions
3. Synthetic lab-only demonstrations
4. Password strength and rotation
5. Event signals and configuration fixes

## Chapter 7: NTLM Relay Conditions and Defenses

1. Challenge-response flow
2. Signing and channel binding
3. Name-resolution poisoning risk
4. Relay prerequisites
5. SMB and LDAP protections
6. Disablement planning

## Chapter 8: Credential Reuse: Hashes, Tickets, and Detection

1. Hashes against passwords
2. Ticket types and lifetimes
3. Credential reuse conditions
4. Credential Guard and Protected Users
5. Logon telemetry
6. Reset and containment

## Chapter 9: Delegation and Service Account Boundaries

1. Unconstrained, constrained, and resource-based delegation
2. Delegation trust
3. Service account privileges
4. Safer configuration
5. Exposure review and monitoring

## Chapter 10: Certificate Services Misconfiguration Risks

1. CA and template roles
2. Enrolment permissions
3. EKUs and issuance policy
4. Template review
5. Certificate lifecycle
6. Auditing with Locksmith and PSPKIAudit
7. Remediation

## Chapter 11: Replication Rights and Domain-Wide Impact

1. Directory replication model
2. Replication permissions and sensitive privileges
3. Synthetic impact demonstration
4. Event monitoring
5. Recovery and credential rotation

## Chapter 12: Hybrid Identity and Entra ID Boundaries

1. Sync architecture
2. Cloud and on-prem identity paths
3. Privileged role separation
4. Token and device trust
5. Conditional access
6. Hybrid incident containment

## Chapter 13: Detecting Domain Abuse

1. Windows event sources
2. Authentication patterns
3. Directory changes
4. Identity sensors
5. Honeytokens and decoy accounts
6. Baselining and false positives
7. Detection-to-response workflow

## Chapter 14: Tiered Administration and Recovery

1. Administrative tier model
2. PAWs and privileged access
3. Domain controller hardening
4. Backup and forest recovery
5. krbtgt rotation
6. Break-glass accounts
7. Continuous review

## Chapter 15: Practical Project: Assess and Defend the Lab Domain

1. Scope and rules
2. Domain inventory
3. Prioritised attack paths
4. Validating detections
5. Applying hardening
6. Retest and report
