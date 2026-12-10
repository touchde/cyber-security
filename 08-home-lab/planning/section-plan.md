# Building a Home Lab — Lesson Plan

How the 10 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 10 lessons became 10 chapters with 40 topics, merged into 2 lessons.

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
| SIEM work and alerts     | Security Operations (SOC) (25)                                          |
| Detection rules          | Detection Engineering and Threat Hunting (26)                           |
| CTF practice in depth    | Capstone and CTF Practice (43)                                          |

## Lessons

| #   | Lesson                                          | Outline chapters  | Topics |
| --- | ----------------------------------------------- | ----------------- | ------ |
| 1   | Rules, Virtual Machines, Networks, and Kali     | 1, 2, 3, 4        | 16     |
| 2   | Targets, a Domain, a SIEM, Resets, and Practice | 5, 6, 7, 8, 9, 10 | 24     |

### Lesson 1 — Rules, Virtual Machines, Networks, and Kali (chapters 1, 2, 3, 4)

Book sections: 1 Why practise in a lab; 2 The law and written permission; 3 Scope and rules of engagement; 4 Keeping the lab away from real networks; 5 Hypervisors and emulation; 6 UTM on Apple Silicon; 7 VirtualBox and VMware compared; 8 Resources: CPU, memory, and disk; 9 Host-only, NAT, and bridged networks; 10 The lab network plan; 11 DNS and names in the lab; 12 When the lab may reach the internet; 13 Installing Kali in UTM; 14 First steps and updates; 15 The tools Kali brings; 16 Keeping Kali safe.

Steps: a rules-of-engagement template filled in for the lab; a short, dated summary of the relevant Cambodian laws; hypervisors against emulation; UTM installed on the Mac, a VM's CPU, memory, and disk set (screenshots); VirtualBox and VMware Fusion compared in a table; host-only, NAT, and bridged networks drawn; the lab network created in UTM and Multipass with `10.66.0.0/24`; lab names in `/etc/hosts` and a small DNS; Kali installed in UTM (screenshots), updated, its tools listed by category; Kali's own firewall and no shared folders with the Mac.

### Lesson 2 — Targets, a Domain, a SIEM, Resets, and Practice (chapters 5, 6, 7, 8, 9, 10)

Book sections: 1 What makes a good target; 2 Web targets in Docker; 3 Vulnerable VMs and ARM limits; 4 Vulhub and other target collections; 5 What a domain lab needs; 6 Samba and Windows 11 ARM; 7 Windows Server labs on x86 or in the cloud; 8 Lab users with weak and strong settings; 9 Why log the lab; 10 Wazuh as a SIEM; 11 Agents on Linux and Windows; 12 Seeing an attack in the SIEM; 13 Snapshots before every exercise; 14 Golden images; 15 Backing up the lab; 16 Resetting a broken target; 17 Docker for targets; 18 Compose files for a lab; 19 Isolated container networks; 20 Cleaning up; 21 Online practice platforms; 22 Capture the flag events; 23 Taking notes and writing up; 24 Staying legal and ethical online.

Steps: Juice Shop, DVWA, WebGoat, and crAPI in Docker on the lab network (`~/lab/targets/compose.yaml`); Metasploitable under emulation and its speed measured; a Vulhub target built for arm64; the course 05 Samba domain and `win-1` reused, with deliberately weak lab accounts documented; Windows Server options on x86 or in the cloud and their costs; Wazuh single-node in Docker, agents on an Ubuntu target and `win-1`, and a brute-force attempt from Kali seen as an alert (screenshot); snapshots in UTM and Multipass, a golden image, a lab backup, and a broken target reset; a Compose lab with an internal network and clean-up; practice platforms and CTFs in a table, a note-taking template, and online ethics.

## Promises Between Lessons

| Made in | Promise                        | Kept in                        |
| ------- | ------------------------------ | ------------------------------ |
| 01–07   | Labs described per course      | 1–2                            |
| 2       | Wazuh in the lab               | Security Operations (SOC) (25) |
| 2       | The lab for every later course | Courses 09–43                  |
