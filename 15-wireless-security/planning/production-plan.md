# Wireless and Radio Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Network Penetration Testing (13). **Prerequisites:** A course access point, a monitor-mode USB adapter, an RTL-SDR, the Kali VM.

## Teaching Style

- **Own equipment only.**
- **Understand, then defend.**
- **Receive, never transmit (SDR).**
- **Captures filtered to the lab.**

## What Is Different in This Course

| Topic                | What it means for the lessons       |
| -------------------- | ----------------------------------- |
| **Checker language** | added when lesson 1 starts: configs |
| **Hardware**         | author-approved                     |

## Milestones

| Milestone | Lessons | Notes                                                                                        |
| --------- | ------- | -------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 15 (configs) |
| 1         | 1–5     | **English book, all lessons**, each checked (0 errors) and overlap-checked                   |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                  |
| 3         | —       | The author's review                                                                          |

## Decisions

| Decision | Answer                                                                                        |
| -------- | --------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 14 chapters with 73 topics (2026-12-10, for the author's review) |
| Lessons  | 5 lessons (16, 19, 11, 17, 10 topics); book only                                              |
| Hardware | An access point, a monitor-mode adapter, an RTL-SDR                                           |
| Look     | New: theme `wireless-security`, Urbanist and Intel One Mono, a Phnom Krom cover               |

## Risks

| Risk                       | What we do                 |
| -------------------------- | -------------------------- |
| Capturing others' traffic  | Filter to the lab BSSID    |
| Adapter passthrough in UTM | Check when lesson 2 starts |
