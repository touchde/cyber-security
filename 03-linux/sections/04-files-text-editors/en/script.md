# Section 4: Files, Text, and Editors — Video Scripts

Two videos, about 9 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher types the commands live in the Ubuntu VM. Work in a scratch directory so nothing matters.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Creating, Moving, and Reading Files | 1.1–1.5 | about 4.5 min |
| 2 | Editing, Wildcards, Finding, and Timestamps | 2.1–2.5 | about 4.5 min |

---

## Video 1 — Creating, Moving, and Reading Files

### 1.1 — Title

**Show:** slide 1.1

**Say:** Last lesson you learned to move around the file system. Now we work with files themselves: creating, copying, moving, and deleting them, and reading what's inside. One safety note: some commands here delete files for good, so do this in a scratch directory where nothing matters.

**Time:** about 0:25

### 1.2 — Create, copy, move, delete

**Show:** slide 1.2

**Do:** Run `touch report.txt`, `cp report.txt report-backup.txt`, `mkdir archive`, `mv report-backup.txt archive/`, then `ls archive`.

**Say:** Four commands cover the basic life of a file. `touch` creates an empty file, or updates its timestamp if it already exists. `cp`, from then to, copies a file, so now there are two. `mkdir` makes a new directory. And `mv` moves a file into a folder. One handy thing: `mv` also renames, `mv old-name new-name` renames a file in place. Same command, two jobs: move, and rename.

**Time:** about 0:50

### 1.3 — rm is permanent

**Show:** slide 1.3

**Do:** Run `rm report.txt`.

**Say:** Deleting is `rm`, and it deserves a serious warning. `rm` is permanent. There is no recycle bin and no undo. `rm file` deletes it immediately. `rm -r folder` deletes a folder and everything inside it. And the infamous `rm -rf /`, or a careless variable that expands to it, can wipe a whole system. So always read an `rm` command before pressing Enter, and never run one you don't fully understand. This is also a security point: destructive commands are exactly what an attacker, or a mistaken admin, uses to destroy evidence or data. And remember from How Computers Work, `rm` usually just unlinks the file, so the bytes may still be recoverable by forensics until they're overwritten.

**Time:** about 0:55

### 1.4 — Reading files

**Show:** slide 1.4

**Do:** Run `cat log.txt`, then `head -2 log.txt`, then `tail -2 log.txt`.

**Say:** To read a file without opening an editor, four commands cover everything. `cat` prints the whole file at once, great for short files, but it floods your screen on a big log. `less` opens a long file for scrolling, with arrow keys, Page Up and Down, `q` to quit, and slash-word to search; this is how you read large files. And `head` shows the top of a file while `tail` shows the bottom, both defaulting to ten lines, with dash-N to set the count. These four are central to security, because logs are files and you read them constantly. `tail` shows the most recent entries, what just happened; `head` the oldest; `less` lets you scroll and search a big log; and `tail -f`, which we'll meet in the logs lesson, follows a log live as new lines arrive.

**Time:** about 0:55

### 1.5 — Recap

**Show:** slide 1.5

**Say:** So: touch, cp, mv, and rm create, copy, move or rename, and delete, and rm is permanent, so read it before you run it. And cat, less, head, and tail read files, with tail showing the newest lines, which is the heart of reading logs. Next: editing files, acting on many at once, finding files, and reading timestamps as evidence.

**Time:** about 0:25

---

## Video 2 — Editing, Wildcards, Finding, and Timestamps

### 2.1 — Title

**Show:** slide 2.1

**Say:** In this video: editing a file in the terminal with nano, using wildcards to act on many files at once, finding files anywhere with find, and what file timestamps tell an investigator.

**Time:** about 0:20

### 2.2 — Editing a file: nano

**Show:** slide 2.2

**Do:** Run `nano notes.txt`, type a line, save with `Ctrl+O` then Enter, exit with `Ctrl+X`.

**Say:** To change a file's contents you need a text editor in the terminal, and the friendliest for beginners is nano. Open or create a file by name, and nano fills the screen. You type normally, and the bar at the bottom lists the commands, where the caret symbol means the Ctrl key. Ctrl+O then Enter saves, Ctrl+X exits, Ctrl+K and Ctrl+U cut and paste a line, and Ctrl+W searches. That's enough to edit any file. You'll also hear about vim, which is far more powerful but harder, and it's everywhere on servers, worth learning later, but nano is all you need now. Editing matters in security because configuration lives in files: hardening a server, in lesson 12, is largely editing config files in /etc, line by line, and an attacker who gets in often edits those same files to weaken defenses or hide.

**Time:** about 0:55

### 2.3 — Wildcards

**Show:** slide 2.3

**Do:** Run `ls *.txt`.

**Say:** Often you want to act on many files at once without typing each name, and wildcards let a pattern stand for many filenames. The most useful is the star, which matches any sequence of characters, so `*.txt` means every name ending in dot-txt. The question mark matches exactly one character, so `note?.txt` matches note1 and note2 but not note10. And square brackets match one character from a set. Wildcards work with any command, not just ls: `cp *.txt archive/` copies every text file, `rm *.log` deletes every log file. That power is also a danger, because a wildcard in an rm can delete far more than you intended, so always look carefully before running a destructive command with a star.

**Time:** about 0:50

### 2.4 — Finding files, and timestamps

**Show:** slide 2.4

**Do:** Run `find . -name "*.txt"`, then `ls -l log.txt`.

**Say:** When you don't know where a file is, find searches for it. The basic form is find, then where to look, then dash-name and a pattern. `find .` searches the current directory and everything inside it, recursively. And find can search by much more than name: by time, like files changed in the last day, which is gold in forensics; by size, for unusually large files; and by owner or permissions, like world-writable files, which are a weakness. Find is a core tool for attackers and defenders alike. Finally, timestamps. Every file tracks three times, called the MAC times: Modify, when the content changed; Access, when it was read; and Change, when metadata changed. Forensics builds a timeline from these, ten files all modified within the same minute at 3 a.m. is a huge clue. But attackers can alter timestamps, a technique called timestomping, so investigators cross-check them rather than trusting them blindly.

**Time:** about 1:00

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: nano edits files in the terminal, and config lives in files. Wildcards, star, question mark, and brackets, act on many files at once, which is powerful and risky with rm. find locates files anywhere, by name and also by time, size, or owner. And file timestamps, the MAC times, are forensic evidence, though attackers can fake them, so cross-check. You can now do the everyday work of files. Next, we turn to who is allowed to do these things: users, groups, and permissions.

**Time:** about 0:30
