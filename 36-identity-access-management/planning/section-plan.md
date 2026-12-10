# Identity and Access Management — Lesson Plan

How the 10 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 10 chapters with 56 topics, merged into 4 lessons.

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

| #   | Lesson                             | Outline chapters | Topics |
| --- | ---------------------------------- | ---------------- | ------ |
| 1   | Identity, MFA, and Passkeys        | 1, 2, 3          | 18     |
| 2   | SAML and OpenID Connect            | 4, 5             | 12     |
| 3   | Authorisation, PAM, and Zero Trust | 6, 7, 8          | 15     |
| 4   | Identity Attacks and a Project     | 9, 10            | 11     |

### Lesson 1 — Identity, MFA, and Passkeys (chapters 1, 2, 3)

Book sections: 1 Why identity matters more than networks; 2 The identity lifecycle: joiner, mover, leaver; 3 Directories and identity providers; 4 Provisioning with SCIM; 5 Identity in breach reports; 6 Knowledge, possession, and inherence; 7 One-time passwords: TOTP and HOTP; 8 Push notifications and number matching; 9 SMS and its weaknesses; 10 MFA fatigue; 11 Phishing-resistant MFA; 12 Rolling out MFA; 13 How WebAuthn works; 14 Platform and roaming authenticators; 15 Registration and authentication ceremonies; 16 Passkey sync and recovery; 17 Attestation; 18 Adding passkeys to an app.

Steps: the identity lifecycle for Sokha Logistics; directories and IdPs; SCIM provisioning; MFA factors compared; TOTP set up; push with number matching; SMS weaknesses; MFA fatigue; phishing-resistant options; a rollout plan; WebAuthn ceremonies; passkeys added to a small app with Touch ID; sync, recovery, and attestation.

### Lesson 2 — SAML and OpenID Connect (chapters 4, 5)

Book sections: 1 How SAML works; 2 Assertions and signatures; 3 IdP-initiated and SP-initiated flows; 4 Setting up SAML with Keycloak; 5 SAML pitfalls; 6 OAuth roles; 7 Authorization code with PKCE; 8 Client credentials; 9 Access, refresh, and ID tokens; 10 Token validation; 11 Scopes and consent; 12 OAuth 2.1 and RFC 9700.

Steps: Keycloak as an IdP; SAML SSO for one app with signed assertions; IdP- and SP-initiated flows; pitfalls; OIDC with PKCE for another app; client credentials; tokens decoded and validated; scopes and consent; RFC 9700 recommendations.

### Lesson 3 — Authorisation, PAM, and Zero Trust (chapters 6, 7, 8)

Book sections: 1 RBAC; 2 ABAC; 3 ReBAC; 4 Policy engines: OPA and Cedar; 5 Access reviews; 6 Privileged accounts; 7 Vaulting credentials; 8 Just-in-time access; 9 Session recording; 10 Break-glass accounts; 11 Zero trust for identity; 12 Conditional access; 13 Device trust; 14 Continuous evaluation; 15 A roadmap.

Steps: RBAC, ABAC, and ReBAC with OPA and Cedar; an access review; vaulted credentials; just-in-time admin; session recording; break-glass; conditional access rules; device trust; continuous evaluation; a roadmap.

### Lesson 4 — Identity Attacks and a Project (chapters 9, 10)

Book sections: 1 Credential stuffing and password spraying; 2 Phishing and adversary-in-the-middle kits; 3 Token and session theft; 4 Consent phishing and OAuth abuse; 5 Help desk social engineering; 6 Detecting and stopping identity attacks; 7 Requirements; 8 Keycloak setup; 9 Apps and policies; 10 Testing; 11 Report.

Steps: identity attacks from public reports recognised in Keycloak events and stopped: spraying, AitM kits, token theft, consent phishing, and help desk social engineering; the project: SSO and MFA for the company, tested and reported.

## Promises Between Lessons

| Made in | Promise                | Kept in                                        |
| ------- | ---------------------- | ---------------------------------------------- |
| 32      | Authentication in code | 1                                              |
| 3       | Zero trust             | Network Defense and Security Architecture (22) |
