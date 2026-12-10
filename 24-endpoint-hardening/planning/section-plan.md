# Endpoint and System Hardening — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 12 chapters with 65 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Network Defense and Security Architecture (23). The learner leaves able to reduce a machine's attack surface; pick and adapt a baseline; harden Windows, Linux, and macOS with the settings that matter; roll out application allow-listing; set EDR and antivirus policy; run patching; automate hardening with Ansible; and measure and report compliance with Lynis, OpenSCAP, and osquery.

**Decisions (2026-12-10):**

- **Three platforms:** Windows 11 ARM (`win-1`), Ubuntu 26.04 VMs, and the Mac itself for read-only macOS checks plus a macOS VM in UTM for changes.
- **Every setting checked before and after** with a tool (Lynis 3.1, OpenSCAP 1.4, osquery 5.24, `Get-MpPreference`), so improvement is measured.
- **Automation:** Ansible from the Mac to the Ubuntu VMs and `win-1`; the fleet is three to five VMs.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                    | Taught in full in                                                       |
| ------------------------ | ----------------------------------------------------------------------- |
| Windows and Linux basics | Linux for Security (03), Windows and Active Directory Fundamentals (05) |
| Vulnerability scanning   | Vulnerability Management (25)                                           |
| EDR in the SOC           | Security Operations (SOC) (26)                                          |
| Containers               | Container and Kubernetes Security (36)                                  |
| Compliance frameworks    | Governance, Risk, and Compliance (42)                                   |

## Lessons

| #   | Lesson                                                   | Outline chapters | Topics |
| --- | -------------------------------------------------------- | ---------------- | ------ |
| 1   | Why Harden, Attack Surface, and Baselines                | 1, 2, 3          | 15     |
| 2   | Hardening Windows and Linux                              | 4, 5             | 14     |
| 3   | macOS, Allow-Listing, and EDR                            | 6, 7, 8          | 17     |
| 4   | Patching, Configuration as Code, Auditing, and a Project | 9, 10, 11, 12    | 19     |

### Lesson 1 — Why Harden, Attack Surface, and Baselines (chapters 1, 2, 3)

Book sections: 1 Default settings and attackers; 2 Hardening in incident reports; 3 Usability against security; 4 A hardening programme; 5 Services and open ports; 6 Installed software and features; 7 Removing what is not needed; 8 Least privilege and local admin rights; 9 Browser and Office settings; 10 Measuring attack surface; 11 CIS Benchmarks and their levels; 12 Microsoft security baselines; 13 Apple and mSCP baselines; 14 DISA STIGs in short; 15 Choosing and adapting a baseline.

Steps: incidents caused by default settings; services, ports, software, and features listed on each platform and trimmed; local admin rights removed; browser and Office settings; CIS levels read; Microsoft, Apple mSCP, and STIG baselines compared; a baseline chosen and adapted.

### Lesson 2 — Hardening Windows and Linux (chapters 4, 5)

Book sections: 1 Local policy and Group Policy; 2 Account and password policy; 3 LSA protection and Credential Guard; 4 Attack surface reduction rules; 5 SMB, LLMNR, and legacy protocols; 6 PowerShell logging and constrained language; 7 BitLocker; 8 Accounts and sudo; 9 SSH hardening; 10 Kernel settings with sysctl; 11 AppArmor and SELinux; 12 File permissions and mount options; 13 auditd rules; 14 Automatic updates.

Steps: a Windows baseline with Group Policy on `win-1`; password policy; LSA protection and Credential Guard where supported; ASR rules in audit then block mode; SMB signing and LLMNR off; PowerShell logging; BitLocker; on Ubuntu: sudo, SSH, sysctl, an AppArmor profile, mount options, auditd rules, and unattended upgrades.

### Lesson 3 — macOS, Allow-Listing, and EDR (chapters 6, 7, 8)

Book sections: 1 FileVault; 2 Gatekeeper and notarisation; 3 System Integrity Protection; 4 Firewall and sharing settings; 5 Configuration profiles; 6 Logs on macOS; 7 Why allow-listing works; 8 App Control for Business; 9 AppLocker; 10 fapolicyd on Linux; 11 Audit mode and rollout; 12 What EDR sees; 13 Microsoft Defender policy; 14 Wazuh agents; 15 osquery; 16 Tamper protection; 17 Exclusions done carefully.

Steps: FileVault, Gatekeeper, SIP, firewall, and a configuration profile in a macOS VM (read-only checks on the Mac); App Control for Business, AppLocker, and fapolicyd rolled out in audit mode first; Defender policy, Wazuh agents, osquery, tamper protection, and careful exclusions.

### Lesson 4 — Patching, Configuration as Code, Auditing, and a Project (chapters 9, 10, 11, 12)

Book sections: 1 Patch cycles and urgency; 2 Windows Update for Business and WSUS; 3 Unattended upgrades on Linux; 4 macOS updates; 5 Third-party software; 6 Measuring patch status; 7 Why configuration as code; 8 Ansible roles for hardening; 9 Drift detection; 10 Reviewing changes in Git; 11 Lynis; 12 OpenSCAP; 13 CIS-CAT Lite; 14 osquery checks across machines; 15 Reporting compliance; 16 The fleet and the baseline; 17 Automating hardening; 18 Auditing; 19 The report.

Steps: Windows Update rings, unattended upgrades, macOS updates, and third-party updates; patch status measured; an Ansible role that hardens Ubuntu and checks drift; Lynis, OpenSCAP, and CIS-CAT scores before and after; osquery checks; the project: a fleet hardened from code, audited, and reported.

## Promises Between Lessons

| Made in | Promise                      | Kept in                        |
| ------- | ---------------------------- | ------------------------------ |
| 22      | Network controls             | 1                              |
| 4       | Scanning for missing patches | Vulnerability Management (25)  |
| 3       | EDR alerts                   | Security Operations (SOC) (26) |
