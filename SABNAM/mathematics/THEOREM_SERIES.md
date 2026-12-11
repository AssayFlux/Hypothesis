# SABNAM — A Theory of Hybrid Rolling Geometry, Geometric Phase, and Constrained Path-Space Topology

**Research version:** `v0.1.0`

**Series author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana (SABNAM)  
**Programme expansion:** **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**

The canonical research title is **SABNAM: A Mathematical Framework for Hybrid Rolling Geometry, Geometric Phase, and Constrained Path-Space Topology**. The numbered results below form the SABNAM theorem series; the title does not imply that the entire programme is already a proved theorem. Its individual theorem statements are numbered with Roman numerals. A numeral identifies a distinct mathematical result; it does not imply that an open conjecture has been proved.

## Theorem I — Point-or-segment support-face classification

**Statement.** For every nonzero support direction of the specified oloid convex hull, the exposed support face is either a single point or the segment joining the two unique generating-circle minimizers. No entire generating circle is exposed.

**Status:** Proved for the declared convex-hull model. The constant segment length √3 r is also a known oloid property and is not claimed as novel.

## Theorem II — Segment-stratum flow and exact one-cycle holonomy

**Statement.** Under the declared ideal segment no-slip constraint and prescribed scalar control, the support direction follows the one-dimensional tie-stratum vector field. Its global angular parametrization has period \(P=2\sqrt2K(-1/8)\). The ruling-direction angle satisfies \(d\alpha/d\tau=4y\). One normalized cycle returns the orientation to its initial value, has continuous \(SU(2)\) lift \(-I\), and produces horizontal translation of magnitude \(8\sqrt3\pi/9\) per unit radius. The reference-pose translation is \((40\pi/27,-8\sqrt2\pi/27,0)\).

**Status:** The segment vector field, first integral, elliptic period, ruling-angle rate, spherical-holonomy argument, and exact translation are independently derived in [INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md](../research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md) and independently reconciled with the alternative angular-parametrization proof in [INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md](../research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md). The equation-level comparison in [PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md](../research/theorem/PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md) establishes that the support geometry, constant ruling length, two-point no-slip axis, tie-orbit parameterization, and ruling-angle law re-express classical oloid rolling results of Dirnböck–Stachel (1997) and Kuleshov et al. (2011). Dirnböck–Stachel also give an explicit rigid-motion formula whose centre-path derivative matches the SABNAM translation integrand on the compared regular branch. General rolling geometric-phase theory predates SABNAM (Levi, 1993). The exact full closed-orbit translation and the (SO(3)/SU(2)) endpoint extraction are not stated explicitly in these two oloid papers, but their priority remains unresolved; no novelty claim is made. Moghadasi (2004) proves global endpoint reachability for a different smooth-body, no-slip-and-no-spin rolling model; that is not a fixed-endpoint path-component classification and does not directly apply to SABNAM's point-mode no-slip-only model, where spin about the support normal is permitted. The precise distinction is recorded in the prior-work audit and foundations. The holonomy is part of the complete \(SE(3)\) endpoint, not an independent hidden path coordinate.

## Theorem III — Restricted endpoint-preserving hybrid homotopy

**Statement.** The two specifically constructed strict point-mode loops with fibre winding numbers 1 and 3 are homotopic through admissible contact paths with the complete SE(3) endpoint fixed, in the globally C¹, finite-schedule path space defined for Theorem IV. The construction uses a based orientation homotopy, relative transversality and Morse projection of the tie preimage, the corrected inverse-singular-density tie-stop for simple/fold tie zeros, point-mode no-slip translation lifting, and exact local rectangle corrections with endpoint-flat edge and concatenation reparameterizations. The point-mode constraint is no-slip only and permits spin about the support normal; it is not classical no-slip-and-no-spin rolling.

**Status:** Proved for this specified pair in the declared globally C¹ path space, subject to final independent specialist review. A targeted prior-art assessment, including the theorem-level Lawson–Kizil admissible-path comparison, is recorded in the literature audit and claim-to-prior-art matrix; novelty and priority remain unresolved. The complete proof is now included in Appendix A of the manuscript: it covers the corrected family tie-stop, point-mode translation lift, exact two-direction rectangle correction with shrinking correction loops, and endpoint-flat concatenation. The full article draft is in [SABNAM_holonomy_homotopy_article_draft.md](../paper/SABNAM_holonomy_homotopy_article_draft.md). It does not classify all admissible paths and does not insert positive-duration segment-flow intervals.

## Theorem IV — Full fixed-endpoint hybrid path classification

