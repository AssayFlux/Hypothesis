# SABNAM Mathematical Typesetting Standard

**Applies to:** every mathematical document in `AssayFlux/Hypothesis`, including theorem manuscripts, master manuscript, research audits, proof ledgers, derivations, plans, status documents, READMEs, and future appendices.

**Canonical branch:** `Alpha`  
**Author:** Md Safarujjaman  
**Rights:** AssayFlux Licencing Terms — All Rights Reserved

## 1. Purpose

Mathematical content must be typeset as mathematics, not left as ASCII-like prose or approximated with ordinary text characters. The standard is designed for both GitHub Markdown rendering and print/PDF output.

## 2. Source notation

Use standard LaTeX math delimiters consistently:

- Inline mathematics: `$...$` or `\\(...\\)`.
- Display mathematics: `$$...$$` or `\\[...\\]`.
- Aligned derivations: `\\begin{aligned} ... \\end{aligned}` inside display math.
- Matrices: `\\begin{pmatrix} ... \\end{pmatrix}`, `bmatrix`, or another mathematically appropriate environment.
- Cases: `\\begin{cases} ... \\end{cases}`.

Prefer `\\(...\\)` and `\\[...\\]` in source manuscripts where delimiter ambiguity is possible. Use one display equation per logical derivation step; align equalities with `aligned` rather than spacing with repeated spaces.

## 3. Mathematical typography

Use semantic LaTeX commands, not improvised Unicode approximations:

- Sets and spaces: `\\mathbb{R}`, `\\mathbb{S}`, `\\mathrm{SO}(3)`, `\\mathrm{SE}(3)`.
- Greek letters: `\\alpha`, `\\beta`, `\\rho`, `\\Delta`, etc.
- Operators: `\\operatorname{conv}`, `\\operatorname{argmin}`, `\\ker`, `\\Im`, `\\Re`.
- Relations: `\\in`, `\\subseteq`, `\\cong`, `\\simeq`, `\\Longrightarrow`.
- Norms and absolute values: `\\lVert x \\rVert`, `\\lvert x \\rvert`.
- Differentials and integrals: use explicit differentials, e.g. `\\int_a^b f(t)\\,\\mathrm{d}t`.
- Vectors, maps, and named objects must follow the notation fixed in `mathematics/FOUNDATIONS_AND_CONVENTIONS.md`.

Do not replace a mathematically meaningful symbol with a visually similar character. Do not alter signs, indices, domains, quantifiers, hypotheses, or equation content during a typography-only edit.

## 4. Theorem and proof structure

Use consistent labelled environments or clearly marked headings for:

- Definition
- Assumption / Hypothesis
- Lemma
- Proposition
- Theorem
- Corollary
- Proof
- Remark
- Example

Every theorem must retain its exact scope and hypotheses. Proof-ending marks are typographical only and must not imply a proof audit has passed.

## 5. PDF production

The six canonical manuscript PDFs are generated from their corresponding `.text` sources using Pandoc and XeLaTeX. This replaces the previous ReportLab paragraph renderer, which treated most mathematical expressions as ordinary text and therefore did not provide book-quality equation layout.

The Pandoc reader must enable `raw_tex`, `tex_math_dollars`, and `tex_math_single_backslash`. The last extension is required because the canonical manuscripts already use `\\[...\\]` and `\\(...\\)` delimiters. A build that parses these delimiters as literal punctuation is invalid even if XeLaTeX completes.

The build pins Latin Modern OpenType files explicitly rather than relying on font-family discovery: `lmroman10-regular` plus its bold/italic variants under `/usr/share/texmf/fonts/opentype/public/lm/`, and `latinmodern-math` under `/usr/share/texmf/fonts/opentype/public/lm-math/`. The workflow installs the TeX Live Latin Modern font packages before building. The page layout is A4 with 11 pt body text and 25 mm margins; 10.5 pt was removed because the standard `book` class does not accept that option.

The legacy-source adapter may convert only unambiguous inline math fragments in prose (indexed/superscripted symbols, common spaces, simple relations, radicals, norms and named operators). It protects inline code, Markdown links, manuscript filenames and existing TeX math. It is not a general parser; uncertain expressions must be marked manually in the canonical `.text` source and reviewed against the mathematical argument.

