# SECURE DEVELOPMENT AND DEVSECOPS — TABLE OF CONTENTS

Building software that is hard to attack: secure design and threat modelling, validation and encoding, authentication and sessions, secrets, dependencies and the supply chain, SBOMs and signing, SAST and DAST, security in CI/CD, secure code review, database security, and a secure development lifecycle.

**Before this course:** All Foundations courses and some programming.

## Chapter 1: Why Developers Own Security

1. Bugs that became breaches
2. Shifting security left
3. Security champions
4. Secure by design and by default

## Chapter 2: Secure Design Principles

1. Least privilege
2. Defence in depth
3. Fail safe and secure defaults
4. Minimise attack surface
5. Separation of duties
6. Complete mediation
7. Design patterns and anti-patterns

## Chapter 3: Threat Modeling

1. Why threat model
2. Data flow diagrams and trust boundaries
3. STRIDE
4. Attack trees
5. Rating and ranking threats
6. Threat modelling in a sprint
7. Tools: OWASP Threat Dragon

## Chapter 4: Input Validation and Output Encoding

1. Validation strategies: allow lists
2. Validation at the boundary
3. Encoding by context
4. Parameterised queries
5. Framework protections

## Chapter 5: Authentication and Session Design

1. Password storage
2. Passkeys and MFA
3. Session tokens and cookies
4. Authorisation checks in code
5. Rate limiting

## Chapter 6: Secrets Management

1. Secrets in code and Git history
2. Secret scanning with gitleaks
3. Pre-commit hooks
4. Vaults and cloud secret managers
5. Rotation
6. Secrets in CI

## Chapter 7: Dependencies and the Software Supply Chain

1. Dependency risk
2. Software composition analysis with OSV-Scanner
3. Typosquatting and dependency confusion
4. Pinning, lock files, and updates
5. Dependabot and Renovate

## Chapter 8: SBOMs and Signing

1. SBOM formats: SPDX and CycloneDX
2. Generating SBOMs with Syft
3. Signing with Sigstore cosign
4. Provenance
5. SLSA levels

## Chapter 9: Static Analysis (SAST)

1. How SAST works
2. Semgrep
3. CodeQL
4. Writing a custom rule
5. Triage of findings

## Chapter 10: Dynamic Testing (DAST)

1. How DAST works
2. ZAP in automation
3. Authenticated scans
4. DAST against SAST

## Chapter 11: Security in CI/CD

1. Pipeline threats
2. Security gates
3. Protecting runners
4. Tokens and OIDC in CI
5. Reporting results to developers

## Chapter 12: Secure Code Review

1. What to look for
2. Review checklists
3. Reviewing pull requests
4. Giving useful feedback

## Chapter 13: Database Security and NoSQL Injection

1. Database accounts and least privilege
2. NoSQL injection and its fix
3. Encryption at rest and in transit
4. ORM pitfalls
5. Migrations and backups

## Chapter 14: A Secure Development Lifecycle

1. SSDLC models
2. NIST SSDF
3. OWASP SAMM
4. Metrics
5. Rolling it out

## Chapter 15: Practical Project: Secure a Small Web App

1. Threat model
2. Fixes
3. Pipeline
4. Report
