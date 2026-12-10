# Web Application Security — Lesson Plan

How the 22 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 22 lessons became 22 chapters with 88 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished OSINT (10) and built the course 08 lab. The learner leaves able to proxy and map a web app; recognise the main web flaw classes from the OWASP Top 10 and API Top 10 in lab apps; explain their impact; fix each in code and confirm the fix; check headers and CORS; and write a report developers can act on.

**Decisions (2026-12-10):**

- **Lab targets only:** OWASP Juice Shop, DVWA, WebGoat, crAPI, and a GraphQL practice app in Docker (`cs-web-*` on 59110–59116), reachable only on the lab network.
- **Each flaw in three parts:** how to recognise it, a short lab demonstration of its impact, and the fix in code with a check that the fix holds. The book stays at the level of understanding and defence, not a recipe.
- **Tools:** Burp Suite Community (ZAP as the free alternative), the browser's developer tools, curl, and the lab apps' own hints; PortSwigger Web Security Academy named for more practice.
- **Frames:** OWASP Top 10 2025, OWASP API Security Top 10 2023, ASVS 5, and CVSS 4.0 for reports.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                        | Taught in full in                                      |
| ---------------------------- | ------------------------------------------------------ |
| HTTP and TLS                 | Networking for Security (04)                           |
| Mobile back ends             | Mobile App Penetration Testing (12)                    |
| Network testing              | Network Penetration Testing (13)                       |
| Secure coding, SAST and DAST | Secure Development and DevSecOps (32)                  |
| Bug bounty work              | Security Careers and Certifications (42), bug bounties |

## Lessons

| #   | Lesson                                           | Outline chapters       | Topics |
| --- | ------------------------------------------------ | ---------------------- | ------ |
| 1   | Web Apps, Proxies, Discovery, and Authentication | 1, 2, 3, 4, 5, 6       | 24     |
| 2   | Access Control and Injection Flaws               | 7, 8, 9, 10, 11, 12    | 24     |
| 3   | Uploads, Parsers, Templates, APIs, and Tokens    | 13, 14, 15, 16, 17, 18 | 24     |
| 4   | Logic, Headers, Reporting, and a Project         | 19, 20, 21, 22         | 16     |

### Lesson 1 — Web Apps, Proxies, Discovery, and Authentication (chapters 1, 2, 3, 4, 5, 6)

Book sections: 1 Browsers, servers, and HTTP; 2 Front ends, back ends, and APIs; 3 The same-origin policy; 4 Where web flaws come from; 5 What an intercepting proxy does; 6 Burp Suite Community basics; 7 Scope and the site map; 8 OWASP ZAP as a free alternative; 9 What the Top 10 is; 10 The 2025 list in short; 11 ASVS and the Web Security Testing Guide; 12 Using the list without being limited by it; 13 Mapping an application; 14 Finding forgotten files and paths; 15 Endpoints in JavaScript; 16 Fingerprinting technology; 17 Weak login and registration; 18 Rate limits and lockouts; 19 Password reset flaws; 20 Multi-factor authentication done well; 21 Cookies and session IDs; 22 Cookie flags; 23 Session fixation and logout; 24 Defending sessions.

Steps (Kali VM with a browser through Burp; targets in Docker): an HTTP request read by hand; the same-origin policy; Burp's proxy, scope, and site map; ZAP compared; the Top 10 in a table; Juice Shop mapped; authentication and session weaknesses recognised in the lab apps and their fixes (rate limits, cookie flags, session rotation, MFA).

### Lesson 2 — Access Control and Injection Flaws (chapters 7, 8, 9, 10, 11, 12)

Book sections: 1 Horizontal and vertical access; 2 Insecure direct object references; 3 Missing function-level checks; 4 Testing access with two accounts; 5 How queries are built from input; 6 Recognising injection; 7 Parameterised queries and ORMs; 8 Detecting injection attempts in logs; 9 Reflected, stored, and DOM XSS; 10 Contexts and output encoding; 11 Why XSS is serious; 12 Content Security Policy; 13 How CSRF works; 14 SameSite cookies; 15 Anti-CSRF tokens; 16 Testing that defences hold; 17 How SSRF works; 18 Why internal services and cloud metadata are at risk; 19 Allow lists; 20 Network-level defences; 21 Command injection explained; 22 Path traversal explained; 23 Safe APIs instead of shells; 24 Validation and canonical paths.

Steps: access control checked with two accounts; each injection class introduced with the vulnerable code, its effect shown in a lab app, the fixed code, and the log entries that reveal attempts; CSP, SameSite, allow lists, and safe APIs as the defences.

### Lesson 3 — Uploads, Parsers, Templates, APIs, and Tokens (chapters 13, 14, 15, 16, 17, 18)

Book sections: 1 Why uploads are risky; 2 Type checks that fail; 3 Storing uploads safely; 4 Scanning and serving files; 5 XML external entities; 6 Deserialization risks; 7 Recognising them in code reviews; 8 Safe parsers and data formats; 9 Templates and how they render; 10 Recognising SSTI; 11 Why it can be critical; 12 Safe templating; 13 The OWASP API Security Top 10; 14 Object-level authorisation; 15 Mass assignment; 16 Rate limits and data exposure; 17 How GraphQL works; 18 Introspection in production; 19 Query depth and cost limits; 20 Authorisation in resolvers; 21 JWT structure; 22 JWT validation mistakes; 23 OAuth and OpenID Connect flows; 24 Redirect URI and state checks.

Steps: upload, parser, and template flaws each shown as vulnerable code and fixed code; crAPI used for API authorisation and mass-assignment checks; GraphQL limits configured; JWT validation done correctly with a library; OAuth redirect and state checks.

### Lesson 4 — Logic, Headers, Reporting, and a Project (chapters 19, 20, 21, 22)

Book sections: 1 What logic flaws are; 2 Price and quantity checks; 3 Race conditions; 4 Designing against them; 5 The security headers that matter; 6 CSP in depth; 7 CORS and its misconfigurations; 8 Clickjacking and frame protection; 9 Report structure; 10 Rating severity with CVSS 4.0; 11 Findings developers can fix; 12 Retesting; 13 Scope and plan; 14 Testing; 15 Findings and fixes; 16 The report.

Steps: a logic flaw and a race condition in a lab shop and their fixes; headers and CORS reviewed with a checklist; a report written with CVSS 4.0; the project: a scoped test of Juice Shop with findings, fixes, and a report.

## Promises Between Lessons

| Made in | Promise             | Kept in                                                |
| ------- | ------------------- | ------------------------------------------------------ |
| 04      | HTTP and TLS        | 1                                                      |
| 2       | Secure coding fixes | Secure Development and DevSecOps (32)                  |
| 4       | Reports             | Security Careers and Certifications (42), bug bounties |
