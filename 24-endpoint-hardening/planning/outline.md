# ENDPOINT AND SYSTEM HARDENING — TABLE OF CONTENTS

Making Windows, Linux, and macOS machines hard to attack and keeping them that way: attack surface reduction, CIS Benchmarks and baselines, per-platform hardening, application allow-listing, EDR and antivirus policy, patching, configuration as code, and auditing.

**Before this course:** Network Defense.

## Chapter 1: Why Hardening Matters

1. Default settings and attackers
2. Hardening in incident reports
3. Usability against security
4. A hardening programme

## Chapter 2: Attack Surface Reduction

1. Services and open ports
2. Installed software and features
3. Removing what is not needed
4. Least privilege and local admin rights
5. Browser and Office settings
6. Measuring attack surface

## Chapter 3: CIS Benchmarks and Baselines

1. CIS Benchmarks and their levels
2. Microsoft security baselines
3. Apple and mSCP baselines
4. DISA STIGs in short
5. Choosing and adapting a baseline

## Chapter 4: Hardening Windows

1. Local policy and Group Policy
2. Account and password policy
3. LSA protection and Credential Guard
4. Attack surface reduction rules
5. SMB, LLMNR, and legacy protocols
6. PowerShell logging and constrained language
7. BitLocker

## Chapter 5: Hardening Linux

1. Accounts and sudo
2. SSH hardening
3. Kernel settings with sysctl
4. AppArmor and SELinux
5. File permissions and mount options
6. auditd rules
7. Automatic updates

## Chapter 6: Hardening macOS

1. FileVault
2. Gatekeeper and notarisation
3. System Integrity Protection
4. Firewall and sharing settings
5. Configuration profiles
6. Logs on macOS

## Chapter 7: Application Allow-Listing

1. Why allow-listing works
2. App Control for Business
3. AppLocker
4. fapolicyd on Linux
5. Audit mode and rollout

## Chapter 8: EDR and Antivirus Policy

1. What EDR sees
2. Microsoft Defender policy
3. Wazuh agents
4. osquery
5. Tamper protection
6. Exclusions done carefully

## Chapter 9: Patch Management

1. Patch cycles and urgency
2. Windows Update for Business and WSUS
3. Unattended upgrades on Linux
4. macOS updates
5. Third-party software
6. Measuring patch status

## Chapter 10: Secure Configuration as Code

1. Why configuration as code
2. Ansible roles for hardening
3. Drift detection
4. Reviewing changes in Git

## Chapter 11: Measuring and Auditing Hardening

1. Lynis
2. OpenSCAP
3. CIS-CAT Lite
4. osquery checks across machines
5. Reporting compliance

## Chapter 12: Practical Project: Harden a Fleet of Machines

1. The fleet and the baseline
2. Automating hardening
3. Auditing
4. The report
