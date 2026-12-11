# Section 5: Firewalls, Tunnels, Wi-Fi, and a Project

> Covers chapters 12 (Firewalls), 13 (VPNs and Tunnels), 14 (Wi-Fi), and 15 (a practical project) in the [outline](../../../planning/outline.md).

## What You Will Learn

- How a firewall decides, the difference between stateless and stateful filtering, and how to write and test rules with `nftables`, `ufw`, and `nmap`.
- Where firewalls sit, how zones separate a network, and what firewalls cannot do.
- What a tunnel and a VPN are, how WireGuard and SSH tunnels work, and how attackers pivot — and how defenders spot them.
- How Wi-Fi carries data by radio, what a beacon and the WPA2 handshake look like in a real capture, and how WPA3, 802.1X, and evil twins fit in.
- How to run a small, authorised network assessment end to end: scope, discover hosts, identify services, capture traffic, and write a short ranked report.

## Before You Start

This lesson draws together the whole course. The firewall, tunnel, and project work runs in the lab: `net-1` and `kali` on the LAN (`10.66.0.0/24`), `net-2` on the DMZ (`10.66.1.0/24`), `net-gw` routing between them. The Wi-Fi section reads a **saved capture file** (there is no radio in the lab), the standard way Wi-Fi is studied and the only safe way to practise.

**Ethics.** Firewall changes, scanning, tunnelling, and capture are done **only on systems you own or are explicitly authorised to test** — your own lab, or the home network in the final project. Wi-Fi is special: radio reaches past walls, so capturing or attacking a network you do not own is both illegal in most countries and easy to do by accident. Every key, password, and address below is made up for the lab. Try firewall rules with console access, so a mistake cannot lock you out.

---

## 1. What a Firewall Decides

A **firewall** sits between networks, or between a machine and the network, and decides for each packet or connection whether to **allow** or **block** it, by a list of **rules**. It is least privilege (Security Fundamentals) applied to the network: only the ports that must be open are open, and only to those who need them. The most important choice is the **default**:

- **Default allow** — everything passes unless a rule blocks it. Every forgotten service is exposed.
- **Default deny** — everything is blocked unless a rule allows it. You list what is needed; anything new or forgotten is blocked automatically.

Good security uses **default deny**, for incoming traffic always and increasingly for outgoing traffic too. A rule can match on source and destination IP (layer 3), protocol, and destination port (layer 4), and its action is **allow**, **drop** (discard silently), or **reject** (refuse with an error). Drop versus reject is visible from outside, as a scan shows in topic 6: a dropped port looks *filtered* and gives an attacker less to work with; a rejected port answers at once. Internet-facing firewalls usually drop.

## 2. Stateless and Stateful Filtering

A **stateless** filter judges each packet alone. That breaks a basic case: when `net-1` visits a website, the **replies** arrive from the internet to a random high port, and a default-deny inbound rule would block them — yet opening all high ports defeats the purpose.

A **stateful** firewall solves this by remembering connections in a **state table**. When it allows an outgoing connection, it records it and automatically allows the matching replies back in; anything inbound that belongs to no known connection, and matches no allow rule, is dropped. The states:

| State       | Meaning                                              |
| ----------- | ---------------------------------------------------- |
| NEW         | The first packet of a connection (a SYN)             |
| ESTABLISHED | Part of a connection already allowed                 |
| RELATED     | Linked to an allowed one (such as an error about it) |
| INVALID     | Makes no sense for any connection; drop it           |

Almost every modern firewall is stateful — Linux's netfilter (via `nftables`, `iptables`, or `ufw`), Windows Defender Firewall, macOS's `pf`, home routers, cloud security groups. That is why a rule set can say "allow new inbound connections to 443" and needs no rule for the replies. The `ct state established,related accept` line in the rules below is exactly this.

## 3. nftables on Linux

**nftables** is Linux's current firewall language (replacing the older `iptables`). A rule set is a few tables and chains; a chain hooked to `input` with `policy drop` is default deny. Loading a small stateful host firewall on `net-1` and reading it back:

