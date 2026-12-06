#!/usr/bin/env python3
"""One-line 2027 prediction: Bitcoin and AI.

Writes a single bold, checkable prediction about Bitcoin AND AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

LINE = (
    # Two checkable claims in one sentence: a price threshold ($150,000)
    # and a dated first — an AI agent closing a $1M deal with no human
    # signature — both pinned to 2027, so either can be called wrong.
    "In 2027, Bitcoin tops $150,000 the same week an AI agent closes "
    "its first $1 million deal with no human signature on it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    assert "Bitcoin" in LINE and "AI" in LINE and "2027" in LINE

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
