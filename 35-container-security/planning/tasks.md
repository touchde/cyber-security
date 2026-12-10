# Container and Kubernetes Security — Task Breakdown

Status: ⬜ not started · 🔄 in progress · ✅ done. **Stop** means wait for the author's review before going on.

## Milestone 0 — Get Ready

| ID  | Status | Task                                                                                                                                                            |
| --- | ------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1 | ✅     | Outline (13 chapters, 62 topics), 4 lessons; planning files (2026-12-10)                                                                                        |
| 0.2 | ⬜     | **The author's review of the outline and plans. Stop**                                                                                                          |
| 0.3 | ✅     | kind clusters and ports 59350–59353 in `EXAMPLE-DATA.md`                                                                                                        |
| 0.4 | ⬜     | The look: theme `container-security` in `tools/course_themes.py`, Red Hat Text and Monaspace Xenon, the Kubernetes logo (CNCF guidelines) and credit, the cover |
| 0.5 | ⬜     | Checker: add `35-container-security` to `COURSE_LANGUAGE` in `tools/check_lesson.py` (manifests validated with kubeconform; Falco rules tested)                 |

## Milestone 1 — English

| ID  | Status | Task                                                                                        | Done when               |
| --- | ------ | ------------------------------------------------------------------------------------------- | ----------------------- |
| 1.1 | ⬜     | Lesson 1: Isolation and Docker (1, 2)                                                       | 0 errors, overlap clean |
| 1.2 | ⬜     | Lesson 2: Images, Scanning, and Escapes (3, 4, 5)                                           | same                    |
| 1.3 | ⬜     | Lesson 3: Kubernetes, Threats, and RBAC (6, 7, 8)                                           | same                    |
| 1.4 | ⬜     | Lesson 4: Network Policies, Pod Security, Secrets, Falco, and a Project (9, 10, 11, 12, 13) | same                    |
| 1.5 | ⬜     | The full English book, with `book/` front matter                                            | built                   |
| 1.6 | ⬜     | **The author's review. Stop**                                                               | changes made            |

## Notes

- Lessons hold 11–22 topics.
- One cluster at a time to save memory.
