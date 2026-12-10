# Networking for Security — Lesson Plan

How the 15 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 15 chapters with 97 topics, merged into 3 lessons.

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
| 1   | Packets, Layers, and Addresses                    | 1, 2, 3, 4, 5      | 30     |
| 2   | Transport, DNS, HTTP, Routing, and Services       | 6, 7, 8, 9, 10     | 36     |
| 3   | Capture, Firewalls, Tunnels, Wi-Fi, and a Project | 11, 12, 13, 14, 15 | 31     |

### Lesson 1 — Packets, Layers, and Addresses (chapters 1, 2, 3, 4, 5)

Book sections: 1 What a network is; 2 From home network to the internet: ISPs, exchanges, and backbones; 3 Packets and why data is split; 4 Clients, servers, and peers; 5 Protocols and standards bodies (IETF, RFCs); 6 Where an attacker can sit on the path; 7 Why layers exist; 8 The seven OSI layers; 9 The four TCP/IP layers; 10 Encapsulation and headers; 11 Attacks and defences mapped to layers; 12 Ethernet frames; 13 MAC addresses and vendors; 14 Hubs, switches, and the MAC table; 15 Broadcast domains; 16 How ARP works; 17 ARP spoofing in the lab; 18 Defences: static entries, Dynamic ARP Inspection, port security; 19 IPv4 addresses in binary; 20 Subnet masks and CIDR; 21 Network, broadcast, and host addresses; 22 Splitting a network into subnets; 23 Private, public, and special ranges; 24 ICMP and ping; 25 Why IPv6; 26 Address notation and shortening; 27 Address types: link-local, global, unique local; 28 Neighbour discovery and SLAAC; 29 Dual-stack networks; 30 IPv6 blind spots in firewalls and monitoring.

Steps (Mac terminal, then the VMs, each step naming its machine): launch the three VMs and see their addresses; a packet's journey drawn and then seen in `tcpdump`; encapsulation shown layer by layer in Wireshark; a layer table with an attack and defence for each; frames and MAC addresses on `net-1`; the MAC table and ARP cache; ARP spoofing from Kali between `net-1` and `net-gw`, seen in a capture, then stopped with static ARP entries and explained against switch features; addresses and masks with `ipcalc`, subnetting `10.66.0.0/24` into four; special ranges; IPv6 link-local and global addresses, neighbour discovery in a capture, and a firewall that forgot IPv6.

### Lesson 2 — Transport, DNS, HTTP, Routing, and Services (chapters 6, 7, 8, 9, 10)

Book sections: 1 Ports and sockets; 2 The TCP header; 3 The three-way handshake and teardown; 4 Connection states with ss; 5 Retransmission and flow control in short; 6 UDP and when it is used; 7 Port scans as seen on the wire; 8 Names, zones, and the hierarchy; 9 Record types: A, AAAA, CNAME, MX, TXT, NS, PTR; 10 Recursive and authoritative servers; 11 Resolution step by step with dig +trace; 12 Caching and TTLs; 13 DNS over TLS and HTTPS; 14 DNS spoofing and cache poisoning; 15 DNS tunnelling; 16 Dangling records and subdomain takeover; 17 Requests and responses; 18 Methods and status codes; 19 Headers and cookies; 20 TLS: what it protects; 21 Certificates and chains in short; 22 HTTP/2 and HTTP/3; 23 Proxies and what they see; 24 Routers and routing tables; 25 Default gateways; 26 Static and dynamic routing in short; 27 NAT and port forwarding; 28 Traceroute and path problems; 29 DHCP leases step by step; 30 Rogue DHCP servers and DHCP snooping; 31 SSH: keys, fingerprints, and trust on first use; 32 SMTP and how email travels; 33 SPF, DKIM, and DMARC; 34 FTP, Telnet, and other plain-text protocols; 35 SMB and file sharing in short; 36 NTP and why time matters.

Steps: `ss -tan` and ports; the handshake, `RST`, and `TIME_WAIT` captured; a UDP DNS query; a SYN scan from Kali seen on the wire; CoreDNS serving `acme.example` records, `dig +trace`, DNS over HTTPS with `curl`, a DNS tunnel's long queries spotted in a capture, and a dangling CNAME explained; HTTP with `curl -v`, cookies and headers, a TLS handshake and certificate chain with `openssl s_client`, HTTP/2 and HTTP/3; routes on `net-gw`, a missing default gateway, NAT with nftables and a port forward, `traceroute`; DHCP leases and a rogue server explained; SSH keys and fingerprints; SPF, DKIM, and DMARC records checked against Mailpit; an FTP login in plain text.

### Lesson 3 — Capture, Firewalls, Tunnels, Wi-Fi, and a Project (chapters 11, 12, 13, 14, 15)

Book sections: 1 Where you can capture; 2 tcpdump basics; 3 Wireshark's interface; 4 Capture filters; 5 Display filters; 6 Following streams; 7 Finding passwords in plain-text traffic; 8 Saving and sharing captures safely; 9 What a firewall decides; 10 Stateless and stateful filtering; 11 nftables on Linux; 12 ufw as a front end; 13 Network firewalls and zones; 14 Testing firewall rules; 15 Why tunnel; 16 Site-to-site and remote-access VPNs; 17 WireGuard step by step; 18 IPsec in short; 19 SSH local, remote, and dynamic tunnels; 20 Pivoting and how defenders spot it; 21 Radio, channels, and bands; 22 Access points, SSIDs, and frames; 23 WPA2 and the four-way handshake; 24 WPA3 and SAE; 25 Enterprise Wi-Fi and 802.1X; 26 Wi-Fi threats in short; 27 Writing the scope; 28 Discovering hosts; 29 Identifying services; 30 Capturing and analysing traffic; 31 Writing the report.

Steps: capture on Kali with `tcpdump -w` and open it in Wireshark; capture and display filters; follow a TCP stream; find the FTP password in the capture and fix it with SFTP; stateless against stateful rules; nftables rules on `net-1` and the same with ufw; zones on `net-gw`; testing rules with `nc` and `nmap`; a WireGuard tunnel from the Mac to `net-2`; IPsec named; an SSH local and dynamic tunnel from Kali through `net-1` to `net-2`, and how defenders spot pivoting; Wi-Fi frames, the WPA2 four-way handshake, and WPA3's SAE in a saved capture; the project: scope written, hosts and services found, traffic analysed, and a short report with findings and fixes.

## Promises Between Lessons

| Made in | Promise                      | Kept in                                        |
| ------- | ---------------------------- | ---------------------------------------------- |
| 03      | Networking commands in short | 1–3                                            |
| 2       | Port scans seen on the wire  | Network Penetration Testing (13)               |
| 3       | Wi-Fi in short               | Wireless and Radio Security (15)               |
| 3       | Firewalls on hosts           | Network Defense and Security Architecture (22) |
