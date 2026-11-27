---
title: "Linux for Security — Section 12: Hardening a Linux Server"
videos:
  1: Layers, Users, Updates, and the Firewall
  2: SSH, fail2ban, Verifying, and the Checklist
---

<!-- 1.1 -->
<!-- layout: title -->

# Hardening a Linux Server

## Video 1 · Layers, Users, Updates, and the Firewall

Linux for Security · Section 12

In this video, you will learn:

- What hardening means
- Users and least privilege
- Updating, removing, and a host firewall

**Snapshot your VM first: firewall and SSH changes can lock you out.**

---

<!-- 1.2 -->
<!-- layout: visual -->

# What hardening means

![A hardened server: layers of updates, least privilege, SSH keys plus fail2ban, a host firewall, and removing what you don't need.](../../../../assets/diagrams/03-linux/hardening-layers.svg)

**Hardening** = shrink the attack surface + add protections. Defense in depth on one machine: an attacker must beat every layer. Baselines: **CIS Benchmarks**.

---

<!-- 1.3 -->

# Users and least privilege

```console
dara@ubuntu:~$ getent group sudo
sudo:x:27:dara
```

- Work as a **normal user**; admin only through **`sudo`** (logged).
- **One account per person** — shared accounts make logs useless.
- **Lock or remove** unused accounts (`sudo usermod -L <user>`).
- Keep the **`sudo` group small**: an unexpected name here = an attacker with root.

---

<!-- 1.4 -->

# Update, and remove what you don't need

```console
dara@ubuntu:~$ sudo apt update && sudo apt upgrade
dara@ubuntu:~$ sudo apt install unattended-upgrades
dara@ubuntu:~$ sudo systemctl disable --now cups
dara@ubuntu:~$ sudo apt purge cups
```

- **Update** everything; **unattended-upgrades** installs security fixes automatically.
- **Remove** unneeded services and packages.

**A service that doesn't exist can't be attacked.**

---

<!-- 1.5 -->

# A host firewall: ufw

```console
dara@ubuntu:~$ sudo ufw default deny incoming
dara@ubuntu:~$ sudo ufw allow OpenSSH
dara@ubuntu:~$ sudo ufw allow 80/tcp
dara@ubuntu:~$ sudo ufw enable
dara@ubuntu:~$ sudo ufw status verbose
Default: deny (incoming), allow (outgoing)
22/tcp (OpenSSH)    ALLOW IN    Anywhere
80/tcp              ALLOW IN    Anywhere
```

**Default deny**, then allow only what's needed. **Allow SSH before `enable`!** Restrict SSH by address if you can.

---

<!-- 1.6 -->
<!-- layout: recap -->

# Recap: layers, users, updates, firewall

- **Hardening** = smaller attack surface + layered protections.
- Normal users + `sudo`; one account each; small `sudo` group.
- **Update** (and automate it); **remove** what you don't use.
- **`ufw`**: default deny, allow SSH first, then only needed ports.

**Next video:** SSH and fail2ban, verifying, and the checklist.

---

<!-- 2.1 -->
<!-- layout: title -->

# Hardening a Linux Server

## Video 2 · SSH, fail2ban, Verifying, and the Checklist

Linux for Security · Section 12

In this video, you will learn:

- Protecting SSH, and blocking attackers with fail2ban
- Checking your work
- A server hardening checklist

---

<!-- 2.2 -->

# SSH and fail2ban

`sshd_config`: **`PermitRootLogin no`**, **`PasswordAuthentication no`** (lesson 11).

```console
dara@ubuntu:~$ sudo fail2ban-client status sshd
|  |- Total failed:     9
   |- Currently banned: 1
   `- Banned IP list:   185.22.1.9
```

**fail2ban** reads the logs and **bans** addresses that keep failing. The lesson-10 attacker, `185.22.1.9`, is now blocked.

Detection turned into automatic defense.

---

<!-- 2.3 -->
<!-- layout: table -->

# Checking your work

| Check | Command |
|---|---|
| What's listening? | `sudo ss -tlnp` |
| Firewall on? | `sudo ufw status verbose` |
| Updates pending? | `apt list --upgradable` |
| Who has sudo? | `getent group sudo` |
| SSH settings | `sudo sshd -T \| grep -E 'permitroot…\|password…'` |
| Attackers blocked? | `sudo fail2ban-client status sshd` |

**Also test from outside:** password login should fail; blocked ports should time out.

---

<!-- 2.4 -->

# The hardening checklist

1. **Snapshot / back up** first.
2. **Update**; enable unattended security upgrades.
3. **Users:** one each, `sudo` only, small group.
4. **SSH:** keys only, no root login, no passwords.
5. **Firewall:** default deny; only needed ports.
6. **fail2ban** on SSH.
7. **Remove** unneeded services and packages.
8. **Permissions:** secrets `600`; `/etc` not user-writable.
9. **Logs** written (ideally sent centrally).
10. **Verify** every step, inside and outside.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: a hardened server

- **SSH** locked to keys; **fail2ban** bans brute force automatically.
- **Verify** with `ss`, `ufw status`, `sshd -T`, and an outside test.
- The **10-step checklist** stops most real-world attacks on Linux servers.
- Hardening is a **habit**, not a one-time task (Endpoint Hardening course).

**Next lesson:** the final project, a hardened web server, for real.
