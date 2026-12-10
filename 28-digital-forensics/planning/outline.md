# DIGITAL FORENSICS — TABLE OF CONTENTS

Collecting and reading evidence from disks, memory, Windows, Linux, and macOS systems, browsers and email, networks, phones, and clouds, with chain of custody, timelines, and a forensic report.

**Before this course:** Incident Response.

## Chapter 1: Forensic Principles and Chain of Custody

1. What digital forensics is for
2. Locard's principle in digital form
3. Order of volatility
4. Chain of custody
5. Hashing and integrity
6. Working on copies
7. Notes that stand up later

## Chapter 2: Acquiring Disk Images

1. Write blockers and read-only access
2. Imaging with dd and dc3dd
3. FTK Imager
4. Image formats: raw, E01, AFF4
5. Live and dead acquisition
6. Imaging virtual machines
7. Verifying images

## Chapter 3: File Systems

1. Partitions and volumes
2. NTFS and the MFT
3. NTFS timestamps and alternate data streams
4. ext4 inodes and journals
5. APFS
6. Deleted files and carving
7. Slack space

## Chapter 4: Windows Artifacts

1. The registry as evidence
2. Event logs
3. Prefetch
4. Amcache and Shimcache
5. LNK files and jump lists
6. Shellbags
7. SRUM
8. Volume shadow copies

## Chapter 5: Linux Artifacts

1. Logs and the journal
2. Shell history
3. User files and dotfiles
4. Persistence locations: cron, systemd, profiles
5. Package and login records
6. Temporary directories

## Chapter 6: macOS Artifacts

1. The unified log
2. FSEvents
3. Spotlight
4. Launch agents and daemons
5. Quarantine and TCC databases
6. KnowledgeC

## Chapter 7: Memory Forensics With Volatility

1. Why memory matters
2. Capturing memory
3. Volatility 3 basics
4. Processes and process trees
5. Network connections
6. Injected code
7. Memory timelines

## Chapter 8: Timeline Analysis

1. Why timelines
2. Plaso and log2timeline
3. Timesketch
4. Filtering and tagging
5. Telling the story

## Chapter 9: Browser and Email Forensics

1. Browser history
2. Cache and cookies
3. Downloads and sessions
4. Email headers
5. Mailbox exports

## Chapter 10: Network Forensics

1. Full captures and flows
2. Extracting files from captures
3. Zeek logs as evidence
4. What TLS leaves visible

## Chapter 11: Mobile Forensics

1. Acquisition types
2. Android backups and ALEAPP
3. iOS backups and iLEAPP
4. Limits and the law

## Chapter 12: Cloud Forensics

1. Cloud evidence sources
2. Snapshots
3. Audit logs
4. SaaS evidence
5. Shared responsibility in investigations

## Chapter 13: Writing a Forensic Report

1. Report structure
2. Findings and opinions
3. Reproducibility
4. Presenting to non-experts

## Chapter 14: Practical Project: Investigate a Lab Breach

1. The case
2. Acquisition
3. Analysis
4. The report
