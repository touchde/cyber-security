# Lesson Brief (Python for Security)

The standard instructions for writing a lesson of this course.

**Read first:**

1. [`STYLE-GUIDE.md`](../../STYLE-GUIDE.md).
2. The teaching style in the [production plan](production-plan.md#teaching-style).
3. [`EXAMPLE-DATA.md`](../../EXAMPLE-DATA.md): lab services in Docker (`cs-py-*` on 59070–59079), sample logs, the EICAR test file, and made-up IP addresses from documentation ranges. No storyline and no characters; each lesson stands alone.
4. [`GLOSSARY.md`](../../GLOSSARY.md).
5. The lesson's topics in the [lesson plan](section-plan.md) and [`outline.md`](outline.md).
6. The `write-course-lesson` skill (book only for this course: skip its slides and script steps).
7. The readable-pages rule in `CLAUDE.md` (short paragraphs, bullets, nothing wider than the page).

## Writing the English

Produce `examples/` and `en/book.md` in `07-python-for-security/sections/<lesson>/` (no slides, scripts, or Khmer).

**Examples:** the reader's `~/lab/pytools/` uv project (`pyproject.toml`, `src/secutils/`, `tests/`) and single-file programs; each program runs and its output is real.

**Output:** program output in `text blocks and commands in `console blocks from the Mac (`$` in `~/lab/pytools`) or Kali (`dara@kali:~$`).

**Changing values in output:** addresses, ports, IDs, hashes, times, and keys change per run: keep them as printed or use documentation values, and say so. Every password, token, and personal detail is made up.

**Ethics and framing:** every attack topic says near the top that it is tried only on systems the reader owns or has written permission to test (the lab from Building a Home Lab, 08); every secret and personal detail is made up; no lesson is a ready-to-use weapon; each attack is paired with how to detect and stop it. Name the later course that goes deeper.

**Followable from the book alone (the author's rule for hands-on books):** every file is shown with its path in the reader's lab folder (`~/lab/...` on the Mac or in a VM), and every command says where it runs (the Mac's terminal, the Kali VM `dara@kali:~$`, a target VM `dara@ubuntu:~$`, a container). Each topic is do, see, explain: the reader makes the change, runs it, sees the real result, and only then reads why. Never show a file before the step that creates it; never explain a tool before the lesson that uses it. Never name `examples/` or its numbered scripts in the book.

## Before You Finish

```sh
python3 tools/check_lesson.py 07-python-for-security/sections/<lesson>
python3 tools/check_overlap.py 07-python-for-security/sections/<lesson>
python3 tools/build_lessons.py python-for-security <lesson>
```

The checker must report 0 errors (its language for this course is added to `COURSE_LANGUAGE` in `tools/check_lesson.py` when lesson 1 starts), the overlap check must be clean, and the book must build. Then render one page with long output and look at it.
