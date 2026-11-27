# Section 8: Pipes, Redirection, and Text Tools

> Covers chapter 8 in the [outline](../../../planning/outline.md).

## What You Will Learn

- Input, output, and error streams.
- Redirection: saving output to files.
- Pipes: joining commands.
- Searching text with `grep`.
- Cutting and counting with `cut`, `sort`, `uniq`, and `wc`.
- Building a pipeline to analyze a log.

## Before You Start

You need lessons 3–4 (files and reading them). This is the lesson where the command line becomes *powerful*, and where many people finally "get" why security people love it. The idea is simple: small commands that each do one thing, joined together, do work that no single tool offers. The examples analyze a log the way a defender really does. All output is from real runs, shown with the `dara@ubuntu:~$` prompt.

---

## 1. Input, Output, and Error Streams

Every Linux command has three standard "streams", three channels of text (an idea from How Computers Work: input, processing, output):

- **Standard input (stdin):** where a command reads its input (by default, the keyboard).
- **Standard output (stdout):** where it writes its normal output (by default, the screen).
- **Standard error (stderr):** where it writes error messages (also the screen, but a separate channel).

Normally you do not think about these: you type, and output appears on screen. But the power of the shell comes from **redirecting** these streams, sending output into a file instead of the screen (topic 2), or feeding one command's output into another's input (topic 3). Keeping error separate from normal output also matters: it lets you capture results while still seeing (or separately logging) the errors. This simple model, three text streams you can redirect, is the foundation of everything in this lesson.

## 2. Redirection: Saving Output to Files

**Redirection** sends a command's output to a file instead of the screen, using `>`:

```console
dara@ubuntu:~$ grep "Failed password" auth.log > failures.txt
```

This runs the `grep` (topic 4) and writes its output into `failures.txt` instead of showing it. Two forms:

- **`>`** writes to a file, **replacing** its contents (careful, it overwrites without warning).
- **`>>`** **appends** to a file, adding to the end (safe for logs you build up).

