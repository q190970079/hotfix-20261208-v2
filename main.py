"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one git commit subject for a Friday 5 PM production
hotfix to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt when run
locally). Deterministic, no network, standard library only.

Run: python3 main.py
"""

import os

LINE = "fix(cron): cleanup stops emptying carts Friday 17:00; Mondays now"


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-100 UTF-8 characters on
    # one line. Fail loudly here rather than write an entry that
    # cannot pass.
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # Exactly one line, no trailing newline: the artifact is the
        # subject itself, byte for byte, and ties break to fewer bytes.
        f.write(LINE)


if __name__ == "__main__":
    main()
