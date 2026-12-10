# Section 10: Logs and the systemd Journal

> Covers chapter 10 in the [outline](../../../planning/outline.md).

## What You Will Learn

- Why logs matter in security.
- Where logs live: `/var/log`.
- The systemd journal and `journalctl`.
- Reading authentication logs.
- Log rotation.
- What an attacker does to logs, and how defenders respond.

## Before You Start

You need lesson 4 (`less`, `head`, `tail`), lesson 6 (services and systemd), and lesson 8 (pipes and `grep`). Logs bring those skills together: they are files and journals you read, search, and summarize. This lesson is the bridge to the whole defensive side of the program (Security Operations, Detection Engineering, Incident Response, Forensics). Reading most logs needs `sudo`. Output uses the `dara@ubuntu:~$` prompt and real Ubuntu formats; IP addresses in the examples are made up.

---

## 1. Why Logs Matter in Security

A **log** is a record, written by the system and by programs, of what happened and when: a user logged in, a service started, a disk filled up, a password was wrong. Linux writes logs constantly, quietly, all day.

For security, logs are the closest thing to a security camera. Recall **accounting** from Security Fundamentals (the third A of AAA): the record of who did what, and when. Logs *are* that record. They let you:

- **Detect** an attack while it is happening, such as hundreds of failed logins from one address.
- **Investigate** an incident afterward, reconstructing what an attacker did, step by step.
- **Prove** what happened, for a report, a manager, or a court.
- **Notice problems** that are not attacks at all: a crashing service, a full disk.

Without logs, an intrusion can happen and leave no trace you can find. With good logs, read regularly, attackers struggle to stay hidden. That is why a defender's first questions after "is it patched?" are "is it logging?" and "is anyone reading the logs?" A whole career, the SOC analyst (course 26), is built largely on reading and searching logs.

## 2. Where Logs Live: /var/log

From lesson 3, `/var` holds data that changes, and **`/var/log`** is where traditional log files live:

```console
dara@ubuntu:~$ ls /var/log
apt  auth.log  dmesg  dpkg.log  kern.log  nginx  syslog  ufw.log
```

A few you will read most:

| File | What it records |
|---|---|
| **`auth.log`** | Logins, `sudo` use, SSH connections, authentication of every kind |
| **`syslog`** | General system messages from many programs |
| **`kern.log`** | Messages from the kernel |
| **`dpkg.log`**, **`apt/`** | Software installed, upgraded, and removed (lesson 7) |
| **`nginx/`** (and other folders) | Logs of individual services, such as a web server's access log |

These are plain text files, so everything from lessons 4 and 8 works on them: `less` to scroll, `tail` for the newest lines, `grep` to search. Most are readable only with `sudo`, which is itself a security choice: logs can contain sensitive details, and an ordinary user should not be able to read, or tamper with, the record of what everyone did.

## 3. The systemd Journal: journalctl

On modern Ubuntu, systemd (lesson 6) also keeps its own central log, the **journal**. Instead of many text files, the journal is a structured store that collects messages from the kernel, from services, and from the boot process. You read it with **`journalctl`**.

On its own, `journalctl` shows everything, oldest first, which is a lot. The useful forms narrow it down:

```console
dara@ubuntu:~$ sudo journalctl -u ssh --since today
Nov 27 08:15:02 ubuntu systemd[1]: Started OpenBSD Secure Shell server.
Nov 27 09:02:11 ubuntu sshd[520]: Failed password for root from 185.22.1.9 port 50122 ssh2
Nov 27 10:11:00 ubuntu sshd[600]: Accepted publickey for dara from 10.0.2.2 port 51544 ssh2
```

- **`-u ssh`** shows only messages from one **unit** (service), here SSH.
- **`--since today`** (or `--since "1 hour ago"`) limits the time range.
- **`-f`** **follows** the journal live, printing new messages as they arrive (like `tail -f` on a file).
- **`-b`** shows messages from the current boot only; **`-p err`** shows only errors and worse.

Each line has the same shape: **time**, **host**, **program and process ID**, and the **message**. `journalctl -u <service> --since ...` is the everyday pattern: "show me what this service did in this time window", which is exactly the question an investigator asks.

