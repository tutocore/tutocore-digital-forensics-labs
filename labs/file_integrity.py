"""Read a training file and optionally compare its SHA-256 digest."""
import argparse
import hashlib
import hmac
import re

def digest_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        for block in iter(lambda: file.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()

def matches(digest, expected):
    if not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
        raise ValueError("Expected a 64-character SHA-256 hexadecimal digest.")
    return hmac.compare_digest(digest.lower(), expected.lower())

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--expected")
    args = parser.parse_args()
    try:
        result = digest_file(args.file)
        print(f"SHA-256: {result}")
        if args.expected is not None:
            ok = matches(result, args.expected)
            print("MATCH" if ok else "MISMATCH")
            raise SystemExit(0 if ok else 1)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
