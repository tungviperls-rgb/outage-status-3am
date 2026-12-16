#!/usr/bin/env python3
"""Write the one-line entry for the make.fun 3 A.M. Outage Status Page bounty.

The entry is a single status-page line (126 characters, under the
140-character gate) for a production outage at 3 a.m.: calm enough for
worried customers, funny enough for the tired engineer reading it.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "03:11: we found it. It was us: a deploy named final_fix_v2_REAL. "
    "Rolling back now; it was neither final nor a fix. ETA 15 min."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write atomically via a temp file in the same directory, so a crash
    # mid-write can never leave a partial entry.txt behind for the grader.
    entry_path = output_dir / "entry.txt"
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(ENTRY + "\n", encoding="utf-8")
    tmp_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(tmp_path, entry_path)

    print(ENTRY)


if __name__ == "__main__":
    main()
