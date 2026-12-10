# Web Application Security — Lesson Plan

How the 22 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 22 chapters with 111 topics, merged into 6 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished OSINT (10) and built the course 08 lab. The learner leaves able to proxy and map a web app; recognise the main web flaw classes from the OWASP Top 10 and API Top 10 in lab apps; explain their impact; fix each in code and confirm the fix; check headers and CORS; and write a report developers can act on.

**Decisions (2026-12-10):**

- **Lab targets only:** OWASP Juice Shop, DVWA, WebGoat, crAPI, and a GraphQL practice app in Docker (`cs-web-*` on 59110–59116), reachable only on the lab network.
- **Each flaw in three parts:** how to recognise it, a short lab demonstration of its impact, and the fix in code with a check that the fix holds. The book stays at the level of understanding and defence, not a recipe.
- **Tools:** Burp Suite Community (ZAP as the free alternative), the browser's developer tools, curl, and the lab apps' own hints; PortSwigger Web Security Academy named for more practice.
- **Frames:** OWASP Top 10 2025, OWASP API Security Top 10 2023, ASVS 5, and CVSS 4.0 for reports.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                        | Taught in full in                     |
| ---------------------------- | ------------------------------------- |
| HTTP and TLS                 | Networking for Security (04)          |
| Mobile back ends             | Mobile App Penetration Testing (12)   |
| Network testing              | Network Penetration Testing (13)      |
| Secure coding, SAST and DAST | Secure Development and DevSecOps (33) |
| Bug bounty work              | Bug Bounty Hunting (34)               |

## Lessons

| #   | Lesson                                       | Outline chapters   | Topics |
| --- | -------------------------------------------- | ------------------ | ------ |
| 1   | Web Apps, Proxies, and the Top 10            | 1, 2, 3, 4         | 20     |
| 2   | Authentication, Sessions, and Access Control | 5, 6, 7            | 16     |
| 3   | Injection and Browser-Side Flaws             | 8, 9, 10           | 17     |
| 4   | Server-Side Flaws                            | 11, 12, 13, 14, 15 | 22     |
| 5   | APIs, GraphQL, and Tokens                    | 16, 17, 18         | 17     |
| 6   | Logic, Headers, Reporting, and a Project     | 19, 20, 21, 22     | 19     |

### Lesson 1 — Web Apps, Proxies, and the Top 10 (chapters 1, 2, 3, 4)

Book sections: 1 Browsers, servers, and HTTP; 2 Front ends, back ends, and APIs; 3 Cookies and state; 4 The same-origin policy; 5 Where web flaws come from; 6 What an intercepting proxy does; 7 Setting up Burp with a browser; 8 Proxy, Repeater, and Comparer; 9 Scope and the site map; 10 OWASP ZAP as a free alternative; 11 What the Top 10 is; 12 The 2025 list in short; 13 ASVS; 14 The Web Security Testing Guide; 15 Using the list without being limited by it; 16 Mapping an application; 17 Forgotten files and paths; 18 Endpoints in JavaScript; 19 Fingerprinting technology; 20 robots.txt, sitemaps, and source maps.

Steps (Kali VM with a browser through Burp; targets in Docker): an HTTP request read by hand; cookies; the same-origin policy; Burp's proxy, Repeater, scope, and site map; ZAP compared; the Top 10, ASVS, and WSTG in a table; Juice Shop mapped; forgotten paths, JavaScript endpoints, and technology fingerprints.

### Lesson 2 — Authentication, Sessions, and Access Control (chapters 5, 6, 7)

Book sections: 1 Weak login and registration; 2 Username enumeration; 3 Rate limits and lockouts; 4 Password reset flaws; 5 Remember-me tokens; 6 Multi-factor authentication done well; 7 Cookies and session IDs; 8 Cookie flags: Secure, HttpOnly, SameSite; 9 Session fixation; 10 Logout and timeouts; 11 Defending sessions; 12 Horizontal and vertical access; 13 Insecure direct object references; 14 Missing function-level checks; 15 Testing access with two accounts; 16 Central authorisation checks.

