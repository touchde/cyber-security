# PYTHON FOR SECURITY — TABLE OF CONTENTS

Python as a security tool: the language from first programs to modules, then parsing text and logs with regular expressions, command-line tools, sockets, HTTP and APIs, hashing and encoding, and writing small scanners and analyzers for your own lab.

**Before this course:** Scripting With Bash and PowerShell.

## Chapter 1: Python Setup and First Programs

1. Installing Python with uv
2. Running scripts and the REPL
3. Projects and virtual environments
4. Reading other people's Python safely

## Chapter 2: Data Types and Control Flow

1. Numbers, strings, and bytes
2. Lists, dictionaries, and sets
3. Conditions and loops
4. Comprehensions

## Chapter 3: Functions and Modules

1. Functions and parameters
2. Modules and packages
3. The standard library
4. Installing packages and supply-chain risk

## Chapter 4: Files and Text Parsing

1. Reading and writing files
2. Paths with pathlib
3. CSV and JSON
4. Large files without running out of memory

## Chapter 5: Regular Expressions

1. Patterns and groups
2. Matching IP addresses and emails
3. Named groups and verbose patterns
4. Catastrophic backtracking

## Chapter 6: Command-Line Tools With argparse and subprocess

1. argparse
2. Running commands with subprocess
3. Avoiding shell injection
4. Exit codes and logging

## Chapter 7: Sockets and Network Programming

1. TCP clients and servers
2. UDP
3. Timeouts and errors
4. Banner grabbing in the lab

## Chapter 8: HTTP With requests

1. GET and POST
2. Headers, cookies, and sessions
3. TLS verification
4. Rate limits and polite clients

## Chapter 9: Parsing Logs

1. Log formats
2. Parsing web server logs
3. Parsing auth logs
4. Finding patterns over time

## Chapter 10: Hashing and Encoding

1. hashlib
2. Base64, hex, and URL encoding
3. HMAC
4. Hashing files for integrity

## Chapter 11: Automating Tasks With APIs

1. REST APIs and JSON
2. API keys from the environment
3. Checking hashes against VirusTotal
4. Pagination and retries

## Chapter 12: Writing a Port Scanner

1. How a connect scan works
2. A simple scanner
3. Concurrency with threads and asyncio
4. Being careful: scope and speed

## Chapter 13: Writing a Log Analyzer

1. Requirements
2. Parsing and counting
3. Alerting on thresholds
4. Tests with pytest

## Chapter 14: Practical Project: A Small Security Toolkit

1. Planning the toolkit
2. Packaging commands
3. Tests and linting
4. Documentation and a release
