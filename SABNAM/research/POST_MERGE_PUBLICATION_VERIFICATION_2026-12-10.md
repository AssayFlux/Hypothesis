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

**Disposition at the verified revision:** the 12-PDF build and targeted inspection described above apply to source revision `be70b7767d842fee8f4dbccf34ff595cca92781d` only. Subsequent source edits have made that artifact stale for the changed manuscripts. See §6 below. No global “all clear” is issued.


## 6. Subsequent source-review corrections and rebuild state — 10 December 2026, 13:32 IST

The line-by-line source review continued after the verified revision in §1 and made further changes to the manuscript sources. A GitHub compare from `be70b7767d842fee8f4dbccf34ff595cca92781d` to `80bde8c6f0deac544ba3831672ea9473ca6382d7` confirms source changes in Theorems I–V, the I–VI master, and the I–X thesis. Therefore the artifact in §2 is no longer the current-source build for those seven PDFs. Theorem VI–X individual manuscript text sources were not changed in that comparison.

The most important mathematical correction in this tranche was the Theorem IV Gate 5.1 boundary tie-stopping map. The former normalized product-integral map did not generally fix the tie times, so its zero derivative could occur at the wrong parameter values after composition. It has been replaced in the controlling lemma, Theorem IV source, master, and thesis by the piecewise-cubic smoothstep map that fixes every tie time and has zero derivative there. A regression test checks the formula across all four text copies and tests fixed knots, zero derivatives and strict monotonicity numerically.

The theorem-by-theorem verification workflow passed at source SHA `80bde8c6f0deac544ba3831672ea9473ca6382d7`, run [48557295312](https://github.com/AssayFlux/Hypothesis/actions/runs/48557295312). All 12 jobs succeeded. The core suite reports 67 tests passed, including the new Gate 5.1 regression. These are encoded regression checks, not independent proof certification.

A fresh 12-PDF build for that source SHA is run [48557295408](https://github.com/AssayFlux/Hypothesis/actions/runs/48557295408). At the time of this addendum it is queued and has not completed. The earlier 12-PDF artifact must not be presented as current for Theorems I–V, the master, or the thesis. Full-resolution inspection of every page and figure remains open even after the new build completes.

## 7. Remaining gates

- Full semantic line-by-line review of all repository files is still incomplete.
- Independent specialist review of the proof arguments remains open.
- Source-by-source primary bibliography verification and exhaustive novelty/priority assessment remain open.
- Specimen-specific experimental validation and coefficient calibration for Theorems VII–IX require external physical work; no experiments are claimed.
- Full-resolution inspection of all PDF pages and SVG figures remains open.
- No publication-ready certification or global “all clear” is issued.