**Defined path space.** The target is the finite-schedule, globally \(C^1\), prescribed-control no-slip path space \(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\), with point and positive-duration segment intervals, instantaneous segment compatibility at every tie, complete endpoints fixed in \(SE(3)\), and the uniform \(C^0\) topology. Its canonical definition is in [FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md](../research/theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md), and the Gate 0 consistency audit is in [THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md](../research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md).

**Classification statement.** Whenever this declared path space is nonempty, its path-component set is classified by relative orientation parity, with exactly two components. Theorem V proves nonemptiness for every complete endpoint pair in the same model.

**Proved necessary invariant.** Relative orientation parity in \(\pi_1(SO(3))\cong\mathbb Z_2\) is invariant under every fixed-endpoint homotopy in this path space.

**Theorem IV conclusion.** If the declared path space is nonempty, it has exactly two path components, distinguished by relative orientation parity. The parity map induces a bijection \(\pi_0(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1))\cong\mathbb Z_2\).

**Gate status (reassigned 9 December 2026).** The complete gate map and audit are in [THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md](../research/theorem/THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md):
- **Gate 0 — definition:** complete.
- **Gate 1 — parity invariance:** proved.
- **Gate 2 — removal of positive-duration segment intervals:** proved with explicit two-stage connector-retrace boundary-collar gluing.
- **Gate 3a — translation-lift continuity:** proved conditionally for jointly continuous, tie-compatible velocity families; not implied by uniform \(C^0\) continuity alone.
- **Gate 3b — arbitrary-base exact translation correction:** proved pointwise; its parameterized use is relative to the connector retrace.
- **Gate 4 — representation of both parities when the path space is nonempty:** proved.
- **Gate 5 — equal-parity injectivity for arbitrary admissible paths:** **PROVED**. Gates 5.1–5.6 are closed. Gate 5.4 uses a boundary-damped singular density to handle simple/fold interior ties and arbitrary-order boundary ties; Gate 5.5 proves joint angular-velocity continuity and applies Gate 3a; Gate 5.6 applies Gate 3b with endpoint-pause and connector-retrace collars.
- **Gate 6 — topology and regularity extension audit:** **COMPLETED AT A BOUNDED SCOPE**. Same-set C1 and W1p (1≤p≤∞), pose-only J1, and finite-corner piecewise-C1 extension is proved using a corrected piecewise-cubic time change; mode-labelled J1 and arbitrary infinite/Zeno schedules remain outside the claim. The former infinite-switch flattening lemma is withdrawn. Convexity-alone transfer is refuted; per-body transfer remains open.

**Current result.** If the path space is nonempty, Gates 1 and 4 imply at least two path components. Gate 5 proves equal-parity connectivity. Combined with parity invariance (Gate 1) and representation of both parities (Gate 4), this yields exactly two path components whenever the path space is nonempty. Theorem IV is **PROVED** at the stated scope.

## Theorem V — Weak Homotopy Type of the Hybrid Support-Contact Path Space of the Oloid

**Theorem statement.** Let \(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\) be the canonical finite-schedule, globally \(C^1\), point/segment no-slip path space with instantaneous tie compatibility, exact complete \(SE(3)\) endpoints and uniform \(C^0\) topology. Let \(\mathcal Q(R_0,R_1)\) be the ordinary continuous orientation path space with the same orientation endpoints. For every pair of contact poses \(g_0=(R_0,p_0)\), \(g_1=(R_1,p_1)\), including endpoints on the tie surface, the orientation projection
\[
\rho:\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\longrightarrow\mathcal Q(R_0,R_1),
\qquad (R,p)\longmapsto R
\]
is a weak homotopy equivalence.

**Status:** **INTERNAL PROOF DOSSIER COMPLETE; INDEPENDENT SPECIALIST REVIEW OPEN.** The proof reconciles the exact path class with Theorem IV, establishes continuous polynomial tie-stopping, exact strict-chart rectangle displacement, uniform small-translation steering at every orientation, tie-inclusive local endpoint steering, and a Serre-fibration comparison. The stronger Hurewicz-fibration assertion in the source draft is not claimed; the directly proved Serre property is sufficient for the long exact homotopy sequence.

**Consequences:** every endpoint fibre is nonempty and weakly equivalent to \(\Omega SO(3)\). There are exactly two path components, and each component is simply connected with \(\pi_2\cong\mathbb Z\):
\[
\pi_0(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}})\cong\mathbb Z_2,\qquad
\pi_1(\mathcal P^{(c)})=0,\qquad
\pi_2(\mathcal P^{(c)})\cong\mathbb Z.
\]

