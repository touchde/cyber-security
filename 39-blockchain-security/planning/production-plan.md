# Blockchain and Smart Contract Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Applied Cryptography (09) and Web Application Security (11). **Prerequisites:** Foundry, Python for Slither.

## Teaching Style

- **Local chain only.**
- **Vulnerable and fixed pairs.**
- **Tests prove fixes.**
- **Protect users.**

## What Is Different in This Course

| Topic                | What it means for the lessons       |
| -------------------- | ----------------------------------- |
| **Checker language** | added when lesson 1 starts: Foundry |
| **Local chain**      | `anvil`                             |

## Milestones

| Milestone | Lessons | Notes                                                                                        |
| --------- | ------- | -------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 39 (Foundry) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                   |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                  |
| 3         | —       | The author's review                                                                          |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 11 lessons became 11 chapters with 44 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 12, 16 topics); book only                                                       |
| Tools    | Foundry 1.10, Slither 0.11                                                                     |
| Look     | New: theme `blockchain-security`, Epilogue and Sono, a Pre Rup cover                           |

## Risks

| Risk                   | What we do       |
| ---------------------- | ---------------- |
| Readers use real funds | Local chain only |
| Ecosystem changes      | Date incidents   |
