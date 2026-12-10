# AI Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Web Application Security (11) or Secure Development and DevSecOps (32). **Prerequisites:** Ollama with a small model, Python with uv, optional Claude API key.

## Teaching Style

- **Trust boundaries first.**
- **Layered defences.**
- **Only the reader's own app.**
- **Measured with evaluations.**

## What Is Different in This Course

| Topic                        | What it means for the lessons      |
| ---------------------------- | ---------------------------------- |
| **Checker language**         | added when lesson 1 starts: Python |
| **Non-deterministic output** | marked                             |

## Milestones

| Milestone | Lessons | Notes                                                                                       |
| --------- | ------- | ------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 40 (Python) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                  |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                 |
| 3         | —       | The author's review                                                                         |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 11 lessons became 11 chapters with 44 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 12, 16 topics); book only                                                       |
| Tools    | Ollama, garak 0.18, promptfoo                                                                  |
| Look     | New: theme `ai-security`, Schibsted Grotesk and Recursive Mono, a Ta Som cover                 |

## Risks

| Risk                     | What we do       |
| ------------------------ | ---------------- |
| Field moves fast         | Date every claim |
| Non-deterministic output | Say so           |
