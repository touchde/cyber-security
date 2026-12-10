# Red Teaming and Adversary Emulation — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Active Directory Attack and Defense (14). **Prerequisites:** The course 08 lab, the course 26 SOC, Docker Desktop.

## Teaching Style

- **Authorised and planned.**
- **Every behaviour detected.**
- **Purple, not only red.**
- **Reports that drive change.**

## What Is Different in This Course

| Topic                | What it means for the lessons         |
| -------------------- | ------------------------------------- |
| **Checker language** | added when lesson 1 starts: templates |
| **Containers**       | `cs-red-*`                            |

## Milestones

| Milestone | Lessons | Notes                                                                                          |
| --------- | ------- | ---------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 22 (templates) |
| 1         | 1–4     | **English book, all lessons**, each checked (0 errors) and overlap-checked                     |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                    |
| 3         | —       | The author's review                                                                            |

## Decisions

| Decision | Answer                                                                                        |
| -------- | --------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 13 chapters with 82 topics (2026-12-10, for the author's review) |
| Lessons  | 4 lessons (20, 21, 17, 24 topics); book only                                                  |
| Tools    | Caldera 5.3, Atomic Red Team, VECTR, ATT&CK Navigator                                         |
| Look     | New: theme `red-teaming`, Chivo and Monaspace Krypton, a bokator cover                        |

## Risks

| Risk                       | What we do                         |
| -------------------------- | ---------------------------------- |
| Simulations change systems | Snapshots and safe tests           |
| Misuse                     | Lab-only, no public infrastructure |
