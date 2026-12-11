# Proven-results catalogue and mathematical boundaries

**Research version:** `v0.1.0`

This catalogue records results already present in the repository and the exact limits of their claims. "Proved" here means an internal derivation/audit exists in the repository; it does not mean an independent specialist has certified the manuscript.

## A. Support geometry

### A1. Support minima

For \(q=(x,y,z)\in S^2\), define \(A=\sqrt{x^2+y^2}\) and \(B_*=\sqrt{y^2+z^2}\). The minima over the generating circles are
\[
m_1(q)=-\frac y2-A,\qquad m_2(q)=\frac y2-B_*.
\]
Because a linear functional on the convex hull has minimum equal to the minimum over its generating set,
\[
h^-_B(q)=\min\{m_1(q),m_2(q)\}.
\]
The support discriminator is \(\Delta=B_*-A-y\). Strict signs select a point on one generating circle; equality gives the convex hull of the two active minimizers, a segment, with zero-projection edge cases handled separately.

**Status:** internally derived for the stated equal-radius perpendicular-circle model. Not a new general theorem of convex analysis.

### A2. Tie geometry and segment direction

On \(\Sigma=\{\Delta=0\}\),
\[
A+B_*=\sqrt{2+y^2},\qquad AB_*=\frac12,
\]
and \(-1/2\le y\le1/2\). The four sign arcs in the \(x,z\) coordinates join to form a simple closed tie curve.

For \(d=b_2-b_1\) at unit radius, the audited identities are
\[
d\cdot q=0,\qquad \|d\|=\sqrt3.
\]
These are model-specific identities; the constant segment length is also part of the established oloid geometry literature.

### A3. Segment-mode vector field and first integral

With spatial angular velocity \(\omega_s=\kappa R(rd)\),
\[
\dot q=-\kappa r(d\times q).
\]
For normalized time \(\tau=r\int\kappa(t)\,dt\),
\[
\frac{dq}{d\tau}=-d(q)\times q.
\]
The scalar coordinate satisfies
\[
\left(\frac{dy}{d\tau}\right)^2
=(1-4y^2)(2+y^2).
\]
The normalized orbit period is
\[
P=2\sqrt2\,K(-1/8),
\]
where \(K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}\,d\theta\) uses the parameter convention \(m\).

### A4. Segment-cycle holonomy

Under the exact spatial-twist and phase conventions recorded in FOUNDATIONS_AND_CONVENTIONS.md, one complete segment-stratum orbit returns the orientation to the identity in \(SO(3)\), while the continuous \(SU(2)\) lift ends at \(-I\). The translation displacement is
\[
\Delta p_\parallel=
\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right)
\]
for unit radius and the chosen initial phase/frame. The displacement scales linearly with radius.

This is a model-specific holonomy calculation. It is not a general result about every rolling body, nor a force-driven dynamics law.

## B. Instantaneous kinematic propositions

### B1. Segment no-slip compatibility

For a straight contact segment \(x(s)=x_0+sd\), simultaneous no-slip at its two endpoints requires
\[
\omega_s\times d=0.
\]
Conversely, if \(\omega_s\) is parallel to \(d\) and \(v_s=-\omega_s\times x_0\), then the no-slip residual vanishes at every point of the segment. This is a necessary-and-sufficient instantaneous twist condition for a nondegenerate straight segment. It does not determine the time evolution of \(\omega_s\).

### B2. Contact preservation on point modes

On a strict point mode, the contact translation lift
\[
\dot p=-\omega_s\times Rb_i(q)
\]
preserves the support-gap equation under the stated spatial convention and differentiability of the active support point. At ties, the proof must separately justify continuity and the chosen segment/junction rule.

## C. Endpoint-preserving homotopy result already in the branch

### C1. Winding-1/winding-3 pairwise theorem

For the specifically constructed based loops in the strict \(C_1\) point mode, with the fixed initial pose and support normal specified in BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md, the loops of fibre winding 1 and 3:
- have identical complete \(SE(3)\) endpoints;
- have the same continuous \(SU(2)\) terminal lift \(-I\);
- are homotopic through the stated prescribed-control hybrid no-slip contact paths;
- preserve the complete endpoints throughout the homotopy.

