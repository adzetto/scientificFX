"""Find white gaps on the pages of a compiled PDF: empty bands inside the text area and at its bottom.

usage:
    python page_gaps.py report.pdf                 # gaps taller than 60 pt, A4 with 25 mm margins
    python page_gaps.py report.pdf --min 45 --top 71 --bottom 771 --pages 20-40

A gap is a vertical band of the text area with no text, image or vector drawing in it. Running heads above --top and
page numbers below --bottom are ignored. Typical causes and fixes are in SKILL.md, phase 9b (page layout pass):
floats piled up at a section end, an [h] float at the page bottom followed by a heading, a tabular that cannot break,
a float page that stretches the space between two figures.
"""
import argparse

import pymupdf


def page_gaps(page, top, bottom, min_gap):
    spans = []
    for block in page.get_text("dict")["blocks"]:
        y0, y1 = block["bbox"][1], block["bbox"][3]
        if y0 > bottom + 5 or y1 < top - 2:
            continue
        spans.append((max(y0, top), min(y1, bottom)))
    for img in page.get_images(full=True):
        for r in page.get_image_rects(img[0]):
            if r.y1 > top and r.y0 < bottom:
                spans.append((max(r.y0, top), min(r.y1, bottom)))
    for d in page.get_drawings():
        r = d["rect"]
        if r.y1 > top - 2 and r.y0 < bottom + 5 and r.height < bottom - top:
            spans.append((max(r.y0, top), min(r.y1, bottom)))
    spans.sort()
    gaps, cur = [], top
    for y0, y1 in spans:
        if y0 - cur > min_gap:
            gaps.append((cur, y0))
        cur = max(cur, y1)
    if bottom - cur > min_gap:
        gaps.append((cur, bottom))
    return gaps


def parse_pages(spec, n):
    if not spec:
        return range(1, n + 1)
    out = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return [p for p in out if 1 <= p <= n]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--min", type=float, default=60.0, help="smallest gap to report, pt (default 60)")
    ap.add_argument("--top", type=float, default=71.0, help="top of the text area, pt from the page top (default 71)")
    ap.add_argument("--bottom", type=float, default=771.0, help="bottom of the text area, pt (default 771)")
    ap.add_argument("--pages", default="", help="for example 1-20,35,40-45")
    a = ap.parse_args()

    doc = pymupdf.open(a.pdf)
    flagged = 0
    checked = list(parse_pages(a.pages, doc.page_count))
    for p in checked:
        page = doc[p - 1]
        gaps = page_gaps(page, a.top, a.bottom, a.min)
        if not gaps:
            continue
        flagged += 1
        where = ", ".join(f"{g0:.0f} to {g1:.0f} ({g1 - g0:.0f} pt{' at bottom' if g1 >= a.bottom else ''})"
                          for g0, g1 in gaps)
        words = " ".join(page.get_text().split())[:60]
        print(f"page {p:3d}: {where}  | {words}")
    print(f"{flagged} of {len(checked)} checked pages have a gap above {a.min:.0f} pt")


if __name__ == "__main__":
    main()
