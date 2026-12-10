# OT and Industrial Control System Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Network Defense and Security Architecture (22). **Prerequisites:** Docker Desktop, Python, Zeek.

## Teaching Style

- **Safety first.**
- **Simulators only.**
- **Passive monitoring.**
- **Lessons from real incidents.**

## What Is Different in This Course

| Topic                | What it means for the lessons                            |
| -------------------- | -------------------------------------------------------- |
| **Checker language** | added when lesson 1 starts: Python against the simulator |
| **Containers**       | `cs-ot-*`                                                |

## Milestones

| Milestone | Lessons | Notes                                                                                                             |
| --------- | ------- | ----------------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 37 (Python against the simulator) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                        |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                                       |
| 3         | —       | The author's review                                                                                               |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 11 lessons became 11 chapters with 44 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 16, 12 topics); book only                                                       |
| Lab      | OpenPLC, an HMI, a Modbus server, Zeek                                                         |
| Look     | New: theme `ot-ics-security`, Exo 2 and Mononoki, a Neak Pean cover                            |

## Risks

| Risk                               | What we do       |
| ---------------------------------- | ---------------- |
| IEC 62443 is paid                  | Public summaries |
| Simulators differ from real plants | Say so           |
