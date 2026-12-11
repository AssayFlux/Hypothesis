# Repository deep-audit register — 10 December 2026

**Repository:** `AssayFlux/Hypothesis`  
**Initial audit base:** `Alpha` at `ca9018bb39fedc8392b08cce112524265e1d6056`  
**Current audited branch:** `Alpha` (post-merge; see post-merge verification addendum)  
**Purpose:** Track a file-by-file, line-by-line mathematical, software, bibliographic, and publication audit without representing an incomplete review as complete.

## 1. Audit boundary and inventory

The initial recursive Git tree contained 160 files. The current recursive Git tree on `Alpha` (HEAD `f24f4d6be6866f1122ffe29a37a03b3038e0842a`) contains **162 blobs**, not truncated: 100 Markdown, 19 Python, 12 PDF, 12 text manuscript, 12 SVG, 2 BibTeX, 2 YAML workflow, 1 JSON, 1 gitignore, and 1 licence file.

This register is an interim control document. It does **not** certify that all 163 current files or every line have been reviewed. Binary PDFs and vector figures require separate rendered/visual inspection; source text review alone is not PDF verification.

The master manuscript intentionally covers Theorems I–VI. The Vancouver thesis intentionally covers Theorems I–X. Their scopes are distinct and must remain distinct while shared definitions, theorem statements, notation, dependencies, references, and proof-status language are synchronized.

## 2. Changes made on the working branch

1. Added a dedicated, explicit dedication section to the six-theorem master manuscript and formatted it as a real heading.
2. Rewrote the Vancouver thesis dedication and the root `DEDICATION.md` in a more personal but restrained register.
3. The three dedications honour Sabnam Sultana's kindness, care, artistry, intelligence, simplicity, and nursing vocation. They preserve the distinction between personal tribute and authorship/endorsement. The root dedication explicitly says SABNAM is carried alongside the formulae and proofs as a dedication, not as a mathematical variable. Mathematical responsibility remains with Md Safarujjaman.
4. Repaired two pairs of bare `[` / `]` display-math delimiters in the thesis common-framework section to `\\[` / `\\]`.
5. Added regression checks for the root, thesis, and master dedications; the thesis bare display-math delimiters; and Theorem I's radius-scaled degenerate values. Strengthened bibliography integrity tests to reject duplicate BibTeX fields.
6. Corrected the omitted radius factor in Theorem I's two zero-projection cases: `m_2(q)=-r|c|` and `m_1(q)=-r|a|`. The theorem source, six-theorem master, and ten-theorem thesis now carry the same corrected expressions. Added a cross-document regression assertion for these formulas.
7. Repaired a malformed display-math block in Theorem II that enclosed explanatory prose (`From ... one has`) as if it were an equation; synchronized the prose correction across Theorem II, master, and thesis. The first automated check then caught double-escaped inline delimiters in the prose repair; these have also been corrected to single LaTeX delimiters in all three copies.
8. Scanned all 12 `.text` manuscript sources for balanced display-math and inline-math delimiters; after the thesis repair, the delimiter counts are balanced in every source. This is a static delimiter check, not a rendered-PDF check.
8. Repaired the parameterized Theorem IV endpoint-correction family. The fixed-angle rectangle version had a nonconstant zero-width spin retrace, inconsistent with the asserted connector-only zero-target limit. The controlling Gate 5.6 proof and Gate 3b copies now use a fixed finite concatenation of Theorem V's continuous V3 small-translation loops. Each loop is constant at zero target, so the correction family has the required uniform-C0 zero limit and exact displacement. The theorem IV source, I–VI master, I–X thesis, and controlling gate records were synchronized; a regression guard was added.
9. Removed the duplicate `url` field from the `Collins2005HybridTrajectorySpaces` BibTeX record. The retained URL is the CWI repository record, which identifies Pieter Collins, the 2005 report, title, and report number. This is a metadata/format correction, not a change to the cited mathematical claim.

The two manuscript PDFs have not yet been rebuilt from these source edits. No PDF is represented as current or visually checked as a result of these changes.

## 3. Confirmed source-level findings

### F-01 — theorem test scripts materially under-test theorem claims

**Severity:** High (claim-to-test mismatch; not itself a proof defect).

- `manuscripts/Mathematical-Verification/test_theorem_iii_pairwise.py` (9 lines) samples two quaternion paths, checks unit norm, and checks endpoint signs. It does not construct or verify the stated endpoint-preserving hybrid homotopy.
- `test_theorem_iv_parity.py` (8 lines) checks elementary addition in \\(\\mathbb Z_2\\); it does not test the path-space definition, tie compatibility, or the component-classification proof.
- `test_theorem_v_weak_homotopy.py` (4 lines) checks four hard-coded standard homotopy-group identities; it does not test the local connector, Serre homotopy lifting, or naturality argument.
- `test_theorem_vi_j1_formula.py` delegates to six small unit tests of reduced itinerary labels, a piecewise-linear time change, and simple dwell-time arithmetic. These are useful regressions, not a proof of the synchronized hybrid (J_1) theorem.

**Required correction:** Keep analytical proof dossiers authoritative. Rename or describe these scripts as narrowly scoped regression/smoke checks; add executable checks for concrete formulas and invariants where feasible; never report their PASS status as proof of a theorem.

**Action taken:** The Theorem III regression now samples the explicit based quaternion homotopy on a finite parameter grid and checks unit norm and fixed boundary data. The Theorem IV and V scripts now state in their output that they are only Z2 arithmetic and standard homotopy-group bookkeeping smoke tests. The Theorem VI unit-test module now explicitly labels its checks as finite regressions for reduced itinerary, switch matching and dwell-count formulas, not proof of the hybrid-J1 theorem. The CI matrix label has been changed from “independent theorem formula suites” to “theorem-specific regression suites (not proofs).”

### F-02 — verification workflows do not run automatically on the audit branch or pull requests

**Severity:** High (review/CI coverage gap).

- `.github/workflows/verify-sabnam-mathematics.yml`, lines 4–13, triggers on pushes to `Alpha` and manual dispatch only.
- `.github/workflows/build-manuscript-pdfs.yml`, lines 3–12, likewise triggers only on pushes to `Alpha` and manual dispatch.
- The typesetting workflow checks out `Alpha` explicitly (lines 25–29) and commits generated PDFs directly to `Alpha` (lines 62–92).

**Required correction:** Design a safe pull-request workflow that checks out the PR merge/head revision, runs verification and typesetting, and uploads PDFs as artifacts without pushing generated files to `Alpha`. Keep any publication commit as a separate, explicitly guarded push-to-Alpha job. Do not merely add a `pull_request` trigger while retaining the current hard-coded checkout and push behaviour.

**Action taken:** Both workflows now trigger on pull requests to Alpha and check out the PR head. The verification workflow includes proof dossiers, bibliography/crosswalk, tests, master manuscript, Vancouver thesis, and root dedication paths. The PDF workflow is read-only and artifact-only; it no longer commits or pushes generated binaries. A subsequent source review caught and corrected the second hard-coded Alpha checkout in the core regression job.

### F-03 — duplicate BibTeX field

**Severity:** Medium (bibliographic data hygiene).

- `paper/references.bib`, entry `Collins2005HybridTrajectorySpaces`, previously had two `url` fields (former lines 33–34). The record is now reduced to one canonical CWI repository URL on the audit branch.
- The CWI repository record confirms the author, title, year, report series, and report number. The full entry and all other bibliography records still require field-by-field source verification.

### F-04 — missing radius factor in Theorem I's degenerate support values (fixed on branch)

**Severity:** Medium (dimensional consistency; comparisons were unaffected).

In the zero-projection proof cases, the source stated `m_2(q)=-|c|` and `m_1(q)=-|a|` even though the body radius is `r>0` and the preceding support-minimum formulas scale linearly with `r`. The correct values are `m_2(q)=-r|c|` when `rho_1=0` and `m_1(q)=-r|a|` when `rho_2=0`. The missing positive factor did not change which circle was active, but it was dimensionally inconsistent. The correction is synchronized across Theorem I, the master, and the thesis, and a regression test now checks all three copies.

### F-11 — missing radius factor in Theorem I's general support minima (fixed on branch)

