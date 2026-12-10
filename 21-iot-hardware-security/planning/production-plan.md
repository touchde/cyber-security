# IoT and Hardware Hacking — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Binary Exploitation (19). **Prerequisites:** The hardware list above, Docker Desktop, QEMU, binwalk.

## Teaching Style

- **Owned devices only.**
- **Safety at the bench.**
- **Find, then fix.** Each weakness ends with the product fix.
- **Photos and traces.**

## What Is Different in This Course

| Topic                | What it means for the lessons       |
| -------------------- | ----------------------------------- |
| **Checker language** | added when lesson 1 starts: scripts |
| **Hardware**         | author-supplied                     |

## Milestones

| Milestone | Lessons | Notes                                                                                        |
| --------- | ------- | -------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 21 (scripts) |
| 1         | 1–5     | **English book, all lessons**, each checked (0 errors) and overlap-checked                   |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                  |
| 3         | —       | The author's review                                                                          |

## Decisions

| Decision | Answer                                                                                              |
| -------- | --------------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 13 chapters with 91 topics (2026-12-10, for the author's review)       |
| Lessons  | 5 lessons (15, 20, 15, 22, 19 topics); book only                                                    |
| Hardware | ESP32, a router or camera, serial adapter, SOIC clip, logic analyser                                |
| Look     | New: theme `iot-hardware-security`, Plus Jakarta Sans and Share Tech Mono, a chapei dang veng cover |

## Risks

| Risk              | What we do                     |
| ----------------- | ------------------------------ |
| Damaging hardware | Cheap devices, safety rules    |
| Firmware licences | Own devices and public updates |
