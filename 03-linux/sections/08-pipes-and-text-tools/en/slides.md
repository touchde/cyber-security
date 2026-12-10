---
title: "Linux for Security — Section 8: Pipes, Redirection, and Text Tools"
videos:
  1: Streams, Redirection, and Pipes
  2: grep, Counting, and a Real Log Analysis
---

<!-- 1.1 -->
<!-- layout: title -->

# Pipes, Redirection, and Text Tools

## Video 1 · Streams, Redirection, and Pipes

Linux for Security · Section 8

In this video, you will learn:

- The three text streams
- Redirection: saving output to files
- Pipes: joining commands

---

<!-- 1.2 -->

# Three streams

Every command has three text channels (course 02: input/processing/output):

- **stdin** — where it reads input (default: keyboard).
- **stdout** — its normal output (default: screen).
- **stderr** — error messages (a separate channel).

The shell's power comes from **redirecting** these, into a file, or into another command. This simple model is the foundation of the whole lesson.

---

<!-- 1.3 -->

# Redirection: output to a file

```console
dara@ubuntu:~$ grep "Failed password" auth.log > failures.txt
```

- **`>`** write to a file, **replacing** it (overwrites, no warning!).
- **`>>`** **append** to the end (safe).
- `<` feed a file as input; `2>` capture errors.

In security: **preserve evidence and output** — an investigator saves command output for the record. Use **`>>`** when you mean to add.

---

<!-- 1.4 -->
<!-- layout: visual -->

# Pipes: join commands

![A pipeline: a file flows through small commands joined by the pipe symbol, read, keep failed logins, group, count, ending in the answer.](../../../../assets/diagrams/03-linux/pipeline.svg)

A **pipe `|`** sends one command's **output** to the next's **input**. "Small tools that each do one thing well, combined." Build left to right, output narrowing to the answer.

---

<!-- 1.5 -->
<!-- layout: recap -->

# Recap: streams, redirection, pipes

- Three streams: **stdin / stdout / stderr**.
- **`>`** overwrites, **`>>`** appends, redirect to save evidence/output.
- **`|`** chains small tools, one command's output into the next, the heart of the command line.

**Next video:** grep, counting, and a real log analysis that finds an attacker.

---

<!-- 2.1 -->
<!-- layout: title -->

# Pipes, Redirection, and Text Tools

## Video 2 · grep, Counting, and a Real Log Analysis

Linux for Security · Section 8

In this video, you will learn:

- `grep`: searching text
- `cut`, `sort`, `uniq -c`, `wc`
- A pipeline that finds a brute-force attack

---

<!-- 2.2 -->

# grep: the workhorse

```console
dara@ubuntu:~$ grep "Failed password" auth.log
... Failed password for root from 185.22.1.9
```

`grep "pattern" file` prints matching lines. Flags:

- **`-i`** ignore case · **`-v`** invert (non-matching) · **`-c`** count
- **`-r`** recursive · **`-oE`** only the match (regex, Python course)

**"Grep the logs"** is every SOC analyst's reflex, logs for an IP, code for a password, data for a keyword.

---

<!-- 2.3 -->

# Counting: cut, sort, uniq, wc

Small tools that turn lines into answers:

- **`cut`** extract a column · **`sort`** order (`-n` numeric, `-r` reverse)
- **`uniq -c`** collapse + **count** adjacent duplicates (needs `sort` first)
- **`wc -l`** count lines ("how many?")

```console
dara@ubuntu:~$ grep -c "Failed password" auth.log
4
```

From "10,000 lines" to "the three IPs responsible, and how often."

---

<!-- 2.4 -->

# A real log analysis

Who is attacking the SSH server, and how hard?

```console
dara@ubuntu:~$ grep "Failed password" auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -rn
   3 from 185.22.1.9
   1 from 91.3.7.44
```

1. keep failed logins → 2. extract the IP → 3. `sort` → 4. `uniq -c` count → 5. `sort -rn` rank.

**`185.22.1.9` failed 3× on root/admin, a brute-force attack.** Real SOC work (course 26), from five tiny commands.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: real analysis from pipes

- **`grep`** finds matching lines (learn `-i -v -c -r -oE`).
- **`sort | uniq -c | sort -rn`** groups, counts, and ranks, raw log → clear answer.
- The pipeline `grep … | sort | uniq -c | sort -rn` **surfaces attackers in seconds**.
- This is the foundation of log analysis, detection, and investigation.

**Next lesson:** the network from the command line, networking commands.
