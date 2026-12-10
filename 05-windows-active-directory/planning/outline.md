# WINDOWS AND ACTIVE DIRECTORY FUNDAMENTALS — TABLE OF CONTENTS

Windows from a security view: PowerShell, users and UAC, NTFS permissions, processes, services, the registry, and event logs; then how Active Directory domains, Group Policy, Kerberos, and NTLM work, and how to build and harden a small domain.

**Before this course:** Networking for Security.

## Chapter 1: Windows for Security People

1. Why Windows matters in security
2. Editions, versions, and support dates
3. Kernel mode and user mode
4. Sessions, desktops, and logons
5. Where attackers and defenders look

## Chapter 2: PowerShell Basics

1. Cmdlets, verbs, and nouns
2. Get-Help and Get-Command
3. Objects and Get-Member
4. The pipeline: Where-Object, Select-Object, Sort-Object
5. Providers: files, registry, certificates
6. PowerShell 7 and Windows PowerShell 5.1

## Chapter 3: Users, Groups, and UAC

1. Local users and groups
2. Built-in accounts and groups
3. Security identifiers (SIDs)
4. Access tokens
5. Privileges such as SeDebugPrivilege
6. User Account Control and its levels
7. Microsoft accounts and local accounts

## Chapter 4: NTFS Permissions

1. Security descriptors and ACLs
2. Basic and advanced permissions
3. Inheritance
4. Ownership
5. Share and NTFS permissions together
6. Reading and changing ACLs with icacls
7. Auditing access

## Chapter 5: Processes, Services, and the Registry

1. Processes, threads, and handles
2. Integrity levels
3. Services and service accounts
4. Scheduled tasks
5. The registry's hives and keys
6. Autoruns: where programs start themselves
7. Sysinternals for defenders

## Chapter 6: Windows Event Logs

1. Logs and channels
2. Audit policy
3. Logon events: 4624, 4625, 4634
4. Process and account events: 4688, 4720, 4732
5. Service and task events: 7045, 4698
6. Sysmon and its events
7. Forwarding events

## Chapter 7: Active Directory Concepts

1. Directories and domains
2. Domain controllers
3. Objects: users, computers, groups
4. Attributes and the schema
5. LDAP
6. DNS in a domain
7. Sites and replication in short

## Chapter 8: Domains, OUs, and Group Policy

1. Organizational units
2. Group types and scopes
3. Group Policy objects
4. How policy applies: LSDOU and precedence
5. gpupdate and gpresult
6. Trusts and forests

## Chapter 9: Kerberos and NTLM

1. NTLM challenge and response
2. Kerberos: KDC, TGT, and service tickets
3. Service principal names
4. Ticket lifetimes and klist
5. Why these protocols are attacked

## Chapter 10: Building a Small Domain

1. Planning names and addresses
2. Samba as a domain controller
3. Promoting the controller
4. Joining a Windows client
5. Users, groups, and OUs
6. A first Group Policy

## Chapter 11: Hardening Windows

1. Security baselines
2. Microsoft Defender settings
3. Attack surface reduction rules
4. Windows LAPS
5. Credential protection: LSA protection and Credential Guard
6. Tiered administration in short

## Chapter 12: Practical Project: A Hardened Domain

1. The brief and its checks
2. Building the domain
3. Hardening it
4. Auditing with logs and gpresult
5. Writing up what was done
