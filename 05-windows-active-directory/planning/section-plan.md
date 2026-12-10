# Windows and Active Directory Fundamentals — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 12 lessons became 12 chapters with 48 topics, merged into 3 lessons.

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
| Hardening in depth, EDR    | Endpoint and System Hardening (23)            |
| Hunting in Windows logs    | Detection Engineering and Threat Hunting (26) |
| Windows forensics          | Digital Forensics (28)                        |

## Lessons

| #   | Lesson                                       | Outline chapters | Topics |
| --- | -------------------------------------------- | ---------------- | ------ |
| 1   | Windows, PowerShell, Users, and Permissions  | 1, 2, 3, 4       | 16     |
| 2   | Processes, Event Logs, and Active Directory  | 5, 6, 7, 8       | 16     |
| 3   | Kerberos, a Domain, Hardening, and a Project | 9, 10, 11, 12    | 16     |

### Lesson 1 — Windows, PowerShell, Users, and Permissions (chapters 1, 2, 3, 4)

Book sections: 1 Why Windows matters in security; 2 Editions, versions, and support; 3 The parts of Windows: kernel, services, sessions; 4 Where attackers and defenders look; 5 Cmdlets, verbs, and help; 6 Objects and the pipeline; 7 Providers: files, registry, certificates; 8 PowerShell 7 and Windows PowerShell; 9 Local users and groups; 10 Security identifiers (SIDs); 11 Access tokens and privileges; 12 User Account Control; 13 Files, folders, and ACLs; 14 Inheritance; 15 Share and NTFS permissions together; 16 Auditing access.

Steps (in the Windows 11 VM unless noted): Windows versions and support dates; `Get-Command`, `Get-Help`, and objects piped to `Select-Object` and `Where-Object` (also on the Mac with `pwsh`); the registry and certificate drives; local users and groups with `Get-LocalUser`; SIDs with `whoami /user` and well-known SIDs; `whoami /priv` before and after elevation; UAC prompts and levels; `icacls` reading and changing an ACL on `C:\Data`, inheritance broken and restored; share against NTFS permissions; an audit rule and its event 4663.

### Lesson 2 — Processes, Event Logs, and Active Directory (chapters 5, 6, 7, 8)

Book sections: 1 Processes and integrity levels; 2 Services and their accounts; 3 The registry's structure; 4 Autoruns: where programs start themselves; 5 Event logs and channels; 6 Important event IDs; 7 Sysmon; 8 Collecting and forwarding events; 9 Directories and domains; 10 Domain controllers; 11 Objects: users, computers, groups; 12 LDAP and DNS in a domain; 13 Organizational units; 14 Group Policy objects; 15 How policy applies; 16 Trusts and forests.

Steps: Process Explorer showing integrity levels and parents; `Get-Service` and service accounts; the registry hives and a Run key; Autoruns finding a planted test entry; Event Viewer and `Get-WinEvent` for 4624, 4625, 4688, 4720, 7045; Sysmon installed with a configuration and its process-creation events; Windows Event Forwarding in short; on `dc-1` (Ubuntu), Samba provisioned as a domain controller; users, computers, and groups as LDAP objects with `ldapsearch`; DNS SRV records for the domain; OUs and a GPO setting a password policy and a desktop banner, applied with `gpupdate` and checked with `gpresult`; trusts and forests explained.

### Lesson 3 — Kerberos, a Domain, Hardening, and a Project (chapters 9, 10, 11, 12)

Book sections: 1 NTLM step by step; 2 Kerberos tickets; 3 Service principal names; 4 Why these protocols are attacked; 5 Planning the domain; 6 Promoting a domain controller; 7 Joining a client; 8 Users, groups, and a first policy; 9 Security baselines; 10 Microsoft Defender and attack surface reduction; 11 LAPS and local admin passwords; 12 Tiered administration in short; 13 The brief and its checks; 14 Building and hardening; 15 Auditing with logs and tools; 16 Writing up what was done.

Steps: NTLM challenge and response in a capture; Kerberos AS, TGS, and service tickets with `klist`; SPNs on a service account and why weak passwords on them are dangerous; the domain planned, `dc-1` promoted, the Windows VM joined, users and groups created, and a first policy; the Microsoft security baseline compared with the VM's settings; Defender and attack surface reduction rules; Windows LAPS rotating the local admin password; tiered admin drawn; the project: a written brief and checks, the domain hardened, audited with logs and `gpresult`, and a short write-up.

## Promises Between Lessons

| Made in | Promise                 | Kept in                                       |
| ------- | ----------------------- | --------------------------------------------- |
| 04      | Kerberos and LDAP ports | 2–3                                           |
| 2       | Event IDs that matter   | Detection Engineering and Threat Hunting (26) |
| 3       | Why AD is attacked      | Active Directory Attack and Defense (14)      |
| 3       | Baselines in short      | Endpoint and System Hardening (23)            |
