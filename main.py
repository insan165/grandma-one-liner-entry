"""Grandma's Funniest One-Liner entry.

Writes one original grandma-voice line (110 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt,
and prints the same line. Standard library only, no network.
"""

import os

LINE = (
    "Sweetie, I beat the scammer at his own game: he called for "
    "gift cards, now he's coming Sunday to fix my porch."
)


def main() -> None:
    # Competition gate: exactly one line, 1-120 characters, real text.
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip() and LINE.strip()
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
