# Network Defense and Security Architecture — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 13 lessons became 13 chapters with 52 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished the Foundations courses (01–09). The learner leaves able to design a segmented network with documented trust boundaries; write and review firewall rule sets; run Suricata as IDS and IPS; build secure remote access; plan zero trust; secure DNS and email; control network access with 802.1X; harden network devices; plan for DDoS; and use honeypots and canary tokens.

**Decisions (2026-12-10):**

- **A virtual network on the Mac:** OPNsense in UTM as the firewall, Ubuntu VMs as zones (users, servers, DMZ, management), Suricata 8 on a sensor VM, FreeRADIUS, and Unbound for DNS.
- **Defence measured:** each control is tested from Kali with harmless traffic (connection checks, test signatures such as the EICAR string over HTTP, a DNS tunnelling sample capture).
- **Tools:** OPNsense, nftables, Suricata 8.0, Zeek 9 named, WireGuard, FreeRADIUS, Unbound with DNSSEC, OpenCanary, Canarytokens.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                   | Taught in full in                             |
| ----------------------- | --------------------------------------------- |
| Network basics          | Networking for Security (04)                  |
| Monitoring and alerts   | Security Operations (SOC) (25)                |
| Detection rules         | Detection Engineering and Threat Hunting (26) |
| Identity for zero trust | Identity and Access Management (36)           |
| Cloud networks          | Cloud Security (34)                           |

## Lessons

| #   | Lesson                                            | Outline chapters | Topics |
| --- | ------------------------------------------------- | ---------------- | ------ |
| 1   | Design, Firewalls, Segmentation, and IDS          | 1, 2, 3, 4       | 16     |
| 2   | Remote Access, Zero Trust, DNS, Gateways, and NAC | 5, 6, 7, 8, 9    | 20     |
| 3   | Devices, DDoS, Deception, and a Project           | 10, 11, 12, 13   | 16     |

### Lesson 1 — Design, Firewalls, Segmentation, and IDS (chapters 1, 2, 3, 4)

Book sections: 1 Defence in depth for networks; 2 Zones and trust boundaries; 3 Reference architectures; 4 Documenting a network; 5 Rule design and ordering; 6 Stateful firewalls with nftables and OPNsense; 7 Application awareness and TLS inspection; 8 Reviewing and cleaning rule sets; 9 Why flat networks fail; 10 VLANs and trunks; 11 Micro-segmentation; 12 Testing segmentation; 13 Signature and anomaly detection; 14 Suricata in IDS and IPS mode; 15 Writing and tuning rules; 16 Where to place sensors.

Steps (UTM and Multipass VMs; Kali for tests): the lab drawn as zones; OPNsense installed with four interfaces; rules written, ordered, and reviewed; VLANs on a Linux bridge; a flat network compared with a segmented one using connection tests; Suricata installed on a sensor, a rule written, tuned, and switched to IPS mode.

### Lesson 2 — Remote Access, Zero Trust, DNS, Gateways, and NAC (chapters 5, 6, 7, 8, 9)

Book sections: 1 Remote access choices; 2 WireGuard and IPsec gateways; 3 Bastion hosts and jump boxes; 4 MFA for remote access; 5 Zero trust principles; 6 Identity-aware proxies; 7 Device posture; 8 A zero trust roadmap; 9 Protective DNS and filtering; 10 DNSSEC; 11 Monitoring DNS for tunnelling and malware; 12 Securing your own DNS servers; 13 Email filtering and sandboxing; 14 SPF, DKIM, and DMARC enforcement; 15 Web proxies and URL filtering; 16 TLS inspection trade-offs; 17 802.1X on wired networks; 18 RADIUS with FreeRADIUS; 19 Guest and IoT networks; 20 Posture checks.

Steps: WireGuard gateway with MFA on a bastion; an identity-aware proxy (Pomerium or oauth2-proxy) in front of an internal app; protective DNS with Unbound, DNSSEC validation, and a DNS tunnel sample spotted; DMARC enforced in Mailpit; a web proxy with URL filtering; 802.1X with FreeRADIUS.

### Lesson 3 — Devices, DDoS, Deception, and a Project (chapters 10, 11, 12, 13)

Book sections: 1 Management planes; 2 Secure protocols and AAA; 3 Firmware and configuration backups; 4 Device benchmarks; 5 Kinds of DDoS; 6 Rate limiting and SYN cookies; 7 Upstream and CDN protection; 8 A DDoS response plan; 9 Why deception works; 10 Low-interaction honeypots; 11 Canary tokens; 12 Alerting on deception; 13 Requirements; 14 The design; 15 Building and testing; 16 The design document.

Steps: a device's management plane locked down and its config backed up; SYN cookies and rate limits; a DDoS plan; OpenCanary and a canary token alerting; the project: requirements, a design, the build, tests, and a design document.

## Promises Between Lessons

| Made in | Promise             | Kept in                             |
| ------- | ------------------- | ----------------------------------- |
| 04      | Firewalls on hosts  | 1                                   |
| 1       | Suricata alerts     | Security Operations (SOC) (25)      |
| 2       | Zero trust identity | Identity and Access Management (36) |