You can also redirect *input* with `<` (feed a file into a command's stdin), and send errors separately with `2>` (stderr). Redirection is everywhere in real work: saving a scan's results, building a report, keeping a record. In security it is how you **preserve evidence and output**: an investigator saves command output to a file for the case record, and a script saves its findings for later. The key habit to respect: `>` overwrites, so reach for `>>` when you mean to add, not replace.

## 3. Pipes: Joining Commands

Here is the heart of it. A **pipe**, written **`|`**, connects the **output of one command to the input of the next**, so data flows through a chain of small tools. Each command does one job and hands its result to the next.

![A pipeline: a file's contents flow left to right through small commands joined by the pipe symbol — read the file, keep the failed logins, group them, count each — ending in the answer. Each command's output is the next one's input.](../../../../assets/diagrams/03-linux/pipeline.svg)

The Unix philosophy is "small tools that each do one thing well, combined." A pipe is how you combine them. For example, to see only the failed logins in a huge log, you pipe the file through `grep`:

```console
dara@ubuntu:~$ grep "Failed password" auth.log
Nov 27 09:02:11 server sshd[520]: Failed password for root from 185.22.1.9
Nov 27 09:02:14 server sshd[521]: Failed password for root from 185.22.1.9
Nov 27 09:02:17 server sshd[522]: Failed password for admin from 185.22.1.9
Nov 27 09:05:40 server sshd[540]: Failed password for root from 91.3.7.44
```

That is one tool. The magic is chaining several (topic 6). Pipes turn the handful of commands you know into endless combinations, which is exactly why the command line beats clicking for data work, and why it is the native tool of log analysis, forensics, and investigation. You build a pipeline left to right, adding one tool at a time, watching the output narrow toward the answer.

## 4. Searching Text: grep

The single most useful text tool is **`grep`**: it searches text and prints only the lines that match a pattern. You just saw it find failed logins. The basic form is `grep "pattern" file`, and a few flags make it far more powerful:

- **`grep -i`** ignores case (match "error", "Error", "ERROR").
- **`grep -r`** searches recursively through a directory of files.
- **`grep -v`** *inverts*: show lines that do **not** match (to filter noise out).
- **`grep -c`** counts matching lines instead of printing them.
- **`grep -oE "pattern"`** prints only the matching part, using a fuller pattern (a **regular expression**, studied in the Python course).

`grep` is the workhorse of finding things in text, and in security you grep constantly: through logs for a suspicious IP or username, through source code for a hardcoded password, through captured data for a keyword. "Grep the logs" is a basic reflex of every SOC analyst and incident responder. Learning `grep` well pays off in every later course.

## 5. Cutting and Counting: cut, sort, uniq, and wc

A few more small tools turn matched lines into answers:

- **`cut`** extracts columns from each line (for example, a specific field).
- **`sort`** orders lines (alphabetically, or `-n` numerically, `-r` reversed).
- **`uniq -c`** collapses repeated adjacent lines and **counts** them (the input must be sorted first, so `sort | uniq -c` is a classic pair).
- **`wc`** counts: **`wc -l`** counts lines, which answers "how many?".

Each is trivial alone; together they summarize data. Want to know how many failed login attempts there were in total? Count the matching lines:

```console
dara@ubuntu:~$ grep -c "Failed password" auth.log
4
```

`grep -c` counted four failed attempts. `wc -l` would do the same on piped output. These counting-and-grouping tools are how you turn a raw log into a summary: not "here are 10,000 lines", but "here are the three IP addresses responsible, and how many times each tried." That shift, from raw data to a clear answer, is the whole point of the next topic.

## 6. Building a Pipeline: A First Log Analysis

Now put it all together to do real security work: find out *who* is attacking an SSH server and how hard. We want, from the auth log, the attacking IP addresses ranked by how many times each failed to log in, a classic sign of a **brute-force attack** (many password guesses). Build the pipeline one tool at a time:

```console
dara@ubuntu:~$ grep "Failed password" auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -rn
   3 from 185.22.1.9
   1 from 91.3.7.44
```

Read the pipeline left to right, each `|` passing results onward:

1. **`grep "Failed password"`** keeps only the failed-login lines.
2. **`grep -oE 'from [0-9.]+'`** extracts just the `from <IP>` part of each.
3. **`sort`** groups identical IPs together (so `uniq` can count them).
4. **`uniq -c`** collapses and counts each IP.
5. **`sort -rn`** sorts by that count, highest first.

The answer is immediate and actionable: **`185.22.1.9` failed three times**, against the `root` and `admin` accounts, that is someone trying to break in, while `91.3.7.44` tried once. In a real log of millions of lines, this exact pipeline surfaces the attackers in seconds. You have just done real SOC work (course 25): reading an auth log to find a brute-force attempt. And you did it by combining five tiny commands, none of which is complicated on its own.

This is why the command line is the security professional's tool. The commands from this lesson, `grep`, `cut`, `sort`, `uniq`, `wc`, joined by pipes and saved with redirection, are the foundation of log analysis, detection, and investigation. You will use this exact style of pipeline throughout the defensive courses, and the Python course will teach you to automate it further. Next, we turn to the network from the Linux command line: the networking commands.

---

## Common Mistakes

**1. Using `>` when you mean `>>`.** `>` overwrites the file without warning; `>>` appends. Overwriting a file you meant to add to loses data.

**2. Forgetting `uniq` needs sorted input.** `uniq -c` only collapses *adjacent* duplicates, so `sort` must come first. The pair is `sort | uniq -c`.

**3. Trying to do it all in one command.** The power is *combining* small tools with pipes, building left to right. Don't look for a single mega-tool.

**4. Not using `grep` flags.** `-i` (ignore case), `-v` (invert), `-c` (count), `-r` (recursive) turn `grep` from basic to powerful. Learn them.

**5. Writing output to the screen when you need a record.** For evidence or reports, redirect to a file (`>`/`>>`). Screen output scrolls away.

## Summary

| Tool / idea | Remember |
|---|---|
| stdin / stdout / stderr | The three text streams a command reads and writes |
| `>` / `>>` | Redirect output to a file: overwrite / append |
| `\|` (pipe) | Send one command's output into the next's input |
| `grep "pat" file` | Print matching lines; flags `-i -v -c -r -oE` |
| `cut` / `sort` / `uniq -c` / `wc -l` | Extract fields / order / count duplicates / count lines |
| Pipeline | Chain small tools left to right into one powerful command |
| Log analysis | `grep ... \| sort \| uniq -c \| sort -rn` surfaces attackers from a log |

## Check Your Understanding

1. What are stdin, stdout, and stderr?
2. What is the difference between `>` and `>>`, and why does the difference matter?
3. In your own words, what does a pipe (`|`) do?
4. Name three useful `grep` flags and what each does.
5. Why must `sort` come before `uniq -c`?
6. Walk through what `grep "Failed password" auth.log | sort | uniq -c` produces, step by step.
7. Why is building pipelines central to security work?

**Answers**

1. The three standard streams of a command: standard input (where it reads input, default the keyboard), standard output (its normal output, default the screen), and standard error (error messages, a separate channel).
2. `>` writes output to a file, replacing its contents; `>>` appends to the end. It matters because `>` overwrites without warning, so using it where you meant `>>` destroys the file's previous contents.
3. It connects the output of one command to the input of the next, so data flows through a chain of small tools, each doing one job and passing its result on.
4. Any three: `-i` (ignore case), `-v` (show non-matching lines), `-c` (count matches), `-r` (search recursively), `-oE` (print only the matching part, with a fuller pattern).
5. Because `uniq -c` only collapses and counts *adjacent* identical lines, so identical lines must first be grouped together, which `sort` does.
6. `grep` keeps only the failed-password lines; `sort` groups identical lines together; `uniq -c` collapses each run of identical lines into one line prefixed with how many times it occurred, giving a count of each distinct failed-login line.
7. Because security work is largely turning raw data (logs, captures, files) into clear answers, and pipelines combine small tools to filter, extract, group, and count exactly that, which is faster and more flexible than any single click-based tool.

## Practice

In your VM, create a file `auth.log` with a few lines like the ones in this lesson (some `Failed password ... from <IP>` lines, a couple of `Accepted password` lines), then:

1. Use `grep` to show only the failed-login lines. Then use `grep -c` to count them.
2. Redirect the failed lines into a file `failures.txt` with `>`, then confirm with `cat failures.txt`.
3. Build the pipeline `grep "Failed password" auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -rn` and read the result: which IP failed the most, and is that a sign of an attack?

### A Worked Example

1. `grep "Failed password" auth.log` prints the failed lines; `grep -c "Failed password" auth.log` prints the number (for example `4`).
2. `grep "Failed password" auth.log > failures.txt` saves them; `cat failures.txt` shows the same failed lines, now stored in the file.
3. The pipeline prints something like `3 from 185.22.1.9` and `1 from 91.3.7.44`. The IP `185.22.1.9` failed three times (against `root` and `admin`), a sign of a brute-force attempt, exactly what a SOC analyst watches for. In a real million-line log, this pipeline would surface the attacker in seconds.
