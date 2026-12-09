# SABNAM — mathematical results and open questions

**Research version:** `v0.1.0`

This file separates established dependencies, internally derived model-specific results, the restricted homotopy theorem, and unresolved research targets.

## Established model-specific results

1. The lower support minima are \(m_1=-y/2-\sqrt{x^2+y^2}\) and \(m_2=y/2-\sqrt{y^2+z^2}\).
2. The tie set \(\Delta=0\) is a simple closed curve with four coordinate arcs.
3. The segment vector satisfies \(d\cdot q=0\) and \(\|d\|=\sqrt3\) at unit radius.
4. The segment-mode support-direction flow is \(dq/d\tau=-d(q)\times q\).
5. Its scalar first integral is \((dy/d\tau)^2=(1-4y^2)(2+y^2)\).
6. Its normalized period is \(P=2\sqrt2K(-1/8)\), with the elliptic parameter convention stated in FOUNDATIONS_AND_CONVENTIONS.md.
7. Under the stated frame and phase conventions, one segment cycle returns to the identity in \(SO(3)\), has continuous lift \(-I\) in \(SU(2)\), and produces translation \((40\pi/27,-8\pi\sqrt2/27,0)\) at unit radius.
8. A specific pair of strict point-mode loops with fibre winding 1 and 3 are endpoint-preserving homotopic in the globally \(C^1\), finite-schedule path space. The proof uses the corrected inverse-singular-density tie-stop under simple/fold transversality and endpoint-flat rectangle concatenation.

## Standard mathematical dependencies

- \(\pi_1(SO(3))\cong\mathbb Z_2\).
- The covering \(SU(2)\to SO(3)\) and path lifting.
- The ordinary topology of the unrestricted fixed-plane contact-pose manifold \(\mathcal C_n\cong SO(3)\times\mathbb R^2\).
- Convex support functions and exposed-face properties.
- Spatial rigid-body kinematics and standard geometric holonomy.
- Relative transversality and Morse genericity.

These are not claimed as new SABNAM discoveries.

## Restricted theorem

The winding-1/winding-3 result is the only theorem whose statement is restricted to one explicit pair of paths. It is not the only endpoint-preserving homotopy result in the series: Theorem IV proves the two-component classification at its declared scope, and Theorem V proves the weak homotopy type and endpoint-fibre nonemptiness. The pairwise construction is recorded in research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md.

## Theorem IV path-space result

The finite-schedule, globally \(C^1\) path space with positive-duration segment intervals, complete \(SE(3)\) endpoints, and uniform \(C^0\) topology is now defined in research/theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md. Relative orientation parity in \(\pi_1(SO(3))\cong\mathbb Z_2\) is proved invariant under fixed-endpoint homotopy in this space.

Theorem IV's internal proof argument is complete at its declared scope. Positive-duration segment intervals are removable; both relative orientation parities are represented whenever the path space is nonempty; and equal-parity injectivity is established by Gates 5.1–5.6. Theorem V internally supplies nonemptiness for every endpoint pair. Independent specialist review remains open. The final boundary-damped tie-stopping, joint velocity/translation lift, and exact endpoint-gluing proof is in research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md. Whenever the declared path space is nonempty, the parity map classifies exactly two path components. Remaining questions concern independent review and extensions beyond the frozen model.

## Open questions

1. Obtain independent specialist verification of the Gate 5.4 boundary-damped density estimates, Gate 5.6 collar gluing, and Gate 6 extensions.
2. Determine whether parity is complete in the explicitly defined mode-labelled hybrid J1 topology; the present fold-event homotopy is not J1-continuous in the discrete mode signal.
3. Determine the full component classification for arbitrary infinite-switch and Zeno schedules beyond the bounded-velocity nowhere-dense regularization lemma.
4. Test the Gate 0–5 transfer hypotheses on a specified second convex body and prove or refute a corresponding classification.

## Explicit non-claims

No universal two-component classification beyond the declared oloid model, force-driven reachability result, friction/impact theorem, new \(SU(2)\) connection, or cryptographic security claim is established.

## Theorem-series designation

The canonical research title is **SABNAM: A Mathematical Framework for Hybrid Rolling Geometry, Geometric Phase, and Constrained Path-Space Topology**. The numbered results form the SABNAM theorem series, authored by Md Safarujjaman and dedicated to Sabnam Sultana under the name SABNAM. SABNAM is expanded as **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. Theorem I records support geometry; Theorem II records segment-stratum flow and exact holonomy; Theorem III records the restricted pairwise homotopy; Theorem IV records the full fixed-endpoint hybrid path classification. Theorem IV is internally proved at its declared scope: exactly two components whenever the path space is nonempty. See mathematics/THEOREM_SERIES.md and the final Gate 5 proof record.

## Equation control

The principal formulas have been indexed individually, with derivations, internal cross-references, assumptions and proof status, in mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md. The current pairwise homotopy proof has two important refinements: tie-stopping at isolated tie times, and subdivision of the exact translation-correction rectangles so they remain inside the local support chart.


Gate 5.2–5.3 proof: research/theorem/THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md.


**Theorem IV proof closure (9 December 2026).** Gates 5.4–5.6 are proved in [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](../research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md). Equal-parity injectivity follows, so the parity invariant classifies exactly two components whenever the declared path space is nonempty. Remaining work is independent proof review, prior-art/novelty assessment, and optional extensions beyond the declared model—not an open Gate 5 proof obligation.


