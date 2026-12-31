# Photos, diagrams and plots

## From a photo to LaTeX
1. Look closely, and zoom in on dense parts by cropping.
2. Transcribe what is there, symbol by symbol. Easily confused: `1 l I`, `0 O o`, `v \nu`, `u \mu`, `w \omega`, `x \times`, `\epsilon \in`, primes and stray marks, sub/superscripts.
3. Compile and compare the picture with the photo.
4. List anything you weren't sure of. If the maths itself looks wrong, keep what was written and point it out.

## Diagrams (TikZ)
- Use styles and relative placement (`right=of a`, from the `positioning` library), not hand-typed coordinates, so that later edits don't break the layout.
- For a sketch, keep the meaning (nodes, links, direction, labels) and tidy the geometry.
- Always look at the image: labels on lines need `fill=white` or `above`; arrows must not cross text.
- Check that it fits: `\linewidth` is about 16 cm on A4 with 2.5 cm margins.

```latex
\begin{tikzpicture}[node distance=12mm, >=stealth,
    box/.style={draw, rounded corners, minimum height=8mm, inner xsep=3mm}]
  \node[box] (a) {Input};
  \node[box, right=of a] (b) {Model};
  \draw[->] (a) -- node[above, font=\small] {$x$} (b);
\end{tikzpicture}
```

## Plots
`pgfplots` with `\pgfplotsset{compat=1.18}`. Put small data inside the file. Label axes with units. Only plot data the person gave or a formula; label example data as example data.

Circuits: `circuitikz`. Chemistry: `mhchem`, `chemfig`. Trees: `forest`.