```console
dara@net-1:~$ sudo nft -f host-fw.sh
dara@net-1:~$ sudo nft list ruleset
table inet filter {
	chain input {
		type filter hook input priority filter; policy drop;
		ct state established,related accept
		iif "lo" accept
		ip protocol icmp accept
		tcp dport 443 ct state new accept
		ip saddr 10.66.0.0/24 tcp dport 22 ct state new accept
	}
}
```

Read top to bottom: keep replies (`ct state established,related`), allow loopback and ICMP, allow new connections to 443 from anyone, and allow SSH (22) **only from the LAN**. Everything else hits `policy drop`. Most firewalls check rules in order and the **first match wins**, so put specific rules before general ones — a general "allow 443 from anywhere" above a "deny this one address" would let the blocked address straight through.

## 4. ufw as a Front End

Writing nftables by hand is powerful but easy to get wrong, so Ubuntu ships **ufw** ("uncomplicated firewall") as a friendly front end that generates the rules for you. The same intent — default deny in, SSH from the LAN, HTTPS to everyone — in ufw:

```console
dara@net-1:~$ sudo ufw default deny incoming
Default incoming policy changed to 'deny'
(be sure to update your rules accordingly)
dara@net-1:~$ sudo ufw allow from 10.66.0.0/24 to any port 22 proto tcp
Rules updated
dara@net-1:~$ sudo ufw allow 443/tcp
Rules updated
Rules updated (v6)
dara@net-1:~$ sudo ufw --force enable
Firewall is active and enabled on system startup
dara@net-1:~$ sudo ufw status numbered
Status: active

     To                         Action      From
     --                         ------      ----
[ 1] 22/tcp                     ALLOW IN    10.66.0.0/24
[ 2] 443/tcp                    ALLOW IN    Anywhere
[ 3] 443/tcp (v6)               ALLOW IN    Anywhere (v6)
```

Note `Rules updated (v6)`: ufw adds the **IPv6** rule too, avoiding the "IPv4-only firewall" mistake from Section 2; the SSH rule has no v6 copy because it names an IPv4 subnet. ufw is not a different firewall — it drives the same netfilter engine, and you can see the rules it generated underneath:

```console
dara@net-1:~$ sudo nft list ruleset | sed -n '/chain ufw-user-input/,/}/p'
	chain ufw-user-input {
		ip saddr 10.66.0.0/24 tcp dport 22 counter packets 0 bytes 0 accept
		tcp dport 443 counter packets 0 bytes 0 accept
	}
```

Good rule hygiene, whichever tool you use: every rule has a reason and an owner; review and remove stale rules; treat `0.0.0.0/0` on a management port as a finding; and **log** denied traffic, because the logs show scans and attacks.

## 5. Network Firewalls and Zones

Firewalls appear at several places, and good networks use several at once (defence in depth): a **host firewall** on each machine, a **perimeter firewall** at the internet boundary, **internal firewalls** between zones, and **cloud firewalls** (AWS security groups, Azure NSGs). The key idea is **zones**: group machines by trust and filter between the groups. The lab's gateway does this — the LAN may open HTTPS to the DMZ, but the DMZ may start nothing into the LAN:

```console
dara@net-gw:~$ sudo nft -f zones.sh
dara@net-gw:~$ sudo nft list ruleset
table inet filter {
	chain forward {
		type filter hook forward priority filter; policy drop;
		ct state established,related accept
		ip saddr 10.66.0.0/24 ip daddr 10.66.1.0/24 tcp dport 443 accept
		ip protocol icmp accept
	}
}
```

Testing it from the LAN — the allowed port answers, the blocked one times out:

```console
dara@net-1:~$ curl -s -m 3 -o /dev/null -w "net-1 -> net-2:443 (allowed) = %{http_code}\n" http://10.66.1.22:443/
net-1 -> net-2:443 (allowed) = 200
dara@net-1:~$ curl -s -m 3 -o /dev/null -w "net-1 -> net-2:8080 (blocked) = %{http_code}\n" http://10.66.1.22:8080/
net-1 -> net-2:8080 (blocked) = 000
```