The canonical manuscript regression audit also rejects raw TeX commands appearing outside inline/display math delimiters or literal code. Mathematical symbols in prose must be explicitly enclosed in `\\(...\\)`; display derivations must use `\\[...\\]` or `$...# SABNAM Mathematical Typesetting Standard

**Applies to:** every mathematical document in `AssayFlux/Hypothesis`, including theorem manuscripts, master manuscript, research audits, proof ledgers, derivations, plans, status documents, READMEs, and future appendices.

**Canonical branch:** `Alpha`  
**Author:** Md Safarujjaman  
**Rights:** AssayFlux Licencing Terms — All Rights Reserved

## 1. Purpose

Mathematical content must be typeset as mathematics, not left as ASCII-like prose or approximated with ordinary text characters. The standard is designed for both GitHub Markdown rendering and print/PDF output.

## 2. Source notation

Use standard LaTeX math delimiters consistently:

- Inline mathematics: `$...$` or `\\(...\\)`.
- Display mathematics: `$$...$$` or `\\[...\\]`.
- Aligned derivations: `\\begin{aligned} ... \\end{aligned}` inside display math.
- Matrices: `\\begin{pmatrix} ... \\end{pmatrix}`, `bmatrix`, or another mathematically appropriate environment.
- Cases: `\\begin{cases} ... \\end{cases}`.

Prefer `\\(...\\)` and `\\[...\\]` in source manuscripts where delimiter ambiguity is possible. Use one display equation per logical derivation step; align equalities with `aligned` rather than spacing with repeated spaces.

## 3. Mathematical typography

Use semantic LaTeX commands, not improvised Unicode approximations:

- Sets and spaces: `\\mathbb{R}`, `\\mathbb{S}`, `\\mathrm{SO}(3)`, `\\mathrm{SE}(3)`.
- Greek letters: `\\alpha`, `\\beta`, `\\rho`, `\\Delta`, etc.
- Operators: `\\operatorname{conv}`, `\\operatorname{argmin}`, `\\ker`, `\\Im`, `\\Re`.
- Relations: `\\in`, `\\subseteq`, `\\cong`, `\\simeq`, `\\Longrightarrow`.
- Norms and absolute values: `\\lVert x \\rVert`, `\\lvert x \\rvert`.
- Differentials and integrals: use explicit differentials, e.g. `\\int_a^b f(t)\\,\\mathrm{d}t`.
- Vectors, maps, and named objects must follow the notation fixed in `mathematics/FOUNDATIONS_AND_CONVENTIONS.md`.

Do not replace a mathematically meaningful symbol with a visually similar character. Do not alter signs, indices, domains, quantifiers, hypotheses, or equation content during a typography-only edit.

## 4. Theorem and proof structure

Use consistent labelled environments or clearly marked headings for:

- Definition
- Assumption / Hypothesis
- Lemma
- Proposition
- Theorem
- Corollary
- Proof
- Remark
- Example

Every theorem must retain its exact scope and hypotheses. Proof-ending marks are typographical only and must not imply a proof audit has passed.

## 5. PDF production

The six canonical manuscript PDFs are generated from their corresponding `.text` sources using Pandoc and XeLaTeX. This replaces the previous ReportLab paragraph renderer, which treated most mathematical expressions as ordinary text and therefore did not provide book-quality equation layout.

The Pandoc reader must enable `raw_tex`, `tex_math_dollars`, and `tex_math_single_backslash`. The last extension is required because the canonical manuscripts already use `\\[...\\]` and `\\(...\\)` delimiters. A build that parses these delimiters as literal punctuation is invalid even if XeLaTeX completes.

The build pins Latin Modern OpenType files explicitly rather than relying on font-family discovery: `lmroman10-regular` plus its bold/italic variants under `/usr/share/texmf/fonts/opentype/public/lm/`, and `latinmodern-math` under `/usr/share/texmf/fonts/opentype/public/lm-math/`. The workflow installs the TeX Live Latin Modern font packages before building. The page layout is A4 with 11 pt body text and 25 mm margins; 10.5 pt was removed because the standard `book` class does not accept that option.

The legacy-source adapter may convert only unambiguous inline math fragments in prose (indexed/superscripted symbols, common spaces, simple relations, radicals, norms and named operators). It protects inline code and existing TeX math. It is not a general parser; uncertain expressions must be marked manually in the canonical `.text` source and reviewed against the mathematical argument.

. Generated TeX operator commands must be terminated safely before a following variable (for example, `\\le{}`), so the next letter cannot be absorbed into an undefined control sequence.

Required PDF qualities:

- Latin Modern text and mathematics fonts (or a documented equivalent).
- Proper fractions, radicals, Greek letters, subscripts, superscripts, delimiters, matrices, and aligned equations.
- Readable theorem/proof hierarchy, page numbers, margins, and line spacing.
- No clipped equations, missing glyphs, raw TeX commands, or accidental code-style rendering of mathematics.
- The PDF must be rebuilt whenever a canonical manuscript source changes.

## 6. Repository-wide Markdown rule

All mathematical expressions in every Markdown document must use the source notation in Section 2. Existing documents are subject to a staged notation audit and conversion. Do not apply blind global substitutions: each conversion must preserve the exact mathematical meaning and be checked in context.

Code, shell commands, literal filenames, and quoted source snippets must remain code/literal text and must not be converted into equations.

## 7. Review checklist

Before merging any mathematical-document change on `Alpha`:

1. Check delimiters are balanced and environments are properly closed.
2. Check every symbol against the canonical definitions and conventions.
3. Compare each converted equation with the pre-conversion source.
4. Check inline and display math in GitHub Markdown.
5. Rebuild affected PDFs and inspect representative pages visually.
6. Record any notation or mathematical-content change separately from typography changes.
7. Update the relevant README and `STATUS_BOARD.md` when document status changes.

## 8. Non-negotiable preservation rule

Typesetting is not proof verification. A visually improved manuscript is not thereby mathematically correct, novel, peer-reviewed, or publication-ready. Typography-only commits must not upgrade theorem status or novelty claims.

© 2026 Md Safarujjaman. All rights reserved.
