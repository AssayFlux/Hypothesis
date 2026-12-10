# Post-merge publication verification addendum — 10 December 2026

**Repository:** `AssayFlux/Hypothesis`  
**Branch:** `Alpha`  
**Verified source revision:** `be70b7767d842fee8f4dbccf34ff595cca92781d`  
**Supersedes:** stale PDF-build statements in the earlier `DEEP_REPOSITORY_AUDIT_REGISTER_2026-12-10.md`.

## Confirmed source and workflow state

- The post-merge repair commits, including the display-math delimiter repairs in `mathematics/FOUNDATIONS_AND_CONVENTIONS.md`, are ancestors of the verified Alpha merge revision.
- The manuscript PDF workflow checks out the pull-request head on PR runs and the triggering commit on push runs. It has read-only repository permissions and uploads generated PDFs as an artifact; it does not commit or push generated binaries.
- The verification workflow uses the same PR-head/push-commit checkout rule. Its theorem-specific jobs are explicitly labelled regression suites, not proofs.

## Successful CI at the verified revision

- Verification run: [48474138961](https://github.com/AssayFlux/Hypothesis/actions/runs/48474138961) — successful. The core regression job and all 11 matrix regression jobs completed successfully.
- Typesetting run: [48474139017](https://github.com/AssayFlux/Hypothesis/actions/runs/48474139017) — successful. Unit tests, all manuscript builds, and artifact upload completed successfully.
- Artifact: `sabnam-typeset-pdfs`, ID `16366034968`, SHA-256 `d52606bdf0c917eeff2b5a6e79baa428e230f18d048bb6ea52ed9389621c28be`. The archive contains 12 PDFs: ten individual theorem manuscripts, the I–VI master, and the I–X Vancouver thesis.

## PDF inspection performed

The artifact was downloaded and unpacked. PDF metadata and page text were checked for all 12 files:

| Document | Pages |
|---|---:|
| Theorem I | 13 |
| Theorem II | 13 |
| Theorem III | 13 |
| Theorem IV | 23 |
| Theorem V | 32 |
| Theorem VI | 9 |
| Theorem VII | 6 |
| Theorem VIII | 6 |
| Theorem IX | 7 |
| Theorem X | 5 |
| Master manuscript (I–VI) | 107 |
| Vancouver thesis (I–X) | 143 |
| **Total** | **377** |

All 12 files report A4 page size. Page-by-page text extraction found no empty pages or pages consisting only of running headers/page numbers. The formerly defective master page 16 was rendered and visually inspected: the theorem statement now follows the theorem heading on the same page, and the proof heading and opening proof text are present below it. The prior orphan-heading defect is therefore closed for this artifact.

This is a targeted PDF inspection, not a complete visual inspection of every page, figure, equation glyph, line break, or reference. The 377 pages have not all been manually examined. PDF text extraction also cannot establish mathematical correctness.

## Remaining gates — not certified complete

1. Complete per-file and per-line review of the entire repository inventory.
2. Independent specialist review of the Theorem III–V path-space, relative genericity, tie-stopping, connector, Serre-fibration, and weak-equivalence arguments.
3. Full adversarial proof review of Theorem VI's synchronized hybrid-(J_1) theorem.
4. Primary-source verification of every bibliography record and citation/crosswalk entry.
5. Exhaustive prior-art and priority assessment; the targeted search recorded elsewhere is not exhaustive.
6. Specimen-specific physical calibration and validation for Theorems VII–IX. No specimen data or experiment is claimed.
7. Full visual inspection of all PDF pages and SVG figures after source freeze.

**Disposition:** Source corrections are merged; current CI passes; all 12 current PDFs have been rebuilt; the previously identified orphaned master heading is visually corrected. The repository-wide audit, independent mathematical review, exhaustive novelty review, physical calibration, and complete visual publication review remain open. No global “all clear” is issued.
