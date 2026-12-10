# Reverse Engineering — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 14 chapters with 97 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Python for Security (07) and How Computers Work (02). The learner leaves able to explain how a binary is built; read ELF and PE files; read x86-64 and AArch64 assembly and calling conventions; analyse a program in Ghidra and step through it in a debugger; recognise C constructs in assembly; triage an unknown file; solve training crackmes; decompile .NET and Java; and recognise packing and anti-debugging, writing up evidence-based findings.

**Decisions (2026-12-10):**

- **Course-made targets only:** small C, .NET, and Java programs written for the course and compiled on the Mac and in an Ubuntu VM, plus public training crackmes; never commercial software whose licence forbids reversing.
- **Tools:** Ghidra 12.2, radare2 6.2, GDB with pwndbg, LLDB on the Mac, x64dbg in a Windows VM, dnSpyEx and ILSpy, JADX and CFR, `readelf`, `objdump`, and `file`.
- **Two architectures:** x86-64 programs built in an Ubuntu VM (emulated on Apple Silicon) and AArch64 programs built natively on the Mac, so readers see both.
- **Legal frame:** a dated summary of when reversing is allowed (interoperability, security research, licence terms).
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                           | Taught in full in                   |
| ------------------------------- | ----------------------------------- |
| How CPUs and memory work        | How Computers Work (02)             |
| Exploiting what reversing finds | Binary Exploitation (19)            |
| Reversing malware               | Malware Analysis (30)               |
| Firmware                        | IoT and Hardware Hacking (21)       |
| Mobile apps                     | Mobile App Penetration Testing (12) |

## Lessons

| #   | Lesson                                       | Outline chapters | Topics |
| --- | -------------------------------------------- | ---------------- | ------ |
| 1   | Purpose, Compilation, and Executable Formats | 1, 2, 3          | 20     |
| 2   | x86-64, Calling Conventions, and ARM         | 4, 5, 6          | 19     |
| 3   | Ghidra and Debuggers                         | 7, 8             | 18     |
| 4   | C in Assembly, Triage, and Crackmes          | 9, 10, 11        | 19     |
| 5   | Managed Code, Anti-Reversing, and a Project  | 12, 13, 14       | 21     |

### Lesson 1 — Purpose, Compilation, and Executable Formats (chapters 1, 2, 3)

Book sections: 1 What reverse engineering is for: interoperability, security review, malware defence; 2 Legal and licence boundaries; 3 Authorised analysis questions; 4 Static and dynamic methods; 5 An isolated workspace, provenance, and hashes; 6 Reproducibility; 7 Preprocessing, compilation, and assembly; 8 Object files and linking; 9 Static and dynamic libraries; 10 Symbols and debug data; 11 Optimisation effects; 12 Architecture and ABI; 13 Reproducible builds; 14 ELF headers, sections, and segments; 15 PE headers and sections; 16 Imports and exports; 17 Relocations; 18 Permissions and the entry point; 19 Mach-O in short; 20 Metadata and signatures.

Steps (Mac terminal and an Ubuntu VM): uses of reversing and the legal frame; an isolated workspace with hashes; a C program compiled step by step with `clang -E`, `-S`, and `-c`, linked statically and dynamically; symbols stripped and kept; `-O0` against `-O2`; `readelf` and `objdump` on the ELF; a PE built with `x86_64-w64-mingw32-gcc` read with `objdump`; Mach-O with `otool`; imports, relocations, and signatures.

### Lesson 2 — x86-64, Calling Conventions, and ARM (chapters 4, 5, 6)

Book sections: 1 Registers and their sizes; 2 Moves and arithmetic; 3 Comparisons, flags, and branches; 4 Stack operations; 5 Addressing modes; 6 Instruction encoding; 7 Disassembly limits; 8 Stack frames; 9 Arguments and return values; 10 Caller- and callee-saved registers; 11 System V and Windows ABI differences; 12 Unwind data; 13 Inspecting frames in a debugger; 14 AArch64 registers; 15 The load/store model; 16 Branches and condition flags; 17 The AArch64 calling convention; 18 Comparing compiler output on the Mac; 19 ARM64 disassembly.

Steps: registers, moves, arithmetic, flags, branches, the stack, and addressing modes read in `objdump -d` output of course programs; encoding bytes; where linear disassembly fails; a function's frame and arguments traced under System V and Windows conventions; the same program built for AArch64 on the Mac and compared.

### Lesson 3 — Ghidra and Debuggers (chapters 7, 8)

Book sections: 1 Projects and language setup; 2 Auto-analysis; 3 Functions and cross-references; 4 Data types and structures; 5 The decompiler and its confidence; 6 Renaming, comments, and bookmarks; 7 Scripting Ghidra with Python; 8 radare2 and Binary Ninja compared; 9 Exporting annotations; 10 Breakpoints and watchpoints; 11 Registers and memory views; 12 Stepping and call stacks; 13 GDB with pwndbg or GEF; 14 LLDB on the Mac; 15 x64dbg on Windows; 16 Symbols and source mapping; 17 Reproducible snapshots; 18 Safe target selection.

Steps: a Ghidra project; auto-analysis; functions and cross-references; a structure defined; decompiler output checked against source; renames and comments; a Ghidra Python script; radare2 and Binary Ninja compared; GDB with pwndbg setting breakpoints and watchpoints and walking the call stack; LLDB on the Mac; x64dbg in a Windows VM.

### Lesson 4 — C in Assembly, Triage, and Crackmes (chapters 9, 10, 11)

Book sections: 1 Conditions and loops; 2 Switch tables; 3 Arrays and pointers; 4 Structures and fields; 5 Library calls; 6 Optimisation patterns; 7 File identification; 8 Hashes and metadata; 9 Strings and encodings; 10 Imports and API clusters; 11 Section anomalies and entropy; 12 Triage confidence; 13 How crackmes are built; 14 Tracing input validation; 15 Static against dynamic evidence; 16 Documenting the solution logic; 17 Patching as a defensive demonstration; 18 Compare and branch tracing; 19 Synthetic key checks.

Steps: loops, switch tables, arrays, structures, and library calls recognised in optimised builds; `file`, hashes, `strings`, imports, and entropy on unknown course files; a training crackme's validation traced statically and dynamically, the logic documented, and a patch shown as a defensive demonstration.

### Lesson 5 — Managed Code, Anti-Reversing, and a Project (chapters 12, 13, 14)

Book sections: 1 .NET metadata and IL; 2 dnSpyEx and ILSpy; 3 Java bytecode; 4 JADX and CFR; 5 Reflection and obfuscation; 6 Debugging managed code; 7 Decompiler output compared; 8 Signed artefacts; 9 Packing; 10 Obfuscation; 11 Debugger detection; 12 Integrity checks; 13 Legitimate software protection trade-offs; 14 Analyst environment effects; 15 Defensive detection; 16 Scope and hash the sample; 17 Map the input flow; 18 Test with synthetic cases; 19 Cite static and runtime evidence; 20 Write the analysis report; 21 Explaining limitations.

Steps: a .NET program in dnSpyEx and ILSpy; a Java program in JADX and CFR; reflection and obfuscation; managed debugging; a course program packed with UPX and an anti-debug check recognised; protection trade-offs; the project: a synthetic licence check analysed with evidence and a report.

## Promises Between Lessons

| Made in | Promise               | Kept in                  |
| ------- | --------------------- | ------------------------ |
| 02      | CPU and memory basics | 1–2                      |
| 3       | Ghidra                | Malware Analysis (30)    |
| 4       | Crackmes              | Binary Exploitation (19) |
