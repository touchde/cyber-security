# Windows and Active Directory Fundamentals — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Networking for Security (04). **Prerequisites:** UTM with a Windows 11 ARM evaluation VM, Multipass for `dc-1`, PowerShell 7 on the Mac, about 12 GB of free memory.

## Teaching Style

- **Look with PowerShell.** Every concept is inspected with a command, not only described.
- **Why attackers care.** Each feature is tied to the attack it enables and where it is taught.
- **Logs as evidence.** Changes are followed by the event they write.
- **Build it yourself.** The domain is built from nothing and hardened.

## What Is Different in This Course

| Topic                | What it means for the lessons                                |
| -------------------- | ------------------------------------------------------------ |
| **Checker language** | added when lesson 1 starts: PowerShell with PSScriptAnalyzer |
| **Windows on ARM**   | Windows 11 ARM in UTM; Samba for the domain                  |
| **Screenshots**      | Event Viewer, Group Policy, and UAC dialogs                  |
| **VMs**              | `win-1`, `dc-1`                                              |

## Milestones

| Milestone | Lessons | Notes                                                                                                   |
| --------- | ------- | ------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 05 (PowerShell scripts) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                              |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                             |
| 3         | —       | The author's review                                                                                     |

## Decisions

| Decision | Answer                                                                                                                           |
| -------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Outline  | The draft's 12 lessons became 12 chapters with 48 topics (2026-12-10, for the author's review)                                   |
| Lessons  | 3 lessons (16, 16, 16 topics); book only                                                                                         |
| Lab      | Windows 11 ARM, Samba AD on Ubuntu; Windows Server is the author's decision                                                      |
| Look     | New: theme `windows-active-directory`, Open Sans and Cascadia Code, the Windows logo, a Royal Palace cover (see the book design) |

## Risks

| Risk                               | What we do                               |
| ---------------------------------- | ---------------------------------------- |
| Samba differs from Windows Server  | Name each difference where it shows      |
| Windows evaluation licences expire | Rebuild steps and dates                  |
| Overlap with course 14             | Concepts and defence here; attacks there |
