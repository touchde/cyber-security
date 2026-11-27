# Linux for Security

Working on the Linux command line: files, users, permissions, processes, logs, SSH, and hardening a server.

**Path:** Foundations
**Before this course:** How Computers Work.

**Status:** planning done; **all 13 lessons written in English** and **built to PDF**: lesson books, slide decks, and the 114-page full book, in [`output/03-linux/`](../output/03-linux/). Next: your review, then the Khmer versions. See the [task breakdown](planning/tasks.md).

Build any time (needs Google Chrome):

```sh
python3 tools/build_lessons.py linux            # all 13 lessons
python3 tools/build_lessons.py linux --book     # the full book
```

## Planning

- [Outline](planning/outline.md): the full table of contents, by chapter
- [Lesson plan](planning/section-plan.md): the 13 lessons, parts, and size
- [Production plan](planning/production-plan.md): teaching style, milestones, decisions, and risks
- [Task breakdown](planning/tasks.md): the next steps, in order
- [Lesson brief](planning/lesson-brief.md): the instructions for writing a lesson
- [Slide design](planning/slide-design.md): this course's "terminal" look and diagrams
- [Sources](planning/sources.md): main references

This course has **no storyline** (topic-driven, each lesson stands alone) and is **hands-on**: nearly every lesson runs real commands in your own Ubuntu VM. The [full book](book/) compiles all 13 sections into one PDF.

## Lessons

Each lesson has an English book chapter, slides, and a video script in `sections/<lesson>/en/`.

| # | Lesson | Status |
|---:|---|---|
| 1 | [Why Security People Use Linux](sections/01-why-linux/) | ✅ English written |
| 2 | [Installing Linux in a Virtual Machine](sections/02-installing-linux/) | ✅ English written |
| 3 | [The Shell and the File System](sections/03-shell-and-filesystem/) | ✅ English written |
| 4 | [Files, Text, and Editors](sections/04-files-text-editors/) | ✅ English written |
| 5 | [Users, Groups, and Permissions](sections/05-users-groups-permissions/) | ✅ English written |
| 6 | [Processes and Services](sections/06-processes-and-services/) | ✅ English written |
| 7 | [Packages and Updates](sections/07-packages-and-updates/) | ✅ English written |
| 8 | [Pipes, Redirection, and Text Tools](sections/08-pipes-and-text-tools/) | ✅ English written |
| 9 | [Networking Commands](sections/09-networking-commands/) | ✅ English written |
| 10 | [Logs and the systemd Journal](sections/10-logs-and-journal/) | ✅ English written |
| 11 | [SSH and Remote Access](sections/11-ssh-and-remote-access/) | ✅ English written |
| 12 | [Hardening a Linux Server](sections/12-hardening-a-server/) | ✅ English written |
| 13 | [Practical Project: A Hardened Web Server](sections/13-project-hardened-web-server/) | ✅ English written |
