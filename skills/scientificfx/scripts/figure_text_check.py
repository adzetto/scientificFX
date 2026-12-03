"""Check figure PDFs for the client text rules: no bold text and no hyphen or dash characters.

A '-' or U+2212 that acts as a minus sign (followed by a digit or a decimal point, or standing alone as a math operator
between spaces) is allowed. Everything else counts as a violation.
Usage: python verification/figure_text_check.py [folder ...]   (default: figures)
"""
import re
import sys
from pathlib import Path

import pymupdf

MINUS_OK = re.compile(r"(^|[\s(=\[{,;:<>/≤≥±×+*])[-−](?=\s?[\d.])|\s[-−]\s|^[-−]$|[\d)][\s]?[-−]\s?[\d(]")


def violations(pdf: Path):
    out = []
    doc = pymupdf.open(pdf)
    for page in doc:
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                text = "".join(s["text"] for s in line["spans"])
                for span in line["spans"]:
                    if "bold" in span["font"].lower() or (span["flags"] & 16):
                        if span["text"].strip():
                            out.append(("bold", span["text"].strip()[:40]))
                if any(c in text for c in "–—"):
                    out.append(("dash", text.strip()[:60]))
                    continue
                if "-" in text or "−" in text:
                    stripped = MINUS_OK.sub(" ", text)
                    if "-" in stripped:
                        out.append(("hyphen", text.strip()[:60]))
    return out


def main(folders):
    total = 0
    for folder in folders:
        for pdf in sorted(Path(folder).glob("f*.pdf")):
            v = violations(pdf)
            if v:
                kinds = {}
                for k, t in v:
                    kinds.setdefault(k, []).append(t)
                summary = "; ".join(f"{k} x{len(ts)}: {', '.join(sorted(set(ts))[:6])}" for k, ts in kinds.items())
                print(f"{pdf.name}: {summary}")
                total += len(v)
    print(f"total violations: {total}")
    return total


if __name__ == "__main__":
    folders = sys.argv[1:] or [str(Path(__file__).resolve().parent.parent / "figures")]
    sys.exit(1 if main(folders) else 0)
