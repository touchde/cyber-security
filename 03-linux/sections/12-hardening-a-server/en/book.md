# Section 12: Hardening a Linux Server

> Covers chapter 12 in the [outline](../../../planning/outline.md).

## What You Will Learn

- What hardening means.
- Users and least privilege on a server.
- Updating, and removing what you do not need.
- A host firewall with `ufw`.
- Protecting SSH, and blocking attackers with fail2ban.
- How to check your work.
- A server hardening checklist.

## Before You Start

You need every earlier lesson in this course: this one puts them together. **Hardening** is where users and permissions (lesson 5), services (lesson 6), updates (lesson 7), networking (lesson 9), logs (lesson 10), and SSH (lesson 11) combine into one goal: a server that is hard to break into. Do everything in your own VM, and **take a snapshot first**: hardening changes firewalls and SSH, and a mistake can lock you out. Output uses the `dara@ubuntu:~$` prompt; addresses are from the practice VM or made up.

---

## 1. What Hardening Means

A fresh server works, but it is not as safe as it could be. **Hardening** means reducing a system's **attack surface** (everything an attacker could try to use) and adding protections, so that attacks are harder to start and easier to catch. It is defense in depth (Security Fundamentals) applied to one machine.

![A hardened server: several layers, from updates that patch known holes, to least privilege with non-root users and sudo, to SSH keys with no passwords plus fail2ban, a host firewall that opens only the needed ports, and removing what you do not need. An attacker must beat every layer.](../../../../assets/diagrams/03-linux/hardening-layers.svg)

Each layer stops a different kind of attack, and none is perfect on its own:

- **Updates** close known vulnerabilities (lesson 7).
- **Least privilege** limits the damage if an account is taken over (lesson 5).
- **SSH keys and fail2ban** stop password guessing (lesson 11 and topic 5).
- **A host firewall** hides every service that does not need to be reachable (topic 4).
- **Removing what you do not need** shrinks the attack surface itself (topic 3).

Hardening is not one magic setting. It is a list of ordinary, well-understood steps, applied carefully and checked. Organizations follow published baselines such as the **CIS Benchmarks** (Security Fundamentals, lesson 10), which list hundreds of settings; this lesson covers the essential few that give the most protection.

## 2. Users and Least Privilege

Start with *who* can use the server. Every account is a possible way in, so:

- **Work as a normal user, not root**, and give administrator rights only through `sudo` (lesson 5). Each `sudo` use is logged.
- **Create a separate account for each person.** Shared accounts make the logs useless, because you cannot tell who did what.
- **Remove or lock accounts that are not needed**, such as former staff.
- **Keep the `sudo` group small.**

Check who can use `sudo` with `getent`, which reads the system's group list:

```console
dara@ubuntu:~$ getent group sudo
sudo:x:27:dara
```

Only `dara` is in the `sudo` group, which is what you want on a one-person server. An extra, unexpected name here is a serious warning: an attacker who adds an account to `sudo` has quietly given themselves root. Lock an account that should not log in with `sudo usermod -L <user>`.

Also check file permissions on sensitive files (lesson 5): configuration in `/etc` should not be writable by ordinary users, and secrets such as private keys should be readable only by their owner (`600`).

## 3. Updating, and Removing What You Do Not Need

Two habits from earlier lessons are among the most effective hardening steps of all.

**Update everything** (lesson 7), and keep it updated:

```console
dara@ubuntu:~$ sudo apt update && sudo apt upgrade
```

On Ubuntu, the **unattended-upgrades** package can install security updates automatically, so a server does not stay vulnerable just because nobody logged in to patch it:

```console
dara@ubuntu:~$ sudo apt install unattended-upgrades
dara@ubuntu:~$ sudo dpkg-reconfigure --priority=low unattended-upgrades
```

**Remove what you do not need.** Every installed program and every running service is attack surface. Use lesson 6 to list services, and stop and disable any you do not use:

```console
dara@ubuntu:~$ systemctl list-units --type=service --state=running
dara@ubuntu:~$ sudo systemctl disable --now cups
dara@ubuntu:~$ sudo apt purge cups
```

Here the printing service `cups`, useless on a server with no printer, is stopped, disabled, and removed. The rule is simple: **if the server does not need it, it should not be running, and ideally not installed.** A service that does not exist cannot be attacked.

## 4. A Host Firewall: ufw

A **firewall** decides which network connections are allowed in and out (studied in depth in the Networking and Network Defense courses). Ubuntu includes an easy firewall tool called **ufw** ("Uncomplicated Firewall"). The safe idea is **default deny**: block everything coming in, then allow only what the server really needs.

