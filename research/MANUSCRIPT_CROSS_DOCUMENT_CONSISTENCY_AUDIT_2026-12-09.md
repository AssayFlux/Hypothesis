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

The adapter, regression suite, Theorem I source and master copy were corrected on Alpha. The replacement run 48273918125 passed 29 tests and rebuilt all six PDFs (178 pages total). The master hand-written contents list was removed so the generated TOC is the single detailed contents source. Contact sheets covered all 178 pages and targeted full-size checks verified the corrected Theorem I passages and master contents/body transition. No theorem mathematics or proof status changed. Independent specialist review and exhaustive novelty/priority review remain open.


## Final production verification — run 48273918125

- Six PDFs rebuilt and committed on Alpha; page counts: I 11, II 11, III 13, IV 22, V 31, master 90 (178 total).
- 29 regression tests passed.
- Artifact: 16267883550; Alpha PDF commit: 713550d9510e47acad62fa0c4b67c2dd0c437e75.
- A4 page size and embedded Latin Modern text/math fonts verified. No missing glyph, overfull box, or underfull box warnings. No empty/near-empty text pages found.
- Theorem I/II contents pages are populated; manually numbered sections are not automatically renumbered; master has a single generated contents list.
- This verifies document production and presentation, not mathematical proof correctness or novelty.


## Figure-integrated Alpha production verification — 9 December 2026

The figure-integration correction has now passed its first complete Alpha build. Workflow [48302050214](https://github.com/AssayFlux/Hypothesis/actions/runs/48302050214) completed successfully on source commit `d39bd196a74bd83aa00ef3d7cb7858dda952cb63`; the workflow-generated PDF commit is `e156a287ec18510f4a3e8012fe0b6da5f8df228f`. The run passed **32 typesetting tests**, converted the five SVG figures, built all six canonical manuscript PDFs, uploaded artifact `16283402601` (1,110,412 bytes), and committed the six manuscript PDFs directly to Alpha. Build log sizes: I 79,554 B; II 78,611 B; III 96,049 B; IV 137,593 B; V 184,248 B; master 472,793 B.

The artifact upload originally matched eleven PDFs because the recursive glob also included five temporary vector-PDF figure conversions. The build workflow is being narrowed to upload exactly the six canonical manuscript PDFs. A figure-only edit also did not previously trigger the build; the workflow is being amended to watch `manuscripts/figures/*.svg`, with regression tests for both behaviours.

**Verification boundary:** this run proves successful conversion, typesetting, upload, and Alpha commit. The newly figure-integrated PDFs have not yet received a fresh visual page-by-page inspection in this audit. Do not infer that visual review occurred from the artifact's existence. The previous 178/184-page contact-sheet reviews apply to earlier PDF revisions, not this figure-integrated build.


## Bibliography reconciliation update — 9 December 2026

The five theorem-specific numbered reference lists are now mapped to the central `paper/references.bib` by `paper/theorem_bibliography_crosswalk.json`. The audit found three previously unmapped items: Bäsel (2018), Bäsel–Dirnböck (2015, arXiv:1503.07399), and Borisov–Mamaev–Bizyaev (2013). Their BibTeX entries have been added. The central bibliography now has 36 entries; the crosswalk maps 39 theorem-reference positions across I–V. A new standard-library regression test checks unique BibTeX keys, contiguous numbered lists, and existence of every mapped key.

The three additions were checked against the journal's primary PDF/catalogue, the arXiv record, and the Russian Journal of Nonlinear Dynamics publisher record. This closes the missing-key and theorem-list mapping defect, **not** the full bibliographic audit: all 36 records still require field-by-field publisher/DOI verification, and every claim still requires a substantive source-support review. The first CI run (48303335259) correctly failed because the test expected an unnumbered REFERENCES heading, while the manuscripts use numbered headings. The test has been corrected to parse the actual numbered heading; the corrected regression is pending a fresh Alpha run.


## Theorem VI cross-document addendum — 9 December 2026

The active series now has six theorem-specific source manuscripts plus the integrated master. Theorem VI formalizes synchronized hybrid J1 convergence for the finite mode alphabet \(M=\{P_1,P_2,S\}\), the local constancy of the reduced mode itinerary, the dwell-time compactness criterion, and the parity–itinerary necessary invariant obtained by combining its itinerary result with Theorem IV parity. The general itinerary mechanism is prior art in Broucke–Arapostathis (2002); no novelty claim is made for it. The central bibliography now has 40 unique entries, and the crosswalk maps 44 theorem-reference positions. Six theorem-specific figures are integrated into all seven manuscript sources. This addendum supersedes the earlier five-theorem scope of this consistency audit.


## 10 December 2026 — superseding audit-branch update

This 9 December cross-document audit is a historical checkpoint, not the current complete document inventory. The active deep-audit branch is `audit/deep-math-sync-2026-12`, tracked in [draft PR #4](https://github.com/AssayFlux/Hypothesis/pull/4). The current source set includes ten individual theorem manuscripts, the six-theorem core master, and the ten-theorem Vancouver thesis. Corrections include Theorem I radius factors, Theorem II prose/math delimiters, Theorem IV's V3-based zero-target translation correction, the dedication, bibliography duplicate-field cleanup, thesis delimiters, and PR-safe build/verification workflows. The latest theorem regressions passed; the current PDF rebuild and visual inspection remain pending. The audit register is `research/DEEP_REPOSITORY_AUDIT_REGISTER_2026-12-10.md`.

## Theorem I–II numerical-verification addendum — 9 December 2026

The near-tie support-margin bound in Theorem I and the quaternion-lift convention in Theorem II now have separate Python regression scripts. Alpha workflow run 48310635128 passed all checks; artifact 16287528419 stores the scripts and JSON results. The analytic proof remains authoritative, and the quaternion script is a reference regression rather than a production orbit integrator.
