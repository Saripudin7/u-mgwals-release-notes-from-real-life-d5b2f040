#!/usr/bin/env python3
"""Release Notes From Real Life — writes one original one-line
changelog entry about an everyday habit to entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

ENTRY = (
    "v1.9.4 \u2014 Fixed: '5 more minutes' alarm loop; 6:30 a.m. now "
    "correctly arrives at 8:12. Known issue: the snooze button is "
    "still the most-used app on this phone."
)

# Gate guard: the entry must be UTF-8 text of 1-160 characters, not
# only whitespace, a single line. The gate measures the file, so the
# check covers the trailing newline too.
assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
assert len(ENTRY) + 1 <= 160, "entry plus newline must fit the gate"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "  " not in ENTRY, "entry must have no double spaces"
assert "\t" not in ENTRY, "entry must have no tabs"
assert ENTRY.startswith("v") and " \u2014 " in ENTRY, (
    "entry must open with a version tag and a changelog dash"
)


def main() -> int:
    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("MAKEFUN_OUTPUT", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back and re-validate what actually landed on disk.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written file must match ENTRY exactly"
    assert 1 <= len(written) <= 160, "written file must fit the gate"
    return 0


if __name__ == "__main__":
    sys.exit(main())