> **Allow SSH *before* you enable the firewall**, or you will cut off your own remote connection.

```console
dara@ubuntu:~$ sudo ufw default deny incoming
Default incoming policy changed to 'deny'
dara@ubuntu:~$ sudo ufw default allow outgoing
Default outgoing policy changed to 'allow'
dara@ubuntu:~$ sudo ufw allow OpenSSH
Rules updated
dara@ubuntu:~$ sudo ufw allow 80/tcp
Rules updated
dara@ubuntu:~$ sudo ufw enable
Firewall is active and enabled on system startup
```

Now check the result:

```console
dara@ubuntu:~$ sudo ufw status verbose
Status: active
Default: deny (incoming), allow (outgoing)
To                         Action      From
--                         ------      ----
22/tcp (OpenSSH)           ALLOW IN    Anywhere
80/tcp                     ALLOW IN    Anywhere
```

Only SSH (port 22) and web (port 80) can come in; everything else is blocked, even if some other service is listening by mistake. You can go further and allow SSH **only from known addresses**, for example `sudo ufw allow from 10.0.2.0/24 to any port 22`, so the internet cannot even reach the login. A host firewall is a strong layer because it protects you from your own mistakes: a service you forgot to disable is still unreachable.

## 5. Protecting SSH, and fail2ban

SSH is the front door (lesson 11), so it gets its own layer. First, apply lesson 11's settings in `/etc/ssh/sshd_config`:

```text
PermitRootLogin no
PasswordAuthentication no
```

Then add **fail2ban**, a tool that watches the logs (lesson 10) and **automatically blocks** addresses that fail to log in too many times:

```console
dara@ubuntu:~$ sudo apt install fail2ban
dara@ubuntu:~$ sudo systemctl enable --now fail2ban
dara@ubuntu:~$ sudo fail2ban-client status sshd
Status for the jail: sshd
|- Filter
|  |- Currently failed: 1
|  `- Total failed:     9
`- Actions
   |- Currently banned: 1
   |- Total banned:     1
   `- Banned IP list:   185.22.1.9
