# Applied Cryptography — Lesson Plan

How the 15 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 15 chapters with 88 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Building a Home Lab (08). The learner leaves able to say what each primitive protects and what it does not; tell encoding from encryption; choose hashes and password hashes; encrypt with authenticated modes; use RSA, elliptic curves, signatures, and key exchange through a well-known library; run a small CA and read TLS; generate secure random values; recognise the mistakes that break real systems and demonstrate a few in the lab; and plan for post-quantum algorithms.

**Decisions (2026-12-10):**

- **Use, never invent:** Python's `cryptography` library and OpenSSL 3.5 on the Mac and in Kali; every topic says which call to use and which to avoid.
- **Breaking only in the lab:** a padding-oracle service, a length-extension example, and a weak-RSA challenge run as course containers (`cs-crypto-*` on 59090–59094), with the fix shown each time.
- **Password cracking:** hashcat 8.1 and John on made-up hashes of a short wordlist; never real hashes.
- **TLS:** `openssl s_client` and Wireshark on the lab's own sites; a lab CA built with OpenSSL (and `step-ca` named); post-quantum hybrid key exchange (X25519MLKEM768) seen in OpenSSL 3.5 and a modern browser.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                              | Taught in full in                                          |
| ---------------------------------- | ---------------------------------------------------------- |
| Networking and HTTPS basics        | Networking for Security (04)                               |
| Password attacks in depth          | Network Penetration Testing (13)                           |
| Crypto in web apps (JWT, sessions) | Web Application Security (11)                              |
| Secrets and key management         | Secure Development and DevSecOps (32), Cloud Security (31) |
| Blockchain cryptography            | Blockchain and Smart Contract Security (40)                |

## Lessons

| #   | Lesson                                          | Outline chapters | Topics |
| --- | ----------------------------------------------- | ---------------- | ------ |
| 1   | Goals, Encoding, and Hashes                     | 1, 2, 3          | 16     |
| 2   | Passwords and Symmetric Encryption              | 4, 5             | 13     |
| 3   | Modes, Public Keys, and Signatures              | 6, 7, 8          | 19     |
| 4   | Key Exchange, PKI, and TLS                      | 9, 10, 11        | 19     |
| 5   | Randomness, Mistakes, Attacks, and Post-Quantum | 12, 13, 14, 15   | 21     |

### Lesson 1 — Goals, Encoding, and Hashes (chapters 1, 2, 3)

Book sections: 1 Confidentiality, integrity, and authenticity; 2 Non-repudiation; 3 Keys and Kerckhoffs's principle; 4 What cryptography cannot do; 5 Choosing well-known libraries; 6 Base64 and hex; 7 URL and HTML encoding; 8 Character encodings: ASCII and UTF-8; 9 XOR is not a cipher; 10 Spotting encoded data; 11 What a hash guarantees; 12 SHA-2 and SHA-3; 13 BLAKE2 and BLAKE3; 14 Collisions and broken hashes: MD5 and SHA-1; 15 Hashes for integrity and fingerprints; 16 Hash length and truncation.

Steps (Mac terminal in `~/lab/crypto`, Python with `cryptography`): the goals with examples from a clinic and a bank; non-repudiation; Kerckhoffs's principle; Base64, hex, URL, and HTML encoding decoded; UTF-8 bytes; a 'secret' XOR file broken; SHA-2, SHA-3, and BLAKE2 of a file; an MD5 collision pair shown; fingerprints and truncation.

### Lesson 2 — Passwords and Symmetric Encryption (chapters 4, 5)

Book sections: 1 Why fast hashes fail for passwords; 2 Salts; 3 Peppers; 4 bcrypt; 5 scrypt; 6 Argon2id and its parameters; 7 Cracking a weak hash in the lab; 8 Migrating old password hashes; 9 Block and stream ciphers; 10 AES; 11 ChaCha20; 12 Key sizes and strength; 13 Deriving keys with HKDF and PBKDF2.

