# Python for Security — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 14 chapters with 80 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Scripting With Bash and PowerShell (06). The learner leaves able to write and package Python programs; parse files, CSV, JSON, and logs with regular expressions; build command-line tools that run commands without shell injection; write TCP and UDP clients and servers; call HTTP APIs safely; hash and encode data; and build a port scanner, a log analyzer, and a small tested toolkit for use in their own lab.

**Decisions (2026-12-10):**

- **Python 3.14 managed by uv** on the Mac, with `ruff` and `pytest`; the same scripts run in the Kali VM. Programs are checked by running them, like courses 02's C examples.
- **Lab targets only:** the scanner and banner grabber run against a small set of lab services in Docker (`cs-py-*` on 59070–59079) and the course 04 VMs; the book states the scope rule in every network topic.
- **Libraries:** the standard library first, then `requests` (or `httpx`) and `rich`; VirusTotal's public API with the reader's own free key, read from the environment (output anonymised).
- **Safe parsing:** regular-expression backtracking, shell injection with `subprocess`, and untrusted pickle and YAML are each shown failing, then fixed.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                            | Taught in full in                       |
| -------------------------------- | --------------------------------------- |
| Bash and PowerShell              | Scripting With Bash and PowerShell (06) |
| Network scanning in depth (Nmap) | Network Penetration Testing (13)        |
| Cryptography beyond hashes       | Applied Cryptography (09)               |
| Exploit writing with pwntools    | Binary Exploitation (18)                |
| Log analysis at scale            | Security Operations (25)                |
| Secure coding                    | Secure Development and DevSecOps (32)   |

## Lessons

| #   | Lesson                                | Outline chapters | Topics |
| --- | ------------------------------------- | ---------------- | ------ |
| 1   | Python Basics for Security Work       | 1, 2, 3          | 19     |
| 2   | Files and Regular Expressions         | 4, 5             | 12     |
| 3   | Command-Line Tools, Sockets, and HTTP | 6, 7, 8          | 17     |
| 4   | Logs, Hashes, and APIs                | 9, 10, 11        | 16     |
| 5   | A Scanner, an Analyzer, and a Toolkit | 12, 13, 14       | 16     |

### Lesson 1 — Python Basics for Security Work (chapters 1, 2, 3)

Book sections: 1 Installing Python with uv; 2 The REPL and running scripts; 3 Projects, pyproject.toml, and virtual environments; 4 Editors and ruff; 5 Reading other people's Python safely; 6 Numbers and arithmetic; 7 Strings and f-strings; 8 Bytes and encodings; 9 Lists and tuples; 10 Dictionaries and sets; 11 if, for, and while; 12 Comprehensions; 13 Exceptions; 14 Functions and parameters; 15 Return values and type hints; 16 Modules and packages; 17 The standard library tour; 18 Installing packages with uv; 19 Supply-chain risk: typosquatting and lock files.

Steps (Mac terminal in `~/lab/pytools`): `uv` installs Python 3.14 and creates the project; the REPL; ruff; a suspicious script read line by line; numbers, strings, f-strings, and bytes with a packet header; lists, dictionaries, and sets of IP addresses; loops, comprehensions, and exceptions; functions with type hints; a module `ioc.py`; the standard library tour; `uv add`, the lock file, and a typosquatted package explained.

### Lesson 2 — Files and Regular Expressions (chapters 4, 5)

Book sections: 1 Reading and writing files; 2 Paths with pathlib; 3 CSV; 4 JSON; 5 Large files line by line; 6 Compressed files; 7 Patterns, classes, and quantifiers; 8 Groups and named groups; 9 Matching IP addresses, emails, and URLs; 10 findall, finditer, and sub; 11 Verbose patterns; 12 Catastrophic backtracking.

Steps: files and `pathlib`; CSV and JSON of alerts; a 2 GB log read line by line; gzip logs; regular expressions for IPs, emails, and URLs; named groups; `finditer` and `sub`; a verbose pattern; a pattern that hangs on crafted input, then fixed.

### Lesson 3 — Command-Line Tools, Sockets, and HTTP (chapters 6, 7, 8)

Book sections: 1 argparse: arguments, options, subcommands; 2 Running commands with subprocess; 3 Avoiding shell injection; 4 Logging; 5 Exit codes; 6 TCP clients; 7 TCP servers; 8 UDP; 9 Timeouts and errors; 10 Banner grabbing in the lab; 11 TLS sockets; 12 GET and POST; 13 Headers, cookies, and sessions; 14 JSON responses; 15 TLS verification and verify=False; 16 Timeouts, retries, and rate limits; 17 Proxies for testing.

Steps: `argparse` with subcommands for `hashcheck`; `subprocess.run` with a list and the injection it prevents; logging and exit codes; TCP client and server, UDP, timeouts; a banner grabber against `cs-py-*`; a TLS socket; `requests` sessions, cookies, JSON, TLS verification, retries, and a proxy.

### Lesson 4 — Logs, Hashes, and APIs (chapters 9, 10, 11)

Book sections: 1 Log formats; 2 Parsing web server logs; 3 Parsing auth logs; 4 Timestamps and time zones; 5 Counting with Counter; 6 Finding patterns over time; 7 hashlib; 8 Hashing files in chunks; 9 Base64, hex, and URL encoding; 10 HMAC; 11 Secure random values with secrets; 12 REST APIs and JSON; 13 API keys from the environment; 14 Checking hashes with VirusTotal; 15 Pagination; 16 Retries and backoff.

Steps: an nginx log and `auth.log` parsed; time zones; `Counter`; failed logins per hour; `hashlib` on files in chunks; Base64 and hex; HMAC for a webhook; `secrets`; a REST client; the VirusTotal API with `VT_API_KEY` checking the EICAR hash; pagination and backoff.

### Lesson 5 — A Scanner, an Analyzer, and a Toolkit (chapters 12, 13, 14)

Book sections: 1 How a connect scan works; 2 A simple scanner; 3 Threads; 4 asyncio; 5 Output formats; 6 Scope and speed rules; 7 Requirements; 8 Parsing and normalising; 9 Counting and thresholds; 10 Alerts; 11 Tests with pytest; 12 Planning the toolkit; 13 Packaging with subcommands; 14 Tests and linting; 15 Documentation; 16 A tagged release.

Steps: a connect scanner against `cs-py-*`, then with threads and `asyncio`, timed; JSON and CSV output; scope rules; a log analyzer with requirements, thresholds, alerts, and pytest; the toolkit packaged as `secutils` with subcommands, ruff and pytest passing, a README, and a tagged release.

## Promises Between Lessons

| Made in | Promise           | Kept in                               |
| ------- | ----------------- | ------------------------------------- |
| 06      | Scripts in shells | 1–5                                   |
| 5       | A connect scanner | Network Penetration Testing (13)      |
| 4       | Hashes and HMAC   | Applied Cryptography (09)             |
| 5       | pytest            | Secure Development and DevSecOps (32) |
