# Capstone and CTF Practice — Lesson Plan

How the 10 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 10 lessons became 10 chapters with 40 topics, merged into 2 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished at least one full path. The learner leaves able to take part in CTFs fairly; approach each challenge category with a method; write clear write-ups; plan and run a scoped purple-team exercise in their own lab with defenders; and investigate a lab incident and report it.

**Decisions (2026-12-10):**

- **Legal practice only:** picoCTF, OverTheWire, CTFtime-listed events, PortSwigger labs, and course-made challenges in `cs-ctf-*` (59430–59439); never live systems.
- **The chapters are methods and pointers:** each category points back to the course that teaches it; the book does not publish solutions to live events.
- **Capstones in the reader's own lab:** the purple-team exercise follows a written scope and a public ATT&CK profile, with the blue team watching in the course 25 SOC; the blue-team capstone uses a prepared evidence set.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic            | Taught in full in                                      |
| ---------------- | ------------------------------------------------------ |
| Each category    | courses 09, 10, 11, 17, 18, 28                         |
| Red teaming      | Red Teaming and Adversary Emulation (21)               |
| SOC and response | Security Operations (SOC) (25), Incident Response (27) |
| Careers          | Security Careers and Certifications (42)               |

## Lessons

| #   | Lesson                          | Outline chapters    | Topics |
| --- | ------------------------------- | ------------------- | ------ |
| 1   | CTFs and Challenge Categories   | 1, 2, 3, 4, 5, 6, 7 | 28     |
| 2   | Write-Ups and the Two Capstones | 8, 9, 10            | 12     |

### Lesson 1 — CTFs and Challenge Categories (chapters 1, 2, 3, 4, 5, 6, 7)

Book sections: 1 Jeopardy and attack-defence formats; 2 Platforms and events; 3 Teams and roles; 4 Rules and fair play; 5 What web challenges test; 6 A method for web challenges; 7 Practice platforms; 8 Linking back to Web Application Security; 9 What crypto challenges test; 10 A method for crypto challenges; 11 Practice platforms; 12 Linking back to Applied Cryptography; 13 What forensics challenges test; 14 A method for forensics challenges; 15 Practice platforms; 16 Linking back to Digital Forensics; 17 What reversing challenges test; 18 A method for reversing challenges; 19 Practice platforms; 20 Linking back to Reverse Engineering; 21 What pwn challenges test; 22 A method for pwn challenges; 23 Practice platforms; 24 Linking back to Binary Exploitation; 25 OSINT challenges and their ethics; 26 Steganography and puzzles; 27 Programming challenges; 28 Practice platforms.

Steps: CTF formats and rules; for each category, what it tests, a solving method, a course-made warm-up challenge, practice platforms, and the course to revisit.

### Lesson 2 — Write-Ups and the Two Capstones (chapters 8, 9, 10)

Book sections: 1 Structure of a write-up; 2 Showing reasoning, not only answers; 3 When write-ups may be published; 4 Building a write-up collection; 5 Scope, rules, and a written plan for the lab; 6 Emulating a public threat profile with the defenders; 7 Purple-team reporting; 8 Fixes and retests; 9 The scenario and evidence; 10 Detection and triage; 11 Investigation and response; 12 The final report.

Steps: a write-up template and publishing rules; the purple-team capstone planned with a scope document, run with defenders in the lab SOC, and reported with fixes; the blue-team capstone investigated from a prepared evidence set to a final report.

## Promises Between Lessons

| Made in | Promise                  | Kept in                                  |
| ------- | ------------------------ | ---------------------------------------- |
| 01–42   | Every course             | 1–2                                      |
| 2       | Write-ups for portfolios | Security Careers and Certifications (42) |
