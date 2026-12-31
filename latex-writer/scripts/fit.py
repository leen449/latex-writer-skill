#!/usr/bin/env python3
"""Fit a CV built on cv-template.tex to N pages.

Finds the ROOMIEST layout that fits, never going below readable limits.
If even the tightest layout overflows, reports how many lines must be cut.

  python fit.py cv.tex -o out_dir [--pages 1] [--paper a4|letter] [--keep]

--keep leaves the spacing in the file as it is, for adding to a finished CV.

Writes out_dir/<name>.pdf, .tex (self-contained), .png and .txt (what an ATS reads).
Exit codes: 0 fits, 2 text must be cut, 1 LaTeX or tool error.
"""
import argparse, math, re, shutil, subprocess, sys, tempfile
from pathlib import Path

#           loosest, tightest. The tight end is the readability floor.
RANGES = {"margin": (20.0, 12.7), "font": (11.5, 10.0), "leadratio": (1.27, 1.16),
          "sec": (13.0, 5.0), "job": (7.0, 2.5), "item": (3.0, 0.0)}
BLOCK = re.compile(r"(% >>> layout[^\n]*\n).*?(% <<< layout)", re.S)


def layout(t, paper):
    v = {k: a + (b - a) * t for k, (a, b) in RANGES.items()}
    return (f"\\newcommand{{\\cvpaper}}{{{paper}paper}}\n"
            f"\\newcommand{{\\cvmargin}}{{{v['margin']:.2f}mm}}\n"
            f"\\newcommand{{\\cvfont}}{{{v['font']:.2f}}}\n"
            f"\\newcommand{{\\cvlead}}{{{v['font'] * v['leadratio']:.2f}}}\n"
            f"\\newcommand{{\\cvsecgap}}{{{v['sec']:.2f}pt}}\n"
            f"\\newcommand{{\\cvjobgap}}{{{v['job']:.2f}pt}}\n"
            f"\\newcommand{{\\cvitemgap}}{{{v['item']:.2f}pt}}\n"), v


def build(src, t, paper, work):
    if t is None:                      # --keep: use the layout already in the file
        tex = src
        v = {k: float(re.search(r"\\newcommand\{\\cv" + k + r"\}\{([\d.]+)", src)[1])
             for k in ("font", "margin")}
    else:
        block, v = layout(t, paper)
        tex = BLOCK.sub(lambda m: m[1] + block + m[2], src, count=1)
    (work / "cv.tex").write_text(tex, encoding="utf-8")
    (work / "cv.pdf").unlink(missing_ok=True)
    r = subprocess.run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
                        "-halt-on-error", "cv.tex"], cwd=work, capture_output=True,
                       text=True, errors="replace", timeout=120)
    if r.returncode or not (work / "cv.pdf").exists():
        i = r.stdout.find("\n!")
        sys.exit("LaTeX error:\n" + (r.stdout[i:i + 900] if i >= 0 else r.stdout[-900:]))
    txt = subprocess.run(["pdftotext", "-layout", "cv.pdf", "-"], cwd=work,
                         capture_output=True, text=True, check=True).stdout
    return {"tex": tex, "v": v, "text": txt, "log": r.stdout,
            "pages": [p.splitlines() for p in txt.split("\f")[:-1]]}


def lines_over(work, pages):
    """Printed lines to cut: the spilled height, so gaps and headings count too."""
    tex = (work / "cv.tex").read_text(encoding="utf-8")
    lead = float(re.search(r"\\newcommand\{\\cvlead\}\{([\d.]+)", tex)[1])
    out = subprocess.run(["pdftotext", "-bbox", "cv.pdf", "-"], cwd=work,
                         capture_output=True, text=True, check=True).stdout
    height = 0
    for page in out.split("<page ")[1 + pages:]:
        top = [float(y) for y in re.findall(r'yMin="([\d.]+)"', page)]
        end = [float(y) for y in re.findall(r'yMax="([\d.]+)"', page)]
        height += max(end) - min(top) if top else 0
    return math.ceil(height / lead)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--pages", type=int, default=1)
    ap.add_argument("--paper", choices=["a4", "letter"], default="a4")
    ap.add_argument("--keep", action="store_true", help="do not change the spacing")
    a = ap.parse_args()
    missing = [t for t in ("pdflatex", "pdftotext", "pdftoppm") if not shutil.which(t)]
    if missing:
        sys.exit("NOT COMPILED: missing " + ", ".join(missing) + ". Install TeX Live and "
                 "poppler-utils, or deliver the .tex and say it was not compiled here.")
    src = a.tex.read_text(encoding="utf-8")
    if not BLOCK.search(src):
        sys.exit("No layout block found: start from assets/cv-template.tex.")
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)
        go = lambda t: build(src, t, a.paper, work)
        fits = lambda r: len(r["pages"]) <= a.pages
        best = go(None if a.keep else 1.0)
        ok = fits(best)
        cut = 0 if ok else lines_over(work, a.pages)
        if ok and not a.keep:
            lo, hi = 0.0, 1.0          # hi always fits
            r = go(0.0)
            if fits(r):
                best, hi = r, 0.0
            else:
                for _ in range(6):
                    mid = (lo + hi) / 2
                    r = go(mid)
                    if fits(r):
                        best, hi = r, mid
                    else:
                        lo = mid
                go(hi)                 # leave the winning PDF on disk
        a.out.mkdir(parents=True, exist_ok=True)
        stem = a.out / a.tex.stem
        Path(f"{stem}.pdf").write_bytes((work / "cv.pdf").read_bytes())
        Path(f"{stem}.tex").write_text(best["tex"], encoding="utf-8")
        Path(f"{stem}.txt").write_text(best["text"], encoding="utf-8")
        subprocess.run(["pdftoppm", "-r", "110", "-png", *(["-singlefile"] if ok and a.pages == 1 else []),
                        f"{stem}.pdf", str(stem)], check=True)
    v = best["v"]
    print(f"pages: {len(best['pages'])} | font {v['font']:.1f}pt | margins {v['margin']:.1f}mm")
    for w in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", best["log"]):
        if float(w) > 2:
            print(f"warning: a line runs {w}pt past the margin")
    if ok:
        print("FITS")
        return 0
    over = [l for p in best["pages"][a.pages:] for l in p if l.strip()]
    if a.keep:
        print(f"NO ROOM at the current spacing: cut about {cut} printed lines, or ask.")
        return 2
    print(f"TOO LONG at the tightest readable layout: cut about {cut} printed lines.")
    print("Spilled text starts:", over[0].strip()[:90] if over else "")
    return 2


if __name__ == "__main__":
    sys.exit(main())
