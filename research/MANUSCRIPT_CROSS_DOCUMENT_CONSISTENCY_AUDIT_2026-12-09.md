> **Historical checkpoint notice:** this audit's file-status table records the state before the six-PDF production workflow completed. Its statements that PDFs had not yet been created are not current. See the addendum below for the later production and current correction status.

# SABNAM manuscript cross-document consistency audit

**Date:** 9 December 2026  
**Author:** Md Safarujjaman  
**Branch:** Alpha  
**Disposition:** Internal editorial/structural consistency pass completed for the five individual text drafts and the consolidated master draft. This is not independent mathematical peer review.

## 1. Files inspected

- manuscripts/Theorem-I/Manuscript_Theorem_I.text
- manuscripts/Theorem-II/Manuscript_Theorem_II.text
- manuscripts/Theorem-III/Manuscript_Theorem_III.text
- manuscripts/Theorem-IV/Manuscript_Theorem_IV.text
- manuscripts/Theorem-V/Manuscript_Theorem_V.text
- manuscripts/MASTER-MANUSCRIPT/Master_Manuscript_All_Five_Theorems.text

All five theorem texts contain the exact author line and an explicit end marker. The master text includes the five complete theorem chapters, a dependency map, and global scope controls.

## 2. Consistency checks

| Check | Result |
|---|---|
| Author name | All use exactly “Md Safarujjaman” |
| Rights statement | All state “AssayFlux Licencing Terms — All Rights Reserved” |
| Theorem numbering | I–V preserved |
| Geometric body | Same convex hull of two perpendicular equal-radius circles |
| Support convention | Lower support function; Delta<0 selects C1, Delta>0 selects C2, Delta=0 selects segment |
| Tie geometry | q·d=0 and segment length sqrt(3)r consistently stated |
| Point-mode law | Active-point no-slip only; support-normal spin is allowed |
| Segment-mode law | Both endpoint constraints; angular velocity parallel to segment |
| Tie-time rule | Instantaneous segment compatibility at isolated and interval ties |
| Theorem III scope | Explicit winding-1/winding-3 pair only |
| Theorem IV scope | Finite-schedule globally C1 path space, exact complete SE(3) endpoints, uniform C0 topology |
| Theorem IV conclusion | Exactly two components conditional on nonemptiness |
| Theorem V conclusion | Weak homotopy equivalence to Omega SO(3); nonempty fibres; Serre only |
| Model distinction | Hybrid support-contact model is not classical simultaneous two-contact rolling |
| Novelty language | No unsupported “first” or priority claims |
| Master directory | Contains only the master text file; no supporting files |

## 3. Theorem dependency map checked

- I supplies support-face and tie geometry used throughout.
- II derives the segment-stratum flow and its one-cycle kinematics from the tie geometry.
- III constructs one pairwise homotopy using point-mode translation correction.
- IV proves the complete path-component classification at its declared scope; Theorem III's pairwise example lies within that class.
- V uses the same path class as IV, proves local endpoint steering and a Serre endpoint fibration, then obtains the weak homotopy type. V5 also discharges IV's nonemptiness condition for endpoint pairs in the model.

The master manuscript preserves this dependency order and does not reclassify Theorem III as a universal theorem.

## 4. Editorial items still open

1. Mathematical line-by-line adversarial re-audit of every displayed equation and every proof dependency, especially Theorem IV Gates 5.2–5.6 and Theorem V V3–V6.
2. Independent specialist review. Internal audits are not external verification.
3. Exhaustive novelty and priority search, including MathSciNet/zbMATH, citation chains, theses/dissertations, non-English sources, and specialist feedback.
4. Reconcile all theorem-specific notation and equation numbering into a common style without changing any proof.
5. Validate all bibliographic metadata against publisher or DOI records.
6. Produce each PDF from its exact text counterpart and verify page breaks, symbols, equations, and text fidelity.
7. Run a final master-versus-individual comparison after all edits.

## 5. File status

- Five individual text manuscripts: draft 1 created.
- Master text manuscript: draft 1 created.
- Five individual PDFs: not yet created.
- Master PDF: not yet created.
- Professor review package: not yet assembled.
- Zenodo deposit/DOI/release/submission: not authorized.

## 6. Important publication boundary

The current files are mathematically structured drafts, not publication-certified papers. “Internally proved” describes the state of the repository's proof work only. It does not mean peer-reviewed, independently verified, novel, accepted, or ready for deposit.


## Addendum — later PDF production and current correction pass

The subsequent Alpha-only workflow run 48251003580 generated all six PDF counterparts (159 pages in that build) and passed 26 regression tests. The PDF artifacts were committed to Alpha. A later whole-repository inspection confirmed A4 page size and embedded Latin Modern fonts, but also found residual presentation defects not caught by the earlier regression suite:

1. Theorem I contained two prose lines beginning with equations; the adapter treated each entire line as display mathematics, swallowing explanatory words into math italics.
2. Theorem I and II had empty generated contents pages because their numbered section titles were not Markdown headings.
3. The PDFs for Theorems III–V and the master contained spurious 0.1 / 0.1.1 TOC prefixes because Pandoc automatic section numbering was layered over manual numbering already present in the sources.
4. The master manuscript reproduces the theorem-specific sources; Theorems I–IV were found as exact source copies. Theorem V uses link-formatting differences in its integrated copy; its theorem content and scope must remain synchronized.

The adapter, regression suite, Theorem I source and master copy have been corrected on Alpha. A replacement six-PDF build and visual reinspection are required before the new PDFs are accepted. None of these presentation corrections changes theorem mathematics or proof status. Independent specialist review and exhaustive novelty/priority review remain open.
