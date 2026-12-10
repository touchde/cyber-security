# Network Penetration Testing — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Web Application Security (11). **Prerequisites:** The course 08 lab, the Kali VM, training VMs.

## Teaching Style

- **Authorised and scoped.**
- **Every finding detected and fixed.**
- **Evidence for every claim.**
- **Clean up and retest.**

## What Is Different in This Course

| Topic                | What it means for the lessons         |
| -------------------- | ------------------------------------- |
| **Checker language** | added when lesson 1 starts: templates |
| **Containers**       | `cs-netpent-*`                        |

## Milestones

| Milestone | Lessons | Notes                                                                                          |
| --------- | ------- | ---------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 13 (templates) |
| 1         | 1–4     | **English book, all lessons**, each checked (0 errors) and overlap-checked                     |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                    |
| 3         | —       | The author's review                                                                            |

## Decisions

| Decision | Answer                                                                                        |
| -------- | --------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 14 chapters with 77 topics (2026-12-10, for the author's review) |
| Lessons  | 4 lessons (15, 17, 23, 22 topics); book only                                                  |
| Tools    | Nmap, Greenbone, Metasploit, Hydra (synthetic accounts only)                                  |
| Look     | New: theme `network-penetration-testing`, Sora and Azeret Mono, a Beng Mealea cover           |

## Risks

| Risk                     | What we do                    |
| ------------------------ | ----------------------------- |
| Scanning outside the lab | Host-only network, scope file |
| Training VMs on ARM      | Check when lesson 1 starts    |
