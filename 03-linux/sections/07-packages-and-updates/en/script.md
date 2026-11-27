# Section 7: Packages and Updates — Video Scripts

Two videos, about 8 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher runs the apt commands live in the Ubuntu VM.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Installing Software with apt | 1.1–1.5 | about 4 min |
| 2 | Updates, Repositories, and Security | 2.1–2.5 | about 4 min |

---

## Video 1 — Installing Software with apt

### 1.1 — Title

**Show:** slide 1.1

**Say:** You updated your VM back in lesson 2. Now let's understand what those commands do. This lesson is about getting software onto Linux and keeping it current, which is one of the most important things you can do for security. First, how installation works, and the apt commands to install and remove software.

**Time:** about 0:25

### 1.2 — How software is installed

**Show:** slide 1.2

**Say:** On Windows or a phone, you install software by downloading an installer or opening an app store. Linux does it differently, and more safely, through a package manager: a built-in system that installs, updates, and removes software from trusted, central sources. A package is a bundle with a program and the information to install it, plus a list of its dependencies, the other packages it needs, which is How Computers Work's "mostly other people's code". The package manager handles all of it: when you ask for a program, it works out what else it needs, downloads everything, verifies it, and installs it correctly. The security wins are big: software comes from the distribution's trusted, curated repositories, not random websites where a download could be tampered with; packages are cryptographically signed and the manager checks the signature before installing; and because everything goes through one system, one command updates everything.

**Time:** about 0:55

### 1.3 — The package manager: apt

**Show:** slide 1.3

**Do:** Run `sudo apt update`.

**Say:** On Ubuntu and Debian, the package manager is apt, Advanced Package Tool, which you met in lesson 2. Because installing system software is privileged, apt commands that change the system need sudo. The command to start with is apt update. Importantly, it does not install anything. It refreshes apt's list of what software and what versions are available, from the repositories, so apt knows the latest state, and this is the step that notices new security updates exist. Other distributions use different managers, dnf on Fedora, pacman on Arch, but the ideas are the same; Ubuntu's apt is what this course uses.

**Time:** about 0:45

### 1.4 — Installing and removing

**Show:** slide 1.4

**Do:** Run `sudo apt install nmap`, confirm with `y`, then `sudo apt remove nmap`.

**Say:** To install a program, use apt install. In the demo, apt worked out that nmap, a scanner you'll use later, needs certain other packages, downloaded them all from the repository, verified them, and installed them, after you confirmed with y. To remove software, use apt remove. A related command, apt purge, removes a program and its configuration files, and apt autoremove cleans up dependencies nothing needs anymore. The security angle on removal is attack surface: software you don't use is still a liability, because it can have vulnerabilities and it's more to maintain. So part of hardening is removing packages you don't need, the same "turn off what you're not using" idea as services, applied to installed software.

**Time:** about 0:50

### 1.5 — Recap

**Show:** slide 1.5

**Say:** So: a package manager installs from trusted, signed sources, not random sites. apt update refreshes the list, and apt install installs a program plus its dependencies. And remove what you don't use, because it's attack surface. Next, the single most important security use of apt, updating the whole system, plus repositories and trust.

**Time:** about 0:25

---

## Video 2 — Updates, Repositories, and Security

### 2.1 — Title

**Show:** slide 2.1

**Say:** In this video, the most important security use of the package manager: updating the whole system. Plus where software comes from, the trust that rests on it, and why updating is one of the highest-impact things you can do.

**Time:** about 0:20

### 2.2 — Update the whole system

**Show:** slide 2.2

**Do:** Run `sudo apt update`, then `sudo apt upgrade`, confirm with `y`.

**Say:** Here's the key. To apply the latest updates, including security patches, to every installed package at once, you run two commands: apt update to refresh the list, then apt upgrade to download and install them. Because all your software was installed through apt, this single pair patches the whole system, the kernel, the SSH server, the web server, the libraries, everything, in one go. That's the power of a package manager. And this is not minor housekeeping, it's one of the most effective security controls that exists. Recall from Security Fundamentals: most attacks exploit known vulnerabilities for which a fix already exists, and updating applies those fixes. A huge share of real breaches happen on systems that simply weren't patched. If you remember one habit from this lesson: keep the system updated.

**Time:** about 0:55

### 2.3 — Repositories, and trust

**Show:** slide 2.3

**Say:** Where does apt get software? From repositories, or repos: servers that hold packages for the distribution. Ubuntu's official repos are maintained by Canonical and the community, and the list your system trusts is configured on the machine. When you install something, apt fetches it from these trusted repos and verifies its signature. This trust is the whole security model, and it has a flip side you must respect. Stick to official repositories, which are curated and signed, the safe path. Adding a third-party repository, often called a PPA on Ubuntu, means trusting its owner to run signed code on your machine as root, and if that source is malicious or compromised, you've invited their code in, a real supply-chain risk. And never pipe a script from the internet straight into your shell, curl piped into sudo bash, because that runs unknown code as root. Prefer packages from trusted repos.

**Time:** about 0:55

### 2.4 — Updates are a security control

**Show:** slide 2.4

**Say:** So let's be clear about the big picture: package management is a security system, not just a convenience. Trusted, signed sources stop you installing tampered software. One-command updates make patching known vulnerabilities actually achievable, which is the single highest-impact defensive habit. Easy removal lets you shrink attack surface by deleting what you don't use. And dependency tracking means the whole chain of other people's code is managed and updatable, central to supply-chain security. For the systems you'll defend later, "is it patched?" is one of the first questions, and often the difference between safe and breached. And the attacker's side mirrors this: one of the first things they check on a machine is what software and versions are installed, hunting for an unpatched program with a known exploit.

**Time:** about 0:55

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: apt update and apt upgrade patch the whole system, the top defensive habit. Repositories are where software comes from, and trust is the model, so prefer official and add third-party sources with care. Package management is really a security system: signed, updatable, removable. And "is it patched?" is the question that often decides safe versus breached. You can now install, remove, and update software, and you understand why each is a security act. Next lesson, we learn to combine commands into pipelines, the skill that turns the commands you know into real analysis.

**Time:** about 0:30
