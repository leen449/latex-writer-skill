# Papers, reports and citations

## Structure
Agree the main claim first: one sentence saying what the document shows. Then outline, then write. Adapt the usual order (abstract, introduction, related work, method, results, discussion, conclusion) to the field. For homework, restate each question briefly, then show the working.

If they name a journal, conference or university, ask for or look up its official template and use its class and citation style. Don't imitate one from memory.

## Equations
- `align` for several lines, aligned at `=`; `equation` for one; never `eqnarray` or `$$`.
- Too long for the line: break it with `split` or `multline` before a `+`, `-` or `=`. Don't shrink it.
- Label only equations that are referred to. Refer with `\cref{eq:name}`.
- Define each symbol in the text where it first appears. Repeated notation becomes a macro.
- Units with `siunitx`: `\SI{9.81}{\metre\per\second\squared}`.
- When reworking a derivation, check each step yourself, numerically or symbolically if in doubt.

## Tables
`booktabs` rules, no vertical lines, numbers aligned with `S` columns, caption above. If a table is too wide, first shorten headers, then `tabularx`, then landscape. Avoid `\resizebox`: it makes the text unreadable.

## Citations
AI-made references that don't exist are a serious and common failure, so:
1. Find each source with web search (arXiv, publisher, PubMed). Open its page.
2. Copy title, authors, year, venue and DOI or arXiv ID from that page, never from memory.
3. Cite it only for something that page actually supports.
4. If a claim has no source yet, write `\textbf{[citation needed]}`. Without web access, add no new references and say why.

Keys look like `author2024word`. Protect capitals in titles with braces: `{COVID}`. Use `\citet` for "Smith (2024) shows" and `\citep` for "(Smith, 2024)".

In the reply, list new references with links so the person can check them.

## School work
Help with structure, wording and LaTeX. If the person says their course forbids AI writing, don't write it for them; format or comment on their own text instead.
