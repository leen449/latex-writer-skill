# Arabic documents

- Needs **LuaLaTeX**. In Overleaf the person must choose LuaLaTeX in the project's compiler menu ; tell them, because pdfLaTeX fails.
- If the compile stops at `luatexbase.sty` or the Amiri font is missing, install them once: `apt-get update && apt-get install -y --no-install-recommends texlive-luatex fonts-hosny-amiri`. If that is blocked, deliver the `.tex` and say it was not compiled here.
- Start from `assets/arabic-template.tex`. It uses the Amiri font when installed and FreeSerif otherwise, so the preview here can look different from Overleaf. Say so.
- Arabic is the main language and runs right to left. `bidi=basic` places short English words correctly without markup. Wrap longer English, phone numbers and emails in `\foreignlanguage{english}{...}`; for whole paragraphs use `\begin{otherlanguage}{english}`.
- Maths stays left to right in `$...$` and needs no wrapping.
- Don't use italics or letter-spacing in Arabic; both break the script.
- An existing document that uses `polyglossia` with XeLaTeX is fine on Overleaf; keep it. It may not compile here, because it needs `bidi.sty`; say so if that happens.
- Look at the image: letters joined, bullets on the right, punctuation on the correct side, numbers and phone numbers in the right order.
