# Manuscript directory

This directory contains five theorem-specific workspaces, a separate mathematical-verification workspace, and one output-only master-manuscript directory. The exact editable .text files are canonical; PDFs are generated reading copies and must match their corresponding source.

## Required directory layout

```text
manuscripts/
├── Theorem-I/      Manuscript_Theorem_I.text / .pdf / Supporting/
├── Theorem-II/     Manuscript_Theorem_II.text / .pdf / Supporting/
├── Theorem-III/    Manuscript_Theorem_III.text / .pdf / Supporting/
├── Theorem-IV/     Manuscript_Theorem_IV.text / .pdf / Supporting/
├── Theorem-V/      Manuscript_Theorem_V.text / .pdf / Supporting/
├── Mathematical-Verification/\n│   ├── test_sabnam_formulas.py\n│   ├── NUMERICAL_VERIFICATION_RESULTS.md\n│   └── README.md\n└── MASTER-MANUSCRIPT/
    ├── Master_Manuscript_All_Five_Theorems.text
    └── Master_Manuscript_All_Five_Theorems.pdf
```

## Current file status

| Workspace | Canonical text | PDF reading copy | Supporting material |
|---|---|---|---|
| Theorem-I | Present; draft 1 | Present; rebuilt and visually inspected in run 48273918125 | Proof audit and prior-art register |
| Theorem-II | Present; draft 1 | Present; rebuilt and visually inspected in run 48273918125 | Proof audit and prior-art register |
| Theorem-III | Present; draft 1 | Present; rebuilt and visually inspected in run 48273918125 | Proof audit and prior-art register |
| Theorem-IV | Present; draft 1 | Present; rebuilt and visually inspected in run 48273918125 | Gate audit and prior-art register |
| Theorem-V | Present; draft 1 | Present; rebuilt and visually inspected in run 48273918125 | V0–V6 audit and prior-art register |
| MASTER-MANUSCRIPT | Present; consolidated all-five text | Present; rebuilt and visually inspected in run 48273918125 | No supporting files permitted |

The corrected production run 48273918125 compiled all six PDFs and passed 29 typesetting regression tests. A separate Python numerical-verification workflow passed in run 48291995029 (run 8; expanded seven-group verification); its code and results are documented in the Mathematical-Verification workspace and master manuscript Appendix C. Theorem I equation-led prose is now separated from display math; numbered headings populate the contents pages without automatic renumbering; the master PDF uses one detailed generated contents list. The 178-page set received a contact-sheet scan and targeted full-size inspection.

## PDF production

The Alpha-only PDF workflow is [Build SABNAM manuscript PDFs](../.github/workflows/build-manuscript-pdfs.yml). The separate numerical workflow is [Verify SABNAM mathematics](../.github/workflows/verify-sabnam-mathematics.yml). It runs the regression suite, converts the six canonical text files with Pandoc + XeLaTeX, uploads the six PDFs, and commits generated PDFs directly to Alpha. It uses A4 pages, 11 pt Latin Modern text/math fonts, and 25 mm margins.

The typesetting adapter is presentation-only. It must not alter mathematical statements, proof steps, signs, indices, hypotheses, or theorem scope. It promotes manual section headings into PDF table-of-contents entries without renumbering them and must not convert a sentence beginning with an equation into one long display formula.

## Rules

1. Exact author name: **Md Safarujjaman**.
2. Each theorem folder owns that theorem's manuscript and all supporting material specific to it.
3. Every theorem manuscript must be self-contained: definitions, hypotheses, precise statement, proof, references, limitations, and verification status.
4. The master manuscript integrates all five results and preserves their original numbering, assumptions, dependencies, and scope.
5. Do not overstate pairwise, conditional, open, refuted, supporting, novelty, priority, peer-review, or external-verification claims.
6. Plain text is the canonical source. Every PDF must be generated from and checked against its matching text.
7. MASTER-MANUSCRIPT is output-only: it may contain only the master .text and .pdf files. Numerical verification code and logs live in the sibling Mathematical-Verification directory, not inside MASTER-MANUSCRIPT.
8. No Zenodo deposit, DOI creation, GitHub release, tag, or external submission without explicit author approval.
9. Rights: **AssayFlux Licencing Terms — All Rights Reserved**.

## Controlling documents

- [Manuscript cross-document consistency audit](../research/MANUSCRIPT_CROSS_DOCUMENT_CONSISTENCY_AUDIT_2026-12-09.md)
- [Whole-series audit and publication control](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md)
- [Six-manuscript production plan](../paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md)
- [Repository status board](../STATUS_BOARD.md)
- [Mathematical typesetting standard](../MATHEMATICAL_TYPESETTING_STANDARD.md)

PDF generation and visual review do not certify theorem proof correctness, novelty, peer review, or publication readiness.
