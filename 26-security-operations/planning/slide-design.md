# Security Operations (SOC) — Book Design

Book only: the theme in `tools/course_themes.py` (`security-operations`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a hill temple watching over the city, so a night-watch navy with a screen green.

| Element     | Specification                                                                                                                                                                                                                      |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Night `#141B26`, watch navy `#24476B` for headings, screen green `#3FB37F` for small accents, pale `#EEF1F5`                                                                                                                       |
| Headings    | Watch navy `#24476B` on light pages                                                                                                                                                                                                |
| Code panels | Night `#111722` with green keywords, sand strings, light blue types                                                                                                                                                                |
| Wire output | `console` blocks with a green left edge                                                                                                                                                                                            |
| Fonts       | **Roboto** (text) and **Cousine** (code), both Apache License 2.0 / SIL Open Font License, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | Wat Phnom, Phnom Penh (`assets/photos/wat-phnom-commons.jpg`; check its credit)                                                                                                                                                    |

## Diagrams

- SOC tiers (lesson 1).
- Log pipeline to SIEM (lesson 1).
- Sensor placement (lesson 2).
- Triage flow (lesson 3).
- SOAR enrichment (lesson 3).

## Logo Rules

- The Wazuh logo if its brand rules allow; otherwise a Material Symbols mark (`monitoring`).
- Square corners.
