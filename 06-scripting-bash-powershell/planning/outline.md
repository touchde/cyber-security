# SCRIPTING WITH BASH AND POWERSHELL — TABLE OF CONTENTS

Automating security work in the two shells every analyst meets: Bash on Linux and PowerShell on Windows, from variables and loops to text processing, scheduling, remoting, logs, and writing scripts that are safe to run.

**Before this course:** Linux, and Windows and Active Directory Fundamentals.

## Chapter 1: Why Scripting Matters

1. Repetitive security tasks worth automating
2. Bash or PowerShell: when to use which
3. Reading a script before running it
4. A script's shape: input, work, output, exit code

## Chapter 2: Bash Variables and Input

1. Shebang lines and running scripts
2. Variables and assignment
3. Quoting: single, double, and none
4. Command substitution
5. Arguments: $1, $@, and shift
6. Reading input with read
7. Exit codes and $?

## Chapter 3: Bash Conditions and Loops

1. if, test, and [[]]
2. String, number, and file tests
3. case statements
4. for loops
5. while and until loops
6. Safe defaults: set -euo pipefail

## Chapter 4: Bash Functions and Text Processing

1. Functions and local variables
2. Arrays
3. grep in scripts
4. sed for edits
5. awk for columns
6. jq for JSON
7. Here documents and temporary files
8. ShellCheck

## Chapter 5: Scheduling With cron

1. cron syntax
2. User and system crontabs
3. systemd timers
4. Logging from scheduled scripts
5. cron and timers as persistence: how to find them

## Chapter 6: PowerShell Objects and the Pipeline

1. Objects, properties, and methods
2. Filtering with Where-Object
3. Sorting and grouping
4. Calculated properties
5. Formatting output
6. CSV and JSON in and out

## Chapter 7: PowerShell Scripts and Functions

1. Scripts and param blocks
2. Parameter validation
3. Advanced functions and CmdletBinding
4. Errors: try, catch, and ErrorAction
5. Writing output, verbose, and warnings
6. Modules
7. Pester tests in short

## Chapter 8: PowerShell Remoting

1. WinRM and SSH remoting
2. Enter-PSSession and Invoke-Command
3. Running on many machines
4. Just Enough Administration
5. Remoting events defenders watch

## Chapter 9: Working With Logs in Both Shells

1. Linux logs with journalctl
2. auth.log and failed logins in Bash
3. Windows logs with Get-WinEvent
4. Filtering by ID and time
5. Counting and summarising events
6. A combined report

## Chapter 10: Script Security: Execution Policy and Safe Scripts

1. Execution policy and what it is not
2. Signing PowerShell scripts
3. Script block and transcription logging
4. AMSI
5. Secrets out of scripts: environment and SecretManagement
6. Safe file and input handling

## Chapter 11: Practical Project: Automate Daily Security Checks

1. Choosing the checks
2. The Linux script
3. The Windows script
4. Scheduling both
5. The daily report
