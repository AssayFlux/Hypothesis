# Claim and proof register

| ID | Claim | Status | Required boundary / next action |
|---|---|---|---|
| GEO-01 | The body is the convex hull of the two specified perpendicular circles | Definition | Cite the established oloid literature; not novel |
| GEO-02 | \(m_1=-y/2-A\), \(m_2=y/2-B_*\) | Internally derived | Include zero-projection cases in the proof |
| GEO-03 | Strict regions have point support; tie has segment support | Internally derived | Explicitly handle degenerate directions |
| GEO-04 | Tie set is a simple closed curve | Internally derived | Four-arc joining and endpoint regularity |
| GEO-05 | \(d\cdot q=0\), \(\|d\|=\sqrt3\) | Internally derived; constant-length fact known | No novelty claim for constant length |
| KIN-01 | Segment no-slip iff angular velocity is parallel to the segment, with compatible linear velocity | Proved instantaneous proposition | Does not imply a dynamical law |
| KIN-02 | Segment direction evolves by \(dq/d\tau=-d\times q\) | Derived | Prescribed-control model only |
| FLOW-01 | \((dy/d\tau)^2=(1-4y^2)(2+y^2)\) | Independently re-derived | Check smooth continuation across coordinate turning points |
| FLOW-02 | \(P=2\sqrt2K(-1/8)\) | Independently re-derived | State elliptic parameter convention |
| HOL-01 | Segment orbit has \(SO(3)\) identity return and \(SU(2)\) lift \(-I\) | Derived from standard holonomy | Explicit initial phase and frame convention |
| HOL-02 | Segment-cycle translation vector | Independently derived under conventions | Check all four-lobe phase assembly and radius scaling |
| TOP-01 | \(\mathcal C_n\cong SO(3)\times\mathbb R^2\) | Proved for unrestricted contact poses | Do not identify with constrained path space |
| TOP-02 | Spinor terminal sheet is invariant under fixed-endpoint orientation homotopy | Standard covering-space fact | Not sufficient for constrained path classification |
| HOM-01 | Winding-1 and winding-3 specified loops are endpoint-preserving hybrid homotopic | Internally audited restricted theorem | Exact hypotheses and proof are in the 2026-12-08 audit |
| HOM-02 | Every same-relative-orientation-parity pair in PATH-01 is hybrid homotopic | Proved — Theorem IV | Gates 5.1–5.6; see THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md |
| HOM-03 | PATH-01 has exactly two path components whenever nonempty | Proved — Theorem IV | Parity invariance, both-parity representation, and equal-parity injectivity; exact scope in the final Gate 5 proof record |
| JUNC-01 | General necessary/sufficient point/segment junction classification across all regularity classes | Open | Theorem IV fixes and proves its declared instantaneous tie-compatibility rule; broader corner, grazing and Zeno junction classifications remain separate |
| GEN-01 | Positive classification generalizes to a specified broader convex support body | Open | Convexity alone is insufficient (HOM-25 refutes that transfer); specify a body and verify all seven model-specific obligations |
| PATH-01 | Finite-schedule globally \(C^1\) hybrid path space with positive-duration segment intervals and uniform \(C^0\) topology | Formally defined in FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md | This is one declared class, not every possible nonsmooth or infinite-switch trajectory |
| HOM-06 | Relative orientation parity in \(\pi_1(SO(3))\cong\mathbb Z_2\) is invariant for PATH-01 | Proved | Necessary invariant only; does not establish completeness |
| HOM-07 | PATH-01 has exactly two path components when nonempty | Proved — Theorem IV | The parity map induces a bijection with Z/2Z; does not classify other topologies or trajectory classes. |
| HOM-08 | Arbitrary positive-duration segment intervals can be removed by fixed-endpoint admissible homotopy | Proved (canonical claim; Theorem IV Gate 2) | Complete proof is in the Gate 2 normal-push-off and exact-translation-correction argument; see also HOM-11 duplicate disposition |
| HOM-09 | Exact translation correction works at arbitrary endpoint orientations | Proved by connector-conjugation | Uses the audited strict-chart rectangle holonomy basis and an admissible tie-stopped connector |

| HOM-10 | Translation-lift map extends continuously across the tie set for jointly continuous, tie-compatible velocity families | Proved conditionally | Does not establish continuity for arbitrary (C^0)-continuous homotopies, whose derivatives need not be controlled |

