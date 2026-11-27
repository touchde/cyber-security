---
title: "Linux for Security — Section 4: Files, Text, and Editors"
videos:
  1: Creating, Moving, and Reading Files
  2: Editing, Wildcards, Finding, and Timestamps
---

<!-- 1.1 -->
<!-- layout: title -->

# Files, Text, and Editors

## Video 1 · Creating, Moving, and Reading Files

Linux for Security · Section 4

In this video, you will learn:

- Creating, copying, moving, and deleting files
- Why `rm` is dangerous
- Reading files: `cat`, `less`, `head`, `tail`

---

<!-- 1.2 -->

# Create, copy, move, delete

```console
dara@ubuntu:~$ touch report.txt
dara@ubuntu:~$ cp report.txt report-backup.txt
dara@ubuntu:~$ mv report-backup.txt archive/
```

- **`touch`** create an empty file · **`cp <from> <to>`** copy
- **`mv`** move — and **rename** (`mv old new`) · **`mkdir`** make a directory

---

<!-- 1.3 -->
<!-- layout: warning -->

# `rm` is permanent

```console
dara@ubuntu:~$ rm report.txt
```

- **No recycle bin, no undo.** `rm file` deletes it immediately.
- **`rm -r folder`** deletes the folder *and everything in it*.
- `rm -rf /` can wipe a whole system.

**Always read an `rm` before pressing Enter.** Destructive commands are what an attacker (or a slip) uses to destroy data. (From course 02: the bytes may still be recoverable until overwritten.)

---

<!-- 1.4 -->

# Reading files

```console
dara@ubuntu:~$ cat log.txt        # the whole file
dara@ubuntu:~$ head -2 log.txt    # the top
line 1
line 2
dara@ubuntu:~$ tail -2 log.txt    # the bottom
line 4
line 5
```

- **`cat`** whole file (floods on big files) · **`less`** scroll a big file (`q` quit, `/` search)
- **`head`** top · **`tail`** bottom — **`tail` = most recent** (logs). `tail -f` follows live (lesson 10).

A SOC/forensic analyst lives in these four.

---

<!-- 1.5 -->
<!-- layout: recap -->

# Recap: create, move, read

- **`touch`/`cp`/`mv`/`rm`** create/copy/move-or-rename/**delete (permanent!)**.
- Read **`rm`** before you run it.
- **`cat`/`less`/`head`/`tail`** read files; `tail` shows the newest lines, the heart of reading logs.

**Next video:** editing, wildcards, finding files, and timestamps.

---

<!-- 2.1 -->
<!-- layout: title -->

# Files, Text, and Editors

## Video 2 · Editing, Wildcards, Finding, and Timestamps

Linux for Security · Section 4

In this video, you will learn:

- Editing a file with `nano`
- Wildcards
- `find`, and file timestamps as evidence

---

<!-- 2.2 -->

# Editing a file: nano

```console
dara@ubuntu:~$ nano notes.txt
```

A beginner-friendly terminal editor. `^` = **Ctrl**:

- **`Ctrl+O`** then Enter: save · **`Ctrl+X`**: exit
- **`Ctrl+K`/`Ctrl+U`**: cut / paste a line · **`Ctrl+W`**: search

(You'll also meet **`vim`** on servers, powerful but harder; `nano` is enough now.)

**Why it matters:** hardening a server (lesson 12) is largely *editing config files in `/etc`*, and attackers edit those same files.

---

<!-- 2.3 -->

# Wildcards

```console
dara@ubuntu:~$ ls *.txt
log.txt  note1.txt  note2.txt  report.txt
```

- **`*`** any sequence: `*.txt`, `report*`
- **`?`** one character: `note?.txt`
- **`[...]`** one from a set: `note[12].txt`

Work with any command: `cp *.txt archive/`, `rm *.log`. **Powerful and dangerous** — a `*` in an `rm` can delete far more than you meant.

---

<!-- 2.4 -->
<!-- layout: table -->

# Finding files, and timestamps

```console
dara@ubuntu:~$ find . -name "*.txt"
./note1.txt   ./log.txt   ./archive/report-backup.txt
```

`find <where> -name "<pattern>"` searches recursively. Also by time (`-mtime -1`), size, owner — core for investigation.

Every file tracks **MAC times**:

| Time | Changes when |
|---|---|
| **Modify** | content edited |
| **Access** | content read |
| **Change** | metadata changed |

Forensics builds a **timeline** from these; attackers **timestomp** to hide, so cross-check.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: edit, wildcard, find, time

- **`nano`** edits files (`Ctrl+O` save, `Ctrl+X` exit); config lives in files.
- **Wildcards** (`*`, `?`, `[...]`) act on many files — powerful, and risky with `rm`.
- **`find . -name`** locates files anywhere; also by time/size/owner.
- **Timestamps** (MAC times) are forensic evidence; attackers can fake them.

**Next lesson:** who is allowed to do all this, users, groups, and permissions.
