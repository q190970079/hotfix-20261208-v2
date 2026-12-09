"""Emit the winning Friday-evening hotfix subject, nothing else.

The program drops a single commit subject into entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR, falling back to the current
folder for a local run. It touches no network and reads no input.

Invoke it with: python3 main.py
"""

import os
from pathlib import Path

LINE = "fix(cron): cleanup stops emptying carts Friday 17:00; Mondays now"


def main() -> None:
    # The scorer's gate is unforgiving: one line, between one and a
    # hundred characters. Check both bounds before writing anything,
    # so a bad subject fails here instead of at grading time.
    if not 1 <= len(LINE) <= 100:
        raise ValueError(f"subject length out of gate: {len(LINE)}")
    if "\n" in LINE or LINE != LINE.strip():
        raise ValueError("subject must be a single trimmed line")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    target_dir.mkdir(parents=True, exist_ok=True)
    # Write the subject exactly as-is: no trailing newline is added,
    # because the file itself is the entry and shorter wins ties.
    (target_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
