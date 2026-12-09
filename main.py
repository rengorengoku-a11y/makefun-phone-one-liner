#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say entry.

Writes exactly one original line, in the phone's own voice, as plain
UTF-8 text to entry.txt in the output directory: $MAKEFUN_OUTPUT_DIR
when set (local testing), otherwise /output, the path the competition
gate reads. Deterministic: the same line on every run, no randomness,
no network, no dependencies beyond the Python 3.13 standard library.
"""

import os
from pathlib import Path

LINE = (
    "Daniel, I kept your dad's last voicemail, your wedding vows, and "
    "214 unsent apologies; no, I won't delete myself to make space "
    "for photos of your lunch."
)


def main() -> None:
    # Gate guard: one line, 1 to 200 characters, not only whitespace,
    # and valid UTF-8 with no carriage return sneaking in as a second line.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE and LINE.strip() == LINE
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
