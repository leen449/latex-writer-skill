#!/usr/bin/env python3
"""Compile a LaTeX document and report problems in plain words.

  python check.py main.tex -o out [--engine pdflatex|xelatex|lualatex] [--zip]

Works on a temporary copy; the source folder is not changed. Shell escape is off.
Writes out/<name>.pdf, page images (first 12 pages) and, with --zip, an Overleaf zip.
Exit codes: 0 clean, 2 compiled with warnings, 1 failed.
"""
import argparse, re, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path

JUNK = {".aux", ".log", ".out", ".toc", ".fls", ".fdb_latexmk", ".gz", ".blg", ".bbl",
        ".bcf", ".lof", ".lot", ".nav", ".snm", ".vrb"}
SOURCES = {".tex", ".bib", ".cls", ".sty", ".bst", ".png", ".jpg", ".jpeg", ".pdf",
           ".eps", ".csv", ".dat", ".txt"}
HINTS = [("Undefined control sequence", "a command is misspelled or its package is not loaded"),
         ("Missing $ inserted", "maths outside $...$, or an unescaped _ or ^ in text"),
         ("Misplaced alignment tab", "an unescaped & in text; write \\&"),
         ("Extra alignment tab", "a table or align row has too many &"),
         ("Runaway argument", "a missing closing brace }"),
         ("ended by \\end", "a \\begin and \\end do not match"),
         ("not found", "a class, package or file is not available here"),
         ("Unicode character", "a character pdfLaTeX cannot print; use XeLaTeX or a LaTeX command"),
         ("cannot-use-pdftex", "this file needs XeLaTeX")]

ERR = r"^(?:! .*|\S+?\.\w+:\d+: .*)$"


