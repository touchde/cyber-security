# Reverse Engineering — Task Breakdown

Status: ⬜ not started · 🔄 in progress · ✅ done. **Stop** means wait for the author's review before going on.

## Milestone 0 — Get Ready

| ID  | Status | Task                                                                                                                                                                                |
| --- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1 | ✅     | Outline (14 chapters, 97 topics), 5 lessons; planning files (2026-12-10)                                                                                                            |
| 0.2 | ⬜     | **The author's review of the outline and plans. Stop**                                                                                                                              |
| 0.3 | ✅     | Ports 59170–59179 in `EXAMPLE-DATA.md` (already listed)                                                                                                                             |
| 0.4 | ⬜     | The look: theme `reverse-engineering` in `tools/course_themes.py`, Archivo and Chivo Mono, the Ghidra logo (if its licence allows) or a Material Symbols mark (`memory`), the cover |
| 0.5 | ⬜     | Checker: add `17-reverse-engineering` to `COURSE_LANGUAGE` in `tools/check_lesson.py` (C programs compile and run; objdump output compared; Ghidra scripts run headless)            |

## Milestone 1 — English

| ID  | Status | Task                                                               | Done when               |
| --- | ------ | ------------------------------------------------------------------ | ----------------------- |
| 1.1 | ⬜     | Lesson 1: Purpose, Compilation, and Executable Formats (1, 2, 3)   | 0 errors, overlap clean |
| 1.2 | ⬜     | Lesson 2: x86-64, Calling Conventions, and ARM (4, 5, 6)           | same                    |
| 1.3 | ⬜     | Lesson 3: Ghidra and Debuggers (7, 8)                              | same                    |
| 1.4 | ⬜     | Lesson 4: C in Assembly, Triage, and Crackmes (9, 10, 11)          | same                    |
| 1.5 | ⬜     | Lesson 5: Managed Code, Anti-Reversing, and a Project (12, 13, 14) | same                    |
| 1.6 | ⬜     | The full English book, with `book/` front matter                   | built                   |
| 1.7 | ⬜     | **The author's review. Stop**                                      | changes made            |

## Notes

- Lessons hold 14–17 topics.
- x86-64 binaries run under emulation on Apple Silicon; note speed.
