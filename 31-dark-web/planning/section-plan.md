# Anonymity, Privacy, and the Dark Web — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 14 chapters with 67 topics, merged into 4 lessons.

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

| #   | Lesson                                      | Outline chapters | Topics |
| --- | ------------------------------------------- | ---------------- | ------ |
| 1   | Layers, Tor, and Onion Services             | 1, 2, 3          | 17     |
| 2   | Other Networks, Safe Use, VPNs, and OPSEC   | 4, 5, 6, 7       | 19     |
| 3   | Markets, Extortion, Tracing, and Monitoring | 8, 9, 10, 11     | 18     |
| 4   | Investigations, Law, and an Onion Service   | 12, 13, 14       | 13     |

### Lesson 1 — Layers, Tor, and Onion Services (chapters 1, 2, 3)

Book sections: 1 The surface web; 2 The deep web; 3 Darknets and the dark web; 4 Why anonymity networks exist; 5 Legitimate uses: journalists, activists, privacy; 6 Myths and media; 7 Onion routing; 8 Relays: guards, middles, and exits; 9 Circuits and streams; 10 Directory authorities and consensus; 11 Bridges and pluggable transports; 12 Tor's threat model and its limits; 13 How onion addresses work; 14 Introduction points and rendezvous; 15 Client authorisation; 16 Onion-Location and legitimate sites; 17 Who runs onion services and why.

Steps: the layers drawn; legitimate uses; myths; Tor installed and a circuit inspected in Tor Browser; relays and consensus read from public metrics; bridges; Tor's threat model; onion address structure; introduction and rendezvous; client authorisation; Onion-Location on legitimate sites.

### Lesson 2 — Other Networks, Safe Use, VPNs, and OPSEC (chapters 4, 5, 6, 7)

Book sections: 1 I2P and garlic routing; 2 Freenet/Hyphanet; 3 Mixnets: Nym and Loopix; 4 Comparing networks; 5 Tor Browser and its security levels; 6 Tails; 7 Whonix; 8 What Tor does not protect; 9 Safe habits; 10 What a VPN hides and from whom; 11 Proxies and SOCKS; 12 Choosing a VPN: logs, jurisdiction, audits; 13 VPNs against Tor; 14 DNS and WebRTC leaks; 15 OPSEC basics; 16 Mistakes from public court cases; 17 Browser fingerprinting; 18 Metadata leaks; 19 Writing style and time zones.

Steps: I2P, Hyphanet, and mixnets compared; Tor Browser security levels; Tails booted in UTM; Whonix named; what Tor does not protect; a VPN's view drawn; proxies; choosing a VPN; DNS and WebRTC leaks checked; fingerprinting with EFF's Cover Your Tracks; OPSEC failures from public court cases.

### Lesson 3 — Markets, Extortion, Tracing, and Monitoring (chapters 8, 9, 10, 11)

Book sections: 1 Market models in public research; 2 Escrow and reputation; 3 Exit scams; 4 Forums and access brokers; 5 What takedowns show; 6 Double and triple extortion; 7 Leak sites as seen in research; 8 Affiliates and ransomware-as-a-service; 9 What victims should and should not do; 10 Bitcoin's public ledger; 11 Clustering heuristics; 12 Mixers and privacy coins; 13 Sanctions; 14 Tracing in public cases; 15 What organisations monitor for; 16 Commercial and open-source monitoring; 17 Leaked credentials and data; 18 Acting on findings.

Steps: market and forum models from academic research; escrow, reputation, and exit scams; access brokers; takedowns; extortion and RaaS from public reports; victim guidance; a public case traced on a block explorer; mixers, privacy coins, and sanctions; a monitoring plan for Acme Co.

### Lesson 4 — Investigations, Law, and an Onion Service (chapters 12, 13, 14)

Book sections: 1 Case studies from court records; 2 Mistakes that identified people; 3 Cooperation between agencies; 4 Lessons for defenders; 5 Laws on access and content; 6 Research ethics; 7 Personal safety and wellbeing; 8 Rules for this course; 9 Planning the service; 10 Running it with Tor; 11 Client authorisation; 12 Hardening; 13 Monitoring and write-up.

Steps: investigation case studies from court records; laws, ethics, and wellbeing; the project: the reader's own onion service in Docker with client authorisation, hardening, and monitoring.

## Promises Between Lessons

| Made in | Promise              | Kept in                                     |
| ------- | -------------------- | ------------------------------------------- |
| 30      | Intelligence sources | 3                                           |
| 3       | Crypto tracing       | Blockchain and Smart Contract Security (39) |
