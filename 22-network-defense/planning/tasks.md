# Network Defense and Security Architecture — Task Breakdown

Status: ⬜ not started · 🔄 in progress · ✅ done. **Stop** means wait for the author's review before going on.

## Milestone 0 — Get Ready

| ID  | Status | Task                                                                                                                                                                       |
| --- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1 | ✅     | Outline (13 chapters, 52 topics), 3 lessons; planning files (2026-12-10)                                                                                                   |
| 0.2 | ⬜     | **The author's review of the outline and plans. Stop**                                                                                                                     |
| 0.3 | ✅     | Zones, OPNsense VM, and ports 59220–59224 in `EXAMPLE-DATA.md`                                                                                                             |
| 0.4 | ⬜     | The look: theme `network-defense` in `tools/course_themes.py`, Noto Sans and Noto Sans Mono, a Material Symbols mark (`security`), the cover                                |
| 0.5 | ⬜     | Checker: add `22-network-defense` to `COURSE_LANGUAGE` in `tools/check_lesson.py` (configuration files linted where tools exist; Suricata rules tested with `suricata -T`) |

## Milestone 1 — English

| ID  | Status | Task                                                                        | Done when               |
| --- | ------ | --------------------------------------------------------------------------- | ----------------------- |
| 1.1 | ⬜     | Lesson 1: Design, Firewalls, Segmentation, and IDS (1, 2, 3, 4)             | 0 errors, overlap clean |
| 1.2 | ⬜     | Lesson 2: Remote Access, Zero Trust, DNS, Gateways, and NAC (5, 6, 7, 8, 9) | same                    |
| 1.3 | ⬜     | Lesson 3: Devices, DDoS, Deception, and a Project (10, 11, 12, 13)          | same                    |
| 1.4 | ⬜     | The full English book, with `book/` front matter                            | built                   |
| 1.5 | ⬜     | **The author's review. Stop**                                               | changes made            |

## Notes

- OPNsense runs on arm64 only in recent builds; check when lesson 1 starts, else use nftables on Ubuntu.
