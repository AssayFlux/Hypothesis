# Manuscript directory

This directory is organized into **five theorem-specific workspaces** and one **master-manuscript output directory**.

## Required directory layout

```text
manuscripts/
├── Theorem-I/
│   ├── Manuscript_Theorem_I.text
│   ├── Manuscript_Theorem_I.pdf
│   └── Supporting/ (proof audits, references, calculations, figures)
├── Theorem-II/
│   ├── Manuscript_Theorem_II.text
│   ├── Manuscript_Theorem_II.pdf
│   └── Supporting/ (theorem-specific materials)
├── Theorem-III/
│   ├── Manuscript_Theorem_III.text
│   ├── Manuscript_Theorem_III.pdf
│   └── Supporting/ (theorem-specific materials)
├── Theorem-IV/
│   ├── Manuscript_Theorem_IV.text
│   ├── Manuscript_Theorem_IV.pdf
│   └── Supporting/ (theorem-specific materials)
├── Theorem-V/
│   ├── Manuscript_Theorem_V.text
│   ├── Manuscript_Theorem_V.pdf
│   └── Supporting/ (theorem-specific materials)
└── MASTER-MANUSCRIPT/
    ├── Master_Manuscript_All_Five_Theorems.text
    └── Master_Manuscript_All_Five_Theorems.pdf
```

## Current file status

| Workspace | Text manuscript | PDF | Supporting material |
|---|---|---|---|
| Theorem-I | <badge color="success">Draft 1 created</badge> | Build workflow configured; run pending | Audit summary and prior-art register created |
| Theorem-II | <badge color="success">Draft 1 created</badge> | Build workflow configured; run pending | Audit summary and prior-art register created |
| Theorem-III | <badge color="success">Draft 1 created</badge> | Build workflow configured; run pending | Audit summary and prior-art register created |
| Theorem-IV | <badge color="success">Draft 1 created</badge> | Build workflow configured; run pending | Gate audit summary and prior-art register created |
| Theorem-V | <badge color="success">Draft 1 created</badge> | Build workflow configured; run pending | V0–V6 audit summary and prior-art register created |
| MASTER-MANUSCRIPT | <badge color="success">Draft 1 created</badge> | Build workflow configured; run pending | **No supporting files permitted** |

The `MASTER-MANUSCRIPT/` directory currently contains only `Master_Manuscript_All_Five_Theorems.text`. The PDF build workflow is configured to add its matching PDF and the five theorem PDFs in their own directories. The workflow has not yet run; no supporting files will be placed in the master directory.

## PDF build

The workflow [Build SABNAM manuscript PDFs](../.github/workflows/build-manuscript-pdfs.yml) generates all six PDFs directly from the canonical `.text` files and commits each PDF beside its source. It can be started from GitHub **Actions → Build SABNAM manuscript PDFs → Run workflow → Alpha**. The workflow must complete successfully before the PDF files are marked present.

## Rules

1. Exact author name: **Md Safarujjaman**.
2. Each theorem folder owns that theorem's manuscript and all supporting material specific to it.
3. Every theorem manuscript must be self-contained: definitions, hypotheses, precise statement, proof, references, limitations, and verification status.
4. The master manuscript integrates all five results and preserves their original numbering, exact assumptions, dependencies, and scope.
5. Do not overstate pairwise, conditional, open, refuted, supporting, novelty, priority, peer-review, or external-verification claims.
6. Plain text is the canonical source. Each PDF must be generated from and checked against its corresponding audited text.
7. **MASTER-MANUSCRIPT is output-only:** it may contain only `Master_Manuscript_All_Five_Theorems.text` and `Master_Manuscript_All_Five_Theorems.pdf`. No README, audit notes, references as separate files, figures, or other support files belong there.
8. No Zenodo deposit, DOI creation, GitHub release, tag, or external submission without explicit author approval.
9. Rights: **AssayFlux Licencing Terms — All Rights Reserved**.

## Theorem workspaces

- [Theorem I](Theorem-I/README.md) — first text draft and supporting audit created.
- [Theorem IV](Theorem-IV/README.md)
- [Theorem V](Theorem-V/README.md)

## Controlling documents

- [Manuscript cross-document consistency audit](../research/MANUSCRIPT_CROSS_DOCUMENT_CONSISTENCY_AUDIT_2026-12-09.md)
- [Whole-series deep audit](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md)
- [Six-manuscript production plan](../paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md)
- [Repository status board](../STATUS_BOARD.md)
