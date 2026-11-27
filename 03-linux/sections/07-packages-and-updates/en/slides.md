---
title: "Linux for Security — Section 7: Packages and Updates"
videos:
  1: Installing Software with apt
  2: Updates, Repositories, and Security
---

<!-- 1.1 -->
<!-- layout: title -->

# Packages and Updates

## Video 1 · Installing Software with apt

Linux for Security · Section 7

In this video, you will learn:

- How software is installed on Linux
- The package manager `apt`
- Installing and removing software

---

<!-- 1.2 -->

# How software is installed

Not from random websites, through a **package manager**: installs, updates, and removes software from **trusted, central sources**.

- A **package** = a program + its **dependencies** (other packages it needs).
- The manager works out, downloads, verifies, and installs everything.

**Security wins:** trusted **source**, cryptographically **signed** and verified, and **one place to update everything**.

---

<!-- 1.3 -->

# The package manager: apt

On Ubuntu, the package manager is **`apt`**. Changing the system needs **`sudo`**.

```console
dara@ubuntu:~$ sudo apt update
Hit:1 http://archive.ubuntu.com/ubuntu jammy InRelease
Reading package lists... Done
```

**`apt update`** installs nothing — it **refreshes the list** of available software and updates. Run it first. (This is where new security updates are noticed.)

---

<!-- 1.4 -->

# Installing and removing

```console
dara@ubuntu:~$ sudo apt install nmap
The following NEW packages will be installed:
  nmap
Do you want to continue? [Y/n] y
```

- **`apt install <pkg>`** — program + dependencies, verified.
- **`apt remove`** / **`purge`** (also config) / **`autoremove`** (unused deps).

**Removal = attack surface:** software you don't use is still a liability. Part of hardening is removing what you don't need.

---

<!-- 1.5 -->
<!-- layout: recap -->

# Recap: installing with apt

- A **package manager** installs from trusted, **signed** sources, not random sites.
- **`apt update`** refreshes the list; **`apt install`** installs a program + its dependencies.
- **Remove** what you don't use — it's attack surface.

**Next video:** system updates, repositories, and why updating is a top security control.

---

<!-- 2.1 -->
<!-- layout: title -->

# Packages and Updates

## Video 2 · Updates, Repositories, and Security

Linux for Security · Section 7

In this video, you will learn:

- Updating the whole system
- Repositories and the trust model
- Why updates are a security control

---

<!-- 2.2 -->

# Update the whole system

```console
dara@ubuntu:~$ sudo apt update     # refresh the list
dara@ubuntu:~$ sudo apt upgrade    # install all updates
12 upgraded, 0 newly installed.
```

Because **all** software came through `apt`, this pair patches **everything** at once, kernel, SSH, web server, libraries.

> **One of the most effective security controls that exists.** Most attacks exploit **known** bugs with an existing fix. Keep the system updated.

---

<!-- 2.3 -->
<!-- layout: warning -->

# Repositories, and trust

`apt` fetches from **repositories** (repos): servers of signed packages. Trust is the whole model.

- **Stick to official repos** (curated, signed), the safe path.
- **Adding a third-party repo (PPA) = trusting its owner** to run code as root, a **supply-chain** risk.
- **Never `curl ... | sudo bash`** — that runs unknown code as root.

Prefer official packages; treat "add this repo" like running untrusted code.

---

<!-- 2.4 -->

# Updates are a security control

Package management is a **security system**, not just convenience:

- **Signed sources** stop tampered software.
- **One-command updates** make patching achievable, the highest-impact habit.
- **Easy removal** shrinks attack surface.
- **Dependency tracking** manages the whole supply chain.

Defender's first question: **"is it patched?"** Attacker's first check: **what's outdated?**

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: updates and security

- **`apt update && apt upgrade`** patches the whole system, the top defensive habit.
- **Repositories**: trust is the model, prefer official, add third-party sources with care.
- Package management = a **security system**: signed, updatable, removable.
- "Is it patched?" is the question that often decides safe vs breached.

**Next lesson:** combining commands into pipelines, where the real power begins.
