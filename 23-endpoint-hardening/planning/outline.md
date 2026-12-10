# ENDPOINT AND SYSTEM HARDENING — TABLE OF CONTENTS

Making Windows, Linux, and macOS machines hard to attack and keeping them that way: attack surface reduction, CIS Benchmarks and baselines, per-platform hardening, application allow-listing, EDR and antivirus policy, patching, configuration as code, and auditing.

**Before this course:** Network Defense.

## Chapter 1: Why Hardening Matters

1. Default settings and attackers
2. Hardening in the incident record
3. Usability against security
4. A hardening programme

## Chapter 2: Attack Surface Reduction

1. Services, ports, and software
2. Removing what is not needed
3. Least privilege on endpoints
4. Measuring attack surface

## Chapter 3: CIS Benchmarks and Baselines

1. CIS Benchmarks and levels
2. Microsoft and Apple baselines
3. STIGs in short
4. Choosing and adapting a baseline

## Chapter 4: Hardening Windows

1. Local policy and Group Policy
2. Credential protection: LSA protection and Credential Guard
3. Attack surface reduction rules
4. PowerShell and logging settings

## Chapter 5: Hardening Linux

1. Accounts, SSH, and sudo
2. Kernel settings with sysctl
3. AppArmor and SELinux
4. Auditing with auditd

## Chapter 6: Hardening macOS

1. FileVault, Gatekeeper, and SIP
2. Firewall and sharing settings
3. Configuration profiles
4. Logs on macOS

## Chapter 7: Application Allow-Listing

1. Why allow-listing works
2. App Control for Business and AppLocker
3. fapolicyd on Linux
4. Rolling out without breaking work

## Chapter 8: EDR and Antivirus Policy

1. What EDR sees
2. Microsoft Defender policy
3. Open-source agents: Wazuh and osquery
4. Tamper protection and exclusions

## Chapter 9: Patch Management

1. Patch cycles and urgency
2. Windows Update for Business and WSUS
3. Unattended upgrades on Linux
4. Third-party software

## Chapter 10: Secure Configuration as Code

1. Why configuration as code
2. Ansible for hardening
3. Drift detection
4. Reviewing changes

## Chapter 11: Measuring and Auditing Hardening

1. Lynis and OpenSCAP
2. CIS-CAT and policy reports
3. osquery checks across machines
4. Reporting compliance

## Chapter 12: Practical Project: Harden a Fleet of Machines

1. The fleet and the baseline
2. Automating hardening
3. Auditing
4. The report
