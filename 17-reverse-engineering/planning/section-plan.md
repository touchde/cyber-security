# Reverse Engineering — Lesson Plan

The 14 outline chapters contain 74 distinct topics, grouped into 4 book lessons. Planned on 2026-12-10 for author review.

**Book only:** English `en/book.md` and course lab materials. No slides, scripts, or Khmer at this stage.

**Scope:** Every hands-on exercise is limited to the isolated course lab, synthetic data, and authorized systems. Each lesson pairs observations with detection, mitigation, cleanup, and reporting.

## Lessons

| # | Lesson | Outline chapters | Topics |
|---:|---|---|---:|
| 1 | Binaries, Formats, and Assembly | 1–3 | 15 |
| 2 | Static Analysis and Debugging | 4–6 | 17 |
| 3 | Triage, Managed Code, and Anti-Analysis | 7–10 | 20 |
| 4 | Evidence-Based Reverse-Engineering Project | 11–14 | 22 |

### Lesson 1 — Binaries, Formats, and Assembly

This lesson covers:
- **Chapter 1: Purpose, Scope, and Safe Analysis** (4 topics): authorized analysis questions, static and dynamic methods, provenance and hashes — isolated workspace, legal and license boundaries — reproducibility.
- **Chapter 2: From Source Code to a Binary** (5 topics): preprocessing and compilation, object files and linking, symbols and debug data, optimization effects, architecture and ABI — reproducible builds.
- **Chapter 3: Executable Formats: ELF and PE** (6 topics): headers and sections, segments and mappings, imports and exports, relocations, permissions and entry point, metadata and signatures.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 2 — Static Analysis and Debugging

This lesson covers:
- **Chapter 4: Reading x86-64 Instructions** (6 topics): register classes, moves and arithmetic, branches and comparisons, stack operations, instruction encoding, disassembly limits.
- **Chapter 5: Stacks, Registers, and Calling Conventions** (6 topics): arguments and return values, stack frames, callee/caller-saved registers, System V and Windows ABI differences, unwind data, debugger inspection.
- **Chapter 6: ARM Assembly Basics** (5 topics): AArch64 registers — load/store model, branches and condition flags, calling convention, ARM64 disassembly, compare compiler output.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 3 — Triage, Managed Code, and Anti-Analysis

This lesson covers:
- **Chapter 7: Static Analysis in Ghidra** (6 topics): project and language setup, auto-analysis, functions and cross-references, data types and structures, decompiler confidence, annotations and exports.
- **Chapter 8: Debugging With GDB and x64dbg** (5 topics): breakpoints and watchpoints, registers and memory views, stepping and call stacks, symbols and source mapping, reproducible snapshots — safe target selection.
- **Chapter 9: Recognizing C Code in Assembly** (5 topics): loops and control flow, switch tables — arrays and pointers, structures and fields, library calls, compiler optimization patterns.
- **Chapter 10: Quick Triage: Strings and Imports** (4 topics): file identification — hashes and metadata, strings and encodings, imports and API clusters, section anomalies — triage confidence.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 4 — Evidence-Based Reverse-Engineering Project

This lesson covers:
- **Chapter 11: Solving Purpose-Built Training Crackmes** (6 topics): program behavior and input validation, compare and branch tracing, static versus dynamic evidence, synthetic key checks, document solution logic, patch as a defensive demonstration.
- **Chapter 12: Reversing .NET and Java** (5 topics): metadata and intermediate language, Java bytecode — decompiler output, reflection and obfuscation, signed artifacts, managed runtime debugging.
- **Chapter 13: Anti-Reversing Tricks** (5 topics): packing and obfuscation concepts, debugger detection signals — integrity checks, analyst environment effects, legitimate software protection trade-offs, defensive detection.
- **Chapter 14: Practical Project: Analyze a Synthetic License Check** (6 topics): scope and hash the sample, map input flow, test synthetic cases, cite static and runtime evidence, explain limitations, produce analysis report.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

## Cross-Course Boundaries

| Topic | Full treatment |
|---|---|
| Foundational networking, operating systems, and scripting | Courses 02–07 |
| Detection, incident response, and remediation operations | Courses 22–30 |
| Course-specific deeper material | See the course README prerequisites and related courses |
