---
title: "Linux for Security — Section 13: Practical Project: A Hardened Web Server"
videos:
  1: Planning, Installing, and Hardening
  2: Verifying From the Outside, and What's Next
---

<!-- 1.1 -->
<!-- layout: title -->

# Project: A Hardened Web Server

## Video 1 · Planning, Installing, and Hardening

Linux for Security · Section 13

In this video, you will:

- Set six security goals before building
- Install and run nginx
- Apply the hardening checklist

**Use only machines you own. Snapshot before you start.**

---

<!-- 1.2 -->

# The goal: decide "secure enough" first

The finished server must:

1. **Serve a web page** on port 80.
2. **Admin only by SSH key**, no passwords, no root.
3. **Block everything else** with a firewall.
4. **Ban brute force** automatically.
5. **Reveal little** about its software.
6. **Stay patched** automatically.

Professionals plan the goals, build to them, then **prove** each one.

---

<!-- 1.3 -->

# Installing nginx

```console
dara@ubuntu:~$ sudo apt install nginx
dara@ubuntu:~$ echo "<h1>Hardened by dara</h1>" | sudo tee /var/www/html/index.html
dara@ubuntu:~$ sudo ss -tlnp | grep nginx
LISTEN 0  511  0.0.0.0:80  0.0.0.0:*  users:(("nginx",pid=1734,fd=6))
```

- nginx = a web server **service** (lesson 6), installed with `apt` (lesson 7).
- **`sudo tee`** writes a root-owned file (`sudo` doesn't apply to `>`).
- Listening on **`0.0.0.0:80`**: reachable from the network.

---

<!-- 1.4 -->

# Applying the checklist

```console
dara@ubuntu:~$ sudo apt install unattended-upgrades fail2ban
dara@ubuntu:~$ sudo ufw default deny incoming
dara@ubuntu:~$ sudo ufw allow OpenSSH
dara@ubuntu:~$ sudo ufw allow 'Nginx HTTP'
dara@ubuntu:~$ sudo ufw enable
```

- **Patch** automatically · **fail2ban** on SSH · **firewall**: SSH + web only.
- **SSH:** keys only, `PermitRootLogin no`, `PasswordAuthentication no` (lesson 11).
- **Remove** services the web server doesn't need.

---

<!-- 1.5 -->

# Reveal less: server_tokens off

In `/etc/nginx/nginx.conf`, inside `http { … }`:

```text
server_tokens off;
```

```console
dara@ubuntu:~$ sudo nginx -t
nginx: configuration file /etc/nginx/nginx.conf test is successful
dara@ubuntu:~$ sudo systemctl reload nginx
```

Hides nginx's **exact version** (which attackers look up for known bugs). **`nginx -t`** checks the config *before* applying, a typo can't take the site down.

---

<!-- 1.6 -->
<!-- layout: recap -->

# Recap: plan, install, harden

- Write the **six goals** first.
- **nginx** installed, page in place, listening on port 80.
- Checklist applied: patching, SSH keys only, **ufw** default deny, **fail2ban**, removed extras.
- **`server_tokens off`**, tested with `nginx -t`.

**Next video:** prove it, from the outside.

---

<!-- 2.1 -->
<!-- layout: title -->

# Project: A Hardened Web Server

## Video 2 · Verifying From the Outside, and What's Next

Linux for Security · Section 13

In this video, you will:

- Test the server the way an attacker sees it
- Check every goal
- See where the program goes next

---

<!-- 2.2 -->

# Verify from the outside

From your laptop, against your own VM:

```console
dara@laptop:~$ curl -I http://10.0.2.15
HTTP/1.1 200 OK
Server: nginx
dara@laptop:~$ ssh -o PubkeyAuthentication=no dara@10.0.2.15
dara@10.0.2.15: Permission denied (publickey).
dara@laptop:~$ ssh root@10.0.2.15
root@10.0.2.15: Permission denied (publickey).
```

Site works, **no version** in `Server:`; passwords and root **refused**. Only keys get in.

---

<!-- 2.3 -->
<!-- layout: table -->

# Every goal, proven

| Goal | Proof |
|---|---|
| Serve a page | `curl -I` → `200 OK` |
| SSH key only | password and root logins refused |
| Block the rest | `ufw status`: 2 rules; other ports time out |
| Ban brute force | `fail2ban-client status sshd` |
| Reveal little | `Server: nginx`, no version |
| Stay patched | unattended-upgrades enabled |

**Outside tests show what an attacker would really find.**

---

<!-- 2.4 -->

# What you built, and what's next

You built and hardened a real web server using **every lesson** in this course. Write it up: your first **portfolio** piece.

Next in the program:

- **Networking (04):** what's under ports, addresses, firewalls.
- **Scripting (06) / Python (07):** automate this build.
- **Home Lab (08):** attack your own hardening, legally.
- **Endpoint Hardening (24) / SOC (26):** go professional.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: you finished Linux for Security

- From **never using a shell** to **building, hardening, and verifying** a real server.
- Plan goals → build → harden → **prove from outside**.
- Write it up as a portfolio piece.
- This is the ground the rest of the program stands on.

**Next course:** Networking for Security.
