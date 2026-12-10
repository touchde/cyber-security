# APPLIED CRYPTOGRAPHY — TABLE OF CONTENTS

What cryptography can and cannot protect: encoding against encryption, hashes and password hashing, symmetric ciphers and their modes, asymmetric encryption, signatures, key exchange, certificates and PKI, TLS step by step, randomness, the mistakes that break real systems, and post-quantum cryptography.

**Before this course:** Building a Home Lab.

## Chapter 1: What Cryptography Protects

1. Confidentiality, integrity, and authenticity
2. Keys and Kerckhoffs's principle
3. What cryptography cannot do
4. Choosing well-known libraries

## Chapter 2: Encoding Is Not Encryption

1. Base64, hex, and URL encoding
2. Character encodings
3. XOR is not a cipher
4. Spotting encoded data

## Chapter 3: Hash Functions

1. What a hash guarantees
2. SHA-2 and SHA-3
3. Collisions and broken hashes
4. Hashes for integrity and fingerprints

## Chapter 4: Password Hashing

1. Why fast hashes fail for passwords
2. Salts and peppers
3. bcrypt, scrypt, and Argon2id
4. Cracking a weak hash in the lab

## Chapter 5: Symmetric Encryption

1. Block and stream ciphers
2. AES
3. ChaCha20
4. Keys and key sizes

## Chapter 6: Block Cipher Modes

1. ECB and the penguin
2. CBC and padding
3. CTR mode
4. Authenticated encryption: GCM and ChaCha20-Poly1305

## Chapter 7: Asymmetric Encryption

1. Public and private keys
2. RSA
3. Elliptic curves
4. Hybrid encryption

## Chapter 8: Digital Signatures

1. What a signature proves
2. RSA-PSS, ECDSA, and Ed25519
3. Signing files and commits
4. Signature mistakes

## Chapter 9: Key Exchange

1. The key-exchange problem
2. Diffie-Hellman
3. ECDH and X25519
4. Forward secrecy

## Chapter 10: Certificates and PKI

1. X.509 certificates
2. Certificate authorities and chains
3. Revocation, OCSP, and Certificate Transparency
4. Running a small lab CA

## Chapter 11: TLS Step by Step

1. The TLS 1.3 handshake
2. Cipher suites
3. Reading TLS with openssl and Wireshark
4. Common TLS misconfigurations

## Chapter 12: Random Numbers

1. Why randomness matters
2. CSPRNGs and the operating system
3. Bad randomness in real incidents
4. Generating keys and tokens safely

## Chapter 13: Common Cryptography Mistakes

1. Rolling your own crypto
2. Reused nonces and IVs
3. Hard-coded keys
4. Comparing secrets in non-constant time

## Chapter 14: Breaking Weak Cryptography

1. Padding oracles
2. Hash length extension
3. Weak RSA keys
4. CTF-style challenges

## Chapter 15: Post-Quantum Cryptography

1. What quantum computers threaten
2. ML-KEM and ML-DSA
3. Hybrid key exchange in TLS
4. Planning a migration
