---
title: "Linux for Security — Section 5: Users, Groups, and Permissions"
videos:
  1: Users, root, sudo, and Groups
  2: Permissions, chmod, chown, and Least Privilege
---

<!-- 1.1 -->
<!-- layout: title -->

# Users, Groups, and Permissions

## Video 1 · Users, root, sudo, and Groups

Linux for Security · Section 5

In this video, you will learn:

- Users, and the all-powerful root account
- Becoming root safely with `sudo`
- Groups

---

<!-- 1.2 -->

# Users and root

```console
dara@ubuntu:~$ id
uid=1000(dara) gid=1000(dara) groups=1000(dara),4(adm),27(sudo)
```

- `id` shows who you are: your **UID**, main group, and group memberships.
- One account is special: **root** (the **superuser**, **UID 0**), which can do **anything**, no permission checks apply to it.

**Root is the account every attacker wants.** Golden rule: **don't log in as root for everyday work** — least privilege.

---

<!-- 1.3 -->

# Becoming root safely: sudo

```console
dara@ubuntu:~$ apt install nginx
E: ... Permission denied
dara@ubuntu:~$ sudo apt install nginx
[sudo] password for dara:
```

**`sudo`** runs **one** command as root, after your password.

- You **stay a normal user**; each powerful action is deliberate and **logged** (audit trail).
- Only the **`sudo` group** may use it.

Misconfigured `sudo` is a classic way to escalate to root — give it **sparingly**.

---

<!-- 1.4 -->

# Groups

Managing each user one by one doesn't scale. A **group** is a named set of users; grant access to the group, add users to it.

- A team's shared folder is owned by a **group**.
- The **`sudo`** group is what lets a user run `sudo`.

This is **role-based access control** built into the OS. **Security check:** review *who is in powerful groups* — an attacker who joins `sudo` has quietly gained root.

---

<!-- 1.5 -->
<!-- layout: recap -->

# Recap: users, root, sudo, groups

- `id` shows who you are; **root (UID 0)** is all-powerful and the top target.
- **`sudo`** runs one command as root — deliberate, logged, kept to a small group.
- **Groups** = role-based access in the OS; watch who's in `sudo`.

**Next video:** reading and changing permissions, and least privilege.

---

<!-- 2.1 -->
<!-- layout: title -->

# Users, Groups, and Permissions

## Video 2 · Permissions, chmod, chown, and Least Privilege

Linux for Security · Section 5

In this video, you will learn:

- Reading the `rwx` permission string
- Changing permissions (`chmod`) and ownership (`chown`)
- Least privilege on the command line

---

<!-- 2.2 -->
<!-- layout: visual -->

# Reading a permission string

![A permission string: the first character is the type (- file, d directory), then three for the owner (rwx), three for the group, three for others.](../../../../assets/diagrams/03-linux/permissions.svg)

`-rw-r--r--` = file · owner read/write · group read · others read. **r**=read, **w**=write, **x**=execute. A **secret readable by "others"** is a classic vulnerability.

---

<!-- 2.3 -->

# Changing permissions: chmod

```console
dara@ubuntu:~$ chmod go-r secret.txt   # remove read from group+others
dara@ubuntu:~$ ls -l secret.txt
-rw------- 1 dara dara 12 2026-11-27 13:42 secret.txt
```

- **Symbolic:** who (`u g o a`) + `+`/`-` + perm. `go-r`.
- **Octal:** r=4, w=2, x=1, one digit per class. **`600`** = `rw-------` (private), **`755`** = `rwxr-xr-x` (program/dir).

Memorize **600** (secret) and **755** (program).

---

<!-- 2.4 -->

# Ownership: chown, and least privilege

```console
dara@ubuntu:~$ sudo chown dara:developers project.conf
```

**`chown owner:group`** sets who owns a file — needs `sudo`. Ownership matters as much as permissions (a root-owned file writable by others = danger).

**Least privilege on the command line:**

- Normal user by default; `sudo` only when needed.
- Tightest permissions that work — **never `777`**.
- Keep `sudo` small; check ownership.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: permissions and least privilege

- Permission string = type + owner + group + others, each **rwx**.
- **`chmod`** changes permissions (symbolic `go-r`, or octal `600`/`755`); **`chown`** changes the owner/group.
- **Least privilege:** normal user + `sudo`; tightest perms (never `777`); small powerful groups.
- This is where a compromised account is **contained** — or leads straight to root.

**Next lesson:** what is running on the system, processes and services.
