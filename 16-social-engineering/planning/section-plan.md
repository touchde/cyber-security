# Social Engineering and Physical Security — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 88 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished OSINT (10). The learner leaves able to explain why social engineering works; recognise phishing, BEC, vishing, smishing, pretexts, and deepfake scams; design verification processes; plan an ethical, consent-based simulation in a closed lab; enforce SPF, DKIM, and DMARC; review physical controls, badges, and locks; and build a reporting culture without blame.

**Decisions (2026-12-10):**

- **Defence-led:** every attack pattern is shown through real public examples and recognition cues, followed by the process or control that stops it.
- **Simulations only in a closed lab:** GoPhish and Mailpit in `cs-social-*` (59160–59169), sending to made-up lab mailboxes; no credential collection; real organisational simulations need written authorisation, which the course shows as a template.
- **Physical security as review:** walkthrough checklists of the reader's own workplace with permission; no bypass techniques.
- **Real cases:** dated public BEC, vishing, and deepfake cases.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                | Taught in full in                     |
| -------------------- | ------------------------------------- |
| OSINT                | OSINT: Open-Source Intelligence (10)  |
| Email infrastructure | Networking for Security (04)          |
| Awareness programmes | Governance, Risk, and Compliance (42) |
| Phishing response    | Incident Response (28)                |
| Fraud and scams      | Fraud and Banking Security (39)       |

## Lessons

| #   | Lesson                                    | Outline chapters | Topics |
| --- | ----------------------------------------- | ---------------- | ------ |
| 1   | People, Persuasion, and Phishing          | 1, 2, 3          | 21     |
| 2   | Targeted Fraud, Phone Scams, and Pretexts | 4, 5, 6          | 19     |
| 3   | Simulations and Email Authentication      | 7, 8             | 15     |
| 4   | Physical Security, Badges, and Locks      | 9, 10            | 14     |
| 5   | Deepfakes, Culture, and a Project         | 11, 12, 13       | 19     |

### Lesson 1 — People, Persuasion, and Phishing (chapters 1, 2, 3)

Book sections: 1 Why attackers target people; 2 Human factors and cognitive load; 3 Usable security; 4 Blame-free framing; 5 Social engineering in breach reports; 6 Incentives and organisational context; 7 Reporting pathways; 8 Inclusive training; 9 Cialdini's principles: authority, urgency, scarcity, reciprocity, liking, social proof; 10 Stress and interruption; 11 Building verification habits; 12 Familiarity and trust; 13 Supportive response design; 14 Kinds of phishing; 15 Sender and domain clues; 16 Links and lookalike domains; 17 Attachments; 18 Credential prompts and adversary-in-the-middle pages; 19 QR phishing; 20 Safe reporting without opening; 21 The reporting workflow.

Steps: breach reports on the human element; cognitive load, usable security, incentives, and organisational context; blame-free framing, reporting pathways, and inclusive training; Cialdini's principles, familiarity, and trust with examples; stress, verification habits, and supportive responses; kinds of phishing; sender, domain, link, attachment, credential-page, and QR clues in sample emails in Mailpit; the reporting workflow and safe reporting.

### Lesson 2 — Targeted Fraud, Phone Scams, and Pretexts (chapters 4, 5, 6)

Book sections: 1 Targeting from public information; 2 Invoice and payroll fraud; 3 Reply-chain abuse; 4 Payment-change verification; 5 Mailbox rule and forwarding controls; 6 Escalation; 7 Pretext and context cues; 8 Caller ID and sender spoofing; 9 One-time-code theft; 10 Callback verification; 11 Mobile link handling; 12 Carrier and device controls; 13 Reporting scripts; 14 Identity claims and borrowed authority; 15 Help desk manipulation; 16 Independent verification channels; 17 Supporting staff who refuse; 18 Privacy-respecting checks; 19 Escalation records.

Steps: pretext cues and targeting from public information; invoice, payroll, and reply-chain BEC cases; a payment-change verification process; mailbox rule controls; escalation; spoofed caller ID and SMS; one-time-code theft; callback verification; carrier and device controls; reporting scripts; help desk verification with privacy-respecting checks, escalation records, and support for staff who refuse.

### Lesson 3 — Simulations and Email Authentication (chapters 7, 8)

Book sections: 1 Purpose and authorisation; 2 Audience, timing, and ethics; 3 No credential collection; 4 Accessibility and opt-outs; 5 GoPhish in a closed lab; 6 Debrief and measurement; 7 Data minimisation; 8 SPF; 9 DKIM; 10 DMARC alignment and policies; 11 DMARC reports; 12 Staged enforcement; 13 BIMI and ARC in short; 14 Lookalike-domain monitoring; 15 SPF evaluation limits.

Steps: authorisation, ethics, and data minimisation for simulations; a template; GoPhish and Mailpit in a closed lab sending a harmless simulated email to made-up mailboxes with no credential collection; accessibility and opt-outs; debrief metrics; SPF and its evaluation limits, DKIM, and DMARC set up for a lab domain; DMARC reports read; staged enforcement; BIMI and ARC; lookalike-domain monitoring.

### Lesson 4 — Physical Security, Badges, and Locks (chapters 9, 10)

Book sections: 1 Zones and layers; 2 Reception, visitors, and escorts; 3 Clean desk and screen privacy; 4 Cameras and alarms; 5 Emergency egress; 6 Sensitive information exposure; 7 Privacy and accessibility; 8 Badge technologies and their weaknesses; 9 Credential lifecycle and revocation; 10 Tailgating and mantraps; 11 Locks and their grades; 12 Lost-badge response; 13 Authorised physical assessments; 14 Anti-passback.

Steps: zones and layers drawn for Angkor Dental Clinic; reception, visitors, escorts, clean desk, sensitive information exposure, cameras, alarms, egress, privacy, and accessibility; badge technologies and their weaknesses in short; credential lifecycle, revocation, and anti-passback; tailgating and mantraps; lock grades; lost-badge response; what an authorised physical assessment looks like on paper.

### Lesson 5 — Deepfakes, Culture, and a Project (chapters 11, 12, 13)

Book sections: 1 Voice and video cloning; 2 Real cases of deepfake fraud; 3 Verification and code words; 4 Payment safeguards; 5 Supporting targeted staff; 6 Provenance checks; 7 Deepfake limitations; 8 Responding to a deepfake incident; 9 Psychological safety; 10 Easy reporting channels; 11 Feedback and response time; 12 Metrics that help and click-shame metrics that harm; 13 Continuous improvement; 14 Outcome measures; 15 Written authorisation; 16 Audience and scope; 17 A synthetic scenario; 18 Stop rules; 19 Measures, debrief, and an improvement plan.

Steps: voice and video cloning explained with their limitations; public deepfake fraud cases; provenance checks, code words, and verification; payment safeguards; responding to a deepfake incident and supporting staff; psychological safety, reporting channels, feedback, outcome measures, and metrics; the project: a consent-based exercise designed with authorisation, scope, a synthetic scenario, stop rules, and a debrief plan.

## Promises Between Lessons

| Made in | Promise              | Kept in                               |
| ------- | -------------------- | ------------------------------------- |
| 10      | Public information   | 2                                     |
| 5       | Awareness programmes | Governance, Risk, and Compliance (42) |
| 2       | Payment fraud        | Fraud and Banking Security (39)       |
