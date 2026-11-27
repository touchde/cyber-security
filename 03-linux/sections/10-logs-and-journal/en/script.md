# Section 10: Logs and the systemd Journal — Video Scripts

Two videos, about 9 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher reads logs live in the Ubuntu VM; the auth-log example lines (with made-up addresses) can be shown from a prepared sample if the VM's own log is quiet.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Why Logs Matter, and Where They Live | 1.1–1.5 | about 4.5 min |
| 2 | Reading Auth Logs, Rotation, and Attackers | 2.1–2.5 | about 4.5 min |

---

## Video 1 — Why Logs Matter, and Where They Live

### 1.1 — Title

**Show:** slide 1.1

**Say:** This lesson is the bridge to the whole defensive side of the program. Logs bring together everything you've learned, files, services, and pipes. In this video: why logs matter so much, where they live, and how to read the systemd journal.

**Time:** about 0:25

### 1.2 — Why logs matter

**Show:** slide 1.2

**Say:** A log is a record, written by the system and by programs, of what happened and when: a user logged in, a service started, a password was wrong. Linux writes logs constantly, all day. For security, logs are the closest thing to a security camera. Remember accounting from Security Fundamentals, the third A in AAA, the record of who did what. Logs are that record. They let you detect an attack while it's happening, like hundreds of failed logins from one address. They let you investigate afterward, reconstructing what an attacker did. They let you prove what happened. And they show problems that aren't attacks at all. Without logs, an intrusion can leave no trace you can find. That's why a defender asks: is it logging, and is anyone reading the logs? The SOC analyst's whole job is built largely on this.

**Time:** about 0:55

### 1.3 — Where logs live: /var/log

**Show:** slide 1.3

**Do:** Run `ls /var/log`.

**Say:** From lesson 3, var holds changing data, and var-log is where traditional log files live. A few you'll read most. auth.log records logins, sudo use, and SSH connections, every kind of authentication. syslog holds general system messages. kern.log holds kernel messages. And dpkg.log and the apt folder record software changes. These are plain text files, so everything from lessons 4 and 8 works: less to scroll, tail for the newest lines, grep to search. Most are readable only with sudo, and that's a security choice: logs can contain sensitive details, and an ordinary user shouldn't be able to read, or tamper with, the record of what everyone did.

**Time:** about 0:50

### 1.4 — The journal: journalctl

**Show:** slide 1.4

**Do:** Run `sudo journalctl -u ssh --since today`, then `sudo journalctl -f` briefly.

**Say:** On modern Ubuntu, systemd also keeps its own central log, the journal, a structured store that collects messages from the kernel, services, and boot. You read it with journalctl. On its own it shows everything, which is a lot, so you narrow it. Dash-u ssh shows only one unit, here SSH. Dash-dash-since today limits the time. Dash-f follows the journal live, like tail dash-f. Dash-b shows this boot only, and dash-p err only errors. Every line has the same shape: time, host, program and process ID, and the message. journalctl dash-u a service dash-dash-since a time is the everyday pattern, "show me what this service did in this window", which is exactly the question an investigator asks.

**Time:** about 0:55

### 1.5 — Recap

**Show:** slide 1.5

**Say:** So: logs are the system's security camera, for detecting, investigating, and proving. Text logs live in var-log, and auth.log matters most. And journalctl reads the systemd journal, with dash-u for a service and dash-f to follow live. Next, reading an auth log like an analyst, and the battle between attackers and logs.

**Time:** about 0:25

---

## Video 2 — Reading Auth Logs, Rotation, and Attackers

### 2.1 — Title

**Show:** slide 2.1

**Say:** In this video: reading the most important log, the authentication log, the way a SOC analyst does; why old logs disappear; and what attackers do to logs, and how defenders fight back.

**Time:** about 0:20

### 2.2 — Reading an auth log

**Show:** slide 2.2

**Do:** Run `sudo tail -5 /var/log/auth.log` (or show the prepared sample).

**Say:** The authentication log records every attempt to get in, so read it line by line. First, failed passwords from 185.22.1.9, within seconds, trying root, and a user called admin that doesn't even exist. That's a brute-force, password-guessing attack. Next, Accepted publickey for dara, a successful login using an SSH key, from the expected address. Normal. And sudo lines record every use of root power, who ran what, when, and where. For a big log, use the pipeline from lesson 8 to count failures per address. The questions to always ask: who failed to log in, from where, and how often? Who succeeded, and was that expected? Who used sudo? And the big warning sign: many failures, then a success, from the same address. The guessing may have worked.

**Time:** about 1:00

### 2.3 — Log rotation

**Show:** slide 2.3

**Do:** Run `ls /var/log/auth*`.

**Say:** Logs would grow forever and fill the disk, so Linux rotates them. A tool called logrotate, on a schedule, renames the current log, starts a fresh one, compresses the older ones, the dot-gz files, and deletes the oldest after a set number. That's why you see auth.log, auth.log.1, and compressed older files. You read the compressed ones with zcat or zless. This matters for security for one reason: logs are only kept for so long. If an intrusion is discovered weeks later and its logs have rotated away, the evidence is gone. That's why serious organizations copy logs off the machine to a central system, a SIEM, and keep them for months.

**Time:** about 0:50

### 2.4 — Attackers vs logs

**Show:** slide 2.4

**Say:** Attackers know logs are the security camera, so a careful one tries to cover their tracks: deleting or emptying log files, editing out only the lines that show them, stopping logging, or clearing the shell history. Defenders answer in layers. Protect logs with permissions, so only root can change them, which means the attacker must become root first, a harder step that leaves its own traces. Send logs off the machine as they're written, so wiping the local file doesn't reach the copy. And watch for gaps and silence: a log that suddenly stops, a missing hour, or an emptied file is itself evidence. Absence of logs can be as telling as their content.

**Time:** about 0:50

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: in an auth log, always ask who failed, who succeeded, and who used sudo. Rotation limits how far back you can look, so centralize your logs. And attackers try to erase logs, so defend with permissions, central copies, and by watching for silence. Logs are both evidence and a target, and reading and protecting them is one of the most important skills you take into the defensive path. Next lesson, how people, and attackers, reach a Linux machine remotely: SSH.

**Time:** about 0:30
