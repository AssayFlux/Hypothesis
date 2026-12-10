> **Historical checkpoint:** this adversarial review was prepared on 8 December 2026, before Theorem IV's Gate 5 completion. Any statement below that Theorem IV remains open describes that checkpoint and is superseded by the 9 December canonical proof. The critical independent-review recommendations remain active.

# Adversarial proof review and manuscript-hardening record — Stage 4

**Date:** 2026-12-08  
**Repository:** `AssayFlux/Hypothesis`, canonical branch `Alpha`  
**Author:** Md Safarujjaman  
**Review type:** internal hostile-reader audit and source-level hardening. This is not an external referee report, peer review, or a claim that the author has independently verified every proof.

## 1. Executive disposition

The current Theorem III proof was re-read as a hostile reader against its exact statement, Appendix A, independent proof audit, theorem series, claim register, equation ledger, foundations and path-space definition.

**No decisive counterexample or fatal contradiction was found in the checked winding-1/winding-3 construction.** The proof is internally coherent under its stated hypotheses, but its most delicate steps remain high-risk and should receive an independent specialist review before submission.

Stage 4 is **PARTIALLY COMPLETED — internal audit and source-level hardening recorded; external specialist review and final typeset-PDF inspection remain outstanding**. It would be misleading to mark the full stage complete because its PDF and independent-review exit criteria have not been met.

## 2. Hostile-reader checklist

| Audit item | Result | Evidence / limitation |
|---|---|---|
| Exact theorem scope and endpoints | PASS | Theorem III is only the specified winding-1/winding-3 pair, with fixed complete SE(3) endpoints. |
| Initial support mode and contact pose | PASS | At q0=e1, Δ=-1; b1=(-1,-1/2,0), R0 b1=(0,1/2,-1), p0=n gives zero contact gap for unit radius. |
| Integer-loop translation closure | PASS | The explicit velocity integrates to zero over each integer turn; both loops return to the same complete pose. |
| SU(2) lift parity | PASS | The fixed initial lift ends at (-1)^k I; k=1 and k=3 have the same terminal lift. This is standard covering theory, not novelty. |
| Based orientation homotopy | PASS, algebraically checked | Quaternion stereographic formula has unit norm and exact s/t boundary values; product with Z_n(2πt) gives the exact boundary loops. |
| Relative transversality | CONDITIONAL STANDARD STEP | A relative perturbation can be made transverse while fixing a strict boundary collar. The proof must retain this hypothesis; arbitrary unperturbed homotopies are not covered. |
| Tie hypersurface regularity | PASS under model identities | On Δ=0, ∇_{S²}Δ=-d and ||d||=√3, so the lifted tie set in SO(3) is a regular hypersurface. |
| Morse tie-zero classification | PASS under genericity | A Morse projection of the compact 1-manifold preimage yields only simple crossings and nondegenerate folds for fixed homotopy parameter. |
| Singular-density integrability | PASS with stated local normal forms | Exponents 1/4 and 1/2 are locally integrable. The uniform fold-neighborhood estimate is the key continuity estimate. |
| Inverse time-change regularity | PASS, but delicate | Simple zeros give inverse order 4/3; folds give order 2. The derivative extends continuously by zero for each fixed parameter. Joint continuity of this derivative in (s,t) is not claimed or needed for the stated uniform C0 family topology. |
| Boundary collars | PASS if chosen as stated | The cutoff must be identically one on the entire s-projection of the tie preimage and transition only inside tie-free collars. |
| Point-mode translation lift | PASS under bounded smooth orientation family | Active support points are bounded; pointwise convergence away from finitely many limiting tie times plus dominated convergence gives L1 convergence of velocities and uniform convergence of integrated translations. |
| Contact preservation | PASS | Differentiating the support gap on strict modes gives zero; continuity carries the equality across isolated ties. |
| C1 regularity at isolated ties | PASS under Lipschitz lift | The time-change derivative vanishes at the actual tie preimage; bounded one-sided translation velocity then gives zero derivative and continuous zero-twist matching. |
| Exact rectangle holonomy | PASS, symbolic identity check | The one-form decomposition and determinant identity were independently simplified. The exact displacement is α(-sinδ, cosδ-1). |
| Two-direction span | PASS for 0<δ≤0.04 | Determinant is 2 sinδ(1-cosδ)>0. |
| Shrinking correction loops | PASS asymptotically | With δ=||D||^(1/3) near D=0, the solved widths are O(||D||^(1/3)); all correction loops shrink uniformly to the constant path. |
| Uniform chart containment | PASS if finite subdivision N is chosen from the global bound | D is continuous on compact [0,1], so the widths are bounded and one finite N suffices. |
| C1 concatenation | PASS slice-by-slice | Smoothstep rectangle edges and terminal flattening of the base path give zero twist at each join. The topology required of the family is uniform C0, not continuity in C1 norm. |
| Complete SE(3) endpoint correction | PASS algebraically | Translation correction is -D(s), while every rectangle returns orientation to the base orientation. |
| Boundary path preservation | PASS | D(0)=D(1)=0, so the correction is constant on both original boundary loops. |
| Theorem IV completeness | NOT CLAIMED | Equal-parity injectivity and topology comparison remain open. |