**Proof records:**
- [V1 continuous polynomial tie-stopping](../research/theorem/THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md).
- [V2 exact strict-chart rectangle identity and V3 uniform small-translation steering](../research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md).
- [V4 tie-inclusive local endpoint steering](../research/theorem/THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md).
- [V5 endpoint Serre fibration](../research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md).
- [V6 weak homotopy equivalence](../research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md).
- [Theorem V proof programme and gate register](../research/theorem/THEOREM_V_HOMOTOPY_TYPE_OF_NO_SLIP_OLOID_PATH_SPACE_PROGRAMME_2026-12-09.md).
- [Theorem V targeted prior-art and literature audit](../research/THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md).

**Model boundary:** Theorem V is for the hybrid support-contact model of the oloid convex hull: generic orientations have one active support point, while the tie surface has a segment support face. It is not the classical simultaneous two-contact, one-degree-of-freedom rolling model studied by Kuleshov et al. (2011). This distinction is essential to the theorem's scope; see the [prior-art audit](../research/THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md).

**Review boundary:** the proof argument is internally complete, but independent specialist verification has not been obtained. The result is not peer-reviewed or submission-ready; exhaustive priority assessment and final bibliography reconciliation remain outstanding. Theorem V is the central result in the ten-result programme. The integrated master also contains Theorems I–IV and VI–X, each with its own model boundary; see [the all-theorems manuscript plan](../paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md) and [whole-series audit](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md). See the [deep audit and documentation reconciliation](../research/theorem/THEOREM_V_DEEP_AUDIT_AND_DOCUMENTATION_RECONCILIATION_2026-12-09.md).

## Ten-theorem architecture

The controlling ten-result structure, central research question, model boundaries, dependencies and open proof gates are recorded in [TEN_THEOREM_RESEARCH_ARCHITECTURE.md](TEN_THEOREM_RESEARCH_ARCHITECTURE.md). Theorem V is the central weak-homotopy result. Theorems VII–IX now have analytic, model-specific closures: VII is frictionless rigid-body line impact under a common Newton restitution law; VIII is one-coordinate rolling resistance with a lumped thermal reservoir; IX is frozen-density inertia variation and torque-free detached-flight stability. Their material calibration, friction/compliance, spatial thermal fields, mass-flux dynamics and continuous-contact rolling stability remain outside scope. Theorem X's scale/frame covariance proof is complete internally. The former quantum/relativistic scale questions are exploratory only.

## Publication and naming safeguards

1. The series title is a research identity and dedication, not evidence of novelty.
2. The SABNAM expansion is the programme's broad identity; it does not assert that every subject in the expansion has already been solved.
3. A theorem number must correspond to a complete statement with explicit hypotheses and proof.
4. Theorem III must always retain its pairwise scope.
5. Theorem IV is proved for the exact declared path space; extensions to other topologies and trajectory classes require separate theorems.
6. Every installment must distinguish standard results, known oloid properties, model-specific derivations, and genuinely new claims.


The orientation-stage proof for Gates 5.2–5.3 is [THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md](../research/theorem/THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md); the full hybrid completion is in [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](../research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).


The complete final proof is [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](../research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md). Gates 5.2–5.3 are orientation-family lemmas; Gates 5.4–5.6 complete the admissible hybrid homotopy and exact endpoint gluing.


**Gate 6 proof record:** [THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md](../research/theorem/THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md). Gate 6 is an extension audit, not a fifth theorem and not a universal rolling-body classification.


**Gate 6 correction:** The finite-corner extension is proved by a piecewise-cubic time change fixing every exceptional time. The earlier product-integral proof is withdrawn. The earlier infinite-switch/Zeno flattening lemma is withdrawn because it did not control the preimage of the switch set; classification remains open. Convexity alone cannot transfer the theorem, as strictly convex bodies have singleton exposed faces. A particular second-body theorem remains open. See [the corrected Gate 6.5/6.6 audit](../research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).

## Whole-series audit and active manuscript control

The canonical theorem series comprises Theorems I–X: I–VI are the geometric/topological core and synchronized-mode extension; VII–IX are model-specific physical extensions; X is the scale/frame covariance result. The active repository-wide review and proof obligations are in [WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md). The master manuscript plan is [SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md](../paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md).

Theorems I–VI retain their original numbers and form the geometric/topological core: I is the support-face result; II is the segment-stratum/holonomy result with novelty unresolved; III is one explicit pairwise homotopy; IV is the two-component classification conditional on nonemptiness; V is the weak-homotopy result with an internal V0–V6 dossier and external review still open; VI is the synchronized hybrid-J1 mode-itinerary result. Theorems VII–IX are separate conditional physical-model extensions, and X is the scale/frame covariance result. Supporting connection, matrix-transport, conditional-connection and Lagrangian calculations are not additional numbered theorems.

