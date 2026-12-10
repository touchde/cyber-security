# Section 13: Practical Project: A Hardened Web Server

> Covers chapter 13 in the [outline](../../../planning/outline.md).

## What You Will Learn

- How to plan a small, real server build with security in mind.
- How to install and run a web server (nginx).
- How to apply the hardening checklist from lesson 12 to it.
- How to verify the result from the outside, the way an attacker sees it.
- What you built, and where the program goes next.

## Before You Start

This project uses every lesson in this course. You need your Ubuntu VM, a second machine you own to test from (your own computer is fine), and lesson 12's checklist. **Take a snapshot before you start**, and another when you finish. Everything here happens on machines you own. Commands are shown with the `dara@ubuntu:~$` prompt (the server) and `dara@laptop:~$` (your computer, testing from outside); addresses are from the practice VM.

---

## 1. The Goal

You will build what thousands of real servers are: a **Linux machine serving a website**. Then you will harden it, and prove it is hardened by testing it from outside. The finished server must:

- **Serve a web page** on port 80, reachable from your other machine.
- **Allow administration only over SSH with a key**, no passwords and no root login.
- **Block everything else** with a firewall.
- **Ban brute-force attempts** automatically.
- **Reveal as little as possible** about its software.
- **Stay patched** automatically.

Write these six goals down before you start; at the end, you will check each one. This is how professionals work: decide what "secure enough" means *first*, then build to it, then verify. Each goal maps to a lesson, and each will be tested, not assumed.

## 2. Installing a Web Server

A **web server** is a service (lesson 6) that answers web requests. One of the most widely used is **nginx**. Install it with the package manager (lesson 7):

```console
dara@ubuntu:~$ sudo apt update
dara@ubuntu:~$ sudo apt install nginx
dara@ubuntu:~$ systemctl status nginx
● nginx.service - A high performance web server and a reverse proxy server
     Loaded: loaded (/lib/systemd/system/nginx.service; enabled)
     Active: active (running)
```

nginx is now a running, enabled service. Put your own page in place of the default one, using lesson 4's tools. Web pages live in `/var/www/html`, which belongs to root, so use `sudo`:

```console
dara@ubuntu:~$ echo "<h1>Hardened by dara</h1>" | sudo tee /var/www/html/index.html
<h1>Hardened by dara</h1>
```

(`tee` writes its input to a file, and is a common way to write a root-owned file through a pipe, since `sudo` does not apply to `>`.) Check that nginx is listening (lesson 6):

```console
dara@ubuntu:~$ sudo ss -tlnp | grep nginx
LISTEN 0  511  0.0.0.0:80  0.0.0.0:*  users:(("nginx",pid=1734,fd=6))
```

nginx is listening on port 80 on all interfaces (`0.0.0.0`), so the site is reachable from the network. Goal one is in place; now the job is to make sure *only* the right things are reachable.

## 3. Applying the Hardening Checklist

Work through lesson 12's checklist, one step at a time, checking each as you go.

**Update and patch automatically:**

```console
dara@ubuntu:~$ sudo apt upgrade
dara@ubuntu:~$ sudo apt install unattended-upgrades
```

**Users and SSH** (lessons 5 and 11): confirm `getent group sudo` lists only you; set up key login from your laptop with `ssh-copy-id`; then in `/etc/ssh/sshd_config` set `PermitRootLogin no` and `PasswordAuthentication no`, restart SSH, and test key login in a second session before closing the first.

**Firewall** (lesson 12): allow SSH first, then the web server, then deny everything else:

```console
dara@ubuntu:~$ sudo ufw default deny incoming
dara@ubuntu:~$ sudo ufw allow OpenSSH
dara@ubuntu:~$ sudo ufw allow 'Nginx HTTP'
dara@ubuntu:~$ sudo ufw enable
Firewall is active and enabled on system startup
```

**Brute-force protection:**

```console
dara@ubuntu:~$ sudo apt install fail2ban
dara@ubuntu:~$ sudo systemctl enable --now fail2ban
```