## 3. Independent algebra checks performed

The local translation one-form was checked by differentiating
\[
Phi(a,c)=\tfrac12\cos a(\sin c,-\cos c).
\]
The residual coefficients are
\[
A_a-\partial_a\Phi=(\sin c,-\cos c),\qquad
A_c-\partial_c\Phi=(0,0).
\]
The determinant of the two correction vectors simplifies to
\[
\det[v(\delta),v(2\delta)]
=2\sin\delta(1-\cos\delta).
\]
These checks confirm the written algebraic identities but do not replace the analytic proof of the homotopy or establish priority.

## 4. Issues and residual risks

### R1 — External specialist review absent (BLOCKER for full Stage 4)
The proof's hardest analytic steps are the parameterized fold estimate, continuity of the inverse singular-density reparameterization, and the interaction of the tie-stopped translation lift with the correction concatenation. An independent geometer/control theorist should attempt to break these steps. Internal AI-assisted checking is not peer review.

### R2 — Lawson–Kizil may subsume a reformulated path-space result (CRITICAL BLOCKER for novelty clearance)
The full author proof of Lawson–Kizil (2017) is now inspected. Definition 2.2 requires closure under concatenation, affine reparameterization and restriction. Theorem 3.5 gives endpoint-only classification when a global selection exists; Proposition 3.7 gives a partial-selection version; Theorem 6.15 identifies the admissible homotopy path space of a completely nonholonomic smooth differential system with the ordinary simply connected cover. This is a direct theorem-level comparator, not merely a conceptual one. The current SABNAM family is globally C1 and not known to be closed under arbitrary concatenation; the tie set changes the allowed instantaneous velocity rule, so no single smooth bracket-generating distribution has been exhibited. These differences may block direct application, but this has not been proved. A reformulation as endpoint-flat or piecewise-smooth trajectories could change the comparison. Novelty remains unresolved.

### R3 — Manuscript is a Markdown draft, not a visually inspected final PDF (BLOCKER for Stage 4 exit)
The source is not yet a journal-typeset PDF. No page-by-page PDF inspection, final figure inspection, or submission-ready source bundle is claimed.

### R4 — Bibliography needs final venue-level reconciliation
The primary records checked for the sources in the Stage 3 matrix support the bibliographic metadata listed there. Before submission, verify every in-text citation, full author list, DOI, volume, issue, page range, and journal-specific style against the primary publisher record. Some sources are currently cited in the literature audit but not yet integrated into the manuscript's numbered bibliography.

### R5 — Scope boundary must remain explicit
Theorem III is one pair only, not a classification. It concerns prescribed-control no-slip point-mode paths, with spin about the support normal allowed; it is not classical no-slip-and-no-spin rolling and not force-driven dynamics. Theorem IV remains open.

