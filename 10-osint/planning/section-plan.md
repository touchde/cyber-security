# OSINT: Open-Source Intelligence — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 14 chapters with 72 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished the Foundations courses (01–09). The learner leaves able to plan an investigation within the law; use search operators, archives, DNS, RDAP, and Certificate Transparency; link usernames and accounts while avoiding false positives; geolocate an image and read metadata; check breach exposure ethically; map a company's people, technology, and exposed services; use theHarvester, SpiderFoot, and Maltego; protect their own footprint; and write a sourced report with confidence levels.

**Decisions (2026-12-10):**

- **Who is investigated:** only the reader themselves, the course's made-up organisations, and public organisations' own published information (for example, a company's DNS and certificates). Never private individuals; people topics use the author's own consenting accounts or made-up profiles.
- **A fictional company to investigate:** the project's target is a small website, DNS zone, documents, and made-up staff pages published for the course (`cs-osint-*` on 59100–59104 locally, or a static site the author hosts), so every finding is real and safe.
- **Tools:** search operators, the Wayback Machine, `whois` and RDAP, `dig`, crt.sh, `exiftool`, theHarvester, SpiderFoot (self-hosted in `cs-osint-spiderfoot`), Maltego Community, Shodan and Censys (free tiers), Have I Been Pwned.
- **Breach data:** only checking exposure through Have I Been Pwned and an organisation's own domain; never downloading breach dumps.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                     | Taught in full in                                       |
| ------------------------- | ------------------------------------------------------- |
| DNS and certificates      | Networking for Security (04), Applied Cryptography (09) |
| Phishing from OSINT       | Social Engineering and Phishing (16)                    |
| Scanning what OSINT finds | Network Penetration Testing (13)                        |
| Threat intelligence       | Threat Intelligence (27)                                |
| The dark web              | Dark Web and Cybercrime Investigation (39)              |

## Lessons

| #   | Lesson                                   | Outline chapters | Topics |
| --- | ---------------------------------------- | ---------------- | ------ |
| 1   | Rules, Process, and Search               | 1, 2, 3          | 17     |
| 2   | Infrastructure and Identities            | 4, 5, 6          | 16     |
| 3   | Images, Metadata, and Breach Data        | 7, 8, 9          | 15     |
| 4   | Companies and Tools                      | 10, 11           | 11     |
| 5   | Your Footprint, Reporting, and a Project | 12, 13, 14       | 13     |

### Lesson 1 — Rules, Process, and Search (chapters 1, 2, 3)

Book sections: 1 Open sources and what counts; 2 Who uses OSINT: journalists, defenders, investigators; 3 Legal and ethical limits; 4 Whom this course lets you investigate; 5 Passive and active reconnaissance; 6 Sock-puppet accounts and why this course does not use them; 7 Requirements and questions; 8 Planning collection; 9 Collection; 10 Analysis and confidence; 11 Notes and an evidence log; 12 Archiving pages as evidence; 13 Search operators; 14 Finding exposed files; 15 Archives and cached pages; 16 Search engines beyond Google; 17 Saving and dating results.

Steps (Mac browser and terminal, Kali for tools): what counts as open; who uses OSINT; a dated legal summary; the course rule on whom to investigate; passive against active; why no sock puppets; questions written for the fictional company; collection planned; notes and evidence log; pages archived; search operators finding a test PDF on the course site; the Wayback Machine; other search engines; results dated.

### Lesson 2 — Infrastructure and Identities (chapters 4, 5, 6)

Book sections: 1 WHOIS and RDAP; 2 DNS records; 3 Subdomain discovery; 4 Certificate Transparency logs; 5 IP addresses, ASNs, and hosting; 6 Historical DNS; 7 Username reuse; 8 Email address formats; 9 Linking accounts; 10 Profile photos and bios; 11 False positives; 12 What profiles reveal; 13 Networks of people; 14 Posts, dates, and timelines; 15 Platform rules and terms; 16 Preserving posts.

Steps: `whois` and RDAP on course domains and a public organisation's own domain; `dig` for each record type; subdomains found; crt.sh; ASNs and hosting; historical DNS; the author's own username checked with Sherlock and a false positive explained; email formats; made-up staff profiles read; a timeline from posts; platform rules; posts preserved.

### Lesson 3 — Images, Metadata, and Breach Data (chapters 7, 8, 9)

Book sections: 1 Reverse image search; 2 Clues in photos: signs, plates, buildings; 3 Sun, shadows, and time; 4 Maps and street views; 5 Verifying an image's origin; 6 EXIF in photos; 7 GPS data; 8 Document metadata; 9 Removing metadata; 10 Metadata in real leaks; 11 What breach data is; 12 Have I Been Pwned; 13 Domain searches for an organisation; 14 The law and ethics of breach data; 15 Advising people after exposure.

Steps: reverse image search on a course photo; a Phnom Penh street photo geolocated from signs, shadows, and maps; an image's origin verified; `exiftool` reading GPS and author fields, then removing them; document metadata in the fictional company's PDFs; Have I Been Pwned for the reader's own address and a domain search; law and ethics; advice after exposure.

### Lesson 4 — Companies and Tools (chapters 10, 11)

Book sections: 1 Staff and roles; 2 Email patterns; 3 Technology fingerprints; 4 Exposed services with Shodan and Censys; 5 Code and secrets in public repositories; 6 Supply chain and partners; 7 theHarvester; 8 SpiderFoot; 9 Maltego graphs; 10 Sherlock and username tools; 11 Choosing and checking tools.

Steps: staff roles and email patterns of the fictional company; Wappalyzer and headers; Shodan and Censys searches on public examples; a planted test secret found in the fictional company's public repository; partners; theHarvester, SpiderFoot, Maltego, and Sherlock compared and checked.

### Lesson 5 — Your Footprint, Reporting, and a Project (chapters 12, 13, 14)

Book sections: 1 Auditing yourself; 2 Removing and limiting data; 3 Privacy settings and habits; 4 Helping staff shrink their footprint; 5 An organisation's footprint checklist; 6 Structure of a report; 7 Evidence and sources; 8 Confidence language; 9 Handling sensitive findings; 10 The brief and scope; 11 Collecting; 12 Analysing; 13 Reporting.

Steps: the reader's own footprint audited and reduced; privacy settings; a staff and organisation checklist; report structure, sources, confidence words, and sensitive findings; the project: brief, collection, analysis, and a sourced report.

## Promises Between Lessons

| Made in | Promise              | Kept in                                       |
| ------- | -------------------- | --------------------------------------------- |
| 04      | DNS records          | 2                                             |
| 4       | Email patterns       | Social Engineering and Physical Security (16) |
| 4       | Exposed services     | Network Penetration Testing (13)              |
| 5       | Intelligence reports | Cyber Threat Intelligence (30)                |
