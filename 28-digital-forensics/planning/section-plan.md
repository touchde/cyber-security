# Digital Forensics — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 14 lessons became 14 chapters with 56 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Incident Response (27). The learner leaves able to acquire and verify evidence with chain of custody; read NTFS, ext4, and APFS; find key Windows, Linux, and macOS artifacts; analyse memory with Volatility 3; build super timelines; examine browsers, email, captures, phone backups, and cloud logs; and write a reproducible forensic report.

**Decisions (2026-12-10):**

- **Evidence from public training images and the reader's own lab:** NIST CFReDS images, Digital Corpora scenarios, and memory images published for training, plus images of the reader's own lab VMs; never other people's devices.
- **Tools on the Mac and Kali:** The Sleuth Kit, Autopsy 4.23 (x86 may need an x86 host; noted), Volatility3 2.28, Plaso and Timesketch (`cs-for-timesketch` on 59280), Zeek, ALEAPP and iLEAPP, and `hashdeep`.
- **Windows artifacts with cross-platform tools:** Eric Zimmerman's tools on .NET where they run, RegRipper, and Python parsers.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic               | Taught in full in                              |
| ------------------- | ---------------------------------------------- |
| Incident handling   | Incident Response (27)                         |
| Malware in evidence | Malware Analysis (29)                          |
| Windows basics      | Windows and Active Directory Fundamentals (05) |
| Cloud logging       | Cloud Security (34)                            |
| Mobile apps         | Mobile App Penetration Testing (12)            |

## Lessons

| #   | Lesson                                            | Outline chapters | Topics |
| --- | ------------------------------------------------- | ---------------- | ------ |
| 1   | Principles, Acquisition, and File Systems         | 1, 2, 3          | 12     |
| 2   | Windows, Linux, macOS, and Memory                 | 4, 5, 6, 7       | 16     |
| 3   | Timelines, Browsers, Networks, Phones, and Clouds | 8, 9, 10, 11, 12 | 20     |
| 4   | Reporting and a Lab Breach                        | 13, 14           | 8      |

### Lesson 1 — Principles, Acquisition, and File Systems (chapters 1, 2, 3)

Book sections: 1 What digital forensics is for; 2 Order of volatility; 3 Chain of custody; 4 Hashing and integrity; 5 Write blockers and read-only access; 6 Imaging with dd, dc3dd, and FTK Imager; 7 Image formats: raw, E01, AFF4; 8 Live and dead acquisition; 9 NTFS and the MFT; 10 ext4; 11 APFS; 12 Deleted files and carving.

Steps: order of volatility; a chain-of-custody form; a lab VM disk imaged read-only, hashed, and verified; E01 against raw; NTFS MFT, ext4 inodes, and APFS read with The Sleuth Kit; deleted files carved from a training image.

### Lesson 2 — Windows, Linux, macOS, and Memory (chapters 4, 5, 6, 7)

Book sections: 1 The registry as evidence; 2 Event logs; 3 Prefetch, Amcache, and Shimcache; 4 LNK files, jump lists, and shellbags; 5 Logs and the journal; 6 Shell history and user files; 7 Persistence locations; 8 Package and login records; 9 The unified log; 10 FSEvents and Spotlight; 11 Launch agents and daemons; 12 Quarantine and TCC databases; 13 Capturing memory; 14 Volatility 3 basics; 15 Processes, network connections, and injected code; 16 Memory timelines.

Steps: registry hives, event logs, Prefetch, Amcache, LNK files, and shellbags from a training image; Linux journal, history, and persistence; the macOS unified log and launch agents on the reader's own Mac (read-only); memory captured from a lab VM and read with Volatility 3.

### Lesson 3 — Timelines, Browsers, Networks, Phones, and Clouds (chapters 8, 9, 10, 11, 12)

Book sections: 1 Why timelines; 2 Plaso and log2timeline; 3 Super timelines in Timesketch; 4 Filtering and telling the story; 5 Browser history, cache, and cookies; 6 Downloads and sessions; 7 Email headers; 8 Mailbox exports; 9 Full captures and flows; 10 Extracting files from captures; 11 Zeek logs as evidence; 12 TLS and what remains visible; 13 Mobile acquisition types; 14 Android backups and ALEAPP; 15 iOS backups and iLEAPP; 16 Limits and the law; 17 Cloud evidence sources; 18 Snapshots and logs; 19 SaaS evidence; 20 Shared responsibility in investigations.

Steps: a Plaso super timeline in Timesketch; browser history and email headers from a scenario; files extracted from a capture; an Android backup with ALEAPP; cloud audit logs as evidence.

### Lesson 4 — Reporting and a Lab Breach (chapters 13, 14)

Book sections: 1 Report structure; 2 Findings and opinions; 3 Reproducibility; 4 Presenting to non-experts; 5 The case; 6 Acquisition; 7 Analysis; 8 The report.

Steps: a report structure with findings, opinions, and reproducible steps; the project: a lab breach investigated from acquisition to report.

## Promises Between Lessons

| Made in | Promise                 | Kept in               |
| ------- | ----------------------- | --------------------- |
| 27      | Evidence collection     | 1                     |
| 2       | Malware found in memory | Malware Analysis (29) |
| 3       | Cloud logs              | Cloud Security (34)   |
