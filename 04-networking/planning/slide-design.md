# Networking for Security — Book Design

Book only: the theme in `tools/course_themes.py` (`networking`, registered when lesson 1 starts) styles the book; its slide colours are kept for completeness but not used.

Follows the shared [style guide](../../STYLE-GUIDE.md). The look: a wide river with many channels carrying boats, so a river blue with a packet cyan on sand.

| Element     | Specification                                                                                                                                                                                                              |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palette     | Deep river `#13283A`, river blue `#1F5F8B` for headings, packet cyan `#27B6C9` for small accents, sand `#EFE8DA`                                                                                                           |
| Headings    | River blue `#1F5F8B` on light pages, with deep river text                                                                                                                                                                  |
| Code panels | Deep river `#112333` with cyan keywords, sand strings, and pale green types                                                                                                                                                |
| Wire output | `console` blocks with a cyan left edge; prompts show the machine                                                                                                                                                           |
| Fonts       | **IBM Plex Sans** (text) and **IBM Plex Mono** (code), both SIL Open Font License, in `assets/fonts/`; the pair is used by no other course in this repository; check that 87-character code lines fit when lesson 1 starts |
| Book cover  | The Mekong at Kratie (`assets/photos/mekong-kratie-commons.jpg`; check its credit in `assets/photos/README.md`)                                                                                                            |

## Diagrams

- A packet's journey across the internet (lesson 1).
- Layers and encapsulation, with an attack per layer (lesson 1).
- ARP spoofing: the attacker in the middle (lesson 1).
- Subnetting `10.66.0.0/24` (lesson 1).
- The TCP handshake and a SYN scan (lesson 2).
- DNS resolution and where it can be attacked (lesson 2).
- NAT and port forwarding (lesson 2).
- Firewall zones (lesson 3).
- An SSH tunnel used for pivoting (lesson 3).

## Logo Rules

- Use the Wireshark logo (GPLv2 artwork, under the Wireshark Foundation's trademark policy) in `assets/logos/wireshark/`; write the credit line here and in the theme.
- Square corners.
