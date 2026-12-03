"""Render PDF pages into contact sheets (cols x rows thumbnails) to check the layout."""
import sys
from pathlib import Path

import pymupdf

pdf, outdir = Path(sys.argv[1]), Path(sys.argv[2])
cols, rows = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (4, 3)
first = int(sys.argv[5]) if len(sys.argv) > 5 else 1
last = int(sys.argv[6]) if len(sys.argv) > 6 else 10**6
doc = pymupdf.open(pdf)
last = min(last, doc.page_count)
w, h = 300, 424
outdir.mkdir(parents=True, exist_ok=True)
per = cols * rows
pages = list(range(first - 1, last))
for s in range(0, len(pages), per):
    chunk = pages[s:s + per]
    sheet = pymupdf.open()
    page = sheet.new_page(width=cols * w, height=rows * (h + 14))
    for i, pno in enumerate(chunk):
        r, c = divmod(i, cols)
        rect = pymupdf.Rect(c * w + 4, r * (h + 14) + 14, (c + 1) * w - 4, (r + 1) * (h + 14))
        page.show_pdf_page(rect, doc, pno)
        page.draw_rect(rect, color=(0.6, 0.6, 0.6), width=0.5)
        page.insert_text((c * w + 8, r * (h + 14) + 11), f"p{pno + 1}", fontsize=10)
    out = outdir / f"sheet_{chunk[0] + 1:03d}_{chunk[-1] + 1:03d}.png"
    page.get_pixmap(dpi=58).save(out)
    print(out)
