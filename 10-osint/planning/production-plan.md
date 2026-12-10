# OSINT: Open-Source Intelligence — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished the Foundations courses (01–09). **Prerequisites:** A browser, the Kali VM, Docker Desktop, free accounts for Shodan, Censys, and Maltego Community.

## Teaching Style

- **Law and ethics first.** Whom you may investigate is settled before any tool.
- **Real findings, safe targets.** A fictional company built for the course.
- **Evidence and confidence.** Every finding has a source and a confidence level.
- **Defend too.** Each technique ends with how to shrink that exposure.

## What Is Different in This Course

| Topic                | What it means for the lessons       |
| -------------------- | ----------------------------------- |
| **Checker language** | added when lesson 1 starts: shell   |
| **Screenshots**      | Many, with personal details removed |
| **A course target**  | The fictional company `cs-osint-*`  |
| **Logo**             | A Material Symbols mark             |

## Milestones

| Milestone | Lessons | Notes                                                                                               |
| --------- | ------- | --------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 10 (shell commands) |
| 1         | 1–5     | **English book, all lessons**, each checked (0 errors) and overlap-checked                          |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                         |
| 3         | —       | The author's review                                                                                 |

## Decisions

| Decision | Answer                                                                                                   |
| -------- | -------------------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 14 chapters with 72 topics (2026-12-10, for the author's review)            |
| Lessons  | 5 lessons (17, 16, 15, 11, 13 topics); book only                                                         |
| Target   | A fictional company built for the course; never private individuals                                      |
| Look     | New: theme `osint`, Manrope and Red Hat Mono, a search mark, a Phnom Bakheng cover (see the book design) |

## Risks

| Risk                            | What we do                                     |
| ------------------------------- | ---------------------------------------------- |
| Readers investigate real people | Rules stated in every lesson                   |
| Search results change           | Date each run                                  |
| Tool accounts and limits        | Free tiers; show screenshots when limits apply |
