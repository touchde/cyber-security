# Section 4: Files, Text, and Editors

> Covers chapter 4 in the [outline](../../../planning/outline.md).

## What You Will Learn

- Creating, copying, moving, and deleting files.
- Looking inside files with `cat`, `less`, `head`, and `tail`.
- Editing a file with `nano`.
- Wildcards.
- Finding files with `find`.
- File timestamps, and what they tell an investigator.

## Before You Start

You need lesson 3: you can move around the file system and list files. This lesson is about working *with* files. Type every command in your Ubuntu VM. Some commands here **delete** files, `rm` has no undo and no trash, so if you are nervous, take a snapshot (lesson 2) first; on your own practice files, nothing matters. All output is shown with the `dara@ubuntu:~$` prompt.

---

## 1. Creating, Copying, Moving, and Deleting Files

Four commands cover the basic life of a file. Work in a scratch directory so nothing important is at risk:

```console
dara@ubuntu:~$ touch report.txt
dara@ubuntu:~$ cp report.txt report-backup.txt
dara@ubuntu:~$ mkdir archive
dara@ubuntu:~$ mv report-backup.txt archive/
dara@ubuntu:~$ ls archive
report-backup.txt
```

- **`touch report.txt`** creates an empty file (or updates a file's timestamp if it already exists, topic 6).
- **`cp report.txt report-backup.txt`** copies: `cp <from> <to>`. Now there are two files.
- **`mkdir archive`** makes a new directory.
- **`mv report-backup.txt archive/`** moves the file into `archive`. `mv` also **renames**: `mv old.txt new.txt` renames a file in place.

Deleting is **`rm`**, and it deserves a warning of its own:

```console
dara@ubuntu:~$ rm report.txt
```

> **`rm` is permanent.** There is no recycle bin and no "undo". `rm file` deletes the file immediately. `rm -r folder` deletes a folder and *everything inside it*. The command `rm -rf /` (or a careless variable that expands to it) can wipe a whole system. Always read an `rm` command before pressing Enter, and never run one you do not fully understand.

That danger is also a security point: destructive commands are exactly what an attacker, or a mistaken administrator, uses to destroy evidence or data. Knowing precisely what `rm` does, and respecting it, is part of working safely. (And, from course 02, remember that `rm` usually only unlinks the file; the bytes may still be recoverable by forensics until overwritten.)

## 2. Looking Inside Files: cat, less, head, and tail

To read a file's contents without opening an editor, four commands cover every need. Here is a small log file:

```console
dara@ubuntu:~$ cat log.txt
line 1
line 2
line 3
line 4
line 5
```

- **`cat log.txt`** prints the *whole* file at once. Great for short files; for a huge log it floods your screen.
- **`less log.txt`** opens a long file for scrolling (arrow keys or Page Up/Down; `q` to quit; `/word` to search). This is how you read large files, especially logs.
- **`head`** shows the *top* of a file, **`tail`** shows the *bottom*. Both default to 10 lines; `-N` sets the count:

```console
dara@ubuntu:~$ head -2 log.txt
line 1
line 2
dara@ubuntu:~$ tail -2 log.txt
line 4
line 5
```

These are everyday tools, and they are central to security work. Logs (lesson 10) are files, and you read them constantly: `tail` shows the *most recent* entries (what just happened), `head` the oldest, `less` lets you scroll and search a big log, and `tail -f` (which you will meet in lesson 10) *follows* a log live as new lines arrive. A SOC analyst reading an auth log, or a forensic analyst reading a system log, lives in these four commands.

## 3. Editing a File: nano

To change a file's contents, you need a **text editor** in the terminal. Linux has several; the friendliest for beginners is **`nano`**. Open (or create) a file by name:

```console
dara@ubuntu:~$ nano notes.txt
```

This fills the screen with the nano editor. You type normally, and the bar at the bottom lists the commands, where `^` means the **Ctrl** key:

- **`Ctrl+O`** then Enter: save ("write Out").
- **`Ctrl+X`**: exit.
- **`Ctrl+K`** / **`Ctrl+U`**: cut / paste a line.
- **`Ctrl+W`**: search.

That is enough to edit any file. (You will also hear of **`vim`**, a far more powerful but harder editor that is everywhere on servers; learning the basics of `vim` later is worthwhile, but `nano` is all you need now.) Editing files matters in security because configuration lives in files: hardening a server (lesson 12) is largely *editing config files* in `/etc`, line by line, and an attacker who gains access often edits those same files to weaken defenses or hide. Being able to open, change, and save a file in the terminal is a basic, constant skill.

## 4. Wildcards

Often you want to act on *many* files at once, not type each name. **Wildcards** (also called **globbing**) let a pattern stand for many filenames. The most useful is **`*`**, which matches any sequence of characters:

```console
dara@ubuntu:~$ ls *.txt
log.txt  note1.txt  note2.txt  report.txt
```

`*.txt` means "every name ending in `.txt`." A few patterns:

- **`*`** matches anything: `*.txt` (all `.txt` files), `report*` (names starting with `report`).
- **`?`** matches exactly one character: `note?.txt` matches `note1.txt` and `note2.txt`, but not `note10.txt`.
- **`[...]`** matches one character from a set: `note[12].txt` matches `note1.txt` and `note2.txt`.

Wildcards work with any command, not just `ls`: `cp *.txt archive/` copies every text file, `rm *.log` deletes every log file. That power is also a danger, a wildcard in an `rm` can delete far more than you intended, so look carefully before running a destructive command with `*`. Wildcards make you fast, which is why they are everywhere in real command-line and security work (searching many files, processing many logs).

## 5. Finding Files: find

When you do not know *where* a file is, **`find`** searches the file system for it. It is one of the most useful commands in Linux, and a workhorse of investigation. The basic form is `find <where> -name "<pattern>"`:

```console
dara@ubuntu:~$ find . -name "*.txt"
./note1.txt
./note2.txt
./log.txt
./report.txt
./archive/report-backup.txt
```

`find .` searches the current directory and *everything inside it*, recursively, and `-name "*.txt"` keeps only names matching the pattern (wildcards allowed). `find` can search by much more than name:

- **By time:** files changed in the last day (`-mtime -1`), useful in forensics to find what an attacker recently touched.
- **By size:** unusually large files (`-size +100M`).
- **By owner or permissions:** files owned by a user, or world-writable files (a security weakness).

`find` is a core tool for both attackers and defenders. An investigator uses it to find files an attacker dropped or modified ("what changed on this server yesterday?"); a hardening review uses it to find dangerous files (world-writable, or owned by the wrong user). You will use `find` throughout the defensive courses. For now, the basic `find . -name` is enough to locate any file.

## 6. File Timestamps, and What They Tell You

Every file carries **timestamps** (course 02, lesson 7: metadata). The long listing `ls -l` shows the modification time:

```console
dara@ubuntu:~$ ls -l log.txt
-rw-r--r-- 1 dara dara 35 2026-11-27 13:42 log.txt
```

That `2026-11-27 13:42` is when the file was last **modified**. Linux actually tracks three times for every file, collectively called the **MAC times**:

| Time | Means | Changes when |
|---|---|---|
| **Modify (mtime)** | Content last changed | You edit the file |
| **Access (atime)** | Content last read | You read the file |
| **Change (ctime)** | Metadata last changed | Permissions/owner/name change |

Timestamps are one of the most important things in **digital forensics** (course 29). By reading them, an investigator builds a **timeline**: which files were created or changed, and when, around the time of an attack. "These ten files were all modified within the same minute, at 3 a.m." is exactly the kind of clue that reveals what an attacker did and when.

This cuts both ways, and it is why security people treat timestamps carefully: attackers sometimes **alter timestamps** (a technique called **timestomping**) to hide their tracks and confuse a timeline. So an investigator cross-checks timestamps against other evidence (logs, the `ctime` which is harder to fake) rather than trusting them blindly. For now, know that every file remembers when it was touched, that `ls -l` shows the modify time, and that those times are evidence.

You can now do the everyday work of files: create, copy, move, and (carefully) delete them; read them with `cat`, `less`, `head`, and `tail`; edit them with `nano`; act on many at once with wildcards; find them anywhere with `find`; and read their timestamps as evidence. Next, we turn to who is *allowed* to do these things: users, groups, and permissions.

---

## Common Mistakes

**1. Treating `rm` like a recycle bin.** `rm` is permanent, with no undo. `rm -rf` on the wrong path destroys data. Read every `rm` before running it.

**2. Using `cat` on a huge file.** It floods the screen. Use `less` to scroll a big file, or `head`/`tail` for the ends.

**3. Forgetting `mv` also renames.** `mv old new` renames in place; `mv file folder/` moves it. Same command, two uses.

**4. Running a wildcard with a destructive command carelessly.** `rm *.txt` deletes *every* matching file. A stray `*` can remove far more than intended. Look before you run.

**5. Trusting timestamps blindly.** Attackers can alter them (timestomping). Timestamps are evidence, but cross-check them; don't treat them as proof on their own.

## Summary

| Command | Does |
|---|---|
| `touch` / `cp` / `mv` / `rm` | Create / copy / move (or rename) / **delete (permanent!)** |
| `mkdir` | Make a directory |
| `cat` / `less` | Print a whole file / scroll a long file (`q` quits, `/` searches) |
| `head` / `tail` | Top / bottom of a file (`-N` lines); `tail` = most recent (logs) |
| `nano` | Beginner-friendly terminal editor (`Ctrl+O` save, `Ctrl+X` exit) |
| `*` `?` `[...]` | Wildcards: match many files at once |
| `find . -name "..."` | Search for files by name (also by time, size, owner) |
| `ls -l` / MAC times | Shows modify time; files track Modify, Access, Change times (forensic evidence) |

## Check Your Understanding

1. What is the difference between `cp` and `mv`, and what second job does `mv` do?
2. Why is `rm` more dangerous than deleting a file in a desktop file manager?
3. You have a 500,000-line log. Which command shows the 20 most recent lines, and which lets you scroll and search it?
4. In `nano`, how do you save and how do you exit?
5. What does `*.log` match, and why must you be careful using it with `rm`?
6. Write a `find` command to locate every `.conf` file under the current directory.
7. What are the three MAC times, and why do they matter in forensics?

**Answers**

1. `cp` copies a file (leaving the original); `mv` moves it (the original is gone from its old place). `mv` also renames a file in place (`mv old new`).
2. `rm` is permanent and immediate, there is no recycle bin or undo, so a mistake (especially `rm -rf` on the wrong path) destroys the data for good.
3. `tail -20 log.txt` shows the 20 most recent lines; `less log.txt` lets you scroll (arrows/Page Up/Down) and search (`/word`).
4. Save with `Ctrl+O` then Enter; exit with `Ctrl+X`.
5. `*.log` matches every file whose name ends in `.log`. With `rm` it deletes all of them at once, which can be far more than intended, so look carefully before running it.
6. `find . -name "*.conf"`
7. Modify (content last changed), Access (content last read), and Change (metadata last changed). They matter because an investigator uses them to build a timeline of what was created or changed and when, around an attack.

## Practice

In your VM, make a scratch directory (`mkdir ~/practice && cd ~/practice`) and work there:

1. Create three files with `touch` (`a.txt`, `b.txt`, `notes.md`). Copy `a.txt` to `a-backup.txt`, then move `a-backup.txt` into a new `archive/` directory. List to confirm.
2. Put a few lines into `notes.md` with `nano`, save, and read them back with `cat`. Then show just the last line with `tail -1`.
3. Run `ls *.txt` to list only the `.txt` files, then `find . -name "*.md"` to locate your Markdown file. Finally, `ls -l notes.md` and read its modify time.

### A Worked Example

1. `touch a.txt b.txt notes.md`; `cp a.txt a-backup.txt`; `mkdir archive`; `mv a-backup.txt archive/`; `ls` shows `a.txt b.txt notes.md archive`, and `ls archive` shows `a-backup.txt`.
2. `nano notes.md`, type a few lines, `Ctrl+O` Enter to save, `Ctrl+X` to exit; `cat notes.md` prints them; `tail -1 notes.md` prints just the last line.
3. `ls *.txt` → `a.txt  b.txt`; `find . -name "*.md"` → `./notes.md`; `ls -l notes.md` shows its permissions, owner, size, and modify time (for example `2026-11-27 13:42`).
