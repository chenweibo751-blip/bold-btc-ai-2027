"""One Line, 2027: The Bold Bitcoin and AI Call.

Reads the single-line prediction from entry.txt (next to this file, or
from MAKEFUN_INPUT_DIR) and writes it to /output/entry.txt
(or MAKEFUN_OUTPUT_DIR). The gate requires 1 to 180 characters of
UTF-8 text, not only whitespace.
"""

import os
import sys

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY_NAME = "entry.txt"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(INPUT_DIR, ENTRY_NAME),
        os.path.join(here, ENTRY_NAME),
    ]
    text = None
    for path in candidates:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                text = f.read().strip()
            break
    if text is None:
        print("entry.txt not found", file=sys.stderr)
        return 1
    # Runtime gate check: the entry must be 1 to 180 characters, not
    # only whitespace, exactly as the competition gate requires.
    # Re-read the source file and demand byte-identical content so a
    # stale or truncated copy can never slip through.
    with open(candidates[0] if os.path.exists(candidates[0]) else candidates[1],
              "r", encoding="utf-8") as f:
        source = f.read().strip()
    if source != text:
        print("entry.txt changed between reads", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 180):
        print(f"entry length {len(text)} outside 1-180", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, ENTRY_NAME)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
