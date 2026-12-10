# Windows and Active Directory Fundamentals — Book Design

Book only: the theme in `tools/course_themes.py` (`windows-active-directory`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a palace with many halls under one rule, so a Windows blue with a royal gold on light stone.

| Element     | Specification                                                                                                                                                                                                          |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Night blue `#14213D`, Windows blue `#0067B8` for headings, royal gold `#D4A73A` for small accents, stone `#EFEDE7`                                                                                                     |
| Headings    | Windows blue `#0067B8` on light pages, with night blue text                                                                                                                                                            |
| Code panels | Night blue `#111C33` with gold keywords, pale green strings, and light blue types                                                                                                                                      |
| Wire output | `console` blocks with a gold left edge                                                                                                                                                                                 |
| Fonts       | **Open Sans** (text) and **Cascadia Code** (code), both SIL Open Font License, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | The Royal Palace, Phnom Penh (`assets/photos/royal-palace-commons.jpg`; check its credit in `assets/photos/README.md`)                                                                                                 |

## Diagrams

- A process, its token, and an ACL check (lesson 1).
- UAC: filtered and full tokens (lesson 1).
- Autorun locations (lesson 2).
- A domain: DC, OUs, users, computers, GPOs (lesson 2).
- NTLM and Kerberos side by side (lesson 3).
- Tiered administration (lesson 3).

## Logo Rules

- Use the Windows logo only if Microsoft's trademark guidelines allow it for teaching material, in `assets/logos/windows/`, with its credit line.
- Otherwise a Material Symbols mark (`domain`); square corners.
