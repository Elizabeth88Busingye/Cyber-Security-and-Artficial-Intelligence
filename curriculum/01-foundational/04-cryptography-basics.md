# Module 1.4 · Cryptography Basics

## Learning objectives
- Explain hashing, symmetric encryption, asymmetric encryption and digital signatures.
- Choose the right primitive for confidentiality, integrity or authenticity.
- Describe why passwords need slow, salted hashing.
- Recognise common cryptographic mistakes.

## Core concepts

### Hash functions
A cryptographic hash (e.g. SHA-256) maps any input to a fixed-size fingerprint.
Good hashes are **one-way** (you cannot recover the input) and **collision-resistant**
(you cannot find two inputs with the same hash). Change one bit of input and
roughly half the output bits change.
*Use for:* integrity checks, file fingerprints, building blocks for signatures.
*Not for:* hiding secrets on its own — a hash is not encryption.

### Message authentication codes (MACs)
A hash alone proves nothing about *who* made it — an attacker who alters a file can
recompute its hash. An **HMAC** mixes in a secret key, so only key holders can
produce a valid tag.

### Symmetric encryption
One shared key encrypts and decrypts (e.g. AES). Fast; ideal for bulk data.
The hard part is **key distribution** — how do two parties agree a key safely?
Modern practice uses **authenticated encryption** (e.g. AES-GCM, ChaCha20-Poly1305),
which provides confidentiality *and* integrity together.

### Asymmetric (public-key) cryptography
Each party has a **public key** (shared freely) and a **private key** (kept secret).
- Encrypt with someone's public key → only their private key decrypts.
- **Sign** with your private key → anyone can verify with your public key.

Public-key crypto solves key distribution and enables **digital signatures**, but it
is slower, so real protocols (like TLS) use it to agree a symmetric key and then
switch to symmetric encryption.

### Certificates and PKI
A certificate binds a public key to an identity (e.g. a domain name) and is signed
by a certificate authority your browser trusts. This is how HTTPS proves you are
talking to the real site.

### Passwords
Never store passwords in plain text or with a fast hash. Use a dedicated **slow,
salted** password-hashing function (Argon2id, scrypt, bcrypt or PBKDF2). The
**salt** (random per-user value) defeats precomputed tables; the **slowness** makes
large-scale guessing expensive.

### Post-quantum cryptography
Large quantum computers would break today's widely used public-key algorithms
(RSA, elliptic curves). NIST published its first post-quantum standards in 2024
(FIPS 203, 204, 205); organisations are beginning multi-year migrations.

### Common mistakes
- Inventing your own algorithm ("don't roll your own crypto").
- Reusing a nonce/IV with the same key.
- Using ECB mode, MD5 or SHA-1 for security purposes.
- Hard-coding keys in source code.
- Confusing encoding (Base64) with encryption.

## Choosing a primitive
| I need to… | Use |
|---|---|
| Detect accidental corruption | Hash (SHA-256) |
| Detect deliberate tampering by outsiders | HMAC or a digital signature |
| Keep data secret between two parties who share a key | Authenticated symmetric encryption |
| Prove who signed something to anyone | Digital signature |
| Store passwords | Argon2id / scrypt / bcrypt |

## Exercises
Complete [Lab 01 · Hashing and integrity](../../labs/foundational/lab01-hashing-and-integrity/),
which shows why a plain hash cannot detect a malicious change but an HMAC can.

## Check your understanding
1. Why is Base64 not a security control?
2. An attacker can modify a file and its published SHA-256 hash on the same server. What should the publisher do instead?
3. Why do password-hashing functions *intentionally* run slowly?

## Further reading
NIST post-quantum and cryptographic standards are listed in [frameworks & standards](../../resources/frameworks-and-standards.md).
