# Active Directory Attack and Defense — Lesson Plan

How the 15 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 15 chapters with 90 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Windows and Active Directory (05). The learner leaves able to explain AD's structure and trust; enumerate a lab domain with minimum privilege; read BloodHound attack paths and remove stale exposures; explain Kerberos, NTLM, delegation, AD CS, and replication risks and the configuration that closes each; detect domain abuse; and design tiered administration and recovery.

**Decisions (2026-12-10):**

- **Isolated lab domain only:** `ad.acme.example` on Samba `dc-1` and, where Windows Server features are needed, an x86 Windows Server VM (an author prerequisite); `cs-ad-*` dashboards on 59140–59149.
- **Defence-led:** each risk is shown as a condition in the lab, the event it creates, and the fix; demonstrations use synthetic accounts and stay at the outline level.
- **Tools:** BloodHound Community Edition, PingCastle, Locksmith, PSPKIAudit, and the course 25 SIEM.
- **Real guidance:** Microsoft's tiering and AD CS hardening guidance, dated.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                 | Taught in full in                             |
| --------------------- | --------------------------------------------- |
| Windows and AD basics | Windows and Active Directory (05)             |
| Network testing       | Network Penetration Testing (13)              |
| Adversary emulation   | Red Teaming and Adversary Emulation (21)      |
| Identity platforms    | Identity and Access Management (36)           |
| Detection             | Detection Engineering and Threat Hunting (26) |

## Lessons

| #   | Lesson                                         | Outline chapters | Topics |
| --- | ---------------------------------------------- | ---------------- | ------ |
| 1   | Why AD, Its Architecture, and Safe Enumeration | 1, 2, 3          | 18     |
| 2   | Attack Paths and Kerberos Risks                | 4, 5, 6          | 17     |
| 3   | NTLM, Credential Reuse, and Delegation         | 7, 8, 9          | 17     |
| 4   | Certificates, Replication, and Hybrid Identity | 10, 11, 12       | 18     |
| 5   | Detection, Tiering, Recovery, and a Project    | 13, 14, 15       | 20     |

### Lesson 1 — Why AD, Its Architecture, and Safe Enumeration (chapters 1, 2, 3)

Book sections: 1 Identity as the control plane; 2 Common failure patterns and business impact; 3 Attack paths against isolated flaws; 4 Defensive objectives; 5 Domain assets and trust; 6 Forests, domains, and OUs; 7 Users, groups, and computers; 8 Group Policy; 9 Domain controllers and replication; 10 Kerberos and NTLM authentication flow; 11 Trusts and administrative tiers; 12 The lab domain; 13 LDAP object types; 14 SPNs and service accounts; 15 ACL relationships; 16 Minimum-privilege collection; 17 Audit logging and scope; 18 Users, groups, and computers in LDAP.

Steps: identity as the control plane; failure patterns; attack paths; forests, OUs, Group Policy, DCs, authentication, trusts, and tiers in the lab domain; LDAP objects, SPNs, and ACLs enumerated with a low-privilege account; collection logged in the SIEM.

### Lesson 2 — Attack Paths and Kerberos Risks (chapters 4, 5, 6)

Book sections: 1 Graph nodes and edges; 2 Shortest path against realistic path; 3 Privilege edge meaning; 4 Data collection scope; 5 Validating graph findings; 6 Removing stale exposures; 7 Kerberos tickets and service principals; 8 Password storage risks; 9 Service account lifecycle; 10 Offline cracking cost factors; 11 gMSA and managed identities; 12 Detection opportunities; 13 Pre-authentication purpose; 14 Service-ticket exposure conditions; 15 Synthetic lab-only demonstrations; 16 Password strength and rotation; 17 Event signals and configuration fixes.

Steps: BloodHound CE graphs of the lab domain; realistic paths; validating findings and removing stale edges; Kerberos tickets and service accounts; storage risks and cracking cost; gMSA; pre-authentication and service-ticket exposure shown with synthetic accounts, their events, and the configuration fixes.

### Lesson 3 — NTLM, Credential Reuse, and Delegation (chapters 7, 8, 9)

Book sections: 1 Challenge-response flow; 2 Signing and channel binding; 3 Name-resolution poisoning risk; 4 Relay prerequisites; 5 SMB and LDAP protections; 6 Disablement planning; 7 Hashes against passwords; 8 Ticket types and lifetimes; 9 Credential reuse conditions; 10 Credential Guard and Protected Users; 11 Logon telemetry; 12 Reset and containment; 13 Unconstrained, constrained, and resource-based delegation; 14 Delegation trust; 15 Service account privileges; 16 Safer configuration; 17 Exposure review and monitoring.

Steps: NTLM challenge-response; signing and channel binding; name-resolution poisoning risk and its fixes; NTLM disablement planning; hashes and tickets; Credential Guard and Protected Users; logon telemetry and containment; delegation types reviewed with safer configuration and monitoring.

### Lesson 4 — Certificates, Replication, and Hybrid Identity (chapters 10, 11, 12)

Book sections: 1 CA and template roles; 2 Enrolment permissions; 3 EKUs and issuance policy; 4 Template review; 5 Certificate lifecycle; 6 Auditing with Locksmith and PSPKIAudit; 7 Remediation; 8 Directory replication model; 9 Replication permissions and sensitive privileges; 10 Synthetic impact demonstration; 11 Event monitoring; 12 Recovery and credential rotation; 13 Sync architecture; 14 Cloud and on-prem identity paths; 15 Privileged role separation; 16 Token and device trust; 17 Conditional access; 18 Hybrid incident containment.

Steps: AD CS roles, templates, enrolment rights, and EKUs audited with Locksmith and PSPKIAudit and fixed; replication rights reviewed with event monitoring and recovery; hybrid sync, role separation, token and device trust, conditional access, and containment.

### Lesson 5 — Detection, Tiering, Recovery, and a Project (chapters 13, 14, 15)

Book sections: 1 Windows event sources; 2 Authentication patterns; 3 Directory changes; 4 Identity sensors; 5 Honeytokens and decoy accounts; 6 Baselining and false positives; 7 Detection-to-response workflow; 8 Administrative tier model; 9 PAWs and privileged access; 10 Domain controller hardening; 11 Backup and forest recovery; 12 krbtgt rotation; 13 Break-glass accounts; 14 Continuous review; 15 Scope and rules; 16 Domain inventory; 17 Prioritised attack paths; 18 Validating detections; 19 Applying hardening; 20 Retest and report.

Steps: event sources, authentication patterns, directory changes, sensors, honeytokens, baselines, and response; the tier model, PAWs, DC hardening, forest recovery, krbtgt rotation, and break-glass accounts; the project: the lab domain assessed with PingCastle and BloodHound, detections validated, hardening applied, and retested.

## Promises Between Lessons

| Made in | Promise            | Kept in                                       |
| ------- | ------------------ | --------------------------------------------- |
| 05      | AD basics          | 1                                             |
| 5       | Detection          | Detection Engineering and Threat Hunting (26) |
| 4       | Identity platforms | Identity and Access Management (36)           |
