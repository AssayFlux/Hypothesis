# Spinor path lifting and contact-pose topology audit

**Date:** 2026-12-08  
**Research area:** Spinor path lifting and contact-pose topology  
**Review class:** independent covering-space and fundamental-group proof audit  
**Disposition:** LIFT-001 and LIFT-002 verified as standard topology. At this audit's 8 December checkpoint, the constrained hybrid no-slip path-space classification was restricted to the proved pairwise result. Theorem IV was subsequently proved at its exact finite-schedule, globally C1, uniform C0 scope; this spinor audit does not contain that proof.

## 1. LIFT-001 — unique continuous \(SU(2)\) lift of a continuous \(SO(3)\) path

The map
\[
p:SU(2)\longrightarrow SO(3)
\]
is the standard two-sheeted covering map. Given any continuous path
\(R:[0,1]\to SO(3)\) and an initial lift \(U_0\in SU(2)\) satisfying
\(p(U_0)=R(0)\), the path-lifting theorem gives a unique continuous
\(\widetilde R:[0,1]\to SU(2)\) such that
\[
p(\widetilde R(t))=R(t),\qquad \widetilde R(0)=U_0.
\]
If \(R\) is piecewise \(C^1\), its lift is piecewise \(C^1\). At a point/segment switch, if the pose rotation remains continuous, the lift remains continuous and cannot independently jump from \(U\) to \(-U\). The contact-mode label is irrelevant to this covering-space theorem.

This is a standard path-lifting result, not a new SABNAM theorem. It does not supply a numerical path-ordered integrator for a general time-varying angular velocity. The active \`compose_lifts\` helper composes supplied finite SU(2) increments in chronological left-product order; it is not itself a continuous hybrid trajectory integrator.


## 2. LIFT-002 — topology of the unrestricted fixed-plane contact-pose manifold

Fix a unit support-plane normal \(n\) and a rigid body with support function \(h^-_{B_r}\). The set of poses with the body in contact with the plane can be written
\[
\mathcal C_n=
\left\{(R,p)\in SO(3)\times\mathbb R^3:
n\cdot p+h^-_{B_r}(R^Tn)=0\right\}.
\]
For each \(R\), the contact equation fixes the component of \(p\) parallel to \(n\), while the two components \(p_\parallel\in n^\perp\cong\mathbb R^2\) remain free. Thus
\[
\mathcal C_n\cong SO(3)\times\mathbb R^2,
\qquad
\pi_1(\mathcal C_n)\cong\pi_1(SO(3))\cong\mathbb Z_2.
\]
For fixed endpoints in this unrestricted contact-pose manifold, path-homotopy classes form a torsor for \(\mathbb Z_2\): there are exactly two ordinary continuous path-homotopy classes. Once the initial spinor lift is fixed, the endpoint sheet of the lifted orientation distinguishes those two classes. There is no third independent ordinary topological path bit in this unrestricted manifold.

The adjoint observable \(X\mapsto UXU^\dagger\) identifies the two sheets because
\[
(-U)X(-U)^\dagger=UXU^\dagger.
\]
Therefore the spinor sign is retained by a spinorial lift but discarded by the present adjoint-only matrix observable.


## 3. Do not extend LIFT-002 to the no-slip admissible path space

The unrestricted contact-pose manifold allows every continuous path in \(\mathcal C_n\). A no-slip rolling path must additionally be tangent to the relevant contact distribution, obey the support-mode constraints and respect admissible point/segment switches. Its constrained path space can have a finer component structure than the unrestricted manifold. The fact \(\pi_1(\mathcal C_n)=\mathbb Z_2\) is therefore not, by itself, a classification of no-slip hybrid paths.

There are representatives of both unrestricted \(\pi_1\) classes: the constant loop and an admissible hybrid loop representing the nontrivial class. This proves that both ordinary classes have admissible representatives (surjectivity onto π₁), not that each fibre of the map from constrained hybrid path components to π₁ has one element. The active theorem-branch proof audit establishes a **specific pairwise** result: the designated winding-1 and winding-3 point-mode loops are homotopic through the stated prescribed-control hybrid no-slip paths with fixed complete pose endpoints. It does not prove that every pair of admissible paths with the same spinor sheet are homotopic, that every even loop contracts, or that the full constrained hybrid path-space has exactly two components.

A claim that the full hybrid constrained path space has exactly two components would be too broad. The proved statement is limited to the specified winding-1/winding-3 pair. The global classification remains open.

**Current controlling proof:** \`research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md\`. Its conclusion explicitly excludes a full \(\mathbb Z_2\) classification, positive-duration segment-flow intervals and force-driven/frictional reachability.

## 4. Specific same-\(SE(3)\)-endpoint spinor example

There are two admissible path words with identical complete \(SE(3)\) endpoints but different lifted spinor endpoints:
\[
\operatorname{End}_{SE(3)}(\mathcal P_A)
=\operatorname{End}_{SE(3)}(\mathcal P_B),
\qquad
\widetilde{\mathcal P}_A=-I,\quad
\widetilde{\mathcal P}_B=+I.
\]
The example uses the segment-orbit translation
\[
\Delta p_\parallel=
\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right)
\]
and an additional closed point-mode \(2\pi\) loop. This is a concrete path-pair example, not a global classification. Its adjoint matrix endpoints coincide because the central sign is invisible to conjugation.

The segment translation is independently derived in \`INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md\`.

## 5. Audit disposition

| ID | Statement | Status |
|---|---|---|
| LIFT-001 | Unique continuous \(SU(2)\) lift of a continuous \(SO(3)\) path after fixing the initial lift | Proved by standard covering-space path lifting |
| LIFT-002 | \(\mathcal C_n\cong SO(3)\times\mathbb R^2\) and \(\pi_1(\mathcal C_n)\cong\mathbb Z_2\) | Proved for unrestricted fixed-plane contact poses |
| HOM-001–005 | Prescribed winding-1/winding-3 pairwise hybrid no-slip homotopy | Proved under the active audit's exact hypotheses |
| Global constrained hybrid classification | All paths in the frozen finite-schedule globally C1 path space | Subsequently proved as Theorem IV at the declared scope; see the 9 December canonical proof. Broader path classes remain open |
| General path-ordered numerical lift | Convergent continuous-time integrator for arbitrary time-varying angular velocity and hybrid transitions | Not implemented |
| Cryptographic hardness | One-wayness, collision resistance, pseudorandomness or post-quantum security | Not established; NO-GO retained |

Neither LIFT-001 nor LIFT-002 establishes a new physical internal degree of freedom or a cryptographic primitive.


### 3.1 Interpretation of the historical “only \(\mathbb Z_2\) survives globally” sentence

The endpoint-sheet invariant classifies ordinary homotopy in the unrestricted contact-pose manifold. It does not prove that the constrained no-slip hybrid path space has exactly two path components. Constructing one admissible representative of each ordinary class proves surjectivity onto \(\mathbb Z_2\), not injectivity. The established hybrid result remains the stated winding-1/winding-3 pairwise equivalence.


## Status supersession — 9 December 2026

The historical statement that the hybrid classification remained only pairwise is superseded by Theorem IV's completed Gates 5.1–5.6 proof. The spinor and unrestricted contact-pose topology statements in this audit remain valid at their stated scope, but they are not the proof of Theorem IV. See [RESEARCH_INDEX.md](../../RESEARCH_INDEX.md).