The all-ten-theorem master source has been assembled and is maintained as an integration/review artifact. It must contain I–X with their complete hypotheses, theorem-specific proofs and prior-art boundaries. Its existence does not mean the proof, citation, novelty or experimental gates have passed; those remain tracked in the master plan.


**Whole-series audit:** Theorem I received a fresh internal recheck on 9 December 2026; no defect was found in the support-face argument. See [THEOREM_I_INTERNAL_RECHECK_2026-12-09.md](../research/theorem/THEOREM_I_INTERNAL_RECHECK_2026-12-09.md). The phase-convention correction for Theorem II is recorded in the prior-work comparison. Theorem III–V still require fresh end-to-end adversarial rechecks; Theorem VI has its own finite-mode proof dossier and independent specialist review. See [whole-series audit](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md).


**Logical hierarchy for the integrated paper:** Theorem III is a specified pairwise instance subsumed by Theorem IV's equal-parity connectivity (with matching hypotheses); retain it as an explicit constructive result, not as a full classification. Theorem V strengthens IV and implies its nonempty two-component conclusion if V is accepted. Theorem II remains a separate segment-stratum holonomy result, not an assumed dependency of the path-space theorems. See [whole-series audit](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md).


## Theorem VI — Mode-itinerary rigidity and compactness in synchronized hybrid J1

**State space.** Finite-switch hybrid paths \(z=(g,m)\), with continuous \(SE(3)\)-valued pose \(g\), right-continuous finite-state mode signal \(m\in\{P_1,P_2,S\}\), and one common Skorokhod time change for the product state.

**Statement.** Hybrid J1 convergence is equivalent to eventual equality of the reduced ordered mode itinerary, convergence of the corresponding switch times, and uniform convergence of the pose after the same switch-matching time changes. Consequently the itinerary is locally constant and invariant under continuous hybrid-J1 homotopies. A fold that creates or deletes a nonempty mode interval is not hybrid-J1 continuous. Families with uniformly bounded switch count, a positive dwell-time lower bound, and relatively compact pose components are relatively compact in the ambient hybrid-J1 space.

**Status:** Internal proof complete for the finite-switch ambient model and its restriction to the stated admissible subset. Combined with Theorem IV's relative orientation parity, the itinerary gives a necessary parity–itinerary label on fixed-endpoint hybrid-J1 components. This label is not asserted complete: multiple components may share it. Infinite-switch/Zeno schedules remain open. The general J1 machinery is established mathematics; no novelty claim is made for it. See [Theorem VI manuscript](../manuscripts/Theorem-VI/Manuscript_Theorem_VI.text) and [proof dossier](../research/theorem/THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md).


## Theorem I near-tie stability supplement

