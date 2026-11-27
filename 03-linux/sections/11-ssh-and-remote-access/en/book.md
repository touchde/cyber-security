# Section 11: SSH and Remote Access

> Covers chapter 11 in the [outline](../../../planning/outline.md).

## What You Will Learn

- What SSH is, and why it matters so much.
- How to connect to a remote machine.
- SSH keys, and why they beat passwords.
- Copying files with `scp` and `sftp`.
- How attackers see SSH.
- The basic steps to harden SSH.

## Before You Start

You need lessons 5 (users and `sudo`), 6 (services and `ss`), and 10 (the auth log). In lesson 1 you learned that servers have no screen or mouse: you reach them over the network and work by command. SSH is *how*. It is also one of the most attacked services on the internet, as the failed logins in lesson 10's auth log showed. Practise only between machines you own: your own computer and your own VM. Keys, fingerprints, and addresses below are from a throwaway practice key or made up.

---

## 1. What SSH Is

**SSH** (Secure Shell) lets you log in to a remote machine over a network and use its shell as if you were sitting in front of it. Almost every Linux server in the world is managed through SSH. The server side is a service called **sshd** (the SSH daemon), which you met in lesson 6 listening on **port 22**; the client side is the `ssh` command on your own computer.

The "Secure" is the important word. Before SSH, people used tools like Telnet, which sent everything, including passwords, across the network as plain text that anyone in the middle could read (How Computers Work: encoding is not encryption). SSH **encrypts** the whole connection, so an eavesdropper sees only scrambled data (the Cryptography course explains how). It also lets each side check the other's identity.

That makes SSH a perfect example of the double edge in security:

