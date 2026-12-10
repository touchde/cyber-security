# Detection Engineering and Threat Hunting — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Security Operations (SOC) (25). **Prerequisites:** The course 25 lab, `win-1`, Git, sigma-cli.

## Teaching Style

- **Rules are code.**
- **Every rule is tested.**
- **Hunts become rules.**
- **Honest coverage.**

## What Is Different in This Course

| Topic                | What it means for the lessons      |
| -------------------- | ---------------------------------- |
| **Checker language** | added when lesson 1 starts: Sigma  |
| **Safe tests**       | Atomic Red Team in snapshotted VMs |

## Milestones

| Milestone | Lessons | Notes                                                                                      |
| --------- | ------- | ------------------------------------------------------------------------------------------ |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 26 (Sigma) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                 |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                |
| 3         | —       | The author's review                                                                        |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 12 lessons became 12 chapters with 48 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 16, 16 topics); book only                                                       |
| Tools    | Sigma, sigma-cli 4.1, Atomic Red Team, Velociraptor, RITA                                      |
| Look     | New: theme `detection-engineering`, Instrument Sans and Victor Mono, a Sambor Prei Kuk cover   |

## Risks

| Risk                        | What we do                    |
| --------------------------- | ----------------------------- |
| Atomic tests change systems | Snapshots and safe tests only |
| Cloud logs need an account  | Public samples as fallback    |
