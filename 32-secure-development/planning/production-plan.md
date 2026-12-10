# Secure Development and DevSecOps — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished the Foundations courses and can program. **Prerequisites:** Docker Desktop, Python with uv, Node.js, Git, a GitHub account.

## Teaching Style

- **One app, fixed lesson by lesson.**
- **Fix in code.**
- **Automate the checks.**
- **Frameworks as maps.**

## What Is Different in This Course

| Topic                | What it means for the lessons                           |
| -------------------- | ------------------------------------------------------- |
| **Checker language** | added when lesson 1 starts: Python and TypeScript tests |
| **Containers**       | `cs-dev-*`                                              |

## Milestones

| Milestone | Lessons | Notes                                                                                                            |
| --------- | ------- | ---------------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 32 (Python and TypeScript tests) |
| 1         | 1–4     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                       |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                                      |
| 3         | —       | The author's review                                                                                              |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 15 lessons became 15 chapters with 60 topics (2026-12-10, for the author's review) |
| Lessons  | 4 lessons (16, 16, 16, 12 topics); book only                                                   |
| Tools    | Semgrep, CodeQL, gitleaks, Syft, cosign, ZAP, OSV-Scanner                                      |
| Look     | New: theme `secure-development`, Inter Tight and Monaspace Argon, a Spean Praptos cover        |

## Risks

| Risk                   | What we do                   |
| ---------------------- | ---------------------------- |
| Overlap with course 11 | Building here; testing there |
| CI needs GitHub        | Local runner alternative     |
