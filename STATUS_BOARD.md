# Mathematical Research Status Board

**Research version:** `v0.1.0`

**Canonical repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`  
**Research title:** SABNAM: A Mathematical Framework for Hybrid Rolling Geometry, Geometric Phase, and Constrained Path-Space Topology  
**Author:** Md Safarujjaman  
**Last reviewed:** 2026-12-09  
**Controlling policy:** [GOVERNANCE.md](GOVERNANCE.md)

This board is the authoritative high-level status. A result's status is limited to the exact model, hypotheses, path space and examples stated in its proof record. Every status below is controlled by the corresponding mathematical definitions and proof audits in this repository.

## Overall programme

| Workstream | Status | Meaning |
|---|---|---|
| Mathematical foundations and notation | **ESTABLISHED** | Core geometric, kinematic and path-space conventions are documented |
| Core geometric support model | **PROVED** | Convex-hull support analysis under declared conventions |
| Local point-contact connection | **DERIVED — LOCAL CHART** | Exact one-form, gauge potential, curvature and rectangle holonomy; global continuation open |
| Algebraic state transport | **STANDARD REFERENCE MODEL** | Pauli/SU(2) conjugation and reversibility; no novelty claim |
| Conditional connection transport | **PROVED CONDITIONALLY** | Curvature, path holonomy and ODE properties for a specified regular connection; no physical connection selected |
| Reduced oloid Lagrangian | **DERIVED — SUPPLEMENTARY MODEL** | One-coordinate equations under explicit mass and persistent two-contact assumptions; separate from Theorems I–IV |
| Segment-stratum kinematics | **DERIVED** | Exact orbit and constrained flow derivations are recorded |
| One-cycle holonomy | **DERIVED; NOVELTY UNRESOLVED** | Model-specific calculation audited; priority comparison remains incomplete |
| Restricted hybrid homotopy | **PROVED FOR ONE PAIR** | One specified winding-1 / winding-3 pair only |
| Full hybrid path classification | **INTERNAL PROOF DOSSIER COMPLETE** | Theorem IV gives the two-component classification; Theorem V's V5 construction supplies nonemptiness for every endpoint pair. Independent specialist review remains open |
| Publication novelty | **UNRESOLVED** | Broader prior-art comparison remains required |
| Cryptographic application/security | **NOT ESTABLISHED** | No hardness or security theorem |

## Theorem board

| ID | Result | Current status | Scope / blocker |
|---|---|---|---|
| I | Point-or-segment support-face classification and near-tie stability | **PROVED; MARGIN BOUND ADDED** | Declared oloid convex-hull model; 3r-Lipschitz support-gap bound controls branch stability, not active-point coordinates near zero projection |
| II | Segment-stratum flow and exact one-cycle holonomy | **DERIVED; NOVELTY UNRESOLVED** | Standalone RK4 quaternion-lift regression confirms the body-angular-velocity/SU(2) sign convention; Dirnböck–Stachel (1997) Theorem 4 already gives an explicit rolling pose matrix and centre path; the SABNAM displacement may be derivable from it. Exact equivalence/priority remains unresolved; no production orbit integrator is claimed |
| III | Restricted endpoint-preserving hybrid homotopy | **PROVED FOR ONE PAIR** | Winding-1 and winding-3 loops in the no-slip-only point-mode model (normal spin is allowed); not a no-slip-and-no-spin theorem; internal inclusion audit is recorded, external specialist review remains desirable |
| IV | Full fixed-endpoint hybrid path classification | **INTERNALLY PROVED; NONEMPTY FOR EVERY ENDPOINT PAIR VIA V5** | Exactly two components, distinguished by relative orientation parity, in the declared finite-schedule globally (C^1), uniform (C^0) model; independent review open |
| V | Weak homotopy type of the hybrid support-contact path space of the oloid | **INTERNAL PROOF DOSSIER COMPLETE; REVIEW OPEN** | Weak equivalence with the ordinary orientation path space for every complete endpoint pair, including tie endpoints; V5 is Serre, not Hurewicz; novelty unresolved |
| VI | Mode-itinerary rigidity and compactness in synchronized hybrid J1 | **INTERNALLY PROVED; GENERAL MECHANISM PRIOR ART** | Broucke–Arapostathis (2002) already encode visited-location itinerary discretely; Theorem VI gives the SABNAM fold application and parity–itinerary necessary invariant, not a complete classification |

## Theorem V — internal proof dossier and review status

Theorem V's internal proof dossier is assembled at its declared scope; Gates V0–V6 have internal proof records. This is an internal mathematical disposition, not independent specialist verification: model reconciliation, polynomial tie-stopping, strict-chart rectangle identity, uniform small-translation steering, tie-inclusive local endpoint steering, endpoint Serre fibration, and weak homotopy equivalence. The controlling proof map is [THEOREM_V_HOMOTOPY_TYPE_OF_NO_SLIP_OLOID_PATH_SPACE_PROGRAMME_2026-12-09.md](research/theorem/THEOREM_V_HOMOTOPY_TYPE_OF_NO_SLIP_OLOID_PATH_SPACE_PROGRAMME_2026-12-09.md). Individual proofs: [V1](research/theorem/THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md), [V3](research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md), [V4](research/theorem/THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md), [V5](research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md), and [V6](research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md). V2 is established in the V3 record.

**Model boundary:** this is the hybrid support-contact path space of the oloid convex hull, not the classical simultaneous two-contact one-degree-of-freedom rolling model.

**Current boundary:** V5 is argued as a Serre fibration; no Hurewicz upgrade is claimed. The internal hostile-reader audit is complete ([report](research/theorem/THEOREM_V_INTERNAL_HOSTILE_READER_AUDIT_2026-12-09.md)); independent specialist verification, exhaustive novelty/priority assessment and publication hardening remain outstanding. The targeted literature review is [THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md](research/THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md). The cross-file audit and publication gates are in [THEOREM_V_DEEP_AUDIT_AND_DOCUMENTATION_RECONCILIATION_2026-12-09.md](research/theorem/THEOREM_V_DEEP_AUDIT_AND_DOCUMENTATION_RECONCILIATION_2026-12-09.md).

## Theorem IV proof gates — reassigned architecture (9 December 2026)

The previous A–F labels are superseded. The path-space definition is Gate 0; the proof obligations are separated from optional topology extensions. The full review and dependency analysis is in [THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md](research/theorem/THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md).

| Gate | Task | Status |
|---|---|---|
| 0 | Freeze the exact path-space definition, contact law, tie rule, finite schedule, endpoints and uniform (C^0) topology | **COMPLETE** |
| 1 | Prove relative orientation parity invariant | **PROVED** |
| 2 | Remove positive-duration segment intervals by fixed-complete-endpoint admissible homotopy | **PROVED — explicit two-stage connector-retrace collar recorded** |
| 3a | Translation-lift continuity for jointly continuous, tie-compatible velocity families | **PROVED CONDITIONALLY** |
| 3b | Exact arbitrary-base translation correction | **PROVED POINTWISE; PARAMETRIC USE RELATIVE TO RETRACE COLLAR** |
| 4 | Represent both relative orientation parities whenever the path space is nonempty | **PROVED** |
| 5 | Equal-parity injectivity for arbitrary admissible paths | **PROVED — Gates 5.1–5.6 closed** |
| 6 | Topology and regularity extension audit | **AUDIT COMPLETED — SUBGATES MIXED** | The bounded audit is documented; this does not mean every optional extension is proved. See the subgate table immediately below. |

### Gate 6 sub-gates — explicit closure status

| Sub-gate | Scope | Status |
|---|---|---|
| 6.1 | Induced C1 topology on the same finite-schedule globally C1 path set | **PROVED** |
| 6.2 | Induced W1p topology, 1≤p≤∞, on that same underlying set | **PROVED**; not a merely-W1p enlarged class |
| 6.3a | Pose-only Skorohod J1 on continuous pose paths | **PROVED** equivalent to uniform topology |
| 6.3b | Mode-labelled hybrid J1 | **PARTIALLY CLOSED BY THEOREM VI**; itinerary invariant proved, full classification remains open |
| 6.4 | Finite-corner finite-schedule piecewise-C1 enlargement | **PROVED** by corrected piecewise-cubic time change |
| 6.5 | Infinite-switch/Zeno regularization and component classification | **OPEN**; former distance-to-K lemma withdrawn |
| 6.6 | Other convex rolling bodies | Convexity-alone transfer **REFUTED**; positive transfer to a specified second body **OPEN** |

**Interpretation:** Gate 6 as a *bounded audit* is complete because the subquestions have been classified and their proof boundaries documented. Gates 6.5 and the positive per-body part of 6.6 are not completed theorems. The controlling record is [THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md](research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).

**Gate 5 sub-gates:** (5.1) boundary tie-stopping by monotone integral reparameterization **PROVED** (arbitrary finite-order isolated ties; segment-interval junctions); (5.2) relative orientation homotopy with exact boundary paths **PROVED** by the S³ lift; (5.3) relative tie genericity **PROVED** for reduced finite-schedule boundaries, with simple/fold interior events and finite slices; (5.4) parameterized tie-stopping through simple/fold events with boundary-damped density **PROVED**; (5.5) joint angular-velocity continuity and translation lift **PROVED**; (5.6) exact translation correction and boundary gluing using endpoint-pause and connector-retrace collars **PROVED**.

**Classification logic:** if the path space is nonempty, Gates 1 and 4 give at least two components. Gate 5 establishes that equal-parity paths are connected and hence yields exactly two components. Gate 6 is now completed as a bounded audit: same-set C1 and W1p classifications, pose-only J1 equivalence, and finite-corner extension are proved. Mode-labelled J1, infinite-schedule/Zeno classification, and other-body generalization remain separate open problems.

Gate 3a is conditional exactly as stated; uniform (C^0) continuity alone does not control angular velocities. Gate 3b's pointwise existence must not be mistaken for a family converging to the constant loop: with a fixed connector, its zero-vector member is the connector retrace. The explicit two-stage collar in Gate 2 handles this boundary behavior. Theorem IV is now **PROVED**, conditional on the declared path space being nonempty; its component set is in bijection with \(\mathbb Z_2\). The full Gate 5.4–5.6 proof is linked in the 9 December 2026 proof addendum.

## Five-stage publication execution plan

**Control rule:** Execute one stage at a time. Do not start the next stage until the current stage's deliverables have been checked against its exit criteria and its actual result has been recorded here. All work is direct to `Alpha`; no new branch, pull request, or parallel canonical repository is permitted.

### Stage 1 — Canonical research audit and consistency control

**Objective:** Establish one internally consistent source of truth before changing the mathematical substance.

**Directions**
1. Read the governance rules, status board, theorem series, proof register, equation ledger, Theorem III audit, Theorem IV path-space document, novelty audit and manuscript.
2. Compare every theorem and gate label across those documents. Resolve duplicate IDs, conflicting statuses, stale references and incompatible regularity/topology conventions.
3. Preserve every mathematical argument and correction history. Do not erase a failed proof; mark it withdrawn and point to the corrected construction.
4. Freeze the exact theorem statements and model scope intended for the first manuscript. Historical control rule: keep Theorem IV open unless its completeness proof actually passes; the proof later passed the internal Gate 5 closure and remains subject to independent review.
5. Verify the remote tree, file links, branch count and resulting commit after each coherent change.

**Deliverables**
- One canonical theorem/gate numbering scheme.
- Reconciled claim register and status board.
- Explicitly recorded proof dependencies and open blockers.
- A stage-completion record with changed files and commit identifiers.

**Exit criteria**
- No contradictory status for the same mathematical claim.
- No duplicate claim counted as a separate theorem.
- Theorem III and IV regularity, endpoint and topology conventions agree across the board, register and detailed proof records.
- Every claimed proof status points to an actual proof record.

**Status:** **COMPLETED** — 2026-12-08. Gate numbering A–F is normalized; HOM-08 is the canonical proved segment-removal claim; HOM-11 is withdrawn only as a duplicate register entry; Theorem III's path-space inclusion statement is reconciled with the detailed disposition. Theorem III remains pairwise only; Theorem IV was still open at that historical checkpoint and was subsequently proved. Verification commits: gate-record reconciliation `d155ced398985d5c1bb6d66e11c702ce6455831c`, claim-register reconciliation `db8183173ed276e85ea6c4fa50e65dec20a227c2`, and this board/plan commit is recorded in the repository history.

### Stage 2 — Proof consolidation and mathematical verification

**Objective:** Make the selected first-paper result mathematically self-contained, with Theorem III as the principal candidate and Theorems I–II only as supporting model/results.

**Directions**
1. Freeze the exact theorem statement, all quantifiers, model/radius, support plane, initial pose, contact modes, allowed switches, regularity, topology and complete (SE(3)) endpoint conditions.
2. Put every essential proof step into the manuscript or its formal appendices; internal audit documents may support traceability but must not be required for a reader to reconstruct the proof.
3. Audit the based orientation homotopy, transversality/Morse hypotheses, tie-zero classification, corrected inverse-singular-density reparameterization, global (C^1) regularity, point-mode no-slip lift, exact translation rectangle corrections, subdivision bounds, and fixed-boundary contractions.
4. Verify all degenerate cases, endpoint collars, continuity assertions and dependence on the homotopy parameter. Explicitly separate proved lemmas from assumptions invoked by the construction.
5. Re-derive critical equations independently and use symbolic/numerical checks only as error detectors, never as proof substitutes.
6. Cross-check every equation ID and dependency against the foundations, theorem series, proof ledger and claim register.

**Deliverables**
- Self-contained theorem and proof in the manuscript/appendix.
- Updated proof audit identifying every checked obligation and any remaining gap.
- Reconciled theorem series, proof ledger, claim register and status board.

**Exit criteria**
- No essential proof step is delegated to an unexplained internal note.
- Every hypothesis is stated and used; every cited lemma is available and has compatible assumptions.
- Complete endpoint equality and admissibility hold for every homotopy slice.
- No unresolved analytic or topological gap is labelled proved. If a gap survives, narrow or withdraw the theorem rather than conceal it.

**Status:** **COMPLETED** — 2026-12-08. The manuscript now contains a self-contained Appendix A proving the specified winding-1/winding-3 homotopy under the declared globally (C^1), finite-schedule model. The proof includes the explicit based orientation homotopy, relative transversality/Morse tie set, (L^1)-continuous inverse-singular-density tie stop, contact-preserving point-mode translation lift, exact two-direction rectangle correction with correction loops shrinking to the constant path as the endpoint error vanishes, and zero-twist concatenation. The complete endpoint equality and exact original boundary paths are stated and checked. External specialist review remains Stage 4 and is not claimed complete.

### Stage 3 — Novelty and prior-art assessment

**Objective:** Determine exactly what the first paper contributes and whether that contribution is distinct from established results.

**Directions**
1. Search the exact theorem statement and its hypotheses across MathSciNet, zbMATH, Crossref, arXiv, Google Scholar, cited-by chains and relevant non-English literature where accessible.
2. Compare primary sources on oloid development/rolling, geometric phase, rolling controllability, horizontal path spaces, admissible path families and geometric hybrid control.
3. Compare definitions, path regularity, topology, switching/junction rules, endpoint constraints and conclusions—not just keywords or titles.
4. Record theorem/equation/page locations for material comparisons. Distinguish a new proof, a new parameterization, an exact model-specific consequence and a genuinely new theorem.
5. Test whether existing general theorems imply the proposed result after a legitimate reduction. If so, state the reduction and do not claim independent novelty.
6. Prepare a claim-to-prior-art matrix and a conservative novelty statement. Leave novelty unresolved if the search cannot establish priority.

**Deliverables**
- Updated literature/novelty audit with primary-source citations.
- Claim-to-prior-art comparison matrix.
- Defensible contribution statement and explicit limitations.

**Exit criteria**
- Every novelty sentence is supported by a precise comparison.
- No known classical result is represented as new.
- No priority claim exceeds the search evidence.
- A plausible journal scope and suitable target venues are identified without claiming acceptance.

**Status:** **COMPLETED — TARGETED PRIMARY-SOURCE ASSESSMENT** — 2026-12-09. The claim-to-prior-art matrix and literature audit have been updated, and [FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md](research/FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md) records theorem-level hypotheses for Lawson–Kizil (2017) and Boarotto–Lerario (2017). Lawson–Kizil Definition 2.2 closure requirements, Theorem 3.5 global-selection hypothesis, Proposition 3.7 partial-selection hypothesis, Theorem 3.8 product/selection requirements, and Theorem 6.15 smooth completely-nonholonomic-system hypothesis were checked. An explicit example shows why the all-globally-C1 family is not closed under arbitrary concatenation; endpoint-flatness alone does not fix restriction closure. Boarotto–Lerario's smooth affine-control, bracket-generation and W1p assumptions are not established for the tie-stratified SABNAM model. The disposition is **NO DIRECT REDUCTION CURRENTLY SHOWN**, not universal non-applicability. The contribution statement remains pairwise only. The journal shortlist remains provisional; no venue is selected. **Novelty and priority remain UNRESOLVED** because the search is targeted rather than exhaustive and no independent specialist novelty opinion has been obtained.

### Stage 4 — Adversarial review and manuscript hardening

**Objective:** Try to break the proof and turn the corrected manuscript into a coherent submission package.

**Directions**
1. Perform a hostile-reader audit: search for hidden assumptions, circular dependencies, sign/frame errors, regularity failures, nonuniform bounds, endpoint drift and invalid exchanges of limits/integrals.
2. Recheck theorem statements and all equations against the accepted proof record; reconcile all notation, symbols, numbering and cross-references.
3. Obtain an independent specialist review where feasible. Record reviewer objections and the author's mathematical responses; do not describe internal AI-assisted checking as external peer review.
4. Reconcile the bibliography with actual in-text citations. Verify DOI, title, authors, publication venue, year and page/equation references against primary records.
5. Use only diagrams that clarify the proof; label frames, orientation, contact strata, parameters and arrows. Diagrams are explanatory, not evidence.
6. Typeset the full manuscript, inspect every PDF page, equations, figures, links, references and page breaks, and produce an editable source package.

**Deliverables**
- Adversarial proof-check report and objection/response log.
- Reconciled references and final figures.
- Typeset manuscript PDF plus editable source.

**Exit criteria**
- No unresolved critical proof objection is hidden or labelled resolved without evidence.
- The PDF is visually inspected page by page.
- The manuscript, proof audit, theorem series and status board agree.
- Any external review is accurately described; if unavailable, the manuscript says no external review has yet occurred.

**Status:** **PARTIALLY COMPLETED — INTERNAL AUDIT/HARDENING DONE; EXTERNAL AND PRODUCTION GATES OPEN** — 2026-12-09. The hostile-reader audit, second Appendix A read-through, source-level hardening, and theorem-level prior-art objection analysis are recorded in [ADVERSARIAL_REVIEW_AND_MANUSCRIPT_HARDENING_2026-12-08.md](research/ADVERSARIAL_REVIEW_AND_MANUSCRIPT_HARDENING_2026-12-08.md) and [FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md](research/FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md). The current closure issue is now mathematically explicit: global C1 is not concatenation-closed; endpoint-flatness alone is not restriction-closed; piecewise-C1 enlargement requires a separate mode/topology/equivalence proof. The manuscript's prior-work section and bibliography include the main horizontal-path, admissible-path, stratified/hybrid-control comparators and the uniform-C0-family-versus-slice-C1 distinction. A source-level bibliography pass removed a duplicate Boarotto–Lerario entry and corrected the Dirnböck–Stachel journal title/issue metadata; final venue-specific formatting and full citation reconciliation remain open. **Full Stage 4 exit criteria are not met:** no independent human specialist has reviewed the proof, and no final typeset PDF has been produced and inspected page by page. Internal AI-assisted review is not external peer review. Do not describe the manuscript as submission-ready.

### Stage 5 — Publication release gate

**Objective:** Freeze, package and submit/archive only the exact version that passed the preceding stages.

**Directions**
1. Run a final clean-tree and consistency audit: theorem status, proof, novelty wording, references, author name (`Md Safarujjaman`), dedication, licence, metadata and version must agree.
2. Prepare a journal-specific submission package: cover letter, abstract, keywords, manuscript, source, figures and declarations required by the selected venue. Do not invent affiliation, funding, ethics approval or reviewer information.
3. Verify the target journal's current scope, formatting, publication policies, AI disclosure and originality requirements from its official instructions.
4. Separate submission from acceptance: do not call the work peer-reviewed or published before the venue confirms that status.
5. If an archival DOI is desired, confirm the Zenodo integration and repository metadata, then obtain the author's explicit approval before creating a public GitHub release. Use only the DOI Zenodo actually mints; its suffix is not user-selectable.
6. After submission or archival, record the exact version, date, DOI if actually issued, venue/status and immutable artifact checksums.

**Deliverables**
- Final submission package and journal compliance checklist.
- Final frozen manuscript/source version.
- Archival record and actual DOI only if authorized and successfully minted.
- Final board disposition distinguishing submitted, accepted, published and archived.

**Exit criteria**
- All previous stages pass.
- Final files are verified against the frozen source.
- No invented DOI, affiliation, review, acceptance or publication status.
- Any release/DOI action has explicit author approval.

**Status:** **PENDING**.

**Stage 2 evidence (2026-12-08):** final manuscript proof Appendix A and inverse-regularity refinement: `c762ea65ba4159437b7e77334327617ff5ecf027`; final independent proof-audit/concatenation and inverse-regularity refinement: `4a96044536c7c888c35d8b97f3a430e5c6aeb40e`; final proof-ledger update: `9392042ecf6704342f4320f0d0918f18703f8006`; theorem-series synchronization: `26a857015a6f4c063487c3a861e2029ae2766717`; README status update: `eb1d65395d0a5911e719dc14116ede48dba4acb9`. This records internal mathematical consolidation only; external specialist review remains Stage 4.

## Publication execution log

| Stage | Status | Completion evidence |
|---|---|---|
| 1 — Canonical research audit and consistency control | **COMPLETED** | Gate document `d155ced398985d5c1bb6d66e11c702ce6455831c`; claim register `db8183173ed276e85ea6c4fa50e65dec20a227c2`; status board plan `aade417973c5ba7a275fd9732faff09322fda301`; gate order follow-up recorded in subsequent commit |
| 2 — Proof consolidation and mathematical verification | **COMPLETED** | Manuscript Appendix A; proof audit; ledger and theorem-series synchronization; commits recorded above |
| 3 — Novelty and prior-art assessment | **COMPLETED — TARGETED** | `research/CLAIM_TO_PRIOR_ART_MATRIX_2026-12-08.md`; novelty remains unresolved |
| 4 — Adversarial review and manuscript hardening | **PARTIALLY COMPLETED** | Internal hardening and final six-PDF production/visual inspection complete; independent external review, novelty and bibliography gates remain open |
| 5 — Publication release gate | **PENDING** | Not started |

**Temporary-plan cleanup rule:** The five-stage execution plan above is temporary operational documentation. Only after all five stages have passed their exit criteria, remove this plan text and any separate plan-only files created for execution. Do not delete or rewrite mathematical work, proofs, derivations, corrections, literature evidence, manuscript/source files, citations, or the permanent completion record. Retain this status board and a concise final audit trail of the completed publication work.

## Change log

| Date | Change | Evidence |
|---|---|---|
| 2026-12-08 | Canonical five-stage publication execution plan added; gate numbering and duplicate proof-register claim reconciled | Stage 1 consistency-control work and remote verification |
| 2026-12-08 | Stage 2 completed: Theorem III proof consolidated into manuscript Appendix A; endpoint correction refined so correction loops shrink continuously to constants; README and proof records synchronized | See Stage 2 commits in repository history |
| 2026-12-08 | Stage 3 targeted novelty assessment completed; primary-source claim matrix added; full Lawson–Kizil author proof inspected and compared at theorem level; novelty and priority explicitly remain unresolved | `research/CLAIM_TO_PRIOR_ART_MATRIX_2026-12-08.md`; literature audit update |
| 2026-12-08 | Stage 4 internal adversarial audit and source-level hardening completed; Lawson–Kizil admissible-family closure issue added as a critical research task; full stage remains partial pending external specialist review and final PDF inspection | `research/ADVERSARIAL_REVIEW_AND_MANUSCRIPT_HARDENING_2026-12-08.md` |

## Status vocabulary

- **PROVED:** proof acceptance gate satisfied within explicit hypotheses.
- **PROVED FOR ONE PAIR:** one explicitly constructed pair only.
- **DERIVED:** a derivation exists but full proof acceptance or independent audit is incomplete.
- **CONDITIONAL:** valid only with explicit extra hypotheses.
- **OPEN:** unresolved.
- **CONJECTURE:** plausible statement not proved.
- **UNRESOLVED NOVELTY:** prior-art comparison incomplete or priority not established.
- **NOT ESTABLISHED:** no valid theorem supports the claim.
- **WITHDRAWN:** removed from active claim counting with reason/history retained; underlying mathematical work is not deleted.

If this board conflicts with a detailed proof audit, stop and reconcile the documents before further theorem work.


## 9 December 2026 — Stage 3/4 execution update

- Added [FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md](research/FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md).
- Updated the claim-to-prior-art matrix, literature/novelty audit and adversarial review record with the exact closure, selection, smooth-system and topology hypotheses.
- At this historical checkpoint, no theorem status was upgraded. Theorem III remains a specified-pair result; Theorem IV was subsequently proved in the 9 December Gate 5 completion.
- Stage 3 is complete only as a targeted primary-source assessment. Exhaustive priority search and independent novelty opinion remain unavailable.
- Historical checkpoint: Stage 4 was partial at this point because final PDF production and page-by-page inspection had not yet occurred. The later six-PDF run completed production and visual inspection; independent human specialist review remains open.


## 9 December 2026 — Theorem IV definition and gate reassignment

- Added [THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md](research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md) as **Gate 0**.
- Added [THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md](research/theorem/THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md), which reviews the proof dependencies and replaces the duplicate A–F numbering with Gates 0–6.
- The core classification now has Gate 5 as its only unresolved proof gate. The former topology-sensitivity Gate F is deferred because the theorem already fixes the uniform (C^0) topology.
- The arbitrary-base correction's parametric boundary behavior is explicitly documented: with a fixed connector, the zero-correction loop is the connector retrace, and the normal-push-off construction must be glued to an initial retrace-insertion collar.
- At the time of this initial gate-reassignment audit, Theorem IV remained **OPEN**. This historical status was superseded by the completed Gate 5.4–5.6 proof recorded below.


## 9 December 2026 — Theorem IV Gates 5.2–5.3

- Added [THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md](research/theorem/THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md).
- Gate 5.2 is proved: equal relative parity gives an exact-boundary orientation homotopy, using the double cover S³ → SO(3), with jointly continuous t-velocity selected by relative smoothing.
- Gate 5.3 is proved for the Gate-2-reduced finite-schedule boundary class: boundary collars resolve sign-changing ties into simple zeros and push same-side ties off; relative interior transversality and Morse projection give finite slice ties and only simple/fold interior events.
- At this stage, Gates 5.2–5.3 were orientation-only. Their remaining hybrid-admissibility and endpoint obligations were subsequently closed by the Gate 5.4–5.6 proof below.


## 9 December 2026 — Theorem IV completion

- Added [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).
- Gate 5.4: boundary-damped singular-density reparameterization stops all simple/fold interior ties while converging to the identity at arbitrary-order tie-stopped boundary paths.
- Gate 5.5: the reparameterized angular velocity is jointly continuous (the product remains continuous at boundary ties even where the time-change derivative itself need not); Gate 3a supplies the continuous translation lift.
- Gate 5.6: fixed-connector correction loops, endpoint pauses, and explicit retrace-insertion/removal collars preserve exact original boundary paths and complete endpoints.
- Equal-parity injectivity follows. Together with Gates 1 and 4, the parity map gives exactly two path components whenever the declared path space is nonempty.
- Theorem IV is **PROVED at its stated scope**. No extension to other path-space topologies, infinite schedules, dynamics, or cryptographic security is claimed. Independent specialist review and publication hardening remain separate.


## 9 December 2026 — Gate 6 completion

Gate 6's bounded audit is recorded in [THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md](research/theorem/THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md). It proves the same-underlying-set C1 and W1p (1≤p≤∞) extensions, pose-only Skorohod J1 equivalence on continuous paths, and the finite-corner piecewise-C1 extension. It also gives a mode-labelled J1 fold-excursion obstruction, the former nowhere-dense switch-set regularization lemma (now withdrawn for a preimage error), and explicit transfer hypotheses for other bodies. The finite-corner extension is retained with a corrected piecewise-cubic time change. Infinite/Zeno classification remains open; convexity-alone transfer is refuted, while a positive per-body transfer remains open.


## 9 December 2026 — Gate 6.5/6.6 correction audit

The controlling correction is [THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md](research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md). The earlier integral-distance flattening formula is invalid for arbitrary exceptional sets because it does not ensure zero derivative on the preimage of the switch set. The former infinite-switch Lemma 6.7 is withdrawn; Gate 6.5 is **OPEN**. The former finite-corner product-integral proof is also withdrawn, but the finite-corner theorem is **PROVED** by a piecewise-cubic time change fixing each finite exceptional time. Gate 6.6's universal transfer from convexity alone is **REFUTED** by strict convexity (e.g. a ball has only singleton exposed faces); a positive transfer to a specified second body remains **OPEN**. Theorem IV's original finite-schedule globally C1 oloid scope is unchanged.


**Gate 6 status clarification:** "Audit completed — bounded scope" means the audit is documented, not that every extension target is solved. Gate 6.5 remains open; Gate 6.6's universal convexity-based transfer is refuted and its positive per-body version remains open. The finite-corner result is separately proved.


## 9 December 2026 — Theorem V initial adversarial audit

- Added [THEOREM_V_INITIAL_ADVERSARIAL_AUDIT_2026-12-09.md](research/theorem/THEOREM_V_INITIAL_ADVERSARIAL_AUDIT_2026-12-09.md).
- V0 is reconciled with Theorem IV after radius and world-frame normalization; the exact finite-schedule globally C1 path class, isolated-tie compatibility, complete endpoints and uniform C0 topology are retained. Constant paths at tie poses are admissible.
- V1 / HOM-29 is proved using a uniform degree-two sublevel estimate, Vitali L1 convergence, uniform convergence of inverse distribution maps, and uniform convergence of their derivatives, including double and endpoint roots.
- V2 / HOM-30 is proved for rectangles contained in a strict support chart by differentiating the world contact point and using spatial rotation equivariance.
- **Historical checkpoint (superseded by the final Gate V3 proof):** the V3 analytic core had been established while cutoff/connector assembly remained open. The controlling final V3 proof closes that work; see the V3 proof record.
- **Historical checkpoint (superseded by the final V0–V6 proof dossier):** at this stage V4–V6 and the main theorem were still open. This is not the current status.


## 9 December 2026 — Theorem V Gate V3 completion

- Added [THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md](research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md).
- Gate V3 / HOM-31 is **PROVED**: every orientation admits continuously varying exact small horizontal translation loops, including tie orientations, in the canonical finite-schedule globally C1 path class.
- The proof establishes the exact rectangle displacement, cubic leading map, smooth divided extension, compact-side quantitative uniform IFT, strictness of both rectangle families, connector/retrace cutoff assembly, finite-schedule tie stopping, exact total translation, and continuity at zero translation.
- A source-draft estimate was corrected: |rho|,|sigma|≤1 does not imply |a_i|≤m. The proof obtains the stronger |rho|,|sigma|<1/2.
- **Historical checkpoint (superseded by the final V0–V6 proof dossier):** V0–V3 had closed while V4–V6 remained open. This is not the current status.


## 9 December 2026 — Theorem V completion (Gates V0–V6)

- Added the controlling proofs: [V1 tie-stopping](research/theorem/THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md), [V3 uniform steering](research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md), [V4 tie-inclusive local steering](research/theorem/THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md), [V5 endpoint Serre fibration](research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md), and [V6 weak homotopy equivalence](research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md). V0 is reconciled and V2 is proved in the linked steering record.
- **Theorem V's internal proof dossier is complete at the declared scope:** for every pair of complete contact poses, including tie endpoints, the orientation projection from the finite-schedule globally C1 hybrid path space (uniform C0 topology) to the ordinary orientation path space is internally argued to be a weak homotopy equivalence. Independent specialist verification remains open.
- Every endpoint fibre is nonempty; there are exactly two path components; each component is simply connected and has second homotopy group Z.
- V5 is established as a **Serre fibration**, not a Hurewicz fibration. The compact-disk homotopy lifting proof is sufficient for the long exact sequence used in V6.
- Theorem IV remains at its original declared scope; its nonempty-fibre condition is internally discharged for every endpoint pair by Theorem V. See the [Theorem V deep audit](research/theorem/THEOREM_V_DEEP_AUDIT_AND_DOCUMENTATION_RECONCILIATION_2026-12-09.md).
- V7 independent specialist review, exhaustive novelty/priority assessment, bibliography reconciliation and publication hardening remain open. No release, DOI, tag or submission has been created.

## Series-wide theorem review and publication control

The canonical numbered series contains Theorems I–VI.

| Theorem | Subject | Internal disposition | Remaining publication gate |
|---|---|---|---|
| I | Point-or-segment support-face classification | Proof recorded for the specified convex-hull model | Degeneracy review and known-oloid prior-art wording |
| II | Segment-stratum flow, period and one-cycle holonomy | Model-specific derivation and independent internal cross-checks recorded | Full phase/frame/translation check and novelty/priority review |
| III | One specified winding-1/winding-3 endpoint-preserving homotopy | Proof recorded for that pair | Independent specialist review; retain pairwise scope |
| IV | Full fixed-endpoint hybrid path-component classification | Internally proved conditional on nonemptiness | Independent specialist review; Theorem V internally supplies nonemptiness in the same model |
| V | Weak homotopy type of hybrid support-contact path space | V0–V6 internal proof dossier assembled | Independent specialist review, complete prior-art review and manuscript hardening |

Supporting local connection, algebraic transport, conditional connection and reduced Lagrangian results are separate supporting models, not additional numbered theorems. Gate 6 remains a mixed extension audit: Zeno classification and positive transfer to a second body are open; convexity-alone transfer is refuted.

**Active master audit:** [Whole-series deep audit](research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md).  
**Active master manuscript plan:** [All-theorems manuscript plan](paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md).

Historical checkpoint: the requested paper was still pending at this stage. The all-five-theorem master .text and .pdf now exist in manuscripts/MASTER-MANUSCRIPT/; independent specialist review and exhaustive novelty assessment remain incomplete.


## First whole-series proof-review pass — 9 December 2026

- **Theorem I:** fresh internal re-derivation completed; the global 3r-Lipschitz near-tie support-margin bound is now proved and tested. External specialist review remains open.
- **Theorem II:** phase convention correction recorded; standalone 4,096-step quaternion-lift regression passes. Exact full-cycle translation priority and external specialist review remain open; no production orbit integrator is claimed.
- **Theorem III:** internal pairwise proof exists; fresh end-to-end recheck and external specialist review remain open.
- **Theorem IV:** internal conditional classification proof exists; fresh end-to-end recheck and external specialist review remain open. Its nonempty-path hypothesis is internally discharged by Theorem V for the same model.
- **Theorem V:** V0–V6 internal proof dossier exists; fresh end-to-end recheck and external specialist review remain open.

This pass is not a peer review or final proof certification. See [whole-series audit](research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md) and [Theorem I recheck](research/theorem/THEOREM_I_INTERNAL_RECHECK_2026-12-09.md).

## Historical manuscript-deliverables checkpoint — theorem workspaces established (superseded by final validation below)

- **Directory:** [`manuscripts/`](manuscripts/)
- **Canonical sources:** the five theorem `.text` manuscripts and the integrated master `.text` remain the authoritative editable mathematical sources.
- **Current PDFs:** all six XeLaTeX PDFs were successfully generated in Actions run `48244228743` and uploaded as artifact `sabnam-typeset-pdfs` (artifact ID `16256278079`, six files, 159 pages total). The resulting six PDFs are also present in Alpha commit `dc63fe9971db0449d65ed5d4822e5f91502f65c3`.
- **Build result:** all 21 regression tests passed; all six PDF compilations succeeded. The workflow's final Git push step failed with a non-fast-forward rejection because `Alpha` had advanced during the run. This did not invalidate the generated artifact.
- **Visual/math audit:** preliminary contact-sheet review and PDF text extraction found defects: at least `sum_j` and `lambda_j` in Theorem I are rendered as italic letter strings rather than semantic summation/Greek notation; the build log also reports a missing glyph for `≤`. These are presentation defects, not changes to the canonical mathematics. The six PDFs are not accepted as final until the adapter/source typography is corrected, rebuilt, and reviewed page by page.
- **Theorem I–V and master manuscripts:** all six `.text` sources remain in their required theorem-specific/master directories. Theorem III remains pairwise only; Theorems IV and V retain their declared model and topology limitations. No theorem status is upgraded by PDF generation.
- **Cross-document audit:** [manuscript consistency audit](research/MANUSCRIPT_CROSS_DOCUMENT_CONSISTENCY_AUDIT_2026-12-09.md) records the internal structural check and remaining review gates.
- **Production plan:** [six-manuscript plan](paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md).
- **Directory policy:** [manuscripts/README.md](manuscripts/README.md).

Theorem I's constant sqrt(3)r generator length is established oloid geometry, not a novelty claim. External specialist review and exhaustive novelty/priority review remain open. This update does not mean the series is submission-ready, deposited on Zenodo, or submitted to the University of Calcutta.


## Historical mathematical typesetting migration — 9 December 2026 (superseded by final validation below)

- **Repository-wide policy:** [MATHEMATICAL_TYPESETTING_STANDARD.md](MATHEMATICAL_TYPESETTING_STANDARD.md) applies to theorem manuscripts, proof records, research audits, plans, status documents, and mathematical Markdown.
- **PDF renderer:** Pandoc + XeLaTeX is implemented in [the manuscript build workflow](.github/workflows/build-manuscript-pdfs.yml) and [scripts/typeset_manuscripts.py](scripts/typeset_manuscripts.py).
- **Regression suite:** 21 tests passed in Actions run `48244228743`.
- **Build:** six PDFs compiled and were uploaded successfully; the final artifact is available from the run, and all six files are present in Alpha commit `dc63fe9971db0449d65ed5d4822e5f91502f65c3`.
- **Current status:** <badge color="warning">Build succeeded; typography audit open</badge> A preliminary review found legacy inline expressions that are mathematically misrendered and a missing-character warning for `≤`. This is not a clean final typesetting result. Several sources (notably Theorems I–II and duplicated material in the master manuscript) still contain ASCII-style notation that needs a carefully bounded semantic conversion. No claim of complete repository-wide conversion or publication-ready PDFs is made.
- **Preservation constraint:** all typography-only edits must preserve equations, hypotheses, proof steps, theorem scope, and status exactly. No theorem status is upgraded by this work.


## Historical manuscript mathematical typesetting — audit update (superseded by final validation below)

Actions run `48244228743` checked out `Alpha` at `59896b24ed8b5b9b0261d67207cf8acb05e2aa46`. All 21 tests passed. The build step successfully generated all six PDFs: Theorem I (50,232 bytes), Theorem II (54,769 bytes), Theorem III (79,202 bytes), Theorem IV (121,874 bytes), Theorem V (153,033 bytes), and master (334,371 bytes). The six-file artifact uploaded successfully (artifact `16256278079`). The final `git push origin HEAD:Alpha` step failed because the remote ref had advanced (non-fast-forward). A subsequent Alpha commit `dc63fe9971db0449d65ed5d4822e5f91502f65c3` contains all six PDFs.

A preliminary visual contact-sheet scan covered the 159 rendered pages; PDF text extraction and the build log exposed typography defects. In Theorem I's convex-combination passage, `sum_j` and `lambda_j` are rendered as italicized Latin letters rather than `\\sum` and `\\lambda`; `min` is also not semantically typeset as an operator in the same passage. XeLaTeX logged a missing-character warning for `≤`. Therefore the PDF files exist and compile, but they are **not approved final reading copies**. The inline-math adapter and source typography require correction and regression tests before a clean rebuild and page-by-page visual acceptance.

Branch-policy incident (historical): three workflow-only PRs (#1, #2 and #3) were merged into `Alpha`; their patches changed only `.github/workflows/build-manuscript-pdfs.yml` and did not move theorem or manuscript sources off `Alpha`. The temporary CI branches created during that incident were subsequently deleted by the user. A fresh live branch search now returns exactly `Alpha`. Their creation violated the explicit Alpha-only rule. No further branches or pull requests are to be created; all future edits and verification commits must target `Alpha` directly.
 
## Final corrected mathematical typesetting validation — 9 December 2026

- **Canonical branch:** Alpha only. Live branch audit returns exactly Alpha; no open pull requests remain.
- **Correction commit:** `2256cef40deda86b82542378516437dc5380c8c0` separated Theorem I prose from display mathematics and removed the redundant hand-written contents list from the master source.
- **Workflow:** run `48273918125` (run 71) completed successfully on Alpha.
- **Regression suite:** **29 tests passed**.
- **PDFs:** all six PDFs rebuilt successfully: Theorem I (11 pages), Theorem II (11), Theorem III (13), Theorem IV (22), Theorem V (31), and master manuscript (90), for **178 pages total**.
- **Artifact:** `sabnam-typeset-pdfs`, artifact ID `16267883550`, 842,344 bytes; expires 23 December 2026. [Open the successful workflow run](https://github.com/AssayFlux/Hypothesis/actions/runs/48273918125).
- **Alpha PDF commit:** `713550d9510e47acad62fa0c4b67c2dd0c437e75`.
- **PDF checks:** all files are A4; Latin Modern text/math fonts are embedded; no page had an empty/near-empty text layer; no missing-glyph, overfull-box, or underfull-box warnings were recorded.
- **Visual review:** contact sheets covered all 178 pages. Targeted full-size checks covered Theorem I's corrected geometry/equation pages and the master contents-to-body transition. Theorem I/II contents pages are populated, manual section numbering is preserved, and the master has one generated detailed contents list rather than a duplicate hand-written list.
- **Status boundary:** this is a completed production and presentation check, not independent line-by-line mathematical referee verification. Theorems I–VI still require independent specialist review and novelty/priority assessment; bibliography reconciliation and release/submission approval remain open.




## Whole-repository audit and typesetting correction — 9 December 2026

The live audit found and corrected two Theorem I equation-led prose lines being swallowed into display math, empty contents pages in Theorems I–II, spurious automatic numbering over manually numbered headings, a duplicate master contents list, and several stale/contradictory document-status statements. The corrected adapter and sources passed 29 tests; all six replacement PDFs were built and visually inspected in run 48273918125. No theorem mathematics or proof status was changed. See [the repository-wide audit](research/REPOSITORY_DEEP_AUDIT_2026-12-09.md).


## Numerical verification pipeline — 9 December 2026

| Item | Status | Record |
|---|---|---|
| Independent Python formula checks | **PASS** | [Workflow latest expanded run 48293406033 (run 8); see seven-group result record](https://github.com/AssayFlux/Hypothesis/actions/runs/48290658577) |
| Executable code | **RECORDED** | `manuscripts/Mathematical-Verification/test_sabnam_formulas.py`; reproduced in master manuscript Appendix C |
| Numerical results | **RECORDED** | `manuscripts/Mathematical-Verification/NUMERICAL_VERIFICATION_RESULTS.md` |
| Scope | **LIMITED** | Support minima, local chart dominance, local curvature, rectangle holonomy, gauge identity; no theorem proof certification |

The first diagnostic attempt exposed a reversed curvature derivative in the test and a shell-pipeline exit-code masking defect. Both were corrected; the corrected workflow uses `set -o pipefail` and passed. See the numerical results record for the full audit trail. The numerical checks do not establish global path-space results, novelty, or publication readiness.


## Final manuscript build — 9 December 2026

- [Alpha workflow run 48293994655](https://github.com/AssayFlux/Hypothesis/actions/runs/48293994655): **SUCCESS**.
- Typesetting regression suite: **30 tests passed**.
- Six A4 PDFs rebuilt: I 11 pp, II 11 pp, III 13 pp, IV 22 pp, V 31 pp, master 96 pp (184 total).
- Master Appendix C contains the executable numerical test code and recorded seven-group results. The final code listing is synchronized with the executable file and no trailing near-empty page remains.
- This confirms document production and selected numerical checks only; it does not certify all theorem proofs, novelty, peer review, or publication readiness.


## Manuscript figure integration — 9 December 2026

Six theorem-specific, explicitly schematic SVG figures now accompany Theorems I–VI and are referenced by all seven canonical manuscript sources, including the consolidated master. The typesetting pipeline converts SVG to vector PDF with `rsvg-convert` before Pandoc/XeLaTeX builds. CI installs `librsvg2-bin` and tests that all manuscript figure references resolve. These figures explain the model and theorem architecture; they are not proofs and must not be read as quantitative plots. The next required check is the Alpha Actions build and visual inspection of the resulting PDFs.


## Figure-integrated Alpha production verification — 9 December 2026

The figure-integration correction has now passed its first complete Alpha build. Workflow [48302050214](https://github.com/AssayFlux/Hypothesis/actions/runs/48302050214) completed successfully on source commit `d39bd196a74bd83aa00ef3d7cb7858dda952cb63`; the workflow-generated PDF commit is `e156a287ec18510f4a3e8012fe0b6da5f8df228f`. The run passed **32 typesetting tests**, converted the five SVG figures, built all seven canonical manuscript PDFs, uploaded artifact `16283402601` (1,110,412 bytes), and committed the six manuscript PDFs directly to Alpha. Build log sizes: I 79,554 B; II 78,611 B; III 96,049 B; IV 137,593 B; V 184,248 B; master 472,793 B.

The artifact upload originally matched eleven PDFs because the recursive glob also included five temporary vector-PDF figure conversions. The build workflow is being narrowed to upload exactly the six canonical manuscript PDFs. A figure-only edit also did not previously trigger the build; the workflow is being amended to watch `manuscripts/figures/*.svg`, with regression tests for both behaviours.

**Verification boundary:** this run proves successful conversion, typesetting, upload, and Alpha commit. The newly figure-integrated PDFs have not yet received a fresh visual page-by-page inspection in this audit. Do not infer that visual review occurred from the artifact's existence. The previous 178/184-page contact-sheet reviews apply to earlier PDF revisions, not this figure-integrated build.


## Bibliography reconciliation update — 9 December 2026

The six theorem-specific numbered reference lists are now mapped to the central `paper/references.bib` by `paper/theorem_bibliography_crosswalk.json`. The audit found three previously unmapped items: Bäsel (2018), Bäsel–Dirnböck (2015, arXiv:1503.07399), and Borisov–Mamaev–Bizyaev (2013). Their BibTeX entries have been added. The central bibliography now has 40 entries; the crosswalk maps 44 theorem-reference positions across I–VI, including five hybrid-Skorokhod references for Theorem VI. A new standard-library regression test checks unique BibTeX keys, contiguous numbered lists, and existence of every mapped key.

The three additions were checked against the journal's primary PDF/catalogue, the arXiv record, and the Russian Journal of Nonlinear Dynamics publisher record. This closes the missing-key and theorem-list mapping defect, **not** the full bibliographic audit: all 36 records still require field-by-field publisher/DOI verification, and every claim still requires a substantive source-support review. The first CI run (48303335259) correctly failed because the test expected an unnumbered REFERENCES heading, while the manuscripts use numbered headings. The test has been corrected to parse the actual numbered heading; the corrected regression is pending a fresh Alpha run.


## Theorem VI — synchronized hybrid J1 mode-itinerary rigidity (9 December 2026)

**Status:** Internal proof complete at the stated ambient finite-switch scope; the general itinerary mechanism is prior art; independent review of the SABNAM fold-event application remains open.

Theorem VI equips the continuous pose and finite-state right-continuous mode signal with one synchronized J1 time change. Its itinerary mechanism is direct prior art (Broucke–Arapostathis, 2002); the SABNAM-specific result is the fold-event application and the combined parity–itinerary component label. It proves:
- hybrid J1 convergence forces eventual exact agreement of the reduced ordered mode itinerary;
- switch times converge and can be matched by piecewise-linear time changes;
- the mode itinerary is locally constant and invariant under every continuous hybrid-J1 homotopy;
- combined with Theorem IV's relative orientation parity, it gives a necessary parity–itinerary label on fixed-endpoint hybrid-J1 path components;
- pose projection is continuous, but pose-only J1 convergence does not imply hybrid J1 convergence;
- bounded switch count, positive dwell time, and relative compactness of poses imply relative compactness in the ambient hybrid J1 space.

The shrinking-pulse counterexample shows that a switch-count bound alone is insufficient. The theorem does not classify components within one parity–itinerary stratum and does not settle Zeno schedules. See [Theorem VI manuscript](manuscripts/Theorem-VI/Manuscript_Theorem_VI.text) and [proof dossier](research/theorem/THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md).

The previous Gate 6.3b statement “not transferred” remains correct for Theorem IV's full equal-parity classification. Theorem VI combines the known itinerary invariant with Theorem IV parity to give a necessary parity–itinerary label; it does not establish the full component classification in hybrid J1.


## New verification gates closed — 9 December 2026

- **Theorem I:** the global near-tie support-gap estimate \(|\Delta_r(q)-\Delta_r(q')|\le3r\|q-q'\|_2\) is proved in §6.3. It certifies the active generating circle under perturbations satisfying the strict margin condition, including at zero projected radii. It does not bound active-point coordinates near those degeneracies.
- **Theorem II:** a standard-library RK4 reference test now integrates the body-angular-velocity path into a scalar-first quaternion and checks support closure and the negative SU(2) endpoint lift. This closes the numerical convention check, not the analytic proof or the full-cycle translation priority review; it is not a production integrator.


## Mathematical regression CI — 9 December 2026

<badge color="success">Passed</badge> Run 48310635128 passed the base numerical formula suite, 20,000-pair Theorem I near-tie bound regression (19,222 certified branch-stability perturbations), and 4,096-step Theorem II quaternion-lift regression. Artifact 16287528419 contains all three scripts and JSON outputs. These checks supplement, but do not replace, analytic proof or independent review.


## Bibliography structure check — 9 December 2026

The central 40-entry BibTeX file now has unique keys and every entry has author/title/year, a venue/publishing route, and a stable DOI/URL/eprint/ISBN locator. Automated structural validation is included in CI. Full primary-source field verification and claim-to-reference semantic review remain open.
