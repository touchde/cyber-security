# Building a Home Lab — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Python for Security (07). **Prerequisites:** A computer with 16 GB of memory or more (32 GB is comfortable), about 150 GB of free disk, UTM, Multipass, Docker Desktop.

## Teaching Style

- **Rules first.** Permission and scope come before any tool.
- **Isolated by design.** Every network choice keeps the lab away from real systems.
- **Honest about hardware.** What works on Apple Silicon, and what needs x86.
- **Reset without fear.** Snapshots before every exercise.

## What Is Different in This Course

| Topic                  | What it means for the lessons                         |
| ---------------------- | ----------------------------------------------------- |
| **Checker language**   | added when lesson 1 starts: Compose and shell         |
| **Many screenshots**   | UTM, Kali, Wazuh                                      |
| **The shared lab**     | Written into `EXAMPLE-DATA.md` for every later course |
| **VMs and containers** | `kali`, `win-1`, `dc-1`, targets; `cs-lab-*`          |

## Milestones

| Milestone | Lessons | Notes                                                                                                  |
| --------- | ------- | ------------------------------------------------------------------------------------------------------ |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 08 (Compose and shell) |
| 1         | 1–4     | **English book, all lessons**, each checked (0 errors) and overlap-checked                             |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                            |
| 3         | —       | The author's review                                                                                    |

## Decisions

| Decision | Answer                                                                                          |
| -------- | ----------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 10 chapters with 52 topics (2026-12-10, for the author's review)   |
| Lessons  | 4 lessons (12, 10, 11, 19 topics); book only                                                    |
| Lab      | UTM, Multipass, Docker, Kali 2026.3, Wazuh 4.14; Windows Server on x86 is the author's decision |
| Look     | New: theme `home-lab`, Nunito Sans and Hack, the Kali logo, a Bokor cover (see the book design) |

## Risks

| Risk                              | What we do                                           |
| --------------------------------- | ---------------------------------------------------- |
| Readers on Windows or Linux hosts | Name the equivalents; the book shows the Mac         |
| Memory limits                     | A lab sizing table and one target at a time          |
| Kali's logo rules                 | Check OffSec's trademark policy when lesson 1 starts |
