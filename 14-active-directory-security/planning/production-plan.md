# Active Directory Attack and Defense — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Windows and Active Directory (05). **Prerequisites:** The lab domain, `win-1`, the course 25 SIEM; an x86 Windows Server VM for AD CS.

## Teaching Style

- **Lab domain only.**
- **Condition, event, fix.**
- **Paths, not single flaws.**
- **Tiering and recovery as the goal.**

## What Is Different in This Course

| Topic                | What it means for the lessons                      |
| -------------------- | -------------------------------------------------- |
| **Checker language** | added when lesson 1 starts: PowerShell and queries |
| **VMs**              | `dc-1`, `win-1`, an x86 Windows Server             |

## Milestones

| Milestone | Lessons | Notes                                                                                                       |
| --------- | ------- | ----------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 14 (PowerShell and queries) |
| 1         | 1–5     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                  |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                                 |
| 3         | —       | The author's review                                                                                         |

## Decisions

| Decision | Answer                                                                                        |
| -------- | --------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 15 chapters with 88 topics (2026-12-10, for the author's review) |
| Lessons  | 5 lessons (16, 17, 17, 18, 20 topics); book only                                              |
| Tools    | BloodHound CE, PingCastle, Locksmith, PSPKIAudit                                              |
| Look     | New: theme `active-directory-security`, Onest and Spline Sans Mono, a Koh Ker cover           |

## Risks

| Risk                              | What we do                             |
| --------------------------------- | -------------------------------------- |
| Samba lacks some Windows features | x86 Windows Server VM; ask the author  |
| Misuse                            | Lab domain and synthetic accounts only |
