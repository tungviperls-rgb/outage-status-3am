#!/usr/bin/env python3
"""Write one calm 3 A.M. outage status line to entry.txt.

The line reassures customers first (their data is safe), confesses the
cause in one word, and ends with a credible fix already in progress.
Pure standard library; no network, no input.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "03:15: We're offline, your data is safe. Someone unplugged the "
    "cable labeled 'DO NOT UNPLUG'. Me. Replugging; ETA 5 min."
)
MAX_CHARS = 140
MAX_BYTES = 140


def check_gate(text: str) -> None:
    """Assert the entry fits the gate in both characters and bytes."""
    chars = len(text)
    byte_count = len(text.encode("utf-8"))
    assert chars <= MAX_CHARS, f"entry is {chars} chars, gate is {MAX_CHARS}"
    assert byte_count <= MAX_BYTES, (
        f"entry is {byte_count} bytes, gate is {MAX_BYTES}"
    )
    assert "\n" not in text, "entry must be a single line"


def write_entry(directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    # Write to a sibling temp file, then rename, so a reader never sees a
    # half-written status line if the process dies mid-write.
    tmp = directory / ".entry.txt.tmp"
    tmp.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(tmp, target)
    return target


def main() -> None:
    check_gate(ENTRY)
    # An empty MAKEFUN_OUTPUT_DIR means "unset", not the current directory.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        write_entry(output_dir)
    except OSError:
        # Fall back next to this script when the output dir is unwritable.
        write_entry(Path(__file__).resolve().parent)
    print(ENTRY)


if __name__ == "__main__":
    main()