Steps: authentication weaknesses recognised in the lab apps and fixed (rate limits, lockouts, reset tokens, MFA); cookie flags, session fixation, logout, and timeouts; access control checked with two accounts and fixed with a central check.

### Lesson 3 — Injection and Browser-Side Flaws (chapters 8, 9, 10)

Book sections: 1 How queries are built from input; 2 Recognising injection; 3 Why it is serious; 4 Parameterised queries; 5 ORMs and their raw-query traps; 6 Detecting attempts in logs; 7 Reflected XSS; 8 Stored XSS; 9 DOM XSS; 10 Contexts and output encoding; 11 Why XSS is serious; 12 Content Security Policy; 13 Framework protections; 14 How CSRF works; 15 SameSite cookies; 16 Anti-CSRF tokens; 17 Testing that defences hold.

Steps: each flaw shown as vulnerable code, its effect in a lab app, the fixed code, and the log entries that reveal attempts; parameterised queries and ORM traps; output encoding, CSP, and framework protections; SameSite and tokens.

### Lesson 4 — Server-Side Flaws (chapters 11, 12, 13, 14, 15)

Book sections: 1 How SSRF works; 2 Why internal services are at risk; 3 Cloud metadata endpoints and IMDSv2; 4 Allow lists; 5 Network-level defences; 6 Command injection explained; 7 Path traversal explained; 8 Safe APIs instead of shells; 9 Canonical paths and validation; 10 Least privilege for the app; 11 Why uploads are risky; 12 Type checks that fail; 13 Storing uploads outside the web root; 14 Scanning and serving files safely; 15 XML external entities; 16 Deserialization risks; 17 Recognising them in code reviews; 18 Safe parsers and data formats; 19 Templates and how they render; 20 Recognising SSTI; 21 Why it can be critical; 22 Safe templating.

Steps: SSRF, command injection, path traversal, uploads, XXE, deserialization, and SSTI each shown as vulnerable and fixed code; IMDSv2, allow lists, safe APIs, canonical paths, safe parsers, and safe templating as the defences.

### Lesson 5 — APIs, GraphQL, and Tokens (chapters 16, 17, 18)

Book sections: 1 The OWASP API Security Top 10; 2 Object-level authorisation; 3 Property-level authorisation and mass assignment; 4 Rate limits and resource use; 5 Excessive data exposure; 6 API inventories; 7 How GraphQL works; 8 Introspection in production; 9 Query depth and cost limits; 10 Batching; 11 Authorisation in resolvers; 12 JWT structure; 13 JWT validation mistakes; 14 Key handling for JWTs; 15 OAuth and OpenID Connect flows; 16 Redirect URI and state checks; 17 PKCE.

Steps: crAPI used for object-level and property-level authorisation checks; rate limits; an API inventory; GraphQL introspection, depth limits, and resolver checks; JWT validation done correctly with a library; OAuth redirect, state, and PKCE checks.

### Lesson 6 — Logic, Headers, Reporting, and a Project (chapters 19, 20, 21, 22)

Book sections: 1 What logic flaws are; 2 Price and quantity checks; 3 Workflow and step skipping; 4 Race conditions; 5 Designing against them; 6 The security headers that matter; 7 CSP in depth; 8 CORS and its misconfigurations; 9 Clickjacking and frame protection; 10 HSTS; 11 Report structure; 12 Rating severity with CVSS 4.0; 13 Evidence; 14 Findings developers can fix; 15 Retesting; 16 Scope and plan; 17 Testing; 18 Findings and fixes; 19 The report.

Steps: a logic flaw and a race condition in a lab shop and their fixes; headers, CSP, CORS, frame protection, and HSTS reviewed; a report with CVSS 4.0 and evidence; the project: a scoped test of Juice Shop with findings, fixes, and a report.

## Promises Between Lessons

| Made in | Promise             | Kept in                                                |
| ------- | ------------------- | ------------------------------------------------------ |
| 04      | HTTP and TLS        | 1                                                      |
| 4       | Secure coding fixes | Secure Development and DevSecOps (33)                  |
| 6       | Reports             | Security Careers and Certifications (43), bug bounties |
