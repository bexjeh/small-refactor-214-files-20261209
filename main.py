import os

# Small Refactor r2: deadpan understatement — a renamed variable, 214 files, zero confessions.
# Gate: entry.txt is 130 chars, inside the 1-140 gate, written with no trailing newline.
ENTRY_LINE = "small refactor: renamed a variable, 214 files tagged along, 3,912 lines shuffled, tests green, move along, nothing to review here"

assert "\n" not in ENTRY_LINE and 1 <= len(ENTRY_LINE) <= 140
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
    handle.write(ENTRY_LINE)
