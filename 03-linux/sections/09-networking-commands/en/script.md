# Section 9: Networking Commands — Video Scripts

Two videos, about 9 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher runs the commands live in the Ubuntu VM, against the VM itself and `example.com` only.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Your Address, Reachability, and Connections | 1.1–1.5 | about 4.5 min |
| 2 | DNS, Web Servers, and a Troubleshooting Checklist | 2.1–2.5 | about 4.5 min |

---

## Video 1 — Your Address, Reachability, and Connections

### 1.1 — Title

**Show:** slide 1.1

**Say:** This lesson is the network seen from the Linux command line. You don't need to understand networking deeply yet; the Networking course explains it. Here you learn the commands that let you look, the same commands defenders and attackers both use first. One rule: only point these at your own VM, or at sites built for testing, like example.com.

**Time:** about 0:30

### 1.2 — Your network identity: ip

**Show:** slide 1.2

**Do:** Run `ip a`, then `ip route`.

**Say:** Every machine on a network has an IP address, a number that identifies it, like a postal address. The command ip a shows your network interfaces and their addresses. lo is the loopback interface, 127.0.0.1, which always means this machine itself. enp0s3 is the real network card, and its inet line, 10.0.2.15, is this machine's IP address. link/ether is the MAC address, the hardware address of the card. And ip route shows where traffic goes, including the default gateway, the router to the rest of the internet. Knowing your own identity is step one: a defender records it, and an attacker who gets in runs ip a right away to learn which network they're on. You may see ifconfig in old guides; ip is the modern replacement.

**Time:** about 0:55

### 1.3 — Reachability: ping

**Show:** slide 1.3

**Do:** Run `ping -c 3 example.com`.

**Say:** The simplest network test is ping. It sends small messages to another machine and waits for replies, telling you whether it's reachable and how long the round trip takes. Dash-c 3 sends three. Here, three replies came back, zero percent packet loss, and each round trip took about 35 to 39 milliseconds, so example.com is reachable. Ping also showed the IP address the name turned into. Two cautions. No reply doesn't always mean a machine is down: many servers and firewalls deliberately ignore ping. And ping is behind the first step of network discovery, sweeping addresses to see what answers, which is exactly why you only ping machines you're allowed to test.

**Time:** about 0:50

### 1.4 — Open connections: ss

**Show:** slide 1.4

**Do:** Run `ss -tnp`.

**Say:** In lesson 6 you used ss dash-t-l-n-p to see which services are listening. Drop the l, and ss shows established connections, the conversations happening right now. Each line shows your local address and port, the peer, the other machine and its port, and the program. Here, someone at 10.0.2.2 is connected to SSH on port 22, and Firefox is talking to a web server on port 443, HTTPS. This is a core investigation command. A compromised machine often has a connection it shouldn't: malware calling home to an attacker's server, or an attacker on a backdoor. An incident responder asks of every line: what program is this, and should it be talking to that address? With the listening view from lesson 6, you see both halves: which doors are open, and who's walking through them.

**Time:** about 0:55

### 1.5 — Recap

**Show:** slide 1.5

**Say:** So: ip a shows your IP and MAC addresses, and ip route shows the gateway. ping tests reachability, though no reply doesn't mean down. And ss dash-t-n-p shows established connections. Next, how names become addresses, how to talk to a web server, and a checklist that pulls it together.

**Time:** about 0:25

---

## Video 2 — DNS, Web Servers, and a Troubleshooting Checklist

### 2.1 — Title

**Show:** slide 2.1

**Say:** In this video: asking DNS questions with host and dig, talking to web servers directly with curl and wget, and a simple checklist that works from inside your machine outward.

**Time:** about 0:20

### 2.2 — Looking up names: host and dig

**Show:** slide 2.2

**Do:** Run `host example.com`, then `dig +noall +answer example.com A`.

**Say:** People use names like example.com; computers use IP addresses. The system that turns one into the other is DNS, the Domain Name System, which the Networking course teaches fully. host gives a short answer: example.com has these addresses. dig gives a fuller, more precise answer, and it's what professionals prefer: each line is a record, with the name, how long it may be cached, here 209 seconds, the record type, A for an IPv4 address, and the address itself. DNS matters a great deal in security. Defenders look up suspicious domains seen in logs, and attackers use DNS for reconnaissance, finding a target's servers and subdomains, which the OSINT course covers.

**Time:** about 0:50

### 2.3 — Talking to web servers: curl and wget

**Show:** slide 2.3

**Do:** Run `curl -I https://example.com`.

**Say:** Web traffic is the most common traffic of all, and two commands let you talk to a web server without a browser. curl sends a request and shows the response, and dash-I asks only for the headers, the information the server sends about its response. HTTP/2 200 is the status code: 200 means OK, while 404 would mean not found. The server header says what's serving the site, here Cloudflare. wget is similar but built for downloading files. Both are security tools. A defender uses curl dash-I to check whether a server reveals too much, like exact software versions an attacker could look up. A web tester uses curl to send exactly the requests they want. And on a hacked machine, investigators often find the attacker used curl or wget to download their tools. One reminder from lesson 7: never pipe a download straight into a shell.

**Time:** about 0:55

### 2.4 — Troubleshooting checklist

**Show:** slide 2.4

**Say:** These commands combine into a simple checklist, working from your own machine outward. Do I have an address? ip a. Do I have a way out? ip route, look for the default gateway. Can I reach anything? ping. Do names resolve? dig or host. Does the service answer? curl dash-I. And what's open and connected? ss dash-t-l-n-p and ss dash-t-n-p. Working from inside to outside usually tells you exactly where a problem is. Read with a security eye, the same checklist shows a machine's exposure: what it can reach, what can reach it, and what it's talking to right now. That's what an attacker gathers right after getting in, and what a defender checks first when something looks wrong.

**Time:** about 0:50

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: host and dig ask DNS for a name's addresses. curl dash-I shows a web server's status and headers, and wget downloads. And the checklist, address, route, reach, names, service, connections, finds problems and shows exposure. Next lesson, we look at where the system writes down what happened: logs and the systemd journal.

**Time:** about 0:25
