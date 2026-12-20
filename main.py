#!/usr/bin/env python3
"""Write one funny excuse for forgetting a birthday to entry.txt.

The sealed gate requires UTF-8 text of 1 to 200 characters, not only
white space. This program writes exactly one line (plus a trailing
newline) and verifies what it wrote by reading it back.
"""

import os
from pathlib import Path

# Revised after the candidate tournament: "calendar" replaces the vaguer
# "phone", the concrete "40th cake" replaces "break-room cake", and the
# final clause is tightened so the punchline lands as a plain action.
# 179 characters -> 167, inside the preferred 130-175 band.
LINE = (
    "I hid your birthday under Derek's name in my calendar so the surprise "
    "wouldn't leak, gave Derek a 40th cake Tuesday, and Derek legally "
    "changed his birthday to Tuesday."
)


def main() -> None:
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters, cap is 200"
    LINE.encode("utf-8")  # raises if the line is not UTF-8 encodable

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "read-back does not match the entry line"
    assert len(written.rstrip("\n")) == len(LINE)


if __name__ == "__main__":
    main()
