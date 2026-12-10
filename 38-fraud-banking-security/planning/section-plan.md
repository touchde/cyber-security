# Fraud and Banking Security — Lesson Plan

How the 12 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 12 chapters with 59 topics, merged into 4 lessons.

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
| 1   | Payments, the Fraud Landscape, and Account Takeover | 1, 2, 3          | 16     |
| 2   | Scams, Cards, and QR Payments                       | 4, 5, 6          | 15     |
| 3   | Mules, Detection Systems, and Rules                 | 7, 8, 9          | 15     |
| 4   | KYC and AML, Protecting Users, and a Project        | 10, 11, 12       | 13     |

### Lesson 1 — Payments, the Fraud Landscape, and Account Takeover (chapters 1, 2, 3)

Book sections: 1 Cards and card networks; 2 Bank transfers and real-time payments; 3 Bakong and KHQR in Cambodia; 4 Mobile wallets; 5 Payment messages and settlement; 6 Where fraud enters; 7 Kinds of fraud; 8 First-party and third-party fraud; 9 Fraud in Southeast Asia; 10 Measuring fraud losses; 11 How accounts are taken over; 12 Credential stuffing; 13 SIM swap; 14 Device binding; 15 Risk-based authentication; 16 Detecting takeover.

Steps: a card payment and a transfer drawn; Bakong and KHQR explained; wallets; settlement; fraud entry points; fraud types; regional figures with dates; account takeover signals in synthetic logins: stuffing, SIM swap, device binding, and step-up authentication.

### Lesson 2 — Scams, Cards, and QR Payments (chapters 4, 5, 6)

Book sections: 1 Impersonation of banks and officials; 2 Investment scams; 3 Romance scams; 4 Scam centres in the region; 5 Authorised push payment fraud; 6 Warning users at the right moment; 7 Card-present and card-not-present fraud; 8 Skimming and shimming; 9 Tokenised cards and EMV; 10 3-D Secure; 11 PCI DSS 4.0 in short; 12 Fake and swapped QR codes; 13 Mobile banking malware in public reports; 14 App protections; 15 Merchant checks.

Steps: scam types from public reports; scam centres; APP fraud; a warning design; card fraud, skimming, EMV, tokenised cards, and 3-D Secure; PCI DSS 4.0 summary; swapped QR codes; mobile banking malware reports; app protections; merchant checks.

### Lesson 3 — Mules, Detection Systems, and Rules (chapters 7, 8, 9)

Book sections: 1 Mule recruitment; 2 The stages of laundering; 3 Detecting mule accounts; 4 Working with law enforcement; 5 Rules, scores, and models; 6 Device and behavioural features; 7 Velocity features; 8 Machine learning in fraud; 9 False positives and customer friction; 10 Feedback loops; 11 Writing rules; 12 Thresholds and velocity checks; 13 Testing rules on data; 14 Precision and recall; 15 Case handling.

Steps: mule recruitment and laundering stages; mule patterns in synthetic data; law enforcement; device, behavioural, and velocity features; a scikit-learn model compared with rules; friction and feedback. Velocity and threshold rules in DuckDB tested for precision and recall; case handling.

### Lesson 4 — KYC and AML, Protecting Users, and a Project (chapters 10, 11, 12)

Book sections: 1 KYC and eKYC; 2 Sanctions and PEP screening; 3 Suspicious transaction reports; 4 Cambodia's AML rules in short; 5 FATF and the grey list; 6 In-app warnings and delays; 7 Confirmation of payee; 8 User education; 9 Reimbursement and recovery; 10 The data; 11 Rules; 12 Testing; 13 Report.

Steps: KYC, sanctions screening, STRs, Cambodia's AML rules, and FATF; confirmation of payee, delays, education, and reimbursement; the project: a ruleset built and tested on synthetic data with a report.

## Promises Between Lessons

| Made in | Promise      | Kept in                               |
| ------- | ------------ | ------------------------------------- |
| 11      | API security | 1                                     |
| 4       | Compliance   | Governance, Risk, and Compliance (41) |
