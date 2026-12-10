# Digital Forensics — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Incident Response (27). **Prerequisites:** 200 GB of free disk, the Kali VM, Docker Desktop, Python.

## Teaching Style

- **Evidence first.** Integrity and custody before analysis.
- **Public training images.**
- **Every artifact explained.**
- **Reproducible reports.**

## What Is Different in This Course

| Topic                | What it means for the lessons                         |
| -------------------- | ----------------------------------------------------- |
| **Checker language** | added when lesson 1 starts: commands on stored images |
| **Large data**       | training images                                       |

## Milestones

| Milestone | Lessons | Notes                                                                                                          |
| --------- | ------- | -------------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 28 (commands on stored images) |
| 1         | 1–4     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                     |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                                    |
| 3         | —       | The author's review                                                                                            |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 14 lessons became 14 chapters with 56 topics (2026-12-10, for the author's review) |
| Lessons  | 4 lessons (12, 16, 20, 8 topics); book only                                                    |
| Tools    | Sleuth Kit, Autopsy, Volatility 3, Plaso, Timesketch, ALEAPP                                   |
| Look     | New: theme `digital-forensics`, Mulish and PT Mono, a National Museum cover                    |

## Risks

| Risk           | What we do                                   |
| -------------- | -------------------------------------------- |
| Image sizes    | Smaller scenarios first                      |
| x86-only tools | Name an alternative or the author's x86 host |