**Gate 6 audit completed (9 December 2026).** Same-set C1/W1p and pose-only J1 comparisons, plus finite-corner extension, are proved in [the Gate 6 record](../research/theorem/THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md). The remaining open questions concern genuinely different hybrid-mode or infinite-schedule spaces and new geometries.


## Gate 6.5/6.6 correction (9 December 2026)

The controlling proof correction is [THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md](../research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).

- **Finite corners:** proved by a piecewise-cubic increasing time change that fixes every finite corner/tie/junction time and has zero derivative there. The earlier normalized product-integral formula is withdrawn because it need not fix those times.
- **Infinite switches/Zeno:** open. The earlier distance-to-K formula is withdrawn: its derivative vanishes on K, but the corners of the composition occur on the preimage of K. A positive-measure closed nowhere-dense set obstructs any C1 time change with zero derivative on that preimage.
- **Other convex bodies:** universal transfer from convexity alone is refuted by strict convexity (a ball has singleton exposed faces). Transfer to a specified second body remains open and requires all seven model-specific checks.

These corrections do not alter Theorem IV's original finite-schedule, globally C1 oloid statement.


## Theorem V — internal proof dossier and review status

The weak homotopy equivalence of the canonical finite-schedule, globally \(C^1\), point/segment hybrid no-slip oloid path space with \(\Omega SO(3)\) is internally argued to be a weak homotopy equivalence at the declared scope, including endpoints on the tie surface. Independent specialist verification remains OPEN. Every complete endpoint pair is joined by an admissible path; there are exactly two path components, and each component is simply connected with \(\pi_2\cong\mathbb Z\).

**Model boundary:** this is the hybrid support-contact model of the oloid convex hull, not the classical simultaneous two-contact, one-degree-of-freedom rolling model.

The proof uses V1 tie-stopping, V2 strict-chart rectangle displacement, V3 uniform small-translation steering, V4 tie-inclusive local endpoint steering, V5 endpoint Serre fibration and V6 the natural long-exact-sequence comparison. The stronger Hurewicz-fibration claim is not made. See the [Theorem V proof programme](../research/theorem/THEOREM_V_HOMOTOPY_TYPE_OF_NO_SLIP_OLOID_PATH_SPACE_PROGRAMME_2026-12-09.md) and [V6 proof](../research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md).

Independent specialist review, exhaustive novelty/priority assessment and publication hardening remain outstanding.

## Whole-series audit control

The canonical series has six numbered theorems, I–V. Theorems I–VI, including the synchronized hybrid J1 mode-itinerary theorem, must all be included in the final all-theorems manuscript. Supporting local-connection, algebraic-transport, conditional-connection and reduced-Lagrangian results remain separate.

See the [whole-series audit](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md) and [active all-theorems manuscript plan](../paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md).


## Theorem VI — mode-labelled hybrid J1

Theorem VI proves that synchronized hybrid J1 convergence preserves the reduced finite mode itinerary eventually, with matching switch times. The itinerary is a homotopy invariant. Pose-only J1 remains equivalent to uniform convergence on continuous pose paths, but it is strictly weaker than the synchronized mode-labelled topology. A positive dwell-time and bounded-switch compactness criterion is proved in the ambient path space.

**Still open:** component classification within each fixed parity–itinerary stratum; infinite-switch/Zeno schedules; closure of the exact globally-C1 no-slip admissible subset under hybrid J1. Combining Theorem VI with Theorem IV yields a necessary parity–itinerary label on hybrid-J1 components, but does not upgrade Theorem IV's full classification to hybrid J1.



## Theorems VII–IX — conditional physical extensions

**VII — Multi-contact impact.** For a finite active contact set with (M>0), full-row-rank normal matrix (A), closing pre-impact normal velocities (g^-=Au^-\le0), and the declared simultaneous Newton complementarity law, the impulse is unique and the kinetic-energy jump is non-positive. The law's physical validity for the oloid segment support, friction, redundant contacts and repeated impacts remain open. See [Theorem VII proof](../research/theorem/THEOREM_VII_MULTI_CONTACT_IMPACT_PROOF_2026-12-09.md).

**VIII — Long-time entropy.** If (D(t)\ge0) and (T(t)) is bounded above and away from zero, cumulative internal entropy generation ∫D/T is finite exactly when ∫D is finite. For a power-law dissipation tail (D(t)=D_0(1+t/\tau)^{-p}), convergence occurs exactly for (p>1). The physical dissipation law and thermal model remain open. See [Theorem VIII proof](../research/theorem/THEOREM_VIII_LONG_TIME_ENTROPY_CRITERION_2026-12-09.md).

**IX — Density and stability.** The first variations of mass, centre of mass and inertia under ρε=ρ0+εη are derived. At fixed angular momentum the first-order angular-velocity change is δω=−I₀⁻¹(δI)I₀⁻¹L. For a specified Hurwitz linearization, the Lyapunov inequality gives a sufficient norm margin preserving stability under a matrix perturbation. The oloid-specific density transport, dynamics and sensitivity constants remain open. See [Theorem IX proof](../research/theorem/THEOREM_IX_DENSITY_INERTIA_LYAPUNOV_MARGIN_2026-12-09.md).

These are conditional analytic results. They do not yet establish a physical oloid impact law, entropy-production trajectory, or mass-induced destabilization threshold.
