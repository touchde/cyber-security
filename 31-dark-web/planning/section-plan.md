# Anonymity, Privacy, and the Dark Web — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 14 lessons became 14 chapters with 56 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Cyber Threat Intelligence (30). The learner leaves able to explain how Tor, onion services, I2P, and mixnets work and what they protect; use Tor and Tails safely; judge VPNs and proxies; recognise OPSEC failures from public cases; describe criminal markets, extortion, and crypto tracing from public research; plan dark web monitoring for an organisation; and run their own onion service safely.

**Decisions (2026-12-10):**

- **No visits to criminal sites:** markets, forums, and leak sites are taught from public research, court records, and takedown notices, with screenshots only from published sources; the only onion service the reader visits is their own.
- **Hands-on:** Tor and Tor Browser on the Mac and Kali, Tails in UTM, an onion service in Docker (`cs-dark-onion`), Bitcoin's public ledger in a block explorer for a public case.
- **Law and wellbeing:** a dated summary of relevant laws and a wellbeing note.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic               | Taught in full in                                       |
| ------------------- | ------------------------------------------------------- |
| Networking and TLS  | Networking for Security (04), Applied Cryptography (09) |
| Threat intelligence | Cyber Threat Intelligence (30)                          |
| Blockchain          | Blockchain and Smart Contract Security (39)             |
| Ransomware response | Incident Response (27)                                  |
| Privacy and data    | Data Security and Backups (33)                          |

## Lessons

| #   | Lesson                                                      | Outline chapters | Topics |
| --- | ----------------------------------------------------------- | ---------------- | ------ |
| 1   | Layers, Tor, Onion Services, and Other Networks             | 1, 2, 3, 4       | 16     |
| 2   | Safe Use, VPNs, and OPSEC                                   | 5, 6, 7          | 12     |
| 3   | Markets, Extortion, Tracing, Monitoring, and Investigations | 8, 9, 10, 11, 12 | 20     |
| 4   | Law, Ethics, and an Onion Service                           | 13, 14           | 8      |

### Lesson 1 — Layers, Tor, Onion Services, and Other Networks (chapters 1, 2, 3, 4)

Book sections: 1 Three layers of the web; 2 Why anonymity networks exist; 3 Legitimate uses: journalists, activists, privacy; 4 Myths and media; 5 Onion routing; 6 Relays, guards, and exits; 7 Directory authorities and consensus; 8 Tor's threat model; 9 How onion addresses work; 10 Introduction and rendezvous; 11 Client authorisation; 12 Who runs onion services and why; 13 I2P; 14 Freenet/Hyphanet; 15 Mixnets: Nym and Loopix; 16 Comparing networks.

Steps: the three layers drawn; Tor installed and a circuit inspected in Tor Browser; relays and consensus read from public metrics; onion address structure; I2P and mixnets compared in a table.

### Lesson 2 — Safe Use, VPNs, and OPSEC (chapters 5, 6, 7)

Book sections: 1 Tor Browser and its settings; 2 Tails; 3 What Tor does not protect; 4 Safe habits; 5 What a VPN hides and from whom; 6 Proxies and SOCKS; 7 Choosing a VPN; 8 VPNs against Tor; 9 OPSEC basics; 10 Mistakes from public court cases; 11 Browser fingerprinting; 12 Metadata leaks.

Steps: Tor Browser security levels; Tails booted in UTM; what Tor does not protect; a VPN's view drawn; fingerprinting checked with EFF's Cover Your Tracks; OPSEC failures from public court cases.

### Lesson 3 — Markets, Extortion, Tracing, Monitoring, and Investigations (chapters 8, 9, 10, 11, 12)

Book sections: 1 Market models in public research; 2 Escrow, reputation, and exit scams; 3 Forums and access brokers; 4 What takedowns show; 5 Double and triple extortion; 6 Leak sites as seen in research; 7 Affiliates and ransomware-as-a-service; 8 What victims should and should not do; 9 Bitcoin's public ledger; 10 Clustering and heuristics; 11 Mixers, privacy coins, and sanctions; 12 Tracing in public cases; 13 What organisations monitor for; 14 Commercial and open-source monitoring; 15 Leaked credentials and data; 16 Acting on findings; 17 Case studies from court records; 18 Mistakes that identified people; 19 Cooperation between agencies; 20 Lessons for defenders.

Steps: market and forum models from academic research; extortion models from public reports; a public case traced on a block explorer; a dark web monitoring plan for Acme Co.; investigation case studies from court records.

### Lesson 4 — Law, Ethics, and an Onion Service (chapters 13, 14)

Book sections: 1 Laws on access and content; 2 Research ethics; 3 Personal safety and wellbeing; 4 Rules for this course; 5 Planning the service; 6 Running it with Tor; 7 Client authorisation and hardening; 8 Monitoring and write-up.

Steps: laws and ethics; the project: the reader's own onion service built in Docker, client authorisation, hardening, and monitoring.

## Promises Between Lessons

| Made in | Promise              | Kept in                                     |
| ------- | -------------------- | ------------------------------------------- |
| 30      | Intelligence sources | 3                                           |
| 3       | Crypto tracing       | Blockchain and Smart Contract Security (39) |
