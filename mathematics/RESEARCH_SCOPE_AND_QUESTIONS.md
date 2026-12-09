# SABNAM — research scope, proved classification, and open questions

**Research version:** `v0.1.0`  
**Canonical title:** SABNAM: A Mathematical Framework for Hybrid Rolling Geometry, Geometric Phase, and Constrained Path-Space Topology  
**Programme expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana  
**Canonical repository/branch:** `AssayFlux/Hypothesis` / `Alpha`

## 1. Current mathematical disposition

Theorem IV is **PROVED** for the declared finite-schedule, globally \(C^1\), prescribed-control oloid hybrid path space, with exact complete endpoints and uniform \(C^0\) topology. Theorem V now strengthens this result: the orientation projection is a weak homotopy equivalence for every complete endpoint pair, including tie endpoints. Consequently every endpoint fibre is nonempty, has exactly two path components, and each component is simply connected with \(\pi_2\cong\mathbb Z\).

**Model boundary:** Theorem V is the hybrid support-contact model of the oloid convex hull (one active support point off the tie surface, segment support face on the tie surface), not the classical simultaneous two-contact one-degree-of-freedom rolling model of Kuleshov et al. (2011). See the [prior-art audit](../research/THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md).

Theorem V's proof uses V1–V6: continuous polynomial tie-stopping, strict-chart rectangle displacement, uniform small-translation steering, tie-inclusive local endpoint steering, an endpoint Serre fibration, and the natural long-exact-sequence comparison. The source draft's stronger Hurewicz-fibration assertion is not claimed. Controlling records:
- [Theorem series](THEOREM_SERIES.md)
- [Theorem IV path-space specification](../research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md)
- [Theorem IV final classification proof](../research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md)
- [Theorem V V1 tie-stopping proof](../research/theorem/THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md)
- [Theorem V V3 steering proof](../research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md)
- [Theorem V V4 local steering proof](../research/theorem/THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md)
- [Theorem V V5 Serre-fibration proof](../research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md)
- [Theorem V V6 weak-equivalence proof](../research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md)

Theorem V does **not** classify arbitrary infinite-switch/Zeno paths, mode-labelled hybrid \(J_1\) topology, merely-\(W^{1,p}\) enlarged path spaces, other convex rolling bodies, force-driven dynamics, or no-slip-and-no-spin models. Independent specialist review, exhaustive novelty/priority assessment and publication preparation remain outstanding.

## 2. Geometric model

For unit radius, define
[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\qquad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
]
and (B=\operatorname{conv}(C_1\cup C_2)\subset\mathbb R^3). For radius (r>0), (B_r=rB).

Fix a unit world support-plane normal (n\in S^2). A pose is (g=(R,p)\in SE(3)), with body-to-world rotation (R\in SO(3)), and support direction (q=R^Tn=(x,y,z)\in S^2). Put
[
A=\sqrt{x^2+y^2},\qquad B_*=\sqrt{y^2+z^2},
]
[
m_1=-\frac y2-A,\qquad m_2=\frac y2-B_*,qquad
\Delta=m_1-m_2=B_*-A-y.
]
Strict signs select one of the two generating-circle support points; on the tie set (Sigma=\{q:\Delta(q)=0\}), the exposed face is the segment joining the active minimizers, including the separately audited degeneracy cases. The unrestricted contact-pose set is not the constrained no-slip trajectory space.

Use the spatial convention
[
\dot R=\widehat{\omega_s}R.
]
At strict point contact (b_i(q)), impose
[
\dot p=-\omega_s\times Rb_i(q).
]
At segment contact with (d=b_2-b_1), impose
[
\omega_s\times R(rd)=0,qquad
\dot p=-\omega_s\times R(rb_1).
]
The scalar segment control is prescribed kinematics, not a force/friction law.

## 3. Theorem series — current status

