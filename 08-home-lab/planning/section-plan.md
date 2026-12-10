# Building a Home Lab — Lesson Plan

How the 10 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 10 chapters with 52 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Python for Security (07). The learner leaves able to explain the law and the rules of engagement; build an isolated lab on their own computer with UTM, Multipass, and Docker; install and keep Kali safe; run vulnerable web apps and VMs; set up a small Windows domain; collect lab logs in Wazuh and see an attack there; snapshot, back up, and reset; and pick practice platforms and CTFs.

**Decisions (2026-12-10):**

- **The lab every later course uses** is decided here and written in `EXAMPLE-DATA.md`: UTM for Kali and Windows 11 ARM, Multipass for Ubuntu targets, Docker for vulnerable apps, the host-only network `10.66.0.0/24`.
- **Apple Silicon limits named honestly:** x86-only targets such as Metasploitable 2 run only under slow emulation; ARM-friendly targets (Juice Shop, DVWA, WebGoat, crAPI, Vulhub images that build for arm64) are preferred; a Windows Server domain needs an x86 machine or a cloud lab (the author's decision).
- **SIEM:** Wazuh 4.14 (single-node Docker deployment, `cs-lab-wazuh` on 59080–59082) with agents on an Ubuntu target and `win-1`; Security Onion named for x86 labs.
- **Laws and rules:** Cambodia's laws on computer crime and personal data in short (dated and sourced), written permission, scope, and rules of engagement, with a template.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                    | Taught in full in                                                       |
| ------------------------ | ----------------------------------------------------------------------- |
| Linux and Windows basics | Linux for Security (03), Windows and Active Directory Fundamentals (05) |
| Using the attack tools   | Offensive courses 10–21                                                 |
| SIEM work and alerts     | Security Operations (25)                                                |
| Detection rules          | Detection Engineering and Threat Hunting (26)                           |
| CTF practice in depth    | Capstone and CTF Practice (43)                                          |

## Lessons

| #   | Lesson                                   | Outline chapters | Topics |
| --- | ---------------------------------------- | ---------------- | ------ |
| 1   | Rules and Virtual Machines               | 1, 2             | 12     |
| 2   | Lab Networks and Kali                    | 3, 4             | 10     |
| 3   | Targets and a Windows Domain             | 5, 6             | 11     |
| 4   | A SIEM, Resets, Containers, and Practice | 7, 8, 9, 10      | 19     |

### Lesson 1 — Rules and Virtual Machines (chapters 1, 2)

Book sections: 1 Why practise in a lab; 2 Computer crime laws and Cambodia's rules in short; 3 Written permission; 4 Scope and rules of engagement; 5 Keeping the lab away from real networks; 6 A rules-of-engagement template; 7 Hypervisors: type 1 and type 2; 8 Virtualisation against emulation; 9 UTM on Apple Silicon; 10 VirtualBox and VMware Fusion compared; 11 Multipass and Lima for Linux VMs; 12 Resources: CPU, memory, and disk.

Steps: why a lab; a dated summary of computer crime laws and Cambodia's rules; written permission and scope; a rules-of-engagement template filled in for the lab; type 1 and type 2 hypervisors; virtualisation against emulation; UTM installed and a VM sized (screenshots); VirtualBox and VMware Fusion compared; Multipass and Lima; a resource table.

### Lesson 2 — Lab Networks and Kali (chapters 3, 4)

Book sections: 1 Host-only, NAT, and bridged networks; 2 The lab network plan; 3 Addresses and names; 4 A small DNS for the lab; 5 When the lab may reach the internet; 6 What Kali is; 7 Installing Kali in UTM; 8 First steps: users, updates, and keyboard; 9 The tools Kali brings, by category; 10 Keeping Kali safe: no shared folders, its own firewall.

Steps: host-only, NAT, and bridged networks drawn; the lab network `10.66.0.0/24` created in UTM and Multipass; addresses and names; a small DNS; when the lab may reach the internet; Kali installed in UTM (screenshots), users and updates, tools listed by category, no shared folders and its own firewall.

### Lesson 3 — Targets and a Windows Domain (chapters 5, 6)

Book sections: 1 What makes a good target; 2 Web targets in Docker; 3 A Compose file for targets; 4 Vulnerable VMs and ARM limits; 5 Vulhub and other target collections; 6 Never exposing targets; 7 What a domain lab needs; 8 Samba and Windows 11 ARM; 9 Windows Server labs on x86 or in the cloud; 10 Lab users with weak and strong settings; 11 Documenting the domain.

Steps: Juice Shop, DVWA, WebGoat, and crAPI in `~/lab/targets/compose.yaml` on the lab network; Metasploitable under emulation and its speed measured; a Vulhub target for arm64; targets never exposed; the course 05 Samba domain and `win-1` reused; Windows Server options on x86 or in the cloud; weak lab accounts documented.

### Lesson 4 — A SIEM, Resets, Containers, and Practice (chapters 7, 8, 9, 10)

Book sections: 1 Why log the lab; 2 Wazuh as a SIEM; 3 Installing Wazuh in Docker; 4 Agents on Linux and Windows; 5 Seeing an attack in the SIEM; 6 Security Onion for x86 labs; 7 Snapshots before every exercise; 8 Golden images; 9 Backing up the lab; 10 Resetting a broken target; 11 Docker for targets; 12 Compose files for a lab; 13 Isolated container networks; 14 Resource limits; 15 Cleaning up; 16 Online practice platforms; 17 Capture the flag events; 18 Taking notes and writing up; 19 Staying legal and ethical online.

Steps: Wazuh single-node in Docker; agents on an Ubuntu target and `win-1`; a brute-force attempt from Kali seen as an alert (screenshot); Security Onion named; snapshots, a golden image, a lab backup, and a reset; a Compose lab with an internal network, resource limits, and clean-up; practice platforms and CTFs; a note-taking template; online ethics.

## Promises Between Lessons

| Made in | Promise                        | Kept in                        |
| ------- | ------------------------------ | ------------------------------ |
| 01–07   | Labs described per course      | 1–2                            |
| 4       | Wazuh in the lab               | Security Operations (SOC) (25) |
| 4       | The lab for every later course | Courses 09–43                  |