**Severity:** High (incorrect general-radius formula; theorem statement and proof used the correct scaling later).

The geometric-model section stated `m_1=-y/2-A` and `m_2=y/2-B` for a body of arbitrary radius `r>0`. The correct expressions are `m_1=-r(y/2+A)` and `m_2=r(y/2-B)`. The omission is not harmless for arbitrary `r`; it conflicts with the declared body geometry and the later theorem statement. The same section also equated the unnormalized difference `m_1-m_2` with `B-A-y`; this has been corrected to the explicitly normalized discriminator `Delta=(m_1-m_2)/r=B-A-y`. Both corrections are synchronized across the individual Theorem I source, six-theorem master, and ten-theorem thesis. A regression test now checks the exact formulas and normalized discriminator in all three copies.

### F-05 — thesis had malformed display-math delimiters (fixed on branch)

**Severity:** Medium (typesetting/source correctness).

The thesis common-framework section contained two display equations delimited by lines consisting only of bare `[` and `]` (original source lines 65–72). The typesetting adapter recognizes `\\[` and `\\]`, not bare square-bracket lines. Those four delimiters have been repaired in the thesis source. A regression test now rejects bare bracket-only lines. The PDF must still be rebuilt and visually checked to verify the rendered result.

### F-06 — mathematical proof review must remain separate from regression status

**Severity:** Critical publication-control rule.

The reviewed proof records explicitly limit their conclusions to the declared finite-schedule, globally (C^1), exact-endpoint, uniform-(C^0) path class. In particular:
- V5 claims a Serre fibration, not a Hurewicz fibration.
- V6 derives the weak-equivalence conclusion from the V5 Serre property and the base homotopy equivalence.
- Theorem IV depends on the Gate 2 reduction, Gate 3a/3b translation results, Gates 5.1–5.6, and Theorem V's nonemptiness result.
- Infinite-switch/Zeno schedules, mode-labelled hybrid (J_1) classification, force/friction-selected dynamics, and other stated exclusions remain outside these conclusions.

These are internal proof claims. Independent specialist review, exhaustive novelty/priority assessment, and specimen-specific physical calibration remain separate gates. This register does not certify the proof chain as independently verified.

### F-07 — fixed-angle zero-width correction loop (repaired on branch)

**Severity:** High (parametric continuity / exact-boundary gluing).

The earlier Gate 5.6 text used fixed spin angles \\(\\delta\\) and \\(-\\delta\\) while sending only the tilt widths to zero. At zero width, each rectangle still traces a nonconstant spin-and-retrace path. The claimed zero-target limit \\(\\widetilde\\gamma*\\widetilde\\gamma^{-1}\\) therefore did not follow from that fixed-angle family. The related Gate 3b parameterized claim had the same issue.

The correction now uses a fixed finite number of copies of Theorem V Gate V3's uniform small-translation loop \\(L(R_*,v/N)\\). V3 is continuous in the target and \\(L(R_*,0)\\) is the constant path. Compactness of the correction-vector family supplies one subdivision count valid for all parameters; translation equivariance makes the displacements add exactly. The resulting correction has exact displacement and a continuous constant zero-target limit. The fix is synchronized across Gate 3b, Gate 5.6, Theorem IV, the master, and the thesis. This is an internal repair; the corrected proof still requires independent specialist review.

### F-08 — theorem IV genericity argument remains a priority adversarial-review target

**Severity:** High (unresolved mathematical review item; no counterexample established here).

The Gate 5.2–5.3 dossier invokes relative smoothing, relative transversality, and parametric transversality to obtain a controlled tie-zero set and Morse projection. The subsequent Gates 5.4–5.6 rely on the resulting finite simple/fold event structure and exact boundary collars. The full relative perturbation argument, compactness/finite-critical-point justification, collar compatibility, and regularity needed by the tie-stopping construction require a specialist line-by-line check. This is a review target, not a declaration that the theorem is false.

## 4. Core files reviewed in this pass

The initial deep pass has examined the full source text or substantial line-ranged sections of:
- `mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md`
- `mathematics/THEOREM_SERIES.md`
- `research/CLAIM_AND_PROOF_REGISTER.md`
- `research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md`
- `manuscripts/MASTER-MANUSCRIPT/Master_Manuscript_All_Ten_Theorems.text`
- `manuscripts/Vancouver Style Thesis Paper/Thesis/Thesis_Paper.text`
- `manuscripts/Theorem-II/Manuscript_Theorem_II.text`
- `manuscripts/Theorem-III/Manuscript_Theorem_III.text`
- `manuscripts/Theorem-VI/Manuscript_Theorem_VI.text`
- `manuscripts/Theorem-VII/Manuscript_Theorem_VII.text`
- `manuscripts/Theorem-VIII/Manuscript_Theorem_VIII.text`
- `manuscripts/Theorem-IX/Manuscript_Theorem_IX.text`
- `manuscripts/Theorem-X/Manuscript_Theorem_X.text`
- `research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md`
- `research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md`
- `research/theorem/THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md`
- `research/theorem/THEOREM_IV_GATE_5_1_BOUNDARY_TIE_STOPPING_LEMMA_2026-12-09.md`
- `research/theorem/THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md`
- `research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md`
- `research/theorem/THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md`
- `research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md`
- `research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md`
- `research/theorem/THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md`
- `research/theorem/THEOREM_VIII_ROLLING_RESISTANCE_THERMAL_CLOSURE_2026-12-09.md`
- `research/theorem/THEOREM_IX_DENSITY_INERTIA_INTERMEDIATE_AXIS_CLOSURE_2026-12-09.md`
- `research/theorem/THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md`
- `research/FINAL_REMAINING_GATES_AUDIT_2026-12-10.md`
- `research/MANUSCRIPT_CROSS_DOCUMENT_CONSISTENCY_AUDIT_2026-12-09.md`
- the two GitHub Actions workflows, the typesetting adapter, the theorem regression scripts, selected physical-model regression scripts, `tests/test_vancouver_thesis.py`, `tests/test_bibliography_integrity.py`, `paper/references.bib`, `paper/theorem_bibliography_crosswalk.json`, and root `DEDICATION.md`.

This list records reviewed inputs, not completed review of all files in those directories. The current pass has also examined the Theorem III tie-stopping/translation-correction construction, the Theorem IV Gates 2 and 5 chain, Theorem V's local steering and Serre-fibration argument, Theorem VI's synchronized J1 criterion, and the principal derivations in Theorems VII–X. No counterexample was identified in the inspected VII–X algebraic closures; this is not independent specialist certification.

## 5. Cross-document status reconciliation

The current pass found stale planning/status language in `mathematics/THEOREM_SERIES.md` (VII–IX incorrectly called open extensions and X a proof target), the README (no audit branch/PR acknowledged), and `paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md` (historical five-theorem filenames, PDF counts, and Alpha-only workflow description). These documents have been corrected on the audit branch. Historical five-/seven-PDF records are retained as historical checkpoints and explicitly distinguished from the current 12-PDF target. `STATUS_BOARD.md` now records the audit branch, PR #4, verification status, and pending PDF/visual gates.

## 6. CI findings from the first pull-request run

The first PR verification run passed the theorem formula matrix but its core regression job checked out `Alpha` rather than the PR head because the second checkout step retained a hard-coded ref. This was corrected so both jobs now check out the PR revision. The first typesetting test run also exposed two inaccurate dedication-test expectations (one hyphenation mismatch and one master-manuscript wording mismatch); those assertions have been aligned with the actual authored dedication. The PR workflows have been retriggered after these corrections. The initial typesetting run did not reach PDF generation because its source-test step failed. Do not treat the earlier core regression success as validation of the PR source: it tested Alpha.

### F-09 — master PDF contained an orphaned section heading (fixed in verified post-merge artifact)

**Severity:** Medium (publication layout).