## 4. Reading Authentication Logs

The most security-relevant log of all is the authentication log, because it records every attempt to get in. Here is a slice of `/var/log/auth.log`:

```console
dara@ubuntu:~$ sudo tail -5 /var/log/auth.log
Nov 27 09:02:11 ubuntu sshd[520]: Failed password for root from 185.22.1.9 port 50122 ssh2
Nov 27 09:02:14 ubuntu sshd[521]: Failed password for root from 185.22.1.9 port 50124 ssh2
Nov 27 09:02:17 ubuntu sshd[522]: Failed password for invalid user admin from 185.22.1.9 port 50126 ssh2
Nov 27 10:11:00 ubuntu sshd[600]: Accepted publickey for dara from 10.0.2.2 port 51544 ssh2
Nov 27 10:12:30 ubuntu sudo:     dara : TTY=pts/0 ; PWD=/home/dara ; USER=root ; COMMAND=/usr/bin/apt upgrade
```

Read it line by line, as a SOC analyst would:

- **Three failed passwords from `185.22.1.9`** within seconds, trying `root` and a user `admin` that does not even exist: a **brute-force** or password-guessing attack.
- **`Accepted publickey for dara`**: a successful login, using an SSH key (lesson 11), from the expected address. Normal.
- **The `sudo` line**: `dara` ran `apt upgrade` as root, with the time, terminal, and directory. Every use of root power is recorded (lesson 5).

To find patterns in a big log, you use lesson 8's pipeline. For example, counting failed logins per address:

```console
dara@ubuntu:~$ sudo grep "Failed password" /var/log/auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -rn
      3 from 185.22.1.9
```

The questions to always ask of an auth log: *Who failed to log in, from where, and how often? Who succeeded, and was that expected? Who used `sudo`, and for what?* A success right after many failures from the same address is a serious warning sign: the guessing may have worked.

## 5. Log Rotation

Logs grow forever if nothing stops them, and a full disk can crash a server. So Linux **rotates** logs: on a schedule (often daily or weekly), a tool called **logrotate** renames the current log, starts a fresh one, compresses the old ones, and deletes the oldest after a set number. That is why `/var/log` often contains files like these:

```console
dara@ubuntu:~$ ls /var/log/auth*
/var/log/auth.log  /var/log/auth.log.1  /var/log/auth.log.2.gz  /var/log/auth.log.3.gz
```

`auth.log` is the current file, `auth.log.1` is the previous period, and the `.gz` files are older, compressed periods. (Read a compressed log with `zcat` or `zless`, which work like `cat` and `less`.)

Rotation matters in security for one simple reason: **logs are only kept for so long.** If an intrusion happened weeks ago and the logs have already been rotated away, the evidence is gone. That is why serious organizations copy logs off the machine to a central system and keep them for months (a **SIEM**, which the Security Operations course covers). Knowing your retention, how far back you can actually look, is part of being ready for an incident.

## 6. What an Attacker Does to Logs

Attackers know logs are the security camera, so a careful attacker tries to **cover their tracks**:

- **Delete or empty log files** (for example, clearing `auth.log`) to erase their logins.
- **Edit out specific lines**, removing only the entries that show them.
- **Stop or disable logging** so new actions are not recorded.
- **Clear the shell history** so their typed commands are not visible.

Defenders answer this in layers (Security Fundamentals, defense in depth):

- **Protect logs with permissions** (lesson 5): only root can change them, so an attacker first has to become root, which is harder and leaves its own traces.
- **Send logs off the machine** as they are written, to a central log server or SIEM. An attacker who wipes the local file cannot reach the copy.
- **Watch for gaps and silence.** A log that suddenly stops, a missing time range, or an emptied file is itself evidence that something is wrong. Absence of logs can be as telling as their content.

So logs are both evidence and a target. Learning to read them, and to protect them, is one of the most important skills you take from this course into the defensive path.

You can now find, read, search, and summarize the logs on a Linux system, from `/var/log` files to the systemd journal, read an authentication log like an analyst, and understand both rotation and how attackers try to erase their tracks. Next, we look at how people (and attackers) reach a Linux machine remotely: SSH.

---

## Common Mistakes

