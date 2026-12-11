---
name: networking-lesson
description: Build or fix a Networking for Security (course 04) lesson from REAL output captured in the Docker lab, instead of hand-typing console blocks. Use whenever writing, fixing, or rebuilding a lesson in 04-networking/ that shows command output, or when a book's console block disagrees with the lab. It runs session scripts in a fresh lab, captures the output to JSON, fills the book's @@out markers from that JSON, and checks the book against it. Book only — no slides, scripts, or Khmer.
---

# Networking Lesson Pipeline (course 04)

Every console block in a Networking for Security lesson is **captured from a real run**, never typed by hand. A lesson is `04-networking/sections/NN-title/` with `examples/*.session` (and any helper files the sessions copy in) and `en/book.md`. Read `CLAUDE.md` and the course `README.md` first if they are not in context. The repo's general lesson rules live in the `write-course-lesson` skill; this skill is only the capture pipeline.

## The lab

`04-networking/lab/compose.yaml` is a Docker Compose project `cs-net` on two networks — `cs-net-lan` (10.66.0.0/24) and `cs-net-dmz` (10.66.1.0/24):

- `cs-net-1` (net-1, 10.66.0.21) and `cs-net-kali` (kali, 10.66.0.10) on the LAN
- `cs-net-2` (net-2, 10.66.1.22) in the DMZ
- `cs-net-gw` (net-gw) the gateway — **eth0 = DMZ, eth1 = LAN** (reversed from intuition; prefer matching rules by subnet, not interface name), `ip_forward=1`
- `cs-net-dns` (CoreDNS, 10.66.0.53, authoritative for `acme.example`), `cs-net-mail` (Mailpit, 10.66.0.25, SMTP :1025, web :8025)

No internet (the default route is removed at start). The user `dara` has passwordless sudo. Start Docker Desktop before capturing.

## Session syntax (`examples/NN-name.session`)

One command per line. Lines run in order, each in a **fresh lab** per session file.

- `net-1$ CMD` — run on that machine, shown as `dara@net-1:~$ CMD` with its output. Machines: `net-1`, `net-2`, `net-gw`, `kali`, `mac`.
- `mac$ CMD` — run on the Mac, shown as `$ CMD`.
- `@machine CMD` — run **hidden** (setup); the capture aborts if it exits non-zero, so end optional cleanup with `|| true`.
- `&machine CMD` — start **detached and hidden** (a server, a background `tcpdump`).
- `copy MACHINE REL` — copy `examples/REL` into that container's `/home/dara`.
- `# comment` — a heading line, shown above the block.

Gotchas learned the hard way: multi-line commands must be **one line**; `nft`/`dnsmasq`/`tcpdump` need `sudo` (sessions run as `dara`); `pkill -f PATTERN` matches its own command line — use the bracket trick (`pkill -f '[h]ttp.server'`); privileged setup that must pipe between containers goes in a hidden `@mac docker exec ...` step.

## Writing the book

Put a marker where output belongs and let the filler insert it (never paste output yourself):

- `@@out SESSION KEY A-B@@` — lines A–B of a session's captured output as a ```console block (omit `A-B` for all).
- `@@file LANG REL@@` / `@@lines LANG REL A-B@@` — a helper file (e.g. a config) as a ```LANG block.

Never name `examples/` or a file in the prose. Volatile fields (times, random ports, seq/ack, keys) are masked by `lab.py`'s STEADY rules; add a rule there if a new volatile field appears.

## Run it

```bash
TMP=/private/tmp/.../net                 # a scratchpad dir
# 1. capture live (fresh lab per session) → JSON
python3 .claude/skills/networking-lesson/scripts/capture.py \
    04-networking/sections/NN-title/examples  $TMP/NN-title-out.json  [one.session ...]
# 2+3+4. fill @@ markers from the JSON, prettier, check book==capture, build the PDF
zsh .claude/skills/networking-lesson/scripts/finish.sh  NN-title  $TMP
```

`finish.sh` writes `en/book.md`, checks every console block is a contiguous subsequence of a captured session (reporting `N sessions, 0 error(s)` when clean), and builds `output/04-networking/NN-title/book-en.pdf`. **The capture is the proof; the check verifies the book matches it** — so re-running the lab is not needed to verify, and timing-sensitive captures (SLAAC, DNS, handshakes) stay stable. After all lessons: `python3 tools/build_lessons.py networking --book`.

## Rules

- All output is real; if a block can't be captured cleanly, change the demo, don't fake it.
- Each attack lesson states the ethics rule near the top; every key/password/address is made up or lab-only.
- Stop background processes you start (`tcpdump`, `arpspoof`, detached `ssh`); `fresh_lab()` tears the lab down per session, but a crashed debugging run can leave strays that exhaust the shell — if Bash starts failing, `docker compose -p cs-net down` and restart Docker Desktop.