The first PR artifact built the 107-page master and 143-page Vancouver thesis successfully. Contact-sheet and page-text inspection found that master PDF page 16 contained only the running header/page number and `3. MAIN THEOREM`; the heading was separated from its following theorem statement. The source is not mathematically wrong, but this is unacceptable layout. The source review traced the orphan to a redundant `3. MAIN THEOREM` section label immediately followed by the actual `THEOREM I` title. That duplicate label has been removed from the individual Theorem I source, master and thesis, with a regression assertion preventing its return. The typesetting adapter also loads `needspace` and inserts minimum-space guards before chapter/section/subsection headings. A fresh post-merge build was completed in run [48474139017](https://github.com/AssayFlux/Hypothesis/actions/runs/48474139017). The 107-page master was rebuilt; page 16 was rendered and visually checked. The theorem statement and proof opening now follow the heading on that page. This specific defect is closed for the verified artifact. Full visual inspection of all 377 pages remains open.

### F-10 — repository Markdown link integrity

**Severity:** Low (navigation integrity).

All 99 Markdown files present at the time of the earlier scan were scanned for relative Markdown links. The master manuscript was subsequently expanded and renamed to `Master_Manuscript_All_Ten_Theorems.text`; references and tests were updated. The former six-theorem source and PDF were retired. A repeat scan found no broken relative file or directory links. This check does not validate external URLs or anchor fragments.

**Additional action:** Added a regression test that parses all 12 repository SVG files as XML, including the two supplementary research figures outside `manuscripts/figures/`.

## 7. Remaining audit and synchronization work

1. Build a complete 162-file ledger with per-file status, line ranges reviewed, findings, severity, and disposition.
2. Inspect all ten theorem source manuscripts and every supporting proof/prior-art file against the equation ledger and claim register.
3. Re-derive the central geometry, support discriminator, tie segment, segment-stratum vector field, period/holonomy expressions, hybrid path definitions, and the full III–VI proof dependencies independently.
4. Audit Theorems VII–IX from their constitutive assumptions through equations, inequalities, dimensions, boundary conditions, and physical interpretation. Separate symbolic model verification from specimen-level validation.
5. Audit Theorem X's scale and frame covariance at the level of transformations, units, and invariants.
6. Reconcile every theorem statement, hypothesis, notation, proof status, limitation, and reference between individual sources, the I–VI master, the I–X thesis, the proof ledger, claim register, research index, and status board.
7. Verify every citation and bibliography field against primary publisher, institutional repository, DOI, or arXiv records; reconcile chapter-local Vancouver numbering and the central crosswalk.
8. Review all SVG source files and inspect every rebuilt PDF page after the final source freeze.
9. Run the full unit suite and branch-safe CI. Record exact commit SHA, run IDs, artifacts, logs, and failures.
10. Publish a final audit disposition that distinguishes proven internally, tested numerically, externally reviewed, physically calibrated, novel/priority-assessed, and publication-ready.

## 8. Completion rule

No global “all clear” is permitted until every tracked file has a disposition, every relevant line range has been reviewed, every material finding has been resolved or explicitly accepted as open, the manuscript sources have been reconciled, and fresh PDFs have been rebuilt and visually inspected. Passing tests alone cannot satisfy this rule.


## 9. Superseding post-merge update — 10 December 2026

The PR #4 corrections are merged. The verified source revision for the post-merge CI/PDF runs is `be70b7767d842fee8f4dbccf34ff595cca92781d`. The latest status-board and publication-verification records supersede stale statements in this historical register that described the PR as draft/unmerged or the PDF rebuild as pending.

- Post-merge regression run [48474138961](https://github.com/AssayFlux/Hypothesis/actions/runs/48474138961) passed: one core regression job plus eleven theorem-specific regression jobs. These do not prove the theorems.
- Post-merge PDF run [48474139017](https://github.com/AssayFlux/Hypothesis/actions/runs/48474139017) passed and produced the 12-PDF artifact, 377 A4 pages total.
- The archive was downloaded. All 12 PDFs received metadata and page-text extraction checks; no empty/header-only pages were detected. Master page 16 was rendered and visually inspected; F-09 is closed for this artifact.
- Current repository inventory is 162 blobs, including the post-merge verification record and current status updates. The prior 160-file inventory is historical only.
- Theorem I's general support-minimum scaling issue is tracked separately as F-11. The audit register's historical F-04/F-11 numbering is retained; do not infer that the numbering order is severity order.

### Open gates that cannot be self-certified by repository automation

A source audit and internal derivation can identify defects and strengthen arguments, but cannot substitute for an independent specialist's review, exhaustive scholarly priority search, or physical measurements. Those gates remain open until qualified external review/data exist. No approval, calibration, experiment, peer review, or novelty certification is claimed.


## 8. Current-head reconciliation — 10 December 2026

The recursive tree was re-fetched at the current branch head `480a7dc4dd4ca8effa2f075bfe6a2e6f82ce3bf4`. GitHub returned `truncated=false`, with 162 blobs and the same extension counts recorded above. The previous tree SHA in Section 1 is superseded by this current-head SHA.

A targeted current-head retrieval tranche obtained the complete UTF-8 source for the Theorem III, IV, V and VI canonical manuscript files, the Theorem IV relative-genericity dossier, the Theorem V endpoint-Serre-fibration dossier, the Theorem VI synchronized-hybrid-J1 dossier, the master BibTeX file, bibliography crosswalk, and this register. The canonical manuscript source lengths were 476, 797, 1,059 and 244 lines respectively. This is a targeted source retrieval and scope-consistency pass, **not** a certification that every line in those files—or every line in the 162-file repository—has been independently checked.

The targeted pass reconfirms important scope limits stated in the sources: Theorem III is pairwise rather than a full classification; Theorem IV is a finite-schedule, globally (C^1), uniform-(C^0) path-component result; Theorem V claims a Serre fibration, not a Hurewicz fibration; Theorem VI's parity–itinerary label is necessary, not a complete classification. These are publication-critical qualifications and must not be weakened in abstracts or summaries.

**Still open:** independent specialist review of the proof arguments; source-by-source bibliographic verification; exhaustive prior-art/priority assessment; specimen-specific experimental validation; and rendered visual inspection of every PDF page and figure. Automated tests remain regression evidence, not substitutes for these gates.


## 9. Primary-source verification tranche — 10 December 2026

A first external-source verification tranche checked four bibliography records against publisher or institutional records:

- `KuleshovEtAl2011Oloid`: the journal record confirms title, authors, 2011, volume 7(4), pages 825–835, and DOI 10.20537/nd1104006. Its abstract describes the conventional oloid-on-horizontal-plane no-slip constraints as integrable/essentially holonomic. This is a model distinction that must remain explicit: it is not automatically the same configuration space or hybrid prescribed-control model used in this repository. See https://nd.ics.org.ru/nd1104006/ and https://www.mathnet.ru/eng/nd294.
- `BoarottoLerario2017HorizontalPaths`: the SISSA institutional record confirms authors, title, journal, volume 25, pages 269–301, year 2017 and DOI 10.4310/CAG.2017.v25.n2.a1. Its abstract concerns endpoint maps for affine control systems in a W^{1,p} trajectory topology; it is background precedent, not a direct proof of this repository's finite-schedule hybrid C^1/C^0 claims. See https://math.sissa.it/publication/homotopy-properties-horizontal-path-spaces-and-theorem-serre-subriemannian-geometry/index.html.
- `LawsonKizil2017AdmissiblePaths`: the LSU institutional record confirms authors, title, Journal of Dynamical and Control Systems 23(3), pages 635–654, 2017 and DOI 10.1007/s10883-016-9346-3. See https://repository.lsu.edu/mathematics_pubs/577/.
- `Kern2024SkorokhodTopologies`: the Springer record confirms Julian Kern, *Mathematische Semesterberichte* 71, 1–18 (2024), DOI 10.1007/s00591-023-00353-2. The source title is “Skorokhod topologies”; the BibTeX title includes the explanatory subtitle. See https://link.springer.com/article/10.1007/s00591-023-00353-2.

This is a four-record verification tranche only. The remaining bibliography records, every citation-to-claim mapping, and the completeness of prior-art coverage remain open. The Kuleshov comparison is especially important to the novelty/model-scope audit: any claimed distinction must be made by precise definitions and theorem hypotheses, not by implying that established classical oloid rolling literature does not exist.


## 10. Rendered-PDF visual sweep — 10 December 2026

The previously identified `sabnam-typeset-pdfs` Actions artifact (artifact ID `16366034968`) was downloaded again and unpacked. All 12 PDFs were rendered page-by-page to thumbnail images and assembled into five contact sheets. The sweep covered all 377 pages (master 107; Vancouver thesis 143; ten theorem PDFs 127 combined). At contact-sheet scale, the page sequence, text blocks, equation regions, figure placement, and gross clipping/overflow were visually surveyed. No obvious page-wide clipping, missing-page sequence, or gross layout failure was apparent in this low-resolution sweep.

**This does not close the full visual gate.** Contact-sheet thumbnails are not adequate to certify individual mathematical glyphs, subscripts, equation alignment, small figure labels, hyperlinks, or fine typography. The previously recorded full-size inspection of master page 16 remains the only specific page-level close inspection noted here. All pages requiring equation-heavy or figure-heavy review still need full-resolution inspection. The artifact is also tied to the earlier verified source revision; a final rebuild and inspection must follow source freeze.

## 10. Current-head reconciliation — 10 December 2026, 11:13 IST

The live `Alpha` branch was re-read after the previous visual-sweep note. Its current HEAD is `807a0c7082c133ea5be52df66b6e244e117fe121` (tree `807a0c7082c133ea5be52df66b6e244e117fe121`). The recursive tree response is complete and contains 162 blobs. Extension counts: `{"yml":2,"gitignore":1,"bib":2,"md":100,"[no extension]":1,"pdf":12,"text":12,"py":19,"svg":12,"json":1}`. This supersedes earlier commit pointers in Sections 1 and 9; the 162-file count remains current.

A current-head Actions lookup for push-triggered workflow runs returned no runs for this exact SHA. Therefore previously reported successful CI and PDF artifact remain evidence for the earlier verified source revision only; they are not evidence that this latest HEAD has been tested or typeset. A fresh run on the current head is still required.

### 10.1 Bibliography/crosswalk static integrity check

The current `paper/references.bib` has 40 BibTeX entries and 316 source lines. A static key scan found 0 duplicate entry keys; the theorem crosswalk contains 23 distinct cited keys, with 0 missing keys and 17 bibliography entries not listed by that six-theorem crosswalk. Exact-string duplicate DOI count: 0. These parser-level checks do not verify metadata against publisher records or whether each citation supports its manuscript claim.

Missing crosswalk keys: none.
Bib entries not used by this six-theorem crosswalk: MarigoBicchi2000RollingBodies, LerarioMondino2015HorizontalLoops, GodoyMolinaGrong2014Rolling, Grong2012RollingControl, SobolevEtAl2023Trajectoids, KellyMurray1995GeometricPhase, Montgomery1991RigidBodyPhase, Hall2015LieGroups, LynchPark2017ModernRobotics, Rockafellar1970ConvexAnalysis, Lee2012SmoothManifolds, Huisman2026OloidInertia, LerarioMondino2019HorizontalLoops, CarberyChristWright1999Sublevel, AgrachevBoarottoLerario2017SingularCurves, CaponioJavaloyesMasiello2023RandersKropina, CaponioJavaloyesMasiello2025Corrigendum.

### 10.2 Current targeted source tranche

Current-branch retrieval included the audit register, final remaining-gates audit, equation proof ledger, theorem-series index, claim/proof register, claim-to-prior-art matrix, `paper/references.bib`, `paper/theorem_bibliography_crosswalk.json`, Theorem III–VI manuscript sources, the Theorem IV relative-genericity dossier, and the Theorem VI synchronized-J1 dossier. This confirms access and permits targeted review; it does not convert the historical reviewed-file list into a 162-file line-by-line sign-off. The Theorem IV genericity dossier distinguishes orientation-only gates from later hybrid admissibility, translation lift and exact-endpoint correction. Theorem VI explicitly limits the parity–itinerary map to a necessary invariant, not a classification.

### 10.3 Disposition

- Current recursive inventory: reconciled at 162 blobs.
- Bibliography key/crosswalk static check: performed; counts above.
- Current-head CI/PDF build: not yet run for `807a0c7082c133ea5be52df66b6e244e117fe121`.
- Full file-by-file review, independent specialist sign-off, specimen-specific experiments, exhaustive prior-art search, and full-resolution inspection of all 377 PDF pages: remain open.
## 11. Source-level audit tranche — verification scripts, workflow and typesetting adapter

Reviewed current-HEAD source text for the two Actions workflows; repository citation/governance/author-contribution documents; the numerical-verification README and scripts for Theorems I–X; core tests for bibliography integrity, hybrid-J1 and typesetting; the Vancouver synchronization tests; and `scripts/typeset_manuscripts.py`. This is a targeted source audit tranche, not completion of the 148 readable source files.

### 11.1 Findings and scope controls

- The verification workflow has an explicit `set -euo pipefail` in theorem-matrix scripts, and the test descriptions repeatedly state that finite regressions are not proofs. The theorem III test checks only the displayed S3 orientation homotopy; theorem IV checks Z2 arithmetic only; theorem V hard-codes standard homotopy-group facts; theorem VI delegates to finite J1 regression tests. These limits are consistent with their source comments and should remain visible in publication language.
- Theorem VII's LCP regression enumerates active sets only for dimensions 1–3 and checks complementarity/energy identities for generated SPD matrices. The tie-segment script samples 720 configurations and checks rank, affine velocity and exact first-moment reduction. These are model regressions, not evidence that a physical impact law has been measured or validated.
- Theorem VIII scripts check integral inequalities, an explicitly selected linear thermal ODE, and its chosen coast-down/driven cases. They do not calibrate rolling-resistance or heat-transfer coefficients for a specimen.
- Theorem IX scripts check finite-dimensional mass/inertia variations, a Lyapunov perturbation margin, and a frozen-density torque-free intermediate-axis model. The tests themselves identify no continuous-contact variable-mass experiment; no physical specimen validation follows.
- Theorem X script checks algebraic scale and frame-covariance identities over finite random samples; it is not a proof of the theorem.
- The bibliography unit test validates 40-entry structural metadata, unique keys/fields and crosswalk presence. It does not verify bibliographic metadata against publishers or whether a source supports a particular claim.
- The typesetting adapter has explicit guards for code fences, existing display math and math environments, and its tests cover many legacy conversion cases. It still relies on heuristic regular expressions for inline/formula detection; the complete output must be checked against rendered pages, not inferred from unit tests.
- The workflow path filters and artifact list are explicit. The verification workflow calls the scripts separately; the successful historical run evidence remains tied to its recorded source SHA and must not be silently attributed to a newer HEAD.

### 11.2 No unverified code correction made

No defect was sufficiently established in this tranche to justify a speculative source edit. In particular, finite tests' limited scope is intentional and documented; broadening their claims would be the defect. The current-head build has not been run through Actions, and this connector exposes no workflow-dispatch action, so I cannot trigger a new run from this session.

### 11.3 Remaining source-review count

The current tree contains 148 readable text/source/vector files (Markdown, `.text`, Python, BibTeX, YAML, JSON and SVG) plus 14 PDFs/binary objects. The source audit tranche above covers the specifically retrieved files only. All other readable files remain unreviewed until individually fetched and examined; all 14 PDF objects require rendering and visual inspection rather than line review.
## 12. Cross-document governance/status defect found and corrected

During direct comparison of current `README.md`, `STATUS_BOARD.md`, `GOVERNANCE.md`, and `CONTRIBUTING.md`, README line 61 still stated that PR #4 was a draft, unmerged, and isolated on a noncanonical branch. This contradicted the recorded merge into Alpha and the status-board supersession note. Corrected the stale README paragraph on Alpha in commit `3012f89ecf41966eeee5a7a00d89f79aab231636`; the paragraph now says PR #4 was merged into Alpha. The governance rule prohibiting pull requests remains in force for future work; the historical PR process is not silently treated as a standing exception.

This is a substantive cross-document consistency defect, not a mathematical defect. The correction was verified by fetching the updated README after commit.

## Additional source-level correction — Theorem IV path-space specification (10 December 2026)

A focused source inspection of `research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md` found two documentation defects: (1) the sentence describing Theorem I's support-face classification was duplicated verbatim; and (2) 21 display equations used bare square-bracket lines rather than Markdown/LaTeX display delimiters. Both were corrected in commit `5d38e25edab8afe900e90bb8317eadea3f211822`. The mathematical expressions were not changed. The corrected file was re-fetched for integrity. This is a concrete source correction, not evidence that the remaining repository files have all been audited.

## Markdown source-format sweep — 10 December 2026

A repository-wide pass fetched and checked all 100 tracked Markdown files for (a) bare square-bracket display-math delimiter lines, (b) unmatched fenced-code delimiters, and (c) unmatched proper `\\[` / `\\]` display delimiters. The sweep found malformed bare display delimiters in eight additional files; all were converted to proper display delimiters without changing equation contents:

- `research/FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md` — 3 display pairs;
- `research/theorem/KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md` — 2 display pairs;
- `research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md` — 10 display pairs;
- `research/theorem/THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md` — 2 display pairs;
- `research/theorem/THEOREM_IX_DENSITY_INERTIA_LYAPUNOV_MARGIN_2026-12-09.md` — 4 display pairs;
- `research/theorem/THEOREM_VIII_LONG_TIME_ENTROPY_CRITERION_2026-12-09.md` — 3 display pairs;
- `research/theorem/THEOREM_VII_MULTI_CONTACT_IMPACT_PROOF_2026-12-09.md` — 4 display pairs;
- `research/theorem/THEOREM_V_DEEP_AUDIT_AND_DOCUMENTATION_RECONCILIATION_2026-12-09.md` — 1 display pair.

Together with the previously recorded Theorem IV path-space specification correction, nine Markdown files in this sweep/correction sequence had malformed display delimiters or duplicate prose corrected. The sweep found no unmatched fenced-code blocks or unmatched properly formed display delimiters in the scanned files. This was a format-integrity pass, not a semantic proof review of all 100 files. The edits were committed individually to `Alpha`; the eight latest correction commits end at `f0aa717c843c8f03347ebe1c40cbb111a842df4d`.

## Manuscript text extraction integrity and current-head CI check — 10 December 2026

The 12 tracked extracted-text companions (master six-theorem manuscript, theorem manuscripts I–X, and Vancouver thesis) were fetched from the current source revision. Combined length is approximately 450,000 characters. Automated integrity checks found no Unicode replacement characters, NUL characters, form-feed artifacts, bare square-bracket display delimiters, or adjacent duplicate long lines. These checks do not validate every equation against its PDF rendering and do not replace a page-by-page visual inspection.

At the time of the workflow lookup, the `Alpha` head after the documentation corrections was `d3a8e155823c81b0e5e39fa8b17e0ea6ac084a19`; the audit-register updates that follow are documentation-only commits. GitHub Actions reports no push-triggered workflow run associated with this exact head. Previously successful workflow runs belong to earlier commits and cannot be represented as validation of this revision. The available repository connection does not expose a workflow-dispatch action, so no fresh run was initiated. Tests and PDF regeneration therefore remain unverified for the final corrected head.

## Scope boundary retained

The 100-file Markdown sweep is a syntax/format integrity check, not a semantic line-by-line proof review of all Markdown. The theorem dossiers and code files reviewed in earlier tranches are not equivalent to an independent external referee. The 12 extracted text files received automated integrity checks, not a complete mathematical re-derivation. The 14 binary/vector/PDF objects still require separate inspection at their native resolution. The full repository line-by-line audit is **not yet complete**; no status label in this register should imply otherwise.


## 13. Final live-branch reconciliation — 10 December 2026, 13:05 IST

The live `Alpha` branch was re-fetched for the final reconciliation. Current HEAD is `67223b9ff18da698a21e9fefc77468a3616ff6c6`; the recursive tree remains 162 blobs (100 Markdown, 19 Python, 12 PDF, 12 extracted-text manuscript sources, 12 SVG, 2 BibTeX, 2 workflow YAML, 1 JSON, 1 gitignore and 1 licence).

The four Markdown files named in the earlier malformed-display-math sweep were re-fetched from this exact HEAD and rechecked individually:
- `research/FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md`: 138 lines; 3 opening and 3 closing display delimiters; no bare bracket-only lines; no code-fence imbalance.
- `research/theorem/KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md`: 180 lines; 27 opening and 27 closing display delimiters; no bare bracket-only lines; no code-fence imbalance.
- `research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md`: 136 lines; 10 opening and 10 closing display delimiters; no bare bracket-only lines; no code-fence imbalance.
- `research/theorem/THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md`: 198 lines; 10 opening and 10 closing display delimiters; no bare bracket-only lines; no code-fence imbalance.

The repository-wide Markdown formatting sweep recorded above covered all 100 Markdown files. This final live check independently reconfirmed the four files that had been flagged in the earlier audit snapshot. It is still a syntax/format check, not a semantic proof review.

The latest successful theorem-regression workflow found in Actions is run [48529051140](https://github.com/AssayFlux/Hypothesis/actions/runs/48529051140), conclusion success, at source SHA `f0aa717c843c8f03347ebe1c40cbb111a842df4d`. It must not be described as a run on the present HEAD. A comparison from the successful PDF source revision `be70b7767d842fee8f4dbccf34ff595cca92781d` to the present HEAD shows that the intervening 23 commits changed only README/status/audit and research Markdown documentation; no manuscript `.text` source, SVG, typesetting adapter, test, or workflow file changed. Thus the 12-PDF artifact verified at `be70b77...` still corresponds to the current manuscript-source inputs, but it is not a rebuild from the current documentation HEAD.

### Final disposition

- Repository inventory and all-100-Markdown formatting sweep: completed at the recorded structural-check level.
- Four previously flagged Markdown files: revalidated clean at current HEAD.
- Current-head regression run: not observed; latest successful regression run is at `f0aa717...`.
- Current manuscript source inputs versus verified PDF build: unchanged across the 23-commit range; the existing 12-PDF artifact remains applicable to those manuscript inputs.
- Complete 162-file line-by-line review: **OPEN**.
- Independent specialist proof verification: **OPEN**.
- Exhaustive novelty/priority and complete primary-source citation verification: **OPEN**.
- Specimen-specific experiments and coefficient calibration for VII–IX: **OPEN / requires external physical work**.
- Full-resolution inspection of every PDF page and all SVG figures: **OPEN**.
- No global “all clear” or publication-ready certification is issued.


## 14. Deeper theorem-source review and Gate 5.1 correction — 10 December 2026, 13:34 IST

### 14.1 Review tranche completed

The following additional semantic source-review tranche was performed against the live branch:

- Theorem I–III individual manuscript sources and supporting proof-audit/prior-art summaries were reviewed, including the radius-scaled support minima, normalized tie discriminator, Theorem II phase/translation reconciliation, and Theorem III body-versus-spatial angular-velocity convention.
- Theorem IV's path-space specification and controlling Gate 5.1, Gates 5.2–5.3, Gates 5.4–5.6 and Gate 6 correction records were compared. The theorem's declared finite-schedule/global-C1/complete-endpoint/uniform-C0 scope and the separation from infinite-switch/Zeno claims were checked.
- Theorem V V1, V3, V4, V5 and V6 proof records were reviewed for the inverse-density tie stop, small-translation steering, tie-inclusive local section, Serre-only endpoint fibration and weak-homotopy comparison.
- Theorem VI synchronized hybrid-J1 proof dossier and Theorems VII–IX physical-model closure dossiers were reviewed for the exact hypotheses and non-claims. Theorem X's scale/frame proof summary was also checked.
- Core regression scripts, the manuscript synchronization tests, the typesetting adapter and current workflow outcomes were rechecked. Theorem VII–IX regressions remain model checks, not specimen experiments.

This is a targeted semantic review tranche. It does not certify that every line of all 163 files has been reviewed.

### 14.2 F-12 — Gate 5.1 boundary tie-stopping map did not fix tie times (corrected)

**Severity:** Critical (proof-construction defect in a controlling Theorem IV lemma).

The previous Gate 5.1 construction used
`w(t)=\prod_{a\in J}(t-a)^2` and the normalized cumulative integral
`phi(t)=c^{-1}\int_0^t w(u)\,du`.
Although `phi'(a)=0` at each original tie time `a\in J`, this map generally does not satisfy `phi(a)=a`. For example, with one tie at `a=1/3`, it gives `phi(1/3)=1/9`. The tie of the composed path `g\circ phi` occurs at `phi^{-1}(a)`, where the derivative need not vanish. Thus the old argument did not establish zero pose velocity at the actual tie time of the composed path.

**Correction:** Replaced the product-integral map by the piecewise-cubic smoothstep
`F(u)=3u^2-2u^3`, applied separately on every interval between consecutive tie times (including endpoints). The resulting `phi` fixes each tie time, is strictly increasing and C1, and has zero derivative at each tie. The homotopy `phi_s=(1-s)id+s phi` fixes each tie and preserves each schedule interval. This gives the required admissible fixed-endpoint boundary homotopy and zero twist at the actual tie times.

**Synchronized files:** controlling Gate 5.1 lemma; Theorem IV manuscript; I–VI master; I–X thesis; Theorem IV proof-audit summary; full hybrid path-space status table; claim/proof register. A new regression in `tests/test_typeset_manuscripts.py` checks all four formula copies, rejects reintroduction of the withdrawn product-integral formula, and numerically checks fixed knots, zero knot derivatives and strict monotonicity.

**Verification:** The theorem-by-theorem workflow passed at source SHA `80bde8c6f0deac544ba3831672ea9473ca6382d7`, run [48557295312](https://github.com/AssayFlux/Hypothesis/actions/runs/48557295312). All 12 jobs succeeded; the core suite reports 67 passing tests. These checks verify encoded regression properties, not the complete theorem proof.

### 14.3 Current source and PDF status

Current branch HEAD is `f24f4d6be6866f1122ffe29a37a03b3038e0842a`, with 162 blobs (100 Markdown, 19 Python, 12 PDFs, 12 extracted-text manuscript sources, 12 SVG, 2 BibTeX, 2 workflow YAML, 1 JSON, 1 gitignore, 1 licence). A compare from source SHA `80bde8c6f0deac544ba3831672ea9473ca6382d7` to this HEAD shows only seven Markdown documentation/status files changed; the manuscript sources, tests, workflows and typesetting adapter are unchanged. Therefore the successful verification run at `80bde8c` covers the current code and manuscript-source inputs, with only subsequent documentation changes.

The previous 12-PDF artifact at `be70b7767d842fee8f4dbccf34ff595cca92781d` is stale for Theorems I–V, the I–VI master and the I–X thesis, whose text sources changed after that build. A new 12-PDF typesetting run, [48557295408](https://github.com/AssayFlux/Hypothesis/actions/runs/48557295408), was queued at source SHA `80bde8c6f0deac544ba3831672ea9473ca6382d7`; it had not completed at the time of this register update. Full-resolution inspection of every page and figure remains open even after rebuild.

### 14.4 Updated disposition

- Gate 5.1's time-change defect: **corrected and regression-tested**.
- Current code/manuscript-source verification: **passed at 80bde8c**; subsequent changes to HEAD are documentation-only.
- Fresh 12-PDF build for the corrected manuscript sources: **queued / pending**.
- Full semantic line-by-line review of all 163 files: **OPEN**.
- Independent specialist proof verification: **OPEN**.
- Exhaustive novelty/priority and primary-source bibliography verification: **OPEN**.
- Specimen-specific experiments and calibration for Theorems VII–IX: **OPEN / requires external physical work**.
- Full-resolution inspection of every PDF page and SVG figure: **OPEN**.
- No global “all clear” or publication-ready certification is issued.


## 15. Source-matched PDF rebuild, clipping correction, and targeted prior-art reconciliation — 10 December 2026, 14:45 UTC

### 15.1 F-13 — long inline-code proof paths clipped in two PDFs (corrected and verified)

A full contact-sheet review of the 378-page artifact built at 5ff31662 exposed an overflow not caught by the previous bullet-path regression. The long V6 proof reference was inside inline code, so the initial wrapper deliberately preserved it. High-resolution inspection confirmed that the text block extended beyond the A4 page boundary in Theorem V page 29 and the integrated thesis page 92.

The typesetting adapter now converts recognised long repository paths in ordinary prose and inline code to breakable \path{...} text. It continues to preserve ordinary inline code, fenced code blocks, and Markdown links. The regression test covers each case. The current build was checked at 2.5× page render for both formerly affected pages.

**Verification on artifact 16417391496, built from source d7ad981316df57bd51216314376650d5c3e260d2:**
- 12 PDFs, 378 A4 pages, 776,545 extracted text characters.
- All 378 pages have extractable text; no empty pages and no Unicode replacement characters.
- PyMuPDF text-block bounds scan: zero blocks outside page boundaries.
- Theorem V page 29 and thesis page 92 visually rechecked at high resolution; the long paths now wrap inside the text area.
- All ten theorem-specific figure pages were reviewed at high resolution; the complete 378-page set was reviewed in contact-sheet view.
- SVG XML/figure-integration regression tests pass. Raw SVG source-by-source high-resolution inspection remains open.

### 15.2 F-14 — checked-in PDFs were stale relative to manuscript sources (corrected)

The repository's committed PDFs had last been regenerated before the latest manuscript-source changes. A new build-only artifact was not sufficient to keep the branch publication copies current. The build workflow now has a separate sync-publication-pdfs job with contents: write permission scoped only to that job. It downloads the artifact, checks that Alpha still points to the exact source SHA used for the build, and refuses to publish if the branch has advanced.

The final source-matched workflow run 48570452244 completed successfully, including the PDF build and publication-sync jobs. It generated artifact 16417391496 with SHA-256 b225e02b99f9f9e0323eb36425451e7100ab37ca32b2effd27dc4e976021d02f. The sync job committed the 12 generated PDFs to Alpha at d12ba7a25eab1c39e8b4ef9795550b143397bb7f. Git blob SHA-1 was recomputed from every downloaded artifact PDF and matched the corresponding repository tree blob for all 12/12 files. Thus the committed PDFs are byte-for-byte identical to the verified artifact.

The theorem-by-theorem run 48570452372 passed all 12 jobs at source d7ad981316df57bd51216314376650d5c3e260d2; its core suite ran 74 tests. The subsequent d12ba7a commit changes only the 12 generated PDF binaries; it does not change code, theorem sources, tests, or workflows.

### 15.3 Targeted prior-art reconciliation

Additional searches re-confirmed that several general mechanisms in the manuscripts are established prior art and must not be advertised as new general theories:

- Kuleshov, Hubbard, Peterson and Gede, “Motion of the oloid on the horizontal plane” (2011), DOI 10.20537/nd1104006, treats classical oloid rolling with two simultaneous contact points. The manuscript's support-contact path space is explicitly distinguished from that model.
- Broucke and Arapostathis, “Continuous selections of trajectories of hybrid systems” (2002), DOI 10.1016/S0167-6911(02)00185-8, use a Skorokhod-based hybrid trajectory metric with a discrete metric on the visited-location sequence. Collins, “Hybrid Trajectory Spaces” (CWI Report MAS-R0501, 2005), and Davoren, “Epsilon-Tubes and Generalized Skorokhod Metrics for Hybrid Paths Spaces” (HSCC 2009), DOI 10.1007/978-3-642-00602-9_10, establish broader hybrid path-space frameworks. Theorem VI already acknowledges these results and limits its claim to the stated finite-mode application.
- Boarotto and Lerario, “Homotopy properties of horizontal path spaces and a theorem of Serre in subriemannian geometry” (2017), DOI 10.4310/CAG.2017.v25.n2.a1, establish Hurewicz-fibration and homotopy results for horizontal path spaces in W1,p topologies. This is important adjacent prior art; the manuscript's declared finite-schedule, globally-C1, uniform-C0 model and its Serre-only claim must remain sharply distinguished.
- Simultaneous multi-contact impact complementarity and energy-dissipation models are established. Rakshit and Chatterjee (2015), DOI 10.1016/j.ijmecsci.2015.08.019, propose a different weighted scalar restitution/energy-minimisation model. Theorem VII remains a conditional theorem about its explicitly declared common-e Newton complementarity law, not a universal physical impact law.

These targeted checks improve the prior-art comparison but are not exhaustive MathSciNet/zbMATH, citation-chain, thesis, patent, or non-English searches and do not establish priority or novelty.

### 15.4 Updated disposition

- PDF synchronization commit: d12ba7a25eab1c39e8b4ef9795550b143397bb7f; later commits update audit/status documentation only.
- Theorem regression suite: 12/12 jobs passed at d7ad981; 74 core tests.
- Typesetting build and checked-in PDF synchronization: passed at d7ad981; all 12 committed PDFs match the artifact byte-for-byte.
- F-13 inline-code path clipping: corrected; no page-boundary overflow detected in the 378-page rebuild.
- F-14 stale checked-in PDFs: corrected; publication copies now match the source-matched artifact.
- All-page contact-sheet review and targeted high-resolution inspection: completed as described above. Full-resolution inspection of every page, equation and raw SVG remains open.
- Complete semantic line-by-line review of all 163 repository blobs: OPEN.
- Independent external specialist proof verification: OPEN.
- Exhaustive novelty/priority and full primary-source bibliography verification: OPEN.
- Specimen-specific calibration and physical experiments for Theorems VII–IX: OPEN / external physical work required.
- No global “all clear”, independent peer-review sign-off, exhaustive novelty finding, or physical-validation claim is issued.


## 16. Live Alpha audit reconciliation — 10 December 2026, 15:48 UTC

This entry supersedes earlier statements in this register that the canonical master contains only Theorems I–VI or that the source-matched ten-theorem PDF build is pending. The live Alpha head at the start of this pass was `e078078f28e00073c451389717b9bc2a5ce10f66`. It contains the all-ten-theorem master source and PDF. The latest recorded build-and-publication run is [48577835580](https://github.com/AssayFlux/Hypothesis/actions/runs/48577835580), with both build and PDF-sync jobs successful. The latest recorded theorem regression run is [48577767021](https://github.com/AssayFlux/Hypothesis/actions/runs/48577767021), with all 12 jobs successful and 75 core tests reported.

### 16.1 Current manuscript and bibliography crosswalk findings

The ten canonical theorem source files were fetched from Alpha and inspected for bibliography sections. Theorem I–VI contain numbered REFERENCES sections; the existing `paper/theorem_bibliography_crosswalk.json` maps only those six theorem bibliographies. Theorem VII, VIII, IX and X currently contain no REFERENCES or Bibliography section and no DOI/arXiv citation entries. Their proof/closure dossiers and scope statements do cite or discuss prior work elsewhere in the repository, but that is not a substitute for chapter-local references and an explicit source-to-claim map.

Accordingly, the six-theorem crosswalk is not a complete ten-theorem bibliography crosswalk. Do not populate VII–X with guessed references. Add chapter-level citations from primary sources, then map each numbered reference to verified BibTeX keys and check that each citation supports the claim attached to it. A detailed finding is recorded in `research/TEN_THEOREM_BIBLIOGRAPHY_GAP_AUDIT_2026-12-10.md`.

### 16.2 Status of this pass

- At the 10 December snapshot, recorded 162 blobs; the fresh 11 December recursive tree read in §17.1 reports 163 blob entries.
- Re-fetched all ten canonical theorem manuscript text files and checked for bibliography headings and explicit DOI/arXiv citations.
- Re-fetched the audit register, remaining-gates audit, status board, bibliography file and existing crosswalk.
- Confirmed that the status board's older workflow run identifiers and its description of the six-result core master are historical and must not be read as the latest ten-theorem production status.
- This pass did not semantically inspect every line of all 163 tracked blobs. The full line-by-line audit remains open; the inventory count is not a completion certificate.
- No independent external specialist review, physical experiment, exhaustive novelty search, or full primary-source citation audit was performed in this pass.

### 16.3 Updated disposition

- Ten-theorem master source/PDF and source-matched publication workflow: **built and published; latest recorded run green**.
- Theorem/core regression workflow: **latest recorded run green (12/12 jobs; 75 core tests)**.
- Ten-theorem bibliography completeness: **OPEN; VII–X currently have no chapter-local reference lists**.
- Semantic line-by-line review of all 163 tracked blobs: **OPEN**.
- Independent proof verification: **OPEN; external specialist participation required**.
- Exhaustive novelty/priority review: **OPEN**.
- Primary-source bibliographic verification and claim-support review: **OPEN**.
- Specimen-specific physical experiments/calibration for VII–IX: **OPEN; laboratory work required**.
- Full-resolution inspection of every current PDF page/equation and every raw SVG: **OPEN**. Earlier contact-sheet and selected-page checks do not close this gate.

No global all-clear, independent proof sign-off, novelty clearance, experimental validation, or publication-readiness certification is issued.


### 16.4 Current artifact structural and contact-sheet inspection

The successful 12-PDF artifact from run 48577835580 was unpacked and the current all-ten master PDF was checked with PyMuPDF. The master contains 128 pages and 263,070 extracted characters. Every page has extractable text; no blank/near-empty pages were detected by the text threshold, no Unicode replacement characters were found, and no extracted text block extends outside the page rectangle. A four-sheet contact-sheet pass visually covered all 128 master pages, including the contents, dedication, theorem I–X chapters, embedded figures and appendices. The overall page sequence, typography, figure placement and section transitions appear coherent at contact-sheet scale.

This is **not** a claim of high-resolution inspection of every equation, glyph, figure label or raw SVG. Selected-page high-resolution inspection and source-SVG inspection remain open. The PDF structural check is specific to the artifact from run 48577835580; it does not certify every PDF in every repository revision.


## 17. Live line-by-line audit continuation — 11 December 2026

### 17.1 Inventory reconciliation

A fresh recursive Git tree read of the current Alpha tree reports **163 blob entries**, not 162. This includes source documents, code, SVG figures and committed PDFs. Earlier 162-file inventory statements are superseded by this count. The inventory is not itself a semantic-review completion certificate.

### 17.2 Confirmed documentation defects corrected

The following inconsistencies were found during direct source review and corrected on Alpha:

- `MATHEMATICAL_TYPESETTING_STANDARD.md` described a six-result core master even though the typesetting script builds `Master_Manuscript_All_Ten_Theorems`; it now correctly identifies the all-ten master.
- `mathematics/RESULTS_AND_OPEN_QUESTIONS.md` repeated the obsolete six-result-master description; it now identifies the all-ten master and integrated ten-result thesis.
- `RESEARCH_INDEX.md` cited an older production run and 377-page set; it now records the latest all-ten production run (48577835580), 128-page master and 399-page total across the 12-PDF artifact, while retaining the full-resolution review caveat.
- `STATUS_BOARD.md` contained the stale 162-file inventory count; references to the current inventory were corrected to 163.

### 17.3 Files and areas examined in this continuation

Direct source review covered the two GitHub Actions workflows; root governance, contribution, citation, dedication, licensing and typesetting-standard files; README, research index and status board; theorem I–VI manuscript sources and supporting material; theorem VII–X source material and README files; the all-ten master source; the foundations, theorem series, results/open-questions and selected mathematics notes; the typesetting adapter and its tests; theorem regression scripts; bibliography source/crosswalk and bibliography integrity tests; and selected controlling proof dossiers for Theorems IV–IX.

This is a substantive first-pass review of those areas, **not yet a complete line-by-line semantic verification of all 163 blobs**. Some large source files and proof dossiers still require systematic section-by-section review; the remaining repository inventory must receive an explicit file-level disposition. No mathematical proof is upgraded to externally verified by this pass.

### 17.4 Current open audit obligations

- Complete semantic line-by-line review and disposition for every remaining tracked source file, plus binary/PDF and raw-SVG review at the appropriate level.
- Resolve any further cross-document status, notation, proof-dependency, bibliography and typesetting inconsistencies discovered during that review.
- Run fresh CI against a source revision that includes the relevant manuscript/test/workflow changes; the latest successful recorded workflows predate the current documentation corrections.
- Independent external proof review, exhaustive novelty/priority review, full primary-source claim-to-citation verification, and specimen-specific physical calibration/experiments remain separate external gates.

No full-repository all-clear is issued at this stage.


### 17.5 Additional cross-document findings and corrections

The continuation search found multiple stale active-state descriptions beyond the initial typesetting-standard and results-register defects. The following have now been corrected on Alpha:

- `mathematics/TEN_THEOREM_RESEARCH_ARCHITECTURE.md`: the final proof-gate instruction no longer says the six-result master is still the active core deliverable or that the ten-result master must not yet exist. It now distinguishes the assembled all-ten integration artifact from proof/publication validation.
- `mathematics/PROVEN_RESULTS_CATALOG.md`: now identifies the all-ten master while preserving the distinct I–VI, VII–IX and X model classes.
- `research/CLAIM_AND_PROOF_REGISTER.md`: now accurately describes its uneven claim coverage rather than claiming it supports only six numbered theorems.
- `research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md`: active manuscript policy now identifies both all-ten integrated documents; the old six-result production note is explicitly marked historical.
- `paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md`: the master specification, ten-source inventory, build outputs and current production record now match the all-ten master.
- Theorems VII–X now have chapter-local numbered reference lists; the crosswalk maps all ten theorem bibliographies. This closes the structural reference-presence gap only; primary-source and claim-support verification remain open.
- `mathematics/THEOREM_SERIES.md`: now identifies the canonical I–X programme and distinguishes the first six core/topology results, VII–IX physical models and X covariance.
- `research/MANUSCRIPT_CROSS_DOCUMENT_CONSISTENCY_AUDIT_2026-12-09.md` and `manuscripts/Mathematical-Verification/NUMERICAL_VERIFICATION_RESULTS.md`: historical six-result references are labelled as historical/superseded.
- `RESEARCH_INDEX.md`: now points to the all-ten master and current recorded production artifact, and its theorem review gate covers I–X.

### 17.6 Regression workflow result for the theorem-series correction

The theorem-series update triggered verification workflow [48697799973](https://github.com/AssayFlux/Hypothesis/actions/runs/48697799973) at source commit `14e9bd6f8b81c0aaabd0221609d6baf89e8a5d5e`. All 12 jobs completed successfully: the core theorem/thesis/bibliography regression job and all 11 theorem-specific regression jobs. This is regression evidence only, not proof certification. Later documentation-only commits through the current Alpha head are not covered by that run. The typesetting workflow did not trigger for these documentation-only changes because its path filters require manuscript sources, figures, adapter or tests.

### 17.7 Master/source synchronization spot check

The current master contains chapter material for all ten theorems. A later source comparison found that Theorem VI had only a summary in the master, despite its full source existing separately. This was corrected on 11 December by inserting the complete canonical Theorem VI source verbatim. Theorems VII–X are also embedded verbatim. For I–V, all numbered section headings and numbered bibliography entries are present in the master, but editorial/header/formatting differences mean paragraph- and equation-level semantic identity still requires a dedicated crosswalk.

No new claim of complete repository line-by-line verification is made.


### 17.8 Theorem VII–X chapter-reference completion and regression

The 10 December bibliography gap audit is retained as a dated historical finding and now has an 11 December closure addendum. Four chapter-local numbered reference lists were added to VII–X, using verified publisher/institutional metadata for impact, rolling-resistance/thermodynamics and intermediate-axis literature, plus the existing arXiv oloid-inertia record. The all-ten master was synchronized with the exact updated VII–X chapter source texts.

The central BibTeX pool now contains 50 unique keys. The crosswalk maps all ten theorem chapters; no chapter is structurally unmapped. The bibliography regression was strengthened to check the all-ten coverage partition, numbered reference lists, sequential numbering, key uniqueness, duplicate fields, required metadata and stable locators. The new reference entries were checked against primary publisher/institutional records for their DOI metadata. The source-to-claim match and full bibliography proof audit remain open.

A formatting defect was caught and corrected during this work: the first insertion pass encoded intended line breaks as literal backslash-n sequences in the new VII–X reference suffixes. The affected four source files and all-ten master were repaired; a direct re-fetch then confirmed proper REFERENCES headings, numbered entries, and verbatim VII–X source/master synchronization. This is recorded to make the correction auditable rather than concealing the intermediate defect.


### 17.9 Regression result after bibliography/source synchronization

The first integration runs exposed three real issues and they were not waived:

1. The new chapter-reference suffixes initially contained literal newline escape text; the canonical theorem sources and all-ten master were corrected, and the raw-TeX integrity check now passes.
2. The integrated Vancouver thesis still contained the pre-reference versions of VII–X; the four updated chapter bodies were synchronized into the thesis source, and the full-body integration check now passes.
3. The bibliography coverage test compared Roman theorem identifiers using lexical sorting; it now compares set equality and duplicate-free coverage instead.

Verification workflow [48698752556](https://github.com/AssayFlux/Hypothesis/actions/runs/48698752556), at source commit `650e79e840541d923a17f3360b4fad76f328c1b7`, completed **12/12 jobs successfully**. The core job ran 75 tests; all eleven theorem-specific regression jobs passed. This verifies the encoded structural and numerical regression checks only; it is not independent proof review or empirical validation.

The matching typesetting workflow [48698752547](https://github.com/AssayFlux/Hypothesis/actions/runs/48698752547) was still in progress at the time this note was written. Its artifact and PDF visual inspection must be checked before treating the refreshed 12-PDF output as complete. The latest audit-register-only changes are not manuscript-source changes and do not invalidate the source SHA used by those workflows.


### 17.10 Theorem VI master-integration defect found and corrected

A direct source-to-master comparison found that the all-ten master did not contain the complete Theorem VI manuscript: it contained a concise summary section only. The canonical Theorem VI source is 244 lines and includes the formal statement, proof, references and repository proof records. The complete source was inserted into the master verbatim, replacing the summary-only block. The all-ten master now contains the full Theorem VI proof and its five chapter references.

A new regression test, `test_master_contains_all_ten_chapter_reference_entries`, checks that every numbered reference line from each of the ten canonical theorem sources is present in the master and that the complete Theorem VI source is embedded. A manual structural comparison also confirmed that all **114 numbered section headings** from the ten canonical sources appear in the master. The crosswalk now covers **58 numbered chapter-reference entries** across I–X. For I–V, this is structural coverage only; full paragraph-by-paragraph and equation-by-equation semantic identity remains open.

The all-ten master title block was also corrected: the redundant body line that had been stranded on its own page was moved into the title metadata. The updated master begins its body with the dedication rather than an orphaned title line.

### 17.11 Final source-matched production build and artifact inspection

Theorem verification workflow [48701008753](https://github.com/AssayFlux/Hypothesis/actions/runs/48701008753) passed **12/12 jobs** at source commit `570ba95eb1c9bb42cbfdcca8b6125eaedea7ffd2`; the core suite reported 75 tests and all eleven theorem-specific suites passed. The source-matched typesetting and PDF-publication workflow [48701008650](https://github.com/AssayFlux/Hypothesis/actions/runs/48701008650) passed both build and synchronization jobs at the same source commit.

Artifact `16481302998` contains 12 PDFs and **410 total pages**: ten individual theorem PDFs (13, 13, 13, 23, 33, 9, 7, 7, 7 and 6 pages), the 134-page all-ten master, and the 145-page integrated thesis. Git blob SHA-1 was recomputed for every downloaded artifact PDF; all **12/12** matched the corresponding PDF blob in the current Alpha tree byte-for-byte.

Automated PyMuPDF checks over all 410 pages found no near-empty pages, Unicode replacement characters or text blocks outside page bounds. Contact sheets visually covered all 134 master pages and all 145 thesis pages. The contact-sheet review found the overall page sequence, chapter transitions, equations at overview scale, figures and reference sections coherent. The final 134-page master and 145-page thesis were also compared with the previously inspected artifacts at text and rendered-pixel level; their page text and rendered pixels are identical. This does not equal full-resolution inspection of every equation/glyph or every raw SVG.

The live recursive Alpha tree still contains **163 tracked blob entries**. This pass materially improved manuscript integration, bibliography structure, regression coverage and PDF synchronization, but it does **not** close the semantic line-by-line review of all 163 blobs or the external proof, novelty, source-to-claim and experimental gates.
