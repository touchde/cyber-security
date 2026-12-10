# Windows and Active Directory Fundamentals — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 12 chapters with 74 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Networking for Security (04). The learner leaves able to use PowerShell to inspect a Windows system; explain SIDs, tokens, UAC, and NTFS ACLs; find services, autoruns, and registry keys attackers abuse; read the event IDs that matter and collect them with Sysmon; explain domains, OUs, Group Policy, LDAP, Kerberos, and NTLM; build a small domain; and harden it against a baseline.

**Decisions (2026-12-10):**

- **Windows 11 ARM in UTM** (evaluation licence) for the Windows topics; **PowerShell 7.7** also runs on the Mac for the language topics, so many outputs come from both.
- **The domain (the author's decision):** Samba as an Active Directory domain controller on an Ubuntu 26.04 VM (`dc-1`, domain `ad.acme.example`) joined by the Windows 11 VM works on this Mac and shows real LDAP, DNS, Kerberos, and Group Policy; a Windows Server 2025 domain controller needs an x86 machine or a cloud lab, which the author decides. The plan teaches on Samba and notes where Windows Server differs.
- **Defence-first:** attacks on AD (Kerberoasting, pass-the-hash) are explained only so the learner knows why hardening matters; they are done in Active Directory Attack and Defense (14).
- **Tools:** Sysmon with a community configuration, Event Viewer and `Get-WinEvent`, Sysinternals (Process Explorer, Autoruns), `ldapsearch`, `klist`, Microsoft security baselines, Windows LAPS.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                      | Taught in full in                             |
| -------------------------- | --------------------------------------------- |
| PowerShell scripting       | Scripting With Bash and PowerShell (06)       |
| The lab's Windows domain   | Building a Home Lab (08)                      |
| Attacking Active Directory | Active Directory Attack and Defense (14)      |
| Hardening in depth, EDR    | Endpoint and System Hardening (24)            |
| Hunting in Windows logs    | Detection Engineering and Threat Hunting (27) |
| Windows forensics          | Digital Forensics (29)                        |

## Lessons

| #   | Lesson                                   | Outline chapters | Topics |
| --- | ---------------------------------------- | ---------------- | ------ |
| 1   | Windows, PowerShell, and Users           | 1, 2, 3          | 18     |
| 2   | Permissions, Processes, and the Registry | 4, 5             | 14     |
| 3   | Event Logs and Active Directory          | 6, 7             | 14     |
| 4   | Group Policy, Kerberos, and a Domain     | 8, 9, 10         | 17     |
| 5   | Hardening and a Project                  | 11, 12           | 11     |

### Lesson 1 — Windows, PowerShell, and Users (chapters 1, 2, 3)

Book sections: 1 Why Windows matters in security; 2 Editions, versions, and support dates; 3 Kernel mode and user mode; 4 Sessions, desktops, and logons; 5 Where attackers and defenders look; 6 Cmdlets, verbs, and nouns; 7 Get-Help and Get-Command; 8 Objects and Get-Member; 9 The pipeline: Where-Object, Select-Object, Sort-Object; 10 Providers: files, registry, certificates; 11 PowerShell 7 and Windows PowerShell 5.1; 12 Local users and groups; 13 Built-in accounts and groups; 14 Security identifiers (SIDs); 15 Access tokens; 16 Privileges such as SeDebugPrivilege; 17 User Account Control and its levels; 18 Microsoft accounts and local accounts.

Steps (in the Windows 11 VM `win-1` unless noted): versions and support dates; kernel and user mode drawn; sessions with `query user`; `Get-Command`, `Get-Help`, `Get-Member`, and the pipeline (also on the Mac with `pwsh`); the registry and certificate drives; local users and groups with `Get-LocalUser`; built-in accounts; SIDs with `whoami /user`; `whoami /priv` before and after elevation; UAC levels.

### Lesson 2 — Permissions, Processes, and the Registry (chapters 4, 5)

Book sections: 1 Security descriptors and ACLs; 2 Basic and advanced permissions; 3 Inheritance; 4 Ownership; 5 Share and NTFS permissions together; 6 Reading and changing ACLs with icacls; 7 Auditing access; 8 Processes, threads, and handles; 9 Integrity levels; 10 Services and service accounts; 11 Scheduled tasks; 12 The registry's hives and keys; 13 Autoruns: where programs start themselves; 14 Sysinternals for defenders.

Steps: a folder's security descriptor read; basic and advanced permissions; inheritance broken and restored; ownership taken; share against NTFS permissions; `icacls` changes; an audit rule and its event 4663; Process Explorer showing integrity levels and handles; services and their accounts; a scheduled task; registry hives; a planted test entry found with Autoruns.

### Lesson 3 — Event Logs and Active Directory (chapters 6, 7)

Book sections: 1 Logs and channels; 2 Audit policy; 3 Logon events: 4624, 4625, 4634; 4 Process and account events: 4688, 4720, 4732; 5 Service and task events: 7045, 4698; 6 Sysmon and its events; 7 Forwarding events; 8 Directories and domains; 9 Domain controllers; 10 Objects: users, computers, groups; 11 Attributes and the schema; 12 LDAP; 13 DNS in a domain; 14 Sites and replication in short.

Steps: audit policy set; logon, process, account, service, and task events found with `Get-WinEvent`; Sysmon installed with a configuration; event forwarding in short; on `dc-1` (Ubuntu), Samba provisioned; objects and attributes read with `ldapsearch`; DNS SRV records; sites in short.

### Lesson 4 — Group Policy, Kerberos, and a Domain (chapters 8, 9, 10)

Book sections: 1 Organizational units; 2 Group types and scopes; 3 Group Policy objects; 4 How policy applies: LSDOU and precedence; 5 gpupdate and gpresult; 6 Trusts and forests; 7 NTLM challenge and response; 8 Kerberos: KDC, TGT, and service tickets; 9 Service principal names; 10 Ticket lifetimes and klist; 11 Why these protocols are attacked; 12 Planning names and addresses; 13 Samba as a domain controller; 14 Promoting the controller; 15 Joining a Windows client; 16 Users, groups, and OUs; 17 A first Group Policy.

Steps: OUs created; group scopes; a GPO setting a password policy and banner, applied with `gpupdate`, checked with `gpresult`; trusts explained; NTLM in a capture; Kerberos tickets with `klist`; SPNs; the domain planned, `dc-1` promoted, `win-1` joined, users, groups, OUs, and a first policy.

### Lesson 5 — Hardening and a Project (chapters 11, 12)

Book sections: 1 Security baselines; 2 Microsoft Defender settings; 3 Attack surface reduction rules; 4 Windows LAPS; 5 Credential protection: LSA protection and Credential Guard; 6 Tiered administration in short; 7 The brief and its checks; 8 Building the domain; 9 Hardening it; 10 Auditing with logs and gpresult; 11 Writing up what was done.

Steps: the Microsoft baseline compared with the VM; Defender settings; ASR rules in audit then block mode; Windows LAPS rotating a password; LSA protection; tiered admin drawn; the project: brief, build, harden, audit, write-up.

## Promises Between Lessons

| Made in | Promise                 | Kept in                                       |
| ------- | ----------------------- | --------------------------------------------- |
| 04      | Kerberos and LDAP ports | 3–4                                           |
| 3       | Event IDs that matter   | Detection Engineering and Threat Hunting (27) |
| 4       | Why AD is attacked      | Active Directory Attack and Defense (14)      |
| 5       | Baselines in short      | Endpoint and System Hardening (24)            |