| HOM-11 | Duplicate identifier for the same segment-interval-removal proposition as HOM-08 | WITHDRAWN as a separate claim; substantive result retained under HOM-08 | No mathematical result is deleted; use HOM-08 as the single canonical register entry. The detailed proof remains in Theorem IV Gate 2 |
| HOM-12 | Both relative orientation parities are represented whenever PATH-01 is nonempty | Proved by inserting a zero-translation odd loop | Together with Theorem IV equal-parity injectivity, completes the two-component classification |

## Theorem IV gate reassignment (9 December 2026)

The former A–F gate labels are superseded by Gates 0–6. Gate 0 is the path-space definition; Gates 1–5 form the core classification proof architecture; Gate 6 is an optional topology-extension audit. The controlling dependency and sub-gate analysis is in [THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md](theorem/THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md). In particular, HOM-08 is Gate 2, HOM-10 is conditional Gate 3a, HOM-09 is Gate 3b, HOM-12 is Gate 4, and HOM-02/HOM-07 record the now-proved Gate 5 equal-parity injectivity and exactly-two-component classification.

## Proof standards

Every theorem statement must include:
- model and radius;
- support-plane normal and initial pose;
- control class;
- contact-mode schedule and allowed switches;
- path regularity;
- homotopy topology;
- complete endpoint conditions;
- all exceptional/degenerate cases.

A finite numerical test can expose a false identity but cannot establish a universal theorem. A code implementation is not a substitute for proof. Every claim must cite its definitions, derivation, proof dependencies, and relevant documents within this repository, together with external literature where appropriate.

## Additional equation-level controls (2026-12-08)

| ID | Claim | Status | Required boundary |
|---|---|---|---|
| SEG-03 | Tie differential \(\nabla\Delta=-d\) and \(\dot\Delta=w\cdot(q\times d)\) | Re-derived exactly | Only on the regular tie stratum |
| SEG-04 | Segment-compatible twist has \(\dot\Delta=0\) | Proved necessary first-order condition | Does not prove global junction reachability |
| SEG-05 | Either-sign local quadratic grazing departure | Local analytic result | Depends on the prescribed-control regularity |
| SEG-06 | Segment flow is a scalar reparameterization of one tie-curve vector field | Proved for the ideal segment mode | Does not make arbitrary tie points mutually reachable |
| SEG-07 | Exact segment period and translation holonomy | Re-derived under stated phase/frame conventions | Not a global path classification |
| POINT-01 | Point-mode translation one-form has nonzero local curvature | Exact local chart result | Must remain inside the strict unique-support chart |
| HOM-04 | Corrected inverse-singular-density reparameterization makes the actual tie preimages zero-twist in the winding-1/winding-3 homotopy | Proved under simple/fold tie-zero and strict-boundary-collar hypotheses | The earlier direct-cumulative formula is withdrawn; see TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md |
| HOM-05 | Exact point-mode rectangle corrections span the translation plane | Proved with subdivided local rectangles | Per-unit-width vectors are coefficients, not width-one loops in the local chart |

See the [equation-by-equation proof ledger](../mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md), [theorem series](../mathematics/THEOREM_SERIES.md), and [Theorem IV path-space proof gate](theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md).

| HOM-13 | Every finite-schedule admissible boundary path can be reparameterized through admissible fixed-endpoint paths to have zero pose velocity at isolated ties and segment-interval junctions, without a simple/fold tie-zero hypothesis | Proved — Gate 5.1 | Piecewise-cubic smoothstep fixes every tie time and has zero derivative there; see THEOREM_IV_GATE_5_1_BOUNDARY_TIE_STOPPING_LEMMA_2026-12-09.md |

| HOM-14 | Equal-relative-parity orientation paths with the same endpoints admit an exact-boundary homotopy in SO(3) with jointly continuous t-velocity | Proved — Gate 5.2 | Lift to S³, use simple connectivity, project and apply relative smoothing; orientation-only, not yet hybrid-admissible. See THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md |
| HOM-15 | For Gate-2-reduced finite-schedule boundary paths, an exact-boundary orientation homotopy can be chosen with finite slice tie sets and only simple/fold interior tie events | Proved — Gate 5.3 | Boundary sign collars plus relative transversality and Morse projection; does not impose instantaneous segment compatibility. See THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md |

