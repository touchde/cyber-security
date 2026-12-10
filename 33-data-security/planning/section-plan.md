# Data Security and Backups — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 11 chapters with 56 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Secure Development and DevSecOps (32). The learner leaves able to inventory and classify data; encrypt it at rest on disks, files, databases, and clouds; manage keys with a KMS or HSM; set DLP rules; tokenise and mask data; secure databases; build ransomware-resistant backups; test recovery against RPO and RTO; and delete data provably.

**Decisions (2026-12-10):**

- **A made-up dataset:** Angkor Dental Clinic patient records (fully synthetic, generated with Faker) in PostgreSQL 18 (`cs-data-pg`).
- **Tools:** LUKS on Ubuntu, FileVault on the Mac (read-only checks), PostgreSQL pgcrypto and row-level security, HashiCorp Vault 2.2 transit, SoftHSM, restic with MinIO object lock (`cs-data-minio`), and a small DLP scanner in Python.
- **Law:** Cambodia's personal data rules in short, dated, with GDPR as a reference.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic               | Taught in full in                     |
| ------------------- | ------------------------------------- |
| Cryptography        | Applied Cryptography (09)             |
| Ransomware response | Incident Response (27)                |
| Cloud storage       | Cloud Security (34)                   |
| Compliance          | Governance, Risk, and Compliance (41) |

## Lessons

| #   | Lesson                               | Outline chapters | Topics |
| --- | ------------------------------------ | ---------------- | ------ |
| 1   | Data, Classification, and Encryption | 1, 2, 3          | 15     |
| 2   | Keys, DLP, and Tokenisation          | 4, 5, 6          | 16     |
| 3   | Databases, Backups, and Recovery     | 7, 8, 9          | 15     |
| 4   | Deletion and a Project               | 10, 11           | 10     |

### Lesson 1 — Data, Classification, and Encryption (chapters 1, 2, 3)

Book sections: 1 What attackers want; 2 Personal, financial, and health data; 3 Data protection laws in short; 4 Data security as a programme; 5 Data inventories and maps; 6 Classification levels; 7 Discovery tools; 8 Labelling; 9 Owners and custodians; 10 Data minimisation; 11 Full-disk encryption: BitLocker, FileVault, LUKS; 12 File and folder encryption; 13 Database encryption: TDE and column encryption; 14 Cloud storage encryption; 15 What encryption at rest does not stop.

Steps: what attackers want; synthetic Angkor Dental Clinic records generated; laws in short; a data map, classification, labels, owners, and minimisation; LUKS on a VM, FileVault checked, pgcrypto columns, cloud encryption explained, and its limits.

### Lesson 2 — Keys, DLP, and Tokenisation (chapters 4, 5, 6)

Book sections: 1 The key lifecycle; 2 KMS services; 3 HSMs and SoftHSM; 4 Envelope encryption; 5 Key rotation; 6 Separation of duties for keys; 7 DLP channels: email, web, endpoint, cloud; 8 Rules, patterns, and fingerprints; 9 A small DLP scanner; 10 Handling DLP alerts; 11 Privacy and DLP; 12 Tokenisation; 13 Format-preserving encryption; 14 Static and dynamic masking; 15 Pseudonymisation and anonymisation; 16 Test data without real data.

Steps: the key lifecycle; Vault transit and envelope encryption; SoftHSM; rotation; separation of duties; DLP channels; a Python DLP scanner finding card and ID patterns; alert handling and privacy; tokenisation, format-preserving encryption, masking, and pseudonymised test data.

### Lesson 3 — Databases, Backups, and Recovery (chapters 7, 8, 9)

Book sections: 1 Accounts and roles; 2 Row-level security; 3 Auditing queries; 4 Network access to databases; 5 Backups and replicas; 6 The 3-2-1-1-0 rule; 7 Immutable backups and object lock; 8 Offline and air-gapped copies; 9 restic in practice; 10 Protecting backup credentials; 11 Backing up SaaS data; 12 RPO and RTO; 13 Restore tests; 14 Disaster recovery exercises; 15 Documenting recovery.

Steps: roles, row-level security, and query auditing in PostgreSQL; network access; replicas; restic to MinIO with object lock; offline copies; backup credentials protected; SaaS backups; RPO and RTO; a restore test; a DR exercise documented.

### Lesson 4 — Deletion and a Project (chapters 10, 11)

Book sections: 1 Why deletion is hard; 2 SSDs and crypto-erase; 3 NIST SP 800-88; 4 Retention schedules; 5 Proving deletion; 6 Classify; 7 Protect; 8 Back up; 9 Recover; 10 Report.

Steps: crypto-erase and NIST SP 800-88; retention schedules; proving deletion; the project: the dataset classified, protected, backed up, recovered, and reported.

## Promises Between Lessons

| Made in | Promise                | Kept in                |
| ------- | ---------------------- | ---------------------- |
| 09      | Encryption primitives  | 1                      |
| 3       | Backups for ransomware | Incident Response (27) |
