# Section 5: Users, Groups, and Permissions

> Covers chapter 5 in the [outline](../../../planning/outline.md).

## What You Will Learn

- Users, and the all-powerful root account.
- Becoming root safely with `sudo`.
- Groups.
- Reading permissions: the `rwx` string.
- Changing permissions with `chmod`.
- Changing ownership with `chown`.
- Least privilege on the command line.

## Before You Start

You need lessons 3–4 (moving around, and working with files), and the ideas of users, root, and least privilege from Security Fundamentals (lesson 7) and How Computers Work (lesson 5). This lesson is where those ideas become real commands you run. It is one of the most important lessons in the course for security: permissions are how Linux enforces who may do what, and getting them wrong is a classic vulnerability. All output uses the `dara@ubuntu:~$` prompt.

---

## 1. Users, and the root Account

Every Linux system has **user accounts**, and every process and file belongs to a user (How Computers Work, lesson 5). You are the user `dara`. The command `id` shows who you are:

```console
dara@ubuntu:~$ id
uid=1000(dara) gid=1000(dara) groups=1000(dara),4(adm),27(sudo)
```

- **`uid=1000(dara)`** is your user ID and name. Normal users start at 1000.
- **`gid`** and **`groups`** are the groups you belong to (topic 3).

One account is special: **root**, also called the **superuser**, with **UID 0**. Root can do *anything*, read and change any file, kill any process, install software, reconfigure the system. There are no permission checks for root; it is above them all. This is the account every attacker wants, because controlling root means controlling the whole machine (How Computers Work's privilege escalation).

Because root is so powerful, a golden rule of Linux is: **do not log in as root, and do not run as root for everyday work.** You work as a normal, limited user (`dara`), and step up to root only for the specific task that needs it, using `sudo` (topic 2). This is least privilege (Security Fundamentals, lesson 7) in daily practice, and it is why a mistake or a piece of malware running as `dara` can only damage `dara`'s things, not the whole system.

## 2. Becoming root Safely: sudo

If you do not run as root, how do you do the things that need root power, install software, edit a system file? You use **`sudo`** ("superuser do"): you put `sudo` in front of a command, and that *one* command runs with root power, after you type your password.

```console
dara@ubuntu:~$ apt install nginx
E: Could not open lock file /var/lib/dpkg/lock-frontend - Permission denied
dara@ubuntu:~$ sudo apt install nginx
[sudo] password for dara:
...
```

The first attempt failed, a normal user cannot install system software. Adding `sudo` and your password let that single command run as root. This is exactly the right design:

- **You stay a normal user** by default, so a bad click or a mistake has limited blast radius.
- **Each powerful action is deliberate:** you type `sudo`, which makes you pause and think.
- **It is logged.** Every `sudo` command is recorded (lesson 10), so there is an audit trail of who did what with root power, important for both operations and investigations.

Only users in the **`sudo` group** (which you saw in your `id` output) may use `sudo`; that is how an administrator grants trusted users controlled root access. A security warning that follows directly: because `sudo` is the bridge to root, attackers hunt for ways to abuse it, misconfigured `sudo` rules are a classic way to escalate from a normal user to root (the Pentesting course, 13). Treat `sudo` access as the keys to the machine, and give it sparingly.

## 3. Groups

Managing permissions for every user one by one does not scale (the same problem Security Fundamentals raised with roles). Linux solves it with **groups**: a named collection of users. A file or resource can grant access to a whole group at once, and adding a user to the group gives them that access.

You saw your groups in `id`: `dara` belongs to its own group `dara`, plus `adm` and `sudo`. Groups are how access is organized on a real system:

- A **shared folder** for a team is owned by a group; everyone in the group can use it, and nobody else.
- Membership of the **`sudo`** group (topic 2) is what lets a user run `sudo`.
- Special groups control access to devices, logs, and services.

This is **role-based access control** (Security Fundamentals, lesson 7) built into the operating system: you grant permissions to a group (a role), then add or remove users from it, instead of editing each file's access for each person. For security, reviewing *who is in powerful groups* (especially `sudo`) is a basic check, an attacker who adds themselves to the `sudo` group has quietly given themselves root.

## 4. Reading Permissions: rwx

Now the heart of the lesson. Every file and directory has **permissions** that say who may do what with it. The long listing shows them in the first column:

```console
dara@ubuntu:~$ ls -l secret.txt
-rw-r--r-- 1 dara dara 12 2026-11-27 13:42 secret.txt
```

That `-rw-r--r--` is the permission string. Read it in four parts (course 02, lesson 7 introduced this; here is the full rule):

![Reading a permission string: the first character is the file type (- for a file, d for a directory), then three characters for the owner (rwx = read, write, execute), three for the group, and three for everyone else.](../../../../assets/diagrams/03-linux/permissions.svg)

- **1st character:** the **type**. `-` is a normal file, `d` is a directory.
- **Next three (`rw-`):** what the **owner** may do.
- **Next three (`r--`):** what the **group** may do.
- **Last three (`r--`):** what **everyone else** ("others") may do.

Within each group of three, the letters are always in the order **r**, **w**, **x**:

- **`r` (read):** view the file's contents (or list a directory).
- **`w` (write):** change the file (or add/remove files in a directory).
- **`x` (execute):** run the file as a program (or enter a directory).

A dash means that permission is *not* granted. So `-rw-r--r--` reads: a file, where the owner can read and write, and the group and everyone else can only read. After `ls -l`, the two names (`dara dara`) are the file's **owner** and **group** (topic 6). Reading this string fluently is a core Linux skill, and a core security skill: wrong permissions, especially a secret file readable by "others", are one of the most common real vulnerabilities.

## 5. Changing Permissions: chmod

To change a file's permissions, use **`chmod`** ("change mode"). There are two ways to write the change, and you should know both.

**Symbolic** is readable: say *who* (`u`=owner/user, `g`=group, `o`=others, `a`=all), then `+`/`-` (add/remove), then the permission. To stop the group and others reading a secret file:

```console
dara@ubuntu:~$ ls -l secret.txt
-rw-r--r-- 1 dara dara 12 2026-11-27 13:42 secret.txt
dara@ubuntu:~$ chmod go-r secret.txt
dara@ubuntu:~$ ls -l secret.txt
-rw------- 1 dara dara 12 2026-11-27 13:42 secret.txt
```

`go-r` means "from group and others, remove read." Now only the owner can read it, the right permissions for a secret.

**Numeric (octal)** is compact and very common: each group of three permissions is a single digit, adding **r=4, w=2, x=1**:

- `rw-` = 4+2 = **6**; `r--` = **4**; `rwx` = 4+2+1 = **7**; `r-x` = 4+1 = **5**; `---` = **0**.

So three digits set owner, group, and others at once. `chmod 600` means `rw-------` (owner read/write, nobody else), and `chmod 755` means `rwxr-xr-x` (owner all, group and others read and execute, the usual permissions for a program or a directory):

```console
dara@ubuntu:~$ chmod 600 secret.txt      # rw------- : private to the owner
dara@ubuntu:~$ chmod 755 run.sh          # rwxr-xr-x : runnable program
dara@ubuntu:~$ ls -l run.sh
-rwxr-xr-x 1 dara dara 20 2026-11-27 13:42 run.sh
```

Two numbers to memorize because you will use them constantly: **600** (private file: only the owner) and **755** (program or directory anyone may use). Getting `chmod` right is how you protect secrets and how you *avoid* the classic mistake of leaving a sensitive file world-readable.

## 6. Changing Ownership: chown

Permissions decide what the *owner*, *group*, and *others* can do, so who the owner and group **are** matters just as much. **`chown`** ("change owner") changes them. Because changing a file's owner is a powerful action, it usually needs `sudo`:

```console
dara@ubuntu:~$ sudo chown dara:developers project.conf
```

This sets the owner to `dara` and the group to `developers` (the form is `owner:group`). Now the `rw-` owner permissions apply to `dara`, and the group permissions to anyone in `developers`.

Ownership is central to security:

- A file owned by **root** but writable by others is dangerous: a normal user could change a file the system trusts.
- Attackers sometimes change ownership of files they drop, or look for files owned by root that they can write to (a path to privilege escalation).
- When investigating, *who owns a file* is a clue: a web page file suddenly owned by an unexpected user can indicate a compromise.

Together, `chmod` (what each class may do) and `chown` (who the owner and group are) are the two controls that enforce every file's access. They are the practical, daily form of the access-control ideas from Security Fundamentals.

## 7. Least Privilege on the Command Line

Pull the lesson together with the principle that runs through all of it: **least privilege** (Security Fundamentals, lesson 7) — give each user, file, and process only the access it needs, and no more. On the Linux command line, that means concrete habits:

- **Work as a normal user; use `sudo` only when needed.** Never run everyday commands, or browse, as root. Elevate for one task, then drop back.
- **Give files the tightest permissions that still work.** A secret is `600`, readable only by its owner. Do not make things `777` (readable, writable, and executable by everyone) to "make it work", that is one of the most common and dangerous mistakes, and a gift to an attacker.
- **Keep powerful groups small.** Few users in `sudo`; review the list.
- **Check ownership.** Sensitive files owned and writable only by the right account.

Getting these right is not busywork; it is the difference between a system where a single compromised account is contained, and one where it leads straight to root. Most Linux hardening (lesson 12) and much of what an attacker probes for come down to these permission and ownership decisions. You now hold the controls.

You can now manage identity and access on a Linux system: see who you are, use root power safely through `sudo`, understand and change file permissions and ownership, and apply least privilege. Next, we look at what is *running* on the system: processes and services.

---

## Common Mistakes

**1. Running as root for everyday work.** It removes every safety check, so one mistake or one piece of malware can destroy the whole system. Work as a normal user; use `sudo` per task.

**2. Using `chmod 777` to "fix" a problem.** It makes a file readable, writable, and executable by everyone, a serious hole. Grant the least access that works (often `600` or `644`).

**3. Misreading the permission string.** It is type + owner + group + others, each `rwx`. Confusing the three classes leads to leaving secrets exposed.

**4. Forgetting that ownership matters as much as permissions.** `rw-` on the owner is only safe if the *right* account owns the file. Check `chown` too.

**5. Handing out `sudo` freely.** Membership of the `sudo` group is root access. Keep it small and review it; it is a top target for attackers.

## Summary

| Command / idea | Remember |
|---|---|
| `id` | Shows your user, group, and group memberships |
| root (UID 0) | The all-powerful superuser; the account every attacker wants |
| `sudo` | Run one command as root, with your password; logged; keep the group small |
| Groups | Named sets of users; role-based access built into the OS |
| `-rwxr-xr-x` | type + owner(rwx) + group(rwx) + others(rwx); r=read, w=write, x=execute |
| `chmod` | Change permissions: symbolic (`go-r`) or octal (`600`, `755`) |
| `chown owner:group` | Change a file's owner and group (needs `sudo`) |
| Least privilege | Normal user by default; tightest permissions that work; small powerful groups |

## Check Your Understanding

1. What is root, what is its UID, and why is it the account attackers want most?
2. Why work as a normal user and use `sudo`, instead of logging in as root?
3. In the string `-rw-r-----`, what can the owner, the group, and others each do?
4. Convert `chmod 640` into the `rwx` string it produces.
5. What is the difference between what `chmod` controls and what `chown` controls?
6. Why is `chmod 777` on a sensitive file dangerous?
7. Give two least-privilege habits on the Linux command line.

**Answers**

1. Root (the superuser) is the all-powerful account with UID 0; it bypasses all permission checks. Attackers want it because controlling root means controlling the entire machine.
2. So everyday mistakes and any malware run with limited power (least privilege), and each powerful action is deliberate and logged. Running as root removes all those safeguards.
3. Owner: read and write (`rw-`). Group: read only (`r--`). Others: nothing (`---`).
4. `640` = `rw-r-----`: owner read/write (6), group read (4), others nothing (0).
5. `chmod` controls what the owner, group, and others are each allowed to do (read/write/execute); `chown` controls who the owner and group actually are.
6. Because `777` is `rwxrwxrwx`, everyone can read, write, and execute it. Anyone on the system (or an attacker) could read a secret or replace the file. Grant the least access that works instead.
7. Any two: work as a normal user and use `sudo` only when needed; give files the tightest permissions that still work (e.g. `600` for secrets, not `777`); keep powerful groups like `sudo` small; check that sensitive files are owned by the right account.

## Practice

In your VM, in a scratch directory:

1. Run `id` and note your user, your main group, and whether you are in the `sudo` group.
2. Create `secret.txt` with a line of text. Run `ls -l` and read its permission string aloud: what can the owner, group, and others do? Then run `chmod 600 secret.txt` and confirm the string became `-rw-------`.
3. Create `run.sh` with two lines (`#!/bin/bash` and `echo hi`), make it executable with `chmod 755 run.sh`, and confirm the string shows `x` for owner, group, and others.

### A Worked Example

1. `id` → `uid=1000(dara) gid=1000(dara) groups=1000(dara),4(adm),27(sudo)`: user `dara`, main group `dara`, and yes, in `sudo` (so `dara` can use `sudo`).
2. A new `secret.txt` shows `-rw-r--r--`: owner read/write, group read, others read, so *everyone* can read it, bad for a secret. After `chmod 600 secret.txt` it reads `-rw-------`: only the owner can read or write. Fixed.
3. `chmod 755 run.sh` gives `-rwxr-xr-x`: the owner can read, write, and execute; group and others can read and execute. The `x` flags make it runnable as a program.
