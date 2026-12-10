# Capstone and CTF Practice — Lesson Plan

How the 10 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 10 chapters with 47 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished at least one full path. The learner leaves able to take part in CTFs fairly; approach each challenge category with a method; write clear write-ups; plan and run a scoped purple-team exercise in their own lab with defenders; and investigate a lab incident and report it.

**Decisions (2026-12-10):**

- **Legal practice only:** picoCTF, OverTheWire, CTFtime-listed events, PortSwigger labs, and course-made challenges in `cs-ctf-*` (59440–59449); never live systems.
- **The chapters are methods and pointers:** each category points back to the course that teaches it; the book does not publish solutions to live events.
- **Capstones in the reader's own lab:** the purple-team exercise follows a written scope and a public ATT&CK profile, with the blue team watching in the course 26 SOC; the blue-team capstone uses a prepared evidence set.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic            | Taught in full in                                      |
| ---------------- | ------------------------------------------------------ |
| Each category    | courses 09, 10, 11, 17, 18, 28                         |
| Red teaming      | Red Teaming and Adversary Emulation (22)               |
| SOC and response | Security Operations (SOC) (26), Incident Response (28) |
| Careers          | Security Careers and Certifications (43)               |

## Lessons

| #   | Lesson                                          | Outline chapters | Topics |
| --- | ----------------------------------------------- | ---------------- | ------ |
| 1   | CTFs, Web, and Cryptography Challenges          | 1, 2, 3          | 15     |
| 2   | Forensics, Reversing, Pwn, and OSINT Challenges | 4, 5, 6, 7       | 17     |
| 3   | Write-Ups and the Two Capstones                 | 8, 9, 10         | 15     |

### Lesson 1 — CTFs, Web, and Cryptography Challenges (chapters 1, 2, 3)

Book sections: 1 Jeopardy format; 2 Attack-defence format; 3 Platforms and events; 4 Teams and roles; 5 Rules and fair play; 6 Tools and note-taking; 7 What web challenges test; 8 A method for web challenges; 9 Practice platforms; 10 Linking back to Web Application Security; 11 What crypto challenges test; 12 A method for crypto challenges; 13 CyberChef and Python helpers; 14 Practice platforms; 15 Linking back to Applied Cryptography.

Steps: CTF formats, platforms, teams, rules, tools, and notes; for web and crypto challenges: what each tests, a solving method, a course-made warm-up challenge, CyberChef and Python helpers, practice platforms, and the course to revisit.

### Lesson 2 — Forensics, Reversing, Pwn, and OSINT Challenges (chapters 4, 5, 6, 7)

Book sections: 1 What forensics challenges test; 2 A method for forensics challenges; 3 File, memory, and capture puzzles; 4 Practice platforms; 5 Linking back to Digital Forensics; 6 What reversing challenges test; 7 A method for reversing challenges; 8 Practice platforms; 9 Linking back to Reverse Engineering; 10 What pwn challenges test; 11 A method for pwn challenges; 12 Practice platforms; 13 Linking back to Binary Exploitation; 14 OSINT challenges and their ethics; 15 Steganography; 16 Programming and puzzle challenges; 17 Practice platforms.

Steps: the same for forensics, reversing, pwn, and OSINT and miscellaneous challenges, each with a course-made warm-up, practice platforms, and the course to revisit; OSINT ethics restated.

### Lesson 3 — Write-Ups and the Two Capstones (chapters 8, 9, 10)

Book sections: 1 Structure of a write-up; 2 Showing reasoning, not only answers; 3 Screenshots and code; 4 When write-ups may be published; 5 Building a write-up collection; 6 Scope, rules, and a written plan for the lab; 7 Choosing a public ATT&CK profile; 8 Running the exercise with the defenders watching; 9 Purple-team reporting; 10 Fixes and retests; 11 The scenario and evidence; 12 Detection and triage; 13 Investigation; 14 Response and recovery; 15 The final report.

Steps: a write-up template, screenshots and code, and publishing rules; the purple-team capstone planned with a scope document and a public ATT&CK profile, run with defenders watching in the lab SOC, and reported with fixes and retests; the blue-team capstone investigated from a prepared evidence set to a final report.

## Promises Between Lessons

| Made in | Promise                  | Kept in                                  |
| ------- | ------------------------ | ---------------------------------------- |
| 01–42   | Every course             | 1–2                                      |
| 2       | Write-ups for portfolios | Security Careers and Certifications (43) |
