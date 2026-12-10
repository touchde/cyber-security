# Secure Development and DevSecOps — Lesson Plan

How the 15 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 15 chapters with 76 topics, merged into 5 lessons.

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

| #   | Lesson                                  | Outline chapters | Topics |
| --- | --------------------------------------- | ---------------- | ------ |
| 1   | Ownership, Design, and Threat Modelling | 1, 2, 3          | 18     |
| 2   | Validation, Authentication, and Secrets | 4, 5, 6          | 16     |
| 3   | Dependencies, SBOMs, and SAST           | 7, 8, 9          | 15     |
| 4   | DAST, CI/CD, and Code Review            | 10, 11, 12       | 13     |
| 5   | Databases, the Lifecycle, and a Project | 13, 14, 15       | 14     |

### Lesson 1 — Ownership, Design, and Threat Modelling (chapters 1, 2, 3)

Book sections: 1 Bugs that became breaches; 2 Shifting security left; 3 Security champions; 4 Secure by design and by default; 5 Least privilege; 6 Defence in depth; 7 Fail safe and secure defaults; 8 Minimise attack surface; 9 Separation of duties; 10 Complete mediation; 11 Design patterns and anti-patterns; 12 Why threat model; 13 Data flow diagrams and trust boundaries; 14 STRIDE; 15 Attack trees; 16 Rating and ranking threats; 17 Threat modelling in a sprint; 18 Tools: OWASP Threat Dragon.

Steps: breaches caused by bugs; champions; secure by design; each design principle applied to the notes app; a data flow diagram with trust boundaries; STRIDE threats; an attack tree; ranking; Threat Dragon.

### Lesson 2 — Validation, Authentication, and Secrets (chapters 4, 5, 6)

Book sections: 1 Validation strategies: allow lists; 2 Validation at the boundary; 3 Encoding by context; 4 Parameterised queries; 5 Framework protections; 6 Password storage; 7 Passkeys and MFA; 8 Session tokens and cookies; 9 Authorisation checks in code; 10 Rate limiting; 11 Secrets in code and Git history; 12 Secret scanning with gitleaks; 13 Pre-commit hooks; 14 Vaults and cloud secret managers; 15 Rotation; 16 Secrets in CI.

Steps: allow-list validation at the boundary; context encoding; parameterised queries; framework protections; Argon2id password storage and passkeys; sessions and authorisation checks; rate limits; a secret found in Git history with gitleaks; a pre-commit hook; Vault; rotation; secrets in CI.

### Lesson 3 — Dependencies, SBOMs, and SAST (chapters 7, 8, 9)

Book sections: 1 Dependency risk; 2 Software composition analysis with OSV-Scanner; 3 Typosquatting and dependency confusion; 4 Pinning, lock files, and updates; 5 Dependabot and Renovate; 6 SBOM formats: SPDX and CycloneDX; 7 Generating SBOMs with Syft; 8 Signing with Sigstore cosign; 9 Provenance; 10 SLSA levels; 11 How SAST works; 12 Semgrep; 13 CodeQL; 14 Writing a custom rule; 15 Triage of findings.

Steps: SCA with OSV-Scanner; typosquatting and dependency confusion explained; lock files; Renovate; an SBOM with Syft; an image signed with cosign; provenance and SLSA; Semgrep and CodeQL; a custom Semgrep rule; triage.

### Lesson 4 — DAST, CI/CD, and Code Review (chapters 10, 11, 12)

Book sections: 1 How DAST works; 2 ZAP in automation; 3 Authenticated scans; 4 DAST against SAST; 5 Pipeline threats; 6 Security gates; 7 Protecting runners; 8 Tokens and OIDC in CI; 9 Reporting results to developers; 10 What to look for; 11 Review checklists; 12 Reviewing pull requests; 13 Giving useful feedback.

Steps: ZAP automation with authentication; DAST against SAST; pipeline threats; gates; runner protection; OIDC tokens in CI; results reported in pull requests; a code review checklist used on a pull request.

### Lesson 5 — Databases, the Lifecycle, and a Project (chapters 13, 14, 15)

Book sections: 1 Database accounts and least privilege; 2 NoSQL injection and its fix; 3 Encryption at rest and in transit; 4 ORM pitfalls; 5 Migrations and backups; 6 SSDLC models; 7 NIST SSDF; 8 OWASP SAMM; 9 Metrics; 10 Rolling it out; 11 Threat model; 12 Fixes; 13 Pipeline; 14 Report.

Steps: database least privilege; a NoSQL injection fixed; encryption; ORM pitfalls; migrations and backups; SSDF and SAMM; metrics; the project: the app threat modelled, fixed, and gated in CI with a report.

## Promises Between Lessons

| Made in | Promise          | Kept in                                |
| ------- | ---------------- | -------------------------------------- |
| 11      | Web flaws        | 2                                      |
| 3       | Container images | Container and Kubernetes Security (35) |
