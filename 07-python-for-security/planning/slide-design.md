# Python for Security — Book Design

Book only: the theme in `tools/course_themes.py` (`python-for-security`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a waterfall that never stops working, so Python blue and yellow on a forest green.

| Element     | Specification                                                                                                                                                                                                                                                        |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Forest `#16241C`, Python blue `#3776AB` for headings, Python yellow `#FFD43B` for small accents, mist `#EEF1EC`                                                                                                                                                      |
| Headings    | Python blue `#3776AB` on light pages, with forest text                                                                                                                                                                                                               |
| Code panels | Forest `#13201A` with yellow keywords, pale green strings, and light blue types                                                                                                                                                                                      |
| Wire output | `console` and `text` blocks with a yellow left edge                                                                                                                                                                                                                  |
| Fonts       | **Source Sans 3** (text) and **Source Code Pro** (code), both SIL Open Font License; Source Sans 3 needs a larger body size, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | Phnom Kulen waterfall (`assets/photos/kulen-commons.jpg`; check its credit in `assets/photos/README.md`)                                                                                                                                                             |

## Diagrams

- Bytes, strings, and encodings (lesson 1).
- A regular expression that backtracks (lesson 1).
- subprocess with a list against a shell string (lesson 2).
- A TCP client and server (lesson 2).
- A concurrent connect scanner (lesson 3).

## Logo Rules

- Use the Python logo (Python Software Foundation trademark, under its usage policy) in `assets/logos/python/`; write the credit line here and in the theme.
- Square corners.
