# Web Application Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished OSINT (10) and built the course 08 lab. **Prerequisites:** The Kali VM, Docker Desktop, Burp Suite Community, about 8 GB of free memory.

## Teaching Style

- **Recognise, show, fix.** Every flaw ends with fixed code.
- **Lab only.** Every target is a deliberately vulnerable app on the lab network.
- **Defender's view.** Logs and headers that reveal or stop each flaw.
- **Report it well.** Findings written for developers.

## What Is Different in This Course

| Topic                | What it means for the lessons                    |
| -------------------- | ------------------------------------------------ |
| **Checker language** | added when lesson 1 starts: code pairs and tests |
| **Targets**          | `cs-web-*` containers                            |
| **Screenshots**      | Burp and the browser                             |

## Milestones

| Milestone | Lessons | Notes                                                                                                     |
| --------- | ------- | --------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 11 (code pairs and tests) |
| 1         | 1–6     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                               |
| 3         | —       | The author's review                                                                                       |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 22 chapters with 111 topics (2026-12-10, for the author's review) |
| Lessons  | 6 lessons (20, 16, 17, 22, 17, 19 topics); book only                                           |
| Targets  | Juice Shop, DVWA, WebGoat, crAPI, a GraphQL app                                                |
| Look     | New: theme `web-application-security`, Figtree and Geist Mono, an Angkor Thom South Gate cover |

## Risks

| Risk                           | What we do                            |
| ------------------------------ | ------------------------------------- |
| Content could read as a recipe | Recognition, impact, and fix only     |
| Overlap with course 32         | Testing here; building securely there |
