# Social Engineering and Physical Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished OSINT (10). **Prerequisites:** Docker Desktop, a browser.

## Teaching Style

- **Recognise and verify.**
- **Consent first.**
- **Processes beat blame.**
- **Real, dated cases.**

## What Is Different in This Course

| Topic                | What it means for the lessons       |
| -------------------- | ----------------------------------- |
| **Checker language** | added when lesson 1 starts: configs |
| **Containers**       | `cs-social-*`                       |

## Milestones

| Milestone | Lessons | Notes                                                                                        |
| --------- | ------- | -------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 16 (configs) |
| 1         | 1–5     | **English book, all lessons**, each checked (0 errors) and overlap-checked                   |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                  |
| 3         | —       | The author's review                                                                          |

## Decisions

| Decision | Answer                                                                                        |
| -------- | --------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 13 chapters with 88 topics (2026-12-10, for the author's review) |
| Lessons  | 5 lessons (21, 19, 15, 14, 19 topics); book only                                              |
| Lab      | GoPhish and Mailpit in a closed lab; no credential collection                                 |
| Look     | New: theme `social-engineering`, Karla and Inconsolata, a lkhon khol cover                    |

## Risks

| Risk                       | What we do                           |
| -------------------------- | ------------------------------------ |
| Misuse of simulation tools | Closed lab, templates, authorisation |
| Cases age                  | Date every case                      |
