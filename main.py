#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one fixed newspaper headline to /output/entry.txt (or the path in
MAKEFUN_OUTPUT for local testing). Deterministic: the same headline every
run, no randomness, no network, stdlib only.
"""

import os

HEADLINE = "CRYPTO, 17, DIES PEACEFULLY, SURROUNDED BY HODLERS WHO REFUSED TO SELL"


def main() -> None:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
