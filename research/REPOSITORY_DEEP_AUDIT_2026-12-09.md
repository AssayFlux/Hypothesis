# Repository-wide deep audit — 9 December 2026

**Author:** Md Safarujjaman  
**Repository:** AssayFlux/Hypothesis  
**Canonical branch:** Alpha  
**Audited snapshot before this report:** 1ad9ab11739c60db4e9426982da63a850c4a0e25  
**Disposition:** internal repository organization and consistency pass; not independent mathematical peer review.

## 1. Executive summary

The repository is a public, mathematics-first research record containing theorem statements, derivations, proof audits, literature reviews, manuscripts, governance documents and two SVG figures. The audit found that the main theorem proof chain was present, but several supporting documents still carried earlier "Theorem IV open" statuses and one proof ledger still contained malformed LaTeX from an editing pass. Those inconsistencies have been corrected and the repository now has a central research index.

**Current core result:** Theorem IV is recorded as proved at its exact declared finite-schedule, globally \(C^1\), prescribed-control oloid path-space scope, with fixed complete \(SE(3)\) endpoints and uniform \(C^0\) topology, conditional on the path space being nonempty.

**Gate 6 is an audit, not a declaration that every extension is solved.**
- Gate 6.5 infinite-switch/Zeno classification: **OPEN**. The earlier distance-to-\(K\) regularization lemma is withdrawn because it did not control the preimage of the exceptional set.
- Gate 6.6: convexity-alone universal transfer is **REFUTED** by strictly convex bodies with singleton exposed faces. A positive transfer theorem for a specified second body remains **OPEN**.
- Finite-corner extension: **PROVED** by the corrected piecewise-cubic time change.

## 2. Repository inventory and Git state

At the audited snapshot:
- 52 tracked files, including 2 SVG figures.
- Main directories: mathematics/, mathematics/SUPPLEMENTARY_MODELS/, paper/, research/, research/theorem/, and research/theorem/figures/.
- Alpha is the default branch and the only branch returned by the branch listing.
- The branch listing reports protected=false.
- No .github/ workflow files were present in the tree.
- GitHub Actions reported zero workflow runs for Alpha.
- No GitHub releases were listed.
- No pull requests or issues were listed.
- The latest audited commit was unsigned (verification.verified=false).

No branch, tag, release, DOI, pull request or submission was created by this audit. The repository's direct-to-Alpha policy was followed.

## 3. Theorem and extension status

| Item | Status | Exact boundary |
|---|---|---|
| Theorem I | **PROVED** | Declared equal-radius perpendicular-circle convex-hull support model |
| Theorem II | **DERIVED; NOVELTY UNRESOLVED** | Segment flow, period and one-cycle holonomy under stated conventions |
| Theorem III | **PROVED FOR ONE SPECIFIED PAIR** | Winding-1/winding-3 point-mode hybrid homotopy; normal spin allowed |
| Theorem IV | **PROVED AT DECLARED SCOPE** | Finite schedule, globally \(C^1\), prescribed point/segment no-slip, instantaneous tie compatibility, fixed complete endpoints, uniform \(C^0\); conditional on nonempty path space |
| Gate 6.1–6.2 | **PROVED** | Induced \(C^1\)/\(W^{1,p}\) topologies on the same finite-schedule globally \(C^1\) set |
| Gate 6.3a | **PROVED** | Pose-only \(J_1\) agrees with uniform topology on continuous pose paths |
| Gate 6.3b | **NOT TRANSFERRED** | Mode-labelled hybrid \(J_1\) has a fold-excursion obstruction |
| Gate 6.4 | **PROVED** | Finite-corner finite-schedule extension via corrected piecewise-cubic time change |
| Gate 6.5 | **OPEN** | Infinite-switch/Zeno component classification |
| Gate 6.6 | **MIXED** | Convexity-alone transfer refuted; specified-body positive transfer open |

The controlling Gate 6 record is [THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md](theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).

## 4. Consistency defects found and corrected