A common shape is a **DMZ** ("demilitarised zone"): public servers (web, mail) live in their own zone; the internet reaches the DMZ only on needed ports, the DMZ reaches the inside only in very limited ways, and the inside is never directly reachable from the internet. If a public server is hacked, the attacker is still behind another firewall. And do not forget **egress** (outbound) rules: most malware connects *out* to its command server, so a machine that only needs to serve web traffic should not be able to connect anywhere on any port. Egress filtering is one of the most effective and most neglected controls.

## 6. Testing Firewall Rules

A rule set is only correct if you **test** it from the other side. `nmap` reports each port as **open**, **closed**, or **filtered** — exactly the three outcomes a firewall produces. Scanning `net-1` from `kali` with the host firewall in place:

```console
dara@kali:~$ sudo nmap -Pn -p 22,443,3306 10.66.0.21
Starting Nmap 7.991 ( https://nmap.org ) at 2026-12-10 16:17 +0000
Nmap scan report for cs-net-1.cs-net-lan (10.66.0.21)
Host is up (0.000026s latency).

PORT     STATE    SERVICE
22/tcp   closed   ssh
443/tcp  open     https
3306/tcp filtered mysql
MAC Address: 02:66:00:00:00:21 (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 1.34 seconds
```

Read the three states: **443 open** — a rule allows it and a service answers. **22 closed** — the firewall allows it from the LAN, but nothing is listening, so the kernel refuses with a reset. **3306 filtered** — the firewall dropped the probe, so nothing came back at all. That difference between *closed* (an answer: refused) and *filtered* (silence: dropped) is the drop-versus-reject distinction from topic 1, seen from the attacker's side. Testing like this catches the two classic mistakes: a port you meant to close that is still open, and a rule you meant to allow that is silently dropping.

## 7. Why Tunnel

Section 1 showed each layer wrapping the layer above. A **tunnel** goes further: it wraps a **whole packet** inside another packet, so it can cross a network it could not cross alone, or cross it hidden. Think of a sealed letter, already addressed to someone inside an office, placed into a courier envelope addressed to the front desk; the courier sees only the outer address. Tunnels give three things: **privacy** (an encrypted tunnel hides the inner packets from everyone on the path), **reach** (an inner packet addressed to a private `10.x` host crosses the internet inside an outer packet to a public gateway), and **crossing restrictions** (carrying a protocol a network would otherwise block — which is why attackers like tunnels too, topic 12).

## 8. Site-to-Site and Remote-Access VPNs

A **VPN** (Virtual Private Network) is an encrypted tunnel that carries all or chosen traffic between a device and a VPN server, so the device behaves as if it were on that server's network: it gains a second interface with an address inside the tunnel, and its routing table (Section 4) sends traffic in. VPNs serve two purposes:

- **Remote-access VPN** — one user's device reaches the organisation's network (a nurse at home reaching the clinic's records). The user authenticates, ideally with MFA, and the server decides which internal networks they may reach.
- **Site-to-site VPN** — two networks are joined permanently (a branch office to head office, or an office to its cloud), with two firewalls keeping the tunnel up and users doing nothing.

Remote-access gateways face the internet and protect the whole network, so they are a **top target**: many serious breaches began with an unpatched VPN appliance, or a VPN account with a stolen password and no MFA. Patch them fast, require MFA, grant least access, and log every connection. Many organisations now move to **zero-trust network access (ZTNA)**: instead of putting a user "on the network", each application checks the user and device on every request.

## 9. WireGuard Step by Step

**WireGuard** is the modern VPN: small, fast, over UDP, using **public keys like SSH**. Each peer has a private key and shares its public key, generated in one line:

```console
dara@net-1:~$ wg genkey | (umask 077; tee wg-private.key) | wg pubkey
4qh/69qQSkVEiqYkkMGNzI8epsjf69kFfqI2/VCxOHE=
```

A client configuration shows the whole idea — the address inside the tunnel, the server's public key and public endpoint (the outer envelope), and which traffic to send in:

```ini
[Interface]
# This device's address inside the tunnel, and its private key (generated with: wg genkey).
Address = 10.8.0.2/24
PrivateKey = <this-device-private-key>
DNS = 10.8.0.1

[Peer]
# The VPN server: its public key, its public address and UDP port (the outer envelope).
PublicKey = <server-public-key>
Endpoint = vpn.acme.example:51820
# Send all IPv4 and IPv6 through the tunnel (a full tunnel); a split tunnel lists only some networks.
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
```

- `Address` is this device's address **inside** the tunnel; `Endpoint` is the server's public address and UDP port.
- `AllowedIPs = 0.0.0.0/0, ::/0` sends **all** IPv4 and IPv6 traffic through the tunnel (a *full tunnel*); a *split tunnel* lists only certain networks. Note IPv6 is included — a VPN that tunnels only IPv4 can leak IPv6 outside it (Section 2).
- `DNS` points at the VPN's resolver, so DNS questions do not leak outside the tunnel.

## 10. IPsec in Short

**IPsec** is the older, standardised VPN built into most operating systems and company firewalls, and the usual choice for **site-to-site** links. It negotiates keys with **IKEv2** and then protects each packet (authentication and encryption) with **ESP**. It is more complex to configure than WireGuard and has more options to get wrong, but it interoperates between vendors and is what most existing corporate tunnels use. **OpenVPN** (which runs over TLS, often on UDP or TCP 443) is a third common choice, easy to pass through restrictive networks. For a new deployment WireGuard is usually simplest; for joining to existing enterprise gear, IPsec is often required.

## 11. SSH Local, Remote, and Dynamic Tunnels

You do not need a VPN for a quick tunnel: **SSH** forwards ports through its encrypted session. There are three kinds. A **local** forward (`-L`) opens a port on your machine that reaches a host *through* the SSH server; `kali` has only a LAN address, yet reaches a service in the DMZ by forwarding through `net-1`:

```console
dara@kali:~$ ip -4 -br addr show eth0
eth0@if697       UP             10.66.0.10/24
dara@kali:~$ ssh -f -N -L 9080:10.66.1.22:8080 dara@10.66.0.21
dara@kali:~$ curl -s -o /dev/null -w "127.0.0.1:9080 (through net-1) -> net-2:8080 = %{http_code}\n" http://127.0.0.1:9080/
127.0.0.1:9080 (through net-1) -> net-2:8080 = 200
```

A **dynamic** forward (`-D`) turns the SSH connection into a SOCKS proxy, so *any* app can reach *anything* the SSH server can reach — one command for a whole network's worth of reach:

```console
dara@kali:~$ ssh -f -N -D 1080 dara@10.66.0.21
dara@kali:~$ curl -s --socks5-hostname 127.0.0.1:1080 -o /dev/null -w "SOCKS through net-1 -> net-2:8080 = %{http_code}\n" http://10.66.1.22:8080/
SOCKS through net-1 -> net-2:8080 = 200
```

Both returned `200`: `kali` pulled a page from `net-2` that it reached only through `net-1`. A **remote** forward (`-R`) is the mirror image — it opens a port on the *server* that reaches back to the client, the basis of a reverse shell that calls home past an inbound firewall. Use these only on machines you manage; an unapproved tunnel out of a company network usually breaks its security policy.

## 12. Pivoting and How Defenders Spot It

What topic 11 just did has a name: **pivoting** — using a machine you control as a relay into networks it can reach but you cannot. It is a core step after a first foothold, and the same SSH, VPN, and proxy tools serve attackers:

| Attacker tunnel             | How it works                                                                             | What defenders watch for                                         |
| --------------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Reverse shell / reverse SSH | The victim connects **out** to the attacker, who sends commands back, past inbound rules | Unexpected outbound SSH; long-lived connections to unknown hosts |
| DNS tunnelling              | Data hidden in DNS queries and answers (Section 3)                                       | Long random subdomains; high DNS volume to one domain            |
| C2 over HTTPS (443)         | Command-and-control dressed as normal web traffic                                        | Regular "beacon" timing; rare destinations; odd TLS fingerprints |
| Pivoting / SOCKS proxy      | A compromised host relays into deeper networks (topic 11)                                | Internal hosts reaching networks they never normally touch       |

The common defence is **egress control plus monitoring**: allow outbound only where needed (topic 5), force DNS through your own resolver, and watch connection metadata (Section 4) for beacon patterns. These are practised in Network Penetration Testing (course 13) and Red Teaming (course 22), and detected in SOC work (course 26).

## 13. Radio, Channels, and Bands

**Wi-Fi** (the IEEE 802.11 standards) replaces the Ethernet cable with radio. Devices send frames much like Ethernet frames with MAC addresses (Section 1), over channels in the **2.4 GHz**, **5 GHz**, and (with Wi-Fi 6E and 7) **6 GHz** bands. 2.4 GHz reaches further through walls but is slower and crowded; 5 and 6 GHz are faster but shorter-range. The security fact that matters: **radio is shared**. On a cable a frame goes to one switch port; by radio, **every device in range receives every frame**, including the car park and the shop next door. Everything that keeps Wi-Fi private therefore rests on **encryption**, not on who can reach the network.

## 14. Access Points, SSIDs, and Frames

An **access point (AP)** is the radio base station devices connect to; at home it is built into the router. Each network has an **SSID** (its name, such as `Clinic-Staff`) and each AP radio a **BSSID** (its MAC address). APs announce themselves several times a second in **beacon** frames — which is how your phone lists nearby networks. Here is a real beacon, read from a saved capture:

```console
dara@net-1:~$ tshark -r wifi-wpa2.pcap -c 1 -Y "wlan.fc.type_subtype==0x08" 2>/dev/null
    1   0.000000 CiscoLinksys_82:b2:55 → Broadcast    802.11 168 Beacon frame, SN=3973, FN=0, Flags=........C, BI=100, SSID="Coherer"
```

The beacon broadcasts the SSID (`Coherer`), the BSSID (the AP's MAC), the beacon interval (`BI=100`), and capability flags. **Hiding the SSID** (leaving it out of beacons) is not security: devices still name the network when they look for it, and any Wi-Fi tool shows it. A network name appearing twice with very different BSSIDs, one much stronger, is worth suspicion — it can be an **evil twin** (topic 18).

## 15. WPA2 and the Four-Way Handshake

Wi-Fi security improved through generations: **WEP** (1999, broken, never use), **WPA** (obsolete), **WPA2** (2004, still common and acceptable with a strong password), and **WPA3** (2018, current). WPA2-Personal protects traffic with a key derived during a **four-way handshake** when a device joins — visible in the same capture as four EAPOL messages between the AP and the client:

```console
dara@net-1:~$ tshark -r wifi-wpa2.pcap -Y eapol 2>/dev/null
   87   5.649953 CiscoLinksys_82:b2:55 → Apple_82:36:3a EAPOL 181 Key (Message 1 of 4)
   89   5.650959 Apple_82:36:3a → CiscoLinksys_82:b2:55 EAPOL 181 Key (Message 2 of 4)
   92   5.655957 CiscoLinksys_82:b2:55 → Apple_82:36:3a EAPOL 239 Key (Message 3 of 4)
   94   5.655973 Apple_82:36:3a → CiscoLinksys_82:b2:55 EAPOL 159 Key (Message 4 of 4)
```

These four messages let both sides prove they know the password and agree on fresh encryption keys, without ever sending the password itself. The weakness: an attacker within radio range can **capture this handshake** and then guess passwords **offline** on their own hardware, as fast as it allows — no need to stay near the network. A short or common password like `clinic2024` falls quickly (Password Attacks, course 14); a long random passphrase does not. That is the whole case for a strong Wi-Fi password.

## 16. WPA3 and SAE

**WPA3-Personal** closes the offline-guessing hole with a new handshake, **SAE** (Simultaneous Authentication of Equals, a "dragonfly" key exchange). With SAE, each password guess requires a fresh exchange with the **real** AP, so an attacker cannot capture one handshake and grind through millions of guesses at home — online guessing is slow and detectable. WPA3 also requires **Protected Management Frames**, which stop the forged "disconnect" frames attackers used to knock devices off a network, and **Wi-Fi Enhanced Open (OWE)** gives open networks encryption without a password (though it still does not prove the AP is genuine). Use WPA3 where devices support it, and WPA2/WPA3 mixed mode while older devices remain.

## 17. Enterprise Wi-Fi and 802.1X

The handshakes above are **Personal (PSK)** mode: everyone shares one Wi-Fi password. **Enterprise** mode (**802.1X**) instead gives each user their own login or certificate, checked by a **RADIUS** server; the four-way handshake still sets up encryption, but only after the user authenticates individually (carried in **EAP** messages). The payoffs are large: when someone leaves, you disable one account instead of changing a shared password; and because the device **verifies the RADIUS server's certificate**, a fake AP cannot impersonate the network — the defining defence against an evil twin of a company network. Universities and companies use 802.1X; it is worth it above a handful of users.

## 18. Wi-Fi Threats in Short

Because SSIDs are just names, anyone can broadcast a network with the **same name** as a real one. An **evil twin** is an attacker's AP copying a legitimate SSID, often with a stronger signal, so devices join it — especially devices set to rejoin an open network automatically; the attacker becomes the victim's gateway and DNS, a man in the middle, sometimes with a fake captive portal ("log in with your email to use the Wi-Fi") that simply harvests credentials. A **rogue AP** is an unauthorised access point plugged into a company's wired network, often by a well-meaning employee, bypassing the perimeter entirely. Defences: avoid open networks and forget them after use; use a VPN and HTTPS; for companies, **WPA2/WPA3-Enterprise with certificate checking** (topic 17); and **wireless intrusion detection (WIDS)** to spot unknown APs. Hands-on Wi-Fi attacks are taught in Wireless Security (course 15), in a lab.

## 19. The Project: Writing the Scope

The rest of this lesson is a small, complete assessment you can run on **your own** network — the kind of one-page review a security person gives a small business. It answers four questions: what is on the network, how traffic leaves it, what is exposed, and what to fix first. Start, as every professional engagement does, by writing the **scope**:

```text
Scope:     My home network 10.66.0.0/24 and my own lab machines
Out:       Other people's devices; the ISP's network; any internet host
Allowed:   Passive listing, my own captures, port checks on my own devices
Date:      10 Dec 2026
```

Everything you do must fit inside that scope (Section 1: stay in the agreed range). Testing a neighbour's device "just to see" is unauthorised, however harmless it feels.

## 20. Discovering Hosts

First, **what is on the network?** A ping/ARP sweep lists the live hosts without touching their services — here, run from `kali` across the LAN:

```console
dara@kali:~$ sudo nmap -sn 10.66.0.0/24
Starting Nmap 7.991 ( https://nmap.org ) at 2026-12-10 16:17 +0000
Nmap scan report for 10.66.0.1
Host is up (0.000050s latency).
MAC Address: 6E:15:83:25:07:F6 (Unknown)
Nmap scan report for cs-net-gw.cs-net-lan (10.66.0.20)
Host is up (0.000023s latency).
MAC Address: 02:66:00:00:00:20 (Unknown)
Nmap scan report for cs-net-1.cs-net-lan (10.66.0.21)
Host is up (0.000017s latency).
MAC Address: 02:66:00:00:00:21 (Unknown)
Nmap scan report for cs-net-mail.cs-net-lan (10.66.0.25)
Host is up (0.000016s latency).
MAC Address: 02:66:00:00:00:25 (Unknown)
Nmap scan report for cs-net-dns.cs-net-lan (10.66.0.53)
Host is up (0.000061s latency).
MAC Address: 02:66:00:00:00:53 (Unknown)
Nmap scan report for kali (10.66.0.10)
Host is up.
Nmap done: 256 IP addresses (6 hosts up) scanned in 2.42 seconds
```

Each line is a device: the gateway, the servers, your own machine. Match every one to something you own; **an address you cannot explain is itself a finding** (an unknown device, or in this listing the bridge host `10.66.0.1`). On your own network, the router's "connected devices" page is an easy cross-check that stays in scope.

## 21. Identifying Services

Next, **what is each host running?** Service and version detection connects to the open ports and reads their banners:

```console
dara@kali:~$ sudo nmap -sV -Pn -p 53,1025,8025 10.66.0.53 10.66.0.25
Starting Nmap 7.991 ( https://nmap.org ) at 2026-12-10 16:17 +0000
Nmap scan report for cs-net-dns.cs-net-lan (10.66.0.53)
Host is up (0.000024s latency).

PORT     STATE  SERVICE     VERSION
53/tcp   open   domain      NLnet Labs NSD
1025/tcp closed NFS-or-IIS
8025/tcp closed ca-audit-da
MAC Address: 02:66:00:00:00:53 (Unknown)

Nmap scan report for cs-net-mail.cs-net-lan (10.66.0.25)
Host is up (0.0000050s latency).

PORT     STATE  SERVICE VERSION
53/tcp   closed domain
1025/tcp open   smtp
8025/tcp open   http    Golang net/http server (Go-IPFS json-rpc or InfluxDB API)
```

Now the map has detail: a DNS server on 53, a mail server speaking SMTP on its port and a web interface on another. Two cautions this output itself teaches. First, **version detection guesses** — it names a service from fingerprints and can be wrong, so confirm before acting on it. Second, scanning is **noisy and intrusive**: it opens real connections, can disturb fragile devices, and is logged — which is exactly why it must stay inside the agreed scope.

## 22. Capturing and Analysing Traffic

Then, **what can be seen on the wire?** A short capture confirms what travels in clear. Capturing DNS on the LAN while a name is looked up, then reading it back:

```console
dara@kali:~$ tshark -r /tmp/dns.pcap -Y dns -T fields -e ip.src -e dns.flags.response -e dns.qry.name -e dns.a 2>/dev/null
10.66.0.10	False	www.acme.example
10.66.0.53	True	www.acme.example	10.66.0.21
```

The query and its answer are plain text — anyone capturing on the LAN sees every name looked up, unless DNS-over-HTTPS or -TLS is in use. Note what an observer could and could not read, so the report can say it plainly:

| Traffic             | Visible to someone capturing on the LAN?                   |
| ------------------- | ---------------------------------------------------------- |
| Plain HTTP request  | Yes, every word (Section 4)                                |
| DNS lookups         | Yes — the name of every site, unless DoH/DoT               |
| HTTPS pages         | Content no; the site name (SNI), addresses, and timing yes |
| SSH or a VPN tunnel | Encrypted; only that a connection exists                   |

Capture **only your own traffic**, and delete the capture files when done — they hold secrets (Section 4).

## 23. Writing the Report

Finally, write it up: clear, honest, and **ranked**. A good short report fits on a page:

```text
NETWORK ASSESSMENT — Home network (10.66.0.0/24)            10 Dec 2026
Scope: my own laptop, lab machines, and home router. No other devices tested.

Summary: 2 high, 2 medium, 1 low. Most urgent: WPS and UPnP on the router.

#  Finding                                  Risk    Evidence                     Fix
1  WPS enabled on router                    High    Router Wi-Fi page            Turn WPS off
2  UPnP on; 1 port opened by a device       High    Router UPnP table: TCP 32400 Turn UPnP off; remove it
3  Web server on port 80 without HTTPS       Medium  nmap -sV; curl -sI          Add TLS or bind to loopback
4  SSH open to the whole LAN                 Medium  nmap: 0.0.0.0:22            Allow SSH from admin IP only
5  DNS lookups unencrypted                   Low     capture on port 53          Enable DoH/DoT

Already good: WPA3 on staff Wi-Fi; database bound to loopback; default-deny firewall with IPv6 rules.
```

Rank by risk (likelihood × impact), most urgent first; give **evidence** for every finding (the command and its output, or the settings page); make each fix concrete; and **include what is already good**, which shows the review was fair and complete. Protect the report — it is a map of your weaknesses — and when the fixes are done, re-run the checks and add a short **re-test** line. That loop, scope to re-test, is the whole method of a professional assessment, and the foundation the rest of this program builds on.

---

## Common Mistakes

**1. Default allow, or general rules above specific ones.** Use default deny, and put the specific rule first — the first match wins.

**2. Forgetting IPv6 and outbound traffic.** Rules must cover both IP versions and both directions; egress filtering stops most malware calling home.

**3. Believing the firewall is enough.** It cannot stop attacks through an allowed port, from an already-infected inside host, or with stolen credentials. Layer defences.

**4. Thinking a VPN makes you anonymous, or trusting any free one.** It moves trust to the provider; logins and cookies still identify you. Tunnel IPv6 and DNS too.

**5. A weak Wi-Fi password, or trusting a network by its name.** A captured WPA2 handshake is guessed offline; anyone can copy an SSID. Use a long passphrase, WPA3, and verify enterprise networks by certificate.

**6. Testing outside your scope, or keeping captures and reports lying around.** Write the scope first and stay in it; store captures and the report privately and delete captures when done.

## Summary

| Idea            | Remember                                                                                              |
| --------------- | ----------------------------------------------------------------------------------------------------- |
| Firewall        | Allows or blocks by rules; default deny; drop (silent) vs reject (error)                              |
| Stateful        | Remembers connections; replies allowed automatically; NEW/ESTABLISHED/INVALID                         |
| nftables / ufw  | The Linux firewall language, and a friendly front end over it; both cover IPv6                        |
| Zones / testing | Separate by trust; filter between; egress too; test with `nmap` (open/closed/filtered)                |
| Tunnel / VPN    | A whole packet inside another; WireGuard (keys), IPsec, SSH `-L`/`-D`/`-R`; patch and MFA gateways    |
| Pivoting        | Relay through a controlled host; defenders watch egress and connection patterns                       |
| Wi-Fi           | Radio is shared → privacy is encryption; WPA2 handshake guessed offline; WPA3 SAE, 802.1X, evil twins |
| Assessment      | Scope → discover hosts → identify services → capture → ranked report with evidence; re-test           |

## Check Your Understanding

1. Why does a stateful firewall not need a rule for reply packets?
2. In an `nmap` scan, what is the difference between a *closed* port and a *filtered* one, and what does each tell you about the firewall?
3. What does `AllowedIPs = 0.0.0.0/0, ::/0` mean in a WireGuard configuration?
4. How does an SSH local forward let a machine reach a service it has no route to?
5. Why is a weak WPA2-Personal password dangerous even if the attacker never joins the network?
6. Why do you write the scope before doing anything else in an assessment?

**Answers**

1. It records each allowed connection in a state table and automatically allows packets belonging to it (ESTABLISHED/RELATED), so replies come back without a separate rule.
2. *Closed* means an answer came back (a reset): the firewall allowed the probe but nothing is listening. *Filtered* means silence: the firewall dropped the probe. Closed shows the port is reachable but unused; filtered shows a firewall is actively blocking it.
3. Send all IPv4 and all IPv6 traffic through the tunnel — a full tunnel.
4. The forward opens a local port that carries the connection through the SSH server, which does have a route; the SSH server makes the final hop on the client's behalf.
5. An attacker in radio range can capture the four-way handshake when a device joins and then guess the password offline, as fast as their hardware allows, without ever joining the network.
6. To define exactly which networks, devices, and actions are allowed, so the work stays legal and focused — as a professional engagement would.

## Practice

On your **own** network and lab (with console access to anything you firewall):

1. Write a default-deny host firewall that allows SSH only from your admin subnet and HTTPS to everyone, with `nftables` or `ufw`. Scan it from another machine and confirm you see *open*, *closed*, and *filtered*.
2. Open an SSH local forward to reach a service that listens only on a server's loopback, and confirm you can use it through the tunnel.
3. Run the full assessment on your own home network: write the scope, discover the hosts, identify their services, capture one DNS lookup, and write the one-page ranked report. Fix one finding and re-test it.

### A Worked Example

1. With the rules in topics 3–4 in place and a service on 443, a scan shows `443 open`, `22 closed` (allowed but nothing listening), and an un-allowed port `filtered`.
2. `ssh -L 9080:127.0.0.1:80 you@server` then `curl http://127.0.0.1:9080` returns the server's loopback-only page, although its port 80 is not reachable from the network.
3. The report in topic 23 is a complete example: five findings ranked from WPS and UPnP (high) to unencrypted DNS (low), each with evidence and a fix, plus the good practices already in place. After turning off WPS and UPnP, a re-test shows the router's UPnP table empty and WPS disabled; the report gains a "Fixed and re-tested" line.
