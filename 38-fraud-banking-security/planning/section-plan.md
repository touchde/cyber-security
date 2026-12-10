# Fraud and Banking Security — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 12 lessons became 12 chapters with 48 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Web Application Security (11) and Security Operations (SOC) (25). The learner leaves able to explain how payments flow, including Bakong and KHQR; describe fraud types and scams in the region; detect account takeover; explain card and QR fraud and their controls; spot mule accounts; design fraud detection features and rules; test rules on data; explain KYC and AML duties; and protect users from scams.

**Decisions (2026-12-10):**

- **Synthetic transactions:** Mekong Microfinance customers and transactions generated in Python with labelled fraud patterns; no real data.
- **Rules and models:** rules in Python and SQL (DuckDB), and a simple scikit-learn model compared with rules.
- **Regional context:** National Bank of Cambodia guidance, Bakong, and public reports on scams, dated.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                | Taught in full in                             |
| -------------------- | --------------------------------------------- |
| Web and API security | Web Application Security (11)                 |
| SOC case handling    | Security Operations (SOC) (25)                |
| Social engineering   | Social Engineering and Physical Security (16) |
| Crypto tracing       | Blockchain and Smart Contract Security (39)   |
| Compliance           | Governance, Risk, and Compliance (41)         |

## Lessons

| #   | Lesson                                              | Outline chapters | Topics |
| --- | --------------------------------------------------- | ---------------- | ------ |
| 1   | Payments, Fraud, Takeover, and Scams                | 1, 2, 3, 4       | 16     |
| 2   | Cards, QR, Mules, and Detection Systems             | 5, 6, 7, 8       | 16     |
| 3   | Rules, KYC and AML, Protecting Users, and a Project | 9, 10, 11, 12    | 16     |

### Lesson 1 — Payments, Fraud, Takeover, and Scams (chapters 1, 2, 3, 4)

Book sections: 1 Cards, transfers, and wallets; 2 Bakong and KHQR in Cambodia; 3 Payment messages and settlement; 4 Where fraud enters; 5 Kinds of fraud; 6 Fraud in Southeast Asia; 7 First-party and third-party fraud; 8 Measuring fraud losses; 9 How accounts are taken over; 10 SIM swap; 11 Device binding and risk-based authentication; 12 Detecting takeover; 13 Impersonation scams; 14 Investment and romance scams; 15 Scam centres in the region; 16 Warning users at the right moment.

Steps: a payment's path drawn, KHQR explained; fraud types in a table; account takeover signals in synthetic logins; device binding and step-up authentication; scam types from public reports and a warning design.

### Lesson 2 — Cards, QR, Mules, and Detection Systems (chapters 5, 6, 7, 8)

Book sections: 1 Card-present and card-not-present; 2 Skimming and its defences; 3 3-D Secure; 4 PCI DSS 4.0 in short; 5 Fake and swapped QR codes; 6 Mobile banking malware in reports; 7 App protections; 8 Merchant checks; 9 Mule recruitment; 10 Laundering stages; 11 Detecting mule accounts; 12 Working with law enforcement; 13 Rules, scores, and models; 14 Features: device, behaviour, velocity; 15 Machine learning in fraud; 16 False positives and customer friction.

Steps: card fraud and 3-D Secure; PCI DSS 4.0 summary; swapped QR codes and merchant checks; mule patterns in synthetic data; features and a model compared with rules.

### Lesson 3 — Rules, KYC and AML, Protecting Users, and a Project (chapters 9, 10, 11, 12)

Book sections: 1 Writing rules; 2 Thresholds and velocity checks; 3 Testing rules on data; 4 Case handling; 5 KYC and eKYC; 6 Sanctions and PEP screening; 7 Suspicious transaction reports; 8 Cambodia's AML rules in short; 9 In-app warnings and delays; 10 Confirmation of payee; 11 User education; 12 Reimbursement and recovery; 13 The data; 14 Rules; 15 Testing; 16 Report.

Steps: velocity and threshold rules in DuckDB tested for precision and recall; KYC, sanctions screening, and STRs; confirmation of payee and in-app delays; the project: a ruleset built and tested on synthetic data with a report.

## Promises Between Lessons

| Made in | Promise      | Kept in                               |
| ------- | ------------ | ------------------------------------- |
| 11      | API security | 1                                     |
| 3       | Compliance   | Governance, Risk, and Compliance (41) |
