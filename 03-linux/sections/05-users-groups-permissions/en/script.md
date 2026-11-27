# Section 5: Users, Groups, and Permissions — Video Scripts

Two videos, about 9 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher types the commands live in the Ubuntu VM.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Users, root, sudo, and Groups | 1.1–1.5 | about 4.5 min |
| 2 | Permissions, chmod, chown, and Least Privilege | 2.1–2.5 | about 4.5 min |

---

## Video 1 — Users, root, sudo, and Groups

### 1.1 — Title

**Show:** slide 1.1

**Say:** This is one of the most important lessons in the course for security, because permissions are how Linux enforces who may do what. We start with users, the all-powerful root account, how to use root power safely with sudo, and groups.

**Time:** about 0:25

### 1.2 — Users and root

**Show:** slide 1.2

**Do:** Run `id`.

**Say:** Every Linux system has user accounts, and every file and process belongs to a user. You're the user dara, and the id command shows who you are: your user ID, or UID, your main group, and the groups you belong to. One account is special: root, also called the superuser, with UID 0. Root can do anything, read and change any file, kill any process, install software, reconfigure the system, and there are no permission checks for root; it's above them all. This is the account every attacker wants, because controlling root means controlling the whole machine. So a golden rule of Linux: don't log in as root, and don't run as root for everyday work. You work as a normal, limited user and step up to root only for the task that needs it. That's least privilege in daily practice, and it's why malware running as dara can only damage dara's things, not the whole system.

**Time:** about 0:55

### 1.3 — Becoming root safely: sudo

**Show:** slide 1.3

**Do:** Run `apt install nginx` (fails), then `sudo apt install nginx`.

**Say:** So if you don't run as root, how do you do things that need root power, like installing software? You use sudo, superuser do: you put sudo in front of a command, and that one command runs with root power after you type your password. In the demo, installing software fails as a normal user, but adding sudo and the password lets that single command run as root. This is exactly the right design. You stay a normal user by default, so a mistake has limited blast radius. Each powerful action is deliberate, you type sudo, which makes you pause. And it's logged, every sudo command is recorded, so there's an audit trail of who did what with root power. Only users in the sudo group may use sudo. And a warning: because sudo is the bridge to root, attackers hunt for ways to abuse it, misconfigured sudo rules are a classic way to escalate from a normal user to root. Treat sudo access as the keys to the machine, and give it sparingly.

**Time:** about 1:00

### 1.4 — Groups

**Show:** slide 1.4

**Say:** Managing permissions for every user one by one doesn't scale, so Linux uses groups: a named collection of users. A file can grant access to a whole group at once, and adding a user to the group gives them that access. You saw your groups in id: dara belongs to its own group, plus adm and sudo. Groups are how access is organized: a team's shared folder is owned by a group, membership of the sudo group is what lets a user run sudo, and special groups control access to devices and logs. This is role-based access control built right into the operating system: you grant permissions to a group, then add or remove users, instead of editing each file for each person. And for security, reviewing who is in powerful groups, especially sudo, is a basic check, an attacker who adds themselves to the sudo group has quietly given themselves root.

**Time:** about 0:55

### 1.5 — Recap

**Show:** slide 1.5

**Say:** So: id shows who you are, and root, UID zero, is all-powerful and the top target. sudo runs one command as root, deliberately, logged, and kept to a small group. And groups give you role-based access in the OS, so watch who's in sudo. Next, the heart of it: reading and changing file permissions, and applying least privilege.

**Time:** about 0:30

---

## Video 2 — Permissions, chmod, chown, and Least Privilege

### 2.1 — Title

**Show:** slide 2.1

**Say:** Now the core of the lesson: how Linux writes down who may do what, in the permission string, and how you change it with chmod and chown, all tied to least privilege.

**Time:** about 0:20

### 2.2 — Reading a permission string

**Show:** slide 2.2

**Say:** Every file and directory has permissions, shown in the first column of ls -l. Take the string dash-rw-r--r--. Read it in four parts, as the diagram shows. The first character is the type: a dash for a normal file, a d for a directory. Then three characters for what the owner may do, three for the group, and three for everyone else, called others. Within each group of three, the letters are always in the order r, w, x: r is read, view the contents; w is write, change the file; x is execute, run it as a program. A dash means that permission isn't granted. So dash-rw-r--r-- reads: a file where the owner can read and write, and the group and everyone else can only read. Reading this fluently is a core skill, and a security one, because wrong permissions, especially a secret file readable by others, are one of the most common real vulnerabilities.

**Time:** about 1:00

### 2.3 — Changing permissions: chmod

**Show:** slide 2.3

**Do:** Run `chmod go-r secret.txt`, then `ls -l`, then `chmod 600` and `chmod 755`.

**Say:** To change permissions, use chmod, change mode, and there are two ways to write it. Symbolic is readable: say who, u for owner, g for group, o for others, a for all, then plus or minus to add or remove, then the permission. So go-r means from group and others, remove read, which makes a secret file readable only by its owner. Numeric, or octal, is compact and very common: each group of three is a single digit, adding read is 4, write is 2, execute is 1. So rw is 6, r is 4, rwx is 7, r-x is 5. Three digits set owner, group, and others at once. chmod 600 means rw-------, owner read and write and nobody else. chmod 755 means rwxr-xr-x, the usual permissions for a program or directory. Memorize two: 600 for a private file, and 755 for a program or directory.

**Time:** about 0:55

### 2.4 — Ownership, and least privilege

**Show:** slide 2.4

**Say:** Permissions decide what the owner, group, and others can do, so who the owner and group actually are matters just as much. chown, change owner, changes them, and because that's powerful, it usually needs sudo. The form is owner colon group. Ownership is central to security: a file owned by root but writable by others is dangerous, and attackers look for root-owned files they can write to, a path to privilege escalation. Pull it together with least privilege. Work as a normal user and use sudo only when needed. Give files the tightest permissions that still work, and never use 777, which makes a file readable, writable, and executable by everyone, one of the most common and dangerous mistakes. Keep powerful groups small. And check ownership. Getting these right is the difference between a system where one compromised account is contained, and one where it leads straight to root.

**Time:** about 1:00

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: the permission string is type plus owner, group, and others, each rwx. chmod changes permissions, symbolically like go-r, or in octal like 600 and 755. chown changes who owns the file. And least privilege means working as a normal user with sudo, giving the tightest permissions that work, never 777, and keeping powerful groups small. This is exactly where a compromised account is either contained or leads straight to root. You now hold the controls. Next lesson, we look at what's actually running on the system: processes and services.

**Time:** about 0:30
