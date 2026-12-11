# Cyber Security Learning Materials

This repository is a collection of learning outlines and draft teaching content for cyber security, from the fundamentals to attack, defense, and specialist fields. It is planned as material for books, slides, and videos in English and Khmer, in the same format as the mobile-development repository.

## Ethics First

Every attack in these courses is tried **only on systems you own, or have written permission to test**: our own example code and the home lab built in the Home Lab course. Every key, password, and token in the examples is made up. Each lesson that shows an attack says this clearly. The dark web course explains how those networks and markets work, and how defenders monitor them; it never shows how to buy, sell, or hide illegal things.

## How Each Topic Is Organized

Every topic folder follows the same layout. A topic grows into it as work progresses.

```text
01-security-fundamentals/
├── README.md             ← what the topic covers, status, and lesson links
├── planning/             ← outline, section-plan, production-plan, tasks,
│                           lesson-brief, slide-design, sources
└── sections/             ← one folder per lesson
    └── 01-what-cybersecurity-is/
        ├── examples/     ← runnable code and lab files (private to the teacher)
        ├── en/           ← book.md, slides.md, script.md
        └── km/           ← the same three files in Khmer
```

## Learning Order

Everyone takes **Foundations** first, in order. Then pick a path: Offensive, Defensive, or Engineering. The Specialized courses can be taken after any path, and the Capstone comes last. A full security professional eventually takes all of them.

| Path                   | Courses, in order                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Foundations (everyone) | [Security Fundamentals](01-security-fundamentals/) → [How Computers Work](02-computer-fundamentals/) → [Linux for Security](03-linux/) → [Networking for Security](04-networking/) → [Windows and Active Directory Fundamentals](05-windows-active-directory/) → [Scripting With Bash and PowerShell](06-scripting-bash-powershell/) → [Python for Security](07-python-for-security/) → [Building a Home Lab](08-home-lab/) → [Applied Cryptography](09-cryptography/)                                                                                                                                                                                                                                                                       |
| Offensive (red team)   | [OSINT: Open-Source Intelligence](10-osint/) → [Web Application Security](11-web-application-security/) → [Mobile App Penetration Testing](12-mobile-app-pentesting/) → [Network Penetration Testing](13-network-penetration-testing/) → [Active Directory Attack and Defense](14-active-directory-security/) → [Wireless and Radio Security](15-wireless-security/) → [Social Engineering and Physical Security](16-social-engineering/) → [Telegram and Messaging Platform Security](17-messaging-platform-security/) → [Reverse Engineering](18-reverse-engineering/) → [Binary Exploitation](19-binary-exploitation/) → [Advanced Exploitation and Vulnerability Research](20-advanced-exploitation/) → [IoT and Hardware Hacking](21-iot-hardware-security/) → [Red Teaming and Adversary Emulation](22-red-teaming/) |
| Defensive (blue team)  | [Network Defense and Security Architecture](23-network-defense/) → [Endpoint and System Hardening](24-endpoint-hardening/) → [Vulnerability Management](25-vulnerability-management/) → [Security Operations (SOC)](26-security-operations/) → [Detection Engineering and Threat Hunting](27-detection-engineering/) → [Incident Response](28-incident-response/) → [Digital Forensics](29-digital-forensics/) → [Malware Analysis](30-malware-analysis/) → [Cyber Threat Intelligence](31-threat-intelligence/) → [Anonymity, Privacy, and the Dark Web](32-dark-web/)                                                                                                                                                                      |
| Engineering            | [Secure Development and DevSecOps](33-secure-development/) → [Data Security and Backups](34-data-security/) → [Cloud Security](35-cloud-security/) → [Container and Kubernetes Security](36-container-security/) → [Identity and Access Management](37-identity-access-management/)                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Specialized and career | [OT and Industrial Control System Security](38-ot-ics-security/) → [Fraud and Banking Security](39-fraud-banking-security/) → [Blockchain and Smart Contract Security](40-blockchain-security/) → [AI Security](41-ai-security/) → [Governance, Risk, and Compliance](42-governance-risk-compliance/) → [Security Careers and Certifications](43-career-certifications/) → [Capstone and CTF Practice](44-capstone-ctf/)                                                                                                                                                                                                                                                                                                                     |