**Reveal less.** By default nginx announces its exact version in every response, which helps attackers look up known vulnerabilities (lesson 9). Turn it off in `/etc/nginx/nginx.conf` by setting this line inside the `http { ... }` block:

```text
server_tokens off;
```

Then check the configuration is valid and reload nginx:

```console
dara@ubuntu:~$ sudo nginx -t
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
dara@ubuntu:~$ sudo systemctl reload nginx
```

`nginx -t` tests the configuration *before* applying it, a good habit for any service: a typo caught by the test cannot take the site down. Finally, **remove what you do not need** (lesson 12): list running services and disable anything the web server does not use.

## 4. Verifying From the Outside

Now test the server the way an attacker sees it: **from another machine**. Do these from your laptop, against your own VM's address.

**The website works:**

```console
dara@laptop:~$ curl -I http://10.0.2.15
HTTP/1.1 200 OK
Server: nginx
Content-Type: text/html
```

Status `200 OK`, and the `Server` header now says only `nginx`, **with no version number**, because of `server_tokens off`. Before the change, it said something like `nginx/1.24.0 (Ubuntu)`.

**Password login is refused:**

```console
dara@laptop:~$ ssh -o PubkeyAuthentication=no dara@10.0.2.15
dara@10.0.2.15: Permission denied (publickey).
```

Forcing a password attempt fails: only keys are accepted, so password guessing has nothing to guess.

**Root login is refused, key login works:**

```console
dara@laptop:~$ ssh root@10.0.2.15
root@10.0.2.15: Permission denied (publickey).
dara@laptop:~$ ssh dara@10.0.2.15
dara@ubuntu:~$
```

**Everything else is blocked.** On the server, the firewall shows exactly two ways in:

```console
dara@ubuntu:~$ sudo ufw status
Status: active
To                         Action      From
--                         ------      ----
OpenSSH                    ALLOW       Anywhere
Nginx HTTP                 ALLOW       Anywhere
```

And from the laptop, a connection to any other port (for example a database port, if one were running) simply times out. Testing from outside is the step people skip, and it is the one that matters most: it is the only test that shows what an attacker would actually find.

## 5. What You Built, and What Comes Next

Check the six goals from topic 1:

| Goal | How you met it | How you proved it |
|---|---|---|
| Serve a web page | nginx on port 80 | `curl -I` → `200 OK` |
| Admin only by SSH key | keys; `PasswordAuthentication no`; `PermitRootLogin no` | password and root logins refused |
| Block everything else | `ufw` default deny + 2 rules | `ufw status`; other ports time out |
| Ban brute force | fail2ban on SSH | `fail2ban-client status sshd` |
| Reveal little | `server_tokens off` | `Server: nginx`, no version |
| Stay patched | unattended-upgrades | enabled and configured |

Take your final snapshot. You have built and hardened a real web server, using **every lesson in this course**: the shell and file system, files and editors, users and permissions, services, packages, pipes, networking, logs, SSH, and hardening. This is genuinely the kind of work system administrators and security engineers do every day, and it is a perfect first item for the **portfolio** that Security Fundamentals recommended: write up your six goals, the commands, and the outside test results.

Where this leads in the program:

- **Networking (04)** explains what is really happening underneath ports, addresses, and firewalls.
- **Windows and Active Directory (05)** gives you the other big operating system.
- **Scripting (06) and Python (07)** let you automate this whole build so it can be repeated perfectly.
- **The Home Lab (08)** puts this server on a network with an attacker machine, so you can attack your own hardening (legally, in your own lab) and see which layers hold.
- **Endpoint Hardening (24)** and **Security Operations (25)** take hardening and log monitoring to a professional level.

You started this course having never used a Linux shell. You are finishing it having built, hardened, and verified a real server from the command line. That is a solid foundation, and it is the ground the rest of this program stands on.

---

## Common Mistakes

**1. Testing only from the server itself.** Inside tests can pass while something is still exposed. Always verify from another machine.

**2. Writing a root-owned file with `sudo echo ... > file`.** The `>` runs as your normal user, so it fails. Use `| sudo tee file`.

