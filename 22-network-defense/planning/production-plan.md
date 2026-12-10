# Network Defense and Security Architecture — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished the Foundations courses (01–09). **Prerequisites:** UTM, Multipass, the Kali VM, about 16 GB of free memory.

## Teaching Style

- **Design first.** Every control has a place in a drawn design.
- **Test every control.** Harmless test traffic proves it works.
- **Review, not only build.** Rule reviews and clean-ups.
- **Documented.** The project ends in a design document.

## What Is Different in This Course

| Topic                | What it means for the lessons                          |
| -------------------- | ------------------------------------------------------ |
| **Checker language** | added when lesson 1 starts: configs and Suricata rules |
| **VMs**              | OPNsense, zone VMs, a sensor                           |
| **Ports**            | 59220–59224                                            |

## Milestones

| Milestone | Lessons | Notes                                                                                                           |
| --------- | ------- | --------------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 22 (configs and Suricata rules) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                      |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                                     |
| 3         | —       | The author's review                                                                                             |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 13 lessons became 13 chapters with 52 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 20, 16 topics); book only                                                       |
| Lab      | OPNsense, Suricata 8, FreeRADIUS, Unbound, OpenCanary                                          |
| Look     | New: theme `network-defense`, Noto Sans and Noto Sans Mono, a Terrace of the Elephants cover    |

## Risks

| Risk              | What we do                     |
| ----------------- | ------------------------------ |
| OPNsense on arm64 | Fallback to nftables on Ubuntu |
| Memory            | Run zones one lesson at a time |