Steps: fast hashes timed against Argon2id; salts and peppers; bcrypt, scrypt, and Argon2id parameters; hashcat in Kali cracking made-up unsalted MD5 hashes from a short list, then failing on Argon2id; migrating old hashes; AES and ChaCha20; key sizes; HKDF and PBKDF2.

### Lesson 3 — Modes, Public Keys, and Signatures (chapters 6, 7, 8)

Book sections: 1 ECB and the penguin; 2 CBC and padding; 3 CTR mode; 4 Nonces and IVs; 5 Authenticated encryption: GCM; 6 ChaCha20-Poly1305; 7 Associated data; 8 Public and private keys; 9 RSA and its padding (OAEP); 10 Elliptic curves; 11 Key sizes compared; 12 Hybrid encryption; 13 What a signature proves; 14 RSA-PSS; 15 ECDSA and its nonce; 16 Ed25519; 17 Signing files; 18 Signing Git commits; 19 Signature mistakes.

Steps: the ECB penguin; CBC padding; CTR; nonces; AES-GCM and ChaCha20-Poly1305 with associated data; RSA-OAEP and Ed25519 keys with OpenSSL; key sizes compared; hybrid encryption; RSA-PSS, ECDSA, and Ed25519 signatures; files signed and verified; a Git commit signed with SSH keys.

### Lesson 4 — Key Exchange, PKI, and TLS (chapters 9, 10, 11)

Book sections: 1 The key-exchange problem; 2 Diffie-Hellman; 3 ECDH and X25519; 4 Forward secrecy; 5 Authenticated key exchange; 6 X.509 certificate fields; 7 Certificate authorities and chains; 8 Trust stores; 9 Revocation: CRLs and OCSP; 10 Certificate Transparency; 11 ACME and Let's Encrypt; 12 Running a small lab CA; 13 The TLS 1.3 handshake; 14 Cipher suites; 15 Session resumption and 0-RTT; 16 Reading TLS with openssl s_client; 17 Decrypting a lab capture with SSLKEYLOGFILE; 18 Mutual TLS; 19 Common TLS misconfigurations.

Steps: Diffie-Hellman with small numbers, then X25519; forward secrecy; a certificate read field by field; a lab CA issuing a certificate for `shop.acme.example`; trust stores; revocation; a CT log search; ACME explained; the TLS 1.3 handshake in Wireshark with `SSLKEYLOGFILE`; resumption; mutual TLS; `testssl.sh` against a misconfigured lab server.

### Lesson 5 — Randomness, Mistakes, Attacks, and Post-Quantum (chapters 12, 13, 14, 15)

Book sections: 1 Why randomness matters; 2 CSPRNGs and the operating system; 3 random against secrets in Python; 4 Bad randomness in real incidents; 5 Generating keys and tokens safely; 6 Rolling your own crypto; 7 Reused nonces and IVs; 8 Hard-coded keys; 9 Encryption without integrity; 10 Comparing secrets in non-constant time; 11 Weak key derivation; 12 Padding oracles; 13 Hash length extension; 14 Weak RSA keys; 15 Nonce reuse in practice; 16 CTF-style challenges; 17 What quantum computers threaten; 18 ML-KEM; 19 ML-DSA and SLH-DSA; 20 Hybrid key exchange in TLS; 21 Planning a migration and crypto agility.

Steps: `secrets` and `/dev/urandom` against `random`; incidents caused by bad randomness; mistakes each shown and fixed (nonce reuse, hard-coded keys, missing integrity, non-constant-time comparison, weak derivation); the padding-oracle container attacked and fixed; length extension on a naive MAC; weak RSA factored; ML-KEM, ML-DSA, and SLH-DSA explained; hybrid key exchange seen in a capture; a migration checklist.

## Promises Between Lessons

| Made in | Promise               | Kept in                               |
| ------- | --------------------- | ------------------------------------- |
| 04      | TLS in short          | 4                                     |
| 2       | Cracking hashes       | Network Penetration Testing (13)      |
| 4       | TLS misconfigurations | Web Application Security (11)         |
| 5       | Key management        | Secure Development and DevSecOps (32) |
