# Data Security and Backups — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 11 lessons became 11 chapters with 44 topics, merged into 2 lessons.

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

| #   | Lesson                                                                   | Outline chapters      | Topics |
| --- | ------------------------------------------------------------------------ | --------------------- | ------ |
| 1   | Data, Classification, Encryption, and Keys                               | 1, 2, 3, 4            | 16     |
| 2   | DLP, Tokenisation, Databases, Backups, Recovery, Deletion, and a Project | 5, 6, 7, 8, 9, 10, 11 | 28     |

### Lesson 1 — Data, Classification, Encryption, and Keys (chapters 1, 2, 3, 4)

Book sections: 1 What attackers want; 2 Personal, financial, and health data; 3 Data protection laws in short; 4 Data security as a programme; 5 Data inventories; 6 Classification levels; 7 Discovery tools; 8 Labelling and ownership; 9 Full-disk encryption: BitLocker, FileVault, LUKS; 10 File and database encryption; 11 Cloud storage encryption; 12 What encryption at rest does not stop; 13 Key lifecycle; 14 KMS services; 15 HSMs and SoftHSM; 16 Envelope encryption.

Steps: synthetic records generated; a data inventory and classification; LUKS on a VM, pgcrypto columns, and cloud encryption explained; Vault transit for envelope encryption and SoftHSM.

### Lesson 2 — DLP, Tokenisation, Databases, Backups, Recovery, Deletion, and a Project (chapters 5, 6, 7, 8, 9, 10, 11)

Book sections: 1 DLP channels; 2 Rules and fingerprints; 3 Open-source DLP checks; 4 Handling DLP alerts; 5 Tokenisation; 6 Static and dynamic masking; 7 Pseudonymisation; 8 Test data without real data; 9 Accounts and roles; 10 Row-level security; 11 Auditing queries; 12 Backups and replicas; 13 The 3-2-1-1-0 rule; 14 Immutable and offline backups; 15 Restic and object lock; 16 Protecting backup credentials; 17 RPO and RTO; 18 Restore tests; 19 Disaster recovery exercises; 20 Documenting recovery; 21 Why deletion is hard; 22 SSDs, crypto-erase, and NIST SP 800-88; 23 Retention schedules; 24 Proving deletion; 25 Classify; 26 Protect; 27 Back up; 28 Recover and report.

Steps: a DLP scanner finding card and ID patterns; tokenisation and masking for a test database; row-level security and query auditing; restic to MinIO with object lock; a restore test against RPO and RTO; crypto-erase and retention; the project: the dataset classified, protected, backed up, deleted on schedule, and recovered.

## Promises Between Lessons

| Made in | Promise                | Kept in                |
| ------- | ---------------------- | ---------------------- |
| 09      | Encryption primitives  | 1                      |
| 2       | Backups for ransomware | Incident Response (27) |
