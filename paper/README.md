# Research paper

G. D. Partin (2026), *Quantitative Lorentz Bounds for Free Waves on a Reciprocal C19 Cubic Lattice*, version 1.0. [Zenodo paper DOI: 10.5281/zenodo.25642121](https://doi.org/10.5281/zenodo.25642121).

- [PDF](c19_lorentz_bounds.pdf) | [Editable LaTeX source](c19_lorentz_bounds.tex). Both files are byte-identical to Zenodo (PDF MD5 `f3e831362877b7e562739534ba657c4a`; TeX MD5 `9d797153b0420d2ba1df2fca71999266`).
- Article license: [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/), applying to the paper and its manuscript source, not the repository's separately licensed Lean implementations. Attribution: G. D. Partin.
- Reviewed Lean source pin: `94c3efda9308da76dadab1518737b65802139dff`; see the [verified LeanPool project](https://github.com/LeanPool/lean-pool/blob/main/LeanPool/projects/c19-free-wave-lorentz.yaml) and [initial PR 1325](https://github.com/LeanPool/lean-pool/pull/1325).
- Scope: bounded free-wave frame comparison and finite-spacing diagnostics. Not exact ordinary Lorentz invariance, empirical evidence, or general interacting covariance.

Build the paper with two passes of `pdflatex -interaction=nonstopmode -halt-on-error c19_lorentz_bounds.tex` from this directory.
