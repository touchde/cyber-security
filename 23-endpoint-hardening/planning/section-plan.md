# Endpoint and System Hardening — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 12 lessons became 12 chapters with 48 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Network Defense and Security Architecture (22). The learner leaves able to reduce a machine's attack surface; pick and adapt a baseline; harden Windows, Linux, and macOS with the settings that matter; roll out application allow-listing; set EDR and antivirus policy; run patching; automate hardening with Ansible; and measure and report compliance with Lynis, OpenSCAP, and osquery.

**Decisions (2026-12-10):**

- **Three platforms:** Windows 11 ARM (`win-1`), Ubuntu 26.04 VMs, and the Mac itself for read-only macOS checks plus a macOS VM in UTM for changes.
- **Every setting checked before and after** with a tool (Lynis 3.1, OpenSCAP 1.4, osquery 5.24, `Get-MpPreference`), so improvement is measured.
- **Automation:** Ansible from the Mac to the Ubuntu VMs and `win-1`; the fleet is three to five VMs.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                    | Taught in full in                                                       |
| ------------------------ | ----------------------------------------------------------------------- |
| Windows and Linux basics | Linux for Security (03), Windows and Active Directory Fundamentals (05) |
| Vulnerability scanning   | Vulnerability Management (24)                                           |
| EDR in the SOC           | Security Operations (SOC) (25)                                          |
| Containers               | Container and Kubernetes Security (35)                                  |
| Compliance frameworks    | Governance, Risk, and Compliance (41)                                   |

## Lessons

| #   | Lesson                                                   | Outline chapters | Topics |
| --- | -------------------------------------------------------- | ---------------- | ------ |
| 1   | Why Harden, Attack Surface, Baselines, and Windows       | 1, 2, 3, 4       | 16     |
| 2   | Linux, macOS, Allow-Listing, and EDR                     | 5, 6, 7, 8       | 16     |
| 3   | Patching, Configuration as Code, Auditing, and a Project | 9, 10, 11, 12    | 16     |

### Lesson 1 — Why Harden, Attack Surface, Baselines, and Windows (chapters 1, 2, 3, 4)

Book sections: 1 Default settings and attackers; 2 Hardening in the incident record; 3 Usability against security; 4 A hardening programme; 5 Services, ports, and software; 6 Removing what is not needed; 7 Least privilege on endpoints; 8 Measuring attack surface; 9 CIS Benchmarks and levels; 10 Microsoft and Apple baselines; 11 STIGs in short; 12 Choosing and adapting a baseline; 13 Local policy and Group Policy; 14 Credential protection: LSA protection and Credential Guard; 15 Attack surface reduction rules; 16 PowerShell and logging settings.

Steps: incidents that came from default settings; services and open ports listed on each platform and trimmed; CIS Benchmark levels read; a Windows baseline applied with Group Policy, LSA protection, Credential Guard where supported, ASR rules in audit then block mode, PowerShell logging.

### Lesson 2 — Linux, macOS, Allow-Listing, and EDR (chapters 5, 6, 7, 8)

Book sections: 1 Accounts, SSH, and sudo; 2 Kernel settings with sysctl; 3 AppArmor and SELinux; 4 Auditing with auditd; 5 FileVault, Gatekeeper, and SIP; 6 Firewall and sharing settings; 7 Configuration profiles; 8 Logs on macOS; 9 Why allow-listing works; 10 App Control for Business and AppLocker; 11 fapolicyd on Linux; 12 Rolling out without breaking work; 13 What EDR sees; 14 Microsoft Defender policy; 15 Open-source agents: Wazuh and osquery; 16 Tamper protection and exclusions.

Steps: SSH and sudo hardened on Ubuntu, sysctl settings, an AppArmor profile, auditd rules; macOS FileVault, Gatekeeper, SIP, and a configuration profile; App Control for Business on `win-1` and fapolicyd on Linux rolled out in audit mode first; Defender policy, Wazuh agents, osquery, and tamper protection.

### Lesson 3 — Patching, Configuration as Code, Auditing, and a Project (chapters 9, 10, 11, 12)

Book sections: 1 Patch cycles and urgency; 2 Windows Update for Business and WSUS; 3 Unattended upgrades on Linux; 4 Third-party software; 5 Why configuration as code; 6 Ansible for hardening; 7 Drift detection; 8 Reviewing changes; 9 Lynis and OpenSCAP; 10 CIS-CAT and policy reports; 11 osquery checks across machines; 12 Reporting compliance; 13 The fleet and the baseline; 14 Automating hardening; 15 Auditing; 16 The report.

Steps: unattended upgrades and Windows Update rings; third-party updates; an Ansible role that hardens Ubuntu and checks drift; Lynis and OpenSCAP scores before and after; osquery checks across the fleet; the project: a fleet hardened from code, audited, and reported.

## Promises Between Lessons

| Made in | Promise                      | Kept in                        |
| ------- | ---------------------------- | ------------------------------ |
| 22      | Network controls             | 1                              |
| 3       | Scanning for missing patches | Vulnerability Management (24)  |
| 2       | EDR alerts                   | Security Operations (SOC) (25) |
