# Section 9: Networking Commands

> Covers chapter 9 in the [outline](../../../planning/outline.md).

## What You Will Learn

- Your machine's network identity, with `ip`.
- Testing reachability with `ping`.
- Seeing open connections with `ss`.
- Looking up names with `dig` and `host`.
- Talking to web servers with `curl` and `wget`.
- A simple networking troubleshooting checklist.

## Before You Start

You need lessons 3–8, especially lesson 6 (where you first met `ss`) and lesson 8 (pipes). This lesson is the network seen from the Linux command line. You do not need to understand networking deeply yet; IP addresses, ports, and DNS are taught properly in the Networking course (04). Here you learn the commands that let you *look*, the same commands defenders and attackers both use first. Only point these at your own VM, or at public sites built for testing (such as `example.com`); scanning or probing other people's machines is not allowed.

---

## 1. Your Machine's Network Identity: ip

Every machine on a network has an **IP address**, a number that identifies it, much like a postal address (studied in depth in the Networking course). The command **`ip address`** (shortened to **`ip a`**) shows your machine's network interfaces and their addresses:

```console
dara@ubuntu:~$ ip a
1: lo: <LOOPBACK,UP> mtu 65536
    inet 127.0.0.1/8 scope host lo
2: enp0s3: <BROADCAST,MULTICAST,UP> mtu 1500
    link/ether 08:00:27:4e:66:a1
    inet 10.0.2.15/24 brd 10.0.2.255 scope global enp0s3
```

Read the important parts:

- **`lo`** is the **loopback** interface, `127.0.0.1`, which always means "this machine itself" (you met it in lesson 6).
- **`enp0s3`** is the real network card. Its **`inet 10.0.2.15`** is this machine's IP address on the network.
- **`link/ether 08:00:27:...`** is the **MAC address**, the hardware address of the network card.

A related command, **`ip route`**, shows where traffic goes, including the **default gateway** (the router that leads to the rest of the internet). Knowing your own identity is step one of any network work: a defender records it, and an attacker who gains access runs `ip a` immediately to learn which network the machine is on and what else might be reachable. (Older guides use `ifconfig`; `ip` is its modern replacement.)

## 2. Testing Reachability: ping

The simplest network test is **`ping`**: it sends small messages to another machine and waits for replies, telling you whether that machine is reachable and how long the round trip takes. Use `-c` to send a set number, or it runs until you press `Ctrl+C`:

```console
dara@ubuntu:~$ ping -c 3 example.com
64 bytes from 104.20.23.154: icmp_seq=1 ttl=55 time=35.0 ms
64 bytes from 104.20.23.154: icmp_seq=2 ttl=55 time=38.8 ms
64 bytes from 104.20.23.154: icmp_seq=3 ttl=55 time=38.0 ms

--- example.com ping statistics ---
3 packets transmitted, 3 received, 0% packet loss
```

Three replies came back, `0% packet loss`, and each round trip took about 35–39 **milliseconds** (`time=`). So `example.com` is reachable. Notice `ping` also showed the IP address (`104.20.23.154`) that the name turned into (topic 4).

Two cautions make `ping` a good teacher about networks. First, **no reply does not always mean the machine is down**: many servers and firewalls deliberately ignore ping requests. Second, `ping` is the tool behind the first step of network discovery: sweeping a range of addresses to see which machines answer. That is exactly why defenders often block ping from the internet, and why you must only ping machines you are allowed to test.

## 3. What Connections Are Open: ss

In lesson 6 you used `ss -tlnp` to see which services were **listening**. The same tool shows **active connections**, current conversations between your machine and others. Drop the `l` (listening) to see established connections:

```console
dara@ubuntu:~$ ss -tnp
State   Local Address:Port    Peer Address:Port    Process
ESTAB   10.0.2.15:22          10.0.2.2:51544       sshd
ESTAB   10.0.2.15:43210       104.20.23.154:443    firefox
```

Each line is one conversation: your **local** address and port, the **peer** (the other machine) and its port, and the program. Here, someone is connected to SSH (port 22) from `10.0.2.2`, and Firefox is talking to a web server on port 443 (HTTPS).

