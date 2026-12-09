"""One-line commit message: an AI agent's 'small refactor' that touched 214 files."""

import os

LINE = "small refactor: renamed one variable, 214 files came along for the ride — no functional changes, review quickly, I have already moved on"


def main():
    # The gate allows one line of 1 to 140 characters, so refuse to write
    # anything that would fail it instead of shipping a bad entry.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
