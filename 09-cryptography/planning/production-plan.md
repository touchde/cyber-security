# Applied Cryptography — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Building a Home Lab (08). **Prerequisites:** Python with `uv`, OpenSSL 3.5, Wireshark, the Kali VM with hashcat, Docker Desktop.

## Teaching Style

- **What it protects.** Every primitive starts with the goal it serves and its limits.
- **Use the library.** Code calls well-known libraries; nothing hand-rolled.
- **Break, then fix, in the lab.** Weaknesses are shown on course containers only.
- **Real mistakes.** Each mistake is tied to a public incident.

## What Is Different in This Course

| Topic                | What it means for the lessons               |
| -------------------- | ------------------------------------------- |
| **Checker language** | added when lesson 1 starts: Python programs |
| **Random output**    | Marked as changing per run                  |
| **Lab challenges**   | `cs-crypto-*` containers                    |
| **Logo**             | A Material Symbols mark (concept course)    |

## Milestones

| Milestone | Lessons | Notes                                                                                                |
| --------- | ------- | ---------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 09 (Python programs) |
| 1         | 1–5     | **English book, all lessons**, each checked (0 errors) and overlap-checked                           |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                          |
| 3         | —       | The author's review                                                                                  |

## Decisions

| Decision | Answer                                                                                                     |
| -------- | ---------------------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 15 chapters with 88 topics (2026-12-10, for the author's review)              |
| Lessons  | 5 lessons (16, 13, 19, 19, 21 topics); book only                                                           |
| Tools    | Python `cryptography`, OpenSSL 3.5, hashcat 8.1, testssl.sh                                                |
| Look     | New: theme `cryptography`, Lexend and Commit Mono, a key mark, a Silver Pagoda cover (see the book design) |

## Risks

| Risk                                | What we do                                    |
| ----------------------------------- | --------------------------------------------- |
| Maths can overwhelm                 | Small-number examples and diagrams, no proofs |
| Breaking topics misused             | Lab containers only, with fixes               |
| Post-quantum standards still moving | Date every claim                              |