| HOM-16 | A parameterized tie-stopping family exists through simple/fold interior events and arbitrary-order tie-stopped boundary paths | Proved — Gate 5.4 | Boundary-damped density `1+α(s)|f(s,u)|^{-1/4}` with `α(s)I(s)→0` at boundary parameters; see THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md |
| HOM-17 | The stopped orientation family has jointly continuous angular velocity and a jointly continuous translation lift | Proved — Gate 5.5 | At boundary ties the time-change derivative need not converge, but the product with the vanishing boundary angular velocity does; Gate 3a then applies. Same proof record. |
| HOM-18 | Exact translation correction can be glued continuously while retaining exact original boundary paths | Proved — Gate 5.6 | Fixed connector, bounded-family rectangle subdivision, endpoint-pause and connector-retrace insertion/removal collars. Same proof record. |

| HOM-19 | Theorem IV's equal-parity classification holds in the induced C1 topology on the same finite-schedule globally C1 admissible set | Proved — Gate 6.1 | Joint continuity of pose derivatives for all homotopy stages; see THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md |
| HOM-20 | Theorem IV's classification holds in the induced W1p topology on the same underlying set for 1≤p≤∞ | Proved — Gate 6.2 | C1 homotopy continuity and one-dimensional W1p-to-C0 embedding; does not classify merely-W1p paths |
| HOM-21 | Pose-only Skorohod J1 agrees with uniform topology on continuous pose paths | Proved — Gate 6.3a | Standard time-change argument; does not include a discrete mode signal |
| HOM-22 | Finite-corner piecewise-C1 finite-schedule paths have exactly two components when nonempty | Proved — corrected Gate 6.4 | Piecewise-cubic time change fixes each finite corner/tie/junction and has zero derivative there; the former product-integral proof is withdrawn; uniform C0 topology |
| HOM-23 | The former distance-to-K time change regularizes every bounded-velocity path with a closed nowhere-dense exceptional set | WITHDRAWN — Gate 6.5 correction | The formula zeros the derivative on K, not necessarily on the preimage of K; explicit one-corner counterexample in the Gate 6.5/6.6 correction audit |
| HOM-24 | A mode-labelled hybrid J1 topology is classified by relative parity alone | Not established | Fold-created shrinking mode excursions are not J1-continuous; separate topology and component analysis required |
| HOM-25 | Convexity alone guarantees transfer of the oloid support-stratum/path-classification theorem | Refuted | A strictly convex body such as a ball has only singleton exposed faces; a positive theorem for a specified second body remains open and requires seven model-specific checks |

| HOM-26 | Finite-corner paths can be flattened while preserving the actual corner times | Proved — corrected Gate 6.4 | Piecewise-cubic smoothstep on each interval between the finite exceptional times; see THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md |
| HOM-27 | For a positive-measure closed exceptional set K, no increasing C1 homeomorphism can have zero derivative on its preimage | Proved — Gate 6.5 obstruction | Area formula: |K|=|φ(φ⁻¹(K))|=∫φ⁻¹(K) φ'=0 would contradict |K|>0 |

| HOM-28 | Theorem IV's two-component classification extends to arbitrary infinite-switch or Zeno schedules | OPEN — Gate 6.5 | The former distance-to-K flattening lemma is withdrawn; positive-measure exceptional sets obstruct that time-change strategy. No infinite-schedule component classification is claimed; see THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md |


## Theorem V claims — current proof register

