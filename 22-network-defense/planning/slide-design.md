# Network Defense and Security Architecture — Book Design

Book only: the theme in `tools/course_themes.py` (`network-defense`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a long terrace wall guarding a royal square, so a wall sandstone with a defence green.

| Element     | Specification                                                                                                                                                                                                          |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Dark wall `#24221D`, defence green `#2F6B4F` for headings, sandstone `#C9A878`, pale `#F2EFE8`, alert amber `#D9952B` for small accents                                                                                |
| Headings    | Defence green `#2F6B4F` on light pages                                                                                                                                                                                 |
| Code panels | Dark wall `#1E1C18` with amber keywords, pale green strings, light blue types                                                                                                                                          |
| Wire output | `console` blocks with a green left edge                                                                                                                                                                                |
| Fonts       | **Noto Sans** (text) and **Noto Sans Mono** (code), both SIL Open Font License, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | Terrace of the Elephants, Angkor Thom (copy `terrace-of-the-elephants` from the web-development repo with its credit)                                                                                                  |

## Diagrams

- The lab zones and trust boundaries (lesson 1).
- IDS against IPS placement (lesson 1).
- Zero trust access path (lesson 2).
- 802.1X with RADIUS (lesson 2).
- Honeypots in the network (lesson 3).

## Logo Rules

- A Material Symbols mark (`security`) unless OPNsense or Suricata artwork is allowed; concept course.
- Square corners.
