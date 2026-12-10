# Secure Development and DevSecOps — Lesson Plan

How the 15 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 15 lessons became 15 chapters with 60 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished the Foundations courses and can program. The learner leaves able to threat model with STRIDE; apply secure design; validate input and encode output; design authentication, sessions, and authorisation; keep secrets out of code; manage dependencies with SCA, SBOMs, and signing; run SAST and DAST; build security into CI/CD; review code for security; secure databases; and run a secure development lifecycle.

**Decisions (2026-12-10):**

- **One small app:** a Python (FastAPI) and TypeScript notes app for Angkor Dental Clinic with planted weaknesses, fixed lesson by lesson (`cs-dev-*` on 59320–59323).
- **Tools:** Semgrep, CodeQL, gitleaks, Trivy, Syft, cosign, OWASP ZAP, OSV-Scanner, and GitHub Actions (or a local runner).
- **Frameworks:** OWASP ASVS 5, NIST SSDF, OWASP SAMM, SLSA 1.1.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                    | Taught in full in                      |
| ------------------------ | -------------------------------------- |
| Web flaws in depth       | Web Application Security (11)          |
| Cryptography             | Applied Cryptography (09)              |
| Containers               | Container and Kubernetes Security (35) |
| Identity                 | Identity and Access Management (36)    |
| Vulnerability management | Vulnerability Management (24)          |

## Lessons

| #   | Lesson                                              | Outline chapters | Topics |
| --- | --------------------------------------------------- | ---------------- | ------ |
| 1   | Ownership, Design, Threat Modelling, and Validation | 1, 2, 3, 4       | 16     |
| 2   | Authentication, Secrets, Dependencies, and SBOMs    | 5, 6, 7, 8       | 16     |
| 3   | SAST, DAST, CI/CD, and Code Review                  | 9, 10, 11, 12    | 16     |
| 4   | Databases, the Lifecycle, and a Project             | 13, 14, 15       | 12     |

### Lesson 1 — Ownership, Design, Threat Modelling, and Validation (chapters 1, 2, 3, 4)

Book sections: 1 Bugs that became breaches; 2 Shifting security left; 3 Security champions; 4 Secure by design; 5 Least privilege and defence in depth; 6 Fail safe and secure defaults; 7 Minimise attack surface; 8 Design patterns and anti-patterns; 9 Data flow diagrams; 10 STRIDE; 11 Rating and ranking threats; 12 Threat modelling in a sprint; 13 Validation strategies; 14 Encoding by context; 15 Parameterised queries; 16 Framework protections.

Steps: breaches caused by bugs; design principles applied to the notes app; a data flow diagram and STRIDE threats; validation and context encoding fixed in code.

### Lesson 2 — Authentication, Secrets, Dependencies, and SBOMs (chapters 5, 6, 7, 8)

Book sections: 1 Password storage; 2 Passkeys and MFA; 3 Session tokens and cookies; 4 Authorisation checks in code; 5 Secrets in code and history; 6 Secret scanning with gitleaks; 7 Vaults and cloud secret managers; 8 Rotation; 9 Dependency risk; 10 Software composition analysis; 11 Typosquatting and dependency confusion; 12 Pinning and updating; 13 SBOM formats: SPDX and CycloneDX; 14 Generating SBOMs with Syft; 15 Signing with Sigstore cosign; 16 SLSA levels.

Steps: Argon2id password storage and passkeys; sessions and authorisation checks; a secret found in Git history with gitleaks and moved to a vault; SCA with OSV-Scanner; an SBOM with Syft and an image signed with cosign.

### Lesson 3 — SAST, DAST, CI/CD, and Code Review (chapters 9, 10, 11, 12)

Book sections: 1 How SAST works; 2 Semgrep and CodeQL; 3 Writing a custom rule; 4 Triage of findings; 5 How DAST works; 6 ZAP in automation; 7 Authenticated scans; 8 DAST against SAST; 9 Pipeline threats; 10 Security gates; 11 Protecting runners and tokens; 12 Reporting results to developers; 13 What to look for; 14 Review checklists; 15 Reviewing pull requests; 16 Giving useful feedback.

Steps: Semgrep and CodeQL with a custom rule; ZAP automation with authentication; a pipeline with gates; runner and token protection; a code review checklist used on a pull request.

### Lesson 4 — Databases, the Lifecycle, and a Project (chapters 13, 14, 15)

Book sections: 1 Database accounts and least privilege; 2 NoSQL injection and its fix; 3 Encryption and backups; 4 ORM pitfalls; 5 SSDLC models; 6 NIST SSDF and OWASP SAMM; 7 Metrics; 8 Rolling it out; 9 Threat model; 10 Fixes; 11 Pipeline; 12 Report.

Steps: database least privilege and a NoSQL injection fixed; SSDF and SAMM; the project: the app threat modelled, fixed, and gated in CI with a report.

## Promises Between Lessons

| Made in | Promise          | Kept in                                |
| ------- | ---------------- | -------------------------------------- |
| 11      | Web flaws        | 1                                      |
| 2       | Container images | Container and Kubernetes Security (35) |
