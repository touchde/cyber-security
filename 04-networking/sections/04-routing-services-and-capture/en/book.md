# Section 4: Routing, Services, and Capture

> Covers chapters 9 (Routing and NAT), 10 (Common Services), and 11 (Capturing Traffic) in the [outline](../../../planning/outline.md).

## What You Will Learn

- How routers forward packets, how to read a routing table, and what a default gateway does.
- How NAT lets a whole network share one address, and how port forwarding lets traffic back in.
- How DHCP hands out addresses, and why rogue DHCP and plain-text services are dangerous.
- The common services — SSH, SMTP with SPF/DKIM/DMARC, FTP, SMB, NTP — and how to choose secure ones.
- How to capture traffic with `tcpdump` and Wireshark, filter it, follow a stream, and why a plain-text password is right there.

## Before You Start

This lesson uses the whole lab: `net-gw` routes between the LAN (`10.66.0.0/24`) and the DMZ (`10.66.1.0/24`); `net-1` and `kali` are on the LAN, `net-2` on the DMZ; `10.66.0.25` is the mail server and `10.66.0.53` the DNS server. A couple of service demos need the internet and run on the Mac.

**Ethics.** Capturing, scanning, and running DHCP or NAT are done **only in your own lab**. Packet capture in particular records other people's data — passwords, cookies, personal information — so you do it only where you are authorised, and treat every capture file as sensitive. Every credential below is made up for the lab.

---

## 1. Routers and Routing Tables

A **router** connects two or more networks and passes packets between them — `net-gw` joins the lab's LAN and DMZ. For every packet it reads the destination IP, looks it up in its **routing table** to find the **next hop**, puts the packet in a new frame (new MACs, Section 1), and lowers the **TTL** by one so packets cannot loop forever. Each router knows only the next step, like asking directions at each junction. `net-gw`'s table, and `net-1`'s, and the route a destination would take:

```console
dara@net-gw:~$ ip route
10.66.0.0/24 dev eth1 proto kernel scope link src 10.66.0.20
10.66.1.0/24 dev eth0 proto kernel scope link src 10.66.1.20
dara@net-1:~$ ip route
default via 10.66.0.20 dev eth0
10.66.0.0/24 dev eth0 proto kernel scope link src 10.66.0.21
dara@net-1:~$ ip route get 10.66.1.22
10.66.1.22 via 10.66.0.20 dev eth0 src 10.66.0.21 uid 1001
    cache
```

Read a table most-specific first: a `proto kernel scope link` line is a **directly connected** network (reached on the LAN, no router); `net-1`'s `default via 10.66.0.20` is everything else, sent to the gateway. `ip route get` answers which route a destination would use. Routing tables are a security topic: malware or a bad VPN can add routes that steal traffic, and an attacker who breaks into one machine reads its table to find **other networks** it can reach (pivoting, course 13). The internet's big routers learn routes from each other with **BGP**, a trust-based system whose false announcements (**BGP hijacking**) can pull a whole country's traffic the wrong way — which is why signed routes (RPKI) are being added.

## 2. Default Gateways

The **default gateway** is the route for "everything not on my own networks". Without it, a machine can still reach its own LAN but nothing beyond it. Removing `net-1`'s default route and trying to reach the DMZ:

```console
dara@net-1:~$ sudo ip route del default
dara@net-1:~$ ping -c 1 -W 1 10.66.1.22
ping: connect: Network is unreachable
dara@net-1:~$ sudo ip route add default via 10.66.0.20
dara@net-1:~$ ping -c 1 -W 1 10.66.1.22
PING 10.66.1.22 (10.66.1.22) 56(84) bytes of data.
64 bytes from 10.66.1.22: icmp_seq=1 ttl=63 time=0.051 ms

--- 10.66.1.22 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.051/0.051/0.051/0.000 ms
```

With no default route, the kernel has nowhere to send the packet and fails immediately with `Network is unreachable`; restoring the route fixes it. The gateway is a high-value target: all traffic leaving the LAN passes through it, which is why ARP spoofing (Section 1) usually impersonates the gateway, and why a router's own security — strong admin password, current firmware — matters so much.

## 3. Static and Dynamic Routing in Short

