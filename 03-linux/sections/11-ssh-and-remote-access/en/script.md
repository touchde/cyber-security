# Section 11: SSH and Remote Access — Video Scripts

Two videos, about 10 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher connects from the host computer to the Ubuntu VM; take a VM snapshot before the hardening demo. Use a throwaway practice key on camera.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Connecting with SSH, and Keys | 1.1–1.6 | about 5 min |
| 2 | Copying Files, the Attacker's View, and Hardening | 2.1–2.5 | about 5 min |

---

## Video 1 — Connecting with SSH, and Keys

### 1.1 — Title

**Show:** slide 1.1

**Say:** Servers have no screen or mouse; you reach them over the network and work by command. SSH is how. It's also one of the most attacked services on the internet, as the failed logins in the last lesson showed. In this video: what SSH is, how to connect, and why keys beat passwords. Practise only between machines you own, your computer and your VM.

**Time:** about 0:30

### 1.2 — What SSH is

**Show:** slide 1.2

**Say:** SSH, Secure Shell, lets you log in to a remote machine over a network and use its shell as if you were sitting in front of it. Almost every Linux server is managed this way. The server side is a service called sshd, which you saw listening on port 22 in lesson 6, and the client is the ssh command on your computer. The important word is secure. Older tools like Telnet sent everything, including passwords, as plain text that anyone in the middle could read. SSH encrypts the whole connection, and lets each side check the other's identity. And that's the double edge: for administrators, SSH is the safe way to manage servers; for attackers, an SSH server on the internet is a front door they can knock on all day.

**Time:** about 0:50

### 1.3 — Connecting, and the fingerprint

**Show:** slide 1.3

**Do:** From the host, run `ssh dara@<vm-address>`, answer the fingerprint question, then `exit`.

**Say:** To connect, give ssh a user and a host, user at host. The first time, SSH shows the server's fingerprint, a short summary of its identity, and asks you to confirm. After yes and the password, look at the prompt: it changed from dara-at-laptop to dara-at-ubuntu, so you're now typing on the remote machine. exit takes you back. That fingerprint question matters. SSH remembers the fingerprint, and if it ever changes on a later connection, you get a loud warning. That might mean the server was rebuilt, or it might mean someone is sitting in the middle pretending to be your server, a man-in-the-middle attack. Never just type yes to a changed fingerprint without finding out why.

**Time:** about 0:55

### 1.4 — SSH keys beat passwords

**Show:** slide 1.4

**Say:** Password login works, but passwords are the weak spot: they can be guessed, reused, or stolen. SSH offers something much stronger, key-based login with a key pair. Look at the diagram. Your computer holds the private key, which is secret and never shared. The server holds your public key, which is safe to copy, in a file called authorized_keys. When you ask to log in, the server sends a challenge, your computer signs it with the private key, and the server checks the signature with the public key. The private key never crosses the network, so there's no password to guess, phish, or steal.

**Time:** about 0:50

### 1.5 — Making and installing a key

**Show:** slide 1.5

**Do:** Run `ssh-keygen -t ed25519 -C "dara@ubuntu"` (set a passphrase), then `ssh-copy-id dara@<vm-address>`, then `ssh` again.

**Say:** You create a key pair with ssh-keygen. Dash-t ed25519 picks a modern, strong key type. When it asks for a passphrase, set one: it encrypts the private key on your disk, so a stolen laptop doesn't hand over your servers. It saves the private key and the public key, the one ending dot-pub, and prints a fingerprint. Then ssh-copy-id adds your public key to the server's authorized_keys. Now when I ssh in again, it asks only for my key's passphrase, not the account password. That's the professional standard.

**Time:** about 0:50

### 1.6 — Recap

**Show:** slide 1.6

**Say:** So: SSH is an encrypted remote shell, with sshd listening on port 22. Check the host fingerprint, because a change can mean a man-in-the-middle. And keys beat passwords: the private key stays home with a passphrase, and the public key goes on servers. Next, copying files, how attackers see SSH, and how to harden it.

**Time:** about 0:25

---

## Video 2 — Copying Files, the Attacker's View, and Hardening

### 2.1 — Title

**Show:** slide 2.1

**Say:** In this video: copying files securely with scp and sftp, looking at SSH the way an attacker does, and the configuration changes that shut the door to everyone but you.

**Time:** about 0:20

### 2.2 — Copying files: scp and sftp

**Show:** slide 2.2

**Do:** Run `scp report.txt dara@<vm-address>:/home/dara/`, then download the auth log.

**Say:** SSH also carries files, through the same encrypted connection. scp, secure copy, works like cp, but one side is a remote machine written as user at host colon path. The first command uploads a file to the server; the second downloads a copy of the server's auth log for analysis. sftp gives an interactive session with commands like ls, cd, put, and get. In security you use these constantly to collect logs and evidence from a server. And on the attack side, someone with SSH access can copy data out the same way, so unusual scp or sftp activity is worth investigating.

**Time:** about 0:50

### 2.3 — The attacker's view of SSH

**Show:** slide 2.3

**Say:** Now look at SSH the way an attacker does, because that's how you learn to defend it. An SSH server on port 22 on the internet is found by automated scanners within minutes, and then the guessing starts. Brute force and password spraying try thousands of common passwords against usernames like root, admin, and test, exactly the lines you read in the auth log. Credential stuffing tries passwords leaked from other breaches. Stolen private keys, copied off a laptop or found in a code repository, give direct access. And weak configuration, like allowing root login or passwords at all, makes all of it easier. Once inside, an attacker often adds their own public key to authorized_keys, a quiet way back in even after passwords change, which is persistence. So during an investigation, check every authorized_keys file for keys you don't recognise.

**Time:** about 1:00

### 2.4 — Hardening SSH

**Show:** slide 2.4

**Do:** Edit `/etc/ssh/sshd_config`, set the two options, run `sudo systemctl restart ssh`, then test key login in a second terminal.

**Say:** You defend SSH mainly through its configuration file, slash-etc-slash-ssh-slash-sshd_config. Three settings matter. PermitRootLogin no means nobody logs in directly as root; administrators log in as themselves and use sudo, which is logged. PasswordAuthentication no means passwords aren't accepted at all, only keys, and that single setting defeats brute force, spraying, and credential stuffing, because there's nothing to guess. And PubkeyAuthentication yes allows key login. Restart the service to apply. One crucial warning: before turning off passwords, make sure your key login works, testing in a second session while the first stays open, or you can lock yourself out of a remote server. In your VM, a snapshot makes this safe. Add a firewall, fail2ban, and updates, which are next lesson, and the front door attackers knock on all day simply doesn't open.

**Time:** about 1:00

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: scp and sftp copy files over SSH, for evidence, and sometimes for attackers. Attackers guess passwords, steal keys, and plant their own key for persistence. And you harden SSH with PermitRootLogin no, PasswordAuthentication no, keys with passphrases, and updates. Next lesson, we bring every lesson in this course together to harden a whole Linux server.

**Time:** about 0:25
