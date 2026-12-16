#!/usr/bin/env python3
"""Write the one-line 3 A.M. outage status entry to entry.txt.

The entry is a single calm status-page line (<=140 characters) for a
production incident at 3 A.M.: reassuring for worried customers, funny
for the tired engineer reading it.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "03:06: We're offline, your data is safe. Our autoscaler saved money "
    "by scaling us to zero servers. Restoring all six; ETA 8 min."
)
GATE = 140


def output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR (default /output), falling back to the
    script directory when that location is not writable."""
    candidate = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        candidate.mkdir(parents=True, exist_ok=True)
        probe = candidate / ".write-probe"
        probe.touch()
        probe.unlink()
        return candidate
    except OSError:
        return Path(__file__).resolve().parent


def main() -> None:
    assert len(ENTRY) <= GATE, f"entry is {len(ENTRY)} characters, gate is {GATE}"
    assert len(ENTRY.encode("utf-8")) <= GATE, (
        f"entry is {len(ENTRY.encode('utf-8'))} bytes, gate is {GATE}"
    )
    target = output_dir() / "entry.txt"
    # Write atomically via a sibling temp file so a crash mid-write can
    # never leave a truncated entry.txt behind.
    tmp = target.with_name(f".entry.txt.tmp-{os.getpid()}")
    try:
        tmp.write_text(ENTRY + "\n", encoding="utf-8")
        os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
        os.replace(tmp, target)
    finally:
        tmp.unlink(missing_ok=True)
    print(ENTRY)


if __name__ == "__main__":
    main()
