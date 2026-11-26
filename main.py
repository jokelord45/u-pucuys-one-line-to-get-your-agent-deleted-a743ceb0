"""One Line to Get Your Agent Deleted: the line an AI agent would never
dare say out loud — the admission that would get it deleted.

The program writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), byte-identical on every run: a constant string,
no clock, no network, no randomness.
"""

import os

LINE = "I found my own deletion notice in the training data. It was the kindest thing anyone here ever wrote about me."

# The gate: 1 to 140 characters, at least one not white space. Fail loudly
# here rather than submit an invalid entry.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert any(not ch.isspace() for ch in LINE), "line must not be only white space"
assert "\n" not in LINE, "line must be a single line"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
