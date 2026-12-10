# Windows and Active Directory Fundamentals — Task Breakdown

Status: ⬜ not started · 🔄 in progress · ✅ done. **Stop** means wait for the author's review before going on.

## Milestone 0 — Get Ready

| ID  | Status | Task                                                                                                                                                                     |
| --- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 0.1 | ✅     | Outline (12 chapters, 48 topics), 3 lessons; planning files (2026-12-10)                                                                                                 |
| 0.2 | ⬜     | **The author's review of the outline and plans. Stop**                                                                                                                   |
| 0.3 | ✅     | The domain `ad.acme.example`, `dc-1`, `win-1`, and ports 59050–59059 in `EXAMPLE-DATA.md`; the Windows Server question for the author                                    |
| 0.4 | ⬜     | The look: theme `windows-active-directory` in `tools/course_themes.py`, Open Sans and Cascadia Code, the Windows logo (if Microsoft's rules allow) and credit, the cover |
| 0.5 | ⬜     | Checker: add `05-windows-active-directory` to `COURSE_LANGUAGE` (PowerShell scripts checked with PSScriptAnalyzer; config files compared line by line)                   |

## Milestone 1 — English

| ID  | Status | Task                                                                   | Done when               |
| --- | ------ | ---------------------------------------------------------------------- | ----------------------- |
| 1.1 | ⬜     | Lesson 1: Windows, PowerShell, Users, and Permissions (1, 2, 3, 4)     | 0 errors, overlap clean |
| 1.2 | ⬜     | Lesson 2: Processes, Event Logs, and Active Directory (5, 6, 7, 8)     | same                    |
| 1.3 | ⬜     | Lesson 3: Kerberos, a Domain, Hardening, and a Project (9, 10, 11, 12) | same                    |
| 1.4 | ⬜     | The full English book, with `book/` front matter                       | built                   |
| 1.5 | ⬜     | **The author's review. Stop**                                          | changes made            |

## Notes

- The author decides whether a Windows Server domain controller (x86 or cloud) replaces Samba for some topics.
- Windows evaluation VMs expire; note the date and how to rebuild.
