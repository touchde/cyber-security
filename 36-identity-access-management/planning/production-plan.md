# Identity and Access Management — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Secure Development and DevSecOps (32). **Prerequisites:** Docker Desktop, a browser with passkey support.

## Teaching Style

- **Identity first.**
- **Phishing-resistant by default.**
- **Standards explained by flows.**
- **Detect identity attacks.**

## What Is Different in This Course

| Topic                | What it means for the lessons            |
| -------------------- | ---------------------------------------- |
| **Checker language** | added when lesson 1 starts: apps and OPA |
| **Container**        | `cs-iam-keycloak`                        |

## Milestones

| Milestone | Lessons | Notes                                                                                             |
| --------- | ------- | ------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 36 (apps and OPA) |
| 1         | 1–2     | **English book, all lessons**, each checked (0 errors) and overlap-checked                        |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                       |
| 3         | —       | The author's review                                                                               |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 10 lessons became 10 chapters with 40 topics (2026-12-10, for the author's review) |
| Lessons  | 2 lessons (20, 20 topics); book only                                                           |
| Tools    | Keycloak 26.8, OPA, WebAuthn                                                                   |
| Look     | New: theme `identity-access-management`, Be Vietnam Pro and B612 Mono, a Banteay Samre cover   |

## Risks

| Risk                   | What we do           |
| ---------------------- | -------------------- |
| Protocols are dense    | Flow diagrams        |
| Passkey support varies | Name browsers tested |
