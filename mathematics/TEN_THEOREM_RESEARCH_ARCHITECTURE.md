# Ten-Theorem Research Architecture

**Author:** Md Safarujjaman  
**Canonical repository:** AssayFlux/Hypothesis  
**Canonical branch:** Alpha  
**Research status:** architecture and scope-control document; not a substitute for individual theorem proofs  
**Rights:** AssayFlux Licencing Terms — All Rights Reserved

## 1. Central research question

For the specified convex support body and its prescribed hybrid point/segment no-slip law, determine the topology of the space of all admissible pose paths joining two arbitrary complete contact poses, including paths that meet the support-tie stratum and paths with positive-duration segment-contact intervals.

Let
\[
\mathcal P(g_0,g_1)=\mathcal P_{\mathrm{hyb}}^{\mathrm{fin},C^1}(g_0,g_1)
\]
denote the finite-schedule, globally \(C^1\) admissible path space with exact complete \(SE(3)\) endpoints and the uniform \(C^0\) topology. Let
\[
\mathcal Q(R_0,R_1)=\{R\in C([0,1],SO(3)):R(0)=R_0,\ R(1)=R_1\}.
\]

The principal mathematical target is the orientation projection
\[
\rho:\mathcal P(g_0,g_1)\longrightarrow\mathcal Q(R_0,R_1),
\qquad (R,p)\longmapsto R.
\]

## 2. Central theorem

**Theorem V — weak homotopy type of the hybrid support-contact path space.**

For the exact path class above, the internal proof dossier establishes that \(\rho\) is a weak homotopy equivalence for every pair of complete contact poses, including tie endpoints. Consequently,
\[
\mathcal P(g_0,g_1)\simeq_w\Omega SO(3),
\]
and
\[
\pi_0(\mathcal P)\cong\mathbb Z_2,\qquad
\pi_1(\mathcal P^{(c)})=0,\qquad
\pi_2(\mathcal P^{(c)})\cong\mathbb Z.
\]

**Status discipline:** this is an internally completed V0–V6 proof dossier. Independent specialist verification, exhaustive novelty/priority review, and final publication review remain open. The result is not a claim about infinite/Zeno schedules, merely-\(W^{1,p}\) enlargements, mode-labelled hybrid J1, force-driven dynamics, impact dynamics, or no-slip-and-no-spin rolling.

Theorem V is the central theorem. Theorem IV is its component-level companion, Theorem III is an explicit constructive example, and Theorems I–II provide geometric and segment-stratum foundations. These are logically related results, not ten independent discoveries.

## 3. Exact base model

The theorem series must retain one unambiguous model:
- Body: convex hull of two equal-radius circles in perpendicular planes, with radius \(r>0\).
- Pose: \((R,p)\in SE(3)\), body-to-world orientation.
- Support direction: \(q=R^Tn\), for fixed world support normal \(n\).
- Strict support regions: one active support point; point-mode no-slip only. Spin about the support normal is allowed.
- Tie stratum: exposed support face is the segment joining the two active minimizers; no-slip at both endpoints forces angular velocity parallel to that segment.
- Admissible path regularity: globally \(C^1\), finite mode schedule, with the exact instantaneous tie-compatibility rule.
- Endpoints: complete poses in \(SE(3)\), not orientation-only endpoints.
- Topology: uniform \(C^0\) topology on pose paths.
- Controls: prescribed kinematic controls; no force or friction-selection law is implied.

Any change to one of these choices defines a different path space and requires a separately stated theorem.

## 4. Ten-theorem architecture

| No. | Result | Role in the programme | Current status |
|---|---|---|---|
| I | Point/segment support-face classification | Defines the geometric strata and active support faces | Internally proved; prior-art boundary explicit |
| II | Segment-stratum flow and one-cycle holonomy | Derives the tie-orbit, first integral, period and pose holonomy | Independently derived; novelty/priority unresolved |
| III | Restricted endpoint-preserving hybrid homotopy | Explicit winding-1/winding-3 construction | Proved for the specified pair only |
| IV | Full fixed-endpoint path-component classification | Establishes exactly two components, distinguished by relative orientation parity | Internally proved at the declared scope |
| V | Weak homotopy type of the hybrid path space | Central theorem: weak equivalence with the ordinary orientation path space | Internal V0–V6 proof dossier complete; specialist review open |
| VI | Mode-itinerary rigidity in synchronized hybrid J1 | Studies the stronger topology that retains discrete mode labels | Internal proof complete for finite-switch model; not a complete component classification |
| VII | Simultaneous multi-contact impact and energy inequality | Extends the kinematic model by a finite-contact complementarity reset | Conditional theorem proved for the declared Newton law; physical segment-impact validation open |
| VIII | Bounded-temperature long-time entropy criterion | Couples specified dissipated power to a defined thermal system | Conditional integral theorem proved; physical dissipation law and temperature bounds open |
| IX | Density variation, inertia response and Lyapunov stability margin | Couples density perturbations and inertia to a specified linearized dynamics | Conditional first-variation and stability-persistence theorems proved; oloid dynamics/sensitivity open |
| X | Scale and frame covariance of the hybrid path-space classification | Proves the radius and rigid-frame invariance of the central classification | Internally proved; external review remains open |

## 5. Dependency map

\[
\text{support geometry (I)}
\longrightarrow
\text{segment flow/holonomy (II)}
\longrightarrow
\text{explicit homotopy (III)}
\longrightarrow
\pi_0\text{ classification (IV)}
\longrightarrow
\text{weak homotopy type (V)}.
\]

