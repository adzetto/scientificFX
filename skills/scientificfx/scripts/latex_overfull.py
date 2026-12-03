"""List overfull hboxes of a LaTeX log with the last opened .tex file before each warning."""
import re
import sys
from pathlib import Path

log = Path(sys.argv[1]).read_text(encoding="latin-1")
thr = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
opens = [(m.start(), m.group(1)) for m in re.finditer(r"\((?:\./)?([A-Za-z0-9_]+\.tex)", log)]
pat = re.compile(r"Overfull \\hbox \(([\d.]+)pt too wide\) (in paragraph|in alignment|detected) at lines? (\d+)")
n = 0
for m in pat.finditer(log):
    n += 1
    if float(m.group(1)) < thr:
        continue
    f = [name for pos, name in opens if pos < m.start()]
    print(f"{float(m.group(1)):7.1f} pt  {f[-1] if f else '?':28s} line {m.group(3)}  ({m.group(2)})")
print("total overfull:", n)

