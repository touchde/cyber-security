---
title: "Linux for Security — Section 10: Logs and the systemd Journal"
videos:
  1: Why Logs Matter, and Where They Live
  2: Reading Auth Logs, Rotation, and Attackers
---

<!-- 1.1 -->
<!-- layout: title -->

# Logs and the systemd Journal

## Video 1 · Why Logs Matter, and Where They Live

Linux for Security · Section 10

In this video, you will learn:

- Why logs matter in security
- Where logs live: `/var/log`
- The systemd journal and `journalctl`

---

<!-- 1.2 -->

# Why logs matter

A **log** is the system's record of what happened, and when. It is the **accounting** in AAA (Security Fundamentals): who did what.

- **Detect** attacks as they happen (hundreds of failed logins).
- **Investigate** an incident afterward, step by step.
- **Prove** what happened.
- **Notice problems** like crashing services or full disks.

Logs are the **security camera**. A defender asks: *is it logging, and is anyone reading?*

---

<!-- 1.3 -->
<!-- layout: table -->

# Where logs live: /var/log

```console
dara@ubuntu:~$ ls /var/log
apt  auth.log  dmesg  dpkg.log  kern.log  nginx  syslog  ufw.log
```

| File | Records |
|---|---|
| **`auth.log`** | Logins, SSH, `sudo` |
| **`syslog`** | General system messages |
| **`kern.log`** | Kernel messages |
| **`dpkg.log`** / **`apt/`** | Software changes |

Plain text: `less`, `tail`, `grep` all work. Most need `sudo`, so users cannot read or tamper with the record.

---

<!-- 1.4 -->

# The journal: journalctl

```console
dara@ubuntu:~$ sudo journalctl -u ssh --since today
Nov 27 09:02:11 ubuntu sshd[520]: Failed password for root from 185.22.1.9 ...
Nov 27 10:11:00 ubuntu sshd[600]: Accepted publickey for dara from 10.0.2.2 ...
```

systemd keeps a central, structured log: the **journal**.

- **`-u ssh`** one service · **`--since today`** a time range
- **`-f`** follow live · **`-b`** this boot · **`-p err`** errors only

Each line: **time · host · program[PID] · message**.

---

<!-- 1.5 -->
<!-- layout: recap -->

# Recap: why and where

- Logs are the system's security camera: detect, investigate, prove.
- Text logs live in **`/var/log`**; **`auth.log`** matters most.
- **`journalctl -u <service> --since …`** reads the systemd journal; **`-f`** follows live.

**Next video:** reading auth logs like an analyst, rotation, and attackers vs logs.

---

<!-- 2.1 -->
<!-- layout: title -->

# Logs and the systemd Journal

## Video 2 · Reading Auth Logs, Rotation, and Attackers

Linux for Security · Section 10

In this video, you will learn:

- Reading an authentication log
- Log rotation
- What attackers do to logs, and how defenders respond

---

<!-- 2.2 -->

# Reading an auth log

```console
dara@ubuntu:~$ sudo tail -3 /var/log/auth.log
... Failed password for root from 185.22.1.9 port 50122 ssh2
... Failed password for invalid user admin from 185.22.1.9 ...
... Accepted publickey for dara from 10.0.2.2 port 51544 ssh2
```

- Failures from **185.22.1.9**, trying `root` and a fake `admin`: **brute force**.
- **Accepted publickey for dara**: a normal key login.
- `sudo` lines record every use of root power.

**Warning sign:** many failures, then a success, from the same address.

---

<!-- 2.3 -->

# Log rotation

```console
dara@ubuntu:~$ ls /var/log/auth*
auth.log  auth.log.1  auth.log.2.gz  auth.log.3.gz
```

**logrotate** renames, compresses (`.gz`), and eventually **deletes** old logs so the disk doesn't fill. Read old ones with `zcat` / `zless`.

**Security:** logs are kept only so long. If an intrusion is found after its logs rotated away, the evidence is gone, so copy logs to a central **SIEM** (course 25).

---

<!-- 2.4 -->
<!-- layout: warning -->

# Attackers vs logs

Attackers **cover their tracks**:

- Delete or empty logs · edit out lines · stop logging · clear shell history.

Defenders answer in layers:

- **Permissions:** only root can change logs.
- **Central copies:** send logs off the machine as they are written.
- **Watch for gaps:** a log that stops or goes empty **is evidence**.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: reading and protecting logs

- In **`auth.log`**, ask: who failed, who succeeded, who used `sudo`?
- **Rotation** limits how far back you can look, so centralize logs.
- Attackers erase logs; defend with permissions, central copies, and watching for silence.

**Next lesson:** reaching Linux remotely, SSH.