def used_files(files, root, work, stem):
    """Keep only what LaTeX or BibTeX opened, so a zip never picks up unrelated files."""
    seen = set()
    fls, fdb = work / f"{stem}.fls", work / f"{stem}.fdb_latexmk"
    if fls.exists():
        seen |= set(re.findall(r"^INPUT (.+)$", fls.read_text(errors="replace"), re.M))
    if fdb.exists():                   # also lists .bib and .bst files
        seen |= set(re.findall(r'^\s+"([^"]+)"', fdb.read_text(errors="replace"), re.M))
    seen = {(work / s).resolve() for s in seen}
    return [p for p in files if (work / p.relative_to(root)).resolve() in seen]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--engine", choices=["pdflatex", "xelatex", "lualatex"])
    ap.add_argument("--zip", action="store_true")
    a = ap.parse_args()
    missing = [t for t in ("latexmk", "pdftoppm", "pdfinfo") if not shutil.which(t)]
    if missing:
        sys.exit("NOT COMPILED: missing " + ", ".join(missing) + ". Install TeX Live and "
                 "poppler-utils, or deliver the .tex and say it was not compiled here.")
    root, name, stem = a.tex.resolve().parent, a.tex.name, a.tex.stem
    out = a.out.resolve()
    src = a.tex.read_text(encoding="utf-8", errors="replace")
    code = re.sub(r"(?<!\\)%.*", "", src)
    engine = a.engine
    if not engine:
        m = re.search(r"%\s*!TeX\s+program\s*=\s*(\w+)", src, re.I)
        if m and m[1].lower() in ("pdflatex", "xelatex", "lualatex"):
            engine = m[1].lower()
        else:
            engine = "xelatex" if re.search(r"\{[^}]*(fontspec|polyglossia)[^}]*\}", code) else "pdflatex"
    # A document that pulls in no other file is compiled and zipped alone.
    multi = re.search(r"\\(input|include|includegraphics|bibliography|addbibresource|subfile|import)\b", code)
    files = [a.tex.resolve()]
    if multi:
        files = [p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in SOURCES
                 and out not in p.parents and not any(x.startswith(".") for x in p.relative_to(root).parts)
                 and p != root / f"{stem}.pdf"]
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)
        for p in files:
            q = work / p.relative_to(root)
            q.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, q)
        mode = {"pdflatex": "-pdf", "xelatex": "-pdfxe", "lualatex": "-pdflua"}[engine]
        try:
            r = subprocess.run(["latexmk", "-norc", mode, "-interaction=nonstopmode", "-halt-on-error",
                                "-file-line-error", "-no-shell-escape", name], cwd=work,
                               capture_output=True, text=True, errors="replace", timeout=240)
        except subprocess.TimeoutExpired:
            sys.exit("FAILED: compiling took over 4 minutes (often an endless loop in a macro).")
        logf = work / f"{stem}.log"
        log = logf.read_text(errors="replace") if logf.exists() else r.stdout
        print("engine:", engine)
        pdf = work / f"{stem}.pdf"
        errs = [m for m in re.finditer(ERR, log, re.M)]
        if errs or not pdf.exists():
            # Run once more without stopping, so every error is listed at once.
            try:
                subprocess.run([engine, "-interaction=nonstopmode", "-file-line-error",
                                "-no-shell-escape", name], cwd=work, capture_output=True, timeout=60)
                full = logf.read_text(errors="replace")
                more = list(re.finditer(ERR, full, re.M))
                if len(more) >= len(errs):
                    log, errs = full, more
            except (subprocess.TimeoutExpired, OSError):
                pass
            errs = [m for m in errs if "==> Fatal" not in m[0]]
            print(f"FAILED: {len(errs)} error(s). Fix from the top; later ones can be echoes.")
            for m in errs[:10]:
                chunk = log[m.start():m.start() + 330]
                print(" ", "\n    ".join(chunk.splitlines()[:4]))
                hint = next((h for k, h in HINTS if k in chunk.split("\n\n")[0]), None)
                if hint:
                    print("    -> likely cause:", hint)
            if not errs:
                print(r.stdout[-900:])
            return 1
        out.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(pdf, out / f"{stem}.pdf")
        flat = log.replace("\n", "")   # TeX wraps log lines at 79 characters
        warn = []
        for kind in ("Citation", "Reference"):
            keys = sorted(set(re.findall(kind + r" [`']([^']+)' on page", flat)))
            if keys:
                warn.append(f"undefined {kind.lower()}: " + ", ".join(keys))
        if "multiply defined" in log:
            warn.append("duplicate \\label: " + ", ".join(sorted(set(re.findall(r"Label [`']([^']+)' multiply", flat)))))
        for w, where in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)([^\n]*)", log):
            if float(w) > 3:
                warn.append(f"content runs {w}pt past the margin{where}")
        miss = sorted(set(re.findall(r"Missing character: There is no (\S+)", log)))
        if miss:
            warn.append("characters missing from the font: " + " ".join(miss[:15]))
        blg = work / f"{stem}.blg"
        if blg.exists():
            warn += ["bibliography: " + l for l in re.findall(r"^(?:Warning--|I couldn't|I found no).*", blg.read_text(errors="replace"), re.M)]
        subprocess.run(["pdftoppm", "-r", "90", "-l", "12", "-png", str(pdf), str(out / stem)], check=True)
        pages = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout)
        print("pages:", pages[1] if pages else "?")
        if a.zip:
            pack = [p for p in used_files(files, root, work, stem) if p.suffix not in JUNK]
            if a.tex.resolve() not in pack:
                pack.insert(0, a.tex.resolve())
            with zipfile.ZipFile(out / f"{stem}_overleaf.zip", "w", zipfile.ZIP_DEFLATED) as z:
                for p in pack:
                    z.write(p, p.relative_to(root))
            print("zipped:", ", ".join(str(p.relative_to(root)) for p in pack))
        print("CLEAN" if not warn else "COMPILED, please check:")
        for w in warn:
            print("  -", w)
        return 2 if warn else 0


if __name__ == "__main__":
    sys.exit(main())
