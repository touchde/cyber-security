# Section 12: Hardening a Linux Server — Video Scripts

Two videos, about 10 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher hardens the Ubuntu VM live; take a snapshot before recording. The fail2ban output with a banned address can be shown from a prepared run if the VM has seen no attacks.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Layers, Users, Updates, and the Firewall | 1.1–1.6 | about 5 min |
| 2 | SSH, fail2ban, Verifying, and the Checklist | 2.1–2.5 | about 5 min |

---

## Video 1 — Layers, Users, Updates, and the Firewall

### 1.1 — Title

**Show:** slide 1.1

**Say:** This lesson brings the whole course together. Users and permissions, services, updates, networking, logs, and SSH all combine into one goal: a server that's hard to break into. That's hardening. Before we start: take a snapshot of your VM, because firewall and SSH changes can lock you out.

**Time:** about 0:30

### 1.2 — What hardening means

**Show:** slide 1.2

**Say:** A fresh server works, but it isn't as safe as it could be. Hardening means reducing a system's attack surface, everything an attacker could try to use, and adding protections, so attacks are harder to start and easier to catch. It's defense in depth applied to one machine. Look at the layers. Updates close known holes. Least privilege limits damage if an account is taken. SSH keys and fail2ban stop password guessing. A host firewall hides every service that doesn't need to be reachable. And removing what you don't need shrinks the attack surface itself. None is perfect alone; together, an attacker has to beat every layer. Organizations follow published baselines like the CIS Benchmarks, with hundreds of settings; this lesson covers the essential few that give the most protection.

**Time:** about 0:55

### 1.3 — Users and least privilege

**Show:** slide 1.3

**Do:** Run `getent group sudo`.

**Say:** Start with who can use the server, because every account is a possible way in. Work as a normal user, and give admin rights only through sudo, which is logged. Create a separate account for each person, because shared accounts make the logs useless: you can't tell who did what. Lock or remove accounts that aren't needed, like former staff. And keep the sudo group small. getent group sudo shows who's in it: here only dara, which is right for a one-person server. An unexpected name there is a serious warning, because an attacker who adds an account to sudo has quietly given themselves root.

**Time:** about 0:50

### 1.4 — Update, and remove what you don't need

**Show:** slide 1.4

**Do:** Run the update, install unattended-upgrades, then disable and purge an unused service.

**Say:** Two habits from earlier are among the most effective steps of all. First, update everything, and keep it updated. On Ubuntu, the unattended-upgrades package installs security updates automatically, so a server doesn't stay vulnerable just because nobody logged in to patch it. Second, remove what you don't need. Every installed program and running service is attack surface. Here the printing service, cups, is useless on a server with no printer, so we stop it, disable it, and purge it. The rule is simple: if the server doesn't need it, it shouldn't be running, and ideally not installed. A service that doesn't exist can't be attacked.

**Time:** about 0:50

### 1.5 — A host firewall: ufw

**Show:** slide 1.5

**Do:** Run the ufw commands in order, then `sudo ufw status verbose`.

**Say:** A firewall decides which connections are allowed in and out. Ubuntu includes an easy one called ufw, Uncomplicated Firewall. The safe idea is default deny: block everything coming in, then allow only what's needed. One critical rule: allow SSH before you enable the firewall, or you'll cut off your own remote connection. So: default deny incoming, default allow outgoing, allow OpenSSH, allow port 80 for the web, then enable. ufw status verbose confirms it: only SSH and web can come in, everything else is blocked, even if some service is listening by mistake. You can go further and allow SSH only from known addresses, so the internet can't even reach the login. A host firewall protects you from your own mistakes.

**Time:** about 0:55

### 1.6 — Recap

**Show:** slide 1.6

**Say:** So: hardening means a smaller attack surface plus layered protections. Use normal users with sudo, one account each, and a small sudo group. Update, automate it, and remove what you don't use. And with ufw, default deny, allow SSH first, then only the ports you need. Next, locking down SSH, blocking brute force automatically, and checking that it all actually worked.

**Time:** about 0:25

---

## Video 2 — SSH, fail2ban, Verifying, and the Checklist

### 2.1 — Title

**Show:** slide 2.1

**Say:** In this video: protecting the front door, SSH, and blocking attackers automatically with fail2ban; how to verify every change; and the checklist you can apply to any new server.

**Time:** about 0:20

### 2.2 — SSH and fail2ban

**Show:** slide 2.2

**Do:** Install and enable fail2ban, then run `sudo fail2ban-client status sshd`.

**Say:** SSH gets its own layer. First, apply lesson 11's settings: PermitRootLogin no and PasswordAuthentication no. Then add fail2ban, a tool that watches the logs and automatically blocks addresses that fail to log in too many times. In the status output, fail2ban saw repeated failures from 185.22.1.9, the brute-force address from the logs lesson, and banned it, so it can't even reach SSH for a while. This is detection, reading the log, turned into automatic defense, blocking the attacker. With passwords off and fail2ban on, brute force has nothing to guess and gets locked out for trying.

**Time:** about 0:50

### 2.3 — Checking your work

**Show:** slide 2.3

**Do:** Run `sudo sshd -T | grep -E 'permitrootlogin|passwordauthentication'`, then `sudo ss -tlnp`.

**Say:** Hardening is only real if you verify it. ss dash-t-l-n-p shows what's listening: only what you need. ufw status shows the firewall is active with default deny. apt list dash-dash-upgradable shows nothing important pending. getent group sudo shows only expected users. For SSH, sshd dash-T prints the settings SSH is actually using; piped through grep, both should say no. And fail2ban-client shows the jail running. Then test from the outside too: from another machine you own, a password login should fail, and a blocked port should time out. Attackers judge a server from the outside, so you should too.

**Time:** about 0:55

### 2.4 — The hardening checklist

**Show:** slide 2.4

**Say:** Here's everything as a checklist for any new Linux server. One, snapshot or back up first. Two, update, and enable unattended security upgrades. Three, users: one account each, normal users plus sudo, a small sudo group. Four, SSH: keys only, no root login, no passwords. Five, firewall: default deny, only needed ports. Six, fail2ban on SSH. Seven, remove services and packages you don't need. Eight, permissions: secrets at 600, nothing in /etc writable by ordinary users. Nine, logs are being written, ideally sent centrally. And ten, verify every step, inside and outside. These ten steps stop the large majority of real attacks on Linux servers, because most attacks are automated and aim at exactly these weaknesses.

**Time:** about 0:55

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: lock SSH to keys, and let fail2ban ban brute force automatically. Verify with ss, ufw status, sshd dash-T, and an outside test. The ten-step checklist stops most real-world attacks on Linux servers. And hardening is a habit, not a one-time task; the Endpoint Hardening course goes further. In the final lesson, you'll do it all for real, on a small web server, as a practical project.

**Time:** about 0:25