1. **Stale Theorem IV status.** RESEARCH_SCOPE_AND_QUESTIONS.md, the Gate 0 specification audit, the formal path-space applicability audit, the older manuscript plan and the Theorem III-only manuscript draft described Theorem IV as open. Current theorem status and historical checkpoints have now been separated.
2. **Withdrawn infinite-switch lemma.** The full hybrid gate record and the Gate 6 audit previously described the distance-to-K regularization lemma as proved. It was corrected to withdrawn. The actual nonsmooth times of \(g\circ\phi\) lie in \(\phi^{-1}(K)\); vanishing only on \(K\) does not suffice.
3. **Finite-corner formula.** The former normalized product-integral formula did not necessarily fix the exceptional times. It is withdrawn. The finite-corner result is retained with the piecewise-cubic smoothstep map fixing every exceptional time.
4. **Equation ledger formatting.** The E34/E35 equations had lost LaTeX delimiters during an earlier write. The section was replaced and re-fetched; the delimiters and formulas now render as math.
5. **Proven-results catalogue.** Its "not established" list incorrectly included the already-proved finite-schedule Theorem IV and positive-duration segment-interval removal. It now distinguishes the proved theorem from genuinely open extensions.
6. **Document authority.** A root RESEARCH_INDEX.md and an updated mathematics research map now identify the canonical theorem proof chain and which older files are historical/specialized audits.
7. **Claim register.** Gate 6.5's open infinite-switch/Zeno classification is now explicitly registered as HOM-28. The broader junction and body-generalization claims are scoped to avoid contradicting Theorem IV's fixed model.
8. **README navigation.** A malformed list item containing a literal backslash-n was corrected; the Gate 6.5/6.6 status and canonical links were added.

## 5. Navigation and source-of-truth order

Use the following authority order when two documents differ:

1. GOVERNANCE.md — binding research and correction rules.
2. STATUS_BOARD.md — current operational status and publication gates.
3. mathematics/THEOREM_SERIES.md and mathematics/RESEARCH_SCOPE_AND_QUESTIONS.md — current theorem statements and boundaries.
4. research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md — exact path-space definition.
5. research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md — final core classification proof.
6. research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md — controlling Gate 6.5/6.6 corrections.
7. mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md and research/CLAIM_AND_PROOF_REGISTER.md — equation and atomic-claim indexes.
8. paper/SABNAM_holonomy_homotopy_article_draft.md — current integrated manuscript draft.
9. Earlier dated audits — preserve their checkpoint and scope; they are not automatically current status authorities.

The root [RESEARCH_INDEX.md](../RESEARCH_INDEX.md) provides the complete document map.

## 6. Manuscript, bibliography and citation audit

- The integrated Markdown article contains Theorems I–IV and appendices A–C. Appendix A is the restricted Theorem III proof; Appendix B is the full Theorem IV proof; Appendix C records the topology/regularity scope.
- SABNAM_mathematical_manuscript_draft.md remains a narrower archival Theorem III framework. It must not be mistaken for the current full-classification article.
- MANUSCRIPT_PLAN.md is a historical Theorem III-focused plan, not the current master publication roadmap.
- The integrated article has a manually numbered prior-work section. paper/references.bib contains 24 BibTeX entries but the Markdown article does not use \cite{} commands. Reconcile the bibliography source pool with the final typeset bibliography before submission; do not assume the .bib file is already wired into the manuscript.
- CITATION.md and CITATION.bib identify research version v0.1.0 and correctly assign no DOI. No DOI is claimed.

## 7. Implementation and test boundary

This repository contains mathematical documentation and figures, not a source-code implementation or a test suite. Therefore:
- no code-level unit or integration tests were available to run here;
- no continuous-integration workflow was present;
- the external source paths mentioned in the segment-stratum implementation correspondence are not present in this repository tree, so their current contents cannot be verified from Hypothesis;
- a code-level continuous \(SU(2)\) rolling-path integration test and an end-to-end segment-orbit numerical regression remain outside this repository's verified deliverables.

The mathematical derivations must not be presented as an implemented integrator.

## 8. Publication readiness

**Internal documentation and proof-status organization:** substantially reconciled by this pass.

**Not yet publication-ready as a submission package.** Still required:
1. independent human specialist review of Theorems I–IV, especially the Gate 5 relative genericity, inverse-density parameter dependence, translation correction and exact collar gluing;
2. broader novelty/priority search and specialist opinion;
3. final bibliography reconciliation and verification of every source against the cited claim;
4. target-venue formatting, policy and AI-assistance disclosure review;
5. target-venue formatting, author approval, and external review of the completed PDF package.

