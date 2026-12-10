# Red Teaming and Adversary Emulation — Production Plan

An English, book-only course: one chapter per lesson and a full-book build after review. The author reviews the plans before lesson writing starts.

**Learner outcome:** The learner can plan a threat-informed, authorized emulation, coordinate with defenders, measure detections, and report improvements.

## Teaching Style

- Begin each lesson with scope, assumptions, and the lab boundary.
- Explain the concept, demonstrate only against a controlled target, then interpret observable evidence.
- Pair every offensive finding with detection, mitigation, cleanup, and a clear report.
- Use synthetic names, accounts, keys, and data; no storyline or recurring characters.
- Every command identifies where it runs (Mac, Kali VM, target VM, or container).

## Lab and Tooling

- **Lab:** Closed lab emulation with benign simulators and Atomic Red Team tests; no public C2, real credentials, stealth/evasion, or persistence on non-lab systems.
- **Tools:** MITRE ATT&CK, Caldera in isolated lab if feasible, Atomic Red Team, Sysmon, Wazuh; tools reviewed for safe lab-only use.
- **Ports and names:** 59210–59219; containers use `cs-<short>-*`. Never touch unrelated containers or VMs.
- **Capacity and dependencies:** plan for the machine/hardware listed in `EXAMPLE-DATA.md`; document a no-hardware or theory fallback where possible.

## Scope Boundaries

Only course-owned or explicitly authorized targets. Use offline challenge programs or synthetic data when a real-world technique would create unnecessary risk. No stealth, evasion, persistence, credential theft, public scanning, or deployable payloads outside a clearly isolated teaching simulation. Stop if lab isolation cannot be established.

## Milestones

| Milestone | Work | Gate |
|---|---|---|
| 0 | Review outline, lesson grouping, sources, lab requirements, and safety boundaries | Author review before lessons |
| 1 | Write English lessons and lab materials | Lesson checker, overlap check, reproducible evidence |
| 2 | Build full book and front matter | Build succeeds and pages are readable |
| 3 | Author review | Resolve requested changes before translation |

## Decisions to Verify at Lesson Start

Tool versions, platform support, hardware availability, lab isolation, and source links are rechecked before hands-on writing. The book must remain independently followable; never assume output from a prior lesson.
