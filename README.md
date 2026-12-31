<div align="center">

# LaTeX Writer: a skill for Claude

Tell Claude what you want in plain words and get LaTeX you can paste into Overleaf.

[![Licence: MIT](https://img.shields.io/badge/Licence-MIT-yellow.svg)](LICENSE)

<img src="examples/cv.png" alt="One-page CV made with the skill" width="420">

</div>

## Table of contents

- [What it does](#what-it-does)
- [Install](#install)
- [Try it](#try-it)
- [Paste into Overleaf](#paste-into-overleaf)
- [Use the scripts alone](#use-the-scripts-alone)
- [Limits](#limits)
- [Licence](#licence)

## What it does

- **CVs and resumes:** cuts a long CV to one page without inventing facts or going below 10pt text
- **Adding to a full CV:** keeps your spacing and suggests what to cut
- **Key terms:** Claude is told to keep them when shortening, or say what was dropped
- **Papers, reports and homework:** equations, tables and citations in a single file
- **Citations:** Claude is told to look up every source online before adding it
- **Photos to LaTeX:** handwriting, whiteboards and sketches become equations or TikZ diagrams
- **Fixing errors:** lists every error in a file with its likely cause
- **Arabic documents**, including Arabic mixed with English and maths

## Install

**Claude app:** download [`dist/latex-writer.zip`](dist/latex-writer.zip) and upload it as a skill. The menus change from time to time, so follow [Claude's own guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Code execution must be on.

**Claude Code:** copy the `latex-writer` folder into `~/.claude/skills/`.

To compile and check documents, the skill needs Python 3, TeX Live with `latexmk`, and `poppler-utils`. On Debian or Ubuntu:

```bash
sudo apt-get install texlive-latex-extra texlive-science texlive-fonts-recommended texlive-luatex lmodern latexmk poppler-utils fonts-hosny-amiri
```

Without them, Claude can still write the `.tex`, but can't check it first.

## Try it

- "Make my CV one page for this job" (attach the CV and the job ad)
- "Write a 3-page report on solar energy with real references"
- "Turn this photo into LaTeX"
- "Fix this Overleaf error" (paste the error and the code)
- "Make the intro shorter and add a table"

## Paste into Overleaf

1. Create a blank project.
2. Replace everything in `main.tex` with the code Claude gives you.
3. Press Recompile. For Arabic, first set the compiler to LuaLaTeX.

The [`examples`](examples) folder has a paper, a CV and a flowchart to try. All people in them are invented.

## Use the scripts alone

```bash
python latex-writer/scripts/check.py paper.tex -o out --zip   # compile, report problems, make an Overleaf zip
python latex-writer/scripts/fit.py cv.tex -o out              # fit a CV made from the template to one page
python latex-writer/scripts/fit.py cv.tex -o out --keep       # after adding text: check it fits without changing the spacing
```

## Limits

- Check every reference, number and date yourself before you send a document.
- One-page fitting works only with the included CV template, and not with Arabic.
- No live shared editing. Use Overleaf for that.

## Licence

[MIT](LICENSE). Independent project, not affiliated with Anthropic or Overleaf.
