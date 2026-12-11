# Section 1: The Internet, Layers, and Ethernet

> Covers chapters 1 (How the Internet Works), 2 (The OSI and TCP/IP Models), and 3 (Ethernet, MAC, and ARP) in the [outline](../../../planning/outline.md).

## What You Will Learn

- What a network is, why the internet is a network of networks, and who runs it.
- How data is split into packets, and the journey one web request takes off the LAN.
- Why networking is built in layers, the OSI and TCP/IP models, and how encapsulation wraps a request.
- Where an attacker can sit on the path, and which attack and defence belong to each layer.
- How Ethernet frames, MAC addresses, switches, and broadcast domains work on the local network.
- How ARP maps an IP to a MAC, how ARP spoofing turns an attacker into a man in the middle, and how to stop it.

## Before You Start

You need Linux for Security (course 03), especially the networking-commands lesson where you first used `ip`, `ping`, and `dig`. This course explains what was happening underneath, layer by layer.

**The lab.** The commands in this course run on a small lab of containers on your Mac, on the network `10.66.0.0/24`: three Ubuntu machines (`net-1` at `10.66.0.21`, `net-2` behind the gateway, and `net-gw` the router), an attacker machine (`kali` at `10.66.0.10`), a DNS server, and a mail server. Each command's prompt names the machine it runs on, such as `dara@net-1:~$`. Building this lab is the subject of Building a Home Lab (course 08); here you only need to know that every machine is one you own.

**Ethics.** Everything in this course is done **only on machines and networks you own, or have written permission to test** — here, your own lab. Capturing traffic, scanning, and ARP spoofing on a network you do not own is illegal in most countries. Every address, name, and password in this book is made up.

---

## 1. What a Network Is

A **network** is two or more devices connected so they can exchange data. Your phone and laptop on home Wi-Fi are a small network; an office with a hundred computers is a bigger one. Each device has an **address** so others can reach it. In the lab, the machine `net-1` shows its address like this:

```console
dara@net-1:~$ ip -brief address show eth0
eth0@if94        UP             10.66.0.21/24 fd66::21/64 fe80::66:ff:fe00:21/64
```

The line says `net-1` has the IPv4 address `10.66.0.21` on the network `10.66.0.0/24` (the `/24`, explained in lesson 2, means the first 24 bits are the network). It also has IPv6 addresses, which lesson 2 covers. Every machine on the same `10.66.0.0/24` can reach every other directly.

The **internet** is not one giant network. It is a **network of networks**: millions of separate networks — homes, companies, universities, phone carriers, cloud providers — each owned by someone different, all agreeing to pass data to one another using the same rules, called **protocols**. Because everyone follows the same protocols, a phone in Phnom Penh can load a page from a server in another country through networks owned by a dozen companies.

This matters for security from the start: your data does not travel through one place you control. It crosses networks owned by strangers, which is why encryption (lesson 3) and knowing who you are talking to matter so much.

## 2. From Home Network to the Internet: ISPs, Exchanges, and Backbones

Your home or office network reaches the rest of the internet through a chain of larger networks:

- **Internet Service Providers (ISPs)** connect homes and businesses — the companies that sell home fibre and mobile data.
- **The backbone**: very large, fast links between cities and countries, including undersea cables, owned by big carriers.
- **Internet exchanges (IXPs)**: meeting points where networks connect directly and hand each other traffic.

No single organisation runs the internet; these independent parties cooperate. To leave its own network, a machine sends traffic to its **gateway** (the router out), then that router forwards it on. In the lab, `net-2` sits on a different network behind the gateway `net-gw`. The tool **`traceroute`** lists each **hop** (each router) on the way to a destination:

