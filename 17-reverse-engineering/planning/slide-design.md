# Reverse Engineering — Book Design

Book only: the theme in `tools/course_themes.py` (`reverse-engineering`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a brick temple whose carvings are read from the inside, so a brick red with a circuit green.

| Element     | Specification                                                                                                                                                                                                     |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Dark `#1E1B1A`, brick `#A0462F` for headings, circuit green `#3E8E6A` for small accents, pale `#F2EEEB`                                                                                                           |
| Headings    | Brick `#A0462F` on light pages                                                                                                                                                                                    |
| Code panels | Dark `#191615` with green keywords, sand strings, light blue types                                                                                                                                                |
| Wire output | `console` blocks with a green left edge                                                                                                                                                                           |
| Fonts       | **Archivo** (text) and **Chivo Mono** (code), both SIL Open Font License, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | Prasat Kravan, Angkor (copy `prasat-kravan` from the web-development repo with its credit)                                                                                                                        |

## Diagrams

- Source to binary (lesson 1).
- ELF and PE layout (lesson 1).
- A stack frame (lesson 2).
- Ghidra's views (lesson 3).
- C constructs in assembly (lesson 4).

## Logo Rules

- The Ghidra logo if its licence allows; otherwise a Material Symbols mark (`memory`).
- Square corners.
