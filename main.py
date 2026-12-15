"""Writes the 5 A.M. alarm-clock text for the make.fun bounty."""

import os
from pathlib import Path

# The entry: the clock keeps its own ledger and comes to collect.
ENTRY = 'You have spent 312 mornings promising "tomorrow"; tomorrow sent me to collect, and I brought every receipt.'

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.endswith(".")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