| ID | Claim | Status | Required boundary / next action |
|---|---|---|---|
| HOM-29 | Degree-at-most-two inverse-integral time change continuously stops at all polynomial zeros | INTERNAL PROOF COMPLETE; REVIEW OPEN — Theorem V Gate V1 | Uniform degree-two sublevel estimate, uniform integrability, Vitali L1 convergence, inverse continuity and derivative continuity at simple/double and endpoint roots. See THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md |
| HOM-30 | Exact rectangle loop translation is \((I-Z(\delta))W(a)\) | INTERNAL PROOF COMPLETE; REVIEW OPEN on strict charts — Theorem V Gate V2 | Contact-point derivative and spatial equivariance of the reverse tilt; see THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md |
| HOM-31 | Uniform small-translation loops exist at every orientation, including tie orientations | INTERNAL PROOF COMPLETE; REVIEW OPEN — Theorem V Gate V3 | Exact cubic rectangle map, smooth divided extension, compact-side quantitative uniform IFT, strictness, continuous cutoff/connector assembly, exact target translation, finite-schedule global C1 admissibility and continuity at v=0. See THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md |
| HOM-32 | Every pair of sufficiently close contact poses, including tie poses, admits a continuously varying paused admissible connector | INTERNAL PROOF COMPLETE; REVIEW OPEN — Theorem V Gate V4 | Product tubular metric, at-most-two polynomial tie roots, paused no-slip lift, continuous translation correction and exact complete endpoints. See THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md |
| HOM-33 | Variable-endpoint admissible path endpoint map is a Serre fibration in uniform \(C^0\) topology | INTERNAL PROOF COMPLETE; REVIEW OPEN — Theorem V Gate V5 | Contractible total path space and explicit compact-disk homotopy lifting using V4 local paused connectors. No Hurewicz upgrade claimed. See THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md |
| HOM-34 | Orientation projection between fixed-endpoint fibres is a weak homotopy equivalence | INTERNAL PROOF COMPLETE; REVIEW OPEN — Theorem V Gate V6 | Natural map of endpoint Serre fibrations; base projection M→SO(3) is a homotopy equivalence; long exact sequences give all homotopy-group isomorphisms and the π0 bijection. See THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md |
| HOM-35 | Every endpoint pair has a nonempty admissible path space and each component has \(\pi_1=0\), \(\pi_2\cong\mathbb Z\) | INTERNAL CONSEQUENCE; REVIEW OPEN — Theorem V | Nonempty fibres from V5; two components, simply connected components and \(\pi_2\cong\mathbb Z\) from weak equivalence with \(\Omega SO(3)\). See the V6 proof record |


## Theorem V current proof disposition — 9 December 2026

HOM-29 through HOM-35 have internal proof records at the exact finite-schedule globally C1 and uniform C0 scope. This is an internal proof disposition, not independent verification. The controlling records are V1 tie-stopping, V2 strict-chart rectangle identity, V3 uniform small-translation steering, V4 tie-inclusive local endpoint steering, V5 endpoint Serre fibration, and V6 weak homotopy equivalence. The earlier partial V3 checkpoint is superseded. Independent specialist review, exhaustive novelty assessment, and final bibliography reconciliation remain open. See [Theorem V deep audit](theorem/THEOREM_V_DEEP_AUDIT_AND_DOCUMENTATION_RECONCILIATION_2026-12-09.md).

## Whole-series review control

The atomic claim register contains claims for the ten-result programme (I–X), but coverage and proof status are uneven: the detailed HOM series primarily records I–VI, while separate IMP/ENT/DEN/COV entries record selected VII–X claims. Read it together with the theorem-specific dossiers and whole-series audit; an entry marked internally proved is not independent specialist verification. Its theorem-level proof status must be read together with [WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md](WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md). Internal proof records are not external specialist verification. The active publication target is the all-theorems manuscript in paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md.


| HOM-36 | Synchronized hybrid J1 convergence forces eventual exact reduced mode-itinerary agreement and convergent matched switch times | INTERNAL PROOF COMPLETE — Theorem VI | Finite-switch càdlàg mode signals in finite discrete alphabet; same time change acts on pose and mode. |
| HOM-37 | Reduced mode itinerary is invariant under continuous synchronized hybrid-J1 homotopy | INTERNAL PROOF COMPLETE — Theorem VI | Local constancy from discrete mode metric; not a complete component invariant. |
| HOM-38 | Bounded switch count, positive dwell time and relatively compact pose family imply ambient hybrid-J1 relative compactness | INTERNAL PROOF COMPLETE — Theorem VI | Closed admissible subfamilies inherit compactness only if closed in ambient hybrid J1. |

| HOM-39 | Theorem IV relative parity combined with Theorem VI mode itinerary defines a well-defined necessary label on fixed-endpoint hybrid-J1 path components | INTERNAL COROLLARY COMPLETE — Theorem VI | Pose projection sends hybrid-J1 homotopies to uniform pose homotopies; the product label is not claimed complete. |


