# Scripting With Bash and PowerShell — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Linux for Security (03) and Windows and Active Directory Fundamentals (05). **Prerequisites:** The VM `ubuntu`, the Windows VM `win-1`, Homebrew Bash 5 and PowerShell 7 on the Mac, ShellCheck, PSScriptAnalyzer.

## Teaching Style

- **Read before you run.** Every script is read line by line before it runs.
- **Real security tasks.** Each script solves a job analysts do.
- **Two shells, side by side.** The same task in Bash and PowerShell where it helps.
- **Safe by default.** Linters, strict modes, signing, and no secrets in scripts.

## What Is Different in This Course

| Topic                | What it means for the lessons                               |
| -------------------- | ----------------------------------------------------------- |
| **Checker language** | added when lesson 1 starts: ShellCheck and PSScriptAnalyzer |
| **Two shells**       | Bash 5 and PowerShell 7 (and 5.1 noted)                     |
| **Remoting**         | SSH to `win-1`, WinRM inside the course 05 domain           |
| **VMs**              | `ubuntu`, `win-1`                                           |

## Milestones

| Milestone | Lessons | Notes                                                                                                             |
| --------- | ------- | ----------------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 06 (ShellCheck, PSScriptAnalyzer) |
| 1         | 1–2     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                        |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                                       |
| 3         | —       | The author's review                                                                                               |

## Decisions

| Decision | Answer                                                                                                                                     |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Outline  | The draft's 11 lessons became 11 chapters with 44 topics (2026-12-10, for the author's review)                                             |
| Lessons  | 2 lessons (20, 24 topics); book only                                                                                                       |
| Tools    | Bash 5, PowerShell 7.7, ShellCheck, PSScriptAnalyzer, jq                                                                                   |
| Look     | New: theme `scripting-bash-powershell`, Rubik and Ubuntu Mono, the Bash and PowerShell logos, a Central Market cover (see the book design) |

## Risks

| Risk                                  | What we do                                  |
| ------------------------------------- | ------------------------------------------- |
| Readers run scripts from the internet | Reading first is the first topic            |
| PowerShell 5.1 and 7 differ           | Name differences where they show            |
| Overlap with devops' Scripting course | Security tasks here; operations tasks there |
