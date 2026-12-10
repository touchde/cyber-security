# Blockchain and Smart Contract Security — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 11 chapters with 58 topics, merged into 4 lessons.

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

| #   | Lesson                             | Outline chapters | Topics |
| --- | ---------------------------------- | ---------------- | ------ |
| 1   | Blockchains, Wallets, and Keys     | 1, 2             | 12     |
| 2   | Solidity and the EVM               | 3, 4             | 10     |
| 3   | Bugs, Reentrancy, and Auditing     | 5, 6, 7          | 18     |
| 4   | DeFi, Scams, Tracing, and an Audit | 8, 9, 10, 11     | 18     |

### Lesson 1 — Blockchains, Wallets, and Keys (chapters 1, 2)

Book sections: 1 Ledgers, blocks, and hashes; 2 Proof of work; 3 Proof of stake; 4 Transactions and mempools; 5 Public and private chains; 6 Layer 2 networks in short; 7 Keys and addresses; 8 Seed phrases and BIP-39; 9 Derivation paths; 10 Hot, cold, and hardware wallets; 11 Multisig and smart accounts; 12 Backing up keys safely.

Steps: a block and its hashes; proof of work and stake; mempools; public and private chains; layer 2; keys and a BIP-39 seed generated offline with made-up values; derivation paths; wallets compared; multisig and smart accounts; safe backups.

### Lesson 2 — Solidity and the EVM (chapters 3, 4)

Book sections: 1 What a smart contract is; 2 Solidity types and functions; 3 Visibility and modifiers; 4 Events; 5 Deploying with Foundry; 6 Upgradeable contracts and proxies; 7 The EVM's model; 8 Storage, memory, and calldata; 9 Gas and its limits; 10 Reading transactions and traces.

Steps: a Solidity contract with types, visibility, modifiers, and events deployed to `anvil` with Foundry; a proxy upgrade; storage, memory, and calldata; gas; a transaction trace read.

### Lesson 3 — Bugs, Reentrancy, and Auditing (chapters 5, 6, 7)

Book sections: 1 Access control mistakes; 2 Integer and rounding problems; 3 Unchecked external calls; 4 Denial of service; 5 Randomness on-chain; 6 Signature replay; 7 Bug registries and classifications; 8 How reentrancy works; 9 The DAO; 10 Bridge incidents; 11 Checks-effects-interactions; 12 Reentrancy guards; 13 The audit process; 14 Reading code for intent; 15 Slither; 16 Tests and fuzzing with Foundry; 17 Invariant testing; 18 Writing audit findings.

Steps: each bug as a vulnerable and fixed pair with tests: access control, rounding, unchecked calls, denial of service, on-chain randomness, and signature replay; reentrancy explained with The DAO and bridge incidents, fixed with checks-effects-interactions and a guard; an audit process; Slither; fuzz and invariant tests; findings written.

### Lesson 4 — DeFi, Scams, Tracing, and an Audit (chapters 8, 9, 10, 11)

Book sections: 1 Oracles and price manipulation; 2 Flash loans explained; 3 MEV and front-running; 4 Governance attacks; 5 Protocol defences; 6 Phishing and drainer sites; 7 Approval scams; 8 Fake support and recovery scams; 9 Address poisoning; 10 Protecting users; 11 Following funds on-chain; 12 Mixers and bridges; 13 Exchanges and freezing; 14 Public cases; 15 Scope; 16 Analysis and tests; 17 Fixes; 18 Report.

Steps: oracle, flash-loan, MEV, and governance risks explained from post-mortems with defences; drainer, approval, recovery, and address-poisoning scams with user protections; a public theft traced on a block explorer; the project: a vulnerable training contract audited, fixed, and reported.

## Promises Between Lessons

| Made in | Promise               | Kept in                         |
| ------- | --------------------- | ------------------------------- |
| 09      | Hashes and signatures | 1                               |
| 4       | Fraud patterns        | Fraud and Banking Security (38) |
