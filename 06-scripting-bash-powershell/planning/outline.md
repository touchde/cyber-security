# SCRIPTING WITH BASH AND POWERSHELL — TABLE OF CONTENTS

Automating security work in the two shells every analyst meets: Bash on Linux and PowerShell on Windows, from variables and loops to text processing, scheduling, remoting, logs, and writing scripts that are safe to run.

**Before this course:** Linux, and Windows and Active Directory Fundamentals.

## Chapter 1: Why Scripting Matters

1. Repetitive security tasks
2. Bash or PowerShell
3. Reading scripts before running them
4. A script's shape: input, work, output

## Chapter 2: Bash Variables and Input

1. Shebang and running scripts
2. Variables and quoting
3. Arguments and reading input
4. Exit codes

## Chapter 3: Bash Conditions and Loops

1. if and test
2. case
3. for and while loops
4. Safe defaults: set -euo pipefail

## Chapter 4: Bash Functions and Text Processing

1. Functions
2. grep, sed, and awk in scripts
3. jq for JSON
4. ShellCheck

## Chapter 5: Scheduling With cron

1. cron syntax
2. systemd timers
3. Logging from scheduled scripts
4. cron as a persistence trick

## Chapter 6: PowerShell Objects and the Pipeline

1. Objects, properties, and methods
2. Filtering and sorting
3. Formatting and exporting
4. Working with CSV and JSON

## Chapter 7: PowerShell Scripts and Functions

1. Scripts and parameters
2. Advanced functions
3. Errors: try, catch, and ErrorAction
4. Modules

## Chapter 8: PowerShell Remoting

1. WinRM and SSH remoting
2. Invoke-Command on many machines
3. Just Enough Administration
4. Remoting as a lateral movement path

## Chapter 9: Working With Logs in Both Shells

1. Linux logs with journalctl and Bash
2. Windows logs with Get-WinEvent
3. Counting and summarising events
4. Reports from logs

## Chapter 10: Script Security: Execution Policy and Safe Scripts

1. Execution policy and what it is not
2. Signing PowerShell scripts
3. Script logging and AMSI
4. Secrets out of scripts

## Chapter 11: Practical Project: Automate Daily Security Checks

1. The checks to automate
2. The Linux script
3. The Windows script
4. Scheduling and reports
