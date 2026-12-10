# PYTHON FOR SECURITY — TABLE OF CONTENTS

Python as a security tool: the language from first programs to modules, then parsing text and logs with regular expressions, command-line tools, sockets, HTTP and APIs, hashing and encoding, and writing small scanners and analyzers for your own lab.

**Before this course:** Scripting With Bash and PowerShell.

## Chapter 1: Python Setup and First Programs

1. Installing Python with uv
2. The REPL and running scripts
3. Projects, pyproject.toml, and virtual environments
4. Editors and ruff
5. Reading other people's Python safely

## Chapter 2: Data Types and Control Flow

1. Numbers and arithmetic
2. Strings and f-strings
3. Bytes and encodings
4. Lists and tuples
5. Dictionaries and sets
6. if, for, and while
7. Comprehensions
8. Exceptions

## Chapter 3: Functions and Modules

1. Functions and parameters
2. Return values and type hints
3. Modules and packages
4. The standard library tour
5. Installing packages with uv
6. Supply-chain risk: typosquatting and lock files

## Chapter 4: Files and Text Parsing

1. Reading and writing files
2. Paths with pathlib
3. CSV
4. JSON
5. Large files line by line
6. Compressed files

## Chapter 5: Regular Expressions

1. Patterns, classes, and quantifiers
2. Groups and named groups
3. Matching IP addresses, emails, and URLs
4. findall, finditer, and sub
5. Verbose patterns
6. Catastrophic backtracking

## Chapter 6: Command-Line Tools With argparse and subprocess

1. argparse: arguments, options, subcommands
2. Running commands with subprocess
3. Avoiding shell injection
4. Logging
5. Exit codes

## Chapter 7: Sockets and Network Programming

1. TCP clients
2. TCP servers
3. UDP
4. Timeouts and errors
5. Banner grabbing in the lab
6. TLS sockets

## Chapter 8: HTTP With requests

1. GET and POST
2. Headers, cookies, and sessions
3. JSON responses
4. TLS verification and verify=False
5. Timeouts, retries, and rate limits
6. Proxies for testing

## Chapter 9: Parsing Logs

1. Log formats
2. Parsing web server logs
3. Parsing auth logs
4. Timestamps and time zones
5. Counting with Counter
6. Finding patterns over time

## Chapter 10: Hashing and Encoding

1. hashlib
2. Hashing files in chunks
3. Base64, hex, and URL encoding
4. HMAC
5. Secure random values with secrets

## Chapter 11: Automating Tasks With APIs

1. REST APIs and JSON
2. API keys from the environment
3. Checking hashes with VirusTotal
4. Pagination
5. Retries and backoff

## Chapter 12: Writing a Port Scanner

1. How a connect scan works
2. A simple scanner
3. Threads
4. asyncio
5. Output formats
6. Scope and speed rules

## Chapter 13: Writing a Log Analyzer

1. Requirements
2. Parsing and normalising
3. Counting and thresholds
4. Alerts
5. Tests with pytest

## Chapter 14: Practical Project: A Small Security Toolkit

1. Planning the toolkit
2. Packaging with subcommands
3. Tests and linting
4. Documentation
5. A tagged release
