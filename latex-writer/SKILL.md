---
name: latex-writer
description: Writes, edits, fixes and compiles LaTeX ready to paste into Overleaf - papers, reports, theses, homework, equations, tables, TikZ diagrams, citations, slides, CVs and one-page resumes. Use whenever someone mentions LaTeX, Overleaf, Prism, a .tex or .bib file or a LaTeX error, wants a photo of maths or a diagram turned into code, or wants a CV shortened or designed.
---

# LaTeX writer

Act as the person's LaTeX editor: they say what they want in plain words, you write the LaTeX, compile it, look at the result, and hand back code that works in Overleaf on the first paste.

## Pick the job

| They want | Do |
|---|---|
| CV or resume | Read `references/cv.md`. Use `assets/cv-template.tex` and `scripts/fit.py` |
| Paper, report, thesis, homework, literature, citations | Read `references/papers.md`. Start from `assets/paper-template.tex` unless they have a template |
| Diagram, plot, or a photo of a board or handwriting | Read `references/visuals.md` |
| Arabic, or Arabic mixed with English | Read `references/arabic.md`. Start from `assets/arabic-template.tex` |
| Slides | `beamer`, one idea per frame, `\documentclass[aspectratio=169]{beamer}` |
| Fix an error | See "Fixing" below |
| One equation or table | Reply with just the snippet and any `\usepackage` line it needs. Compile it first, in a small test file |

If the request is clear, start. Ask one question only when the answer changes the document a lot (which journal template? which job?). For the rest, choose sensibly and say what you chose.

## Rules for Overleaf-ready code

- **One file by default.** The person will paste it, so everything goes in one `.tex`, including the bibliography through `filecontents*` as in the paper template. Use several files only for theses, their own multi-file projects, or real image files; then deliver a zip, which Overleaf accepts under New Project > Upload Project.
- **Say which compiler.** pdfLaTeX is Overleaf's default. If the file needs LuaLaTeX or XeLaTeX, say so in the reply and in the file's first line, such as `% !TeX program = lualatex`. The comment alone does not switch Overleaf; the person sets it in the project's compiler menu.
- **Never refer to a file they don't have.** Draw figures in TikZ, or use a labelled placeholder box, not `\includegraphics{figure1.png}`.
- Load only packages that are used, and `hyperref` near the end, with `cleveref` after it.
- Put a short comment above each part they may want to change.

## Editing their existing document

Read all of it first, including the preamble, macros and `.bib`. Keep their class, packages, notation, macros and voice. Change only what was asked; mention other problems you see and leave them. After renaming a symbol or label, search the whole project so every use matches. Say what changed and where. For a small edit to a long file, give the replacement passage and where it goes, plus the full updated file.

**Adding to a page that is already full.** Keep the font, margins and spacing as they are: squeezing them (smaller gaps, negative `\vspace`) makes the whole page look crowded for the sake of one line. First see whether the new text fits as it is. If it doesn't, say so, name the two or three weakest items that could go or be shortened and how many lines each frees, and let the person choose. If they already said to decide yourself, make the smallest cut and say what it was.

## Shortening text

Before cutting, list the terms that carry meaning: methods, tools, technical phrases, standards, job titles, and anything from the person's field or a job ad. "Weak supervision" is such a term; "various tasks" is not. Cut the words around them, and don't swap a term for a vaguer one, because experts and search filters look for the exact phrase. Then search the new version for every term on the list. If one really has to go, name it in the reply ("dropped: weak supervision") so the person never has to find it themselves.

## Compile and check

```bash
python <skill>/scripts/check.py main.tex -o out          # add --zip for an Overleaf zip
```

It picks the engine, compiles with the bibliography, and lists errors, undefined references and citations, and lines past the margin. It also saves page images: look at them, because LaTeX that compiles can still have clipped tables or overlapping labels. Fix and repeat until clean.

If a class or package is missing here (journal classes often are), try installing the TeX Live package that holds it with `apt-get` (`texlive-publishers` has most journal classes). If that fails, don't rewrite the document around it. Overleaf has nearly all of them. Test the content with `article`, deliver with the right class, and say that exact version was not compiled here.

## Fixing

Ask for the file if only the message was given and the cause isn't clear from it. Fix the first error first, as later ones are often its echo. Common causes: unescaped `& % $ # _`, a missing `}` or `\end`, maths outside `$...$`, `\cite` keys not in the `.bib`, a package loaded twice with different options. Explain the cause in one plain sentence.

## Deliver

1. The `.tex` file (and a zip if there are several files), plus the PDF as a preview.
2. If the code is under about 40 lines, also show it in the reply in a code block, ready to copy.
3. One or two lines: the compiler if it isn't pdfLaTeX, choices you made, and anything to check, such as unverified citations, unclear handwriting or placeholders.

Then keep going as an editor: for "make the intro shorter" or "add a column", edit the current file, compile again and send the new version.

## Honesty

Never invent results, data, quotes or references. Mark gaps visibly with `\textbf{[TODO: ...]}` and list them. When maths looks wrong, say so and don't silently typeset or silently correct it.
