"""Lab 01 - Hashing and integrity.

Shows (1) the avalanche effect of SHA-256, (2) why a plain hash cannot stop a
deliberate attacker, and (3) how an HMAC with a secret key can.

Run:  python integrity_check.py
"""
import hashlib
import hmac
import secrets


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def bit_difference(hex_a: str, hex_b: str) -> int:
    """Count how many of the 256 output bits differ between two digests."""
    return bin(int(hex_a, 16) ^ int(hex_b, 16)).count("1")


def hmac_tag(key: bytes, data: bytes) -> str:
    return hmac.new(key, data, hashlib.sha256).hexdigest()


def main() -> None:
    print("== Part 1: avalanche effect ==")
    a = b"Transfer 100 UGX to account 1234"
    b = b"Transfer 900 UGX to account 1234"   # one character changed
    ha, hb = sha256_hex(a), sha256_hex(b)
    print(f"message A: {a.decode()}\n  sha256: {ha}")
    print(f"message B: {b.decode()}\n  sha256: {hb}")
    print(f"bits that differ: {bit_difference(ha, hb)} of 256 (expect ~128)\n")

    print("== Part 2: a plain hash does not stop an attacker ==")
    published_file = b"installer v1.0 contents"
    published_hash = sha256_hex(published_file)
    tampered_file = b"installer v1.0 contents + hidden backdoor"
    # The attacker controls the download server, so they simply recompute the hash.
    attacker_hash = sha256_hex(tampered_file)
    ok = sha256_hex(tampered_file) == attacker_hash
    print(f"original hash:  {published_hash}")
    print(f"attacker hash:  {attacker_hash}")
    print(f"victim's check against attacker-supplied hash passes? {ok}  <-- the problem\n")

    print("== Part 3: an HMAC needs a secret key ==")
    key = secrets.token_bytes(32)        # shared only between publisher and verifier
    tag = hmac_tag(key, published_file)
    forged_tag = sha256_hex(tampered_file)  # attacker does not know the key
    valid_original = hmac.compare_digest(tag, hmac_tag(key, published_file))
    valid_tampered = hmac.compare_digest(forged_tag, hmac_tag(key, tampered_file))
    print(f"original file verifies:  {valid_original}")
    print(f"tampered file verifies:  {valid_tampered}")
    print("\nNote: hmac.compare_digest avoids timing side channels when comparing tags.")
    print("In practice, public software is protected with digital signatures, which let")
    print("anyone verify using the publisher's PUBLIC key, without sharing a secret.")


if __name__ == "__main__":
    main()
