"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The angle: the comb is not sold as a hair tool at all. It is sold as a
three-job gadget for a man whose head retired early — it parts the hair
he does not have, scratches the back he cannot reach, and props up the
phone he uses to Google how to grow hair back. Dead straight throughout;
the laugh lands in the last few words.

Standard library only. Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Only $4: this comb parts the hair you don't have, scratches the back "
    "you can't reach, and props up the phone you use to Google "
    "'how to grow hair back.'"
)

# Gate from the competition rules: /output/entry.txt must be UTF-8 text
# of 1 to 199 characters, not only white space, on a single line.
MIN_CHARS = 1
MAX_CHARS = 199
OUTPUT_NAME = "entry.txt"


def validate(text: str) -> str | None:
    """Return an error message if the entry breaks the gate, else None."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return (
            f"entry is {len(text)} characters; "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        return "entry must not be only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY.strip()
    error = validate(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
