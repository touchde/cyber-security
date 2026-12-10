# Data Security and Backups — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Secure Development and DevSecOps (32). **Prerequisites:** Docker Desktop, Multipass, Python.

## Teaching Style

- **Know your data.**
- **Protect in layers.**
- **Backups proved by restores.**
- **Synthetic data only.**

## What Is Different in This Course

| Topic                | What it means for the lessons              |
| -------------------- | ------------------------------------------ |
| **Checker language** | added when lesson 1 starts: Python and SQL |
| **Containers**       | `cs-data-*`                                |

## Milestones

| Milestone | Lessons | Notes                                                                                               |
| --------- | ------- | --------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 33 (Python and SQL) |
| 1         | 1–2     | **English book, all lessons**, each checked (0 errors) and overlap-checked                          |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                         |
| 3         | —       | The author's review                                                                                 |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 11 lessons became 11 chapters with 44 topics (2026-12-10, for the author's review) |
| Lessons  | 2 lessons (16, 28 topics); book only                                                           |
| Tools    | PostgreSQL 18, Vault, SoftHSM, restic, MinIO                                                   |
| Look     | New: theme `data-security`, Onest and Sometype Mono, a Baphuon cover                           |

## Risks

| Risk                        | What we do                  |
| --------------------------- | --------------------------- |
| Lesson 2 has seven chapters | Split if it passes 30 pages |
| Laws change                 | Date every claim            |