The developer side of mobile security is in the mobile-development repository (course 14). This repository's Mobile App Penetration Testing course is the tester's side.

## Progress

| Topic                                                                             | Path                   | Lessons |   Outline   |    Written    |
| --------------------------------------------------------------------------------- | ---------------------- | ------: | :---------: | :-----------: |
| [01. Security Fundamentals](01-security-fundamentals/)                            | Foundations            |      12 |     ✅      | ✅ All 12, en |
| [02. How Computers Work](02-computer-fundamentals/)                               | Foundations            |      12 |     ✅      | ✅ All 12, en |
| [03. Linux for Security](03-linux/)                                               | Foundations            |      13 |     ✅      | ✅ All 13, en |
| [04. Networking for Security](04-networking/)                                     | Foundations            |       5 |     ✅      | ✅ All 5, en |
| [05. Windows and Active Directory Fundamentals](05-windows-active-directory/)     | Foundations            |       5 | 📝 expanded |      ⬜       |
| [06. Scripting With Bash and PowerShell](06-scripting-bash-powershell/)           | Foundations            |       4 | 📝 expanded |      ⬜       |
| [07. Python for Security](07-python-for-security/)                                | Foundations            |       5 | 📝 expanded |      ⬜       |
| [08. Building a Home Lab](08-home-lab/)                                           | Foundations            |       3 | 📝 expanded |      ⬜       |
| [09. Applied Cryptography](09-cryptography/)                                      | Foundations            |       5 | 📝 expanded |      ⬜       |
| [10. OSINT: Open-Source Intelligence](10-osint/)                                  | Offensive              |       5 | 📝 expanded |      ⬜       |
| [11. Web Application Security](11-web-application-security/)                      | Offensive              |       6 | 📝 expanded |      ⬜       |
| [12. Mobile App Penetration Testing](12-mobile-app-pentesting/)                   | Offensive              |       5 | 📝 expanded |      ⬜       |
| [13. Network Penetration Testing](13-network-penetration-testing/)                | Offensive              |       4 | 📝 expanded |      ⬜       |
| [14. Active Directory Attack and Defense](14-active-directory-security/)          | Offensive              |       5 | 📝 expanded |      ⬜       |
| [15. Wireless and Radio Security](15-wireless-security/)                          | Offensive              |       5 | 📝 expanded |      ⬜       |
| [16. Social Engineering and Physical Security](16-social-engineering/)            | Offensive              |       5 | 📝 expanded |      ⬜       |
| [17. Telegram and Messaging Platform Security](17-messaging-platform-security/) | Offensive              |       4 | 📝 expanded |      ⬜       |
| [18. Reverse Engineering](18-reverse-engineering/)                                | Offensive              |       5 | 📝 expanded |      ⬜       |
| [19. Binary Exploitation](19-binary-exploitation/)                                | Offensive              |       5 | 📝 expanded |      ⬜       |
| [20. Advanced Exploitation and Vulnerability Research](20-advanced-exploitation/) | Offensive              |       4 | 📝 expanded |      ⬜       |
| [21. IoT and Hardware Hacking](21-iot-hardware-security/)                         | Offensive              |       5 | 📝 expanded |      ⬜       |
| [22. Red Teaming and Adversary Emulation](22-red-teaming/)                        | Offensive              |       4 | 📝 expanded |      ⬜       |
| [23. Network Defense and Security Architecture](23-network-defense/)              | Defensive              |       4 | 📝 expanded |      ⬜       |
| [24. Endpoint and System Hardening](24-endpoint-hardening/)                       | Defensive              |       4 | 📝 expanded |      ⬜       |
| [25. Vulnerability Management](25-vulnerability-management/)                      | Defensive              |       4 | 📝 expanded |      ⬜       |
| [26. Security Operations (SOC)](26-security-operations/)                          | Defensive              |       4 | 📝 expanded |      ⬜       |
| [27. Detection Engineering and Threat Hunting](27-detection-engineering/)         | Defensive              |       4 | 📝 expanded |      ⬜       |
| [28. Incident Response](28-incident-response/)                                    | Defensive              |       4 | 📝 expanded |      ⬜       |
| [29. Digital Forensics](29-digital-forensics/)                                    | Defensive              |       5 | 📝 expanded |      ⬜       |
| [30. Malware Analysis](30-malware-analysis/)                                      | Defensive              |       4 | 📝 expanded |      ⬜       |
| [31. Cyber Threat Intelligence](31-threat-intelligence/)                          | Defensive              |       3 | 📝 expanded |      ⬜       |
| [32. Anonymity, Privacy, and the Dark Web](32-dark-web/)                          | Defensive              |       4 | 📝 expanded |      ⬜       |
| [33. Secure Development and DevSecOps](33-secure-development/)                    | Engineering            |       5 | 📝 expanded |      ⬜       |
| [34. Data Security and Backups](34-data-security/)                                | Engineering            |       3 | 📝 expanded |      ⬜       |
| [35. Cloud Security](35-cloud-security/)                                          | Engineering            |       4 | 📝 expanded |      ⬜       |
| [36. Container and Kubernetes Security](36-container-security/)                   | Engineering            |       3 | 📝 expanded |      ⬜       |
| [37. Identity and Access Management](37-identity-access-management/)              | Engineering            |       3 | 📝 expanded |      ⬜       |
| [38. OT and Industrial Control System Security](38-ot-ics-security/)              | Specialized and Career |       4 | 📝 expanded |      ⬜       |
| [39. Fraud and Banking Security](39-fraud-banking-security/)                      | Specialized and Career |       4 | 📝 expanded |      ⬜       |
| [40. Blockchain and Smart Contract Security](40-blockchain-security/)             | Specialized and Career |       3 | 📝 expanded |      ⬜       |
| [41. AI Security](41-ai-security/)                                                | Specialized and Career |       3 | 📝 expanded |      ⬜       |
| [42. Governance, Risk, and Compliance](42-governance-risk-compliance/)            | Specialized and Career |       4 | 📝 expanded |      ⬜       |
| [43. Security Careers and Certifications](43-career-certifications/)              | Specialized and Career |       3 | 📝 expanded |      ⬜       |
| [44. Capstone and CTF Practice](44-capstone-ctf/)                                 | Specialized and Career |       3 | 📝 expanded |      ⬜       |
| **Total: 44 courses**                                                             |                        | **208** |             |               |

