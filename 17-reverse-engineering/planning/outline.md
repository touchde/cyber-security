# REVERSE ENGINEERING — TABLE OF CONTENTS

Reading compiled programs: how source becomes a binary, ELF and PE formats, x86-64 and ARM assembly, calling conventions, static analysis in Ghidra, debugging, recognising C in assembly, triage, training crackmes, .NET and Java, and anti-reversing techniques, all on programs written for the course.

**Before this course:** Python for Security; How Computers Work.

## Chapter 1: Purpose, Scope, and Safe Analysis

1. What reverse engineering is for: interoperability, security review, malware defence
2. Legal and licence boundaries
3. Authorised analysis questions
4. Static and dynamic methods
5. An isolated workspace, provenance, and hashes
6. Reproducibility

## Chapter 2: From Source Code to a Binary

1. Preprocessing, compilation, and assembly
2. Object files and linking
3. Static and dynamic libraries
4. Symbols and debug data
5. Optimisation effects
6. Architecture and ABI
7. Reproducible builds

## Chapter 3: Executable Formats: ELF and PE

1. ELF headers, sections, and segments
2. PE headers and sections
3. Imports and exports
4. Relocations
5. Permissions and the entry point
6. Mach-O in short
7. Metadata and signatures

## Chapter 4: Reading x86-64 Instructions

1. Registers and their sizes
2. Moves and arithmetic
3. Comparisons, flags, and branches
4. Stack operations
5. Addressing modes
6. Instruction encoding
7. Disassembly limits

## Chapter 5: Stacks, Registers, and Calling Conventions

1. Stack frames
2. Arguments and return values
3. Caller- and callee-saved registers
4. System V and Windows ABI differences
5. Unwind data
6. Inspecting frames in a debugger

## Chapter 6: ARM Assembly Basics

1. AArch64 registers
2. The load/store model
3. Branches and condition flags
4. The AArch64 calling convention
5. Comparing compiler output on the Mac
6. ARM64 disassembly

## Chapter 7: Static Analysis in Ghidra

1. Projects and language setup
2. Auto-analysis
3. Functions and cross-references
4. Data types and structures
5. The decompiler and its confidence
6. Renaming, comments, and bookmarks
7. Scripting Ghidra with Python
8. radare2 and Binary Ninja compared
9. Exporting annotations

## Chapter 8: Debugging With GDB and x64dbg

1. Breakpoints and watchpoints
2. Registers and memory views
3. Stepping and call stacks
4. GDB with pwndbg or GEF
5. LLDB on the Mac
6. x64dbg on Windows
7. Symbols and source mapping
8. Reproducible snapshots
9. Safe target selection

## Chapter 9: Recognizing C Code in Assembly

1. Conditions and loops
2. Switch tables
3. Arrays and pointers
4. Structures and fields
5. Library calls
6. Optimisation patterns

## Chapter 10: Quick Triage: Strings and Imports

1. File identification
2. Hashes and metadata
3. Strings and encodings
4. Imports and API clusters
5. Section anomalies and entropy
6. Triage confidence

## Chapter 11: Solving Purpose-Built Training Crackmes

1. How crackmes are built
2. Tracing input validation
3. Static against dynamic evidence
4. Documenting the solution logic
5. Patching as a defensive demonstration
6. Compare and branch tracing
7. Synthetic key checks

## Chapter 12: Reversing .NET and Java

1. .NET metadata and IL
2. dnSpyEx and ILSpy
3. Java bytecode
4. JADX and CFR
5. Reflection and obfuscation
6. Debugging managed code
7. Decompiler output compared
8. Signed artefacts

## Chapter 13: Anti-Reversing Tricks

1. Packing
2. Obfuscation
3. Debugger detection
4. Integrity checks
5. Legitimate software protection trade-offs
6. Analyst environment effects
7. Defensive detection

## Chapter 14: Practical Project: Analyze a Synthetic License Check

1. Scope and hash the sample
2. Map the input flow
3. Test with synthetic cases
4. Cite static and runtime evidence
5. Write the analysis report
6. Explaining limitations