Stage 4 remains partial pending independent external mathematical review, bibliography reconciliation, and venue-specific preparation. The final six-PDF production and visual inspection gate is complete. Stage 5 release/submission remains not started.

## 9. Final disposition

The repository's core Theorem IV claim and its declared scope are now consistently presented in the current summary documents. The older records are retained, with supersession notices where needed, rather than erased.

**Do not mark Gate 6.5 or the positive per-body part of Gate 6.6 completed.** Their open status is an intentional mathematical boundary, not an unfinished documentation task.


## 9 December 2026 — bibliography update

Theorem V prior-art work added four verified entries to `paper/references.bib`: Smale (1958), Sarychev (1991 English translation), Lerario–Mondino (2019 journal version), and Caponio–Masiello–Suhr (2025). The BibTeX file now contains 30 entries after also adding Carbery–Christ–Wright (1999) for sublevel estimates and Hatcher (2002) for standard homotopy-group computations. The integrated Markdown article still requires bibliography-key reconciliation and a final typeset bibliography; no claim is made that every entry is cited in the current manuscript.


## Current-state addendum — 9 December 2026

**Live snapshot at the first correction pass:** branch Alpha, HEAD 722770c0dc75de78c08d05d4fc58cd25026d5df5. The PDF-generation commit is 713550d9510e47acad62fa0c4b67c2dd0c437e75; the current Alpha HEAD after final documentation synchronization is 292804f54fd1a62062f7e248a11da1de8bc39bff. The repository default branch is Alpha, and the live branch listing returns only Alpha. The repository tree contains 122 entries (files and directories). The six theorem-specific/master .text sources and six corresponding PDFs are present. The earlier inventory above describes commit 1ad9ab11739c60db4e9426982da63a850c4a0e25; its statements that no workflow, no tests, and no PDFs existed are historical facts about that earlier snapshot, not the current tree.

### Current production state before this correction commit

- The Alpha-only Pandoc/XeLaTeX workflow is active.
- The previous successful run 48251003580 passed 26 tests and generated six PDFs totalling 159 pages.
- The artifact was uploaded and the generated PDFs were committed to Alpha.
- A contact-sheet scan and targeted full-size checks had been recorded, but this deeper audit found defects missed by that acceptance pass: two Theorem I equation-led prose lines were incorrectly rendered as full display math; Theorem I/II had empty TOC pages; and automatic section numbering introduced spurious 0.1 prefixes over manually numbered headings.
- The root README had a duplicate control-documents heading and a stale PDF-readiness paragraph. The manuscripts README, theorem workspace READMEs, research index, cross-document audit, and active production plan still contained pre-build "PDF not created/pending" statements. The mathematical typesetting standard itself contained a duplicated/truncated copy.
- Theorem I and the master source contained identical equation-led prose lines. The master includes the full Theorem I–IV source chapters exactly; Theorem V's integrated chapter uses link-formatting differences that must not alter its mathematical content.

### Corrections in this pass

The prose/math adapter now rejects equation-led lines containing ordinary explanatory prose, while leaving the inline-math pass available for the actual equation fragments. Regression tests cover the exact Theorem I failure mode. Plain numbered section titles are promoted to PDF headings, and automatic section renumbering is disabled so the manually authored numbering remains authoritative. The two affected Theorem I passages are explicitly separated into display mathematics and ordinary prose in both the individual source and the master copy. The duplicated/truncated typesetting standard is replaced with one complete standard. The READMEs, research index, status board, and manuscript plan now distinguish the previous successful PDF build from the corrected replacement build.

### Verification boundary

This is a repository structure, source-consistency, typesetting, and documentation audit. It is not a complete independent mathematical referee report. It does not certify every proof line, establish novelty, or replace external specialist review. Theorem II's priority, the Theorems I–V specialist review, bibliography reconciliation, and venue-specific publication checks remain open. No branch, PR, tag, release, DOI, or external submission was created by this audit.


## Final corrected production addendum — 9 December 2026

The second corrected build completed successfully on Alpha.

