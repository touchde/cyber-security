# Lesson Brief (OSINT: Open-Source Intelligence)

The standard instructions for writing a lesson of this course.

**Read first:**

1. [`STYLE-GUIDE.md`](../../STYLE-GUIDE.md).
2. The teaching style in the [production plan](production-plan.md#teaching-style).
3. [`EXAMPLE-DATA.md`](../../EXAMPLE-DATA.md): the fictional company's course site, DNS, and documents (`cs-osint-*` on 59100–59104), the reader's own accounts, and course photos. No storyline and no characters; each lesson stands alone.
4. [`GLOSSARY.md`](../../GLOSSARY.md).
5. The lesson's topics in the [lesson plan](section-plan.md) and [`outline.md`](outline.md).
6. The `write-course-lesson` skill (book only for this course: skip its slides and script steps).
7. The readable-pages rule in `CLAUDE.md` (short paragraphs, bullets, nothing wider than the page).

## Writing the English

Produce `examples/` and `en/book.md` in `10-osint/sections/<lesson>/` (no slides, scripts, or Khmer).

**Examples:** the fictional company's site and documents, tool configurations, notes and report templates, and saved tool output, shown with their path in `~/lab/osint/`.

**Output:** ```console blocks from the Mac or Kali; web tools and Maltego as screenshots with personal details removed.

**Changing values in output:** search results, counts, and dates change over time: show one dated run. Every person, address, and profile is made up or the author's own with consent; blur anything else.

**Ethics and framing:** every attack topic says near the top that it is tried only on systems the reader owns or has written permission to test (the lab from Building a Home Lab, 08); every secret and personal detail is made up; no lesson is a ready-to-use weapon; each attack is paired with how to detect and stop it. Name the later course that goes deeper.

**Followable from the book alone (the author's rule for hands-on books):** every file is shown with its path in the reader's lab folder (`~/lab/...` on the Mac or in a VM), and every command says where it runs (the Mac's terminal, the Kali VM `dara@kali:~$`, a target VM `dara@ubuntu:~$`, a container). Each topic is do, see, explain: the reader makes the change, runs it, sees the real result, and only then reads why. Never show a file before the step that creates it; never explain a tool before the lesson that uses it. Never name `examples/` or its numbered scripts in the book.

## Before You Finish

```sh
python3 tools/check_lesson.py 10-osint/sections/<lesson>
python3 tools/check_overlap.py 10-osint/sections/<lesson>
python3 tools/build_lessons.py osint <lesson>
```

The checker must report 0 errors (its language for this course is added to `COURSE_LANGUAGE` in `tools/check_lesson.py` when lesson 1 starts), the overlap check must be clean, and the book must build. Then render one page with long output and look at it.
