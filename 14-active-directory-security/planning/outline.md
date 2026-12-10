# ACTIVE DIRECTORY ATTACK AND DEFENSE — TABLE OF CONTENTS

A course outline for the author’s review. Practical work is bounded to owned or explicitly authorized training labs.

**Before this course:** See the course README and complete its prerequisites. Every lab uses synthetic data and records defensive observations.

## Chapter 1: Why Attackers Target Active Directory

1. identity as control plane — domain assets and trust
2. common failure patterns — business impact
3. attack-path versus isolated flaw
4. defensive objectives

## Chapter 2: Domain Architecture and Trust Boundaries

1. forests, domains, and OUs
2. users, groups, and computers
3. domain controllers and replication
4. authentication flow
5. trusts and administrative tiers — lab topology

## Chapter 3: Safe Domain Enumeration

1. LDAP object types
2. users, groups, and computers
3. SPNs and service accounts
4. ACL relationships
5. minimum-privilege collection
6. audit logging and scope

## Chapter 4: Attack-Path Graphs and BloodHound

1. graph nodes and edges
2. shortest path versus realistic path
3. privilege edge meaning
4. data collection scope
5. validate graph findings
6. remove stale exposures

## Chapter 5: Credential Exposure and Kerberos Risks

1. Kerberos tickets and service principals
2. password storage risks
3. service account lifecycle
4. offline cracking cost factors
5. gMSA and managed identities
6. detection opportunities

## Chapter 6: AS-REP and Service Ticket Risk Models

1. pre-authentication purpose
2. service-ticket exposure conditions
3. synthetic lab-only demonstrations
4. password strength and rotation
5. event signals — configuration fixes

## Chapter 7: NTLM Relay Conditions and Defenses

1. challenge-response flow
2. signing and channel binding
3. name-resolution poisoning risk
4. relay prerequisites
5. SMB and LDAP protections
6. disablement planning

## Chapter 8: Credential Reuse: Hashes, Tickets, and Detection

1. hashes versus passwords
2. ticket types and lifetimes
3. credential reuse conditions
4. credential guard and protected users
5. logon telemetry
6. reset and containment

## Chapter 9: Delegation and Service Account Boundaries

1. unconstrained, constrained, and resource-based delegation
2. delegation trust
3. service account privileges
4. exposure review
5. safer configuration — monitoring

## Chapter 10: Certificate Services Misconfiguration Risks

1. CA and template roles
2. enrollment permissions
3. EKUs and issuance policy
4. template review
5. certificate lifecycle
6. defensive auditing and remediation

## Chapter 11: Replication Rights and Domain-Wide Impact

1. directory replication model
2. replication permissions
3. sensitive privilege assignments
4. synthetic impact demonstration — event monitoring
5. recovery and credential rotation

## Chapter 12: Hybrid Identity and Entra ID Boundaries

1. sync architecture
2. cloud and on-prem identity paths
3. privileged role separation
4. token and device trust — conditional access
5. hybrid incident containment

## Chapter 13: Detecting Domain Abuse

1. Windows event sources
2. authentication patterns
3. directory changes
4. identity sensors
5. baselining and false positives
6. detection-to-response workflow

## Chapter 14: Tiered Administration and Recovery

1. administrative tier model
2. PAW and privileged access
3. domain controller hardening
4. backup and recovery
5. break-glass accounts
6. continuous review

## Chapter 15: Practical Project: Assess and Defend the Lab Domain

1. scope and rules
2. domain inventory
3. prioritized attack paths
4. validate detections
5. apply hardening
6. retest and report