- Workflow run: 48273918125 (run 71), conclusion success.
- Regression suite: 29 tests passed.
- Six PDFs: Theorem I 11 pages; Theorem II 11; Theorem III 13; Theorem IV 22; Theorem V 31; master 90; total 178 pages.
- Artifact: 16267883550 (842,344 bytes; expires 23 December 2026).
- Generated-PDF commit: 713550d9510e47acad62fa0c4b67c2dd0c437e75.
- PDF checks: A4 pages; embedded Latin Modern text/math fonts; no missing-glyph, overfull-box, or underfull-box warnings; no empty/near-empty pages.
- Visual checks: contact sheets reviewed across all 178 pages; targeted full-size inspection checked Theorem I's equation/prose separation and the master contents/body transition. Theorem I/II TOCs are populated, manual numbering is retained, and the master no longer duplicates the generated TOC with a second hand-written list.

The current repository is structurally and typographically reconciled at the production level. It is not mathematically referee-certified. Fresh end-to-end re-derivation of all theorem proofs, independent specialist review, novelty/priority assessment, and complete bibliography-to-claim reconciliation remain open.



## Mathematical verification and cross-document audit addendum — 9 December 2026

### Live branch and source reconciliation

- The live branch listing was checked again: **Alpha is the only branch**; default branch is Alpha. All changes in this pass were committed directly to Alpha. No branch, pull request, tag, release, DOI, or external submission was created.
- The five individual theorem manuscript sources were compared with the integrated master source. Theorem I, II, III and IV each occur exactly once as exact source substrings in the master. Theorem V differs in exactly two link-formatting lines (plain paths versus Markdown links); the chapter line counts differ by one because of this formatting. No mathematical prose difference was found in the line-by-line comparison performed.
- Theorem IV's master-manuscript status line was clarified: its component-classification proof was originally conditional on nonemptiness, and Theorem V Gate V5 supplies nonemptiness for every complete endpoint pair in the same declared model.
- A duplicated second Theorem V section heading/content block (both labelled section G) was removed from `mathematics/PROVEN_RESULTS_CATALOG.md`; the controlling Theorem V scope and review caveats remain in the first section.
- The new numerical-verification workspace is a sibling of `MASTER-MANUSCRIPT`, preserving the rule that the master output directory contains only its .text and .pdf files.

### New numerical test suite and its audit trail

