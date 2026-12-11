# Lab and Example Data

The lab and the made-up names every course shares, so courses agree with each other. There is **no storyline and there are no characters**: names only supply realistic targets and records. Decided on 2026-12-10 while planning courses 04–43, for the author's review.

## Ethics

- Every attack runs **only on systems the reader owns, or has written permission to test**: the reader's own lab from Building a Home Lab (08), and the deliberately vulnerable apps in it.
- Every key, password, token, card number, and personal detail is made up.
- No lesson is a ready-to-use weapon: attacks are shown to explain how they work and how to detect and stop them.
- Real malware never runs on the Mac. Malware lessons use samples written for the course that only imitate behaviour, the EICAR test file, and public training samples handled in an isolated VM without network.

## The Lab

- **The host:** a Mac with Apple Silicon (the author's machine: M2 Max, 32 GB). Docker Desktop, UTM, Multipass, and Lima.
- **The attacker VM:** Kali Linux (ARM64) in UTM, named `kali`; prompt `dara@kali:~$`.
- **Linux targets:** Ubuntu 26.04 LTS VMs in Multipass (`dara@ubuntu:~$`, as in courses 01–03) and containers.
- **Vulnerable apps in Docker:** OWASP Juice Shop, DVWA, WebGoat, crAPI, and others named per course; each runs only on the lab network.
- **Windows:** Windows 11 ARM in UTM (evaluation licence) for Windows topics; Samba as an Active Directory domain controller on Linux for AD basics.
- **What needs an x86 machine (the author's decision):** Windows Server for full Active Directory labs (05, 14), x86-only targets and tools (some exploitation, forensics, and malware-analysis VMs). This Mac cannot run x86 Windows Server at a usable speed. The options are a spare x86 PC, a lab server, or a short-lived cloud lab.
- **Hardware the author must supply:**
  - a Wi-Fi adapter with monitor mode and an RTL-SDR receiver (15)
  - an ESP32 board, a USB-to-serial adapter, a cheap router or camera, and a logic analyzer (20)
  - a second phone or emulator images for mobile testing (12)

## Networks and Names

- **Lab network:** `10.66.0.0/24`, host-only, no route to the internet unless a lesson says so. The Kali VM is `10.66.0.10`; targets start at `10.66.0.20`.
- **Documentation addresses** (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`) and **`.example` domains** stand for the internet in text.
- **Made-up organisations:**
  - `Acme Co.` (`acme.example`; AD domain `ad.acme.example`, NetBIOS `ACME`)
  - `Angkor Dental Clinic` (`angkordental.example`)
  - `Mekong Microfinance` (`mekongmf.example`) for banking and fraud examples
  - `Sokha Logistics` (`sokhalogistics.example`)
- **Users:** made-up staff names in Khmer and English; a few passwords are deliberately weak, and the book says so.

## Course Ports

Each course uses ports **59NN0–59NN9** (NN = course number) on the Mac, and containers named `cs-<short>-*`. Never touch the reader's own containers or VMs: only `cs-*` containers and the VMs a course creates.

| Course                 | Ports                                          | Containers and VMs                                          |
| ---------------------- | ---------------------------------------------- | ----------------------------------------------------------- |
| 04 Networking          | internal lab (CoreDNS :53, Mailpit :1025/:8025) | Docker lab `cs-net` on `cs-net-lan` (10.66.0.0/24) + `cs-net-dmz` (10.66.1.0/24): `cs-net-1`, `cs-net-2`, `cs-net-gw`, `cs-net-kali`, `cs-net-dns`, `cs-net-mail` |
| 05 Windows and AD      | none (VMs only)                                | VMs `win-1` (UTM), `dc-1` (Multipass)                       |
| 07 Python              | 59070–59079 lab services                       | `cs-py-*`                                                   |
| 08 Home Lab            | 59080–59082 Wazuh, 59083–59089 web targets     | `kali`, `win-1`, `dc-1`, targets; `cs-lab-*`                |
| 09 Cryptography        | 59090–59094 challenge services                 | `cs-crypto-*`                                               |
| 10 OSINT               | 59100–59104 fictional company site, SpiderFoot | `cs-osint-*`                                                |
| 11 Web Security        | 59110–59116 lab web apps                       | `cs-web-*`                                                  |
| 12 Mobile Testing      | 59120 MobSF                                    | `cs-mob-mobsf`; Android emulator                            |
| 13 Network Pentest     | 59130–59139 isolated targets and reports       | `cs-netpent-*`; lab-only Kali/target VMs                    |
| 14 Active Directory    | 59140–59149 dashboards and telemetry           | `cs-ad-*`; isolated domain VMs (x86 Server prerequisite)    |
| 15 Wireless            | 59150–59159 local broker and captures          | `cs-wifi-*`; owned AP and author-supplied radio hardware    |
| 16 Social Engineering  | 59160–59169 Mailpit and synthetic pages        | `cs-social-*`; closed simulation only                       |
| 17 Messaging Security   | 59170–59179 local mock and bot services    | `cs-msg-*`; owned Telegram test bot/group only              |
| 18 Reverse Engineering | 59180–59189 local analysis artifacts           | `cs-re-*`; synthetic binaries, offline                      |
| 19 Binary Exploitation | 59190–59199 local challenge services           | `cs-pwn-*`; offline purpose-built challenges                |
| 20 Advanced Research   | 59200–59209 local fuzzing/report tools         | `cs-vuln-*`; emulator and training targets                  |
| 21 IoT and Hardware    | 59210–59219 local MQTT/CoAP services           | `cs-iot-*`; owned devices only                              |
| 22 Red Team            | 59220–59229 dashboards and simulators          | `cs-red-*`; isolated emulation only                         |
| 23 Network Defense     | 59230–59234 dashboards and test services       | OPNsense, zone VMs, sensor; `cs-netdef-*`                   |
| 24 Hardening           | 59240–59242 Wazuh and reports                  | fleet VMs; `cs-hard-*`                                      |
| 25 Vulnerability Mgmt  | 59250–59253 OpenVAS, DefectDojo                | `cs-vm-*`                                                   |
| 26 SOC                 | 59260–59266 SIEM, cases, SOAR                  | `cs-soc-*`                                                  |
| 27 Detection           | 59270–59273 Velociraptor, RITA                 | `cs-det-*`                                                  |
| 28 Incident Response   | 59280–59282 Velociraptor, cases                | `cs-ir-*`                                                   |
| 29 Forensics           | 59290 Timesketch                               | `cs-for-*`                                                  |
| 30 Malware Analysis    | none (isolated VM)                             | analysis VM without network                                 |
| 31 Threat Intelligence | 59310 MISP                                     | `cs-cti-misp`                                               |
| 32 Dark Web            | none (onion service only)                      | `cs-dark-onion`                                             |
| 33 Secure Development  | 59330–59333 the notes app                      | `cs-dev-*`                                                  |
| 34 Data Security       | 59340–59343 PostgreSQL, MinIO, Vault           | `cs-data-*`                                                 |
| 35 Cloud Security      | 59350 LocalStack                               | `cs-cloud-localstack`                                       |
| 36 Containers          | 59360–59363 cluster services                   | `cs-k8s-*`                                                  |
| 37 IAM                 | 59370–59372 Keycloak and apps                  | `cs-iam-*`                                                  |
| 38 OT and ICS          | 59380–59384 simulated plant                    | `cs-ot-*`                                                   |
| 40 Blockchain          | 59400 anvil                                    | local chain                                                 |
| 41 AI Security         | 59410–59412 the assistant                      | `cs-ai-*`                                                   |
| 42 GRC                 | 59420 GRC tool                                 | `cs-grc-*`                                                  |
| 44 Capstone            | 59440–59449 course challenges                  | `cs-ctf-*`                                                  |
