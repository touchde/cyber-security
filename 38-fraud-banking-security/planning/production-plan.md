# Fraud and Banking Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Web Application Security (11) and Security Operations (SOC) (25). **Prerequisites:** Python with uv, DuckDB.

## Teaching Style

- **Follow the money.**
- **Synthetic data only.**
- **Rules tested on data.**
- **Protect users.**

## What Is Different in This Course

| Topic                | What it means for the lessons              |
| -------------------- | ------------------------------------------ |
| **Checker language** | added when lesson 1 starts: Python and SQL |
| **No containers**    | data only                                  |

## Milestones

| Milestone | Lessons | Notes                                                                                               |
| --------- | ------- | --------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 38 (Python and SQL) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                          |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                         |
| 3         | —       | The author's review                                                                                 |

## Decisions

| Decision | Answer                                                                                            |
| -------- | ------------------------------------------------------------------------------------------------- |
| Outline  | The draft's 12 lessons became 12 chapters with 48 topics (2026-12-10, for the author's review)    |
| Lessons  | 3 lessons (16, 16, 16 topics); book only                                                          |
| Tools    | Python, DuckDB, scikit-learn                                                                      |
| Look     | New: theme `fraud-banking-security`, Merriweather Sans and M PLUS 1 Code, an Orussey Market cover |

## Risks

| Risk                 | What we do                     |
| -------------------- | ------------------------------ |
| Regional data sparse | Cite public reports with dates |
| Fraud methods change | Concepts over specifics        |
