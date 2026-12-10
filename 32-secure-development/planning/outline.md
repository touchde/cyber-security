# SECURE DEVELOPMENT AND DEVSECOPS — TABLE OF CONTENTS

Building software that is hard to attack: secure design and threat modelling, validation and encoding, authentication and sessions, secrets, dependencies and the supply chain, SBOMs and signing, SAST and DAST, security in CI/CD, secure code review, database security, and a secure development lifecycle.

**Before this course:** All Foundations courses and some programming.

## Chapter 1: Why Developers Own Security

1. Bugs that became breaches
2. Shifting security left
3. Security champions
4. Secure by design

## Chapter 2: Secure Design Principles

1. Least privilege and defence in depth
2. Fail safe and secure defaults
3. Minimise attack surface
4. Design patterns and anti-patterns

## Chapter 3: Threat Modeling

1. Data flow diagrams
2. STRIDE
3. Rating and ranking threats
4. Threat modelling in a sprint

## Chapter 4: Input Validation and Output Encoding

1. Validation strategies
2. Encoding by context
3. Parameterised queries
4. Framework protections

## Chapter 5: Authentication and Session Design

1. Password storage
2. Passkeys and MFA
3. Session tokens and cookies
4. Authorisation checks in code

## Chapter 6: Secrets Management

1. Secrets in code and history
2. Secret scanning with gitleaks
3. Vaults and cloud secret managers
4. Rotation

## Chapter 7: Dependencies and the Software Supply Chain

1. Dependency risk
2. Software composition analysis
3. Typosquatting and dependency confusion
4. Pinning and updating

## Chapter 8: SBOMs and Signing

1. SBOM formats: SPDX and CycloneDX
2. Generating SBOMs with Syft
3. Signing with Sigstore cosign
4. SLSA levels

## Chapter 9: Static Analysis (SAST)

1. How SAST works
2. Semgrep and CodeQL
3. Writing a custom rule
4. Triage of findings

## Chapter 10: Dynamic Testing (DAST)

1. How DAST works
2. ZAP in automation
3. Authenticated scans
4. DAST against SAST

## Chapter 11: Security in CI/CD

1. Pipeline threats
2. Security gates
3. Protecting runners and tokens
4. Reporting results to developers

## Chapter 12: Secure Code Review

1. What to look for
2. Review checklists
3. Reviewing pull requests
4. Giving useful feedback

## Chapter 13: Database Security and NoSQL Injection

1. Database accounts and least privilege
2. NoSQL injection and its fix
3. Encryption and backups
4. ORM pitfalls

## Chapter 14: A Secure Development Lifecycle

1. SSDLC models
2. NIST SSDF and OWASP SAMM
3. Metrics
4. Rolling it out

## Chapter 15: Practical Project: Secure a Small Web App

1. Threat model
2. Fixes
3. Pipeline
4. Report