**3. Reloading a service without testing its configuration.** A typo can take the site down. Run `sudo nginx -t` (or the service's own check) first.

**4. Enabling the firewall without allowing SSH and the web server first.** You lose your connection, or the site disappears. Allow, then enable.

**5. Not writing it down.** Without your goals, commands, and test results recorded, you cannot repeat or prove the work. Write it up.

## Summary

| Step | Command / idea |
|---|---|
| Plan | Write down what "secure enough" means first (six goals) |
| Install | `sudo apt install nginx`; page in `/var/www/html` via `sudo tee` |
| Patch | `apt upgrade`; unattended-upgrades |
| SSH | keys only; `PermitRootLogin no`; `PasswordAuthentication no` |
| Firewall | `ufw` default deny; allow OpenSSH and Nginx HTTP; enable |
| Brute force | fail2ban |
| Reveal less | `server_tokens off`; test with `nginx -t`; reload |
| Verify | From outside: `curl -I`, refused password/root SSH, closed ports |

## Check Your Understanding

1. Why do you write down the security goals *before* building the server?
2. Why does `sudo echo "text" > /var/www/html/index.html` fail, and what works instead?
3. What does `server_tokens off` change, and why does that help security?
4. Why run `sudo nginx -t` before reloading nginx?
5. How do you prove from the outside that password login is disabled?
6. Why is testing from another machine more important than testing on the server itself?
7. Name three later courses this project prepares you for, and how.

**Answers**

1. So you know exactly what "secure enough" means, can build to it, and can check each goal at the end; security is planned and verified, not assumed.
2. Because the redirection `>` is done by your normal shell, not by `sudo`, so writing to the root-owned file is denied. Instead pipe into `sudo tee`: `echo "text" | sudo tee /var/www/html/index.html`.
3. nginx stops including its exact version in responses (the `Server` header shows only `nginx`). It helps because attackers use exact versions to look up known vulnerabilities.
4. To test the configuration for errors before applying it, so a typo cannot take the website down.
5. Try to log in while forcing password authentication (`ssh -o PubkeyAuthentication=no dara@<server>`); it should fail with `Permission denied (publickey)`.
6. Because attackers see the server from outside; a setting can look right on the server while something is still reachable, and only an outside test shows what is really exposed.
7. Any three: Networking (04) explains ports, addresses, and firewalls; Scripting (06) and Python (07) automate the build; the Home Lab (08) lets you attack your own hardened server legally; Endpoint Hardening (24) and Security Operations (25) take hardening and monitoring further; Windows (05) adds the other main OS.

## Practice

This lesson is the practice. Complete the project, then do one extension:

1. Build the hardened web server in topics 2–3, and verify every goal from your laptop as in topic 4. Record each command and its result.
2. **Extension:** from your laptop, make several deliberately wrong SSH login attempts with a made-up user (for example `ssh test@10.0.2.15` a few times). On the server, read the failures in `/var/log/auth.log` (lesson 10) and check whether fail2ban banned your laptop's address with `sudo fail2ban-client status sshd`. Unban yourself afterward with `sudo fail2ban-client set sshd unbanip <your-address>`.
3. Write a short project report (goals, steps, and outside test results) as the first item in your portfolio.

### A Worked Example

1. After the build, `curl -I http://10.0.2.15` from the laptop returns `HTTP/1.1 200 OK` and `Server: nginx`; `ssh -o PubkeyAuthentication=no dara@10.0.2.15` and `ssh root@10.0.2.15` both return `Permission denied (publickey)`; `ssh dara@10.0.2.15` logs in with the key; `ufw status` shows only OpenSSH and Nginx HTTP.
2. After five failed attempts as `test`, `auth.log` shows lines like `Invalid user test from 10.0.2.2`, and `fail2ban-client status sshd` lists `10.0.2.2` under `Banned IP list` (with default settings). `sudo fail2ban-client set sshd unbanip 10.0.2.2` removes the ban. This proves the detection-to-defense layer actually works.
3. A one-page report: the six goals in a table, the commands in order, and the outside-test output, is a strong, honest first portfolio piece.
