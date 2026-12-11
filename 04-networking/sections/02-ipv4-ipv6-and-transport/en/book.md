# Section 2: IPv4, IPv6, and Transport

> Covers chapters 4 (IP Addresses and Subnetting), 5 (IPv6), and 6 (TCP and UDP) in the [outline](../../../planning/outline.md).

## What You Will Learn

- How IPv4 addresses, subnet masks, and CIDR work in binary, and how to split a network into subnets.
- Private, public, and special address ranges, and what ICMP and `ping` do.
- Why IPv6 exists, how to read and shorten its addresses, its address types, and neighbour discovery.
- Why IPv6 is a security blind spot — shown by a firewall that blocks a port on IPv4 but forgets IPv6.
- Ports and sockets, the TCP three-way handshake, connection states, and UDP.
- How a port scan looks from both sides, seen on the wire in the lab.

## Before You Start

This lesson builds on Section 1: addresses, frames, and the idea of layers. It stays at the Internet and Transport layers (OSI 3 and 4). Commands run in the course lab — `net-1` (`10.66.0.21`), `net-2` (behind the gateway), and `kali` (`10.66.0.10`) — described in Section 1.

**Ethics.** Scanning, capturing, and probing are done **only on machines you own or have written permission to test** — here, your own lab. A port scan against a network you do not own is treated as hostile and is illegal in most places. Every address and name here is from the lab.

---

## 1. IPv4 Addresses in Binary

An **IP address** identifies a device's connection to a network so packets can reach it. An **IPv4** address is 32 bits, written as four numbers from 0 to 255 (one byte each) separated by dots. The tool `ipcalc` shows an address in both decimal and binary, and works out the whole network for you:

```console
dara@net-1:~$ ipcalc 10.66.0.21/24
Address:   10.66.0.21           00001010.01000010.00000000. 00010101
Netmask:   255.255.255.0 = 24   11111111.11111111.11111111. 00000000
Wildcard:  0.0.0.255            00000000.00000000.00000000. 11111111
=>
Network:   10.66.0.0/24         00001010.01000010.00000000. 00000000
HostMin:   10.66.0.1            00001010.01000010.00000000. 00000001
HostMax:   10.66.0.254          00001010.01000010.00000000. 11111110
Broadcast: 10.66.0.255          00001010.01000010.00000000. 11111111
Hosts/Net: 254                   Class A, Private Internet
```

The binary columns show why the dotted numbers exist: each is one byte. 32 bits give about 4.3 billion addresses (2³²), which turned out to be too few for the world — the reason for IPv6, later in this lesson. Unlike a MAC address (Section 1), an IP address is **not fixed to the hardware**: the network hands it to a connection, usually automatically (DHCP, Section 4), and it changes when a laptop moves from home to a café. For security this matters — an IP address in a log identifies a *connection at a moment*, not a person or a device forever.

## 2. Subnet Masks and CIDR

How many bits are the network part? Two notations say the same thing, both shown by `ipcalc` above:

- **CIDR notation**: a slash and the number of network bits — `10.66.0.21/24`.
- **Subnet mask**: the same thing as an address, with 1-bits for the network part — `255.255.255.0`.

The `Netmask` line's binary is 24 ones then 8 zeros: the ones mark the **network part**, the zeros the **host part**. The common sizes are worth memorising:

| CIDR  | Mask            |  Addresses | Typical use                          |
| ----- | --------------- | ---------: | ------------------------------------ |
| `/8`  | 255.0.0.0       | 16,777,216 | A huge private range (`10.0.0.0/8`)  |
| `/16` | 255.255.0.0     |     65,536 | A large company or cloud network     |
| `/24` | 255.255.255.0   |        256 | A home or office LAN                 |
| `/32` | 255.255.255.255 |          1 | Exactly one address (firewall rules) |

## 3. Network, Broadcast, and Host Addresses

Every IPv4 network reserves two of its addresses. In the `ipcalc` output for `10.66.0.0/24`:

- `Network: 10.66.0.0` names the network itself (host bits all zero).
- `Broadcast: 10.66.0.255` reaches every device on the LAN (host bits all one) — the broadcast address from Section 1.
- `HostMin … HostMax` (`10.66.0.1` to `10.66.0.254`) are the **254 usable** addresses for devices.

A `/24` has 8 host bits, so 2⁸ = 256 addresses, minus the network and broadcast, leaves 254. This is how a computer decides where to send a packet: if the destination is in **my network**, deliver it on the LAN with ARP (Section 1); if not, send it to the router (Section 4).

## 4. Splitting a Network into Subnets

**Subnetting** means splitting a network into smaller ones by taking more bits for the network part. Each extra network bit halves the size. Splitting `10.66.0.0/24` into `/26` networks gives four of 64 addresses each:

```console
dara@net-1:~$ python3 -c "import ipaddress as i; [print(n) for n in i.ip_network('10.66.0.0/24').subnets(new_prefix=26)]"
10.66.0.0/26
10.66.0.64/26
10.66.0.128/26
10.66.0.192/26
```

`/25` = 128 addresses, `/26` = 64, `/27` = 32. Subnets are a **security tool**, not just tidy addressing: put staff, servers, and guests in different subnets, and a firewall between them controls what can talk to what, so one infected laptop cannot reach everything (Network Defense, course 23). Reading rules depends on it too — "allow SSH from `10.66.0.0/24`" means 254 machines; "from `0.0.0.0/0`" means the whole internet, a classic cloud mistake. And a penetration test is authorised for exact ranges: scanning a `/16` when the permission says a `/24` touches 65,000 addresses you were never allowed to.

## 5. Private, Public, and Special Ranges

Some ranges are reserved for **private** networks (RFC 1918) and are never routed on the public internet: `10.0.0.0/8`, `172.16.0.0/12`, and `192.168.0.0/16`. Python's `ipaddress` module classifies any address:

```console
dara@net-1:~$ python3 -c "import ipaddress as i; [print(f'{a:15} private={i.ip_address(a).is_private}  loopback={i.ip_address(a).is_loopback}  link_local={i.ip_address(a).is_link_local}') for a in ['10.66.0.21','8.8.8.8','127.0.0.1','169.254.5.9']]"
10.66.0.21      private=True  loopback=False  link_local=False
8.8.8.8         private=False  loopback=False  link_local=False
127.0.0.1       private=True  loopback=True  link_local=False
169.254.5.9     private=True  loopback=False  link_local=True
```

The lab's `10.66.0.21` is private; `8.8.8.8` (a public DNS server) is not. Two more you will see often: `127.0.0.1` is **loopback** ("this machine" — a service bound only here cannot be reached from the network), and `169.254.x.x` is **link-local**, which a device gives itself when DHCP failed. Your laptop has a private address; the internet sees your router's **public** address instead (NAT, Section 4). For security, a private address in a log means "inside" traffic and a public one means it crossed the internet — and a database server should normally have only a private address.

## 6. ICMP and ping

**ICMP** (Internet Control Message Protocol) carries control and error messages for IP — "host unreachable", "time exceeded", and the **echo request/reply** that `ping` uses to test reachability. Pinging `net-2`, which sits behind the gateway, and watching the wire:

```console
dara@net-1:~$ ping -c 1 10.66.1.22
PING 10.66.1.22 (10.66.1.22) 56(84) bytes of data.
64 bytes from 10.66.1.22: icmp_seq=1 ttl=63 time=0.113 ms

--- 10.66.1.22 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.113/0.113/0.113/0.000 ms
dara@net-1:~$ tcpdump -n -r /tmp/icmp.pcap 2>/dev/null | head -2
15:37:48.754801 IP 10.66.0.21 > 10.66.1.22: ICMP echo request, id 3, seq 1, length 64
15:37:48.754836 IP 10.66.1.22 > 10.66.0.21: ICMP echo reply, id 3, seq 1, length 64
```

