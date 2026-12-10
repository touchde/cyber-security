# Building a Home Lab — Book Design

Book only: the theme in `tools/course_themes.py` (`home-lab`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a quiet hill station above the clouds, away from everything, so a misty green with a Kali blue.

| Element     | Specification                                                                                                                                                                                                                                            |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Mountain `#1C2420`, Kali blue `#367BF0` for headings, moss `#5F8A5A`, mist `#EDF0EC` with a lamp yellow `#E2B33C` for small accents                                                                                                                      |
| Headings    | Kali blue `#367BF0` on light pages, with mountain text                                                                                                                                                                                                   |
| Code panels | Mountain `#181F1C` with yellow keywords, pale green strings, and light blue types                                                                                                                                                                        |
| Wire output | `console` blocks with a yellow left edge                                                                                                                                                                                                                 |
| Fonts       | **Nunito Sans** (text) and **Hack** (code), SIL Open Font License and the Hack licence (MIT and Bitstream Vera), in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | Bokor Mountain, Kampot (`assets/photos/bokor-commons.jpg`; check its credit in `assets/photos/README.md`)                                                                                                                                                |

## Diagrams

- The lab: Mac, hypervisors, VMs, containers, networks (lesson 1).
- Host-only, NAT, and bridged (lesson 1).
- Targets and where they run (lesson 2).
- Wazuh: agents, manager, dashboard (lesson 2).
- Snapshots and golden images (lesson 2).

## Logo Rules

- Use the Kali Linux dragon under OffSec's trademark policy in `assets/logos/kali/` if it allows teaching use; write the credit line here and in the theme.
- Otherwise a Material Symbols mark (`science`); square corners.
