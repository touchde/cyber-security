# OSINT: Open-Source Intelligence — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 14 lessons became 14 chapters with 56 topics, merged into 3 lessons.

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
| Phishing from OSINT       | Social Engineering and Physical Security (16)           |
| Scanning what OSINT finds | Network Penetration Testing (13)                        |
| Threat intelligence       | Cyber Threat Intelligence (30)                          |
| The dark web              | Anonymity, Privacy, and the Dark Web (31)               |

## Lessons

| #   | Lesson                                          | Outline chapters   | Topics |
| --- | ----------------------------------------------- | ------------------ | ------ |
| 1   | Rules, Process, Search, and Infrastructure      | 1, 2, 3, 4         | 16     |
| 2   | People, Images, Metadata, and Breach Data       | 5, 6, 7, 8, 9      | 20     |
| 3   | Companies, Tools, Your Footprint, and Reporting | 10, 11, 12, 13, 14 | 20     |

### Lesson 1 — Rules, Process, Search, and Infrastructure (chapters 1, 2, 3, 4)

Book sections: 1 Open sources and what counts; 2 Legal and ethical limits; 3 Passive and active reconnaissance; 4 Sock-puppet accounts and their risks; 5 Requirements and questions; 6 Collection; 7 Analysis and confidence; 8 Keeping notes and evidence; 9 Search operators; 10 Finding exposed files; 11 Archives and cached pages; 12 Search engines beyond Google; 13 WHOIS and RDAP; 14 DNS records and subdomains; 15 Certificate Transparency logs; 16 IP addresses, ASNs, and hosting.

Steps (Mac browser and terminal, Kali for tools): what counts as open; a short, dated legal summary and the course's rule on whom to investigate; passive against active; sock puppets and why the book does not create them; questions written for the fictional company; a notes template and evidence log; search operators finding a test PDF on the course site; the Wayback Machine; `whois` and RDAP on `acme.example`-style course domains and a public organisation's own domain; `dig` and subdomain discovery; crt.sh; ASNs and hosting with `whois` on an IP.

### Lesson 2 — People, Images, Metadata, and Breach Data (chapters 5, 6, 7, 8, 9)

Book sections: 1 Username reuse; 2 Email addresses; 3 Linking accounts; 4 False positives; 5 What profiles reveal; 6 Networks of people; 7 Posts, dates, and timelines; 8 Platform rules; 9 Reverse image search; 10 Finding places in photos; 11 Sun, shadows, and time; 12 Maps and street views; 13 EXIF in photos; 14 Document metadata; 15 Removing metadata; 16 Metadata in real leaks; 17 What breach data is; 18 Have I Been Pwned; 19 The law and ethics of breach data; 20 Checking an organisation's exposure.

Steps: the author's own username checked across sites with Sherlock and a false positive explained; email address formats guessed for the fictional company; what made-up staff profiles reveal; a timeline from posts; reverse image search on a course photo; a photo of a Phnom Penh street geolocated from signs, shadows, and maps; `exiftool` reading GPS and author fields, then removing them; document metadata in the fictional company's PDFs; Have I Been Pwned for the reader's own address and a domain search; the law and ethics of breach data.

### Lesson 3 — Companies, Tools, Your Footprint, and Reporting (chapters 10, 11, 12, 13, 14)

Book sections: 1 Staff and roles; 2 Technology fingerprints; 3 Exposed services with Shodan and Censys; 4 Supply chain and partners; 5 theHarvester; 6 SpiderFoot; 7 Maltego graphs; 8 Choosing and checking tools; 9 Auditing yourself; 10 Removing and limiting data; 11 Privacy settings and habits; 12 Helping an organisation shrink its footprint; 13 Structure of a report; 14 Evidence and sources; 15 Confidence language; 16 Handling sensitive findings; 17 The brief and scope; 18 Collecting; 19 Analysing; 20 Reporting.

Steps: staff roles and email patterns of the fictional company; Wappalyzer and headers fingerprinting its site; Shodan and Censys searches explained on public examples; theHarvester and SpiderFoot run against the fictional company; a Maltego graph; tools compared and checked; the reader's own footprint audited and reduced; a checklist for an organisation; report structure, sources, and confidence words; the project: brief, collection, analysis, and a sourced report.

## Promises Between Lessons

| Made in | Promise                     | Kept in                                       |
| ------- | --------------------------- | --------------------------------------------- |
| 04      | DNS records                 | 1                                             |
| 3       | Email patterns for phishing | Social Engineering and Physical Security (16) |
| 3       | Exposed services            | Network Penetration Testing (13)              |
| 3       | Intelligence reports        | Cyber Threat Intelligence (30)                |