This is a core investigation command. A compromised machine often has a connection it should not: malware "calling home" to an attacker's server, or an attacker connected over a **backdoor**. An incident responder runs `ss -tnp` and asks of every connection: *what program is this, and should it be talking to that address?* Combined with `ss -tlnp` from lesson 6 (what is listening), you have both halves: what doors are open, and who is walking through them.

## 4. Looking Up Names: dig and host

People use names like `example.com`; computers use IP addresses. The system that turns one into the other is **DNS** (the Domain Name System, taught fully in the Networking course). Two commands ask DNS questions. **`host`** gives a short answer:

```console
dara@ubuntu:~$ host example.com
example.com has address 172.66.147.243
example.com has address 104.20.23.154
example.com has IPv6 address 2606:4700:10::6814:179a
```

**`dig`** gives a fuller, more precise answer, and is the tool professionals prefer. With `+short`-style options it can be very compact; here it shows the **A records** (IPv4 addresses) for the name:

```console
dara@ubuntu:~$ dig +noall +answer example.com A
example.com.    209    IN    A    104.20.23.154
example.com.    209    IN    A    172.66.147.243
```

Each line is a **record**: the name, how long it may be cached (`209` seconds), and the address. A name can have several addresses, as here.

DNS matters a great deal in security. Defenders look up suspicious domains seen in logs. Attackers use DNS for **reconnaissance**, finding a target's servers and subdomains (the OSINT course). And because nearly everything starts with a DNS lookup, attackers also abuse DNS to hide traffic or redirect victims. Being able to ask DNS a question from the command line is a basic skill for both sides.

## 5. Talking to Web Servers: curl and wget

Web traffic is the most common traffic of all, and two commands let you talk to web servers directly, without a browser. **`curl`** sends a request and shows the response. The `-I` flag asks only for the **headers**, the information the server sends about its response:

```console
dara@ubuntu:~$ curl -I https://example.com
HTTP/2 200
date: Fri, 27 Nov 2026 06:58:29 GMT
content-type: text/html; charset=utf-8
server: cloudflare
last-modified: Wed, 25 Nov 2026 23:44:53 GMT
```

- **`HTTP/2 200`** is the **status code**: `200` means "OK, here it is" (`404` would mean "not found").
- **`server: cloudflare`** says what is serving the site.
- The other headers describe the content and dates.

**`wget`** is similar but built for **downloading** files: `wget https://example.com/file.zip` saves the file to the current directory.

Both are essential security tools. A defender uses `curl -I` to check how a web server is configured, for example whether it reveals too much about its software in the `server` header (information an attacker uses). A web-application tester uses `curl` to send exactly the requests they want (the Web Application Security course builds on this). And on a compromised machine, investigators often find that the attacker used `curl` or `wget` to download their tools, so these commands in a shell history or log are a clue. One warning repeats from lesson 7: never pipe something you downloaded straight into a shell.

## 6. A Networking Troubleshooting Checklist

These commands combine into a simple checklist for when "the network is not working", or for quickly understanding a machine's network position. Work from your own machine outward:

| Question | Command | Look for |
|---|---|---|
| Do I have an address? | `ip a` | An `inet` address on the real interface |
| Do I have a way out? | `ip route` | A `default via` gateway |
| Can I reach anything? | `ping -c 3 <gateway or site>` | Replies, low packet loss |
| Do names resolve? | `dig example.com` / `host example.com` | An address in the answer |
| Does the service answer? | `curl -I https://site` | A status line such as `200` |
| What is open and connected? | `ss -tlnp` and `ss -tnp` | Expected ports and peers only |

Working from inside to outside (address, route, reachability, names, service) usually tells you exactly where a problem is. The same checklist, read with a security eye, tells you a machine's **exposure**: what it can reach, what can reach it, and what it is currently talking to. That is the information an attacker gathers right after getting in, and the information a defender checks first when something looks wrong.