```

fail2ban saw repeated failures from `185.22.1.9`, the brute-force address from lesson 10, and **banned** it: that address can no longer even reach SSH for a while. This is detection (reading the log) turned into automatic defense (blocking the attacker). With passwords off *and* fail2ban on, brute force has nothing to guess and gets locked out for trying.

## 6. Checking Your Work

Hardening is only real if you **verify** it. Every change should be checked, using commands from this course:

| What to check | Command | You want to see |
|---|---|---|
| What is listening? | `sudo ss -tlnp` (lesson 6) | Only the services you need |
| Firewall on? | `sudo ufw status verbose` | Active, default deny incoming |
| Updates pending? | `sudo apt update && apt list --upgradable` | Nothing important waiting |
| Who has `sudo`? | `getent group sudo` | Only expected users |
| SSH settings | `sudo sshd -T \| grep -E 'permitrootlogin\|passwordauthentication'` | Both `no` |
| Attackers blocked? | `sudo fail2ban-client status sshd` | The jail running |

The SSH check uses `sshd -T`, which prints the settings SSH is actually using, through a `grep` pipeline (lesson 8):

```console
dara@ubuntu:~$ sudo sshd -T | grep -E 'permitrootlogin|passwordauthentication'
permitrootlogin no
passwordauthentication no
```

Both are `no`, so the change took effect. Checking from the **outside** matters too: from another machine you own, try to connect with a password (it should fail) and to a blocked port (it should time out). Attackers judge a server from the outside, so you should test it that way as well. The final project does exactly this.

## 7. A Server Hardening Checklist

Pull it all together into a checklist you can apply to any new Linux server:

1. **Snapshot or back up first**, so mistakes can be undone.
2. **Update:** `apt update && apt upgrade`; enable unattended security upgrades.
3. **Users:** one account per person, normal users plus `sudo`, small `sudo` group, no unused accounts.
4. **SSH:** key login only; `PermitRootLogin no`; `PasswordAuthentication no`.
5. **Firewall:** `ufw` default deny incoming; allow only needed ports; restrict SSH by address if possible.
6. **fail2ban:** installed and protecting SSH.
7. **Remove** services and packages the server does not need.
8. **Permissions:** secrets `600`; nothing in `/etc` writable by ordinary users.
9. **Logs:** confirm they are being written, and ideally sent to a central server (lesson 10).
10. **Verify** every step with the checks in topic 6, from the inside and the outside.

These ten steps stop the large majority of real-world attacks on Linux servers, because most attacks are automated, opportunistic, and aimed at exactly the weaknesses this list removes: missing updates, guessable passwords, root logins, and needlessly exposed services (Security Fundamentals, lesson 4). Professional baselines like the CIS Benchmarks go further, and the Endpoint Hardening course (23) covers them. But a server that passes this checklist is already much harder to break into than most of what is on the internet.

You can now take a fresh Linux server and harden it step by step: limit users, patch and slim it down, put a firewall in front, lock SSH and block brute force, and verify the result. In the final lesson, you will do it all for real, on a small web server, as a practical project.

---

## Common Mistakes

**1. Enabling the firewall before allowing SSH.** On a remote server this cuts off your own connection. Allow SSH first, then enable.

**2. Turning off passwords before key login works.** Test key login in a second session first, or you lock yourself out.

**3. Hardening without verifying.** A setting you did not check may not have taken effect. Use `ss`, `ufw status`, `sshd -T`, and test from outside.

**4. Leaving unneeded services running "just in case".** Every running service is attack surface. Disable and remove what the server does not use.

**5. Doing it once and forgetting it.** Updates, users, and logs need ongoing attention. Hardening is a habit, not a one-time task.

## Summary

| Layer | How |
|---|---|
| Hardening | Reduce attack surface and add protections; defense in depth on one machine |
| Users | Normal users + `sudo`; small `sudo` group (`getent group sudo`); lock unused accounts |
| Updates | `apt update && apt upgrade`; unattended-upgrades for security fixes |
| Remove | `systemctl disable --now <svc>`; `apt purge <pkg>` |
| Firewall | `ufw default deny incoming`; `ufw allow OpenSSH` *first*; `ufw enable` |
| SSH | `PermitRootLogin no`, `PasswordAuthentication no` |
| fail2ban | Reads logs, bans addresses that keep failing |
| Verify | `ss -tlnp`, `ufw status`, `sshd -T`, test from outside |

## Check Your Understanding

1. What does "hardening" mean, and how is it related to defense in depth?
2. Why should you not share one account among several administrators?
3. Why is removing an unused service better than just leaving it stopped?
4. What does `ufw default deny incoming` do, and what must you do before `ufw enable` on a remote server?
5. What does fail2ban do, and how does it connect logs to defense?
6. How do you confirm that SSH is really using `PermitRootLogin no`?
7. Why should you also test a hardened server from the outside?

**Answers**

1. Reducing a system's attack surface and adding protections so attacks are harder to start and easier to catch. It is defense in depth applied to one machine: several independent layers, so one failure is not a break-in.
2. Because the logs can no longer show who did what, which defeats accountability and investigation. Each person needs their own account.
3. A removed service cannot be accidentally re-enabled or attacked at all, and its vulnerabilities do not need patching; less installed software means a smaller attack surface.
4. It blocks all incoming connections by default, so only explicitly allowed ports are reachable. Before enabling it on a remote server you must allow SSH (`ufw allow OpenSSH`), or you cut off your own connection.
5. It watches the logs for repeated failed logins and automatically bans the offending addresses. It turns detection (reading the log) into automatic defense (blocking the attacker).
6. Run `sudo sshd -T | grep permitrootlogin`, which prints the setting SSH is actually using; it should say `permitrootlogin no`.
7. Because attackers judge a server from the outside, and a setting can look right inside while something is still reachable. Testing from another machine you own confirms what an attacker would really see.

## Practice

In your VM (snapshot first):

1. Update the system and enable unattended-upgrades. Then list running services and disable one you do not need (for example `cups`, if present).
2. Set up `ufw`: default deny incoming, allow OpenSSH, enable it, and check `sudo ufw status verbose`.
3. Install fail2ban, enable it, and run `sudo fail2ban-client status sshd`. Then verify your SSH settings with `sudo sshd -T | grep -E 'permitrootlogin|passwordauthentication'` and confirm `getent group sudo` lists only you.

### A Worked Example

1. `sudo apt update && sudo apt upgrade` applies pending fixes; `sudo apt install unattended-upgrades` and the reconfigure step turn on automatic security updates. `systemctl list-units --type=service --state=running` shows `cups.service`; `sudo systemctl disable --now cups` stops it for good.
2. After the default-deny, allow-OpenSSH, and enable commands, `sudo ufw status verbose` shows `Status: active`, `Default: deny (incoming)`, and one rule: `22/tcp (OpenSSH) ALLOW IN Anywhere`.
3. `sudo fail2ban-client status sshd` shows the `sshd` jail running (with 0 banned on a quiet VM). `sshd -T` prints `permitrootlogin no` and `passwordauthentication no` (after lesson 11's changes), and `getent group sudo` prints `sudo:x:27:dara`.