## Current Work

- **Done on 2026-11-11:** the full course list and a draft lesson list for every course; the shared `STYLE-GUIDE.md` (adapted, no-storyline) and a seed `GLOSSARY.md`; the `tools/` and `assets/` build system brought over from mobile-development; **course 01 (Security Fundamentals) fully planned, all 12 lessons written in English, and built to PDF** (lesson books + slides + a 104-page full book, in `output/01-security-fundamentals/`)
- **Done on 2026-11-12:** **course 02 (How Computers Work) fully planned, all 12 lessons written in English, and built to PDF** (lesson books + slides + a 102-page full book, in `output/02-computer-fundamentals/`), with its own "circuit" theme and runnable C/shell examples
- **Done on 2026-11-27:** **course 03 (Linux for Security) fully planned, all 13 lessons written in English, and built to PDF** (lesson books + slides + a 114-page full book, in `output/03-linux/`), with diagrams, the official Tux logo, and mobile-style photo covers for courses 01–03
- **Next:** your review of courses 01–04's English lessons; the diagram retrofit for courses 01–02; then the Khmer versions; then course 05 (Windows and Active Directory)

- **Planning update (2026-12-10):** courses 13–22 now have draft outlines, lesson plans, production plans, lesson briefs, book designs, sources, and task breakdowns. These are ready for author review; the offensive course plans are positioned before the Defensive path. No lessons have started.

- **Planning addition (2026-12-10):** Course 17, Telegram and Messaging Platform Security, is drafted for review. Telegram is the main hands-on platform; attacks precede protection and recovery. Labs are limited to local mocks, owned test bots/groups, and approved developer test assets.
