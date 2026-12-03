"""Put selected pages of a PDF side by side in one PNG, large enough to judge layout and white space.

usage:
    python pick_pages.py report.pdf pages.png 21 36 38 77          # 4 columns, 40 dpi
    python pick_pages.py report.pdf pages.png --cols 3 --dpi 60 93 94 103

Each page gets a red frame and its PDF page number, so a gap can be matched with the output of page_gaps.py.
"""
import argparse

import pymupdf


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("out")
    ap.add_argument("pages", nargs="+", type=int)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--dpi", type=int, default=40)
    a = ap.parse_args()

    doc = pymupdf.open(a.pdf)
    w, h = doc[0].rect.width, doc[0].rect.height
    rows = (len(a.pages) + a.cols - 1) // a.cols
    sheet = pymupdf.open()
    pg = sheet.new_page(width=a.cols * w, height=rows * (h + 24))
    for i, p in enumerate(a.pages):
        r, c = divmod(i, a.cols)
        rect = pymupdf.Rect(c * w + 6, r * (h + 24) + 24, (c + 1) * w - 6, (r + 1) * (h + 24))
        pg.show_pdf_page(rect, doc, p - 1)
        pg.draw_rect(rect, color=(1, 0, 0), width=1)
        pg.insert_text((c * w + 10, r * (h + 24) + 18), f"p{p}", fontsize=18, color=(1, 0, 0))
    pg.get_pixmap(dpi=a.dpi).save(a.out)
    print(a.out)


if __name__ == "__main__":
    main()
