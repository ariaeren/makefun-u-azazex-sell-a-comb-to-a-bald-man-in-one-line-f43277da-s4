# make.fun entry: one sales line (max 199 chars) selling something absurd
# to the person who needs it least. Written for slot 4, 2026-12-05.
LINE = "Stone bridge, $40M, great references. You own 400 — but I sell this one for the sunset."

import os

# Sealed gate: /output/entry.txt must be 1-199 Unicode chars, not only whitespace.
assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry line violates the length gate"

outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