The reply's `ttl=63` is the clue that a router is in the path: each packet starts with a **TTL** (time to live) of 64 and every router subtracts one, so 63 means one hop (the gateway). The capture shows the matching `ICMP echo request` out and `ICMP echo reply` back. ICMP is useful but also abused — ping sweeps map a network, `traceroute` relies on "time exceeded", and floods of ICMP are one form of denial of service, so firewalls filter it carefully rather than blocking it entirely.

## 7. Why IPv6

IPv4's 4.3 billion addresses ran out during the 2010s. Two stop-gaps kept it going: **NAT** (a whole home shares one public address, Section 4) and carrier-grade NAT (a mobile operator puts many customers behind one). The real fix is **IPv6**, with **128-bit** addresses:

|                     | IPv4          | IPv6                           |
| ------------------- | ------------- | ------------------------------ |
| Address size        | 32 bits       | 128 bits                       |
| Number of addresses | ≈ 4.3 billion | ≈ 3.4 × 10³⁸ (340 undecillion) |
| Written as          | `10.66.0.21`  | `fd66::21`                     |

That is enough for every device to have its own public address, with no need for NAT. Most of networking is unchanged — TCP, UDP, ports, DNS, HTTP, and TLS all work the same; the differences are in addressing and neighbour discovery.

## 8. Address Notation and Shortening

An IPv6 address is 128 bits written as **eight groups of four hexadecimal digits**, separated by colons. Two rules shorten it: drop leading zeros in a group, and replace **one** run of all-zero groups with `::`. The long and short forms are the same address:

```console
dara@net-1:~$ python3 -c "import ipaddress as i; a=i.ip_address('fd66::21'); print('compressed:', a.compressed); print('exploded: ', a.exploded)"
compressed: fd66::21
exploded:  fd66:0000:0000:0000:0000:0000:0000:0021
```

So `fd66::21` is `fd66:0000:0000:0000:0000:0000:0000:0021` written in full. The same CIDR idea applies: a typical LAN is a `/64`, where the first 64 bits name the network and the last 64 identify the device.

## 9. Address Types: Link-Local, Global, and Unique Local

One interface usually has several IPv6 addresses at once. On `net-1`:

```console
dara@net-1:~$ ip -6 addr show eth0
11: eth0@if88: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default  link-netnsid 0
    inet6 fd66::21/64 scope global nodad
       valid_lft forever preferred_lft forever
    inet6 fe80::66:ff:fe00:21/64 scope link proto kernel_ll
       valid_lft forever preferred_lft forever
```

- `fd66::21` is in `fc00::/7`, a **unique local** address (ULA) — private use, like `10.0.0.0/8`. `scope global` means it is routable within the site.
- `fe80::66:ff:fe00:21` is **link-local** (`fe80::/10`): every IPv6 interface has one, used only on the LAN, like `169.254.x.x`. Here it is built from the card's MAC.

The other type you meet is a **global unicast** address (`2000::/3`), which is public and routable on the internet. `::1` is the loopback, IPv6's `127.0.0.1`.

## 10. Neighbour Discovery and SLAAC

IPv6 has **no ARP**. Instead it finds neighbours with **Neighbor Discovery (NDP)**, built on ICMPv6: a **neighbor solicitation** ("who has this address?") and a **neighbor advertisement** ("I do"). Flushing the cache and reaching the gateway over IPv6 shows the exchange:

```console
dara@net-1:~$ tcpdump -n -r /tmp/nd.pcap 2>/dev/null | awk '/fd66::21 >.*solicitation, who has fd66::20/&&!a++; /fd66::20 > fd66::21.*advertisement/&&!b++'
15:38:43.712286 IP6 fd66::21 > ff02::1:ff00:20: ICMP6, neighbor solicitation, who has fd66::20, length 32
15:38:43.712339 IP6 fd66::20 > fd66::21: ICMP6, neighbor advertisement, tgt is fd66::20, length 32
```

