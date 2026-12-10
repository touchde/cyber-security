# Digital Forensics — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 14 chapters with 79 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Incident Response (28). The learner leaves able to acquire and verify evidence with chain of custody; read NTFS, ext4, and APFS; find key Windows, Linux, and macOS artifacts; analyse memory with Volatility 3; build super timelines; examine browsers, email, captures, phone backups, and cloud logs; and write a reproducible forensic report.

**Decisions (2026-12-10):**

- **Evidence from public training images and the reader's own lab:** NIST CFReDS images, Digital Corpora scenarios, and memory images published for training, plus images of the reader's own lab VMs; never other people's devices.
- **Tools on the Mac and Kali:** The Sleuth Kit, Autopsy 4.23 (x86 may need an x86 host; noted), Volatility3 2.28, Plaso and Timesketch (`cs-for-timesketch` on 59290), Zeek, ALEAPP and iLEAPP, and `hashdeep`.
- **Windows artifacts with cross-platform tools:** Eric Zimmerman's tools on .NET where they run, RegRipper, and Python parsers.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic               | Taught in full in                              |
| ------------------- | ---------------------------------------------- |
| Incident handling   | Incident Response (28)                         |
| Malware in evidence | Malware Analysis (30)                          |
| Windows basics      | Windows and Active Directory Fundamentals (05) |
| Cloud logging       | Cloud Security (35)                            |
| Mobile apps         | Mobile App Penetration Testing (12)            |

## Lessons

| #   | Lesson                                      | Outline chapters | Topics |
| --- | ------------------------------------------- | ---------------- | ------ |
| 1   | Principles and Acquisition                  | 1, 2             | 14     |
| 2   | File Systems and Windows Artifacts          | 3, 4             | 15     |
| 3   | Linux, macOS, and Memory                    | 5, 6, 7          | 19     |
| 4   | Timelines, Browsers, and Networks           | 8, 9, 10         | 14     |
| 5   | Phones, Clouds, Reporting, and a Lab Breach | 11, 12, 13, 14   | 17     |

### Lesson 1 — Principles and Acquisition (chapters 1, 2)

Book sections: 1 What digital forensics is for; 2 Locard's principle in digital form; 3 Order of volatility; 4 Chain of custody; 5 Hashing and integrity; 6 Working on copies; 7 Notes that stand up later; 8 Write blockers and read-only access; 9 Imaging with dd and dc3dd; 10 FTK Imager; 11 Image formats: raw, E01, AFF4; 12 Live and dead acquisition; 13 Imaging virtual machines; 14 Verifying images.

Steps: purposes of forensics; Locard's principle; order of volatility; a chain-of-custody form; hashing and working on copies; notes; a lab VM disk imaged read-only with dc3dd, E01 with FTK Imager or ewfacquire, a VM image, and verification.

### Lesson 2 — File Systems and Windows Artifacts (chapters 3, 4)

Book sections: 1 Partitions and volumes; 2 NTFS and the MFT; 3 NTFS timestamps and alternate data streams; 4 ext4 inodes and journals; 5 APFS; 6 Deleted files and carving; 7 Slack space; 8 The registry as evidence; 9 Event logs; 10 Prefetch; 11 Amcache and Shimcache; 12 LNK files and jump lists; 13 Shellbags; 14 SRUM; 15 Volume shadow copies.

Steps: partitions with `mmls`; the MFT, timestamps, and alternate data streams with The Sleuth Kit; ext4 inodes; APFS; deleted files carved; slack space; registry hives, event logs, Prefetch, Amcache, Shimcache, LNK files, jump lists, shellbags, SRUM, and shadow copies from a training image.

### Lesson 3 — Linux, macOS, and Memory (chapters 5, 6, 7)

Book sections: 1 Logs and the journal; 2 Shell history; 3 User files and dotfiles; 4 Persistence locations: cron, systemd, profiles; 5 Package and login records; 6 Temporary directories; 7 The unified log; 8 FSEvents; 9 Spotlight; 10 Launch agents and daemons; 11 Quarantine and TCC databases; 12 KnowledgeC; 13 Why memory matters; 14 Capturing memory; 15 Volatility 3 basics; 16 Processes and process trees; 17 Network connections; 18 Injected code; 19 Memory timelines.

Steps: the journal, history, dotfiles, persistence, and login records from a Linux image; the unified log, FSEvents, launch agents, quarantine, TCC, and KnowledgeC on the reader's own Mac (read-only); memory captured from a lab VM and read with Volatility 3: processes, connections, injected code, and a memory timeline.

### Lesson 4 — Timelines, Browsers, and Networks (chapters 8, 9, 10)

Book sections: 1 Why timelines; 2 Plaso and log2timeline; 3 Timesketch; 4 Filtering and tagging; 5 Telling the story; 6 Browser history; 7 Cache and cookies; 8 Downloads and sessions; 9 Email headers; 10 Mailbox exports; 11 Full captures and flows; 12 Extracting files from captures; 13 Zeek logs as evidence; 14 What TLS leaves visible.

Steps: a Plaso super timeline in Timesketch, filtered and tagged into a story; browser history, cache, cookies, downloads, and email headers from a scenario; flows and files extracted from a capture; Zeek logs; what TLS leaves visible.

### Lesson 5 — Phones, Clouds, Reporting, and a Lab Breach (chapters 11, 12, 13, 14)

Book sections: 1 Acquisition types; 2 Android backups and ALEAPP; 3 iOS backups and iLEAPP; 4 Limits and the law; 5 Cloud evidence sources; 6 Snapshots; 7 Audit logs; 8 SaaS evidence; 9 Shared responsibility in investigations; 10 Report structure; 11 Findings and opinions; 12 Reproducibility; 13 Presenting to non-experts; 14 The case; 15 Acquisition; 16 Analysis; 17 The report.

Steps: acquisition types; an Android backup with ALEAPP; iOS with iLEAPP; legal limits; cloud evidence: snapshots, audit logs, and SaaS; a report with findings, opinions, and reproducible steps; the project: a lab breach investigated from acquisition to report.

## Promises Between Lessons

| Made in | Promise                 | Kept in               |
| ------- | ----------------------- | --------------------- |
| 27      | Evidence collection     | 1                     |
| 3       | Malware found in memory | Malware Analysis (30) |
| 5       | Cloud logs              | Cloud Security (35)   |
