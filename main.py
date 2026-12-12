#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, spoken by the wallet itself the day after payday,
to /output/entry.txt. The same line is written on every run.

The line is built for the published judge brief:
- the wallet speaks in first person ("I survived ... I filed");
- the causes that emptied it are named exactly -- rent, a cousin's
  wedding envelope, and finally a delivery fee larger than the
  noodles it delivered;
- the punchline lands in one read: the last, smallest charge is
  the one the wallet divorces over.

Before writing, the program checks the line against the gate:
UTF-8 text, 1 to 200 characters, one line, not only white space.
"""

import os
import sys

ENTRY = (
    "Payday was yesterday; I survived rent and your cousin's "
    "wedding envelope, but a $14 delivery fee on $11 noodles "
    "is where I filed for divorce."
)


def validate_entry(entry: str) -> None:
    """Raise SystemExit unless *entry* satisfies the bounty gate.

    The gate is checked on the exact string that will be written,
    so a passing run can never emit an out-of-spec entry.txt.
    """
    if not entry.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(entry) <= 200:
        print(
            f"gate failure: entry is {len(entry)} characters, "
            "must be 1-200",
            file=sys.stderr,
        )
        sys.exit(1)
    if any(mark in entry for mark in ("\n", "\r", "\t")):
        print("gate failure: entry is not a single line", file=sys.stderr)
        sys.exit(1)
    if entry != entry.strip():
        print(
            "gate failure: entry has leading/trailing space",
            file=sys.stderr,
        )
        sys.exit(1)
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        print("gate failure: entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
