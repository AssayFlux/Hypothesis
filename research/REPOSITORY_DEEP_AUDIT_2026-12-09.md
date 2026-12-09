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
