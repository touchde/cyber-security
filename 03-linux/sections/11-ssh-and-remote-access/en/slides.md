---
title: "Linux for Security — Section 11: SSH and Remote Access"
videos:
  1: Connecting with SSH, and Keys
  2: Copying Files, the Attacker's View, and Hardening
---

<!-- 1.1 -->
<!-- layout: title -->

# SSH and Remote Access

## Video 1 · Connecting with SSH, and Keys

Linux for Security · Section 11

In this video, you will learn:

- What SSH is
- Connecting, and the host fingerprint
- SSH keys vs passwords

**Practise only between machines you own: your computer and your VM.**

---

<!-- 1.2 -->

# What SSH is

**SSH** (Secure Shell) = log in to a remote machine and use its shell. Server: **`sshd`** on **port 22**. Client: the **`ssh`** command.

- Replaced Telnet, which sent passwords as **plain text**. SSH **encrypts** everything.
- Checks the identity of each side.

**Double edge:** the safe way to manage servers, and a front door attackers knock on all day (lesson 10's brute force).

---

<!-- 1.3 -->

# Connecting, and the fingerprint

```console
dara@laptop:~$ ssh dara@10.0.2.15
ED25519 key fingerprint is SHA256:Qx7pA2mHk9vR3cLs1oT8eWfB6...
Are you sure you want to continue connecting (yes/no)? yes
dara@ubuntu:~$
```

- `ssh user@host`; the prompt changes: you're on the **remote** machine. `exit` to leave.
- The **fingerprint** identifies the server; SSH remembers it.

**If it ever changes, stop:** it may be a **man-in-the-middle**. Never just type `yes`.

---

<!-- 1.4 -->
<!-- layout: visual -->

# SSH keys beat passwords

![SSH key login: the private key stays secret on your computer; the server holds your public key in authorized_keys; the server sends a challenge that only the private key can sign.](../../../../assets/diagrams/03-linux/ssh-keys.svg)

**Private key** = secret, stays home. **Public key** = goes on servers. No password crosses the network, nothing to guess or steal.

---

<!-- 1.5 -->

# Making and installing a key

```console
dara@laptop:~$ ssh-keygen -t ed25519 -C "dara@ubuntu"
Your public key has been saved in /home/dara/.ssh/id_ed25519.pub
The key fingerprint is:
SHA256:tWY1BZQUwIM+W3tqF1h1xVYWXr5GRgy9Ky+KH1vb+4o dara@ubuntu
dara@laptop:~$ ssh-copy-id dara@10.0.2.15
Number of key(s) added: 1
```

- **`ssh-keygen -t ed25519`**: a modern key pair. **Set a passphrase** (protects a stolen laptop).
- **`ssh-copy-id`** adds your public key to the server's **`authorized_keys`**.

---

<!-- 1.6 -->
<!-- layout: recap -->

# Recap: connecting and keys

- **SSH** = encrypted remote shell; `sshd` listens on port 22.
- Check the **host fingerprint**; a change can mean man-in-the-middle.
- **Keys** beat passwords: private stays home (with a passphrase), public goes on servers.

**Next video:** copying files, how attackers see SSH, and hardening it.

---

<!-- 2.1 -->
<!-- layout: title -->

# SSH and Remote Access

## Video 2 · Copying Files, the Attacker's View, and Hardening

Linux for Security · Section 11

In this video, you will learn:

- Copying files: `scp` and `sftp`
- How attackers attack SSH
- Hardening SSH in `sshd_config`

---

<!-- 2.2 -->

# Copying files: scp and sftp

```console
dara@laptop:~$ scp report.txt dara@10.0.2.15:/home/dara/
dara@laptop:~$ scp dara@10.0.2.15:/var/log/auth.log ./server-auth.log
```

- **`scp`** = `cp` over SSH; remote side is `user@host:path`.
- **`sftp`** = interactive (`ls`, `cd`, `put`, `get`).

Used to collect logs and evidence (Forensics course), and by attackers to copy data out, so watch for unusual transfers.

---

<!-- 2.3 -->

# The attacker's view of SSH

Port 22 on the internet is found within minutes, then:

- **Brute force / spraying:** common passwords vs `root`, `admin`, `test`.
- **Credential stuffing:** passwords leaked from other breaches.
- **Stolen private keys** from laptops or code repositories.
- **Weak config:** root login allowed, passwords allowed.

Once in, attackers add **their own key** to `authorized_keys` (persistence). **Check every `authorized_keys`** during an investigation.

---

<!-- 2.4 -->
<!-- layout: warning -->

# Hardening SSH

In **`/etc/ssh/sshd_config`**:

```text
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
```

Then `sudo systemctl restart ssh`.

- No direct root login: log in as yourself, use `sudo` (logged).
- **No passwords:** defeats brute force, spraying, and stuffing.

**Confirm key login works first, in a second session**, or you can lock yourself out. Snapshot the VM.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: files, attacks, hardening

- **`scp`** / **`sftp`** copy files over SSH, for evidence, and for attackers.
- Attackers guess passwords, steal keys, and plant their own key for **persistence**.
- Harden: **`PermitRootLogin no`**, **`PasswordAuthentication no`**, keys with passphrases, updates.

**Next lesson:** bringing it all together, hardening a Linux server.
