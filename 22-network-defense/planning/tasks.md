# Network Defense and Security Architecture — Task Breakdown

Status: ⬜ not started · 🔄 in progress · ✅ done. **Stop** means wait for the author's review before going on.

## Milestone 0 — Get Ready

| ID  | Status | Task                                                                                                                                                                       |
| --- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1 | ✅     | Outline (13 chapters, 70 topics), 5 lessons; planning files (2026-12-10)                                                                                                   |
| 0.2 | ⬜     | **The author's review of the outline and plans. Stop**                                                                                                                     |
| 0.3 | ✅     | Zones, OPNsense VM, and ports 59220–59224 in `EXAMPLE-DATA.md`                                                                                                             |
| 0.4 | ⬜     | The look: theme `network-defense` in `tools/course_themes.py`, Urbanist and Intel One Mono, a Material Symbols mark (`security`), the cover                                |
| 0.5 | ⬜     | Checker: add `22-network-defense` to `COURSE_LANGUAGE` in `tools/check_lesson.py` (configuration files linted where tools exist; Suricata rules tested with `suricata -T`) |

## Milestone 1 — English

| ID  | Status | Task                                                                   | Done when               |
| --- | ------ | ---------------------------------------------------------------------- | ----------------------- |
| 1.1 | ⬜     | Lesson 1: Design, Firewalls, and Segmentation (1, 2, 3)                | 0 errors, overlap clean |
| 1.2 | ⬜     | Lesson 2: IDS, IPS, and Remote Access (4, 5)                           | same                    |
| 1.3 | ⬜     | Lesson 3: Zero Trust, DNS, and Gateways (6, 7, 8)                      | same                    |
| 1.4 | ⬜     | Lesson 4: Access Control, Devices, DDoS, and Deception (9, 10, 11, 12) | same                    |
| 1.5 | ⬜     | Lesson 5: Project: Design and Defend the Lab Network (13)              | same                    |
| 1.6 | ⬜     | The full English book, with `book/` front matter                       | built                   |
| 1.7 | ⬜     | **The author's review. Stop**                                          | changes made            |

## Notes

- Lessons hold 5–21 topics; the project stands alone as lesson 5.
- OPNsense on arm64: check when lesson 1 starts, else nftables on Ubuntu.
