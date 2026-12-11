# Networking for Security — Lesson Plan

How the 15 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 15 chapters with 97 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Linux for Security (03). The learner leaves able to explain how a packet crosses a network layer by layer; plan subnets in IPv4 and IPv6; read TCP, UDP, DNS, HTTP, and TLS on the wire; capture and filter traffic with tcpdump and Wireshark; write and test firewall rules; build a WireGuard tunnel and explain pivoting; describe Wi-Fi security; and map and report on a small network they own, naming the attack each layer allows and its defence.

**Decisions (2026-12-10):**

- **A real network on the laptop:** one Docker Compose project `cs-net` — containers `cs-net-1`, `cs-net-2`, `cs-net-gw` (routing and NAT), `cs-net-kali` (captures), `cs-net-dns`, `cs-net-mail` — on a LAN (`10.66.0.0/24`) and a DMZ (`10.66.1.0/24`). (Replaces the plan's original Multipass VMs.)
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
| Network design, IDS, segmentation        | Network Defense and Security Architecture (23) |
| TLS and cryptography in depth            | Applied Cryptography (09)                      |
| Web application attacks                  | Web Application Security (11)                  |

## Lessons

| #   | Lesson                                   | Outline chapters | Topics |
| --- | ---------------------------------------- | ---------------- | ------ |
| 1   | The Internet, Layers, and Ethernet       | 1, 2, 3          | 18     |
| 2   | IPv4, IPv6, and Transport                | 4, 5, 6          | 19     |
| 3   | DNS and HTTP                             | 7, 8             | 16     |
| 4   | Routing, Services, and Capture           | 9, 10, 11        | 21     |
| 5   | Firewalls, Tunnels, Wi-Fi, and a Project | 12, 13, 14, 15   | 23     |

### Lesson 1 — The Internet, Layers, and Ethernet (chapters 1, 2, 3)

Book sections: 1 What a network is; 2 From home network to the internet: ISPs, exchanges, and backbones; 3 Packets and why data is split; 4 Clients, servers, and peers; 5 Protocols and standards bodies (IETF, RFCs); 6 Where an attacker can sit on the path; 7 Why layers exist; 8 The seven OSI layers; 9 The four TCP/IP layers; 10 Encapsulation and headers; 11 Attacks and defences mapped to layers; 12 Ethernet frames; 13 MAC addresses and vendors; 14 Hubs, switches, and the MAC table; 15 Broadcast domains; 16 How ARP works; 17 ARP spoofing in the lab; 18 Defences: static entries, Dynamic ARP Inspection, port security.

Steps (Mac terminal, then the VMs, each step naming its machine): launch `net-1`, `net-2`, `net-gw` and see their addresses; a packet's journey drawn, then seen in `tcpdump`; RFCs and who writes them; the OSI and TCP/IP layers in a table with an attack and defence each; encapsulation in Wireshark; frames and MAC vendors on `net-1`; the MAC table and broadcast domains; ARP requests captured; ARP spoofing from Kali between two lab VMs, seen in a capture, then stopped with static entries and explained against switch features.

### Lesson 2 — IPv4, IPv6, and Transport (chapters 4, 5, 6)

Book sections: 1 IPv4 addresses in binary; 2 Subnet masks and CIDR; 3 Network, broadcast, and host addresses; 4 Splitting a network into subnets; 5 Private, public, and special ranges; 6 ICMP and ping; 7 Why IPv6; 8 Address notation and shortening; 9 Address types: link-local, global, unique local; 10 Neighbour discovery and SLAAC; 11 Dual-stack networks; 12 IPv6 blind spots in firewalls and monitoring; 13 Ports and sockets; 14 The TCP header; 15 The three-way handshake and teardown; 16 Connection states with ss; 17 Retransmission and flow control in short; 18 UDP and when it is used; 19 Port scans as seen on the wire.

Steps: addresses in binary and with `ipcalc`; `10.66.0.0/24` split into four subnets; special ranges and `ping`; IPv6 addresses shortened, link-local and global addresses on `net-1`, neighbour discovery in a capture, and a firewall that forgot IPv6; `ss -tan`, the TCP header, the handshake, `RST`, and `TIME_WAIT` captured; a UDP query; a SYN scan from Kali as it appears on the wire.

### Lesson 3 — DNS and HTTP (chapters 7, 8)

Book sections: 1 Names, zones, and the hierarchy; 2 Record types: A, AAAA, CNAME, MX, TXT, NS, PTR; 3 Recursive and authoritative servers; 4 Resolution step by step with dig +trace; 5 Caching and TTLs; 6 DNS over TLS and HTTPS; 7 DNS spoofing and cache poisoning; 8 DNS tunnelling; 9 Dangling records and subdomain takeover; 10 Requests and responses; 11 Methods and status codes; 12 Headers and cookies; 13 TLS: what it protects; 14 Certificates and chains in short; 15 HTTP/2 and HTTP/3; 16 Proxies and what they see.

Steps: CoreDNS in `cs-net-dns` serving `acme.example`; each record type queried with `dig`; recursive against authoritative; `dig +trace`; TTLs and caching; DNS over HTTPS with `curl`; spoofing and cache poisoning explained; a DNS tunnel's long queries spotted in a capture; a dangling CNAME explained; HTTP with `curl -v`, methods, status codes, headers, and cookies; a TLS handshake and certificate chain with `openssl s_client`; HTTP/2 and HTTP/3; what a proxy sees.

### Lesson 4 — Routing, Services, and Capture (chapters 9, 10, 11)

Book sections: 1 Routers and routing tables; 2 Default gateways; 3 Static and dynamic routing in short; 4 NAT and port forwarding; 5 Traceroute and path problems; 6 DHCP leases step by step; 7 Rogue DHCP servers and DHCP snooping; 8 SSH: keys, fingerprints, and trust on first use; 9 SMTP and how email travels; 10 SPF, DKIM, and DMARC; 11 FTP, Telnet, and other plain-text protocols; 12 SMB and file sharing in short; 13 NTP and why time matters; 14 Where you can capture; 15 tcpdump basics; 16 Wireshark's interface; 17 Capture filters; 18 Display filters; 19 Following streams; 20 Finding passwords in plain-text traffic; 21 Saving and sharing captures safely.

Steps: routes on `net-gw` and a missing default gateway; NAT with nftables and a port forward; `traceroute`; DHCP leases captured and a rogue server explained with DHCP snooping; SSH keys and fingerprints; SMTP to Mailpit, then SPF, DKIM, and DMARC records; an FTP login in plain text; SMB and NTP in short; capturing with `tcpdump -w` on Kali and opening it in Wireshark; capture and display filters; following a stream; the FTP password found and fixed with SFTP; saving captures safely.

### Lesson 5 — Firewalls, Tunnels, Wi-Fi, and a Project (chapters 12, 13, 14, 15)

Book sections: 1 What a firewall decides; 2 Stateless and stateful filtering; 3 nftables on Linux; 4 ufw as a front end; 5 Network firewalls and zones; 6 Testing firewall rules; 7 Why tunnel; 8 Site-to-site and remote-access VPNs; 9 WireGuard step by step; 10 IPsec in short; 11 SSH local, remote, and dynamic tunnels; 12 Pivoting and how defenders spot it; 13 Radio, channels, and bands; 14 Access points, SSIDs, and frames; 15 WPA2 and the four-way handshake; 16 WPA3 and SAE; 17 Enterprise Wi-Fi and 802.1X; 18 Wi-Fi threats in short; 19 Writing the scope; 20 Discovering hosts; 21 Identifying services; 22 Capturing and analysing traffic; 23 Writing the report.

Steps: stateless against stateful rules; nftables rules on `net-1` and the same with ufw; zones on `net-gw`; rules tested with `nc` and `nmap`; site-to-site and remote-access VPNs; a WireGuard tunnel from the Mac to `net-2`; IPsec named; SSH local, remote, and dynamic tunnels from Kali through `net-1`, and how defenders spot pivoting; Wi-Fi bands, frames, the WPA2 handshake, WPA3 SAE, and 802.1X from a saved capture; the project: scope, hosts, services, traffic analysed, and a short report.

## Promises Between Lessons

| Made in | Promise                      | Kept in                                        |
| ------- | ---------------------------- | ---------------------------------------------- |
| 03      | Networking commands in short | 1–4                                            |
| 2       | Port scans seen on the wire  | Network Penetration Testing (13)               |
| 5       | Wi-Fi in short               | Wireless and Radio Security (15)               |
| 5       | Firewalls on hosts           | Network Defense and Security Architecture (23) |
