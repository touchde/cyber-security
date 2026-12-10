# Reverse Engineering — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Python for Security (07) and How Computers Work (02). **Prerequisites:** Xcode command-line tools, an Ubuntu VM, Ghidra, a Windows VM for x64dbg.

## Teaching Style

- **Source beside binary.** Every listing is compared with the code that made it.
- **Two architectures.**
- **Evidence, not guesses.** Findings cite static and runtime evidence.
- **Course-made targets.**

## What Is Different in This Course

| Topic                | What it means for the lessons                    |
| -------------------- | ------------------------------------------------ |
| **Checker language** | added when lesson 1 starts: C builds and objdump |
| **VMs**              | Ubuntu, Windows                                  |

## Milestones

| Milestone | Lessons | Notes                                                                                                     |
| --------- | ------- | --------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 17 (C builds and objdump) |
| 1         | 1–5     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                               |
| 3         | —       | The author's review                                                                                       |

## Decisions

| Decision | Answer                                                                                        |
| -------- | --------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 14 chapters with 97 topics (2026-12-10, for the author's review) |
| Lessons  | 5 lessons (20, 19, 18, 19, 21 topics); book only                                              |
| Tools    | Ghidra 12.2, radare2, GDB, LLDB, x64dbg, dnSpyEx, JADX                                        |
| Look     | New: theme `reverse-engineering`, Archivo and Chivo Mono, a Prasat Kravan cover               |

## Risks

| Risk                        | What we do               |
| --------------------------- | ------------------------ |
| Licence limits on reversing | Course-made targets only |
| Emulated x86-64 is slow     | Small programs           |