- Executable code: `manuscripts/Mathematical-Verification/test_sabnam_formulas.py`.
- Separate workflow: `.github/workflows/verify-sabnam-mathematics.yml`.
- Protocol and limitations: `manuscripts/Mathematical-Verification/README.md`.
- Results: `manuscripts/Mathematical-Verification/NUMERICAL_VERIFICATION_RESULTS.md`.
- The exact code listing and successful result table are included in Appendix C of the master manuscript.
- Corrected baseline run: [48290658577](https://github.com/AssayFlux/Hypothesis/actions/runs/48290658577). The expanded seven-group suite passed in [run 48291687256](https://github.com/AssayFlux/Hypothesis/actions/runs/48291687256), with a repeat in [run 48291995029](https://github.com/AssayFlux/Hypothesis/actions/runs/48291995029); Python 3.14.4.
- Seven check groups passed: 84 tie-segment orthogonality/length samples; 101 samples of the segment-orbit quartic plus elliptic-period normalization; 240 support-minimum comparisons; 289 strict-chart grid points; three curvature points; three rectangle-holonomy checks; and two gauge-decomposition points.
- The first diagnostic run exposed a reversed derivative order in the test's implementation of (F_{ac}). It also exposed a workflow defect: `tee` masked the Python exit status because `pipefail` was absent. The formula implementation was corrected to the documented convention (F_{ac}=\partial_a A_c-\partial_c A_a); the workflow now uses `set -o pipefail`. The initial diagnostic run is explicitly recorded as superseded and invalid as a passing result. The corrected run passed with failure propagation enabled.
- Numerical checks are supplementary falsification tests. They do not prove theorems or validate global path-space/fibration arguments.

### Remaining audit findings and blockers

1. **Mathematical referee audit:** the code checks only selected support and local-connection identities. It does not independently reconstruct every step in Theorems II–V, particularly the segment-cycle holonomy and Theorem IV/V parameterized homotopy/fibration arguments. Those remain subject to a dedicated equation-by-equation hostile review.
2. **Bibliography reconciliation:** `paper/references.bib` is present and populated, and `CITATION.bib` / `CITATION.md` consistently identify the repository record without inventing a DOI. However, every bibliography entry has not yet been checked against publisher/DOI metadata and every theorem claim/citation has not yet been mapped to a supporting source. This remains open.
3. **Master PDF refresh:** Appendix C has been added to the canonical master .text source. The existing master PDF from run 48273918125 predates Appendix C and is therefore stale until the PDF workflow rebuilds it and the resulting pages are visually checked.
4. **Visual verification scope:** the prior 178-page production received contact-sheet review and targeted full-size checks. That is not equivalent to a fresh page-by-page mathematical symbol comparison of every PDF page against the canonical text; this stricter check remains open after the new appendix is typeset.
5. **External review and novelty:** no independent specialist referee report, exhaustive priority determination, or venue acceptance exists. No publication-readiness claim is made.

### Audit disposition

The repository structure, canonical source/master inclusion for Theorems I–IV, Theorem V link-only integration differences, selected numerical identities, and the new verification pipeline have been checked and documented. The whole project must **not** be described as fully mathematically audited or publication-ready until the remaining proof reconstruction, bibliography, and refreshed-PDF checks above are completed.



### Further typesetting audit — fenced code preservation

The first PDF containing Appendix C exposed an additional typesetting defect: the numbered-heading promotion pass ran inside fenced code blocks. Python statements beginning with numeric literals (for example `0.5 * ...`) were incorrectly promoted to Markdown headings in the printed code listing. The adapter now tracks and preserves fenced code blocks during heading promotion, and a dedicated regression test was added to `tests/test_typeset_manuscripts.py`. This issue was found by extracting and inspecting the actual master PDF text, not by relying only on the unit-test suite. The final rebuilt PDF must be checked to confirm the code listing is rendered literally.

The mathematical test program was expanded to include tie-segment orthogonality/constant length (84 parameter/sign cases) and the segment-orbit quartic/elliptic-period normalization. The expanded seven-group suite passes; see the current numerical results record. The exact code listing in master Appendix C was synchronized with the executable script.

The new PDF adapter regression increases the typesetting suite from 29 to 30 tests. The final workflow build and post-build PDF inspection are still pending at this addendum's creation.


### Code and bibliography integrity checks

- The Python source in `manuscripts/Mathematical-Verification/test_sabnam_formulas.py` was compared byte-for-byte with the fenced code listing in master Appendix C: **exact match** (8,627 characters after removal of unused helper code).
- `paper/references.bib` contains 33 entries with 33 unique BibTeX keys; no duplicate keys were found. This is a structural check only. Publisher/DOI metadata validation and claim-to-reference coverage remain open.


### Appendix C table and final-build correction

The first 30-test PDF rebuild attempt (run 48292030962) correctly failed at the canonical-source lint: the new results table contained literal backslash-n text instead of actual Markdown line breaks. This was a documentation-generation error, not a mathematical test failure. The two affected tables in the master source and numerical results record were corrected to use real newlines. The independent seven-group numerical workflow passed again in run 48292652213. The subsequent PDF build is being rerun against the corrected master source; no stale PDF is to be treated as final.


### Final Appendix C visual check

The cleaned numerical-test listing was rebuilt into the master PDF. The latest successful six-PDF production after code-list compaction produced a 96-page master PDF (total six-PDF set: 184 pages). The new Appendix C occupies five code-listing pages after its results page; contact-sheet review confirmed the numbered-code-line corruption is gone, the code is monospaced and readable, and the appendix/master end markers appear together on the final page rather than leaving a near-empty trailing page. A4 page size and embedded Latin Modern text/math/monospaced fonts were confirmed. The six-PDF artifact is retained by the workflow for 14 days. Final master metadata is being synchronized to the latest successful numerical run in the next Alpha-only build.


### Updated live inventory

At the latest recursive Alpha tree inspection before the final PDF metadata rebuild, the repository contained 127 tree entries: 104 files and 23 directories (not truncated). The earlier 122-entry count remains a historical pre-verification-workspace snapshot. The live branch list still contains only Alpha.


### Final Alpha build closure

The final manuscript rebuild completed successfully in [workflow run 48293994655](https://github.com/AssayFlux/Hypothesis/actions/runs/48293994655). The run passed 30 typesetting tests and rebuilt six A4 PDFs: Theorem I 11 pages, II 11, III 13, IV 22, V 31, master 96 (184 total). The final artifact is 16277518655. The master Appendix C now records the expanded seven-group numerical suite's latest passing run and contains the exact synchronized Python source. The final code listing is visually readable, the earlier numbered-code-heading defect is fixed, and the master/end-of-appendix markers are together on the final page.


## Figure-integrated Alpha production verification — 9 December 2026

The figure-integration correction has now passed its first complete Alpha build. Workflow [48302050214](https://github.com/AssayFlux/Hypothesis/actions/runs/48302050214) completed successfully on source commit `d39bd196a74bd83aa00ef3d7cb7858dda952cb63`; the workflow-generated PDF commit is `e156a287ec18510f4a3e8012fe0b6da5f8df228f`. The run passed **32 typesetting tests**, converted the five SVG figures, built all six canonical manuscript PDFs, uploaded artifact `16283402601` (1,110,412 bytes), and committed the six manuscript PDFs directly to Alpha. Build log sizes: I 79,554 B; II 78,611 B; III 96,049 B; IV 137,593 B; V 184,248 B; master 472,793 B.

The artifact upload originally matched eleven PDFs because the recursive glob also included five temporary vector-PDF figure conversions. The build workflow is being narrowed to upload exactly the six canonical manuscript PDFs. A figure-only edit also did not previously trigger the build; the workflow is being amended to watch `manuscripts/figures/*.svg`, with regression tests for both behaviours.

**Verification boundary:** this run proves successful conversion, typesetting, upload, and Alpha commit. The newly figure-integrated PDFs have not yet received a fresh visual page-by-page inspection in this audit. Do not infer that visual review occurred from the artifact's existence. The previous 178/184-page contact-sheet reviews apply to earlier PDF revisions, not this figure-integrated build.


## Bibliography reconciliation update — 9 December 2026

The five theorem-specific numbered reference lists are now mapped to the central `paper/references.bib` by `paper/theorem_bibliography_crosswalk.json`. The audit found three previously unmapped items: Bäsel (2018), Bäsel–Dirnböck (2015, arXiv:1503.07399), and Borisov–Mamaev–Bizyaev (2013). Their BibTeX entries have been added. The central bibliography now has 36 entries; the crosswalk maps 39 theorem-reference positions across I–V. A new standard-library regression test checks unique BibTeX keys, contiguous numbered lists, and existence of every mapped key.

The three additions were checked against the journal's primary PDF/catalogue, the arXiv record, and the Russian Journal of Nonlinear Dynamics publisher record. This closes the missing-key and theorem-list mapping defect, **not** the full bibliographic audit: all 36 records still require field-by-field publisher/DOI verification, and every claim still requires a substantive source-support review. The first CI run (48303335259) correctly failed because the test expected an unnumbered REFERENCES heading, while the manuscripts use numbered headings. The test has been corrected to parse the actual numbered heading; the corrected regression is pending a fresh Alpha run.


## Theorem VI repository audit addendum — 9 December 2026

The repository now includes a sixth theorem-specific source, a dedicated proof dossier, a parity–itinerary corollary, one additional SVG figure, and a seven-PDF build configuration (six theorem manuscripts plus the integrated master). Theorem VI is a formal finite-mode specialization of established hybrid Skorokhod path-space topology; Broucke–Arapostathis (2002) directly anticipate the discrete visited-location itinerary invariant. Theorem VI is not represented as a novel general J1 theorem. The crosswalk now covers 44 theorem-reference positions against 40 unique BibTeX keys. The final-source seven-PDF build and visual review are pending. The previous I–V theorem audit remains the controlling internal proof-status record for those results; independent specialist review, complete field-by-field bibliography validation, and full priority search remain open.


## Theorem I–II verification addendum — 9 December 2026

Theorem I's near-tie support-margin estimate is now proved analytically and regression-tested over 20,000 deterministic direction pairs and 19,222 branch-stability perturbations. Theorem II's body-angular-velocity to quaternion lift convention is now independently regression-tested with a 4,096-step RK4 reference integration; support closure and the negative SU(2) endpoint sign pass at 1e-9 tolerance. GitHub Actions run 48308834756 passed and artifact 16287197003 contains the code and JSON records. This does not close external proof review, full-cycle translation priority, or production-integrator work.
