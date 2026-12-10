# Scripting With Bash and PowerShell — Book Design

Book only: the theme in `tools/course_themes.py` (`scripting-bash-powershell`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a market of many stalls, each with its job, so a warm yellow with a PowerShell blue and a terminal green.

| Element     | Specification                                                                                                                                                                                                                           |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Charcoal `#1D1E20`, PowerShell blue `#2671BE` for headings, market yellow `#E3B341` for small accents, terminal green `#3F9142`                                                                                                         |
| Headings    | PowerShell blue `#2671BE` on light pages, with charcoal text                                                                                                                                                                            |
| Code panels | Charcoal `#18191B` with yellow keywords, pale green strings, and light blue types                                                                                                                                                       |
| Wire output | `console` blocks with a yellow left edge                                                                                                                                                                                                |
| Fonts       | **Rubik** (text) and **Ubuntu Mono** (code), SIL Open Font License and the Ubuntu Font Licence, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | Central Market (Phsar Thmei), Phnom Penh (`assets/photos/central-market-commons.jpg`; check its credit in `assets/photos/README.md`)                                                                                                    |

## Diagrams

- A script's shape: input, work, output, exit code (lesson 1).
- A text pipeline from log to answer (lesson 1).
- Bash text against PowerShell objects (lesson 2).
- Remoting with JEA (lesson 2).
- Execution policy, signing, AMSI, and logging (lesson 2).

## Logo Rules

- Use the GNU Bash logo (Free Art License) and the PowerShell logo (MIT, from the PowerShell repository) in `assets/logos/`; write the credit lines here and in the theme.
- Square corners.
