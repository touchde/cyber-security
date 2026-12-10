# Endpoint and System Hardening — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Network Defense and Security Architecture (22). **Prerequisites:** UTM, Multipass, Ansible on the Mac, `win-1`, about 16 GB of free memory.

## Teaching Style

- **Measure before and after.**
- **Audit mode first.** Every blocking control starts in audit.
- **Three platforms.**
- **As code.** The fleet is hardened from Ansible.

## What Is Different in This Course

| Topic                | What it means for the lessons       |
| -------------------- | ----------------------------------- |
| **Checker language** | added when lesson 1 starts: Ansible |
| **Fleet**            | three to five VMs                   |

## Milestones

| Milestone | Lessons | Notes                                                                                        |
| --------- | ------- | -------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 23 (Ansible) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                   |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                  |
| 3         | —       | The author's review                                                                          |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 12 lessons became 12 chapters with 48 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 16, 16 topics); book only                                                       |
| Tools    | Lynis 3.1, OpenSCAP 1.4, osquery 5.24, Ansible, Wazuh                                          |
| Look     | New: theme `endpoint-hardening`, Public Sans and Overpass Mono, a Banteay Srei cover           |

## Risks

| Risk                            | What we do                  |
| ------------------------------- | --------------------------- |
| Blocking controls break lab VMs | Snapshots and audit mode    |
| macOS VM limits                 | Read-only checks on the Mac |
