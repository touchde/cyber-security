# Telegram and Messaging Platform Security — Lesson Plan

The 14 chapters contain distinct topic counts that vary with each subject and are grouped into four lessons. Planned 2026-12-10 for author review.

**Course order:** attack material first; the final chapter covers protection and recovery after learners have studied the attack paths. Each attack lesson starts with an authorized scope and lab setup.

**Book only:** English `en/book.md` and lab materials. No slides, scripts, or Khmer at this stage.

**Lab:** account takeover and recovery flows use a local mock messaging service. Telegram exercises use an owned test bot and private group, and the official isolated test environment where available. Messenger and WhatsApp use approved developer test assets. Never test platform infrastructure or other users.

## Lessons

| # | Lesson | Outline chapters | Topics |
|---:|---|---|---:|
| 1 | Account Attacks and Recovery Paths | 1–5 | 29 |
| 2 | Telegram Bots and Mini App Attacks | 6–9 | 28 |
| 3 | Content, Communities, and Platform Comparisons | 10–12 | 18 |
| 4 | Authorized Assessment, Then Defense | 13–14 | 11 |

### Lesson 1 — Account Attacks and Recovery Paths

Attack path and lab work:
- **Chapter 1: Messaging Platform Attack Surfaces** (4 topics): Account, client, bot, and Mini App surfaces, Identity, trust, and data-flow map, Attacker goals and prerequisites, Scope and authorized test accounts.
- **Chapter 2: Account Takeover Chains** (6 topics): Password reuse and credential exposure patterns, Second-factor and recovery-code social engineering, Session theft as a threat model, Local simulation of a takeover chain, Impact boundaries and safe evidence, Detecting a takeover and the controls that stop it: two-step verification and login alerts.
- **Chapter 3: Phishing and Impersonation** (7 topics): Lookalike identities and profile cues, Malicious-link and QR-code lures, Fake support and verification flows, Consent-based phishing simulation in a local mock, Recognizing and reporting the lure, Attack-chain debrief, Detection signals and the platform and user controls that stop impersonation.
- **Chapter 4: Recovery and Verification Abuse** (6 topics): Recovery-flow threat model, Phone-number and SIM-swap risks at a conceptual level, Support-channel impersonation, Local mock recovery-flow tests, Account recovery evidence, Detecting recovery abuse and locking down the recovery path.
- **Chapter 5: Session and Device Risks** (6 topics): Active-session inventory, Shared-device and notification exposure, Local token/session lifecycle simulation, Revocation and re-authentication checks, Safe handling of account exports, Spotting unknown sessions and enforcing revocation.

After the attack exercise, add a short debrief about the evidence and control that would stop or contain it. The fourth lesson moves into full protection, recovery, and retesting.

### Lesson 2 — Telegram Bots and Mini App Attacks

Attack path and lab work:
- **Chapter 6: Telegram Bot Architecture and Attack Surface** (6 topics): Bot API and update delivery model, Bot token lifecycle and secret storage, Polling and webhook trust boundaries, Private test bot and group setup, API permissions and allowed updates, Logging and monitoring bot activity.
- **Chapter 7: Bot Token and Webhook Failures** (7 topics): Token leakage through source, logs, and CI, Webhook authenticity and secret-token checks, Replay and duplicate-update handling, Input validation for update payloads, Rate-limit and error handling in an owned bot, Rotate a synthetic token and verify recovery, Detecting token misuse and hardening the webhook.
- **Chapter 8: Bot Command and Permission Abuse** (7 topics): Command authorization flaws, Group-admin and bot-role boundaries, Callback and deep-link input trust, Unsafe command construction, Abuse cases in an owned private group, Least-privilege bot configuration, Detecting command abuse in bot logs and fixing authorization.
- **Chapter 9: Mini App Trust-Boundary Attacks** (8 topics): Mini App launch and initData flow, Client-controlled fields and server-side validation, Replay and stale-authentication data, Authorization checks in a local Mini App, Payment and identity data boundaries, Test with Telegram’s isolated test environment, Finding write-up, Detecting forged initData and fixing server-side validation.

After the attack exercise, add a short debrief about the evidence and control that would stop or contain it. The fourth lesson moves into full protection, recovery, and retesting.

### Lesson 3 — Content, Communities, and Platform Comparisons

Attack path and lab work:
- **Chapter 10: Links, Files, and Media Attack Paths** (6 topics): URL previews and lookalike domains, QR and deep-link routing, Document and archive handling, Metadata and privacy leakage, Local sample inspection, Safe-link, file-scanning, and metadata-stripping controls.
- **Chapter 11: Group, Channel, and Community Abuse** (7 topics): Invite-link and membership risks, Impersonation and scam patterns, Bot-driven spam behavior in a local group, Admin permission abuse scenarios, Reporting and moderator workflows, Automation limits and consent, Moderation controls, anti-spam settings, and abuse detection.
- **Chapter 12: Comparing Messenger, WhatsApp, and Discord** (5 topics): Different account and identity models, Messenger Page and app permissions, WhatsApp Business API boundaries, Discord bot scopes and OAuth permissions, Feature and policy changes to recheck.

After the attack exercise, add a short debrief about the evidence and control that would stop or contain it. The fourth lesson moves into full protection, recovery, and retesting.

### Lesson 4 — Authorized Assessment, Then Defense

Attack path and lab work:
- **Chapter 13: Practical Project: Assess an Owned Bot and Mini App** (5 topics): Written scope and test identities, Attack-surface inventory, Run a bounded set of attack tests, Evidence log and impact ranking, Cleanup and retest.
- **Chapter 14: After the Attacks: Protection and Recovery** (6 topics): Account hardening and session revocation, Bot token and webhook protections, Mini App server-side validation, Community response and reporting, Incident recovery checklist, What to escalate to platform support.

After the attack exercise, add a short debrief about the evidence and control that would stop or contain it. The fourth lesson moves into full protection, recovery, and retesting.

## Course Boundaries

- Attack demonstrations use local mock apps, synthetic identities, owned bots/groups, and approved test environments.
- Use official APIs only for automation, only with the bot/page/account owner’s consent, and only against the author’s test group or sandbox. No bulk unsolicited messaging, scraping, credential collection, bypassing platform safeguards, or testing other users.
- Recheck platform capabilities and terms before lesson production; these services change frequently.
