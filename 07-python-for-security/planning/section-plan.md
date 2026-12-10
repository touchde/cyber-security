# Python for Security — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 14 lessons became 14 chapters with 56 topics, merged into 3 lessons.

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

| #   | Lesson                                      | Outline chapters | Topics |
| --- | ------------------------------------------- | ---------------- | ------ |
| 1   | Python Basics for Security Work             | 1, 2, 3, 4, 5    | 20     |
| 2   | Tools, Networks, HTTP, Logs, and Hashes     | 6, 7, 8, 9, 10   | 20     |
| 3   | APIs, a Scanner, an Analyzer, and a Toolkit | 11, 12, 13, 14   | 16     |

### Lesson 1 — Python Basics for Security Work (chapters 1, 2, 3, 4, 5)

Book sections: 1 Installing Python with uv; 2 Running scripts and the REPL; 3 Projects and virtual environments; 4 Reading other people's Python safely; 5 Numbers, strings, and bytes; 6 Lists, dictionaries, and sets; 7 Conditions and loops; 8 Comprehensions; 9 Functions and parameters; 10 Modules and packages; 11 The standard library; 12 Installing packages and supply-chain risk; 13 Reading and writing files; 14 Paths with pathlib; 15 CSV and JSON; 16 Large files without running out of memory; 17 Patterns and groups; 18 Matching IP addresses and emails; 19 Named groups and verbose patterns; 20 Catastrophic backtracking.

Steps (Mac terminal in `~/lab/pytools`): `uv` installs Python 3.14 and creates the project; the REPL and a first script; a suspicious script read line by line; strings against bytes with a packet header; lists, dictionaries, and sets of IP addresses; loops and comprehensions filtering events; functions and a module `ioc.py`; the standard library tour; `uv add`, the lock file, and a typosquatted package explained; files, `pathlib`, CSV and JSON of alerts; a 2 GB log read line by line; regular expressions for IPs and emails, named groups, and a pattern that hangs on crafted input, then fixed.

### Lesson 2 — Tools, Networks, HTTP, Logs, and Hashes (chapters 6, 7, 8, 9, 10)

Book sections: 1 argparse; 2 Running commands with subprocess; 3 Avoiding shell injection; 4 Exit codes and logging; 5 TCP clients and servers; 6 UDP; 7 Timeouts and errors; 8 Banner grabbing in the lab; 9 GET and POST; 10 Headers, cookies, and sessions; 11 TLS verification; 12 Rate limits and polite clients; 13 Log formats; 14 Parsing web server logs; 15 Parsing auth logs; 16 Finding patterns over time; 17 hashlib; 18 Base64, hex, and URL encoding; 19 HMAC; 20 Hashing files for integrity.

Steps: `argparse` for `hashcheck`; `subprocess.run` with a list, not a shell string, and the injection it prevents; logging and exit codes; a TCP echo server and client, a UDP client, timeouts; a banner grabber against the lab services; `requests` with sessions, cookies, and TLS verification (and the danger of `verify=False`); a polite client with rate limits; parsing an nginx access log and `auth.log`; failed logins per hour; `hashlib` for SHA-256 of files, Base64 and hex, HMAC for a webhook signature.

### Lesson 3 — APIs, a Scanner, an Analyzer, and a Toolkit (chapters 11, 12, 13, 14)

Book sections: 1 REST APIs and JSON; 2 API keys from the environment; 3 Checking hashes against VirusTotal; 4 Pagination and retries; 5 How a connect scan works; 6 A simple scanner; 7 Concurrency with threads and asyncio; 8 Being careful: scope and speed; 9 Requirements; 10 Parsing and counting; 11 Alerting on thresholds; 12 Tests with pytest; 13 Planning the toolkit; 14 Packaging commands; 15 Tests and linting; 16 Documentation and a release.

Steps: a REST client for a lab API; the VirusTotal API with the reader's key from `VT_API_KEY`, checking a hash of the EICAR test file; pagination and retries with backoff; a connect scanner built step by step against `cs-py-*`, then concurrent with threads and `asyncio`, with timing; scope and speed rules; a log analyzer with requirements, counting, thresholds, and pytest tests; the toolkit packaged with `uv` as `secutils` with subcommands, ruff and pytest passing, a README, and a tagged release.

## Promises Between Lessons

| Made in | Promise           | Kept in                                |
| ------- | ----------------- | -------------------------------------- |
| 06      | Scripts in shells | 1–3                                    |
| 3       | A connect scanner | Network Penetration Testing (13), Nmap |
| 2       | Hashes and HMAC   | Applied Cryptography (09)              |
| 3       | pytest            | Secure Development and DevSecOps (32)  |
