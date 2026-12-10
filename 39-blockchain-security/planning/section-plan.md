# Blockchain and Smart Contract Security — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 11 lessons became 11 chapters with 44 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Applied Cryptography (09) and Web Application Security (11). The learner leaves able to explain blockchains, consensus, and wallets; protect keys and seed phrases; write and deploy simple Solidity contracts; read EVM transactions; recognise common contract bugs and their fixes; audit with Slither and Foundry tests; explain DeFi risks; protect users from wallet scams; and trace funds on a public chain.

**Decisions (2026-12-10):**

- **Local chain only:** Foundry 1.10 with `anvil` on the Mac; never mainnet funds; public testnets named.
- **Bugs taught as vulnerable and fixed contract pairs** with Foundry tests that prove the fix; famous incidents from public post-mortems.
- **Tools:** Foundry, Slither 0.11, a block explorer for public tracing cases.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                  | Taught in full in                         |
| ---------------------- | ----------------------------------------- |
| Cryptography           | Applied Cryptography (09)                 |
| Web front ends         | Web Application Security (11)             |
| Crypto in the dark web | Anonymity, Privacy, and the Dark Web (31) |
| Fraud                  | Fraud and Banking Security (38)           |

## Lessons

| #   | Lesson                                      | Outline chapters | Topics |
| --- | ------------------------------------------- | ---------------- | ------ |
| 1   | Blockchains, Wallets, Solidity, and the EVM | 1, 2, 3, 4       | 16     |
| 2   | Bugs, Reentrancy, and Auditing              | 5, 6, 7          | 12     |
| 3   | DeFi, Scams, Tracing, and an Audit          | 8, 9, 10, 11     | 16     |

### Lesson 1 — Blockchains, Wallets, Solidity, and the EVM (chapters 1, 2, 3, 4)

Book sections: 1 Ledgers, blocks, and hashes; 2 Consensus: proof of work and proof of stake; 3 Transactions and mempools; 4 Public and private chains; 5 Keys and addresses; 6 Seed phrases and BIP-39; 7 Hot, cold, and hardware wallets; 8 Multisig and smart accounts; 9 What a smart contract is; 10 Solidity basics; 11 Deploying with Foundry; 12 Upgradeable contracts; 13 The EVM's model; 14 Storage and memory; 15 Gas and its limits; 16 Reading transactions.

Steps: a block and its hashes; consensus compared; keys and a BIP-39 seed generated offline with made-up values; wallets compared; a Solidity contract deployed to `anvil` with Foundry; storage and gas read in a transaction trace.

### Lesson 2 — Bugs, Reentrancy, and Auditing (chapters 5, 6, 7)

Book sections: 1 Access control mistakes; 2 Integer and rounding problems; 3 Unchecked calls; 4 The SWC registry and its successors; 5 How reentrancy works; 6 The DAO; 7 Bridge incidents; 8 Checks-effects-interactions and guards; 9 Audit process; 10 Slither and static analysis; 11 Tests and fuzzing with Foundry; 12 Writing audit findings.

Steps: access control, rounding, and unchecked-call bugs as vulnerable and fixed pairs with tests; reentrancy explained with The DAO and fixed with checks-effects-interactions; Slither and Foundry fuzz tests; audit findings written.

### Lesson 3 — DeFi, Scams, Tracing, and an Audit (chapters 8, 9, 10, 11)

Book sections: 1 Oracles and price manipulation; 2 Flash loans explained; 3 MEV and front-running; 4 Protocol defences; 5 Phishing and drainer sites; 6 Approval scams; 7 Fake support and recovery scams; 8 Protecting users; 9 Following funds on-chain; 10 Mixers and bridges; 11 Exchanges and freezing; 12 Public cases; 13 Scope; 14 Analysis and tests; 15 Fixes; 16 Report.

Steps: oracle and flash-loan risks explained from post-mortems; MEV; drainer and approval scams with user protections; a public theft traced on a block explorer; the project: a vulnerable training contract audited, fixed, and reported.

## Promises Between Lessons

| Made in | Promise               | Kept in                         |
| ------- | --------------------- | ------------------------------- |
| 09      | Hashes and signatures | 1                               |
| 3       | Fraud patterns        | Fraud and Banking Security (38) |
