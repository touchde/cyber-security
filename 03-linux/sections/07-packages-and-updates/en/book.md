# Section 7: Packages and Updates

> Covers chapter 7 in the [outline](../../../planning/outline.md).

## What You Will Learn

- How software is installed on Linux.
- The package manager, `apt`.
- Installing and removing software.
- Updating the whole system.
- Repositories, and where software comes from.
- Why updates are a security control.

## Before You Start

You need lesson 5 (you will use `sudo` here). This lesson is about getting software onto a Linux system and keeping it current, which is one of the single most important things you can do for security. You already ran these commands once, to update your VM in lesson 2; now you will understand them. The `apt` commands are shown in their real Ubuntu form, with the `dara@ubuntu:~$` prompt.

---

## 1. How Software Is Installed on Linux

On Windows or a phone, you install software by downloading an installer or opening an app store. Linux does it differently, and more safely, through a **package manager**: a built-in system that installs, updates, and removes software from trusted, central sources.

A **package** is a bundle containing a program and the information needed to install it, plus a list of its **dependencies** (other packages it needs to work; course 02's "mostly other people's code"). The package manager handles all of this for you: when you ask for a program, it works out what else that program needs, downloads everything, and installs it correctly. You rarely download a program from a random website, as you might on Windows, and that is a security advantage.

Why this matters for security:

- **Trusted source.** Software comes from the distribution's official **repositories** (topic 5), which are maintained and checked, not from random websites where a download could be tampered with (the supply-chain risk from Security Fundamentals, made concrete).
- **Signed and verified.** Packages are cryptographically signed, and the package manager checks the signature before installing, so you know a package really came from the distribution and was not altered (the hashing/signatures idea, studied in Cryptography).
- **One place to update.** Because all software is installed through one system, one command updates *everything* (topic 4), which is what makes patching manageable.

## 2. The Package Manager: apt

On Ubuntu (and Debian), the package manager is **`apt`** ("Advanced Package Tool"). You met it in lesson 2. It is how you do everything with software. Because installing system software is a privileged action, `apt` commands that change the system need **`sudo`** (lesson 5).

The two commands you always run together to start are:

```console
dara@ubuntu:~$ sudo apt update
Hit:1 http://archive.ubuntu.com/ubuntu jammy InRelease
Get:2 http://security.ubuntu.com/ubuntu jammy-security InRelease
Reading package lists... Done
```

**`apt update`** does *not* install anything. It refreshes `apt`'s list of what software and what versions are available, from the repositories. You run it first so `apt` knows the latest state. (This is the step that notices new security updates exist.) Other distributions use different package managers, `dnf` on Fedora/Red Hat, `pacman` on Arch, but the ideas are the same; Ubuntu's `apt` is what this course uses.

## 3. Installing and Removing Software

To **install** a program, use `apt install`:

```console
dara@ubuntu:~$ sudo apt install nmap
Reading package lists... Done
The following NEW packages will be installed:
  nmap
After this operation, 25.5 MB of additional disk space will be used.
Do you want to continue? [Y/n] y
...
Setting up nmap ...
```

`apt` worked out that `nmap` (a scanner you will use in later courses) needs certain other packages, downloaded them all from the repository, verified them, and installed them. You confirmed with `y`. To **remove** software, use `apt remove`:

```console
dara@ubuntu:~$ sudo apt remove nmap
```

A related command, `apt purge`, removes a program *and* its configuration files. And `apt autoremove` cleans up dependencies that nothing needs anymore. The security angle on removal is **attack surface**: software you do not use is still a liability (it can have vulnerabilities, and it is more to maintain), so part of hardening (lesson 12) is removing packages you do not need, the same "turn off what you are not using" idea as services, applied to installed software.

## 4. Updating the Whole System

Here is the most important security use of `apt`. To apply the latest updates, including **security patches**, to *every* installed package at once, you run two commands:

```console
dara@ubuntu:~$ sudo apt update        # refresh the list of available updates
dara@ubuntu:~$ sudo apt upgrade       # download and install them
The following packages will be upgraded:
  libssl3 openssh-server openssl ...
12 upgraded, 0 newly installed.
Do you want to continue? [Y/n] y
```

`apt update` refreshes the list; `apt upgrade` installs every available update. Because *all* your software was installed through `apt`, this single pair of commands patches the whole system, the kernel, the SSH server, the web server, the libraries, everything, in one go. That is the power of a package manager, and it is why patching on Linux is manageable.

This is not a minor housekeeping task; **it is one of the most effective security controls that exists.** Recall from Security Fundamentals and How Computers Work: most attacks exploit *known* vulnerabilities for which a fix already exists. Updating applies those fixes. A huge share of real-world breaches happen on systems that simply were not patched. Running `apt update && apt upgrade` regularly, or enabling automatic security updates, closes those known holes. If you remember one habit from this lesson: **keep the system updated.**

## 5. Repositories, and Where Software Comes From

Where does `apt` get software? From **repositories** (often shortened to **repos**): servers that hold collections of packages for the distribution. Ubuntu's official repositories are maintained by Canonical and the community, and the list of repositories your system trusts is configured on the machine. When you `apt install` something, `apt` fetches it from these trusted repos and verifies its signature.

This trust is the whole security model, and it has a flip side you must respect:

- **Stick to official repositories.** The default Ubuntu repos are curated and the packages are signed. This is the safe path.
- **Adding a third-party repository means trusting its owner.** You can add extra repositories (often called **PPAs** on Ubuntu) for software not in the official repos, but doing so tells your system to trust and install signed software from that source. If that source is malicious or compromised, you have invited their code onto your machine with root privileges. This is a real **supply-chain** risk (Security Fundamentals, and the Secure Development course).
- **Never pipe a script from the internet straight into your shell** without reading it (`curl ... | sudo bash` is a dangerous habit): you are running unknown code as root. Prefer packages from trusted repos.

So the convenience of easy installation rests on trusting your sources. For security, that means: prefer the official repos, add third-party sources only when you trust them and know why, and treat "add this repo and install" instructions with the same caution as running any untrusted code.

## 6. Why Updates Are a Security Control

Bringing the lesson together around its most important point: **package management is a security system, not just a convenience.** Every part of it is about safety:

- **Trusted, signed sources** stop you installing tampered software (integrity and authenticity).
- **One-command updates** make patching known vulnerabilities actually achievable, which is the single highest-impact defensive habit.
- **Easy removal** lets you shrink attack surface by deleting what you do not use.
- **Dependency tracking** means the whole chain of "other people's code" is managed and updatable, central to supply-chain security.

For the systems you will defend later, "is it patched?" is one of the first questions, and often the difference between safe and breached. For the systems you examine, outdated software is a red flag and a likely way in. And the attacker's side mirrors this: one of the first things an attacker checks on a machine is what software and versions are installed, looking for an unpatched program with a known exploit. Keeping software current, from trusted sources, quietly defeats a large fraction of all attacks.

You can now install, remove, and, most importantly, update software on Linux, and you understand why each of those is a security act. Next, we learn to combine commands into powerful pipelines, the skill that turns the commands you know into real analysis.

---

## Common Mistakes

**1. Running `apt upgrade` without `apt update` first.** `update` refreshes the list; without it, `upgrade` works from stale information. Run them together.

**2. Installing software from random websites.** Prefer the package manager and official repos, where packages are signed and verified. A downloaded installer could be tampered with.

**3. Adding third-party repositories carelessly.** Each one you add is a source you trust to run code as root. Add only sources you have a reason to trust.

**4. `curl ... | sudo bash`.** Piping an internet script straight into a root shell runs unknown code with full privileges. Read scripts first; prefer trusted packages.

**5. Treating updates as optional.** Most breaches exploit known, already-patched bugs. Not updating leaves those holes open. Update regularly.

## Summary

| Command / idea | Remember |
|---|---|
| Package manager | Installs/updates/removes software from trusted, signed sources (`apt` on Ubuntu) |
| `sudo apt update` | Refreshes the list of available packages/updates (installs nothing) |
| `sudo apt install <pkg>` | Installs a program and its dependencies, verified |
| `sudo apt remove` / `purge` / `autoremove` | Remove software / and its config / unused dependencies |
| `sudo apt upgrade` | Installs all available updates, the key patching command |
| Repositories (repos/PPAs) | Where packages come from; trust = the security model; prefer official |
| Updates = security | Patching known vulnerabilities is the highest-impact defensive habit |

## Check Your Understanding

1. What is a package manager, and why is installing through it safer than downloading from a website?
2. What does `sudo apt update` do, and why must it run before `apt upgrade`?
3. Which command installs a program and its dependencies? Which removes a program *and* its config files?
4. Why does keeping a system updated defeat such a large fraction of attacks?
5. What is a repository, and what is the risk of adding a third-party one?
6. Why is `curl ... | sudo bash` a dangerous habit?
7. From an attacker's view, why is outdated software on a machine valuable?

**Answers**

1. A built-in system that installs, updates, and removes software from trusted, central, signed sources. It is safer because packages come from curated, cryptographically verified repositories, not random websites where a download could be tampered with.
2. It refreshes apt's list of available software and updates from the repositories (it installs nothing). It must run first so `apt upgrade` works from the latest information about what updates exist.
3. `sudo apt install <pkg>` installs a program and its dependencies; `sudo apt purge <pkg>` removes a program and its configuration files (`apt remove` leaves the config).
4. Because most attacks exploit known vulnerabilities for which a fix already exists; updating applies those fixes, closing the holes. Many real breaches are on unpatched systems.
5. A server holding collections of packages for the distribution. Adding a third-party repo tells your system to trust and install signed code from that source with root privileges; if the source is malicious or compromised, you have invited their code onto your machine (a supply-chain risk).
6. It runs an unknown script from the internet directly as root, with full privileges, without you reading what it does. It is running untrusted code with the highest permissions.
7. Because an unpatched program may have a known, published exploit the attacker can use immediately, so checking installed software and versions is one of the first things they do.

## Practice

In your VM:

1. Run `sudo apt update` and read what it does (it refreshes the list, it does not install). Note that nothing is installed.
2. Install a small program: `sudo apt install tree`, confirm with `y`, then run `tree` in a directory to see it work. Then remove it with `sudo apt remove tree`.
3. Run `sudo apt upgrade`. How many packages does it want to upgrade? (These are your pending security and bug fixes.) Apply them, then take a VM snapshot named "patched".

### A Worked Example

1. `sudo apt update` prints lines like `Hit:` and `Get:` for each repository and ends with `Reading package lists... Done`; no package is installed, it only refreshed the list.
2. `sudo apt install tree` shows the NEW package `tree`, asks to continue (`y`), and installs it; `tree` then prints a directory as a visual tree. `sudo apt remove tree` uninstalls it.
3. `sudo apt upgrade` lists the packages to be upgraded (for example `openssh-server`, `openssl`, and others) and a count like `12 upgraded`; confirming with `y` installs all the pending fixes. Snapshot afterward so you have a clean, patched state to return to.