| TH-I-10 | Quantitative near-tie support-margin bound and strict active-branch stability | ANALYTIC PROOF COMPLETE; DETERMINISTIC REGRESSION ADDED | Global 3r-Lipschitz estimate; zero-projection cases included for branch identity, not point-coordinate stability. |
| TH-II-19 | Numerical quaternion integration of the Theorem II body-angular-velocity path confirms the negative SU(2) endpoint lift | REGRESSION ADDED; ANALYTIC HOLONOMY PROOF REMAINS PRIMARY | 4,096-step RK4, support closure and lift-sign checks at 1e-9; not a production orbit integrator. |



| IMP-01 | Finite-contact Delassus matrix is positive definite under full-row-rank contact rows | Proved | Requires (M>0) and independent normal rows; see Theorem VII dossier |
| IMP-02 | Declared simultaneous Newton complementarity law has a unique impulse | Proved conditionally | This is the selected mathematical law, not universal simultaneous-impact physics |
| IMP-03 | Kinetic energy is non-increasing under the declared law for closing active contacts | Proved conditionally | (g^-\le0), common (e\in[0,1]); actual oloid segment-impact validation open |
| ENT-01 | Bounded positive temperature makes ∫D/T finite iff ∫D finite | Proved | (D\ge0), (0<T_{min}\le T\le T_{max}<\infty) |
| ENT-02 | Power-law dissipation tail has finite entropy exactly for exponent (p>1) | Proved conditionally | Requires the stated bounded-temperature model and (D_0>0) |
| DEN-01 | First variations of mass, centre of mass and inertia under density perturbation | Proved | Fixed body region; perturbation remains nonnegative |
| DEN-02 | Fixed-angular-momentum first-order angular-velocity response | Proved conditionally | No external torque or angular-momentum flux during variation |
| STA-01 | Lyapunov stability persists under (2\|P\|_2\|E\|_2<\lambda_{min}(Q)) | Proved | Specified Hurwitz linearization; does not yield an oloid threshold until (A(\mu)) and sensitivity are derived |



## Theorem VII–IX physical model claims — 9 December 2026

| ID | Claim | Status | Exact boundary |
|---|---|---|---|
| IMP-04 | Oloid tie-segment endpoint normal rows are independent | Proved | Rigid body, non-degenerate tie segment, stationary plane |
| IMP-05 | Distributed nonnegative line-normal impulse reduces exactly to two endpoint barycentric impulses | Proved | Affine rigid-body normal velocity, frictionless line contact |
| IMP-06 | Common-Newton-restitution impact has unique endpoint impulse moments and non-energy-increasing rigid-body velocity jump | Proved conditionally | \(M_6>0\), both endpoints closing, common \(e\in[0,1]\); no tangential impulse; line-pressure measure itself may be nonunique |
| ENT-03 | Rolling-resistance couple \(Q_r=-c_r\dot\theta\) dissipates \(D=c_r\dot\theta^2\) | Proved | Declared one-coordinate phenomenological constitutive law |
| ENT-04 | Coast-down plus lumped thermal reservoir has finite total entropy | Proved | \(J_{\min}>0,C,h,T_a,T_0>0\), unforced motion, and conservative potential bounded below |
| ENT-05 | Maintained nonzero rolling speed has positive asymptotic entropy rate | Proved | \(c_r>0\), constant nonzero speed, lumped thermal model |
| DEN-03 | Exact density-mode central-inertia expansion and norm remainder | Proved | Fixed body region; frozen density-profile comparison |
| DEN-04 | Intermediate-axis torque-free flight growth exponent | Proved/classical | Distinct principal moments; detached torque-free interval |
| DEN-05 | Density perturbation preserves principal-moment ordering inside the explicit gap bound | Proved | Frozen perturbation mode and \(M_\epsilon\ge M_{\min}>0\) |
| DEN-06 | Fixed-angular-momentum intermediate-axis growth-rate sensitivity | Proved | Simple principal moments; frozen density-mode comparison |
| DEN-07 | Exact adjacent-gap crossing for symmetric zero-first-moment diagonal density modes | Proved | \(\Delta I\) diagonal in the principal frame and \(\rho_\epsilon\ge0\) |

These results close the stated physical-model gates only. They do not establish frictional/compliant impact, a material-specific rolling-resistance coefficient, time-dependent mass transport, or continuous-contact rolling stability.
