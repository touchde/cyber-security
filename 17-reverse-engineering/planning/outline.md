# REVERSE ENGINEERING — TABLE OF CONTENTS

A course outline for the author’s review. Practical work is bounded to owned or explicitly authorized training labs.

**Before this course:** See the course README and complete its prerequisites. Every lab uses synthetic data and records defensive observations.

## Chapter 1: Purpose, Scope, and Safe Analysis

1. authorized analysis questions
2. static and dynamic methods
3. provenance and hashes — isolated workspace
4. legal and license boundaries — reproducibility

## Chapter 2: From Source Code to a Binary

1. preprocessing and compilation
2. object files and linking
3. symbols and debug data
4. optimization effects
5. architecture and ABI — reproducible builds

## Chapter 3: Executable Formats: ELF and PE

1. headers and sections
2. segments and mappings
3. imports and exports
4. relocations
5. permissions and entry point
6. metadata and signatures

## Chapter 4: Reading x86-64 Instructions

1. register classes
2. moves and arithmetic
3. branches and comparisons
4. stack operations
5. instruction encoding
6. disassembly limits

## Chapter 5: Stacks, Registers, and Calling Conventions

1. arguments and return values
2. stack frames
3. callee/caller-saved registers
4. System V and Windows ABI differences
5. unwind data
6. debugger inspection

## Chapter 6: ARM Assembly Basics

1. AArch64 registers — load/store model
2. branches and condition flags
3. calling convention
4. ARM64 disassembly
5. compare compiler output

## Chapter 7: Static Analysis in Ghidra

1. project and language setup
2. auto-analysis
3. functions and cross-references
4. data types and structures
5. decompiler confidence
6. annotations and exports

## Chapter 8: Debugging With GDB and x64dbg

1. breakpoints and watchpoints
2. registers and memory views
3. stepping and call stacks
4. symbols and source mapping
5. reproducible snapshots — safe target selection

## Chapter 9: Recognizing C Code in Assembly

1. loops and control flow
2. switch tables — arrays and pointers
3. structures and fields
4. library calls
5. compiler optimization patterns

## Chapter 10: Quick Triage: Strings and Imports

1. file identification — hashes and metadata
2. strings and encodings
3. imports and API clusters
4. section anomalies — triage confidence

## Chapter 11: Solving Purpose-Built Training Crackmes

1. program behavior and input validation
2. compare and branch tracing
3. static versus dynamic evidence
4. synthetic key checks
5. document solution logic
6. patch as a defensive demonstration

## Chapter 12: Reversing .NET and Java

1. metadata and intermediate language
2. Java bytecode — decompiler output
3. reflection and obfuscation
4. signed artifacts
5. managed runtime debugging

## Chapter 13: Anti-Reversing Tricks

1. packing and obfuscation concepts
2. debugger detection signals — integrity checks
3. analyst environment effects
4. legitimate software protection trade-offs
5. defensive detection

## Chapter 14: Practical Project: Analyze a Synthetic License Check

1. scope and hash the sample
2. map input flow
3. test synthetic cases
4. cite static and runtime evidence
5. explain limitations
6. produce analysis report
