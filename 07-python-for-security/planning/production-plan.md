# Python for Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Scripting With Bash and PowerShell (06). **Prerequisites:** uv on the Mac, Docker Desktop for lab services, the Kali VM, a free VirusTotal account for lesson 3.

## Teaching Style

- **Security problems, Python answers.** Every language feature is introduced through a security task.
- **Fail, then fix.** Injection, backtracking, and unsafe parsing are shown breaking.
- **Scope first.** Network code only touches the lab.
- **Tested tools.** The course ends with a packaged, tested toolkit.

## What Is Different in This Course

| Topic                | What it means for the lessons                       |
| -------------------- | --------------------------------------------------- |
| **Checker language** | added when lesson 1 starts: a Python runner         |
| **Lab services**     | `cs-py-*` containers as scan targets                |
| **A real API**       | VirusTotal with the reader's key; output anonymised |
| **Containers**       | `cs-py-*` (59070–59079)                             |

## Milestones

| Milestone | Lessons | Notes                                                                                                |
| --------- | ------- | ---------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 07 (a Python runner) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                           |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                          |
| 3         | —       | The author's review                                                                                  |

## Decisions

| Decision | Answer                                                                                                                          |
| -------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Outline  | The draft's 14 lessons became 14 chapters with 56 topics (2026-12-10, for the author's review)                                  |
| Lessons  | 3 lessons (20, 20, 16 topics); book only                                                                                        |
| Tools    | Python 3.14, uv, ruff, pytest, requests                                                                                         |
| Look     | New: theme `python-for-security`, Source Sans 3 and Source Code Pro, the Python logo, a Phnom Kulen cover (see the book design) |

## Risks

| Risk                                      | What we do                                                                   |
| ----------------------------------------- | ---------------------------------------------------------------------------- |
| Lesson 1 teaches a whole language quickly | Short topics with security examples; point to a full Python course if needed |
| The checker lacks Python                  | Add the runner first                                                         |
| Overlap with devops' Python topics        | Security tasks here                                                          |