| Result | Status | Exact boundary |
|---|---|---|
| Theorem I — support-face classification | **PROVED** | Declared equal-radius perpendicular-circle convex-hull model; known oloid properties are not claimed as novel |
| Theorem II — segment-stratum flow, period and holonomy | **DERIVED / MODEL-SPECIFIC** | Exact derivations under declared conventions; priority and novelty unresolved |
| Theorem III — winding-1/winding-3 hybrid homotopy | **PROVED FOR ONE SPECIFIED PAIR** | Point-mode no-slip model; normal spin allowed; not a classification |
| Theorem IV — full fixed-endpoint hybrid path classification | **PROVED AT DECLARED SCOPE** | Finite schedule, globally (C^1) pose paths, point/segment prescribed no-slip, instantaneous tie compatibility, fixed complete (SE(3)) endpoints, uniform (C^0) topology; nonemptiness for every pair follows from Theorem V |
| Theorem V — weak homotopy type of the no-slip oloid path space | **PROVED AT DECLARED SCOPE** | Same finite-schedule globally (C^1) hybrid path class and uniform (C^0) topology; orientation projection is a weak homotopy equivalence for every complete endpoint pair, including tie endpoints |

Theorem IV's proof dependencies are:
- Gate 0: freeze the exact path space and topology.
- Gate 1: prove relative orientation parity invariant.
- Gate 2: remove positive-duration segment intervals with fixed-complete-endpoint collars.
- Gate 3a: translation-lift continuity for jointly continuous tie-compatible velocity families (conditional statement).
- Gate 3b: pointwise exact translation correction, with parameterized use relative to the connector-retrace collar.
- Gate 4: represent both parities whenever the path space is nonempty.
- Gates 5.1–5.6: boundary tie stopping, relative orientation homotopy, relative tie genericity, parameterized tie stopping, joint velocity/translation lift, and exact endpoint/boundary gluing.

Theorem IV's conclusion is not a claim about force-driven rolling, friction-selected motion, no-slip-and-no-spin, or cryptographic security.

## 4. Gate 6 — topology and regularity extensions

| Sub-gate | Current status |
|---|---|
| 6.1 — induced (C^1) topology on the same finite-schedule globally (C^1) set | **PROVED** |
| 6.2 — induced (W^{1,p}), (1\le p\le\infty), on that same underlying set | **PROVED**; not a merely-(W^{1,p}) enlargement |
| 6.3a — pose-only Skorohod (J_1) | **PROVED** equivalent to uniform topology on continuous pose paths |
| 6.3b — mode-labelled hybrid (J_1) | **NOT TRANSFERRED**; fold-created discrete-mode excursions obstruct the proposed continuity |
| 6.4 — finite-corner, finite-schedule piecewise-(C^1) enlargement | **PROVED** with the corrected piecewise-cubic time change fixing every exceptional time |
| 6.5 — infinite switches / Zeno classification | **OPEN**; former distance-to-(K) flattening lemma withdrawn because it did not control the preimage of (K) |
| 6.6 — other convex rolling bodies | Convexity-alone transfer **REFUTED**; a positive transfer theorem for a specified second body **OPEN** |

The correction audit is controlling wherever an older record conflicts with this table. In particular, the earlier product-integral finite-corner proof and distance-to-(K) infinite-switch lemma are withdrawn. The corrected finite-corner proof survives; no infinite-schedule classification is claimed. Strict convexity gives singleton exposed faces, so convexity alone cannot reproduce the oloid point/segment support structure.

## 5. Active research questions

1. **Infinite-switch/Zeno path spaces:** Can a suitable admissible homotopy or a different method classify components without relying on the invalid distance-to-(K) flattening argument? The positive-measure obstruction must be respected.
2. **Per-body generalization:** Which specific non-oloid body has a support stratification, tie geometry, junction law, tie-stopping construction, relative genericity theorem, translation correction and invariant-completeness proof sufficient for an analogous classification?
3. **Mode-labelled hybrid (J_1):** What are the correct component invariants and continuity notions when discrete mode signals are part of the topology?
4. **Enlarged Sobolev classes:** Does a path space containing merely-(W^{1,p}) trajectories admit a meaningful classification distinct from the induced topology on the existing (C^1) set?
5. **Dynamics:** What changes under force-driven, friction-selected, compliant or impact models? These require separate state spaces and equations.
6. **Novelty and priority:** Does a broader, exhaustive prior-art review change the contribution statement? Current priority remains unresolved pending specialist and database-level review.

