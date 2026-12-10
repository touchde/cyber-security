# Endpoint and System Hardening — Task Breakdown

Status: ⬜ not started · 🔄 in progress · ✅ done. **Stop** means wait for the author's review before going on.

## Milestone 0 — Get Ready

| ID  | Status | Task                                                                                                                                                |
| --- | ------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1 | ✅     | Outline (12 chapters, 48 topics), 3 lessons; planning files (2026-12-10)                                                                            |
| 0.2 | ⬜     | **The author's review of the outline and plans. Stop**                                                                                              |
| 0.3 | ✅     | The fleet VMs and ports 59230–59232 in `EXAMPLE-DATA.md`                                                                                            |
| 0.4 | ⬜     | The look: theme `endpoint-hardening` in `tools/course_themes.py`, Public Sans and Overpass Mono, a Material Symbols mark (`shield_lock`), the cover |
| 0.5 | ⬜     | Checker: add `23-endpoint-hardening` to `COURSE_LANGUAGE` in `tools/check_lesson.py` (Ansible lint and playbook check mode; config files compared)  |

## Milestone 1 — English

| ID  | Status | Task                                                                               | Done when               |
| --- | ------ | ---------------------------------------------------------------------------------- | ----------------------- |
| 1.1 | ⬜     | Lesson 1: Why Harden, Attack Surface, Baselines, and Windows (1, 2, 3, 4)          | 0 errors, overlap clean |
| 1.2 | ⬜     | Lesson 2: Linux, macOS, Allow-Listing, and EDR (5, 6, 7, 8)                        | same                    |
| 1.3 | ⬜     | Lesson 3: Patching, Configuration as Code, Auditing, and a Project (9, 10, 11, 12) | same                    |
| 1.4 | ⬜     | The full English book, with `book/` front matter                                   | built                   |
| 1.5 | ⬜     | **The author's review. Stop**                                                      | changes made            |

## Notes

- A macOS VM needs a macOS installer; check UTM's support when lesson 2 starts.
