# Section 8: Pipes, Redirection, and Text Tools — Video Scripts

Two videos, about 9 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher builds the pipeline live on a sample `auth.log` in the Ubuntu VM.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Streams, Redirection, and Pipes | 1.1–1.5 | about 4 min |
| 2 | grep, Counting, and a Real Log Analysis | 2.1–2.5 | about 5 min |

---

## Video 1 — Streams, Redirection, and Pipes

### 1.1 — Title

**Show:** slide 1.1

**Say:** This is the lesson where the command line becomes powerful, and where many people finally get why security people love it. The idea is simple: small commands that each do one thing, joined together, do work no single tool offers. We start with the plumbing: streams, redirection, and pipes.

**Time:** about 0:25

### 1.2 — Three streams

**Show:** slide 1.2

**Say:** Every Linux command has three standard streams, three channels of text, which echoes the input, processing, output idea from How Computers Work. Standard input, stdin, is where a command reads its input, by default the keyboard. Standard output, stdout, is where it writes its normal output, by default the screen. And standard error, stderr, is where it writes error messages, also the screen but a separate channel. Normally you don't think about these, you type and output appears. But the power of the shell comes from redirecting them: sending output into a file instead of the screen, or feeding one command's output into another's input. This simple model, three text streams you can redirect, is the foundation of everything in this lesson.

**Time:** about 0:50

### 1.3 — Redirection: output to a file

**Show:** slide 1.3

**Do:** Run `grep "Failed password" auth.log > failures.txt`, then `cat failures.txt`.

**Say:** Redirection sends a command's output to a file instead of the screen, using the greater-than sign. In the demo, this runs a grep and writes its output into failures.txt instead of showing it. There are two forms. A single greater-than writes to a file, replacing its contents, and be careful, it overwrites without warning. A double greater-than appends to the file, adding to the end, which is safe for logs you build up. You can also redirect input with a less-than sign, and send errors separately with 2-greater-than. In security, redirection is how you preserve evidence and output: an investigator saves command output to a file for the case record. The habit to respect: single greater-than overwrites, so reach for the double when you mean to add, not replace.

**Time:** about 0:50

### 1.4 — Pipes: join commands

**Show:** slide 1.4

**Say:** Here's the heart of it. A pipe, written as the vertical bar, connects the output of one command to the input of the next, so data flows through a chain of small tools, each doing one job and handing its result on. The Unix philosophy is "small tools that each do one thing well, combined", and a pipe is how you combine them. For example, to see only the failed logins in a huge log, you pipe the file through grep. That's one tool; the magic is chaining several, which we'll do next. Pipes turn the handful of commands you know into endless combinations, which is exactly why the command line beats clicking for data work, and why it's the native tool of log analysis and investigation. You build a pipeline left to right, adding one tool at a time, watching the output narrow toward the answer.

**Time:** about 0:50

### 1.5 — Recap

**Show:** slide 1.5

**Say:** So: three streams, stdin, stdout, and stderr. Single greater-than overwrites, double appends, and you redirect to save evidence and output. And the pipe chains small tools, one command's output into the next, which is the heart of the command line. Next, the single most useful text tool, grep, and a real pipeline that finds an attacker in a log.

**Time:** about 0:25

---

## Video 2 — grep, Counting, and a Real Log Analysis

### 2.1 — Title

**Show:** slide 2.1

**Say:** Now we do real security work. In this video: grep, for searching text; the small tools that count and group; and a pipeline that, from an SSH log, finds who's trying to break in.

**Time:** about 0:20

### 2.2 — grep: the workhorse

**Show:** slide 2.2

**Do:** Run `grep "Failed password" auth.log`.

**Say:** The single most useful text tool is grep: it searches text and prints only the lines that match a pattern. The basic form is grep, the pattern in quotes, then the file. A few flags make it far more powerful. Dash-i ignores case. Dash-r searches recursively through a directory. Dash-v inverts, showing lines that don't match, to filter out noise. Dash-c counts matching lines instead of printing them. And dash-o-E prints only the matching part, using a fuller pattern called a regular expression, which the Python course teaches. grep is the workhorse of finding things in text. In security you grep constantly: through logs for a suspicious IP or username, through source code for a hardcoded password, through captured data for a keyword. "Grep the logs" is a basic reflex of every SOC analyst.

**Time:** about 0:55

### 2.3 — Counting: cut, sort, uniq, wc

**Show:** slide 2.3

**Do:** Run `grep -c "Failed password" auth.log`.

**Say:** A few more small tools turn matched lines into answers. cut extracts columns from each line. sort orders lines, alphabetically, or dash-n numerically, dash-r reversed. uniq dash-c collapses repeated adjacent lines and counts them, but the input must be sorted first, so sort piped into uniq dash-c is a classic pair. And wc counts: wc dash-l counts lines, answering "how many?". Each is trivial alone, but together they summarize data. Want the total failed login attempts? grep dash-c counts them, here four. These counting and grouping tools are how you turn a raw log into a summary: not "here are ten thousand lines", but "here are the three IP addresses responsible, and how many times each tried."

**Time:** about 0:50

### 2.4 — A real log analysis

**Show:** slide 2.4

**Do:** Build the pipeline one stage at a time, then run the full line.

**Say:** Now put it together to find who's attacking an SSH server and how hard. We want, from the auth log, the attacking IP addresses ranked by how many times each failed to log in, a classic sign of a brute-force attack. Build the pipeline one tool at a time. First, grep "Failed password" keeps only the failed-login lines. Second, grep dash-o-E 'from' and an IP pattern extracts just the from-IP part. Third, sort groups identical IPs together. Fourth, uniq dash-c collapses and counts each. And fifth, sort dash-r-n sorts by that count, highest first. The answer is immediate: 185-dot-22-dot-1-dot-9 failed three times, against root and admin, that's someone trying to break in, while another IP tried once. In a real log of millions of lines, this exact pipeline surfaces the attackers in seconds. You've just done real SOC work, and you did it by combining five tiny commands.

**Time:** about 1:05

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: grep finds matching lines, so learn its flags, dash-i, dash-v, dash-c, dash-r, dash-o-E. sort piped into uniq dash-c piped into sort dash-r-n groups, counts, and ranks, turning a raw log into a clear answer. And that pipeline, grep, sort, uniq-c, sort-rn, surfaces attackers in seconds. This is the foundation of log analysis, detection, and investigation, and you'll use this exact style throughout the defensive courses. Next lesson, we take the command line to the network: the networking commands.

**Time:** about 0:30