## 6. Falsification and review rules

Continue to test, rather than assume, the classification. Search for equal-endpoint, equal-parity paths that cannot be joined by an admissible homotopy; verify all endpoint, tie, schedule and translation constraints. A valid counterexample to the declared theorem would require reopening the theorem and all dependent claims.

For every extension, record the exact path space, topology, admissibility law, regularity, exceptional-set assumptions, endpoint conditions, proof, counterexamples, and downstream files. Do not promote a conditional result to an unconditional theorem. Do not call a result novel solely because a limited search did not find it.

**Publication boundary:** internal proof records are not peer review. Independent human specialist review, exhaustive novelty/priority assessment, final bibliography and venue-policy checks, and page-by-page inspection of the final typeset PDF remain outstanding.



## 7. Theorems VII–IX — conditional results and physical research boundary

Theorem VII proves uniqueness and non-increase of kinetic energy for a finite-contact simultaneous Newton complementarity law under positive-definite mass matrix, independent normal contact rows, closing active contacts and common restitution. Its actual applicability to the oloid segment face is not yet established.

Theorem VIII proves the bounded-temperature criterion (S_{gen}(\infty)<\infty\iff\int_0^\infty D(t)dt<\infty). It does not derive (D(t)) from rolling geometry or prove a temperature bound.

Theorem IX proves density first variations and a Lyapunov sufficient condition for stability persistence under a bounded linearization perturbation. It does not yet derive the physical oloid state matrix, density flux, or a necessary destabilization threshold.

The three analytic proof dossiers are:
- [VII — multi-contact impact](../research/theorem/THEOREM_VII_MULTI_CONTACT_IMPACT_PROOF_2026-12-09.md)
- [VIII — long-time entropy](../research/theorem/THEOREM_VIII_LONG_TIME_ENTROPY_CRITERION_2026-12-09.md)
- [IX — density/inertia/stability](../research/theorem/THEOREM_IX_DENSITY_INERTIA_LYAPUNOV_MARGIN_2026-12-09.md)

Theorem-specific physical gates remain open. A successful regression suite verifies implementation of selected identities; it does not prove the constitutive assumptions or physical relevance.



## 8. Theorem VII–IX physical closures — 9 December 2026

The three extensions now have explicit physical models and separate proofs.

- **VII — oloid line-contact impact:** the two tie-segment endpoint normal rows are proved independent; affine normal velocity and nonnegative line-pressure measure reduce exactly to endpoint barycentric impulses; the frictionless common-restitution rigid-body impact has a unique impulse and non-increasing kinetic energy. Material compliance, friction and repeated impacts remain open.
- **VIII — rolling resistance and thermodynamics:** (Q_r=-c_rdot	heta), (D=c_rdot	heta^2), and (Cdot T=D-h(T-T_a)) define a measurable mechanical/thermal model. Coast-down has finite total entropy; maintained nonzero rolling speed has divergent cumulative entropy. Coefficients require calibration.
- **IX — density and rotational stability:** the exact central-inertia expansion gives a density-mode perturbation of the principal moments. The intermediate-axis growth rate and a rigorous principal-gap no-crossing margin are proved for torque-free detached flight. This is not continuous-contact rolling stability.

Controlling proofs:
- [VII physical segment-impact closure](../research/theorem/THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md)
- [VIII rolling-resistance/thermal closure](../research/theorem/THEOREM_VIII_ROLLING_RESISTANCE_THERMAL_CLOSURE_2026-12-09.md)
- [IX density/inertia/flight-stability closure](../research/theorem/THEOREM_IX_DENSITY_INERTIA_INTERMEDIATE_AXIS_CLOSURE_2026-12-09.md)

The new physical models are analytically established at these boundaries. Experimental coefficient identification, material validation, friction/compliance, spatial thermal gradients, time-dependent mass flux and support-constrained rolling stability remain separate gates.
