# Scripting With Bash and PowerShell — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 11 chapters with 65 topics, merged into 4 lessons.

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
| Attackers' use of PowerShell        | Red Teaming and Adversary Emulation (22)       |
| Detecting malicious scripts         | Detection Engineering and Threat Hunting (27)  |

## Lessons

| #   | Lesson                                      | Outline chapters | Topics |
| --- | ------------------------------------------- | ---------------- | ------ |
| 1   | Why Script, and Bash Basics                 | 1, 2, 3          | 17     |
| 2   | Bash Text Processing and Scheduling         | 4, 5             | 13     |
| 3   | PowerShell Objects and Scripts              | 6, 7             | 13     |
| 4   | Remoting, Logs, Safe Scripts, and a Project | 8, 9, 10, 11     | 22     |

### Lesson 1 — Why Script, and Bash Basics (chapters 1, 2, 3)

Book sections: 1 Repetitive security tasks worth automating; 2 Bash or PowerShell: when to use which; 3 Reading a script before running it; 4 A script's shape: input, work, output, exit code; 5 Shebang lines and running scripts; 6 Variables and assignment; 7 Quoting: single, double, and none; 8 Command substitution; 9 Arguments: $1, $@, and shift; 10 Reading input with read; 11 Exit codes and $?; 12 if, test, and [[]]; 13 String, number, and file tests; 14 case statements; 15 for loops; 16 while and until loops; 17 Safe defaults: set -euo pipefail.

Steps (in the VM `ubuntu` unless noted): a one-liner from the internet read line by line; Bash and PowerShell side by side; `~/lab/scripts/failed-logins.sh` grown topic by topic: shebang and `chmod +x`, variables, a quoting bug, command substitution, arguments and `shift`, `read`, exit codes; `[[ ]]` tests on files and strings; `case` on a log line's type; loops over users and logs; `set -euo pipefail` catching a silent failure.

### Lesson 2 — Bash Text Processing and Scheduling (chapters 4, 5)

Book sections: 1 Functions and local variables; 2 Arrays; 3 grep in scripts; 4 sed for edits; 5 awk for columns; 6 jq for JSON; 7 Here documents and temporary files; 8 ShellCheck; 9 cron syntax; 10 User and system crontabs; 11 systemd timers; 12 Logging from scheduled scripts; 13 cron and timers as persistence: how to find them.

Steps: functions with `local`; arrays of IP addresses; `grep`, `sed`, and `awk` extracting fields; `jq` on a JSON alert; here documents and `mktemp`; ShellCheck finding bugs; crontab entries and a systemd timer running the script with logging; a planted cron job found.

### Lesson 3 — PowerShell Objects and Scripts (chapters 6, 7)

Book sections: 1 Objects, properties, and methods; 2 Filtering with Where-Object; 3 Sorting and grouping; 4 Calculated properties; 5 Formatting output; 6 CSV and JSON in and out; 7 Scripts and param blocks; 8 Parameter validation; 9 Advanced functions and CmdletBinding; 10 Errors: try, catch, and ErrorAction; 11 Writing output, verbose, and warnings; 12 Modules; 13 Pester tests in short.

Steps (on the Mac with `pwsh` and in `win-1`): `Get-Member` on processes; filtering, sorting, grouping, and calculated properties; `Export-Csv` and `ConvertTo-Json`; `~/lab/scripts/Get-LocalAdmins.ps1` with a param block and validation; an advanced function; `try`/`catch`; verbose output; a module; a Pester test.

### Lesson 4 — Remoting, Logs, Safe Scripts, and a Project (chapters 8, 9, 10, 11)

Book sections: 1 WinRM and SSH remoting; 2 Enter-PSSession and Invoke-Command; 3 Running on many machines; 4 Just Enough Administration; 5 Remoting events defenders watch; 6 Linux logs with journalctl; 7 auth.log and failed logins in Bash; 8 Windows logs with Get-WinEvent; 9 Filtering by ID and time; 10 Counting and summarising events; 11 A combined report; 12 Execution policy and what it is not; 13 Signing PowerShell scripts; 14 Script block and transcription logging; 15 AMSI; 16 Secrets out of scripts: environment and SecretManagement; 17 Safe file and input handling; 18 Choosing the checks; 19 The Linux script; 20 The Windows script; 21 Scheduling both; 22 The daily report.

Steps: SSH remoting to `win-1`, `Invoke-Command` on two machines, a JEA endpoint, and the events it writes; `journalctl` and `auth.log` summaries in Bash; `Get-WinEvent` summaries of 4625; a combined report; execution policy bypassed in one line and why it is not security; a script signed with a lab certificate; logging and AMSI events; secrets from the environment and SecretManagement; the project: daily checks scripted, scheduled, and reported.

## Promises Between Lessons

| Made in | Promise                             | Kept in                                       |
| ------- | ----------------------------------- | --------------------------------------------- |
| 03      | Commands typed by hand              | 1–2                                           |
| 05      | Event IDs that matter               | 4                                             |
| 4       | Remoting as a lateral movement path | Red Teaming and Adversary Emulation (22)      |
| 4       | Script logging                      | Detection Engineering and Threat Hunting (27) |
