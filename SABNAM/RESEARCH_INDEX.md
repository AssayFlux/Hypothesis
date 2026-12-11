# SABNAM research index and document authority map

**Author:** Md Safarujjaman  
**Canonical repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`  
**Research version:** `v0.1.0`  
**Document purpose:** navigation, authority order, status control and publication workflow.

**Document status note (11 December 2026):** The canonical `Alpha` branch contains ten individual theorem manuscripts, the integrated all-ten master and the ten-theorem Vancouver thesis. Latest theorem verification run [48701008753](https://github.com/AssayFlux/Hypothesis/actions/runs/48701008753) passed all 12 jobs; the core suite reported 75 tests. Latest source-matched typesetting and PDF-publication run [48701008650](https://github.com/AssayFlux/Hypothesis/actions/runs/48701008650) passed both build and sync. Its 12-PDF artifact contains 411 pages: 134-page all-ten master, 145-page thesis and ten individual theorem PDFs. All 12 committed PDF blobs match the artifact byte-for-byte. Contact sheets cover all 134 master and 145 thesis pages; full-resolution inspection of every equation, glyph and raw SVG remains open.

## 1. Start here
0. [Final remaining-gates and prior-art audit (10 December 2026)](research/FINAL_REMAINING_GATES_AUDIT_2026-12-10.md) — theorem-specific status, targeted literature comparison, and external proof/physical-validation gates.

1. [README](README.md) — public-facing overview and current theorem summary.
2. [Ten-theorem research architecture](mathematics/TEN_THEOREM_RESEARCH_ARCHITECTURE.md) — central question, Theorem V, ten-result dependencies and proof gates.
3. [Status board](STATUS_BOARD.md) — operational status, theorem gates, publication stages and history.
4. [Research scope and questions](mathematics/RESEARCH_SCOPE_AND_QUESTIONS.md) — current mathematical boundaries and open work.
5. [Theorem series](mathematics/THEOREM_SERIES.md) — authoritative statements and theorem dependencies.
6. [Proven-results catalogue](mathematics/PROVEN_RESULTS_CATALOG.md) — accepted internal results and non-claims.
7. [Results and open questions](mathematics/RESULTS_AND_OPEN_QUESTIONS.md) — concise mathematical disposition.
8. [Equation-by-equation proof ledger](mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md) — equation IDs, derivations, assumptions, corrections and statuses.
9. [Claim-and-proof register](research/CLAIM_AND_PROOF_REGISTER.md) — atomic claims and their proof references.

## 2. Mathematical foundations and models

- [Foundations and conventions](mathematics/FOUNDATIONS_AND_CONVENTIONS.md) — convex body, support geometry, contact laws, frames and path-space definitions.
- [Local point-contact connection](mathematics/LOCAL_POINT_CONTACT_CONNECTION.md) — local one-form, gauge potential, curvature and rectangle holonomy; global continuation remains open.
- [Conditional connection transport](mathematics/CONDITIONAL_CONNECTION_TRANSPORT.md) — general (\mathfrak{su}(2))-connection results under stated assumptions; no physical connection selected.
- [Algebraic state transport](mathematics/ALGEBRAIC_STATE_TRANSPORT.md) — standard complex and Pauli-matrix transport; no novelty or cryptographic claim.
- [Supplementary reduced oloid Lagrangian](mathematics/SUPPLEMENTARY_MODELS/REDUCED_OLOID_LAGRANGIAN.md) — separate idealized dynamics model, not part of Theorem IV.

## 3. Theorem IV — canonical proof chain

1. [Path-space specification audit / Gate 0](research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md).
2. [Gate reassignment audit](research/theorem/THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md).
3. [Gate 5.1 boundary tie-stopping](research/theorem/THEOREM_IV_GATE_5_1_BOUNDARY_TIE_STOPPING_LEMMA_2026-12-09.md).
4. [Gates 5.2–5.3 relative orientation homotopy and tie genericity](research/theorem/THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md).
5. [Gates 5.4–5.6 and complete classification proof](research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).
6. [Gate 6 topology and regularity audit](research/theorem/THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md).
7. [Controlling Gate 6.5–6.6 correction audit](research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).

**Theorem IV scope:** finite-schedule, globally (C^1) pose paths; prescribed point/segment no-slip laws and instantaneous tie compatibility; fixed complete (SE(3)) endpoints; uniform (C^0) topology. Its original component-classification proof was conditional on nonemptiness; Theorem V Gate V5 now proves nonemptiness for every endpoint pair in this model.

**Gate 6.5:** infinite-switch/Zeno classification is **OPEN**. The earlier distance-to-(K) flattening lemma is withdrawn due to the preimage error. A positive-measure obstruction to that flattening strategy is proved.

**Gate 6.6:** universal transfer from convexity alone is **REFUTED**. A positive theorem for a specified second body remains **OPEN**. The finite-corner extension is separately **PROVED** by the corrected piecewise-cubic time change.

### Theorem V — internal proof dossier and review status

Theorem V's V0–V6 proof dossier is internally complete at the declared scope, but **independent specialist verification remains OPEN**. The internal claim is: the orientation projection from every fixed-complete-endpoint finite-schedule, globally \(C^1\), hybrid point/segment no-slip path space to the ordinary orientation path space is a weak homotopy equivalence, including tie endpoints. V0–V6 have controlling internal proof records. V2 is contained in the V3 proof. V5 is a Serre fibration; no Hurewicz upgrade is claimed.

- [Theorem V proof programme](research/theorem/THEOREM_V_HOMOTOPY_TYPE_OF_NO_SLIP_OLOID_PATH_SPACE_PROGRAMME_2026-12-09.md) — theorem, completed V0–V6 proof architecture, model boundary and V7 review plan.
- [Theorem V prior-art and literature audit](research/THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md) — classical two-contact oloid model distinction and related path-space literature.
- [Theorem V initial audit checkpoint](research/theorem/THEOREM_V_INITIAL_ADVERSARIAL_AUDIT_2026-12-09.md) — historical checkpoint superseded by the individual gate proofs.
- [Theorem V Gate V1 proof](research/theorem/THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md) — continuous polynomial tie stopping.
- [Theorem V Gate V3 proof](research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md) — exact all-orientation small-translation steering and strict-chart rectangle identity.
- [Theorem V Gate V4 proof](research/theorem/THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md) — tie-inclusive local endpoint steering.
- [Theorem V Gate V5 proof](research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md) — endpoint Serre fibration.
- [Theorem V Gate V6 proof](research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md) — weak homotopy equivalence.
- [Theorem V manuscript plan](paper/THEOREM_V_MANUSCRIPT_PLAN.md) — article structure, model boundary, appendices, proof checks and publication gates.
- [Theorem V internal hostile-reader audit](research/theorem/THEOREM_V_INTERNAL_HOSTILE_READER_AUDIT_2026-12-09.md) — internal proof-chain consistency review; external specialist verification remains open.

**Consequences:** every endpoint fibre is nonempty; there are two path components; each component is simply connected and has \(\pi_2\cong\mathbb Z\).

**Model boundary:** this is the hybrid support-contact model of the oloid convex hull (one active point off the tie surface, segment support face on the tie surface), not the classical simultaneous two-contact one-degree-of-freedom rolling model.

**Remaining work:** independent specialist review of all ten theorem proofs; full primary-source metadata and claim-to-citation verification; exhaustive novelty/priority assessment; specimen-specific physical calibration/experiments for VII–IX; full-resolution inspection of every equation, glyph and raw SVG; and completion of the semantic line-by-line review of all tracked repository files. The bibliography chapter-reference apparatus is now structurally complete for I–X. The current PDF artifact is source-matched and byte-identical to all 12 committed PDF blobs. Author approval remains required before release or submission.

## 4. Independent derivations and audits

- [Support-face and no-slip audit F1](research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md).
- [Kinematics and frame covariance audit F2](research/theorem/KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md).
- [Switching regularity audit F3](research/theorem/SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md).
- [Convention audit F0](research/theorem/CONVENTION_AUDIT_F0_2026-12-08.md).
- [Independent segment-stratum derivation](research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md).
- [Independent cycle-holonomy proof audit](research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md).
- [Baseline homotopy proof audit](research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md).
- [Spinor path-lift and contact-pose topology audit](research/theorem/SPINOR_PATH_LIFT_AND_CONTACT_POSE_TOPOLOGY_AUDIT_2026-12-08.md).
- [Segment-stratum flow and hybrid extension analysis](research/theorem/SEGMENT_STRATUM_FLOW_AND_HYBRID_EXTENSION_ANALYSIS.md).
- [Prior-work comparison for Theorem II](research/theorem/PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md).
- [Tie-stopping correction record](research/theorem/TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md).

These records are specialized audits and may preserve historical checkpoints. Where a historical theorem status conflicts with the current theorem series or controlling correction audit, the current status board and later controlling proof/correction record govern.

## 5. Literature, novelty and publication

- [Literature and novelty audit](research/LITERATURE_AND_NOVELTY_AUDIT_2026-12-08.md).
- [Theorem V targeted prior-art audit](research/THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md) — classical fibration/path-space precedents and oloid-specific model comparisons.
- [Claim-to-prior-art matrix](research/CLAIM_TO_PRIOR_ART_MATRIX_2026-12-08.md).
- [Formal path-space applicability audit](research/FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md).
- [Adversarial review and manuscript hardening](research/ADVERSARIAL_REVIEW_AND_MANUSCRIPT_HARDENING_2026-12-08.md).
- [Integrated article draft](paper/SABNAM_holonomy_homotopy_article_draft.md) — earlier Theorems I–IV source module; the all-ten-theorem master is the consolidated theorem-text deliverable; the ten-theorem Vancouver thesis provides the integrated thesis presentation.
- [Theorem III-only manuscript framework](paper/SABNAM_mathematical_manuscript_draft.md) — archival/narrower draft; not the integrated full-classification manuscript.
- [Historical manuscript plan](paper/MANUSCRIPT_PLAN.md) — planning snapshot, superseded by the integrated draft for current Theorem IV coverage.
- [References bibliography source](paper/references.bib) — BibTeX source pool; reconcile it with the integrated manuscript's manually numbered references before submission and venue-specific styling.
- [Citation instructions](CITATION.md) and [BibTeX repository citation](CITATION.bib).

## 6. Governance, licence and contribution controls

- [Governance rules](GOVERNANCE.md) — proof acceptance, status vocabulary, scope and stop conditions.
- [AssayFlux Licencing Terms](LICENSE) — proprietary/all-rights-reserved terms; not an OSI open-source licence.
- [Contribution rules](CONTRIBUTING.md) — correction protocol and direct-to-Alpha commit policy.
- [Dedication](DEDICATION.md) — dedication is not authorship.

## 7. Current publication blockers

The internal proof record does not equal peer review. Still outstanding:
- independent human specialist review of all ten theorem statements and their critical analytic, topological and model-specific steps;
- exhaustive novelty/priority assessment (the current literature review is targeted, not exhaustive);
- bibliography reconciliation, source verification and target-venue citation/style/policy checks;
- the latest source-matched 12-PDF typesetting and publication-sync build is run 48701008650 at source revision `570ba95eb1c9bb42cbfdcca8b6125eaedea7ffd2`; all 12 committed PDF blobs match the artifact. Full-resolution inspection of every equation/glyph/raw SVG, independent mathematical review, citation-to-claim verification and venue checks remain open;
- explicit author approval before any release, tag, DOI action or submission.

## 8. Repository organization policy

- [Repository-wide deep audit — 9 December 2026](research/REPOSITORY_DEEP_AUDIT_2026-12-09.md) — repository inventory, consistency corrections, Git/CI state and publication blockers.


- `Alpha` is the only canonical branch; no branches or pull requests are to be created without explicit approval.
- Preserve historical audits, but label them as historical when their status has been superseded.
- Do not duplicate theorem statements across documents without linking them to the canonical theorem series and proof record.
- Every correction must update the equation ledger, claim register, theorem series, results/open questions, status board, README and manuscript wherever affected.
- Never mark an extension proved unless its exact hypotheses and proof are recorded.

## Theorem V — proof module within the whole-series paper

- [Deep audit and documentation reconciliation](research/theorem/THEOREM_V_DEEP_AUDIT_AND_DOCUMENTATION_RECONCILIATION_2026-12-09.md) — controlling cross-file audit, proof-review targets, source corrections, and publication gates.
- [Theorem V proof-module plan](paper/THEOREM_V_MANUSCRIPT_PLAN.md) — V-specific appendix and proof checklist; the active master plan is the all-theorems plan below.

The initial adversarial audit is historical. The integrated Theorems I–IV article remains a source module; the active all-ten-theorem master manuscript has been assembled in `manuscripts/Vancouver Style Thesis Paper/`.

## Whole-series audit — core Theorems I–VI and extensions VII–X

- [Whole-series deep audit and publication control](research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md) — canonical cross-theorem inventory, dependencies, review obligations and publication gates.
- [Active all-ten-theorem manuscript plan](paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md) — integration roadmap for the current all-ten master and ten-theorem Vancouver thesis; integration does not certify proof, novelty or bibliography completion.
- Theorem III-focused historical manuscript plan and Theorem V proof-module plan are subordinate source documents, not the master publication roadmap.

## 9. Manuscript deliverables

- [Manuscripts directory](manuscripts/README.md) — ten individual theorem sources, the all-ten-theorem master, and the I–X Vancouver thesis; source files are canonical and PDFs are derived outputs.
- [All-ten-theorem master manuscript plan](paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md).
- [Whole-series audit and publication control](research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md).


## 8. Reproducible numerical verification

- [Verification protocol and test directory](manuscripts/Mathematical-Verification/README.md) — scope, reproducibility and limitations.
- [Python test code](manuscripts/Mathematical-Verification/test_sabnam_formulas.py) — independent numerical regression checks for selected explicit identities.
- [Recorded results](manuscripts/Mathematical-Verification/NUMERICAL_VERIFICATION_RESULTS.md) — successful expanded run 48293406033 (run 8; seven check groups) and the corrected diagnostic history.
- [All-ten-theorem master manuscript](manuscripts/Vancouver Style Thesis Paper/Master_Manuscript_All_Ten_Theorems.text) — code listing and numerical results.


## 4. Theorem VI — synchronized hybrid J1

- [Theorem VI manuscript](manuscripts/Theorem-VI/Manuscript_Theorem_VI.text) — exact convergence criterion, mode-itinerary rigidity, and dwell-time compactness.
- [Theorem VI proof dossier](research/theorem/THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md) — detailed proof and non-claims.
- [Figure VI](manuscripts/figures/figure_VI_mode_itinerary.svg) — shrinking mode interval obstruction.

Theorem VI strengthens Gate 6.3b but does not transfer Theorem IV's full parity classification to synchronized hybrid J1.

- [Theorem VI hybrid-J1 prior-art correction](research/LITERATURE_AND_NOVELTY_AUDIT_2026-12-08.md#theorem-vi--hybrid-skorokhod-topology-priority-correction-9-december-2026) — Broucke–Arapostathis (2002), Collins (2005), Davoren (2009), Kern (2024), and Freeman–Swart.


## Theorems VII–IX — conditional physical extensions

- [Theorem VII manuscript](manuscripts/Theorem-VII/Manuscript_Theorem_VII.text) and [proof dossier](research/theorem/THEOREM_VII_MULTI_CONTACT_IMPACT_PROOF_2026-12-09.md) — simultaneous finite-contact Newton complementarity, uniqueness under full row rank, and the kinetic-energy inequality.
- [Theorem VIII manuscript](manuscripts/Theorem-VIII/Manuscript_Theorem_VIII.text) and [proof dossier](research/theorem/THEOREM_VIII_LONG_TIME_ENTROPY_CRITERION_2026-12-09.md) — bounded-temperature criterion for finite/divergent cumulative internal entropy production.
- [Theorem IX manuscript](manuscripts/Theorem-IX/Manuscript_Theorem_IX.text) and [proof dossier](research/theorem/THEOREM_IX_DENSITY_INERTIA_LYAPUNOV_MARGIN_2026-12-09.md) — density first variations, fixed-angular-momentum response and a Lyapunov stability-preservation margin.
- [VII–IX regression suites](manuscripts/Mathematical-Verification/) — separate workflow scripts; these test algebraic consequences, not physical model validity.



## Theorems VII–X — physical and covariance closures

- [Theorem VII physical tie-segment impact closure](research/theorem/THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md) — proves the actual two-endpoint rank, affine line-contact kinematics and exact reduction of nonnegative line impulse measures. [Typeset PDF (current Alpha build)](manuscripts/Theorem-VII/Manuscript_Theorem_VII.pdf).
- [Theorem VIII rolling-resistance and thermal closure](research/theorem/THEOREM_VIII_ROLLING_RESISTANCE_THERMAL_CLOSURE_2026-12-09.md) — derives a dissipative rolling model and lumped heat/entropy balance, distinguishing free coast-down from driven perpetual rolling. [PDF built in verified 12-file artifact run 48474139017](manuscripts/Theorem-VIII/Manuscript_Theorem_VIII.pdf).
- [Theorem IX density/inertia/intermediate-axis closure](research/theorem/THEOREM_IX_DENSITY_INERTIA_INTERMEDIATE_AXIS_CLOSURE_2026-12-09.md) — derives the exact density-to-inertia perturbation, rotational speed response, intermediate-axis growth exponent and principal-gap stability margin. [Prior-build PDF — expanded proof rebuild pending](manuscripts/Theorem-IX/Manuscript_Theorem_IX.pdf).
- [Theorem X scale/frame covariance manuscript](manuscripts/Theorem-X/Manuscript_Theorem_X.text) and [typeset PDF](manuscripts/Theorem-X/Manuscript_Theorem_X.pdf) — proved homeomorphism under positive radius dilation and proper world-frame change.
- [Independent physical regression scripts](manuscripts/Mathematical-Verification/) — `test_theorem_vii_segment_physical.py`, `test_theorem_viii_rolling_thermal_physical.py`, and `test_theorem_ix_density_spin_physical.py`; these are regression checks, not experimental validation.
