# Security Operations (SOC) — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Network Defense and Security Architecture (22). **Prerequisites:** Docker Desktop with 12 GB for containers, `win-1`, Ubuntu VMs.

## Teaching Style

- **Real alerts.** From safe test activity and public datasets.
- **Triage as a skill.**
- **ATT&CK as the language.**
- **Metrics that help.**

## What Is Different in This Course

| Topic                | What it means for the lessons       |
| -------------------- | ----------------------------------- |
| **Checker language** | added when lesson 1 starts: configs |
| **Containers**       | `cs-soc-*`                          |

## Milestones

| Milestone | Lessons | Notes                                                                                        |
| --------- | ------- | -------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 25 (configs) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                   |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                  |
| 3         | —       | The author's review                                                                          |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 13 lessons became 13 chapters with 52 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 16, 20 topics); book only                                                       |
| Lab      | Wazuh, Suricata, Zeek, Sysmon, TheHive, Shuffle                                                |
| Look     | New: theme `security-operations`, Roboto and Cousine, a Wat Phnom cover                        |

## Risks

| Risk             | What we do                 |
| ---------------- | -------------------------- |
| Memory           | One stack at a time        |
| Dataset licences | Check each dataset's terms |