`net-1` solicits `fd66::20`, and the gateway advertises itself — the same question-and-answer as ARP, and with the same weakness: a fake advertisement can lie (NDP spoofing), just as a fake ARP reply can. IPv6 also lets a device build its own address from the router's announcements (**SLAAC**), and routers announce themselves with **Router Advertisements** — which, on a network nobody manages for IPv6, an attacker can forge to become everyone's router (defended by **RA Guard** on business switches).

## 11. Dual-Stack Networks

Most networks today are **dual-stack**: every machine runs IPv4 and IPv6 at once, as `net-1` does — it answered on `10.66.0.21` in topic 6 and holds `fd66::21` in topic 9. A name in DNS can carry both an **A** record (IPv4) and an **AAAA** record (IPv6, Section 3), and software tries one then the other. This is convenient, but it means **two networks to secure**, not one — the subject of the next topic.

## 12. IPv6 Blind Spots in Firewalls and Monitoring

IPv6 is not less secure than IPv4, but it is often **forgotten** — and forgotten things are where attackers go. The classic mistake: an administrator blocks a port in the **IPv4** firewall and never writes the matching IPv6 rule. In the lab, `net-1` serves on both families. Blocking TCP 8080 for IPv4 only:

```console
dara@net-1:~$ sudo nft list table ip filter
table ip filter {
	chain input {
		type filter hook input priority filter; policy accept;
		tcp dport 8080 drop
	}
}
```

This rule is in the `ip` (IPv4) table alone. Before and after it, `kali` tries both families:

```console
dara@kali:~$ curl -s -o /dev/null -w "IPv4 %{http_code}\n" --connect-timeout 3 http://10.66.0.21:8080/; curl -s -o /dev/null -w "IPv6 %{http_code}\n" --connect-timeout 3 http://[fd66::21]:8080/
IPv4 200
IPv6 200
```

```console
dara@kali:~$ curl -s -o /dev/null -w "IPv4 %{http_code}\n" --connect-timeout 3 http://10.66.0.21:8080/; curl -s -o /dev/null -w "IPv6 %{http_code}\n" --connect-timeout 3 http://[fd66::21]:8080/
IPv4 000
IPv6 200
```

After the rule, IPv4 is blocked (`000`, the connection times out) but **IPv6 still answers `200`** — the service is wide open on a path the firewall never covered. The rule is simple: **treat IPv6 as a full second network.** Every firewall rule, log, and audit must cover both families (`ufw` on Ubuntu manages both at once, one reason to prefer it). Monitoring that only watches IPv4 is blind to an attacker who arrives over IPv6.

## 13. Ports and Sockets

An IP address gets a packet to the right **machine**; a **port** (0–65535) gets it to the right **program** on that machine. A connection is fully identified by four things — **source IP, source port, destination IP, destination port** — so one server can hold thousands of connections at once. A program waiting for connections is **listening**; `ss -tln` lists the listeners:

```console
dara@net-1:~$ ss -tln | grep -E "State|:8080"
State  Recv-Q Send-Q Local Address:Port  Peer Address:Port
LISTEN 0      5            0.0.0.0:8080       0.0.0.0:*
```

`0.0.0.0:8080` means listening on **all** addresses, so reachable from the network, not just this machine. Every listening port is a door an attacker can knock on, which is why hardening a machine starts with listing its ports and closing what is not needed.

## 14. The TCP Header

**TCP** (Transmission Control Protocol) gives two programs a **reliable, ordered stream** of bytes: a connection is set up first, every byte is numbered and acknowledged, lost pieces are resent, and the sender slows when the receiver is full. It carries this in a header on every segment:

| Field                     | What it does                                               |
| ------------------------- | ---------------------------------------------------------- |
| Source & destination port | Which programs are talking                                 |
| Sequence number           | Where this segment's bytes sit in the stream               |
| Acknowledgement number    | The next byte expected (confirms what arrived)             |
| Flags                     | `SYN`, `ACK`, `FIN`, `RST`, `PSH` — control the connection |
| Window                    | How many more bytes the sender may send before waiting     |
| Checksum                  | Detects a damaged segment                                  |

The **flags** are single bits that open, acknowledge, and close a connection — the subject of the next topic. TCP is used whenever every byte matters: web pages, SSH, email, file transfers, databases.

## 15. The Three-Way Handshake and Teardown

Before any data, TCP opens a connection with three messages, named after the flags set in each:

![The TCP three-way handshake: the client sends SYN, the server replies SYN-ACK, the client sends ACK, and the connection is open; then data flows both ways.](../../../../assets/diagrams/04-networking/tcp-handshake.svg)

Captured on `net-1` as `kali` connects to port 8080:

```console
dara@net-1:~$ tcpdump -n -r /tmp/tcp.pcap 2>/dev/null | head -3
15:43:42.036119 IP 10.66.0.10.54526 > 10.66.0.21.8080: Flags [S], seq 3304013573, win 64240, options [mss 1460,sackOK,TS val 2325048521 ecr 0,nop,wscale 7], length 0
15:43:42.036136 IP 10.66.0.21.8080 > 10.66.0.10.54526: Flags [S.], seq 3296326454, ack 3304013574, win 65160, options [mss 1460,sackOK,TS val 1483856291 ecr 2325048521,nop,wscale 7], length 0
15:43:42.036148 IP 10.66.0.10.54526 > 10.66.0.21.8080: Flags [.], ack 1, win 502, options [nop,nop,TS val 2325048521 ecr 1483856291], length 0
```

1. **`[S]`** (SYN): the client asks to open a connection, with its starting sequence number.
2. **`[S.]`** (SYN-ACK): the server agrees and acknowledges.
3. **`[.]`** (ACK): the client acknowledges; the connection is **open**, and data follows.

At the end each side sends a **`FIN`** to close. A **`RST`** (reset) means "no" or "stop now" — for example when nothing is listening on a port (topic 19). The handshake also explains the **SYN flood**: an attacker sends many SYNs and never finishes, filling the server's table of half-open connections until real users cannot connect. Linux defends with **SYN cookies** (on by default).

## 16. Connection States with ss

Each TCP connection moves through **states**, which `ss -tan` shows. Just after the request above finished:

```console
dara@net-1:~$ ss -tan | grep :8080
LISTEN    0      5            0.0.0.0:8080       0.0.0.0:*
TIME-WAIT 0      0         10.66.0.21:8080    10.66.0.10:54526
```

`LISTEN` is the server waiting for new connections; **`TIME-WAIT`** is the side that closed the connection holding it briefly (about a minute) to be sure the last packets drained before the four-tuple is reused. Reading states is a daily defensive skill: many connections from one address in `SYN-SENT`, or a pile of `TIME-WAIT`, can be the fingerprint of a scan or a flood.

## 17. Retransmission and Flow Control in Short

Two mechanisms make TCP reliable without a word from the application. **Retransmission**: every segment is acknowledged, and if an acknowledgement does not arrive in time the sender sends the segment again, so loss is repaired automatically. **Flow control**: the *window* field lets the receiver say how much more it can take, so a fast sender cannot overwhelm a slow receiver; a separate *congestion control* does the same for the network itself. For security, these are also abused — forcing many retransmissions, or shrinking the window to near zero and holding a connection open (a "slow" attack), can tie up a server's resources.

## 18. UDP and When It Is Used

**UDP** (User Datagram Protocol) is the opposite of TCP: it just sends a message (a **datagram**) with no handshake and no guarantee. A DNS lookup is one packet each way, which `tcpdump` shows plainly:

```console
dara@net-1:~$ tcpdump -n -r /tmp/udp.pcap 2>/dev/null | head -2
15:43:44.544313 IP 10.66.0.21.57973 > 10.66.0.53.53: 56791+ [1au] A? www.acme.example. (57)
15:43:44.544531 IP 10.66.0.53.53 > 10.66.0.21.57973: 56791*- 2/1/1 CNAME acme.example., A 10.66.0.21 (157)
```

|            | TCP                        | UDP                                   |
| ---------- | -------------------------- | ------------------------------------- |
| Connection | Handshake first            | None: just send                       |
| Delivery   | Guaranteed, in order       | Best effort; may be lost or reordered |
| Used by    | Web, SSH, email, databases | DNS, video calls, games, VPNs, DHCP   |

UDP suits traffic where speed beats perfection — a lost frame in a video call is better skipped than waited for. Its security notes: with no handshake a source address is **easy to spoof**, and open UDP services (DNS, NTP) are used in **amplification** attacks, where a small forged request brings a large reply down on a victim (DDoS, course 23). UDP is also harder to scan, because an open port often just stays silent.

## 19. Port Scans as Seen on the Wire

A **port scan** tries many ports to learn which are open. **nmap** does it quickly; a SYN scan (`-sS`) sends a SYN to each port and reads the reply. From `kali` against `net-1`:

```console
dara@kali:~$ sudo nmap -sS -p 22,80,443,8080 10.66.0.21 | sed -n '/PORT/,/MAC Address/p'
PORT     STATE  SERVICE
22/tcp   closed ssh
80/tcp   closed http
443/tcp  closed https
8080/tcp open   http-proxy
MAC Address: 02:66:00:00:00:21 (Unknown)
```

Each answer is one TCP behaviour from topic 15. Watching the same scan on `net-1`:

```console
dara@net-1:~$ tcpdump -n -r /tmp/scan.pcap 2>/dev/null | grep -E "Flags \[S\]|Flags \[S\.\]|Flags \[R" | head -4
15:43:47.254907 IP 10.66.0.10.47376 > 10.66.0.21.22: Flags [S], seq 23912675, win 1024, options [mss 1460], length 0
15:43:47.254914 IP 10.66.0.21.22 > 10.66.0.10.47376: Flags [R.], seq 0, ack 23912676, win 0, length 0
15:43:47.254924 IP 10.66.0.10.47376 > 10.66.0.21.8080: Flags [S], seq 23912675, win 1024, options [mss 1460], length 0
15:43:47.254930 IP 10.66.0.21.8080 > 10.66.0.10.47376: Flags [S.], seq 422487613, ack 23912676, win 64240, options [mss 1460], length 0
```

- A **closed** port replies `[R.]` (RST): the machine is there, but nothing listens — ports 22, 80, 443.
- An **open** port replies `[S.]` (SYN-ACK): a program is listening — port 8080.
- A **filtered** port (not shown here) gives silence, because a firewall dropped the SYN.

From the attacker's side a scan asks "what doors exist?"; an open 3306 suggests an exposed database, an open 23 an old Telnet device. From the defender's side there are two jobs: **scan yourself first** (`ss -tlnp`, then nmap your public address from outside) and fix anything open you did not expect, and **notice others scanning you** — one address touching many ports in seconds stands out in logs and intrusion detection (course 26). You will use nmap properly in Network Penetration Testing (course 13), only against your own lab. The best defence is simple: only the ports that must be open are open, and only to the addresses that need them — enforced by firewalls (Section 5).

---

## Common Mistakes

**1. Confusing the network and host parts.** The subnet mask (the `/24`) decides where the split is; `10.66.0.21/24` and `10.66.0.21/16` are on different-sized networks.

**2. Forgetting the two reserved addresses.** A `/24` has 256 addresses but only 254 usable — the first is the network, the last is broadcast.

**3. Securing only IPv4.** Every modern machine runs IPv6 too; a rule or a monitor that covers one family and not the other leaves a hole, as topic 12 showed.