Theorem VI is a topology extension of the same finite-mode model. Theorems VII–IX are conditional physical-model extensions. Their analytic claims are now proved under explicit hypotheses; the physical contact, dissipation, density-transport and coupled-dynamics models remain separate validation gates. Theorem X supplies a normalization/covariance result for the base kinematic model.

Theorem II is not silently assumed as a logical dependency of Theorems III–V. Theorem III is a constructive special case and is not the proof of Theorem IV. Theorem V strengthens the component-level conclusion of IV.

## 6. Theorem VII — oloid tie-segment impact closure

Theorem VII's actual segment-contact rank gate is closed for the frictionless rigid-body line-contact model. The tie segment has two independent endpoint normal rows because their difference is the nonzero rotational row \((d_w\times n)^T\). Normal velocity is affine along the line, and a nonnegative distributed normal impulse reduces exactly to two endpoint barycentric impulse moments. The common-Newton-restitution complementarity system therefore has a unique rigid-body impulse and non-increasing kinetic energy. Material compliance, friction, unequal local restitution, and repeated impacts remain outside scope. See [physical closure dossier](../research/theorem/THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md).

## 7. Theorem VIII — rolling-resistance and thermal closure

A named one-coordinate rolling-resistance law \(Q_r=-c_r\dot\theta\) gives \(D=c_r\dot\theta^2\) and the mechanical power balance. A lumped body/reservoir model \(C\dot T=D-h(T-T_a)\) gives a nonnegative total entropy-production rate. The proved coast-down case has finite total entropy; maintained nonzero rolling speed has a positive asymptotic entropy rate and divergent cumulative entropy. The constitutive and thermal coefficients require material calibration; spatial temperature fields and nonlinear viscoelastic contact remain open. See [physical closure dossier](../research/theorem/THEOREM_VIII_ROLLING_RESISTANCE_THERMAL_CLOSURE_2026-12-09.md).

## 8. Theorem IX — density/inertia and torque-free rotational stability

For a frozen density perturbation on a fixed body region, the exact central-inertia expansion is derived, and its perturbation norm gives a quantitative principal-moment gap-preservation bound. In a torque-free detached interval, the intermediate principal-axis spin has the classical exponential growth rate stated in the manuscript; the density-dependent inertia gives its speed and growth-rate sensitivity. This closes a physically specified flight-phase model, not continuous-contact rolling stability. Time-dependent mass transport, angular-momentum flux, and support-reaction torques remain separate open models. See [physical closure dossier](../research/theorem/THEOREM_IX_DENSITY_INERTIA_INTERMEDIATE_AXIS_CLOSURE_2026-12-09.md).

## 9. Theorem X — scale and frame covariance

For radius \(r>0\), let \(B_r=rB_1\). The support function and every active support point/segment scale by \(r\). The candidate dilation is
\[
D_r: (R,p)\longmapsto(R,rp).
\]
The theorem states that \(D_r\) induces a homeomorphism between the radius-one and radius-\(r\) contact-pose spaces and between their corresponding finite-schedule globally \(C^1\) hybrid path spaces, preserving mode schedules, complete endpoint correspondence and the uniform path-space topology. The proof must check point no-slip, segment no-slip, contact height and inverse scaling explicitly. A rigid world-frame change, with the support plane transformed at the same time, also induces a homeomorphism of the corresponding path spaces. The full proof is recorded in the Theorem X manuscript.

This is a model-covariance theorem, not a claim of a new general principle. It makes the radius normalization used elsewhere mathematically transparent.

## 10. Scope separation and publication policy

- Theorems I–VI form the established core and topology programme.
- Theorems VII–IX now have explicit, proved model-specific physical closures: frictionless rigid-body line impact; one-coordinate rolling resistance with lumped thermal dynamics; and density-dependent torque-free flight stability. Material calibration, friction/compliance, and continuous-contact variable-mass dynamics remain outside their declared scopes.
- Theorem X is a scale/frame covariance result for the core model.
- Quantum-rotor, cosmological and strong-gravity estimates are exploratory future-model questions, not a theorem in the current ten-result chain. They must not be presented as consequences of the classical contact-path theorem.
- Numerical scripts are falsification/regression aids. A passing test does not prove a theorem.
- No theorem may be called novel or first without claim-specific primary-literature comparison.
- No DOI, release, external submission or author-facing deposit is authorized by this architecture document.

## 11. Immediate proof gates

1. Freeze the exact path-space definitions and common notation across I–VI.
2. Conduct fresh end-to-end adversarial proof audits of III, IV and V; independently review the V3–V6 steering/fibration chain.
3. Complete claim-by-claim primary-source verification and citation reconciliation.
4. Upgrade theorem-specific verification scripts so each tests the actual equations and hypotheses rather than tautological identities or preselected conclusions.
5. Obtain material data and independent validation for the already specified VII–IX physical models; develop frictional/compliant impact, spatial viscoelastic heat transfer, and continuous-contact mass-flux dynamics only as separate extensions.
6. Obtain independent review of the completed Theorem X dilation/frame equivariance proof.
7. Maintain the assembled all-ten-theorem master as an integration and review artifact, not as evidence that every result is independently verified or publication-ready. The master source and PDF are now present; completion still requires theorem-specific proof review, primary-source citation reconciliation, novelty assessment, and physical validation where applicable.