You can now see a Linux machine's network identity, test reachability, inspect connections, ask DNS questions, and talk to web servers, all from the command line. The Networking course will explain what is happening underneath. Next, we look at where the system writes down what happened: logs and the systemd journal.

---

## Common Mistakes

**1. Treating "no ping reply" as "the machine is down".** Many hosts and firewalls ignore ping on purpose. Try other tests (a service port with `curl`) before deciding.

**2. Using `ifconfig` and `netstat` from old guides.** On modern Linux, `ip` and `ss` replace them, and may be the only tools installed.

**3. Ignoring established connections.** `ss -tlnp` shows what is listening, but `ss -tnp` shows who is *connected*. A backdoor or malware calling home shows up there.

**4. Pinging or probing machines you do not own.** Network discovery against systems without permission is not allowed. Use your own VM and sites made for testing.

**5. Running a downloaded script directly.** `curl ... | bash` runs unknown code. Download, read, then decide.

## Summary

| Command | Does |
|---|---|
| `ip a` / `ip route` | Your interfaces and IP addresses / where traffic goes (default gateway) |
| `ping -c N host` | Reachability and round-trip time (no reply ≠ down) |
| `ss -tnp` | Established connections: local, peer, program |
| `ss -tlnp` | What is listening (lesson 6) |
| `host` / `dig` | Ask DNS: name → addresses (records) |
| `curl -I URL` / `wget URL` | See a web server's response headers / download a file |
| Checklist | Address → route → reach → names → service → connections |

## Check Your Understanding

1. In `ip a` output, what is `127.0.0.1`, and where do you find this machine's real IP address?
2. What does `ping` tell you, and why might a working server not reply to it?
3. What is the difference between `ss -tlnp` and `ss -tnp`?
4. What does DNS do, and what does `dig example.com A` ask for?
5. In `curl -I` output, what does `HTTP/2 200` mean, and why might a defender care about the `server` header?
6. Why is `ss -tnp` an important command during an incident?
7. List the troubleshooting checklist in order, from inside to outside.

**Answers**

1. `127.0.0.1` is the loopback address, meaning this machine itself. The real IP is on the `inet` line of the real network interface (for example `inet 10.0.2.15` on `enp0s3`).
2. Whether a machine is reachable and how long the round trip takes (and packet loss). A working server may not reply because it, or a firewall in front of it, deliberately ignores ping requests.
3. `ss -tlnp` shows services *listening* for connections; `ss -tnp` shows *established* connections (current conversations with other machines).
4. DNS turns names into IP addresses. `dig example.com A` asks for the A records, the IPv4 addresses, of `example.com`.
5. `200` is the status code for "OK". A defender cares about the `server` header because revealing exact software and versions gives an attacker information to look for known vulnerabilities.
6. Because it shows every current conversation and the program behind it, so unexpected connections, such as malware calling home or an attacker on a backdoor, stand out.
7. Address (`ip a`), route (`ip route`), reachability (`ping`), names (`dig`/`host`), service (`curl -I`), then open ports and connections (`ss -tlnp`, `ss -tnp`).

## Practice

In your VM (and only against your own VM or `example.com`):

1. Run `ip a` and write down your real interface name and IP address. Then run `ip route` and find the default gateway.
2. Run `ping -c 3 example.com`. How many replies, and roughly how long did each take? Then look up the same name with `host example.com` and `dig +noall +answer example.com A`.
3. Run `curl -I https://example.com` and note the status code and the `server` header. Finally run `ss -tnp` and explain one line of its output.

### A Worked Example

1. `ip a` shows `enp0s3` with `inet 10.0.2.15/24`; `ip route` shows `default via 10.0.2.2`, the gateway.
2. `ping -c 3 example.com` gets 3 replies at about 35–39 ms with 0% loss. `host` lists two IPv4 addresses and one IPv6 address; `dig` shows the same two A records with their cache time.
3. `curl -I` returns `HTTP/2 200` (OK) and `server: cloudflare`. In `ss -tnp`, a line like `ESTAB 10.0.2.15:22 10.0.2.2:51544 sshd` means someone at `10.0.2.2` is connected to this machine's SSH service (in this VM, that is the host computer).