The construction uses a based orientation homotopy, relative transversality and Morse projection to obtain simple/fold isolated tie zeros, the corrected inverse-singular-density reparameterization that makes the twist zero at the actual tie preimages, continuous point-mode translation integration, and exact point-mode rectangle holonomies with endpoint-flat edge/concatenation reparameterizations to cancel the endpoint displacement.

**Consequence:** the integer fibre winding is not invariant under this particular hybrid equivalence.

**Limit:** this is one pairwise result. It is not a classification of all admissible paths, not a proof that every same-parity pair is homotopic, and not a global \(\mathbb Z_2\) theorem.

## D. Standard facts used but not claimed as new

1. \(\pi_1(SO(3))\cong\mathbb Z_2\).
2. \(SU(2)\to SO(3)\) is the standard two-sheeted covering and continuous paths have unique lifts after fixing an initial lift.
3. The unrestricted fixed-plane contact-pose manifold is homeomorphic/diffeomorphic to \(SO(3)\times\mathbb R^2\), hence has fundamental group \(\mathbb Z_2\).
4. Relative transversality and generic Morse projection are standard tools, subject to their hypotheses.
5. The segment lift's spherical holonomy follows from standard parallel-transport/solid-angle theory under the stated geometric identification.

These facts do not by themselves classify the constrained hybrid no-slip path space.

## E. Results and extensions not established

The following are **not** established by the current theorem series:

- A classification for arbitrary infinite-switch or Zeno schedules.
- A classification in mode-labelled hybrid Skorohod \(J_1\) topology.
- A theorem for a merely-\(W^{1,p}\) enlarged trajectory class; the Gate 6 \(W^{1,p}\) result concerns the same underlying finite-schedule globally \(C^1\) set only.
- A positive classification theorem for a specified second convex rolling body. Convexity alone is insufficient; the universal structural transfer claim is refuted by strict convexity.
- Force-driven reachability, friction-selected dynamics, impact laws or compliant-contact dynamics.
- A new \(SU(2)\) connection uniquely selected by the oloid contact geometry.
- Any cryptographic hardness or security result.

The finite-schedule globally \(C^1\) Theorem IV classification and the finite-corner extension are **not** open; see §F.

## F. Current Theorem IV and Gate 6 disposition

### F1. Theorem IV — proved at declared scope

For the finite-schedule, globally \(C^1\) pose paths obeying the declared point/segment prescribed no-slip laws and instantaneous tie compatibility, with exact complete \(SE(3)\) endpoints fixed and uniform \(C^0\) topology. The nonempty-fibre hypothesis is now proved for every endpoint pair by Theorem V Gate V5.
\[
\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right)\cong\mathbb Z_2.
\]
Relative orientation parity is the complete component invariant. The proof is in [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](../research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).

### F2. Gate 6 extensions

- Same-set induced \(C^1\) topology: proved.
- Same-set induced \(W^{1,p}\), \(1\le p\le\infty\): proved; not a merely-\(W^{1,p}\) enlargement.
- Pose-only \(J_1\): proved equivalent to uniform topology on continuous pose paths.
- Mode-labelled hybrid \(J_1\): not transferred.
- Finite-corner finite-schedule piecewise-\(C^1\) enlargement: proved by the corrected piecewise-cubic time change.
- Infinite-switch/Zeno classification: open; the former distance-to-\(K\) regularization lemma is withdrawn.
- Other convex bodies: convexity-alone transfer refuted; a positive per-body theorem remains open.

The controlling correction is [THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md](../research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).

## Equation-level proof ledger

The full source-by-source derivation index is in [EQUATION_BY_EQUATION_PROOF_LEDGER.md](EQUATION_BY_EQUATION_PROOF_LEDGER.md). It separates standard results, model-specific derivations, restricted theorems and open questions. The ledger is controlling for formula status; this catalogue remains a short summary.


## G. Theorem V — proved at the declared scope

