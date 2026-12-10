# APPLIED CRYPTOGRAPHY — TABLE OF CONTENTS

What cryptography can and cannot protect: encoding against encryption, hashes and password hashing, symmetric ciphers and their modes, asymmetric encryption, signatures, key exchange, certificates and PKI, TLS step by step, randomness, the mistakes that break real systems, and post-quantum cryptography.

**Before this course:** Building a Home Lab.

## Chapter 1: What Cryptography Protects

1. Confidentiality, integrity, and authenticity
2. Non-repudiation
3. Keys and Kerckhoffs's principle
4. What cryptography cannot do
5. Choosing well-known libraries

## Chapter 2: Encoding Is Not Encryption

1. Base64 and hex
2. URL and HTML encoding
3. Character encodings: ASCII and UTF-8
4. XOR is not a cipher
5. Spotting encoded data

## Chapter 3: Hash Functions

1. What a hash guarantees
2. SHA-2 and SHA-3
3. BLAKE2 and BLAKE3
4. Collisions and broken hashes: MD5 and SHA-1
5. Hashes for integrity and fingerprints
6. Hash length and truncation

## Chapter 4: Password Hashing

1. Why fast hashes fail for passwords
2. Salts
3. Peppers
4. bcrypt
5. scrypt
6. Argon2id and its parameters
7. Cracking a weak hash in the lab
8. Migrating old password hashes

## Chapter 5: Symmetric Encryption

1. Block and stream ciphers
2. AES
3. ChaCha20
4. Key sizes and strength
5. Deriving keys with HKDF and PBKDF2

## Chapter 6: Block Cipher Modes

1. ECB and the penguin
2. CBC and padding
3. CTR mode
4. Nonces and IVs
5. Authenticated encryption: GCM
6. ChaCha20-Poly1305
7. Associated data

## Chapter 7: Asymmetric Encryption

1. Public and private keys
2. RSA and its padding (OAEP)
3. Elliptic curves
4. Key sizes compared
5. Hybrid encryption

## Chapter 8: Digital Signatures

1. What a signature proves
2. RSA-PSS
3. ECDSA and its nonce
4. Ed25519
5. Signing files
6. Signing Git commits
7. Signature mistakes

## Chapter 9: Key Exchange

1. The key-exchange problem
2. Diffie-Hellman
3. ECDH and X25519
4. Forward secrecy
5. Authenticated key exchange

## Chapter 10: Certificates and PKI

1. X.509 certificate fields
2. Certificate authorities and chains
3. Trust stores
4. Revocation: CRLs and OCSP
5. Certificate Transparency
6. ACME and Let's Encrypt
7. Running a small lab CA

## Chapter 11: TLS Step by Step

1. The TLS 1.3 handshake
2. Cipher suites
3. Session resumption and 0-RTT
4. Reading TLS with openssl s_client
5. Decrypting a lab capture with SSLKEYLOGFILE
6. Mutual TLS
7. Common TLS misconfigurations

## Chapter 12: Random Numbers

1. Why randomness matters
2. CSPRNGs and the operating system
3. random against secrets in Python
4. Bad randomness in real incidents
5. Generating keys and tokens safely

## Chapter 13: Common Cryptography Mistakes

1. Rolling your own crypto
2. Reused nonces and IVs
3. Hard-coded keys
4. Encryption without integrity
5. Comparing secrets in non-constant time
6. Weak key derivation

## Chapter 14: Breaking Weak Cryptography

1. Padding oracles
2. Hash length extension
3. Weak RSA keys
4. Nonce reuse in practice
5. CTF-style challenges

## Chapter 15: Post-Quantum Cryptography

1. What quantum computers threaten
2. ML-KEM
3. ML-DSA and SLH-DSA
4. Hybrid key exchange in TLS
5. Planning a migration and crypto agility