### R6 — Path-space topology is intentionally weak
The family is continuous in uniform C0 topology while each slice is globally C1. No continuity in the C1 norm is established. The theorem statement and every abstract/summary must preserve this distinction.

### R7 — Numerical/symbolic checks are not proofs
The determinant and one-form simplifications are algebra checks only. The relative transversality theorem, parameterized L1 estimate, and pathwise regularity arguments need written hypotheses and a human referee's scrutiny.

### R8 — Admissible-family closure and possible reduction (CRITICAL RESEARCH TASK)
The declared globally C1 finite-schedule path family is not automatically an admissible family in Lawson–Kizil Definition 2.2: arbitrary concatenation of two C1 paths may create a velocity mismatch at the join, so the concatenation may fail to be C1. Their Theorem 6.15 applies to trajectories of a completely nonholonomic smooth differential system and a piecewise-smooth admissible family. SABNAM's tie-stratified velocity constraint has not been represented by such a single smooth distribution. Before submission, either prove a precise non-applicability result, or reformulate the path family (for example, with endpoint-flat or piecewise-smooth paths) and establish equivalence with the current theorem.

## 5. Objection / response log

| Objection | Response | Disposition |
|---|---|---|
| The original direct cumulative tie-stop formula did not force zero speed at the composed path's actual tie preimages. | It is explicitly withdrawn and replaced by the inverse singular-density construction. | Corrected; retain the correction history. |
| A tie can be a nontransverse grazing contact rather than a simple crossing. | The relative genericity step makes such contacts nondegenerate folds; the inverse increment is quadratic and the inverse derivative is zero. | Addressed under the stated Morse hypothesis. |
| A translation correction might fail when D(s) approaches zero. | The two-vector basis degenerates at δ=0, but choosing δ=||D||^(1/3) makes the solved widths O(||D||^(1/3)); correction loops shrink to constants. | Addressed by the asymptotic estimate. |
| A fixed-duration correction interval could destroy continuity as D→0. | The correction interval shrinks with ε(s), while the base time change tends uniformly to identity. | Addressed in uniform C0 topology. |
| The proof might accidentally change the original boundary loops. | The correction vanishes at s=0,1 and the time-change cutoff is identity in the boundary collars. | Addressed; verify in final source. |
| Theorem III might be read as a full classification. | Theorem series and status board retain the pairwise scope; Theorem IV remains open. | Editorial control required. |

## 6. Manuscript-hardening actions required before submission

1. Integrate the Stage 3 claim-to-prior-art matrix into the manuscript's prior-work discussion and bibliography.
2. Add a clear statement that the family is continuous in uniform C0 topology while each slice is globally C1; do not imply C1-topology continuity.
3. Add a precise limitation paragraph on Boarotto–Lerario and Lawson–Kizil, including why their theorems are not yet shown to imply the SABNAM result.
4. Have an independent specialist check the fold normal form, L1 estimate, inverse derivative, translation lift and concatenation.
5. Typeset the manuscript and inspect every PDF page, equation, figure, link, reference and page break.
6. Reconcile the final bibliography and any AI-assistance disclosure with the chosen journal's current policy.

## 7. Stage 4 disposition

**Internal adversarial audit:** COMPLETED for the specific Theorem III construction and current source files.

**Source-level hardening:** COMPLETED to the extent recorded by this report and the updated manuscript prior-work section.

**Full Stage 4 exit criteria:** NOT YET SATISFIED. External specialist review and page-by-page final PDF inspection are still required. No submission-ready or peer-reviewed claim is made.

**No mathematical status change:** Theorem I remains proved under its model; Theorem II remains derived with novelty unresolved; Theorem III remains proved for one specified pair pending external specialist review; Theorem IV remains open.


## 9 December 2026 — follow-up adversarial disposition

A formal primary-text applicability audit has been added at [FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md](FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md). It resolves the previous vague “closure/reformulation” note into explicit mathematical obligations:

1. The all-globally-(C^1) path family is not closed under arbitrary concatenation, as shown by an explicit matching-endpoint example with unequal one-sided derivatives.
2. Endpoint-flatness is insufficient by itself because the class is not stable under restriction to interior subintervals.
3. A piecewise-(C^1) enlargement is a plausible admissible-family candidate, but its exact mode/junction rules, topology, time-reversal properties and relation to the globally-(C^1) fixed-endpoint space must be proved; no equivalence is assumed.
4. Lawson–Kizil Theorem 3.5 requires a continuous global selection; their Theorem 6.15 requires a completely nonholonomic smooth differential system. Neither hypothesis has been supplied.
5. Boarotto–Lerario's result requires a smooth affine control system with bracket generation and (W^{1,p}) topology; no SABNAM reduction or topology comparison is proved.

**Internal source-level review status:** the theorem-level prior-art objection has been made precise and is no longer described merely as an unexplained “closure issue.” **It is not resolved in the stronger sense of proving a valid reduction or proving universal non-applicability.** This distinction is now explicit in the manuscript and research record.

No new proof claim has been added. Theorem III remains pairwise; Theorem IV remains open. Independent human specialist review and final typeset-PDF page inspection remain outstanding, so Stage 4 remains **PARTIALLY COMPLETED**.


## 9 December 2026 — bibliography consistency check

A source-level bibliography pass identified and corrected two manuscript issues:
- The Boarotto–Lerario (2017) entry appeared twice; the duplicate was removed and subsequent list numbers were corrected.
- Dirnböck–Stachel's venue title was corrected to *Journal for Geometry and Graphics*, and the volume/issue metadata was made explicit as 1(2), 105–118, consistent with the primary PDF record.

Selected DOI and primary-record metadata were cross-checked for the oloid, geometric-phase, rolling, and hybrid-control references. This is a source-level consistency pass, not a final journal-style bibliography audit: all citations, venue formatting, and target-journal reference requirements still need one final pass after a venue is selected.


## 9 December 2026 — second Appendix A read-through

Appendix A (A.1–A.6) and the Theorem 8 statement were re-read against the current manuscript after the prior-art edits. The pass specifically rechecked:

- the quaternion normalization and fixed boundary values in the based orientation homotopy;
- regularity of the support tie hypersurface and the relative transversality/Morse reduction to simple and fold zeros;
- the (|f|^{-1/4}) density, local integrability at simple/fold zeros, the stated uniform small-neighborhood estimate, (L^1)-continuity, inverse continuity and zero derivative at ties;
- the point-mode contact-gap derivative and the dominated-convergence argument for the translation lift;
- the exact rectangle displacement, determinant sign/nonvanishing, bounded subdivision count and shrinking-width estimate;
- zero-twist joins, exact full (SE(3)) endpoints, preservation of the original boundary loops, and the stated uniform-(C^0) (not (C^1)) family continuity.

No new decisive counterexample or fatal contradiction was identified in this read-through under the proof's declared hypotheses. This is an internal consistency check, not independent mathematical validation. The fold estimate, parameter dependence of the inverse reparameterization, and the exact translation-correction construction remain the highest-value points for a specialist referee to verify independently.

**Proof status unchanged:** Theorem III remains proved for the specified pair in the current internal proof record; Theorem IV remains open. No novelty, peer-review or submission-readiness status is upgraded.


## Final status supersession — 9 December 2026

Theorem IV was subsequently proved at its exact declared finite-schedule, globally C1, uniform C0 scope in the integrated manuscript and canonical Gate 5 proof record. This does not resolve novelty/priority or replace independent human specialist review. Gate 6.5 infinite-switch/Zeno classification remains open; the former distance-to-K regularization lemma is withdrawn. Convexity-alone transfer is refuted, while a positive second-body theorem remains open. See [RESEARCH_INDEX.md](../RESEARCH_INDEX.md).