For the canonical finite-schedule, globally \(C^1\), point/segment no-slip path space with instantaneous tie compatibility, exact complete \(SE(3)\) endpoints and uniform \(C^0\) topology, the orientation projection to the ordinary fixed-endpoint orientation path space is a weak homotopy equivalence for every pair of contact poses, including tie endpoints:
\[
\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\simeq_w\mathcal Q(R_0,R_1)\simeq\Omega SO(3).
\]
Every endpoint fibre is nonempty; there are exactly two path components; each component has \(\pi_1=0\) and \(\pi_2\cong\mathbb Z\).

**Model boundary:** this is the hybrid support-contact model of the oloid convex hull, with one active support point off the tie surface and a segment support face on the tie surface. It is not the classical simultaneous two-contact one-degree-of-freedom rolling model.

The proof dependencies are V1 continuous polynomial tie-stopping, V2 strict-chart rectangle displacement, V3 uniform small-translation steering, V4 tie-inclusive local endpoint steering, V5 endpoint Serre fibration, and V6 naturality of the long exact homotopy sequences. The V5 result is a Serre fibration; no Hurewicz upgrade is claimed.

Controlling proof records:
- [V1 tie-stopping](../research/theorem/THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md).
- [V3 uniform steering and V2 rectangle identity](../research/theorem/THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md).
- [V4 local endpoint steering](../research/theorem/THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md).
- [V5 Serre fibration](../research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md).
- [V6 weak-equivalence proof](../research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md).

This is an internal proof disposition, not peer review, exhaustive novelty confirmation, or publication acceptance. Independent specialist verification and priority assessment remain outstanding.

## Whole-series audit and manuscript control

This catalogue is subordinate to the [whole-series audit](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md). It records model-specific results, standard dependencies and exact non-claims; it is not a claim of external peer review. The active manuscript must include Theorems I–VI under the [all-theorems plan](../paper/SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md).


## H. Theorem VI — synchronized hybrid J1

For finite-switch hybrid paths with continuous pose and finite discrete right-continuous mode signal, the synchronized J1 metric forces exact mode matching after a small common time change. The reduced ordered mode itinerary is therefore locally constant and invariant under continuous homotopy. A positive dwell-time lower bound, a uniform switch-count bound, and relative compactness of the pose family imply relative compactness in the ambient hybrid J1 path space.

**Boundary:** the result does not classify components within a fixed parity–itinerary, does not imply that Theorem IV's equal-parity classification transfers to hybrid J1, and does not settle Zeno schedules. The compactness result for an admissible subset requires that subset to be closed in the ambient hybrid J1 space. See the [Theorem VI proof dossier](../research/theorem/THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md).


**Fixed-endpoint refinement:** Theorem IV's parity invariant remains invariant under hybrid-J1 homotopy because the pose projection is continuous to uniform topology on continuous pose paths. Together with the mode itinerary, it defines a necessary map from hybrid-J1 path components to the product of relative parity and finite mode words. No completeness or injectivity is claimed.


### A.3 Quantitative near-tie support margin (Theorem I)