Routes come from two places. **Static** routes are written by hand (as `net-gw`'s connected routes effectively are) — simple and predictable, good for small or fixed networks, but they do not adapt when a link fails. **Dynamic** routing lets routers learn from each other with a protocol — **OSPF** inside an organisation, **BGP** between them — so paths reroute automatically around a failure. The trade-off is security: a routing protocol that accepts updates from anyone can be fed false routes, so real deployments authenticate their routing peers and filter what they will accept, the routing version of "never trust the network by default".

## 4. NAT and Port Forwarding

A private address (Section 2) cannot be used on the internet, yet a whole home of devices reaches it. The trick is **Network Address Translation (NAT)**: the router rewrites the source of outgoing packets to its own address and remembers the mapping, so replies find their way back.

![NAT: three private devices send through the router, whose one public address replaces their source; the server sees only the router. Port forwarding adds a rule that sends a chosen incoming port to one inside device.](../../../../assets/diagrams/04-networking/nat.svg)

In the lab, `net-gw` masquerades the LAN onto its DMZ address. Watching on `net-2` before and after the rule, as `net-1` connects:

```console
dara@net-2:~$ tcpdump -n -r /tmp/src.pcap 2>/dev/null
16:06:42.115481 IP 10.66.0.21.54214 > 10.66.1.22.8080: Flags [S], seq 3981499731, win 64240, options [mss 1460,sackOK,TS val 3169794761 ecr 0,nop,wscale 7], length 0
dara@net-2:~$ tcpdump -n -r /tmp/src2.pcap 2>/dev/null
16:06:44.583978 IP 10.66.1.20.44156 > 10.66.1.22.8080: Flags [S], seq 999118692, win 64240, options [mss 1460,sackOK,TS val 3169797230 ecr 0,nop,wscale 7], length 0
```

Before, `net-2` sees the real source `10.66.0.21`; after, it sees `10.66.1.20` — the gateway — and the whole LAN would look like that one address. NAT works for connections that start **inside**. To let the outside reach an inside service, **port forwarding** adds a rule — here, port 8080 on the gateway is sent to `net-1`:

```console
dara@net-2:~$ curl -s -m 5 -o /dev/null -w "net-2 -> gw 10.66.1.20:8080 = %{http_code}\n" http://10.66.1.20:8080/
net-2 -> gw 10.66.1.20:8080 = 200
```

`net-2` reaches `net-1`'s server through the gateway's address. Port forwarding is a common way devices get exposed: a camera or NAS forwarded (often automatically by **UPnP**) is found by internet scanners within hours — how botnets like Mirai grew. Prefer a VPN (Section 5) over port forwarding, and turn UPnP off. And remember **NAT is not a firewall**: it hides addresses and drops unsolicited inbound packets as a side effect, but it does not inspect traffic, stop malware connecting **out**, or exist in most IPv6 networks.

## 5. Traceroute and Path Problems

`traceroute` (Sections 1–2) reveals the routers on a path by sending packets with a rising TTL and reading the "time exceeded" errors each router returns. It is the first tool for **path problems**: where a connection stops (the last hop that answers), where latency jumps (a long link, often between countries), and asymmetric or looping routes. Two problems it helps find are subtle. An **MTU black hole** — a link with a smaller MTU where the "fragmentation needed" message is wrongly filtered — lets small packets through but silently drops large ones, so a page starts loading then hangs. And a route that sends traffic a strange way round can be the visible symptom of a hijack. For attackers, traceroute is reconnaissance (it maps the devices in front of a target), which is why many routers are set not to answer it.

## 6. DHCP Leases Step by Step

When a device joins a network it needs an address, a mask, a gateway, and DNS servers. **DHCP** hands these out over UDP in four messages, **DORA**: **Discover** (the device broadcasts "is there a server?"), **Offer** (a server offers settings), **Request** (the device asks for them), **Acknowledge** (the server confirms, for a **lease time**). Running a DHCP server on `net-gw` and sending a Discover from `kali`:

```console
dara@kali:~$ sudo nmap --script broadcast-dhcp-discover -e eth0 2>&1 | grep -E "Response|IP Offered|Server Id|Lease|Subnet|Router|Domain Name"
|   Response 1 of 1:
|     IP Offered: 10.66.0.141
|     Server Identifier: 10.66.0.20
|     IP Address Lease Time: 12h00m00s
|     Subnet Mask: 255.255.255.0
|     Domain Name Server: 10.66.0.53
|_    Router: 10.66.0.20
```

The Offer carries everything a new device needs: an address from the pool (`10.66.0.141`), the lease time (12 hours), the subnet mask, and which **router** and **DNS** server to use. Whoever answers the Discover decides all of that.

## 7. Rogue DHCP Servers and DHCP Snooping

DHCP has **no authentication**, which is the whole problem: a device believes whatever server answers first. A **rogue DHCP server** run by an attacker on the LAN can answer faster than the real one and hand out **itself** as the gateway or DNS server — a man in the middle for every new device, the same outcome as ARP spoofing (Section 1) by a different route. A related attack, **DHCP starvation**, grabs every free address with fake MACs so real devices get none. Business switches defend with **DHCP snooping**: only the one port where the real server lives is allowed to send Offers; Offers from any other port are dropped. As always, segment the network so fewer machines share a broadcast domain with a possible attacker.

## 8. SSH: Keys, Fingerprints, and Trust on First Use

**SSH** (port 22) gives an encrypted command line, file transfer (`scp`, `sftp`), and tunnels (Section 5). It is a model protocol: the traffic is encrypted, and the **server** proves its identity with a **host key**. Before trusting a server you check its **fingerprint**; on first connect your client remembers it, and warns loudly if it ever changes. From `net-1` to `net-2`:

```console
dara@net-1:~$ ssh-keyscan -t ed25519 10.66.1.22 2>/dev/null | ssh-keygen -lf -
256 SHA256:yq+VBkzF5ULy5hFinnWvuEy/+VOF1YsRiLak+dxpLN4 10.66.1.22 (ED25519)
dara@net-1:~$ ssh -o StrictHostKeyChecking=accept-new -o HashKnownHosts=no dara@10.66.1.22 'hostname; whoami'
net-2
dara
Warning: Permanently added '10.66.1.22' (ED25519) to the list of known hosts.
dara@net-1:~$ ssh-keygen -lf ~/.ssh/known_hosts
256 SHA256:yq+VBkzF5ULy5hFinnWvuEy/+VOF1YsRiLak+dxpLN4 10.66.1.22 (ED25519)
```

The first command reads the server's offered host-key fingerprint. The connection then logs in, printing `Permanently added … to the list of known hosts` — **trust on first use (TOFU)** — and runs the command (`hostname` returns `net-2`). The last command shows the fingerprint now stored in `known_hosts` is the **same** one. If that stored fingerprint ever stops matching, SSH refuses to connect with a large warning: that is exactly what a man-in-the-middle attacker triggers, so the warning is a security event, never an annoyance. SSH's real risk is **exposure** — a port 22 open to the internet is guessed at constantly — so use key-only login, no root login, and a firewall that allows SSH only from known addresses.

## 9. SMTP and How Email Travels

**SMTP** moves email between servers (port 25) and from a mail app to its provider (port 587). The server for a domain is found with its **MX** record (Section 3). Sending a message to the lab's mail server shows the plain-text conversation:

```console
dara@net-1:~$ swaks --to alice@acme.example --from bob@acme.example --server 10.66.0.25 --port 1025 --h-Date "Mon, 01 Jan 2026 09:00:00 +0000" --header "Message-Id: <lab-0001@acme.example>" --header "Subject: Lab test" --body "hello" 2>&1 | grep -E "^ ->|^<- "
<-  220 mail Mailpit ESMTP Service ready
 -> EHLO net-1
<-  250-mail greets net-1
<-  250-SIZE 52428800
<-  250-ENHANCEDSTATUSCODES
<-  250-8BITMIME
<-  250 SMTPUTF8
 -> MAIL FROM:<bob@acme.example>
<-  250 2.1.0 Ok
 -> RCPT TO:<alice@acme.example>
<-  250 2.1.5 Ok
 -> DATA
<-  354 Start mail input; end with <CR><LF>.<CR><LF>
```

The client greets (`EHLO`), names the sender (`MAIL FROM`) and recipient (`RCPT TO`), and sends the message after `DATA`; the server accepts each step with `250` and finally queues the mail. SMTP was designed in 1982 for a trusting network, and it shows: the protocol does **not** check the `From` address, so anyone can write `From: boss@acme.example` — the root of email spoofing and phishing — and encryption between servers is optional. Modern email security fixes this in DNS, the subject of the next topic.

## 10. SPF, DKIM, and DMARC

Three DNS records let a receiver tell real mail from forgeries. The lab's domain publishes all three:

```console
dara@net-1:~$ dig +short @10.66.0.53 acme.example TXT
"v=spf1 ip4:10.66.0.25 -all"
dara@net-1:~$ dig +short @10.66.0.53 mail._domainkey.acme.example TXT
"v=DKIM1; k=rsa; p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDT5Lm0Qk3p9r2h8sVxQe7n4K1bWcvpLZ0aXfR6t"
dara@net-1:~$ dig +short @10.66.0.53 _dmarc.acme.example TXT
"v=DMARC1; p=reject; rua=mailto:dmarc@acme.example"
```

- **SPF** (the first TXT) lists which servers may send mail for the domain — here only `10.66.0.25`; mail from anywhere else fails SPF.
- **DKIM** (the `_domainkey` record) publishes a public key; the sending server signs each message, and the receiver checks the signature, proving the mail was not forged or altered.
- **DMARC** (`_dmarc`) ties them together: it tells receivers what to do when SPF or DKIM fails — here `p=reject` — and where to send reports.

A domain without these three is easy to impersonate; email attacks and defences are covered in Social Engineering (course 16).

## 11. FTP, Telnet, and Other Plain-Text Protocols

**FTP** (21) and **Telnet** (23) come from the same early era as SMTP and send **everything in plain text, including the username and password**. Anyone who can see the traffic — on the same Wi-Fi, after ARP spoofing (Section 1), or anywhere on the path — reads the password directly, as topic 20 shows. The plain-text protocols you still meet, especially on old printers, cameras, and industrial gear, each have a secure replacement:

| Plain-text  |      Port | Secure replacement        |
| ----------- | --------: | ------------------------- |
| Telnet      |        23 | **SSH** (22)              |
| FTP         |        21 | **SFTP** (over SSH), FTPS |
| HTTP        |        80 | **HTTPS** (443)           |
| POP3 / IMAP | 110 / 143 | POP3S / IMAPS (995 / 993) |
| SNMP v1/v2c |       161 | SNMPv3                    |
| LDAP        |       389 | LDAPS (636)               |

An open port 21 or 23 in a scan is almost always a finding.

## 12. SMB and File Sharing in Short

**SMB** (port 445) is Windows file and printer sharing (Samba on Linux). It is heavily targeted: it has carried some of the most damaging worms (WannaCry spread over SMB), and misconfigured shares leak files to anyone who can reach them. The rules are simple and strict: SMB should **never** be exposed to the internet (block 445 at the firewall), old **SMBv1** must be disabled everywhere, shares need real permissions rather than "everyone", and signing should be on to resist tampering. Windows and Active Directory attacks on SMB are a whole course of their own (course 05 and course 14).

## 13. NTP and Why Time Matters

**NTP** (Network Time Protocol, UDP 123) keeps clocks in sync, and accurate time is quietly a security requirement. Certificates have validity dates (Section 3), Kerberos tickets and many tokens expire, and **logs from different machines can only be correlated if their clocks agree** — an incident investigation falls apart when one server's time is ten minutes off. NTP's security notes: use authenticated time sources, and be aware that open NTP servers have been abused for **amplification** DDoS (a small query, a large reply, course 23), so NTP, like DNS, should be offered deliberately and not left wide open.

## 14. Where You Can Capture

**Packet capture** records the packets on an interface so you can read them later — the most direct way to see what is really happening. The catch is physical: a switch (Section 1) sends each frame only to the right port, so you can only capture traffic that **passes the point you are on**. That means your own machine (its own traffic), a switch **SPAN/mirror port** configured to copy traffic to you (how defenders monitor), a tap on a cable, or — for an attacker — a position reached by ARP spoofing or open Wi-Fi. Permission is what separates monitoring from eavesdropping; in this course you capture only in your own lab.

## 15. tcpdump Basics

**tcpdump** is the standard command-line capture tool. It prints one line per packet, and understands many protocols. Reading a saved capture of a login that crossed the LAN:

```console
dara@net-1:~$ tcpdump -n -r /tmp/login.pcap 2>/dev/null | grep "POST /login"
16:07:53.870124 IP 10.66.0.10.48364 > 10.66.0.21.8080: Flags [P.], seq 1:193, ack 1, win 502, options [nop,nop,TS val 2326500345 ecr 1485308115], length 192: HTTP: POST /login HTTP/1.1
```

The line shows the time, source and destination (IP and port), the TCP flags (`[P.]` = push + ack, data carrying), the length, and — because tcpdump parses it — `HTTP: POST /login`. Common options: `-n` shows numbers not names, `-i eth0` picks the interface, `-w file.pcap` saves raw packets to open later in Wireshark, and a trailing expression like `tcp port 8080` is a **capture filter** (topic 17).

## 16. Wireshark's Interface

**Wireshark** is the graphical analyser used everywhere; it opens the same `.pcap` files tcpdump writes and understands thousands of protocols. Its window has three parts: the **packet list** (one colour-coded line per packet), the **packet details** (the selected packet unwrapped layer by layer — _Frame → Ethernet → IP → TCP → HTTP_, exactly the encapsulation of Section 1), and the **packet bytes** (the raw hex and text). Its most useful security features are **Follow → TCP Stream** (read a whole conversation, topic 19), **Statistics → Conversations** (who talked to whom, and how much — good for spotting a machine sending data out), and **Export Objects** (pull files out of a plain-HTTP capture). Install it from wireshark.org and allow capture as your own user rather than running the whole program as root.

## 17. Capture Filters

Real networks produce thousands of packets a second, so filtering is essential — and there are **two kinds with different syntax**. **Capture filters** (tcpdump, and Wireshark's capture options) decide what is **recorded**, in BPF syntax:

| Capture filter                     | Records                                           |
| ---------------------------------- | ------------------------------------------------- |
| `port 53`                          | DNS traffic                                       |
| `host 10.66.0.21`                  | Traffic to or from one machine                    |
| `tcp port 443 and host 10.66.0.21` | HTTPS for one machine                             |
| `not port 22`                      | Everything except SSH (handy over an SSH session) |

Capturing broadly then narrowing afterwards is the usual habit — which is what display filters are for.

## 18. Display Filters

**Display filters** (Wireshark, and `tshark -Y`) decide what is **shown** from a capture already recorded, with their own richer syntax. Pulling just the HTTP request from the login capture:

```console
dara@net-1:~$ tshark -r /tmp/login.pcap -Y http.request -T fields -e ip.src -e http.request.method -e http.request.uri 2>/dev/null
10.66.0.10	POST	/login
```

| Display filter                             | Shows                                   |
| ------------------------------------------ | --------------------------------------- |
| `http.request`                             | HTTP requests                           |
| `dns`                                      | DNS packets                             |
| `ip.addr == 10.66.0.21`                    | Packets to or from this address         |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Connection attempts (SYNs) — spot scans |
| `http.request.method == "POST"`            | Form submissions                        |
| `tls.handshake.extensions_server_name`     | TLS connections, showing the site (SNI) |

## 19. Following Streams

A capture is packets; a conversation is easier to read whole. **Follow TCP Stream** reassembles one connection into text. Following the login stream:

```console
dara@net-1:~$ tshark -q -r /tmp/login.pcap -z follow,tcp,ascii,0 2>/dev/null | awk '/POST \/login/{p=1} p{print} /501 Unsupported/{exit}'
POST /login HTTP/1.1
Host: 10.66.0.21:8080
User-Agent: curl/8.23.0
Accept: */*
Content-Length: 38
Content-Type: application/x-www-form-urlencoded

user=dara&password=Spring-2026-Clinic!
	198
HTTP/1.0 501 Unsupported method ('POST')
```

There it is: the request, its headers, and the form body `user=dara&password=Spring-2026-Clinic!`, followed by the server's reply — the entire exchange, readable as plain text. This is the fastest way to understand any plain-text protocol in a capture, and the method behind network forensics: look at DNS first (which names were resolved), then the connections, then follow the interesting streams, writing down packet numbers and times as evidence (DFIR, course 29).

## 20. Finding Passwords in Plain-Text Traffic

The stream above is the whole point of every plain-text warning in this course: **the password is right there**, readable by anyone who can capture the traffic. No decryption, no cleverness — a plain HTTP login (or FTP, or Telnet) hands the credential to anyone on the path. The fix is to not send secrets in the clear: the **same login over HTTPS** (Section 3) would show only the TLS handshake and scrambled bytes, and file transfer over **SFTP** (topic 8) instead of FTP is encrypted and authenticates the server. When a capture or a scan turns up a plain-text service carrying anything sensitive, that is a finding, and the remedy is always the encrypted replacement.

## 21. Saving and Sharing Captures Safely

A capture file is **sensitive data**: it can hold passwords, session cookies, personal messages, and internal addresses. Handle it accordingly — store it encrypted, keep it only as long as the investigation needs, and delete it afterwards. Before sharing one, **minimise and sanitise**: capture only the traffic you need (a tight capture filter), and when a sample must leave your hands, trim it to the relevant packets and remove or anonymise addresses and payloads. Treat a `.pcap` the way you would treat a database export, because in effect it is one — a point the whole lesson has been building toward.

---

## Common Mistakes

**1. Treating NAT as a firewall.** It hides addresses and blocks unsolicited inbound as a side effect, but it does not filter traffic, stop outbound malware, or protect IPv6. Use a real firewall (Section 5).

**2. Leaving port forwarding or UPnP on.** A forwarded camera or admin port is found by internet scanners within hours. Prefer a VPN and turn UPnP off.

**3. Clicking through an SSH host-key warning.** A changed host key may mean a man in the middle. Stop and verify the fingerprint out of band.

**4. Running plain-text services.** FTP, Telnet, and plain HTTP hand passwords to anyone capturing. Use SSH, SFTP, and HTTPS.

**5. Ignoring a domain's email records.** Without SPF, DKIM, and DMARC, anyone can send mail as your domain.

**6. Keeping captures lying around.** A `.pcap` is full of secrets. Store it safely, strip what you share, and delete it when done.

## Summary

| Idea            | Remember                                                                                            |
| --------------- | --------------------------------------------------------------------------------------------------- |
| Routing         | Each router forwards by destination to the next hop; read tables most-specific first                |
| Default gateway | The route for everything off your own networks; without it, only the LAN works                      |
| NAT / forward   | Many private addresses share one public one; forwarding lets chosen ports back in; NAT ≠ firewall   |
| DHCP            | DORA hands out address, gateway, DNS; no authentication → rogue servers, DHCP snooping              |
| SSH             | Encrypted; server proves itself with a host key; verify the fingerprint, heed changes               |
| Email           | SMTP doesn't check the sender; SPF, DKIM, DMARC in DNS make a domain hard to forge                  |
| Plain-text      | FTP/Telnet/HTTP leak passwords; replace with SFTP/SSH/HTTPS                                         |
| Capture         | You see only traffic passing your point; `tcpdump`/Wireshark; filter, follow, treat files as secret |

## Check Your Understanding

1. How does a router decide where to send a packet, and what happens to the TTL?
2. What does a default gateway do, and what breaks without it?
3. What does NAT change about a packet, and why is NAT not a firewall?
4. What are the four DHCP messages, and why can a rogue DHCP server become a man in the middle?
5. Why does an SSH client warn when a server's host key changes?
6. In a captured plain-HTTP login, where is the password, and what one change would hide it?

**Answers**

1. It reads the destination IP, finds the next hop in its routing table, and forwards the packet in a new frame; it lowers the TTL by one so packets cannot loop forever.
2. It is the route for destinations not on the machine's own networks. Without it, the machine can still reach its own LAN but nothing beyond it (`Network is unreachable`).
3. NAT rewrites the source address (and port) of outgoing packets to the router's own, so many devices share one public address. It is not a firewall because it does not inspect or filter traffic, stop outbound malware, or cover IPv6.
4. Discover, Offer, Request, Acknowledge (DORA). DHCP has no authentication, so a rogue server that answers first can hand out itself as the gateway or DNS server for every new device.
5. A changed host key can mean a man-in-the-middle attacker is impersonating the server; the warning exists so you stop and verify before trusting it.
6. In the request body (`user=…&password=…`), in plain text. Sending the same login over HTTPS would encrypt it so a capture shows only the TLS handshake and scrambled bytes.

## Practice

In your lab:

1. Look at `ip route` on two machines. Which line is the default gateway, and which networks are directly connected? Delete and re-add the default route and watch what breaks.
2. Start a small HTTP server, log in to it over plain HTTP from another machine while capturing with `tcpdump -w`, then open the file and Follow the TCP stream. Find the password.
3. Connect to an SSH server, note the fingerprint it offers, and confirm it matches the one stored in `known_hosts`.

### A Worked Example

1. `default via …` is the gateway; `… proto kernel scope link` lines are directly connected. With the default route deleted, off-LAN pings fail with `Network is unreachable`; re-adding it restores them.
2. In the follow-stream view the request body `user=dara&password=…` is plain text. Over HTTPS the same capture would show only the TLS handshake.
3. `ssh-keyscan` (or the first-connect prompt) shows the server's fingerprint; `ssh-keygen -lf ~/.ssh/known_hosts` shows the stored one — they match, and a mismatch later would be a warning to take seriously.
