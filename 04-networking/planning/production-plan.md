# Networking for Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Linux for Security (03). **Prerequisites:** Docker Desktop (the whole lab is one Docker Compose project — the plan's original Multipass/UTM VMs were replaced by containers), Wireshark on the Mac, about 4 GB of free memory.

## Teaching Style

- **See every layer.** Each idea is shown in a real capture.
- **Attack, then defend.** Each layer's attack is shown in the lab and paired with its defence.
- **Where it runs.** Every command shows the prompt of its machine.
- **Short topics.** Many small topics, each with one picture or capture.

## What Is Different in This Course

| Topic                  | What it means for the lessons                                 |
| ---------------------- | ------------------------------------------------------------- |
| **Checker language**   | added when lesson 1 starts: shell scripts and config files    |
| **Captures**           | Saved `.pcapng` files and Wireshark screenshots               |
| **Lab attacks**        | ARP spoofing, pivoting, and plaintext capture only between lab containers |
| **Lab containers** | Docker Compose `cs-net`: `cs-net-1`, `cs-net-2`, `cs-net-gw`, `cs-net-kali`, `cs-net-dns`, `cs-net-mail` on `cs-net-lan` + `cs-net-dmz` |

## Milestones

| Milestone | Lessons | Notes                                                                                                               |
| --------- | ------- | ------------------------------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 04 (shell scripts and config files) |
| 1         | 1–5     | **English book, all lessons**, each checked (0 errors) and overlap-checked                                          |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                                         |
| 3         | —       | The author's review                                                                                                 |

## Decisions

| Decision | Answer                                                                                                              |
| -------- | ------------------------------------------------------------------------------------------------------------------- |
| Outline  | The draft's 0 lessons became 15 chapters with 97 topics (2026-12-10, for the author's review)                       |
| Lessons  | 5 lessons (18, 19, 16, 21, 23 topics); book only                                                                    |
| Lab      | One Docker Compose project: net-1/net-2/net-gw, Kali, CoreDNS, Mailpit; WireGuard keys (no TUN in containers) |
| Look     | New: theme `networking`, IBM Plex Sans and Mono, the Wireshark logo, a Mekong at Kratie cover (see the book design) |

## Risks

| Risk                                         | What we do                                       |
| -------------------------------------------- | ------------------------------------------------ |
| Overlap with Linux for Security (03)         | Point back for `ip`, `ss`, `ufw`                 |
| Lab resource exhaustion from stray background captures | `fresh_lab()` tears down per session; kill `tcpdump`/`ssh` strays; restart Docker Desktop if the shell fails |
| ARP spoofing could leave the lab             | Host-only network only, and the book says so     |