**4. Reading `ttl=63` as an error.** It is normal — the TTL dropped by one at each router. A much lower TTL means more hops.

**5. Thinking a closed port and a filtered port are the same.** Closed answers with RST (the host is up); filtered is silent (a firewall dropped the packet). Scanners report them differently.

**6. Treating a port number as proof of the service.** SSH can run on 2222 and malware can hide on 443. Check what is actually listening.

## Summary

| Idea               | Remember                                                                      |
| ------------------ | ----------------------------------------------------------------------------- |
| IPv4 / CIDR        | 32 bits; `/n` sets the network part; a `/24` has 254 usable addresses         |
| Subnetting         | More network bits → smaller networks; a segmentation and scoping tool         |
| Special ranges     | RFC 1918 private, `127.0.0.1` loopback, `169.254` link-local                  |
| ICMP               | Control/error messages; `ping` uses echo; TTL drops one per hop               |
| IPv6               | 128-bit addresses; `::` shortens; ULA, link-local, global; NDP instead of ARP |
| Dual-stack         | Two networks to secure; a firewall must cover IPv4 **and** IPv6               |
| Ports / TCP        | Port = program's door; four-tuple identifies a connection; SYN/ACK/FIN/RST    |
| Handshake / states | SYN → SYN-ACK → ACK; `ss` shows LISTEN, ESTAB, TIME-WAIT                      |
| UDP                | No handshake; fast; easy to spoof; used by DNS, media, VPNs                   |
| Port scan          | SYN → RST (closed), SYN-ACK (open), silence (filtered); scan yourself first   |

## Check Your Understanding

1. In `10.66.0.0/24`, how many addresses are usable, and which two are not?
2. What does splitting a `/24` into `/26` subnets give, and why is that useful for security?
3. Which address is private and which is public: `10.66.0.21`, `8.8.8.8`? How can you tell?
4. Why does a `ping` reply from a machine one router away show `ttl=63`?
5. A firewall blocks TCP 8080 but the service is still reachable. What is the most likely cause?
6. In a SYN scan, what reply means a port is open, and what reply means it is closed?

**Answers**

1. 254 are usable (`10.66.0.1`–`10.66.0.254`); the network address `10.66.0.0` and the broadcast `10.66.0.255` are not.
2. Four networks of 64 addresses each. Separate subnets let a firewall control traffic between groups of machines, and they scope what a test or a rule applies to.
3. `10.66.0.21` is private (RFC 1918 `10.0.0.0/8`); `8.8.8.8` is public. `ipaddress.ip_address(a).is_private` returns `True` for the first and `False` for the second.
4. Packets start with TTL 64 and each router subtracts one; one router in the path leaves 63.
5. The rule was written for IPv4 only, and the service is still reachable over IPv6 — the firewall "forgot" the second family.
6. A SYN-ACK (`[S.]`) means open; a RST (`[R.]`) means closed. Silence usually means filtered.

## Practice

In your lab (or on a machine you own):

1. Run `ipcalc` on your own address. What are the network and broadcast addresses, and how many hosts fit?
2. Start a listener (for example `python3 -m http.server 8080`), then from another machine run a small `nmap -sS` against a few ports. Which is open, and what did the others answer?
3. Check whether your own machine has an IPv6 address (`ip -6 addr`). If a service listens, is it reachable over IPv6 as well as IPv4?

### A Worked Example

1. `ipcalc 10.66.0.21/24` reports `Network: 10.66.0.0`, `Broadcast: 10.66.0.255`, and `Hosts/Net: 254`.
2. The listening port (8080) answers the scan as `open` (SYN-ACK); ports with nothing listening answer `closed` (RST). A port a firewall drops would show as `filtered`.
3. `ip -6 addr` shows a `scope global` address and a `fe80::` link-local one. If a service binds `::`, it answers on both families — so any firewall rule must cover both, exactly as topic 12 showed.
