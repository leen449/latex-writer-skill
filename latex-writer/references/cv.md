
# CVs and resumes

A long CV becomes one good page through two separate jobs: **editing** (choosing what earns space, your judgment) and **fitting** (font, margins, spacing, done by `scripts/fit.py`). Edit first. Shrinking type to hide an editing problem gives a page nobody reads, so the script refuses to go below 10pt text or 12.7mm margins.

## 1. Read and ask

Read the whole CV. If none was given, ask for it, or for the person's roles, education and skills. Ask at most one question: which job or field is this for? If they gave a job ad or don't answer, go ahead, aiming at their most recent line of work.

**Word file.** Don't rely on a plain text export: pandoc, for one, drops the name when it uses Word's Title style, and drops headers and footers, where people put contact details, licences and notice periods. Convert it to PDF (`soffice --headless --convert-to pdf`), look at the pages, and read the text with `pdftotext -layout`. Check that the name, contact line, headers, footers and tables all came through.

**Photo or scan.** Read it by eye and zoom in on phone numbers, emails, dates and figures. Never guess an unclear character: mark it `[TODO: unclear]` and ask, listing each one. If part of the page is cut off, say so.

If the CV is for academia, medicine, a grant or a government form, or the person has 15+ years of relevant work, say that two pages or more may be expected and offer it (`--pages 2`). Follow their choice.

## 2. Choose what stays

Rank every item by how much it helps for the target job, then recent over old, then measurable over vague. Typical budget for one page:

| Part | Space |
|---|---|
| Profile | 2-3 lines, or none |
| Latest or most relevant role | 4-5 bullets |
| Earlier roles | 2-3 bullets, then 1, then just a title line |
| Education | 1-2 lines per degree; drop school if there is a degree |
| Skills | 2-4 grouped lines |
| Other | only what supports the target job |

Usual cuts: "references available on request", duties the job title already implies, repeated points across jobs, soft-skill lists, old short courses, full postal address. Merge overlapping bullets. Aim for bullets of one line, two at most: verb, what, result.

**Facts stay the person's own.** Never add or improve a number, title, date, tool or result. A bullet with no measurable result stays without one; you can ask them for the figure afterwards. Don't hide an employment gap by removing a job silently: keep the title line. Keep licences, legally required details and language levels.

**Key terms stay too.** Follow "Shortening text" in `SKILL.md`: list the CV's key terms before cutting and search for each one afterwards. If the bullet holding a term goes, move the term to Skills or another bullet it truthfully belongs to, or report it as dropped.

Match a job ad's wording only where the person really has that skill.

**Short CVs.** If there is little to say, leave the space empty; don't pad it. Ask up to three questions that could bring out real content (projects, volunteering, what they did day to day) and offer to add the answers.

## 3. Write the LaTeX

Copy `assets/cv-template.tex` to the working directory with a useful name (`Sara_Ahmed_CV.tex`) and fill it in with its own commands (`\cvheader`, `\job`, `\skill`, `itemize`). Rename, reorder or remove sections freely. Leave the layout block alone; the script rewrites it.

Escape `& % $ # _` in text. Write date ranges with `--`. Keep the single column: applicant tracking systems read it in the right order. No icons, skill bars or photo, unless the person asks for a photo.

The template and the auto-fit script are for Latin-script languages. For an Arabic CV, start from `assets/arabic-template.tex`, adjust font size and margins by hand (stay at 11pt or more for Arabic), and check the page count with `check.py`.

## 4. Fit

```bash
python <skill>/scripts/fit.py NAME.tex -o out --paper a4   # letter for the US and Canada
```

- **FITS**: it already picked the roomiest layout that fits.
- **TOO LONG ... cut about N lines**: remove or shorten N lines using the ranking above, then run it again. Bullets whose second line holds only a word or two are the cheapest wins.
- **Lots of empty space at the bottom**: restore the best items you cut.

### Adding to a finished CV

A normal run would make room by tightening the whole page. When adding to a CV that is already laid out, hold the spacing instead:

```bash
python <skill>/scripts/fit.py NAME.tex -o out --keep   # NAME.tex is the last fitted version
```

- **FITS**: done, and the page looks the same as before.
- **NO ROOM ... cut about N lines**: don't drop `--keep` to force it. Suggest what to cut, weakest first by the ranking above, with the lines each frees, and let the person choose. Only refit the spacing if they ask for that.

If the CV is their own design and not this template, use `check.py`, compare the page count and the image with the original, and leave their margins, font size and gaps alone.

If `pdflatex` is missing, install TeX Live if possible. Otherwise give the person the `.tex` and say it was not compiled; it works on Overleaf.

## 5. Check

Look at the PNG: nothing clipped, dates aligned, no lonely words, page well filled. Read the `.txt`: it is roughly what a tracking system sees, so name, contact, dates and order must be right. Compare every number, date and employer against the original.

## 6. Deliver

Send the PDF and the `.tex`. In the reply, list briefly what was cut or merged, so the person can ask for something back, name any key term that was dropped, and flag any bullet where a real figure would make it stronger. For changes, edit the fitted `.tex`: use `--keep` when adding, and a normal fit after larger cuts.
