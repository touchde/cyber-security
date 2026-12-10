# Scripting With Bash and PowerShell — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 11 lessons became 11 chapters with 44 topics, merged into 2 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Linux for Security (03) and Windows and Active Directory Fundamentals (05). The learner leaves able to read a script before running it; write safe Bash scripts with conditions, loops, functions, and text tools that pass ShellCheck; schedule them; write PowerShell scripts and functions that use objects, handle errors, and run on many machines; summarise logs in both shells; sign scripts and keep secrets out; and automate daily security checks on Linux and Windows.

**Decisions (2026-12-10):**

- **Bash 5 in an Ubuntu 26.04 VM (`ubuntu`) and on the Mac** (Homebrew Bash, as the Mac's `/bin/bash` is 3.2); **PowerShell 7.7** on the Mac and in the Windows 11 VM `win-1` from course 05, Windows PowerShell 5.1 noted where it differs.
- **Security tasks, not toy programs:** failed SSH logins counted, new users found, a file-integrity check with hashes, local admins listed, Windows logon failures summarised, a daily report written to a file.
- **Remoting in the lab only:** PowerShell remoting over SSH from the Mac to `win-1`, and WinRM between domain machines from course 05; JEA shown as the safe way.
- **Linters:** ShellCheck and PSScriptAnalyzer on every script.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                               | Taught in full in                              |
| ----------------------------------- | ---------------------------------------------- |
| Linux commands and logs             | Linux for Security (03)                        |
| Windows users, logs, and the domain | Windows and Active Directory Fundamentals (05) |
| Python automation                   | Python for Security (07)                       |
| Attackers' use of PowerShell        | Red Teaming and Adversary Emulation (21)       |
| Detecting malicious scripts         | Detection Engineering and Threat Hunting (26)  |

## Lessons

| #   | Lesson                             | Outline chapters   | Topics |
| --- | ---------------------------------- | ------------------ | ------ |
| 1   | Bash for Security Work             | 1, 2, 3, 4, 5      | 20     |
| 2   | PowerShell, Logs, and Safe Scripts | 6, 7, 8, 9, 10, 11 | 24     |

### Lesson 1 — Bash for Security Work (chapters 1, 2, 3, 4, 5)

Book sections: 1 Repetitive security tasks; 2 Bash or PowerShell; 3 Reading scripts before running them; 4 A script's shape: input, work, output; 5 Shebang and running scripts; 6 Variables and quoting; 7 Arguments and reading input; 8 Exit codes; 9 if and test; 10 case; 11 for and while loops; 12 Safe defaults: set -euo pipefail; 13 Functions; 14 grep, sed, and awk in scripts; 15 jq for JSON; 16 ShellCheck; 17 cron syntax; 18 systemd timers; 19 Logging from scheduled scripts; 20 cron as a persistence trick.

Steps (in the VM `ubuntu` unless noted): a dangerous one-liner from the internet read line by line; Bash and PowerShell side by side; `~/lab/scripts/failed-logins.sh` grown topic by topic: shebang and `chmod +x`, variables and a quoting bug, arguments and `read`, exit codes; `if`, `test`, and `case` on a log line's type; loops over users and log files; `set -euo pipefail` catching a silent failure; functions; `grep`, `sed`, and `awk` extracting IP addresses; `jq` on a JSON alert; ShellCheck finding bugs; a cron job and a systemd timer running the script, with logging; a planted cron job found as persistence.

### Lesson 2 — PowerShell, Logs, and Safe Scripts (chapters 6, 7, 8, 9, 10, 11)

Book sections: 1 Objects, properties, and methods; 2 Filtering and sorting; 3 Formatting and exporting; 4 Working with CSV and JSON; 5 Scripts and parameters; 6 Advanced functions; 7 Errors: try, catch, and ErrorAction; 8 Modules; 9 WinRM and SSH remoting; 10 Invoke-Command on many machines; 11 Just Enough Administration; 12 Remoting as a lateral movement path; 13 Linux logs with journalctl and Bash; 14 Windows logs with Get-WinEvent; 15 Counting and summarising events; 16 Reports from logs; 17 Execution policy and what it is not; 18 Signing PowerShell scripts; 19 Script logging and AMSI; 20 Secrets out of scripts; 21 The checks to automate; 22 The Linux script; 23 The Windows script; 24 Scheduling and reports.

Steps (on the Mac with `pwsh` and in `win-1`): objects with `Get-Member`; `Where-Object` and `Sort-Object` on processes; `Export-Csv` and `ConvertTo-Json`; `~/lab/scripts/Get-LocalAdmins.ps1` with parameters, an advanced function with `[CmdletBinding()]`, `try`/`catch`, and a module; remoting over SSH to `win-1` and `Invoke-Command` on two machines; a JEA endpoint allowing only two commands; remoting events defenders watch; `journalctl` summaries in Bash and `Get-WinEvent` summaries of 4625 in PowerShell; a combined report; execution policy bypassed in one line and why it is not security; a script signed with a lab certificate; script block logging and AMSI shown in events; secrets from environment variables and SecretManagement; the project: daily checks scripted for Linux and Windows, scheduled, and writing one report.

## Promises Between Lessons

| Made in | Promise                             | Kept in                                       |
| ------- | ----------------------------------- | --------------------------------------------- |
| 03      | Commands typed by hand              | 1                                             |
| 05      | Event IDs that matter               | 2                                             |
| 2       | Remoting as a lateral movement path | Red Teaming and Adversary Emulation (21)      |
| 2       | Script logging                      | Detection Engineering and Threat Hunting (26) |
