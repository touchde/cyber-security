---
title: "Linux for Security — Section 9: Networking Commands"
videos:
  1: Your Address, Reachability, and Connections
  2: DNS, Web Servers, and a Troubleshooting Checklist
---

<!-- 1.1 -->
<!-- layout: title -->

# Networking Commands

## Video 1 · Your Address, Reachability, and Connections

Linux for Security · Section 9

In this video, you will learn:

- Your machine's network identity: `ip`
- Testing reachability: `ping`
- Open connections: `ss`

**Only test your own VM, or sites made for testing such as example.com.**

---

<!-- 1.2 -->

# Your network identity: ip

```console
dara@ubuntu:~$ ip a
1: lo: ...
    inet 127.0.0.1/8 scope host lo
2: enp0s3: ...
    link/ether 08:00:27:4e:66:a1
    inet 10.0.2.15/24 ... enp0s3
```

- **`lo`** = loopback, `127.0.0.1` = this machine itself.
- **`inet 10.0.2.15`** = this machine's IP address. **`link/ether`** = its MAC address.
- **`ip route`** shows the **default gateway**, the way out.

An attacker's first command after getting in: *which network am I on?*

---

<!-- 1.3 -->

# Reachability: ping

```console
dara@ubuntu:~$ ping -c 3 example.com
64 bytes from 104.20.23.154: icmp_seq=1 ttl=55 time=35.0 ms
3 packets transmitted, 3 received, 0% packet loss
```

Replies → reachable; `time=` → round-trip in milliseconds.

- **No reply ≠ down:** many servers and firewalls ignore ping on purpose.
- Ping sweeps are the first step of network discovery, so only ping what you may test.

---

<!-- 1.4 -->

# Open connections: ss

```console
dara@ubuntu:~$ ss -tnp
ESTAB  10.0.2.15:22     10.0.2.2:51544      sshd
ESTAB  10.0.2.15:43210  104.20.23.154:443   firefox
```

- **`ss -tlnp`** (lesson 6) = what is **listening**.
- **`ss -tnp`** = who is **connected**: local, peer, program.

During an incident, ask of every line: *should this program be talking to that address?* Malware calling home shows up here.

---

<!-- 1.5 -->
<!-- layout: recap -->

# Recap: identity, reach, connections

- **`ip a`** shows your IP and MAC; **`ip route`** shows the gateway.
- **`ping`** tests reachability, but no reply does not mean down.
- **`ss -tnp`** shows established connections; with `ss -tlnp`, you see open doors and who uses them.

**Next video:** DNS, web servers, and a troubleshooting checklist.

---

<!-- 2.1 -->
<!-- layout: title -->

# Networking Commands

## Video 2 · DNS, Web Servers, and a Troubleshooting Checklist

Linux for Security · Section 9

In this video, you will learn:

- Looking up names: `host` and `dig`
- Talking to web servers: `curl` and `wget`
- A checklist from inside to outside

---

<!-- 2.2 -->

# Looking up names: host and dig

**DNS** turns names into IP addresses (Networking course).

```console
dara@ubuntu:~$ host example.com
example.com has address 172.66.147.243
dara@ubuntu:~$ dig +noall +answer example.com A
example.com.    209    IN    A    104.20.23.154
```

- **`host`** = short answer · **`dig`** = precise answer (name, cache time, record type, address).

Defenders look up suspicious domains; attackers use DNS for **reconnaissance** (OSINT course).

---

<!-- 2.3 -->

# Talking to web servers: curl and wget

```console
dara@ubuntu:~$ curl -I https://example.com
HTTP/2 200
content-type: text/html; charset=utf-8
server: cloudflare
```

- **`HTTP/2 200`** = status OK (404 = not found). **`server:`** = what serves the site.
- **`wget URL`** downloads a file.

A `server` header that reveals exact versions helps attackers. On hacked machines, attackers often used `curl`/`wget` to fetch their tools.

---

<!-- 2.4 -->
<!-- layout: table -->

# Troubleshooting checklist

| Question | Command |
|---|---|
| Do I have an address? | `ip a` |
| Do I have a way out? | `ip route` |
| Can I reach anything? | `ping -c 3 …` |
| Do names resolve? | `dig` / `host` |
| Does the service answer? | `curl -I …` |
| What is open and connected? | `ss -tlnp`, `ss -tnp` |

Inside to outside finds the problem, and shows the machine's **exposure**.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: DNS, web, checklist

- **`host`** / **`dig`** ask DNS for a name's addresses.
- **`curl -I`** shows a web server's status and headers; **`wget`** downloads.
- The checklist (address → route → reach → names → service → connections) finds problems and exposure.

**Next lesson:** where the system records what happened, logs and the journal.