- For **defenders and administrators**, SSH is the essential, safe way to manage servers.
- For **attackers**, an SSH server reachable from the internet is a front door they can knock on all day, trying to guess passwords (lesson 10's brute force).

Most of this lesson is about using SSH well, and the last two topics are about keeping that front door shut to everyone but you.

## 2. Connecting to a Remote Machine

To connect, you give `ssh` a **user** and a **host** (an IP address or a name), in the form `user@host`:

```console
dara@laptop:~$ ssh dara@10.0.2.15
The authenticity of host '10.0.2.15 (10.0.2.15)' can't be established.
ED25519 key fingerprint is SHA256:Qx7pA2mHk9vR3cLs1oT8eWfB6yN4uJdZ0gKiVnXrEaY.
Are you sure you want to continue connecting (yes/no)? yes
dara@10.0.2.15's password:
dara@ubuntu:~$
```

Notice the prompt changed from `dara@laptop` to `dara@ubuntu`: you are now typing commands **on the remote machine**. Type `exit` to leave and return to your own computer.

The question about **the authenticity of host** is important and often ignored. The first time you connect, SSH shows the server's **fingerprint**, a short summary of the server's identity key, and asks you to confirm it. SSH then remembers it (in `~/.ssh/known_hosts`). On later connections, if the fingerprint ever **changes**, SSH shows a loud warning. That warning can mean the server was rebuilt, or it can mean someone is sitting in the middle pretending to be your server (a **man-in-the-middle** attack, Security Fundamentals lesson 5). Never just type `yes` to a changed fingerprint without finding out why.

## 3. SSH Keys vs. Passwords

Logging in with a password works, but it is the weak spot attackers target: passwords can be guessed, reused, or stolen (Security Fundamentals, lesson 6). SSH offers something much stronger: **key-based login**, using a **key pair** (public-key cryptography, explained in the Cryptography course).

![Logging in with an SSH key: your computer holds the private key, which is secret and never shared; the server holds your public key in its authorized_keys file. You ask to log in; the server sends a challenge; your computer signs it with the private key; the server checks the signature with the public key.](../../../../assets/diagrams/03-linux/ssh-keys.svg)

A key pair has two halves:

- The **private key** stays on your computer and is **secret**. Never share it, never copy it to a server.
- The **public key** can be shared freely. You put it on every server you want to log in to.

You create a pair with **`ssh-keygen`**:

```console
dara@laptop:~$ ssh-keygen -t ed25519 -C "dara@ubuntu"
Generating public/private ed25519 key pair.
Your identification has been saved in /home/dara/.ssh/id_ed25519
Your public key has been saved in /home/dara/.ssh/id_ed25519.pub
The key fingerprint is:
SHA256:tWY1BZQUwIM+W3tqF1h1xVYWXr5GRgy9Ky+KH1vb+4o dara@ubuntu
```

`-t ed25519` chooses a modern, strong key type. When asked for a **passphrase**, set one: it encrypts the private key on your disk, so a stolen laptop does not hand over your servers. Then copy the public key to the server with **`ssh-copy-id`**:

```console
dara@laptop:~$ ssh-copy-id dara@10.0.2.15
Number of key(s) added: 1
```

This adds your public key to the server's `~/.ssh/authorized_keys` file. From now on, `ssh dara@10.0.2.15` logs you in **without a password**: the server sends a challenge, your computer signs it with the private key, and the server checks the signature with the public key. The private key never crosses the network, so there is no password to guess, phish, or steal. Keys (ideally protected by a passphrase) are the professional standard.

## 4. Copying Files: scp and sftp

SSH also carries files, through the same encrypted connection. **`scp`** (secure copy) works like `cp` (lesson 4), but one side is a remote machine written as `user@host:path`:

```console
dara@laptop:~$ scp report.txt dara@10.0.2.15:/home/dara/
report.txt                                    100%   35     2.1KB/s   00:00
dara@laptop:~$ scp dara@10.0.2.15:/var/log/auth.log ./server-auth.log
```

The first command uploads a file to the server; the second downloads one (here, a copy of the server's auth log for analysis). **`sftp`** gives an interactive session for browsing and transferring files, with commands like `ls`, `cd`, `put`, and `get`.

In security work you use these constantly: collecting logs and evidence from a server for analysis (lesson 10, and the Forensics course), or deploying configuration files. They matter on the attack side too: an attacker with SSH access can copy data *out* the same way, which is why unusual `scp` or `sftp` activity in the logs is worth investigating.

## 5. The Attacker's View of SSH

Look at SSH the way an attacker does, because that is how you learn to defend it. An internet-facing SSH server on port 22 is found within minutes by automated scanners, and then the guessing starts:

- **Brute force and password spraying:** trying thousands of common passwords against usernames like `root`, `admin`, `ubuntu`, and `test` (exactly the lines you read in lesson 10's auth log).
- **Credential stuffing:** trying usernames and passwords leaked from other breaches.
- **Stolen private keys:** a private key copied off a developer's laptop or found in a code repository gives direct access, which is why keys must stay secret and passphrase-protected.
- **Weak configuration:** allowing `root` to log in directly, or allowing passwords at all.

Once inside, an attacker often adds **their own public key** to `~/.ssh/authorized_keys`. That gives them a quiet way back in, even after the password is changed: a **persistence** method (How Computers Work's boot lesson introduced the idea). So during an investigation, *check every `authorized_keys` file for keys you do not recognise*. This is a core step in the Incident Response course.

## 6. Hardening SSH

You defend SSH mainly by changing its configuration file, **`/etc/ssh/sshd_config`**, and restarting the service. The key settings:

```text
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
```

- **`PermitRootLogin no`**: nobody can log in directly as root. Administrators log in as themselves and use `sudo` (lesson 5), which is logged and keeps root's password out of reach.
- **`PasswordAuthentication no`**: passwords are not accepted at all, only keys. This single setting defeats brute force, spraying, and credential stuffing, because there is no password to guess.
- **`PubkeyAuthentication yes`**: allow key login (usually the default).

Apply changes by restarting the service, and **keep your current session open** while you test from a second terminal, so a mistake cannot lock you out:

```console
dara@ubuntu:~$ sudo nano /etc/ssh/sshd_config
dara@ubuntu:~$ sudo systemctl restart ssh
```

> **Before you set `PasswordAuthentication no`, make sure your key login works.** Otherwise you can lock yourself out of a remote server. In your VM, a snapshot (lesson 2) makes this safe to practise.

Further layers (defense in depth) include allowing SSH only from known addresses with a host firewall, and blocking repeat offenders automatically with **fail2ban**, both covered in the next lesson. And of course, keep `openssh-server` updated (lesson 7). With root login off, passwords off, and keys protected, the front door that attackers knock on all day simply does not open.

You can now connect to remote machines with SSH, log in with keys instead of passwords, copy files securely, see SSH the way an attacker does, and harden it. Next, we bring every lesson together to harden a whole Linux server.

---

## Common Mistakes

**1. Typing `yes` to a changed host fingerprint.** A changed fingerprint can mean a man-in-the-middle attack. Find out why it changed before you connect.

**2. Sharing or copying the private key.** Only the public key goes on servers. The private key stays on your computer, protected by a passphrase.

**3. Allowing root login and passwords.** `PermitRootLogin yes` and password login are what brute-force attacks need. Turn both off.

**4. Locking yourself out.** Setting `PasswordAuthentication no` before key login works can lock you out. Test with a second session first.

**5. Never checking `authorized_keys`.** Attackers add their own key for a hidden way back in. Review these files, especially after an incident.

## Summary

| Command / idea | Remember |
|---|---|
| SSH / `sshd` | Encrypted remote login; the server listens on port 22 |
| `ssh user@host` | Connect; `exit` to leave |
| Host fingerprint | Confirms the server's identity; a change can mean man-in-the-middle |
| `ssh-keygen -t ed25519` | Make a key pair; set a passphrase |
| Private / public key | Private stays secret on your computer; public goes on servers |
| `ssh-copy-id user@host` | Add your public key to the server's `authorized_keys` |
| `scp` / `sftp` | Copy files over SSH: one-off / interactive |
| `sshd_config` | `PermitRootLogin no`, `PasswordAuthentication no`, then restart |

## Check Your Understanding

1. What does SSH do, and why did it replace tools like Telnet?
2. The first time you connect, SSH shows a fingerprint. What is it for, and what should you do if it changes later?
3. In an SSH key pair, which half goes on the server and which must never leave your computer?
4. Why is key login stronger than password login?
5. Write an `scp` command that downloads `/var/log/auth.log` from `dara@10.0.2.15` to your current directory.
6. Why do attackers add their own public key to `authorized_keys`, and what should a defender do about it?
7. Which two `sshd_config` settings defeat most SSH attacks, and what must you check before turning off passwords?

**Answers**

1. It gives an encrypted remote shell on another machine. It replaced Telnet because Telnet sent everything, including passwords, as readable plain text, while SSH encrypts the whole connection and checks identities.
2. It identifies the server, so you know you are talking to the real machine. If it changes, stop and find out why (a rebuilt server, or a possible man-in-the-middle attack) before connecting.
3. The public key goes on the server (in `authorized_keys`); the private key must never leave your computer.
4. Because the private key never crosses the network and there is no password to guess, phish, or reuse; the server only checks a signature that only the private key can make.
5. `scp dara@10.0.2.15:/var/log/auth.log ./`
6. To keep a hidden way back in (persistence) even after passwords change. Defenders should review every `authorized_keys` file and remove keys they do not recognise.
7. `PermitRootLogin no` and `PasswordAuthentication no`. Before turning off passwords, confirm that key login works (in a second session), so you do not lock yourself out.

## Practice

Between your own computer and your Ubuntu VM (take a VM snapshot first):

1. In the VM, check that SSH is running: `systemctl status ssh` (install it with `sudo apt install openssh-server` if needed) and `ip a` for its address. From your computer, connect with `ssh dara@<vm-address>` and note the fingerprint question.
2. On your computer, create a key with `ssh-keygen -t ed25519` (set a passphrase), copy it with `ssh-copy-id dara@<vm-address>`, and log in again: no password should be asked for (only your key's passphrase).
3. In the VM, edit `/etc/ssh/sshd_config` to set `PermitRootLogin no` and `PasswordAuthentication no`, restart SSH, and, keeping your first session open, confirm from a second terminal that key login still works.

### A Worked Example

1. `systemctl status ssh` shows `active (running)`; `ip a` shows `inet 10.0.2.15` (with VirtualBox NAT you may need port forwarding, or use a host-only network). `ssh dara@10.0.2.15` asks to confirm the ED25519 fingerprint; after `yes` and the password, the prompt becomes `dara@ubuntu:~$`.
2. `ssh-keygen -t ed25519` saves `~/.ssh/id_ed25519` and `id_ed25519.pub`; `ssh-copy-id` reports `Number of key(s) added: 1`; the next `ssh` asks only for the key's passphrase, not the account password.
3. After setting both options and `sudo systemctl restart ssh`, a second terminal still logs in with the key. Trying from a machine without the key now fails with `Permission denied (publickey)`: password guessing has nothing to guess.
