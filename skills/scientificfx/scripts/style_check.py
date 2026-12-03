"""Style check of the LaTeX sources: no lists, no bold, no dash characters in the text.

Usage: python verification/style_check.py report  (or patent)
Math, LaTeX command names, labels, references, citations, file names and siunitx numbers are removed first,
so minus signs in mathematics are allowed. Everything else must be free of '-', en dash and em dash.
"""
import re
import sys
from pathlib import Path

FORBIDDEN = [r"\\begin\{itemize\}", r"\\begin\{enumerate\}", r"\\begin\{description\}", r"\\item\b",
             r"\\textbf", r"\\bfseries", r"\\paragraph\b", r"\\mathbf"]
STRIP_ENVS = ["equation", "equation*", "align", "align*", "gather", "gather*", "multline", "lstlisting", "tikzpicture"]
ARG_CMDS = ["label", "ref", "cref", "Cref", "eqref", "cite", "citep", "citet", "includegraphics", "input",
            "texttt", "nolinkurl", "url", "SI", "si", "num", "SIrange", "crefname", "Crefname", "crefalias", "graphicspath",
            "newcommand", "renewcommand", "rule", "hspace", "vspace", "fancyhead", "fancyfoot", "titleformat",
            "setlength", "bibliographystyle", "bibliography", "addcontentsline", "counterwithin", "usepackage",
            "documentclass", "sisetup", "lstset", "captionsetup", "pagenumbering", "includegraphics", "detokenize",
            "drawing", "addtocounter", "setcounter", "IfFileExists", "multicolumn", "cmidrule", "cline", "begin", "end", "parbox", "makebox", "fbox"]


def strip(text: str) -> str:
    text = re.sub(r"(?<!\\)%.*", "", text)                        # comments
    for env in STRIP_ENVS:
        e = re.escape(env)
        text = re.sub(r"\\begin\{" + e + r"\}.*?\\end\{" + e + r"\}", " ", text, flags=re.S)
    text = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.S)
    text = re.sub(r"(?<!\\)\$.*?(?<!\\)\$", " ", text, flags=re.S)  # inline math
    text = re.sub(r"\\\(.*?\\\)", " ", text, flags=re.S)
    # tabular column specs like @{}p{0.27\textwidth} and option brackets
    text = re.sub(r"\\begin\{(longtable|tabular|tabularx)\}(\{[^}]*\})?\{[^\n]*?\}\s", " ", text)
    text = re.sub(r"\\cmidrule(\([^)]*\))?\{[^}]*\}", " ", text)
    for _ in range(3):                                             # commands with (nested) arguments
        for cmd in ARG_CMDS:
            text = re.sub(r"\\" + cmd + r"\*?(\[[^\]]*\])?(\{[^{}]*(\{[^{}]*\}[^{}]*)*\})+", " ", text)
    text = re.sub(r"\[(tbp|htbp|H|t|b|p)\]", " ", text)
    return text


def check(folder: Path) -> int:
    bad = 0
    for f in sorted(folder.glob("*.tex")):
        raw = f.read_text(encoding="utf-8")
        for pat in FORBIDDEN:
            for m in re.finditer(pat, re.sub(r"(?<!\\)%.*", "", raw)):
                line = raw[:m.start()].count("\n") + 1
                print(f"{f.name}:{line}: forbidden {pat}")
                bad += 1
        txt = strip(raw)
        for i, line in enumerate(txt.splitlines(), 1):
            for ch in ("-", "\u2013", "\u2014"):
                if ch in line:
                    snippet = line.strip()[:110]
                    print(f"{f.name}: dash {ch!r}: {snippet}")
                    bad += 1
                    break
    return bad


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent / (sys.argv[1] if len(sys.argv) > 1 else "report")
    n = check(root)
    print(f"style check of {root.name}: {n} problem(s)")
    sys.exit(1 if n else 0)

