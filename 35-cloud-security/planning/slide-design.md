# Cloud Security — Book Design

Book only: the theme in `tools/course_themes.py` (`cloud-security`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a temple on a hill above the clouds, so a sky blue with a sandstone.

| Element     | Specification                                                                                                                                                                                                         |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Deep sky `#16222E`, sky blue `#2F7FB8` for headings, sandstone `#C7A27A`, pale `#EEF3F7`, orange `#E68A2E` for small accents                                                                                          |
| Headings    | Sky blue `#2F7FB8` on light pages                                                                                                                                                                                     |
| Code panels | Deep sky `#121C26` with orange keywords, sand strings, light blue types                                                                                                                                               |
| Wire output | `console` blocks with an orange left edge                                                                                                                                                                             |
| Fonts       | **Golos Text** (text) and **Oxygen Mono** (code), both SIL Open Font License, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | Phnom Banan, Battambang (copy `phnom-banan` from the web-development repo with its credit)                                                                                                                            |

## Diagrams

- Shared responsibility (lesson 1).
- IAM policy evaluation (lesson 1).
- A secure VPC (lesson 1).
- Breach path with detections (lesson 2).
- IaC scanning pipeline (lesson 3).

## Logo Rules

- The AWS logo only within AWS trademark guidelines; otherwise a Material Symbols mark (`cloud_lock`).
- Square corners.
