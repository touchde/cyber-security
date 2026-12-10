# Cloud Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Secure Development and DevSecOps (32). **Prerequisites:** An AWS free-tier sandbox account or LocalStack, AWS CLI, OpenTofu.

## Teaching Style

- **Shared responsibility first.**
- **Least privilege everywhere.**
- **Every path has a detection.**
- **Fix as code.**

## What Is Different in This Course

| Topic                | What it means for the lessons        |
| -------------------- | ------------------------------------ |
| **Checker language** | added when lesson 1 starts: OpenTofu |
| **Cloud account**    | the author's sandbox                 |

## Milestones

| Milestone | Lessons | Notes                                                                                         |
| --------- | ------- | --------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 34 (OpenTofu) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                    |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                   |
| 3         | —       | The author's review                                                                           |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 13 lessons became 13 chapters with 52 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 16, 20 topics); book only                                                       |
| Cloud    | AWS sandbox or LocalStack; Azure and GCP compared                                              |
| Look     | New: theme `cloud-security`, Golos Text and Oxygen Mono, a Phnom Banan cover                   |

## Risks

| Risk            | What we do                          |
| --------------- | ----------------------------------- |
| Cloud costs     | Budget alarm, free tier, LocalStack |
| Services change | Date screenshots                    |
