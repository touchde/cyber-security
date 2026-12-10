# Social Engineering and Physical Security — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 69 topics, merged into 5 lessons.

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
| Awareness programmes | Governance, Risk, and Compliance (41) |
| Phishing response    | Incident Response (27)                |
| Fraud and scams      | Fraud and Banking Security (38)       |

## Lessons

| #   | Lesson                                    | Outline chapters | Topics |
| --- | ----------------------------------------- | ---------------- | ------ |
| 1   | People, Persuasion, and Phishing          | 1, 2, 3          | 15     |
| 2   | Targeted Fraud, Phone Scams, and Pretexts | 4, 5, 6          | 15     |
| 3   | Simulations and Email Authentication      | 7, 8             | 13     |
| 4   | Physical Security, Badges, and Locks      | 9, 10            | 11     |
| 5   | Deepfakes, Culture, and a Project         | 11, 12, 13       | 15     |

### Lesson 1 — People, Persuasion, and Phishing (chapters 1, 2, 3)

Book sections: 1 Why attackers target people; 2 Human factors and cognitive load; 3 Usable security; 4 Blame-free framing; 5 Social engineering in breach reports; 6 Cialdini's principles: authority, urgency, scarcity, reciprocity, liking, social proof; 7 Stress and interruption; 8 Building verification habits; 9 Kinds of phishing; 10 Sender and domain clues; 11 Links and lookalike domains; 12 Attachments; 13 Credential prompts and adversary-in-the-middle pages; 14 QR phishing; 15 Safe reporting without opening.

Steps: breach reports on the human element; cognitive load and usable security; blame-free framing; Cialdini's principles with examples; stress and verification habits; kinds of phishing; sender, domain, link, attachment, credential-page, and QR clues in sample emails in Mailpit; safe reporting.

### Lesson 2 — Targeted Fraud, Phone Scams, and Pretexts (chapters 4, 5, 6)

Book sections: 1 Targeting from public information; 2 Invoice and payroll fraud; 3 Reply-chain abuse; 4 Payment-change verification; 5 Mailbox rule and forwarding controls; 6 Escalation; 7 Caller ID and sender spoofing; 8 One-time-code theft; 9 Callback verification; 10 Mobile link handling; 11 Carrier and device controls; 12 Identity claims and borrowed authority; 13 Help desk manipulation; 14 Independent verification channels; 15 Supporting staff who refuse.

Steps: targeting from public information; invoice, payroll, and reply-chain BEC cases; a payment-change verification process; mailbox rule controls; escalation; spoofed caller ID and SMS; one-time-code theft; callback verification; carrier and device controls; help desk verification and support for staff who refuse.

### Lesson 3 — Simulations and Email Authentication (chapters 7, 8)

Book sections: 1 Purpose and authorisation; 2 Audience, timing, and ethics; 3 No credential collection; 4 Accessibility and opt-outs; 5 GoPhish in a closed lab; 6 Debrief and measurement; 7 SPF; 8 DKIM; 9 DMARC alignment and policies; 10 DMARC reports; 11 Staged enforcement; 12 BIMI and ARC in short; 13 Lookalike-domain monitoring.

Steps: authorisation and ethics for simulations; a template; GoPhish and Mailpit in a closed lab sending a harmless simulated email to made-up mailboxes with no credential collection; accessibility and opt-outs; debrief metrics; SPF, DKIM, and DMARC set up for a lab domain; DMARC reports read; staged enforcement; BIMI and ARC; lookalike-domain monitoring.

### Lesson 4 — Physical Security, Badges, and Locks (chapters 9, 10)

Book sections: 1 Zones and layers; 2 Reception, visitors, and escorts; 3 Clean desk and screen privacy; 4 Cameras and alarms; 5 Emergency egress; 6 Badge technologies and their weaknesses; 7 Credential lifecycle and revocation; 8 Tailgating and mantraps; 9 Locks and their grades; 10 Lost-badge response; 11 Authorised physical assessments.

Steps: zones and layers drawn for Angkor Dental Clinic; reception, visitors, escorts, clean desk, cameras, alarms, and egress; badge technologies and their weaknesses in short; credential lifecycle; tailgating and mantraps; lock grades; lost-badge response; what an authorised physical assessment looks like on paper.

### Lesson 5 — Deepfakes, Culture, and a Project (chapters 11, 12, 13)

Book sections: 1 Voice and video cloning; 2 Real cases of deepfake fraud; 3 Verification and code words; 4 Payment safeguards; 5 Supporting targeted staff; 6 Psychological safety; 7 Easy reporting channels; 8 Feedback and response time; 9 Metrics that help and click-shame metrics that harm; 10 Continuous improvement; 11 Written authorisation; 12 Audience and scope; 13 A synthetic scenario; 14 Stop rules; 15 Measures, debrief, and an improvement plan.

Steps: voice and video cloning explained; public deepfake fraud cases; code words and verification; payment safeguards; supporting staff; psychological safety, reporting channels, feedback, and metrics; the project: a consent-based exercise designed with authorisation, scope, a synthetic scenario, stop rules, and a debrief plan.

## Promises Between Lessons

| Made in | Promise              | Kept in                               |
| ------- | -------------------- | ------------------------------------- |
| 10      | Public information   | 2                                     |
| 3       | Awareness programmes | Governance, Risk, and Compliance (41) |
| 2       | Payment fraud        | Fraud and Banking Security (38)       |
