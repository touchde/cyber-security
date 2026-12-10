# Networking for Security — Lesson Plan

How the 15 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 15 lessons became 15 chapters with 60 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Linux for Security (03). The learner leaves able to explain how a packet crosses a network layer by layer; plan subnets in IPv4 and IPv6; read TCP, UDP, DNS, HTTP, and TLS on the wire; capture and filter traffic with tcpdump and Wireshark; write and test firewall rules; build a WireGuard tunnel and explain pivoting; describe Wi-Fi security; and map and report on a small network they own, naming the attack each layer allows and its defence.

**Decisions (2026-12-10):**

- **A real network on the laptop:** three Ubuntu 26.04 VMs in Multipass (`net-1`, `net-2`, `net-gw`) on the lab network `10.66.0.0/24`, with `net-gw` routing and doing NAT; the Kali VM captures; Docker networks for small services.
- **Every attack is a lab demo with its defence:** ARP spoofing between two lab VMs with `arpspoof` and the switch-side and host-side defences; a rogue DHCP server and DHCP snooping explained; DNS tunnelling detected in a capture; a cleartext FTP password found in Wireshark and replaced with SFTP.
- **Tools:** tcpdump, Wireshark 4.x (and `tshark`), `ip`, `ss`, `dig`, `curl`, `nmap` 7.99 (light use; full scanning is in Network Penetration Testing, 13), `ipcalc`, nftables and ufw, WireGuard, CoreDNS 1.15 in `cs-net-dns`, and an SMTP server in `cs-net-mail` (Mailpit) for email authentication.
- **Wi-Fi without hardware:** concepts, frames in a saved capture, and the WPA handshake explained; attacking Wi-Fi with a real adapter is in Wireless and Radio Security (15).
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                                    | Taught in full in                              |
| ---------------------------------------- | ---------------------------------------------- |
| Linux commands, `ip`, `ss`, `ufw` basics | Linux for Security (03)                        |
| Scanning and attacking networks          | Network Penetration Testing (13)               |
| Wi-Fi attacks with real hardware         | Wireless and Radio Security (15)               |
| Network design, IDS, segmentation        | Network Defense and Security Architecture (22) |
| TLS and cryptography in depth            | Applied Cryptography (09)                      |
| Web application attacks                  | Web Application Security (11)                  |

## Lessons

| #   | Lesson                                            | Outline chapters   | Topics |
| --- | ------------------------------------------------- | ------------------ | ------ |
| 1   | Packets, Layers, and Addresses                    | 1, 2, 3, 4, 5      | 20     |
| 2   | Transport, DNS, HTTP, Routing, and Services       | 6, 7, 8, 9, 10     | 20     |
| 3   | Capture, Firewalls, Tunnels, Wi-Fi, and a Project | 11, 12, 13, 14, 15 | 20     |

### Lesson 1 — Packets, Layers, and Addresses (chapters 1, 2, 3, 4, 5)

Book sections: 1 Networks and the internet; 2 Packets; 3 Clients, servers, and protocols; 4 Where attackers sit on the path; 5 Layers and why they exist; 6 Encapsulation; 7 The TCP/IP model; 8 Attacks mapped to layers; 9 Ethernet frames; 10 MAC addresses; 11 Switches and the MAC table; 12 ARP and ARP spoofing; 13 IPv4 addresses; 14 Subnet masks and CIDR; 15 Calculating subnets; 16 Private, public, and special ranges; 17 Addresses and notation; 18 Neighbour discovery and SLAAC; 19 Dual-stack networks; 20 IPv6 blind spots in security.

Steps (Mac terminal, then the VMs, each step naming its machine): launch the three VMs and see their addresses; a packet's journey drawn and then seen in `tcpdump`; encapsulation shown layer by layer in Wireshark; a layer table with an attack and defence for each; frames and MAC addresses on `net-1`; the MAC table and ARP cache; ARP spoofing from Kali between `net-1` and `net-gw`, seen in a capture, then stopped with static ARP entries and explained against switch features; addresses and masks with `ipcalc`, subnetting `10.66.0.0/24` into four; special ranges; IPv6 link-local and global addresses, neighbour discovery in a capture, and a firewall that forgot IPv6.

### Lesson 2 — Transport, DNS, HTTP, Routing, and Services (chapters 6, 7, 8, 9, 10)

Book sections: 1 Ports; 2 The TCP handshake and connection states; 3 UDP; 4 Port scans as seen on the wire; 5 Names and records; 6 Resolution step by step; 7 DNS over TLS and HTTPS; 8 DNS attacks: spoofing, tunnelling, and takeover; 9 Requests and responses; 10 Headers, cookies, and status codes; 11 TLS and certificates; 12 HTTP/2 and HTTP/3; 13 Routers and routing tables; 14 Default gateways; 15 NAT and port forwarding; 16 Traceroute and path problems; 17 DHCP and rogue DHCP servers; 18 SSH; 19 SMTP and email authentication: SPF, DKIM, DMARC; 20 FTP, SMB, and other plain-text protocols.

Steps: `ss -tan` and ports; the handshake, `RST`, and `TIME_WAIT` captured; a UDP DNS query; a SYN scan from Kali seen on the wire; CoreDNS serving `acme.example` records, `dig +trace`, DNS over HTTPS with `curl`, a DNS tunnel's long queries spotted in a capture, and a dangling CNAME explained; HTTP with `curl -v`, cookies and headers, a TLS handshake and certificate chain with `openssl s_client`, HTTP/2 and HTTP/3; routes on `net-gw`, a missing default gateway, NAT with nftables and a port forward, `traceroute`; DHCP leases and a rogue server explained; SSH keys and fingerprints; SPF, DKIM, and DMARC records checked against Mailpit; an FTP login in plain text.

### Lesson 3 — Capture, Firewalls, Tunnels, Wi-Fi, and a Project (chapters 11, 12, 13, 14, 15)

Book sections: 1 Capturing with tcpdump and Wireshark; 2 Capture and display filters; 3 Following streams; 4 Finding passwords in plain-text traffic; 5 Stateless and stateful filtering; 6 Host firewalls with nftables and ufw; 7 Network firewalls and zones; 8 Testing firewall rules; 9 Kinds of VPN; 10 WireGuard; 11 IPsec in short; 12 SSH tunnels and pivoting; 13 How Wi-Fi works; 14 WPA2 and WPA3; 15 Enterprise Wi-Fi; 16 Wi-Fi threats in short; 17 Planning the work and its scope; 18 Discovering hosts and services; 19 Capturing and analysing traffic; 20 Writing the report.

Steps: capture on Kali with `tcpdump -w` and open it in Wireshark; capture and display filters; follow a TCP stream; find the FTP password in the capture and fix it with SFTP; stateless against stateful rules; nftables rules on `net-1` and the same with ufw; zones on `net-gw`; testing rules with `nc` and `nmap`; a WireGuard tunnel from the Mac to `net-2`; IPsec named; an SSH local and dynamic tunnel from Kali through `net-1` to `net-2`, and how defenders spot pivoting; Wi-Fi frames, the WPA2 four-way handshake, and WPA3's SAE in a saved capture; the project: scope written, hosts and services found, traffic analysed, and a short report with findings and fixes.

## Promises Between Lessons

| Made in | Promise                      | Kept in                                        |
| ------- | ---------------------------- | ---------------------------------------------- |
| 03      | Networking commands in short | 1–3                                            |
| 2       | Port scans seen on the wire  | Network Penetration Testing (13)               |
| 3       | Wi-Fi in short               | Wireless and Radio Security (15)               |
| 3       | Firewalls on hosts           | Network Defense and Security Architecture (22) |