The support-minimum gap is \(3r\)-Lipschitz in the support direction:
\[
|\Delta_r(q)-\Delta_r(q')|\le3r\|q-q'\|_2.
\]
Hence a margin \(|\Delta_r(q)|>3r\delta\) certifies the same strict active circle for every unit direction within distance \(\delta\). This is valid even when a projected radius vanishes; it does not control the active point coordinates there.


### A.4 Theorem I near-tie stability and Theorem II quaternion-lift regression

Theorem I now has a proved \(3r\)-Lipschitz support-gap bound, with a deterministic perturbation regression. Theorem II has a standalone 4,096-step RK4 reference integration checking the body-angular-velocity convention and the negative SU(2) endpoint lift. These numerical tests are supplementary and do not replace the analytic arguments or priority review.


## I. Theorem VII — oloid tie-segment rigid-body impact

Theorem I's tie-face is a non-degenerate line segment of length \(\sqrt3r\). Its two endpoint normal contact rows are independent because their difference has nonzero rotational block \(d_w\times n\). Normal velocity is affine along the line, and every nonnegative distributed line-normal impulse has the same rigid-body generalized impulse as its two endpoint barycentric moments. Under the declared frictionless common-Newton-restitution law, the endpoint moments and post-impact rigid-body velocity are unique and the kinetic-energy jump is
\[
\Delta K=\frac{1-e}{2}p^Tg^-\le0.
\]
The distributed pressure measure may be nonunique. Material compliance, tangential friction, unequal local restitution and repeated impacts are outside scope. See the [Theorem VII manuscript](../manuscripts/Theorem-VII/Manuscript_Theorem_VII.text) and [physical proof dossier](../research/theorem/THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md).

## J. Theorem VIII — rolling-resistance and thermal entropy

On a regular one-coordinate rolling stratum, the declared phenomenological law \(Q_r=-c_r\dot\theta\) gives \(D=c_r\dot\theta^2\) and the full mechanical-energy balance \(\dot E=\tau\dot\theta-D\), including a conservative potential bounded below. With \(C\dot T=D-h(T-T_a)\), the body-plus-reservoir entropy-production rate is
\[
\sigma=\frac{D}{T}+\frac{h(T-T_a)^2}{TT_a}\ge0.
\]
Unforced coast-down has finite total entropy; indefinitely driven nonzero speed has a positive asymptotic entropy-production rate and divergent cumulative entropy. Coefficients \(c_r,C,h\) require material calibration. This is a specified reduced-order model, not a claim that ideal no-slip rolling dissipates. See the [Theorem VIII manuscript](../manuscripts/Theorem-VIII/Manuscript_Theorem_VIII.text) and [physical proof dossier](../research/theorem/THEOREM_VIII_ROLLING_RESISTANCE_THERMAL_CLOSURE_2026-12-09.md).

## K. Theorem IX — density-dependent inertia and torque-free flight stability

For a frozen density mode on the fixed oloid body region \(B_r\), the exact central-inertia expansion is
\[
I_C(\epsilon)=I_0+\epsilon\Delta I
-\frac{\epsilon^2}{M_\epsilon}
\left(|m_\eta|^2\mathrm{Id}_3-m_\eta m_\eta^T\right).
\]
For \(0<I_1<I_2<I_3\), torque-free spin about the intermediate principal axis has growth exponent
\[
\lambda=|\Omega|\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}.
\]
The density mode gives the fixed-angular-momentum spin and growth-rate sensitivities, a rigorous principal-gap preservation bound, and exact adjacent-gap crossing values for symmetric zero-first-moment modes diagonal in the principal frame. This is a frozen-profile detached-flight result, not a time-dependent mass-flux or continuous-contact rolling theorem. See the [Theorem IX manuscript](../manuscripts/Theorem-IX/Manuscript_Theorem_IX.text) and [physical proof dossier](../research/theorem/THEOREM_IX_DENSITY_INERTIA_INTERMEDIATE_AXIS_CLOSURE_2026-12-09.md).

## Whole-series audit and manuscript control

The canonical programme contains Theorems I–X. I–VI are the geometric/topological core, VII–IX are separate model-specific physical extensions, and X is the scale/frame covariance theorem. The current integrated master contains all ten theorem texts (I–X). This editorial integration does not merge their distinct mathematical models: I–VI are the geometric/topological programme, VII–IX are conditional physical-model extensions, and X is the scale/frame covariance result. Independent specialist review and claim-specific novelty/priority assessment remain open.


## L. Theorem X — scale and frame covariance

For \(B_r=rB_1\), the support function and exposed support face scale by \(r\). The pose dilation \(D_r(R,p)=(R,rp)\) preserves contact height, point no-slip, segment compatibility, support-mode schedules, tie times, global \(C^1\) regularity, complete endpoint correspondence and the uniform \(C^0\) topology. Its inverse is \(D_{1/r}\), so the corresponding fixed-endpoint hybrid path spaces are homeomorphic. Proper rigid world-frame changes, with the support plane transformed consistently, act equivariantly. Thus the path-space homotopy invariants are independent of positive radius normalization and world-frame choice. See the [Theorem X manuscript](../manuscripts/Theorem-X/Manuscript_Theorem_X.text) and [proof audit](../manuscripts/Theorem-X/Supporting/Proof_Audit_Summary.md).
