# SABNAM — whole-series mathematical audit and publication control

**Author:** Md Safarujjaman  
**Supersession note (10 December 2026):** This dated audit remains a historical internal control record. The active deep-audit branch is `audit/deep-math-sync-2026-12`, tracked in [draft PR #4](https://github.com/AssayFlux/Hypothesis/pull/4). The current PR adds the Theorem I radius correction, Theorem II delimiter correction, Theorem IV zero-target correction, dedication and bibliography edits, and PR-safe workflows. Its PDF rebuild and visual inspection are pending; historical Alpha PDF-build/visual-inspection statements in this document do not certify the updated branch. Independent specialist review and full prior-art/bibliography checks remain open.

**Canonical repository:** \`AssayFlux/Hypothesis\`  
**Canonical branch:** \`Alpha\`  
**Programme:** SABNAM — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Audit date:** 9 December 2026  
**Purpose:** repository-wide theorem inventory, dependency control, proof-review priorities, and the single active all-theorems manuscript roadmap.

> **Status warning.** This is a repository-wide documentation and proof-status audit. It is not an independent mathematical referee report. “Internally proved” means a proof argument and internal audit are recorded in this repository; it does not mean peer-reviewed, externally certified, novel, or accepted for publication.

## 1. Executive inventory

The core geometric/topological series contains Theorems I–VI; the broader ten-theorem research architecture adds the separately scoped physical closures VII–IX and covariance result X. Theorem VI is a separate topology theorem and does not alter the statements or hypotheses of Theorems I–V.

| Result | Canonical subject | Current internal disposition | Exact boundary / publication issue |
|---|---|---|---|
| Theorem I | Point-or-segment support-face classification plus near-tie stability | Internal proof recorded; 3r-Lipschitz margin bound added | Only the specified convex hull of the two equal-radius perpendicular circles. The oloid geometry and constant ruling length are known; do not claim those as novel. |
| Theorem II | Segment-stratum flow, period, and one-cycle \(SE(3)\)/\(SU(2)\) holonomy | Model-specific derivation recorded and independently re-derived in two internal audits | Classical oloid rolling geometry, ruling-angle law and parts of the pose evolution are prior art. Exact full-cycle translation and endpoint-lift extraction need complete priority review. Treat as a derived proposition/result unless novelty is established. |
| Theorem III | Endpoint-preserving homotopy for one specified winding-1/winding-3 pair | Internal proof recorded for that pair | Pairwise result only. It is not a classification of all admissible paths. Independent specialist review remains open. |
| Theorem IV | Full fixed-complete-endpoint hybrid path-component classification | Internal proof recorded, conditional on nonempty path space | Exactly two components, distinguished by relative orientation parity, for the declared finite-schedule, globally \(C^1\), uniform-\(C^0\) model, conditional on nonemptiness. Theorem V internally supplies nonemptiness for every complete endpoint pair in the same model. |
| Theorem V | Weak homotopy type of the hybrid support-contact path space | V0–V6 internal proof dossier assembled | Orientation projection is internally argued to be a weak homotopy equivalence; V5 is Serre, not Hurewicz. Independent specialist review and priority assessment remain open. |
| Theorem VI | Mode-itinerary rigidity and compactness in synchronized hybrid J1 | Internal proof recorded; general mechanism is prior art | Itinerary and Theorem IV relative parity jointly define a necessary component label; compactness requires bounded switches, positive dwell time and relatively compact poses. No within-parity–itinerary classification. |

Theorem III, IV and V form a hierarchy, not three unrelated novelty claims:
- III is the explicit winding-1/winding-3 pairwise construction. Since the two loops have the same relative parity, the stronger equal-parity connectivity conclusion of IV subsumes this pairwise existence statement when all hypotheses match. Keep III in the series as the explicit constructive example and historical proof module; do not double-count it as an independent classification result.
- IV is the path-component classification, proved under a nonemptiness hypothesis.
- V is the stronger weak-homotopy comparison and supplies nonemptiness for every complete endpoint pair in the declared model. Thus V's conclusion implies the component-count conclusion of IV, while IV remains a separate proof route and provides translation-correction infrastructure used in V.
- V uses the tie-inclusive local endpoint steering and translation-correction infrastructure recorded in the IV proof chain. The precise dependency must be checked against the individual proofs, not inferred merely from numbering.

## 2. Supporting results outside the numbered theorem series

These items must remain visible in the research dossier but must not be silently promoted to Theorems VII, VIII, etc.

| Item | Current disposition | Boundary |
|---|---|---|
| Support minima, tie identities, segment direction and constant segment length | Model-specific geometric derivations | Convex support-function facts are standard; oloid-specific properties have prior art. |
| Point-mode no-slip one-form, local curvature and rectangle holonomy | Derived on strict local charts | Local chart result only; global continuation is not established. |
| Pauli/\(SU(2)\) state transport and reversibility | Standard algebraic reference model | No novel algebra, hidden path-history encoding, or cryptographic security claim. |
| Conditional \(\mathfrak{su}(2)\)-connection transport | Proved conditionally under stated regularity/connection assumptions | No physical connection has been selected; do not present it as a derived law of the oloid. |
| Reduced oloid Lagrangian | Supplementary model derivation | Depends on explicit mass and persistent two-contact assumptions; separate from the prescribed-control hybrid path-space theorems. |
| Theorem IV Gate 6 extensions | Mixed proved/open/refuted audit | Same-set \(C^1\), \(W^{1,p}\), pose-only \(J_1\), and finite-corner claims have their stated proofs; mode-labelled \(J_1\), Zeno classification and positive transfer to a second body remain open. |
| Cryptographic application | Not established | No hardness, security, one-wayness, collision-resistance, or cryptographic theorem exists. |

## 3. Dependency map and proof architecture

The following is a working dependency map, not a substitute for reading the proofs.

\`\`\`text
Specified convex-hull geometry and frame conventions
                    |
                    v
              THEOREM I
       support-face / tie geometry
                    |
          +---------+-------------------+
          |                             |
          v                             v
      THEOREM II                 point-mode connection
 segment-stratum flow,           local curvature and
 period and holonomy             rectangle displacement
          |                             |
          +--------------+--------------+
                         |
                         v
              THEOREM III (pairwise)
       one explicit winding-1 / winding-3
          endpoint-preserving homotopy
                         |
                         v
              THEOREM IV (components)
       parity invariant + both parities +
       equal-parity injectivity; conditional
                  on nonemptiness
                         |
                         v
              THEOREM V (weak type)
       tie-stopping + local translation
       steering + tie-inclusive connector
       + endpoint Serre fibration + LES
       comparison; also supplies nonempty
       path spaces in the declared model
\`\`\`

Cautions:
1. Theorem II's periodic segment flow is a separate stratum calculation. Do not assert that the full-cycle holonomy formula is needed for Theorems III–V unless a proof explicitly invokes it.
2. Theorem III is a concrete pairwise construction, not the proof of Theorem IV's full injectivity statement by itself.
3. Theorem IV's Gate 3a is conditional on jointly continuous tie-compatible velocity families; uniform \(C^0\) continuity alone does not imply derivative continuity.
4. Theorem V's V5 claim is a Serre fibration only. Do not restore the stronger Hurewicz assertion from the source draft.
5. Theorem V's weak-equivalence conclusion yields the standard \(\Omega SO(3)\) consequences only after the exact endpoint-fibration and \(\pi_0\) arguments are valid.

## 4. Whole-series audit matrix

### Theorem I — support-face classification

**Controlling sources**
- \`mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md\`, Sections A and equations E01–E09.
- \`mathematics/PROVEN_RESULTS_CATALOG.md\`, Sections A1–A2.
- \`research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md\`.
- \`mathematics/FOUNDATIONS_AND_CONVENTIONS.md\`.

**Audit obligations**
1. Re-derive both support minima directly from the parametrized generating circles.
2. Verify the sign convention for the support discriminator and identify which circle is active on each strict side.
3. Prove the exposed face at equality is exactly the segment between the two unique minimizers.
4. Handle vanishing projected radii and all exceptional support directions; confirm the “no entire generating circle” assertion.
5. Verify tie identities, segment orthogonality, and length without using a conclusion that depends on the theorem itself.
6. Compare the support-face and constant-length claims with classical oloid references; clearly label known facts.

**Current assessment:** internal proof record exists. The theorem is foundational and appears algebraically direct, but its degeneracy analysis and novelty wording must be independently checked before the whole manuscript is frozen.

### Theorem II — segment-stratum flow and one-cycle holonomy

**Controlling sources**
- \`mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md\`, Sections C–E and equations E15–E25.
- \`research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md\`.
- \`research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md\`.
- \`research/theorem/PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md\`.
- \`research/theorem/KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md\).

**Audit obligations**
1. Re-derive the tie-stratum vector field from the segment no-slip constraint with the declared spatial/body-frame convention.
2. Recheck the first integral, orbit parameterization, elliptic period and the distinction between elliptic parameter and modulus.
3. Recheck the ruling-angle differential law and all four-lobe sign changes.
4. Re-derive the orientation holonomy and the continuous \(SU(2)\) lift, including phase, initial-frame and reversal conventions.
5. Recompute the complete translation integral and the stated reference-pose vector; verify the relation between magnitude and vector.
6. Compare every equation with Dirnböck–Stachel, Kuleshov et al., Levi and other relevant rolling/holonomy literature. A calculation not explicitly printed in one source is not automatically novel.
7. Decide whether Theorem II remains a numbered theorem, becomes a model-specific proposition, or is presented as a derivation of known mechanics. Do not renumber without author approval.

**Current assessment:** two internal derivations/cross-checks are recorded; classical overlap is substantial. Mathematical correctness and priority of the exact full-cycle claims remain to be independently checked. Novelty is unresolved.

### Theorem III — one specified endpoint-preserving homotopy

**Controlling sources**
- \`paper/SABNAM_holonomy_homotopy_article_draft.md\`, Theorem 8 and Appendix A.
- \`research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md\`.
- \`research/theorem/TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md\`.
- \`research/theorem/SPINOR_PATH_LIFT_AND_CONTACT_POSE_TOPOLOGY_AUDIT_2026-12-08.md\`.

**Audit obligations**
1. Verify the two specific loops are admissible and have the stated fibre winding numbers.
2. Verify the based orientation homotopy fixes both boundary orientation paths.
3. Check relative transversality/Morse assumptions and the tie-preimage structure.
4. Recheck the inverse-singular-density tie-stop, including endpoint collars and continuity in the homotopy parameter.
5. Verify the point-mode no-slip translation lift and exact two-direction rectangle correction.
6. Verify shrinking correction loops, endpoint-flat concatenation and globally \(C^1\) regularity.
7. Keep the conclusion strictly pairwise; do not promote it to a universal winding classification.
8. Reconcile the theorem with the full hybrid path class of IV/V and check the cited Lawson–Kizil comparison.

**Current assessment:** internally re-derived for the specified pair; specialist review remains open. Theorem III is a useful explicit construction, but its contribution must be explained in light of the stronger later path-space results.

### Theorem IV — full fixed-endpoint component classification

**Controlling sources**
- \`research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md\`.
- \`research/theorem/THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md\`.
- \`research/theorem/THEOREM_IV_GATE_5_1_BOUNDARY_TIE_STOPPING_LEMMA_2026-12-09.md\`.
- \`research/theorem/THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md\`.
- \`research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md\`.
- \`research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md\`.

**Audit obligations**
1. Freeze the exact finite-schedule, globally \(C^1\), prescribed-control path space, instantaneous tie rule, complete \(SE(3)\) endpoints and uniform \(C^0\) topology.
2. Verify relative orientation parity is well-defined and invariant.
3. Verify removal of positive-duration segment intervals with fixed-complete-endpoint collars.
4. Check Gate 3a's conditional velocity-family hypothesis and Gate 3b's pointwise versus parametric correction distinction.
5. Verify both parity classes are represented whenever the path space is nonempty.
6. Recheck Gates 5.1–5.6, especially boundary-damped tie stopping, fold events, joint velocity continuity, exact translation correction and boundary gluing.
7. Confirm the logical order: both parities represented + parity invariant + equal-parity injectivity gives exactly two components, only conditional on nonemptiness.
8. Keep Gate 6 substatuses separate: 6.1, 6.2, 6.3a and 6.4 proved at their exact stated scope; 6.3b not transferred; 6.5 open; convexity-alone 6.6 refuted; positive per-body transfer open.

**Current assessment:** internal proof record supports exactly two components conditional on nonemptiness. Theorem V's internal result supplies nonemptiness for every endpoint pair in the same declared model. Independent specialist review remains open.

### Theorem V — weak homotopy type

**Controlling sources**
- \`research/theorem/THEOREM_V_HOMOTOPY_TYPE_OF_NO_SLIP_OLOID_PATH_SPACE_PROGRAMME_2026-12-09.md\`.
- \`research/theorem/THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md\`.
- \`research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md\` (also contains V2).
- \`research/theorem/THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md\`.
- \`research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md\`.
- \`research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md\`.
- \`research/theorem/THEOREM_V_INTERNAL_HOSTILE_READER_AUDIT_2026-12-09.md\`.
- \`research/theorem/THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md\`.

**Audit obligations**
1. V1: polynomial sublevel estimate, inverse-integral continuity and all simple/double/endpoint root cases.
2. V2: exact rectangle displacement, spatial equivariance and sign/frame convention.
3. V3: cubic leading map, smooth divided extension, compact-side quantitative IFT, strictness, connector/cutoff continuity and exact translation.
4. V4: product tubular geometry, tie-root dichotomy, paused local connector, translation lift and continuity at diagonal/tie endpoints.
5. V5: total path-space topology, compact-disk homotopy lifting, finite subdivision, continuity at subdivision boundaries and finite-schedule admissibility. Serre only.
6. V6: comparison of endpoint fibrations, naturality of long exact sequences, separate \(\pi_0\) argument, and componentwise \(\pi_1,\pi_2\) calculations.
7. Verify all dependencies invoked from the Theorem IV translation-correction records.
8. Keep the hybrid support-contact model distinct from classical simultaneous two-contact oloid rolling.

**Current assessment:** V0–V6 internal proof dossier assembled; no independent specialist verification obtained. Theorem V is not peer-reviewed or submission-ready. Novelty and priority remain unresolved.

## 5. Cross-cutting mathematical consistency checks

The shared geometric/kinematic checks apply to Theorems I–VI and X; Theorems VII–IX also require model-specific checks for impact complementarity, thermal/entropy balance and density/inertia perturbation. The following cross-cutting controls apply across the ten-result programme:
- One canonical definition of the convex body, radius normalization, support normal, contact points and tie set.
- One spatial/body-frame convention and one sign convention for \(\dot R\), \(\omega\), translation and cross products.
- A complete symbol table; no symbol silently changes meaning between the theorem series, ledger and manuscripts.
- Distinguish segment-stratum prescribed-control motion from point-contact motion and from the supplementary force/mass Lagrangian model.
- Distinguish no-slip-only from no-slip-and-no-spin.
- Distinguish exact complete \(SE(3)\) endpoints from orientation-only endpoints.
- State path regularity, finite/infinite schedule, tie compatibility and topology every time a path-space result is quoted.
- Check all degenerate support directions, endpoint ties, multiple roots, folds, and junctions.
- No numerical check or AI-generated derivation substitutes for a proof.
- All claims about novelty are separate from mathematical validity.

## 6. Active manuscript policy — ten-theorem programme

The current publication architecture has two integrated documents: the all-ten-theorem master manuscript (I–X) and the ten-theorem Vancouver thesis (I–X). Both integrate the separately modelled VII–IX physical closures and X covariance result without implying that all ten are one homogeneous theorem chain. Integration is an editorial/production fact, not certification that the proofs, references, novelty or empirical assumptions are complete. This does not guarantee that one journal article will ultimately be the best publication strategy; after specialist review the work may be split into related papers, with author approval.

Proposed manuscript architecture:
1. Abstract and precise contribution summary.
2. Introduction, prior art and model distinction.
3. Foundations, convex hull, support faces and Theorem I.
4. Segment-stratum kinematics, period and holonomy (Theorem II), with conservative prior-art positioning.
5. Point-mode connection/curvature as a supporting local calculation, not a global theorem.
6. Exact path-space definition, regularity and topology.
7. Theorem III as the explicit pairwise construction and proof.
8. Theorem IV as the conditional two-component classification and complete proof.
9. Theorem V as the weak-homotopy theorem and complete V1–V6 proof.
10. Gate 6 extensions, limitations and open questions.
11. References and appendices containing full calculations, sign checks, tie-stopping estimates, rectangle expansions and fibration lifting details.

The manuscript must preserve Theorems I–VI as named results unless the author explicitly approves a change. It must not inflate supporting derivations into additional theorems. It must explain that Theorem II's classical ingredients are prior art and that the exact novelty of its remaining claims is unresolved.

## 7. Publication gates — series-wide

| Gate | Required deliverable | Status |
|---|---|---|
| P0 | Inventory every theorem, lemma, corollary, proposition and supporting model | **INVENTORY COMPLETED; detailed cross-reference audit ongoing** |
| P1 | Reconcile definitions, notation, frame conventions and equation IDs | **OPEN** |
| P2 | Independent-style adversarial proof review of Theorem I | **OPEN** |
| P3 | Independent-style adversarial proof and prior-art review of Theorem II | **OPEN** |
| P4 | Independent-style adversarial proof review of Theorem III | **OPEN** |
| P5 | Independent-style adversarial proof review of Theorem IV, including Gate 6 boundary | **OPEN** |
| P6 | Independent-style adversarial proof review of Theorem V, V1–V6 | **OPEN** |
| P7 | Full prior-art, citation-chain, thesis, dissertation and non-English search | **OPEN** |
| P8 | Reconcile all manuscript citations with primary bibliographic records | **OPEN** |
| P9 | Produce and validate the all-theorems plain-text manuscript | **DRAFT 1 CREATED; mathematical validation and cross-reference audit remain open** |
| P10 | Prepare professor-facing mathematical review package for University of Calcutta | **NOT STARTED; recipient/department to be confirmed** |
| P11 | Prepare Zenodo metadata and final author approval | **NOT STARTED** |
| P12 | Deposit, DOI, release or submission | **NOT AUTHORIZED; requires explicit author approval** |

## 8. Immediate order of work

1. Reconcile the global definitions and conventions before reviewing proofs, so every theorem is checked against the same model.
2. Review Theorem I, then II, then III, IV and V, recording each objection and correction in its controlling file.
3. Review the supporting connection, matrix-transport and Lagrangian documents separately and classify every statement as definition, standard fact, derived, proved, conditional, conjectural, refuted or open.
4. Reconcile the theorem series, equation ledger, result catalogue, claim register, README, index, status board and all manuscript drafts.
5. Complete literature and citation checks only after the exact claims have been stabilized.
6. The all-theorems text draft has since been assembled for integration and review; it must not be treated as mathematically validated or submission-ready until the proof, notation, and bibliographic gates pass.

No theorem is to be deleted, renumbered, merged, or silently demoted. If an audit finds an error, correct the claim and all dependent documents; correctness takes priority over preserving a claimed result.


## 9. First theorem-by-theorem internal recheck pass — 9 December 2026

### Theorem I — initial recheck completed

A fresh derivation was recorded in [THEOREM_I_INTERNAL_RECHECK_2026-12-09.md](theorem/THEOREM_I_INTERNAL_RECHECK_2026-12-09.md). It rechecks the two circle support minima, the convex-hull minimization step, the zero-projection degeneracies, the equality/tie case, and the constant segment length. No algebraic or logical defect was identified in that argument under the stated model. This is an internal re-derivation, not external specialist verification. The 3r-Lipschitz near-tie support-margin bound is now proved in Theorem I §6.3 and has a deterministic regression test.

### Theorem II — phase correction and remaining checks

The equation-level comparison file contains a required phase-convention correction: in the angular primitive, the integration constant is not the initial angle; the offset (2\arcsin(1/3)) is required. The reference translation vector is consistent only after that correction. The integrated article is recorded as amended. The exact full-cycle translation and (SU(2)) lift remain model-specific consequences whose priority is unresolved. The code-level mapping from an integrated rolling angular-velocity path into the generic (SU(2)) helper has not been regression-tested; this is a separate implementation check, not a substitute for the analytic proof.

### Theorems III–V — proof review not yet independently closed

The repository contains substantial internal proof records for III, IV and V, but the current pass has not yet completed a fresh end-to-end re-derivation of every proof step in those results. Their internal dispositions remain as stated in the theorem series; independent specialist review remains open. The next proof-review pass must follow the dependencies and obligations in Sections 4 and 5 above.

**Global disposition after this pass:** Theorem I has received a fresh internal recheck with no defect found; Theorem II has a documented phase correction and unresolved novelty/priority; Theorems III–V have internal proof dossiers but still require fresh adversarial rechecks and external specialist review. No all-theorems manuscript is submission-ready.


## 10. Logical redundancy and presentation hierarchy

Theorem III's pairwise statement is a special case of Theorem IV's equal-parity connectivity once the two loops' admissibility and common relative parity are verified. Theorem IV's component conclusion and nonempty-fibre consequence follow from Theorem V's weak equivalence, provided V is accepted. These logical implications do not make the earlier proof records useless: III gives an explicit construction, IV gives a direct component-classification proof, and V gives the stronger homotopy-type result. The integrated paper should say this explicitly and avoid presenting III, IV and V as three unrelated independent discoveries.

Theorem II is a separate segment-stratum dynamics/holonomy result; its full-cycle calculation is not to be described as a logical prerequisite for the hybrid path-space classification unless an actual proof dependency is identified.


## Current production addendum — 9 December 2026

The former six-theorem master described in this historical 9 December production note has been retired; the current all-ten master and its PDF are recorded in the 10 December production addendum and current Alpha audit register. The corrected Alpha-only workflow run 48273918125 passed 29 regression tests and generated all six PDFs (178 pages total). The final PDFs were committed in Alpha commit 713550d9510e47acad62fa0c4b67c2dd0c437e75; artifact 16267883550. The production and visual-inspection gate is complete. This does not close P1–P8: notation reconciliation, fresh adversarial proof review, external specialist review, exhaustive prior-art/citation-chain search, and bibliography reconciliation remain open. P10 professor review package remains not started; P11 metadata/author approval and P12 deposit/release/submission remain unauthorized without explicit author approval.


## Theorem VI addition — 9 December 2026

Theorem VI is a separate finite-mode topology result. In the synchronized J1 topology on \(SE(3)\times\{P_1,P_2,S\}\), convergence forces eventual exact agreement of the reduced mode itinerary after a common time change. The itinerary is locally constant and invariant under continuous homotopy. A positive dwell-time lower bound, a uniform switch-count bound and relative compactness of poses give ambient relative compactness. This result explains the fold-excursion obstruction in Gate 6.3b. Combined with Theorem IV parity it yields a necessary parity–itinerary label, but it does **not** classify components within a fixed parity–itinerary stratum. Infinite-switch/Zeno schedules remain open. The proof dossier is [here](theorem/THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md).


Theorem VI(f) combines the finite mode-itinerary invariant with Theorem IV's relative orientation parity. Because synchronized hybrid J1 convergence projects continuously to uniform convergence of continuous poses, any hybrid-J1 homotopy is also a uniform pose homotopy. The parity and itinerary are therefore jointly constant on hybrid-J1 path components. The resulting map to \(\mathbb Z_2\times\mathcal W(M)\) is a necessary label only; it is not asserted to classify components.


Theorem I now includes a proved global near-tie margin bound and deterministic regression script. Theorem II now includes a standalone quaternion-lift integration regression; this checks the frame/sign convention but does not settle priority for the exact full-cycle translation or create a production orbit integrator.


Theorem I's 3r-Lipschitz near-tie branch-margin proposition and Theorem II's reference quaternion-lift integration are now covered by separate standard-library Python workflows. The dedicated numerical CI run 48310635128 passed and uploaded test code plus JSON results as artifact 16287528419.
