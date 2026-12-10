# Web Application Security — Book Design

Book only: the theme in `tools/course_themes.py` (`web-application-security`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a city gate where every visitor is checked, so a gate stone grey with a guard red.

| Element     | Specification                                                                                                                                                                                                     |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Stone `#26231F`, guard red `#B23A3A` for headings, moss `#6B7F4E`, pale stone `#F0EDE8`                                                                                                                           |
| Headings    | Guard red `#B23A3A` on light pages, with stone text                                                                                                                                                               |
| Code panels | Stone `#1F1C19` with red-orange keywords, pale green strings, and light blue types                                                                                                                                |
| Wire output | `console` blocks with a red left edge                                                                                                                                                                             |
| Fonts       | **Figtree** (text) and **Geist Mono** (code), both SIL Open Font License, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | Angkor Thom South Gate (copy `angkor-thom-south-gate` from the web-development repo with its credit)                                                                                                              |

## Diagrams

- A request through a proxy (lesson 1).
- Input reaching an interpreter (lesson 2).
- Where each defence sits (lesson 2).
- OAuth flow with its checks (lesson 3).
- A race condition timeline (lesson 4).

## Logo Rules

- The OWASP logo only if the OWASP brand guidelines allow it; otherwise a Material Symbols mark (`web`).
- Square corners.