For the support gap \(\Delta_r(q)=r(B(q)-A(q)-y)\), the reverse triangle inequality gives the global estimate
\[
|\Delta_r(q)-\Delta_r(q')|\le3r\|q-q'\|_2.
\]
A strict margin larger than \(3r\delta\) certifies the same active generating circle for all unit directions within chordal distance \(\delta\). This branch-stability estimate remains valid at zero projected radii, but does not bound active-point coordinates there. The deterministic regression is in the Mathematical-Verification directory.


## Theorem VII — Oloid tie-segment impact and non-increasing kinetic energy

**Statement.** At a tie direction of the declared oloid convex hull, the support face is a non-degenerate segment. For a rigid body with \(M_6=\operatorname{diag}(m\mathrm{Id}_3,I_C)>0\), fixed plane normal \(n\), and centre-relative endpoint vectors \(r_0,r_1\), the endpoint normal rows are
\[
a_i^T=[n^T,(r_i\times n)^T].
\]
Because \(r_1-r_0\perp n\) and \(r_1-r_0\ne0\), these two rows are independent. Normal velocity is affine along the segment, and every nonnegative line-pressure impulse has exactly the same rigid-body generalized impulse as its two endpoint barycentric moments. Under the declared frictionless common-Newton-restitution law \(0\le p\perp AM_6^{-1}A^Tp+(1+e)g^-\ge0\), with both endpoint velocities closing and \(e\in[0,1]\), the effective endpoint impulse vector and rigid-body velocity jump are unique (the distributed pressure measure itself may not be unique), and
\[
\Delta K=\frac{1-e}{2}p^Tg^-\le0.
\]

**Status:** Analytic physical closure proved for the rigid-body frictionless line-contact model. Material compliance, friction, unequal restitution, and repeated impacts remain outside scope. [Manuscript](../manuscripts/Theorem-VII/Manuscript_Theorem_VII.text) · [Finite-contact proof](../research/theorem/THEOREM_VII_MULTI_CONTACT_IMPACT_PROOF_2026-12-09.md) · [Oloid segment-impact closure](../research/theorem/THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md).

## Theorem VIII — Rolling-resistance and thermal entropy theorem

**Statement.** On a regular one-coordinate rolling stratum with effective inertia \(J(\theta)>0\), choose the constitutive rolling-resistance couple \(Q_r=-c_r\dot\theta\), \(c_r>0\). Then the dissipated power is \(D=c_r\dot\theta^2\) and, with conservative potential \(V(\theta)\) bounded below on the rolling domain, the total mechanical energy \(E=K+V\) obeys \(\dot E=\tau\dot\theta-D\). For the lumped thermal model \(C\dot T=D-h(T-T_a)\), with \(C,h,T_a>0\), the body-plus-reservoir entropy production is
\[
\sigma=\frac{D}{T}+\frac{h(T-T_a)^2}{TT_a}\ge0.
\]
Unforced coast-down has finite total dissipated energy and finite total entropy. Indefinitely driven rolling at constant nonzero speed has a positive limiting entropy-production rate and therefore infinite cumulative entropy.

**Status:** Analytic closure proved for the specified measurable rolling-resistance and lumped-thermal model. The coefficients \(c_r,C,h\) require calibration for a real material/substrate pair; spatial thermal fields and nonlinear viscoelasticity are not claimed. [Manuscript](../manuscripts/Theorem-VIII/Manuscript_Theorem_VIII.text) · [Original criterion](../research/theorem/THEOREM_VIII_LONG_TIME_ENTROPY_CRITERION_2026-12-09.md) · [Physical thermal closure](../research/theorem/THEOREM_VIII_ROLLING_RESISTANCE_THERMAL_CLOSURE_2026-12-09.md).

## Theorem IX — Density-dependent inertia and intermediate-axis stability

**Statement.** For a fixed body region and density mode \(\rho_\epsilon=\rho_0+\epsilon\eta\), the central inertia tensor has the exact expansion
\[
I_C(\epsilon)=I_0+\epsilon\Delta I-\frac{\epsilon^2}{M_\epsilon}
\bigl(|m_\eta|^2\mathrm{Id}_3-m_\eta m_\eta^T\bigr).
\]
For a torque-free detached rigid body with distinct ordered principal moments \(0<I_1<I_2<I_3\), spin about the intermediate axis has linear growth exponent
\[
\lambda=|\Omega|\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}.
\]
The density mode changes each simple principal moment at first order by \(e_i^T\Delta I e_i\), changes fixed-angular-momentum spin by \(\delta\omega_i/\omega_i=-\delta I_i/I_i\), gives an explicit logarithmic sensitivity of the intermediate-axis growth exponent, and (for symmetric zero-first-moment modes diagonal in the principal frame) gives exact adjacent-gap crossing values. It preserves the principal-axis ordering whenever
\[
2\left(|\epsilon|\|\Delta I\|_2+
\frac{\epsilon^2|m_\eta|^2}{M_{\min}}\right)
<\min(I_2-I_1,I_3-I_2).
\]

**Status:** Analytic density-to-inertia and torque-free flight stability theorem proved. This is not a continuous-contact rolling-stability theorem; mass-flux dynamics and support-reaction torques require separate equations. [Manuscript](../manuscripts/Theorem-IX/Manuscript_Theorem_IX.text) · [Original first-variation proof](../research/theorem/THEOREM_IX_DENSITY_INERTIA_LYAPUNOV_MARGIN_2026-12-09.md) · [Physical rotational-stability closure](../research/theorem/THEOREM_IX_DENSITY_INERTIA_INTERMEDIATE_AXIS_CLOSURE_2026-12-09.md).

## Theorem X — Scale and frame covariance of the hybrid path-space classification

**Statement.** For every radius r>0, dilation D_r(R,p)=(R,rp) induces a homeomorphism between the corresponding radius-one and radius-r contact-pose spaces and finite-schedule globally C1 hybrid path spaces, with corresponding complete endpoints. The proof verifies support scaling, contact height, point no-slip, segment no-slip, mode schedules, regularity and the uniform C0 topology. A rigid world-frame change transforms the support plane together with the pose.

**Status:** INTERNALLY PROVED. The dilation and rigid-frame equivariance proof is in the Theorem X manuscript and its supporting proof audit. This is a model-specific covariance result, not a novelty claim for general scaling principles.
