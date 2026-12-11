# Lesson Brief (Networking for Security)

The standard instructions for writing a lesson of this course.

**Read first:**

1. [`STYLE-GUIDE.md`](../../STYLE-GUIDE.md).
2. The teaching style in the [production plan](production-plan.md#teaching-style).
3. [`EXAMPLE-DATA.md`](../../EXAMPLE-DATA.md): the Docker lab `cs-net` on the LAN `10.66.0.0/24` and DMZ `10.66.1.0/24` — `cs-net-1`, `cs-net-2`, `cs-net-gw`, `cs-net-kali`, `cs-net-dns`, `cs-net-mail` — and the domain `acme.example`. No storyline and no characters; each lesson stands alone.
4. [`GLOSSARY.md`](../../GLOSSARY.md).
5. The lesson's topics in the [lesson plan](section-plan.md) and [`outline.md`](outline.md).
6. The `write-course-lesson` skill (book only for this course: skip its slides and script steps).
7. The readable-pages rule in `CLAUDE.md` (short paragraphs, bullets, nothing wider than the page).

## Writing the English

Produce `examples/` and `en/book.md` in `04-networking/sections/<lesson>/` (no slides, scripts, or Khmer).

**Examples:** shell scripts and configuration files (nftables rules, CoreDNS `Corefile`, WireGuard `wg0.conf`, saved captures) that the book shows with their full path on the machine; scripts marked with the machine they run on.

**Output:** ```console blocks with the real prompt of each machine (`dara@net-1:~$`, `dara@kali:~$`, or `$`on the Mac); captures shown as`tcpdump` text or Wireshark screenshots.

**Changing values in output:** MAC and IP addresses, ports, sequence numbers, times, and keys change per run: keep them as printed or use documentation values, and say so. Passwords in captures are made up.

**Ethics and framing:** every attack topic says near the top that it is tried only on systems the reader owns or has written permission to test (the lab from Building a Home Lab, 08); every secret and personal detail is made up; no lesson is a ready-to-use weapon; each attack is paired with how to detect and stop it. Name the later course that goes deeper.

**Followable from the book alone (the author's rule for hands-on books):** every file is shown with its path in the reader's lab folder (`~/lab/...` on the Mac or in a VM), and every command says where it runs (the Mac's terminal, the Kali VM `dara@kali:~$`, a target VM `dara@ubuntu:~$`, a container). Each topic is do, see, explain: the reader makes the change, runs it, sees the real result, and only then reads why. Never show a file before the step that creates it; never explain a tool before the lesson that uses it. Never name `examples/` or its numbered scripts in the book.

## Before You Finish

```sh
python3 tools/check_lesson.py 04-networking/sections/<lesson>
python3 tools/check_overlap.py 04-networking/sections/<lesson>
python3 tools/build_lessons.py networking <lesson>
```

The checker must report 0 errors (its language for this course is added to `COURSE_LANGUAGE` in `tools/check_lesson.py` when lesson 1 starts), the overlap check must be clean, and the book must build. Then render one page with long output and look at it.
