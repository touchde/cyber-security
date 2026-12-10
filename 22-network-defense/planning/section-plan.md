# Network Defense and Security Architecture — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 70 topics, merged into 5 lessons.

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

| #   | Lesson                                       | Outline chapters | Topics |
| --- | -------------------------------------------- | ---------------- | ------ |
| 1   | Design, Firewalls, and Segmentation          | 1, 2, 3          | 18     |
| 2   | IDS, IPS, and Remote Access                  | 4, 5             | 12     |
| 3   | Zero Trust, DNS, and Gateways                | 6, 7, 8          | 16     |
| 4   | Access Control, Devices, DDoS, and Deception | 9, 10, 11, 12    | 19     |
| 5   | Project: Design and Defend the Lab Network   | 13               | 5      |

### Lesson 1 — Design, Firewalls, and Segmentation (chapters 1, 2, 3)

Book sections: 1 Defence in depth for networks; 2 Zones and trust boundaries; 3 North-south and east-west traffic; 4 Reference architectures; 5 Documenting a network; 6 Rule design and ordering; 7 Stateful firewalls with nftables; 8 OPNsense as a network firewall; 9 Application awareness; 10 TLS inspection trade-offs; 11 Logging firewall decisions; 12 Reviewing and cleaning rule sets; 13 Why flat networks fail; 14 VLANs and 802.1Q; 15 Trunks and native VLANs; 16 Inter-VLAN routing and filtering; 17 Micro-segmentation; 18 Testing segmentation.

Steps (UTM and Multipass VMs; Kali for tests): the lab drawn as zones with trust boundaries; north-south and east-west flows; OPNsense with four interfaces; rules written, ordered, logged, and reviewed; nftables equivalents; VLANs on a Linux bridge, trunks, and inter-VLAN filtering; a flat network compared with a segmented one using connection tests.

### Lesson 2 — IDS, IPS, and Remote Access (chapters 4, 5)

Book sections: 1 Signature and anomaly detection; 2 Where to place sensors; 3 Suricata in IDS mode; 4 Writing Suricata rules; 5 Tuning noisy rules; 6 Suricata in IPS mode; 7 Zeek alongside Suricata; 8 Remote access choices; 9 WireGuard gateways; 10 IPsec gateways in short; 11 Bastion hosts and jump boxes; 12 MFA for remote access.

Steps: sensor placement; Suricata in IDS mode with a rule written and tuned; IPS mode blocking test traffic such as the EICAR string over HTTP; Zeek logs beside Suricata alerts; a WireGuard gateway; IPsec named; a bastion with MFA.

### Lesson 3 — Zero Trust, DNS, and Gateways (chapters 6, 7, 8)

Book sections: 1 Zero trust principles; 2 NIST SP 800-207; 3 Identity-aware proxies; 4 Device posture; 5 Moving from VPN to zero trust; 6 A zero trust roadmap; 7 Protective DNS and filtering; 8 DNSSEC; 9 Encrypted DNS in organisations; 10 Monitoring DNS for tunnelling and malware; 11 Securing your own DNS servers; 12 Email filtering and sandboxing; 13 SPF, DKIM, and DMARC enforcement; 14 Web proxies and URL filtering; 15 Data leaving through gateways; 16 TLS inspection and privacy.

Steps: zero trust principles and NIST SP 800-207; an identity-aware proxy (Pomerium or oauth2-proxy) in front of an internal app; device posture; a roadmap from VPN; protective DNS with Unbound, DNSSEC validation, encrypted DNS policy, and a tunnelling sample spotted; DMARC enforced in Mailpit; a web proxy with URL filtering.

### Lesson 4 — Access Control, Devices, DDoS, and Deception (chapters 9, 10, 11, 12)

Book sections: 1 802.1X on wired networks; 2 RADIUS with FreeRADIUS; 3 MAC authentication bypass and its risks; 4 Guest and IoT networks; 5 Posture checks; 6 Management planes; 7 Secure protocols and AAA; 8 Firmware updates; 9 Configuration backups; 10 Device benchmarks; 11 Kinds of DDoS; 12 Rate limiting and SYN cookies; 13 Upstream and CDN protection; 14 A DDoS response plan; 15 Why deception works; 16 Low-interaction honeypots; 17 OpenCanary; 18 Canary tokens; 19 Alerting on deception.

Steps: 802.1X with FreeRADIUS and the MAC bypass risk; guest and IoT networks; a device's management plane locked down, AAA, firmware, and backups; SYN cookies and rate limits; a DDoS plan; OpenCanary and a canary token alerting.

### Lesson 5 — Project: Design and Defend the Lab Network (chapter 13)

Book sections: 1 Requirements; 2 The design; 3 Building it; 4 Testing every control; 5 The design document.

Steps: the project: requirements, a design, the build, every control tested with harmless traffic, and a design document.

## Promises Between Lessons

| Made in | Promise             | Kept in                             |
| ------- | ------------------- | ----------------------------------- |
| 04      | Firewalls on hosts  | 1                                   |
| 2       | Suricata alerts     | Security Operations (SOC) (25)      |
| 3       | Zero trust identity | Identity and Access Management (36) |