**1. Not reading the logs at all.** Logs only help if someone looks. Read them regularly, and search them when something seems wrong.

**2. Using `cat` on a huge log.** It floods the screen. Use `tail`, `less`, `grep`, or `journalctl` with `-u` and `--since`.

**3. Forgetting rotated and compressed logs.** Older evidence is in `auth.log.1` and `.gz` files. Use `zcat` or `zless` to read them.

**4. Keeping logs only on the machine.** An attacker with root can wipe local logs. Send copies to a central server.

**5. Ignoring silence.** A log that stops, a missing hour, or an empty file is a warning sign, not a calm day.

## Summary

| Command / idea | Remember |
|---|---|
| Logs | The system's record of what happened; the "accounting" in AAA |
| `/var/log` | Text log files: `auth.log`, `syslog`, `kern.log`, service folders |
| `journalctl` | Read the systemd journal; `-u service`, `--since`, `-f`, `-b`, `-p err` |
| `auth.log` | Logins, SSH, `sudo`: failed vs accepted, from where, how often |
| Pipeline on logs | `grep … \| sort \| uniq -c \| sort -rn` finds patterns (lesson 8) |
| Log rotation | Old logs renamed, compressed, then deleted; evidence has a limited life |
| Attackers and logs | Delete, edit, stop logs; defend with permissions, central copies, watching gaps |

## Check Your Understanding

1. Give three reasons logs matter in security.
2. Which log file records logins, SSH connections, and `sudo` use?
3. What do `journalctl -u ssh --since today` and `journalctl -f` each do?
4. In an auth log you see 40 `Failed password` lines from one address, followed by one `Accepted password` line from the same address. What might have happened?
5. What is log rotation, and how can it affect an investigation?
6. Name two ways an attacker tries to hide in logs, and two defenses.
7. Why can a gap in the logs be evidence?

**Answers**

1. Any three: to detect attacks as they happen; to investigate an incident afterward; to prove what happened; to notice non-attack problems (crashing services, full disks).
2. `/var/log/auth.log` (the authentication log).
3. The first shows journal messages from the SSH service only, from today; the second follows the journal live, printing new messages as they arrive.
4. A password-guessing (brute-force) attack that may have succeeded: after many failures, the attacker found a working password and logged in. It needs immediate investigation.
5. Old logs are renamed, compressed, and eventually deleted on a schedule so logs do not fill the disk. If an incident is discovered after its logs were rotated away, the evidence is gone, unless logs were copied to a central system.
6. Hiding: deleting or emptying logs, editing out lines, stopping logging, clearing shell history (any two). Defenses: protecting logs with root-only permissions, sending logs to a central server, watching for gaps and silence (any two).
7. Because normal systems log constantly; a sudden stop, a missing time range, or an emptied file suggests someone stopped or erased the logging, which is itself a sign of tampering.

## Practice

In your VM:

1. Run `ls /var/log` and identify `auth.log` and `syslog`. Then run `sudo tail -10 /var/log/auth.log` and read each line: who, what, from where?
2. Run `sudo journalctl -u ssh --since today` (if SSH is installed) or `sudo journalctl -b -p err` to see errors since boot. Then open a second terminal, run `sudo journalctl -f` in the first, and run `sudo ls` in the second: watch the new `sudo` entry appear live. Press `Ctrl+C` to stop following.
3. Count how many times `sudo` was used: `sudo grep -c "COMMAND=" /var/log/auth.log`. Then list any rotated files with `ls /var/log/auth*`.

### A Worked Example

1. `ls /var/log` shows `auth.log` and `syslog` among others. `sudo tail -10 /var/log/auth.log` shows lines such as `sudo: dara : ... COMMAND=/usr/bin/apt update` (dara used root to run apt) and `Accepted publickey for dara from 10.0.2.2` (a normal SSH login).
2. `journalctl -b -p err` lists any errors since boot (often none, or a few harmless hardware messages). With `journalctl -f` running, typing `sudo ls` elsewhere makes a new `sudo` line appear within a second.
3. `grep -c "COMMAND="` prints a number such as `14`, the count of `sudo` commands recorded; `ls /var/log/auth*` shows `auth.log` and possibly `auth.log.1` and older `.gz` files, the rotated history.
