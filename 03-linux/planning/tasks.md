# Linux for Security — Task Breakdown

Status: ⬜ not started · 🔄 in progress · ✅ done. **Stop** means wait for your review before going on.

## Milestone 0 — Get Ready

| ID | Status | Task |
|---|---|---|
| 0.1 | ✅ | Outline (13 chapters), lesson plan, production plan, slide design, sources, lesson brief |
| 0.2 | ✅ | `linux` registered in `tools/course_themes.py` (terminal theme, Work Sans + Fira Code); photo cover (Ta Prohm) with the official Tux logo |
| 0.3 | ✅ | Portable commands run for real on this machine; `dara@ubuntu:~$` prompt standardized |

## Milestone 1 — All English Lessons

| ID | Status | Task | Done when |
|---|---|---|---|
| 1.1 | ✅ | **All 13 lessons, English:** `en/book.md`, `en/slides.md`, `en/script.md` each; slide and script IDs match; no `examples/` leaks | Build passes, 0 slides overflow (verified) |
| 1.2 | ✅ | **Diagrams** (`assets/build_linux_diagrams.py`): where Linux runs (L1), file system tree (L3), permission string (L5), pipeline (L8), SSH keys (L11), hardening layers (L12) | Each screenshotted and checked |
| 1.3 | ✅ | **Full-book files:** `book/README.md`, `book/how-to-use.en.md`, `book/references.en.md` | Drafted |
| 1.4 | ✅ | **PDFs built:** 13 lesson books + 13 slide decks + the 114-page full book in `output/03-linux/` | Build passes |
| 1.5 | ⬜ | **Your review of the 13 English lessons. Stop** | Your changes are made |
| 1.6 | ⬜ | **All 13 lessons in Khmer**, after the English review | Checker and build pass |

## Notes

- **Command output:** portable commands (`ls`, `grep`, `chmod`, pipes, `ping`, `dig`, `curl`, `ssh-keygen`) were run for real; Linux-only tools (`apt`, `systemctl`, `journalctl`, `ss`, `ufw`, `fail2ban`, `nginx`) are shown in real Ubuntu form. IP addresses in attack examples are made up.
- **Screenshots still to capture** (lesson 2): the VM settings screen and the Ubuntu installer's account screen (`SCREENSHOT TODO` markers draw placeholders until then).
- **No storyline.** Topic-driven; each lesson stands alone.