![The journey of one web request: the browser asks for a page; the home router is the first hop out; the ISP carries it; the backbone links ISPs; the server's network receives it; the server replies.](../../../../assets/diagrams/04-networking/journey.svg)

```console
dara@net-2:~$ traceroute -n -q 1 10.66.0.21
traceroute to 10.66.0.21 (10.66.0.21), 30 hops max, 60 byte packets
 1  10.66.1.20  0.048 ms
 2  10.66.0.21  0.028 ms
```

Hop 1 is the gateway `net-gw` (`10.66.1.20`, its address on `net-2`'s network); hop 2 is the destination `net-1`. On the real internet the same command shows eight or more hops across several companies, and a web request crosses them in about a tenth of a second. Every hop is a place where traffic is passed along — and, in principle, where it could be watched.

## 3. Packets, and Why Data Is Split

Data does not travel as one big block. It is cut into small pieces called **packets**, each up to about 1,500 bytes on Ethernet. That limit is the **MTU** (maximum transmission unit). Each packet carries a **header** with addresses, like an addressed envelope. You can see the limit by asking the system to send one oversized packet without splitting it:

```console
dara@net-1:~$ ping -c 1 -M do -s 2000 10.66.0.10
PING 10.66.0.10 (10.66.0.10) 2000(2028) bytes of data.

--- 10.66.0.10 ping statistics ---
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms

ping: sendmsg: Message too long
```

The `-M do` flag forbids splitting and `-s 2000` asks for 2,000 bytes of data; because that is larger than the 1,500-byte MTU, the system refuses with `Message too long`. Normally the system simply splits large data into MTU-sized packets instead.

Packets have useful properties: many conversations **share** the same wires, their packets interleaved; if one path breaks, packets **reroute**; and if one packet is lost, only that piece is resent (TCP, lesson 2). For security, because every packet carries addresses in its header, a defender can **filter** traffic by header (firewalls, lesson 5) and **capture** packets to study them (lesson 4) — and because headers can be forged, an attacker can **spoof** a packet's source address.

## 4. Clients, Servers, and Peers

Most conversations have two roles. A **client** asks for something — a web browser, a phone app. A **server** answers — a web server sending a page, a DNS server answering "where is this name?". "Server" is a *role*, not a special machine: it is a program that waits for requests on a port (course 03). The same computer can be a client in one conversation and a server in another. In **peer-to-peer** systems (such as BitTorrent or some messaging apps), every machine is both at once.

For security, the roles face different risks. **Servers** are exposed: they wait for connections from anyone, so they are what attackers scan and attack. **Clients** are attacked by being lured to bad servers: a phishing site, a malicious download, a fake Wi-Fi network.

## 5. Protocols and Standards Bodies

A **protocol** is an agreed set of rules for a conversation: what messages mean, in what order, in what format. IP, TCP, DNS, and HTTP are all protocols. They work across machines from different makers because the rules are written down in public standards.

Most internet protocols are standardised by the **IETF** (Internet Engineering Task Force), which publishes them as numbered documents called **RFCs** (Requests for Comments): HTTP/1.1 is RFC 9110, IP is RFC 791. Other bodies own other layers — the **IEEE** defines Ethernet and Wi-Fi (the 802 family), and **ICANN** coordinates domain names and address blocks. For a security person the RFC is the ground truth: when a tool and a server disagree, the RFC says which is right, and many vulnerabilities come from software that does not follow one exactly.

## 6. Where an Attacker Can Sit on the Path

Because a request crosses many networks, there are many places an attacker could be:

- **On your local network** (the same Wi-Fi or switch): the closest position, and the subject of topics 16–18. From here an attacker can try ARP spoofing and capture unencrypted traffic.
- **On the path between networks** (a compromised router, or a hijacked route): can watch or redirect traffic that passes through.
- **At the server end**: can attack the service directly, the subject of Web Application Security (course 11).
- **Pretending to be the server**: a fake site or fake Wi-Fi that lures the client (lesson 3, and Social Engineering, course 16).

The lesson is that **no part of the path is automatically trustworthy**. This is why traffic is encrypted end to end (HTTPS, lesson 3) rather than trusting every hop, and why defenders watch their own networks for an attacker who has moved in close.

## 7. Why Layers Exist

Sending a web page across the world involves many separate problems: turning bits into signals, moving data across one local link, finding a path across many networks, recovering lost pieces, and understanding what the data *means*. No single piece of software solves all of these.

So networking splits the work into **layers**. Each layer solves one problem and relies on the layer below without caring how it works. Wi-Fi does not care whether you are loading a page or sending email; HTTP does not care whether the packets travel over Wi-Fi or fibre. That separation lets each layer change independently and lets thousands of companies build parts that fit together.

For a security person, layers are a thinking tool. When something is attacked or defended, the first useful question is: _at which layer?_ An attack on Wi-Fi is fought at a different layer, with different tools, from an attack on a web login.

## 8. The Seven OSI Layers

The **OSI model** (Open Systems Interconnection) describes networking as seven layers, numbered from the bottom:

|   # | Layer        | Job                                          | Examples                  |
| --: | ------------ | -------------------------------------------- | ------------------------- |
|   7 | Application  | What the user's program says                 | HTTP, DNS, SSH, email     |
|   6 | Presentation | How data is represented (format, encryption) | Character encoding, TLS\* |
|   5 | Session      | Keeping a conversation going                 | Sessions, reconnects      |
|   4 | Transport    | End-to-end delivery between programs (ports) | TCP, UDP                  |
|   3 | Network      | Addresses and routing across networks        | IP                        |
|   2 | Data Link    | Delivery on one local link (MAC addresses)   | Ethernet, Wi-Fi           |
|   1 | Physical     | Bits as signals                              | Cables, radio, fibre      |

(\*TLS does not fit neatly into one layer; it is often placed between 4 and 7.)

The OSI model is mostly a **teaching and talking tool** — real networks do not run seven separate programs — but its numbers are used everywhere. A "layer 7 attack" is on the application (a web login); a "layer 3 firewall" filters by IP address; a "layer 2 attack" is on the local network (ARP spoofing, topic 17). Learn the numbers of layers 2, 3, 4, and 7 especially.

## 9. The Four TCP/IP Layers

The **TCP/IP model** describes how the internet actually works, in four layers, and is what real software follows:

![The OSI model's seven layers beside the TCP/IP model's four: Application covers OSI 7–5 (HTTP, DNS, SSH); Transport matches OSI 4 (TCP, UDP); Internet matches OSI 3 (IP); Link covers OSI 2–1 (Ethernet, Wi-Fi).](../../../../assets/diagrams/04-networking/layers.svg)

- **Application**: the protocols programs speak (HTTP, DNS, SSH). Lesson 3.
- **Transport**: data between two programs, using ports (TCP, UDP). Lesson 2.
- **Internet**: addressing and routing across networks (IP). Lesson 2.
- **Link**: data across one local network (Ethernet, Wi-Fi, MAC addresses). This lesson.

In practice people use TCP/IP for how it *works* and OSI *numbers* for how they *talk*. This course is organised along these four layers, from the link layer up.

## 10. Encapsulation and Headers

The layers work together on one piece of data through **encapsulation**. Going down from the top, each layer wraps the data from the layer above inside its own header, like putting a letter in an envelope, then that envelope in a bigger one:

![Encapsulation: the HTTP data (layer 7) sits inside a TCP segment with ports (layer 4), inside an IP packet with IP addresses (layer 3), inside an Ethernet frame with MAC addresses (layer 2).](../../../../assets/diagrams/04-networking/encapsulation.svg)

You can see all four layers in one captured request. On `net-1`, a packet capture of a web request from `kali` shows the nested headers (packet capture is lesson 4; here just read the result):

```console
dara@net-1:~$ tshark -r /tmp/http.pcap -Y http.request -V 2>/dev/null | grep -E "Ethernet II, Src|Internet Protocol Version 4, Src|Transmission Control Protocol, Src|Hypertext Transfer Protocol"
Ethernet II, Src: 02:66:00:00:00:10 (02:66:00:00:00:10), Dst: 02:66:00:00:00:21 (02:66:00:00:00:21)
Internet Protocol Version 4, Src: 10.66.0.10, Dst: 10.66.0.21
Transmission Control Protocol, Src Port: 33962, Dst Port: 8080, Seq: 1, Ack: 1, Len: 79
Hypertext Transfer Protocol
```

Read it from the bottom up: the **Ethernet** frame carries MAC addresses (`02:66:...:10` to `02:66:...:21`); inside it the **IP** packet carries IP addresses (`10.66.0.10` to `10.66.0.21`); inside that the **TCP** segment carries ports (a high source port to port `8080`); and inside that is the **HTTP** request itself. Each router on a path opens only the outer envelopes it needs, reads the address, and passes the packet on. Once you know encapsulation, a packet capture reads like a set of labelled envelopes.

## 11. Attacks and Defences Mapped to Layers

The real payoff of the models is that they organise security. Each layer has its own typical attacks and defences:

| Layer         | Example attacks                            | Example defences                            |
| ------------- | ------------------------------------------ | ------------------------------------------- |
| 7 Application | Phishing, SQL injection, stolen logins     | Secure code, MFA, web application firewalls |
| 4 Transport   | Port scans, SYN floods                     | Firewalls on ports, rate limiting           |
| 3 Network     | IP spoofing, route hijacking               | IP filtering, routing security              |
| 2 Data Link   | ARP spoofing, MAC flooding                 | Switch security, network segmentation       |
| 1 Physical    | Cutting cables, a free port, radio jamming | Locked rooms, disabled unused ports         |

Two lessons follow. First, **a defence at one layer does not protect the others**: HTTPS (application) does not stop a cut cable (physical), and a firewall blocking ports (transport) does not stop a phishing page on an allowed port (application). Second, **defence in depth** maps naturally onto layers: good network security puts protections at several layers at once. Whenever you meet a new attack, ask "which layer?" — the answer tells you which tools can see it and which defences can stop it.

## 12. Ethernet Frames

The rest of this lesson is the bottom layer: the **local network (LAN)**, a group of devices connected directly in one place, through a **switch** (cables) or a **Wi-Fi access point** (radio). Inside a LAN, devices talk directly at layer 2, without a router; traffic only reaches a router when it needs to leave.

**Ethernet** is the standard for wired LANs, and Wi-Fi uses a very similar idea. At layer 2, data travels in **frames**. A frame wraps the IP packet with a header:

| Part of a frame | What it holds                               |
| --------------- | ------------------------------------------- |
| Destination MAC | Which card on the LAN should take the frame |
| Source MAC      | Which card sent it                          |
| Type            | What is inside (IPv4, IPv6, or ARP)         |
| Payload         | The IP packet (up to the MTU, ~1,500 bytes) |
| Check value     | A checksum to detect damage                 |

The key point: a frame is addressed with **MAC addresses**, not IP addresses. IP addresses carry a packet across the internet; MAC addresses carry a frame across one local link. Every time a packet crosses a router, it is put in a **new frame** with new MAC addresses for the next link, while the IP addresses inside stay the same.

## 13. MAC Addresses and Vendors

A **MAC address** (Media Access Control) identifies a network card. It is 48 bits, written as six pairs of hexadecimal digits. On `net-1`:

```console
dara@net-1:~$ ip link show eth0
11: eth0@if108: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default
    link/ether 02:66:00:00:00:21 brd ff:ff:ff:ff:ff:ff link-netnsid 0
```

- `link/ether 02:66:00:00:00:21` is this card's MAC address.
- `brd ff:ff:ff:ff:ff:ff` is the **broadcast** address: a frame sent to it reaches *every* device on the LAN.
- `mtu 1500` is the frame payload limit from topic 3.

The first half of a real MAC (the **OUI**, Organisationally Unique Identifier) identifies the **manufacturer**. Tools carry a lookup table, so a captured MAC reveals the vendor:

```console
dara@net-1:~$ tshark -G manuf 2>/dev/null | grep -iE "^(08:00:27|3C:22:FB|00:1C:42)"
00:1C:42         	Parallels   	Parallels, Inc.
08:00:27         	PCSSystemtec	PCS Systemtechnik GmbH
3C:22:FB         	Apple       	Apple, Inc.
```

So `08:00:27` is a VirtualBox machine, `3C:22:FB` an Apple device, `00:1C:42` a Parallels VM — useful to a defender listing what is on a network. (The lab's own `02:66:...` addresses are **locally administered** — chosen by hand, not bought — so they map to no vendor.) Two security facts: **MACs are easy to change** in software, so "allow only these MACs" (MAC filtering) on Wi-Fi is weak; and a fixed MAC can **track** you, which is why phones now use a random MAC per Wi-Fi network. MAC addresses never leave the LAN — a website sees your public IP, not your MAC.

## 14. Hubs, Switches, and the MAC Table

An old **hub** copied every frame to every port, so every device saw everyone's traffic. A **switch** is smarter: it learns which MAC is on which port by watching the **source** MAC of every frame, and keeps a **MAC address table**. After each machine in the lab has sent some traffic, the switch has learned them all — its **MAC address table** ties each machine's MAC to the port it was seen on:

```console
port 1  02:66:00:00:00:10
port 2  02:66:00:00:00:20
port 3  02:66:00:00:00:21
port 4  02:66:00:00:00:25
port 5  02:66:00:00:00:53
```

Each entry ties a MAC to the port where it was seen (the lab's switch learned `kali`, the gateway, `net-1`, the mail server, and the DNS server). When a frame arrives for a known MAC, the switch sends it **only out of that one port**, so devices do not normally see each other's traffic — a small privacy gain.

Attackers try to break this. In **MAC flooding**, an attacker sends thousands of frames with fake source MACs until the table is full; some switches then fall back to behaving like a hub, flooding every port, so the attacker captures everyone's traffic. Business switches defend with **port security** (a limit on MACs per port) and with **VLANs**, which split one physical switch into several separate LANs (office, guest, cameras) so a problem on one does not reach the others.

## 15. Broadcast Domains

A **broadcast** frame (destination `ff:ff:ff:ff:ff:ff`) is delivered to every device on the LAN. The set of devices a broadcast reaches is one **broadcast domain**. A switch forwards broadcasts everywhere; a **router does not**, so each LAN is its own broadcast domain. The IPv4 broadcast address of `10.66.0.0/24` is `10.66.0.255`:

```console
dara@net-1:~$ ping -b -c 2 10.66.0.255
PING 10.66.0.255 (10.66.0.255) 56(84) bytes of data.

--- 10.66.0.255 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1036ms

WARNING: pinging broadcast address
```

The warning confirms `.255` is the broadcast address for the whole `/24`; the machines here are set not to answer a broadcast ping, but the frame still reaches every device on `net-1`'s LAN, and not `net-2` behind the gateway. Broadcasts matter for security because the protocols that rely on them — ARP (next) and DHCP (lesson 4) — trust whatever answers, and because a large broadcast domain gives an attacker more neighbours to reach. Splitting a network into smaller broadcast domains with VLANs limits that reach.

## 16. How ARP Works

Here is a gap. `net-1` wants to send a packet to the gateway at `10.66.0.20`. To build the frame, it needs the gateway's **MAC** address. How does it find it? With **ARP** (Address Resolution Protocol):

![ARP: the laptop broadcasts "Who has 10.0.0.1?" to everyone; the owner replies with its MAC; an attacker on the same LAN can send a fake reply claiming the IP is at the attacker's MAC.](../../../../assets/diagrams/04-networking/arp.svg)

Captured on `net-1` while it first reaches the gateway, the exchange is a broadcast question and one answer:

```console
dara@net-1:~$ tcpdump -n -r /tmp/arp.pcap 2>/dev/null | awk '/who-has 10.66.0.20 tell 10.66.0.21/&&!a++; /Reply 10.66.0.20 is-at/&&!b++'
13:03:29.043648 ARP, Request who-has 10.66.0.20 tell 10.66.0.21, length 28
13:03:29.043672 ARP, Reply 10.66.0.20 is-at 02:66:00:00:00:20, length 28
```

`net-1` broadcasts `Request who-has 10.66.0.20 tell 10.66.0.21` to the whole LAN, and only the gateway answers `Reply 10.66.0.20 is-at 02:66:00:00:00:20`. The answer is saved in the **ARP cache** so it need not be asked every time:

```console
dara@net-1:~$ ip neigh show 10.66.0.20
10.66.0.20 dev eth0 lladdr 02:66:00:00:00:20 REACHABLE
```

`REACHABLE` means the mapping was confirmed recently. ARP is how every LAN turns an IP into the MAC a frame needs.

## 17. ARP Spoofing in the Lab

ARP has a serious weakness: **it has no authentication.** Any device can send an ARP reply, even one nobody asked for, and most machines simply believe it and update their cache. In **ARP spoofing** (or ARP poisoning), an attacker on the LAN keeps sending fake replies so that a victim's traffic comes to the attacker instead.

On `kali`, the attacker runs one command to tell `net-1` that the gateway's IP is at the attacker's MAC:

```bash
sudo arpspoof -i eth0 -t 10.66.0.21 10.66.0.20
```

Captured on `net-1`, the forged reply arrives — the gateway's IP `10.66.0.20` claimed to be at `kali`'s MAC `02:66:00:00:00:10`:

```console
dara@net-1:~$ tcpdump -n -r /tmp/spoof.pcap 2>/dev/null
13:03:31.356233 ARP, Reply 10.66.0.20 is-at 02:66:00:00:00:10, length 28
```

`net-1`'s cache now points the gateway's IP at the attacker:

```console
dara@net-1:~$ ip neigh show 10.66.0.20
10.66.0.20 dev eth0 lladdr 02:66:00:00:00:10 REACHABLE
```

The entry for `10.66.0.20` has flipped from the gateway's real MAC (`...:20`) to `kali`'s (`...:10`). Now `net-1`'s traffic for anything off the LAN goes to `kali` first. When `net-1` tries to reach `net-2` (behind the gateway), the attacker is in the path:

```console
dara@net-1:~$ ping -c 1 -W 1 10.66.1.22
PING 10.66.1.22 (10.66.1.22) 56(84) bytes of data.
From 10.66.0.10 icmp_seq=1 Destination Net Unreachable

--- 10.66.1.22 ping statistics ---
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
```

The single reply `From 10.66.0.10 ... Destination Net Unreachable` is the proof: `kali` (`10.66.0.10`) now receives `net-1`'s traffic instead of the gateway. A real attacker would forward it on and read or change it in the middle — a **man in the middle (MitM)**. This attack is studied hands-on in Network Penetration Testing (course 13).

## 18. Defences: Static Entries, Dynamic ARP Inspection, Port Security

Because ARP trusts any reply, the defences either pin the correct answer, check replies at the switch, or make the stolen traffic useless. A **static ARP entry** pins the gateway's real MAC so a forged reply is ignored:

```console
dara@net-1:~$ sudo ip neigh replace 10.66.0.20 lladdr 02:66:00:00:00:20 nud permanent dev eth0
dara@net-1:~$ ip neigh show 10.66.0.20
10.66.0.20 dev eth0 lladdr 02:66:00:00:00:20 PERMANENT
```

The entry is now `PERMANENT`, not learned from ARP, so the spoofing no longer changes it and traffic flows again:

```console
dara@net-1:~$ ping -c 1 -W 1 10.66.1.22
PING 10.66.1.22 (10.66.1.22) 56(84) bytes of data.
64 bytes from 10.66.1.22: icmp_seq=1 ttl=63 time=0.057 ms

--- 10.66.1.22 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.057/0.057/0.057/0.000 ms
```

Static entries are practical only for a few fixed machines. The other defences:

| Defence                            | How it helps                                                                       |
| ---------------------------------- | ---------------------------------------------------------------------------------- |
| **Encryption (HTTPS, SSH, a VPN)** | The attacker can redirect traffic but cannot read or silently change it            |
| **Dynamic ARP Inspection (DAI)**   | A business switch checks each ARP reply against known IP–MAC pairs and drops fakes |
| **Port security / sticky MACs**    | The switch limits which MAC may appear on a port                                   |
| **Network separation (VLANs)**     | Fewer devices share a LAN, so fewer possible attackers                             |
| **Monitoring**                     | Tools alert when an IP's MAC suddenly changes                                      |

Note the first row: **encryption at a higher layer protects you even when layer 2 is attacked**. This is why "always use HTTPS, even on your own network" is good advice — the exact point topic 11 made about defence in depth.

---

## Common Mistakes

**1. Mixing up MAC and IP addresses.** A MAC addresses one local link (layer 2) and is set by the card; an IP addresses across networks (layer 3). A frame uses MACs; the packet inside uses IPs.

**2. Thinking the internet is one network someone controls.** It is independent networks that agree on protocols — no single owner, no single point of trust.

**3. Trusting MAC filtering.** MACs are changed in software, so an attacker can copy an allowed one.

**4. Believing a switch makes traffic private.** It usually sends frames only to the right port, but MAC flooding and ARP spoofing defeat that. Encrypt anyway.

**5. Thinking ARP replies are checked.** By default they are not — that is the whole weakness behind ARP spoofing.

**6. Reading `*` or a dropped broadcast reply as a broken network.** Many machines are simply set not to answer traceroute or broadcast pings.

## Summary

| Idea             | Remember                                                                                        |
| ---------------- | ----------------------------------------------------------------------------------------------- |
| Internet         | A network of networks that share protocols; no single owner                                     |
| Packet / MTU     | Data split into ~1,500-byte pieces with headers; filtered, captured, or spoofed                 |
| Layers           | OSI (7, for talking) and TCP/IP (4, how it works); ask "which layer?"                           |
| Encapsulation    | Frame → IP packet → TCP segment → data, envelopes inside envelopes                              |
| Frame / MAC      | Layer-2 unit addressed by 48-bit MACs; OUI = vendor; changeable                                 |
| Switch           | Learns MAC → port; sends frames only where needed; attacked by MAC flooding                     |
| Broadcast domain | What `ff:ff:ff:ff:ff:ff` reaches; a router ends it; VLANs shrink it                             |
| ARP              | "Who has this IP?" → reply with MAC → cached; no authentication                                 |
| ARP spoofing     | Fake replies make the attacker a man in the middle; defend with static entries, DAI, encryption |

## Check Your Understanding

1. Why is the internet called a "network of networks", and what makes the parts work together?
2. What is the MTU, and what happens when data is larger than it?
3. Which addresses does an Ethernet frame use, and which does the IP packet inside it use?
4. What does a switch learn, and how does that differ from an old hub?
5. What problem does ARP solve, and why does ARP spoofing work?
6. Name two defences against ARP spoofing, and say which one also protects you if a lower layer is attacked.

**Answers**

1. It is millions of separately owned networks that agree to pass data to each other using the same protocols; the shared protocols (IP, TCP, HTTP) make the parts interoperate.
2. The MTU is the largest payload one frame carries (~1,500 bytes on Ethernet). Larger data is split into MTU-sized packets; if splitting is forbidden, the send fails with "Message too long".
3. The frame uses MAC addresses (for one local link); the IP packet inside uses IP addresses (across networks).
4. A switch learns which MAC is on which port and sends each frame only to the right port; a hub copied every frame to every port.
5. ARP finds the MAC that belongs to an IP on the local network. Spoofing works because ARP has no authentication, so machines accept any reply, even an unrequested one.
6. Any two of: a static ARP entry, Dynamic ARP Inspection, port security, VLANs, monitoring, and encryption. Encryption (HTTPS, SSH, VPN) still protects the content even when layer 2 is attacked.

## Practice

In your lab (or on a network you own):

1. On one machine, run `ip -brief address` and `ip neigh`. Which entry is the gateway? Which addresses are on your own LAN?
2. Reach a machine on another network and run `traceroute` to it. How many hops, and which is the gateway?
3. Explain in two sentences why HTTPS still protects you if someone on the same LAN is ARP spoofing.

### A Worked Example

1. `ip -brief address` prints each interface with its IP; `ip neigh` lists learned IP–MAC pairs. The gateway is the entry for the address your default route points to (here `10.66.0.20`); addresses on your `/24` (here `10.66.0.x`) are on your LAN.
2. `traceroute` to a machine behind the gateway shows two hops: hop 1 is the gateway, hop 2 is the destination. On the internet the same command shows many more hops across several networks.
3. "ARP spoofing only redirects my traffic through the attacker's machine. With HTTPS the traffic is encrypted and the site's identity is checked, so the attacker can see that I am talking to a site but cannot read or change what we say."
