# Identity and Access Management — Lesson Plan

How the 10 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 10 lessons became 10 chapters with 40 topics, merged into 2 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Secure Development and DevSecOps (32). The learner leaves able to run the identity lifecycle; choose and roll out MFA including phishing-resistant passkeys; set up SSO with SAML and OpenID Connect; design RBAC and ABAC with a policy engine; manage privileged access; apply zero trust and conditional access; and detect and stop identity attacks.

**Decisions (2026-12-10):**

- **Keycloak 26.8** (`cs-iam-keycloak` on 59360) as the identity provider for Sokha Logistics, with two small apps (one SAML, one OIDC).
- **Passkeys on the Mac:** Touch ID and a hardware key if available.
- **Identity attacks explained from public reports**, each paired with its detection in Keycloak events and its control.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                    | Taught in full in                              |
| ------------------------ | ---------------------------------------------- |
| Web authentication flaws | Web Application Security (11)                  |
| Active Directory         | Windows and Active Directory Fundamentals (05) |
| Zero trust networks      | Network Defense and Security Architecture (22) |
| Cloud IAM                | Cloud Security (34)                            |

## Lessons

| #   | Lesson                                                 | Outline chapters | Topics |
| --- | ------------------------------------------------------ | ---------------- | ------ |
| 1   | Identity, MFA, Passkeys, SAML, and OIDC                | 1, 2, 3, 4, 5    | 20     |
| 2   | Authorisation, PAM, Zero Trust, Attacks, and a Project | 6, 7, 8, 9, 10   | 20     |

### Lesson 1 — Identity, MFA, Passkeys, SAML, and OIDC (chapters 1, 2, 3, 4, 5)

Book sections: 1 Why identity matters more than networks; 2 Identity lifecycle: joiner, mover, leaver; 3 Directories and identity providers; 4 Identity in breach reports; 5 Knowledge, possession, and inherence; 6 OTP, push, and SMS; 7 MFA fatigue and phishing-resistant MFA; 8 Rolling out MFA; 9 How WebAuthn works; 10 Platform and roaming authenticators; 11 Passkey sync and recovery; 12 Adding passkeys to an app; 13 How SAML works; 14 Assertions and signatures; 15 Setting up SAML with Keycloak; 16 SAML pitfalls; 17 OAuth roles and flows; 18 Authorization code with PKCE; 19 OpenID Connect ID tokens; 20 OAuth 2.1 and security best practice.

Steps: the identity lifecycle for Sokha Logistics; MFA factors compared; MFA fatigue and phishing-resistant options; WebAuthn passkeys added to a small app; Keycloak as an identity provider; SAML SSO for one app; OIDC with PKCE for another; tokens decoded and validated.

### Lesson 2 — Authorisation, PAM, Zero Trust, Attacks, and a Project (chapters 6, 7, 8, 9, 10)

Book sections: 1 RBAC; 2 ABAC and ReBAC; 3 Policy engines: OPA and Cedar; 4 Access reviews; 5 Privileged accounts; 6 Just-in-time access; 7 Session recording; 8 Break-glass accounts; 9 Zero trust for identity; 10 Conditional access; 11 Device trust; 12 A roadmap; 13 Credential stuffing and password spraying; 14 Phishing and token theft; 15 Consent phishing and OAuth abuse; 16 Detecting and stopping identity attacks; 17 Requirements; 18 Keycloak setup; 19 Apps and policies; 20 Report.

Steps: RBAC and ABAC with OPA; access reviews; just-in-time admin and break-glass; conditional access rules; identity attacks recognised in Keycloak events and stopped; the project: SSO and MFA for the company with a report.

## Promises Between Lessons

| Made in | Promise                | Kept in                                        |
| ------- | ---------------------- | ---------------------------------------------- |
| 32      | Authentication in code | 1                                              |
| 2       | Zero trust             | Network Defense and Security Architecture (22) |
