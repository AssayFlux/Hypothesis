# SABNAM Mathematical Typesetting Standard

**Applies to:** every mathematical document in AssayFlux/Hypothesis, including theorem manuscripts, the master manuscript, proof ledgers, research audits, plans, status documents, READMEs, and appendices.

**Canonical branch:** Alpha  
**Author:** Md Safarujjaman  
**Rights:** AssayFlux Licencing Terms — All Rights Reserved

## 1. Purpose

Mathematical content must be typeset as mathematics, not left as ambiguous ASCII-like prose or approximated with visually similar characters. The standard covers GitHub-readable source and print/PDF output.

## 2. Source notation

Use standard LaTeX math delimiters consistently:

- Inline mathematics: $...$ or \(...\).
- Display mathematics: $$...$$ or \[...\].
- Aligned derivations: \begin{aligned} ... \end{aligned} inside display math.
- Matrices and cases: use the appropriate pmatrix, bmatrix, or cases environment.

Prefer \(...\) and \[...\] in canonical manuscripts where delimiter ambiguity is possible. Use one display equation per logical derivation step; align equalities with aligned rather than repeated spaces.

## 3. Mathematical typography

Use semantic LaTeX commands:

- Sets and spaces: \mathbb{R}, \mathbb{S}, \mathrm{SO}(3), \mathrm{SE}(3).
- Greek letters: \alpha, \beta, \rho, \Delta, and the relevant indexed forms.
- Operators: \operatorname{conv}, \operatorname{argmin}, \ker, \Im, \Re.
- Relations: \in, \subseteq, \cong, \simeq, \Longrightarrow.
- Norms: \lVert x \rVert; absolute values: \lvert x \rvert.
- Integrals: write the differential explicitly, e.g. \int_a^b f(t)\,\mathrm{d}t.

Do not change signs, indices, domains, quantifiers, hypotheses, or equation content during a typography-only edit.

## 4. Theorem and proof structure

Use consistent labelled environments or clearly marked headings for definitions, assumptions, lemmas, propositions, theorems, corollaries, proofs, remarks, and examples. Every theorem must retain its exact scope and hypotheses. A proof-ending mark is typographical only; it is not evidence that a proof audit passed.

## 5. PDF production

The ten theorem manuscript PDFs are generated from their corresponding .text sources using Pandoc and XeLaTeX. The build also produces the complete all-ten-theorem master PDF and the integrated ten-result Vancouver thesis PDF. The reader enables raw_tex, tex_math_dollars, and tex_math_single_backslash; the last extension is required because the canonical manuscripts use bracketed and parenthesized TeX math delimiters.

The build pins Latin Modern OpenType files: lmroman10-regular and its bold/italic variants under the TeX Live Latin Modern font directory, and latinmodern-math under the corresponding math-font directory. The page layout is A4, 11 pt body text, and 25 mm margins.

The presentation adapter is deliberately bounded. It converts only recognizable legacy equations and inline mathematical fragments; it protects code, Markdown links, filenames, and existing TeX. It must not turn a sentence beginning with an equation into one long display formula. Ambiguous or unusual notation must be written explicitly in the canonical .text source and reviewed against the mathematical argument.

Plain numbered section titles are promoted to Markdown headings for the generated PDF table of contents. Their existing manual numbering is retained; automatic section renumbering is disabled to avoid duplicate or spurious prefixes such as 0.1. The generated PDF must have a useful table of contents, consistent hierarchy, readable page numbers, and no empty contents page.

Required PDF qualities:

- Latin Modern text and mathematics fonts (or a documented equivalent).
- Proper fractions, radicals, Greek letters, subscripts, superscripts, delimiters, matrices, and aligned equations.
- Readable theorem/proof hierarchy, margins, line spacing, and page numbering.
- No clipped equations, missing glyphs, raw TeX commands, or accidental code-style rendering of mathematics.
- Rebuild every affected PDF whenever a canonical manuscript source or typesetting adapter changes.

## 6. Repository-wide Markdown rule

Mathematical expressions in Markdown documents must use the source notation in Section 2. Convert in stages; do not apply blind global substitutions. Every conversion must preserve mathematical meaning and be checked in context.

Code, shell commands, literal filenames, and quoted source snippets remain literal and must not be converted into equations.

## 7. Review checklist

Before committing a mathematical-document change on Alpha:

1. Check delimiters and math environments are balanced.
2. Check every symbol against the canonical definitions and conventions.
3. Compare each converted equation with the pre-conversion source.
4. Check inline and display math in GitHub Markdown.
5. Rebuild affected PDFs and inspect the table of contents, representative pages, equations, figures, links, and page breaks.
6. Record mathematical-content changes separately from typography-only changes.
7. Update the relevant README and STATUS_BOARD.md when document status changes.

## 8. Preservation rule

Typesetting is not proof verification. A visually improved manuscript is not thereby mathematically correct, novel, peer-reviewed, or publication-ready. Typography-only changes must not upgrade theorem status or novelty claims.

© 2026 Md Safarujjaman. All rights reserved.
