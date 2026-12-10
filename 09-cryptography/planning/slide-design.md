# Applied Cryptography — Book Design

Book only: the theme in `tools/course_themes.py` (`cryptography`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a treasury floored with silver tiles, so silver and deep purple with a gold accent.

| Element     | Specification                                                                                                                                                                                                     |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Deep purple `#231A33`, royal purple `#5B3B8C` for headings, silver `#B8BCC4`, gold `#D1A23B` for small accents, pale `#F1F0F4`                                                                                    |
| Headings    | Royal purple `#5B3B8C` on light pages, with deep purple text                                                                                                                                                      |
| Code panels | Deep purple `#1D162B` with gold keywords, pale green strings, and silver types                                                                                                                                    |
| Wire output | `text` and `console` blocks with a gold left edge                                                                                                                                                                 |
| Fonts       | **Lexend** (text) and **Commit Mono** (code), both SIL Open Font License, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | The Silver Pagoda, Phnom Penh (`assets/photos/silver-pagoda-commons.jpg`; check its credit in `assets/photos/README.md`)                                                                                          |

## Diagrams

- Confidentiality, integrity, authenticity (lesson 1).
- Salted password hashing (lesson 1).
- Block cipher modes side by side (lesson 2).
- Hybrid encryption (lesson 2).
- Diffie-Hellman with paint colours (lesson 2).
- A certificate chain (lesson 3).
- The TLS 1.3 handshake (lesson 3).
- A padding oracle (lesson 3).

## Logo Rules

- A Material Symbols mark (`key`) on a tile from `assets/build_course_icons.py`; concept course.
- Square corners.
