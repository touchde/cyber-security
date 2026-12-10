# Social Engineering and Physical Security — Production Plan

An English, book-only course: one chapter per lesson and a full-book build after review. The author reviews the plans before lesson writing starts.

**Learner outcome:** The learner can identify manipulation patterns, design consent-based awareness exercises, and improve organizational controls without targeting real people.

## Teaching Style

- Begin each lesson with scope, assumptions, and the lab boundary.
- Explain the concept, demonstrate only against a controlled target, then interpret observable evidence.
- Pair every offensive finding with detection, mitigation, cleanup, and a clear report.
- Use synthetic names, accounts, keys, and data; no storyline or recurring characters.
- Every command identifies where it runs (Mac, Kali VM, target VM, or container).

## Lab and Tooling

- **Lab:** Email simulation in Mailpit/local-only mock environment; scenario tabletop only; no sending to real recipients or collecting real credentials.
- **Tools:** Mailpit, GoPhish only in a closed synthetic lab if approved at lesson time, SPF/DKIM/DMARC checkers, tabletop worksheets.
- **Ports and names:** 59160–59169; containers use `cs-<short>-*`. Never touch unrelated containers or VMs.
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
