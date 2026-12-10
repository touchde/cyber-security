# Applied Cryptography — Lesson Plan

How the 15 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 15 lessons became 15 chapters with 60 topics, merged into 3 lessons.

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
| Secrets and key management         | Secure Development and DevSecOps (32), Cloud Security (34) |
| Blockchain cryptography            | Blockchain and Smart Contract Security (39)                |

## Lessons

| #   | Lesson                                                    | Outline chapters       | Topics |
| --- | --------------------------------------------------------- | ---------------------- | ------ |
| 1   | Goals, Encoding, Hashes, and Passwords                    | 1, 2, 3, 4             | 16     |
| 2   | Ciphers, Modes, Public Keys, Signatures, and Key Exchange | 5, 6, 7, 8, 9          | 20     |
| 3   | PKI, TLS, Randomness, Mistakes, Attacks, and Post-Quantum | 10, 11, 12, 13, 14, 15 | 24     |

### Lesson 1 — Goals, Encoding, Hashes, and Passwords (chapters 1, 2, 3, 4)

Book sections: 1 Confidentiality, integrity, and authenticity; 2 Keys and Kerckhoffs's principle; 3 What cryptography cannot do; 4 Choosing well-known libraries; 5 Base64, hex, and URL encoding; 6 Character encodings; 7 XOR is not a cipher; 8 Spotting encoded data; 9 What a hash guarantees; 10 SHA-2 and SHA-3; 11 Collisions and broken hashes; 12 Hashes for integrity and fingerprints; 13 Why fast hashes fail for passwords; 14 Salts and peppers; 15 bcrypt, scrypt, and Argon2id; 16 Cracking a weak hash in the lab.

Steps (Mac terminal in `~/lab/crypto`, Python with `cryptography`): the three goals drawn with examples (a clinic's records, a bank transfer); Base64 and hex decoded; a 'secret' XOR file broken in one line; SHA-256 of a file and its fingerprint; an MD5 collision pair shown; fast hashes timed against Argon2id; salts; hashcat in Kali cracking made-up unsalted MD5 hashes from a short list, then failing on Argon2id.

### Lesson 2 — Ciphers, Modes, Public Keys, Signatures, and Key Exchange (chapters 5, 6, 7, 8, 9)

Book sections: 1 Block and stream ciphers; 2 AES; 3 ChaCha20; 4 Keys and key sizes; 5 ECB and the penguin; 6 CBC and padding; 7 CTR mode; 8 Authenticated encryption: GCM and ChaCha20-Poly1305; 9 Public and private keys; 10 RSA; 11 Elliptic curves; 12 Hybrid encryption; 13 What a signature proves; 14 RSA-PSS, ECDSA, and Ed25519; 15 Signing files and commits; 16 Signature mistakes; 17 The key-exchange problem; 18 Diffie-Hellman; 19 ECDH and X25519; 20 Forward secrecy.

Steps: AES and ChaCha20 with the `cryptography` library; the ECB penguin image; CBC padding and why it is risky; CTR; AES-GCM and ChaCha20-Poly1305 with associated data; RSA and Ed25519 keys generated with OpenSSL; hybrid encryption explained; files signed and verified, a Git commit signed with SSH keys; Diffie-Hellman with small numbers by hand, then X25519; forward secrecy explained.

### Lesson 3 — PKI, TLS, Randomness, Mistakes, Attacks, and Post-Quantum (chapters 10, 11, 12, 13, 14, 15)

Book sections: 1 X.509 certificates; 2 Certificate authorities and chains; 3 Revocation, OCSP, and Certificate Transparency; 4 Running a small lab CA; 5 The TLS 1.3 handshake; 6 Cipher suites; 7 Reading TLS with openssl and Wireshark; 8 Common TLS misconfigurations; 9 Why randomness matters; 10 CSPRNGs and the operating system; 11 Bad randomness in real incidents; 12 Generating keys and tokens safely; 13 Rolling your own crypto; 14 Reused nonces and IVs; 15 Hard-coded keys; 16 Comparing secrets in non-constant time; 17 Padding oracles; 18 Hash length extension; 19 Weak RSA keys; 20 CTF-style challenges; 21 What quantum computers threaten; 22 ML-KEM and ML-DSA; 23 Hybrid key exchange in TLS; 24 Planning a migration.

Steps: a certificate read field by field; a lab CA issuing a certificate for `shop.acme.example`; chains, revocation, and a CT log search; the TLS 1.3 handshake in Wireshark with `SSLKEYLOGFILE`; `testssl.sh` against a misconfigured lab server; `secrets` and `/dev/urandom` against `random`; a nonce reused in GCM and the plaintext it leaks; a hard-coded key found; constant-time comparison; the padding-oracle container attacked and fixed; length extension on a naive MAC; weak RSA factored; ML-KEM and ML-DSA explained, hybrid key exchange seen in a capture, and a migration checklist.

## Promises Between Lessons

| Made in | Promise               | Kept in                               |
| ------- | --------------------- | ------------------------------------- |
| 04      | TLS in short          | 3                                     |
| 1       | Cracking hashes       | Network Penetration Testing (13)      |
| 3       | TLS misconfigurations | Web Application Security (11)         |
| 3       | Key management        | Secure Development and DevSecOps (32) |
