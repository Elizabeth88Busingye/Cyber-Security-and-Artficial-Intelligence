# Lab 01 · Hashing and Integrity

**Level:** Foundational · **Module:** [1.4 Cryptography basics](../../../curriculum/01-foundational/04-cryptography-basics.md) · **Time:** 20 min

## Goal
See the avalanche effect of SHA-256, understand why a published hash alone cannot
stop a deliberate attacker, and see how a keyed HMAC fixes this.

## Run
```bash
python labs/foundational/lab01-hashing-and-integrity/integrity_check.py
```

## What to look for
- Part 1: changing one character flips roughly half of the 256 output bits.
- Part 2: if the attacker can replace both the file and its hash, the check passes.
- Part 3: without the secret key, the attacker cannot produce a valid HMAC tag.

## Extend it
1. Hash a real file on your computer in chunks (`hashlib.sha256().update()` in a loop).
2. Replace the HMAC with a digital signature using the `cryptography` package (Ed25519).
3. Time `hashlib.sha256` vs `hashlib.scrypt` on a password. Why is the slow one better for passwords?

## Discussion
- Where have you seen published checksums? Are they on the same server as the download?
- Why must a MAC comparison be constant-time?
