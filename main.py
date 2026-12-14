#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner about daily life with AI assistants
to /output/entry.txt. Gate: 1-140 characters, UTF-8, not only whitespace.
Stdlib only; no imports beyond os.
"""

import os

LINE = "My AI assistant apologizes so politely I now say sorry to it before I say sorry to people."


def main() -> None:
    # Gate: bounty requires exactly one line of 1-140 characters.
    # The line is 90 characters: the assistant's endless polite
    # apologies, then the reversal — the human now apologizes to
    # the machine before apologizing to actual people.
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "line must not contain a newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
