"""One-line dev excuse after wiping the production database.

Writes the entry to entry.txt inside MAKEFUN_OUTPUT_DIR (or a local
output/ directory when the variable is unset) and validates the gate:
UTF-8, 1-140 characters, no trailing newline.

The entry is one blurted line: the dev only dropped staging, then
realises production has been replicating from staging since 2019.
"""

import os

ENTRY = "I only dropped staging \u2014 turns out production has been replicating from staging since 2019."


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    text.encode("utf-8")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return path


if __name__ == "__main__":
    print(main())
