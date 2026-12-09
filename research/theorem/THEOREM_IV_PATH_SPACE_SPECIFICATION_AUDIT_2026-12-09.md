# Theorem IV — Path-space definition and consistency audit

**Date:** 2026-12-09  
**Author:** Md Safarujjaman  
**Canonical repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`  
**Disposition:** **GATE 0 COMPLETE; HISTORICAL CLASSIFICATION-OPEN CHECKPOINT — SUPERSEDED BY FINAL GATE 5 PROOF**

> **Gate 0.** This document records the definition gate only. It is not one of the classification lemmas. The reassigned proof architecture is recorded in [THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md](THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md); the canonical proof record is [FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md](FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md).

## 1. Objective and boundary

The purpose of this audit is to freeze one precise mathematical object whose path components Theorem IV is intended to classify. It formalizes and checks the existing definition in [FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md](FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md); it does not silently replace that canonical proof record. It does not prove that the path space has exactly two components, does not prove equal-parity injectivity, and does not upgrade Theorem IV from OPEN.

The model is the ideal prescribed-control rolling model of the specified convex body on a fixed plane. It is not a force-driven, friction-selected, impact, or no-slip-and-no-spin model.

## 2. Geometric data and contact set

Fix a radius (r>0), a unit vector (n\in\mathbb R^3), and the plane
[
\Pi=\{x\in\mathbb R^3:n\cdot x=0\}.
]
Let
[
C_{1,r}=\{(x,y,0):x^2+(y+r/2)^2=r^2\},\qquad
C_{2,r}=\{(0,y,z):(y-r/2)^2+z^2=r^2\},
]
and
[
\mathcal B_r=\operatorname{conv}(C_{1,r}\cup C_{2,r}).
]
A pose is (g=(R,p)\in SE(3)), with (R\in SO(3)), (p\in\mathbb R^3), and support direction
[
q(R)=R^Tn=(x,y,z)\in S^2.
]
For unit-radius coordinates put
[
A(q)=\sqrt{x^2+y^2},\qquad B(q)=\sqrt{y^2+z^2},\qquad
\Delta(q)=B(q)-A(q)-y.
]
The lower support function is
[
h_r^-(q)=\min_{b\in\mathcal B_r}q\cdot b
=r\min\{-y/2-A(q),\ y/2-B(q)\}.
]
Define the exact-contact pose set
[
\mathcal C_{n,r}
=\{(R,p)\in SE(3):n\cdot p+h_r^-(R^Tn)=0\}.
]
Where the respective projections are nonzero, the active support points are explicitly
\[
b_{1,r}(q)=r\left(-\frac{x}{A},-\frac12-\frac{y}{A},0\right),\qquad
b_{2,r}(q)=r\left(0,\frac12-\frac{y}{B},-\frac{z}{B}\right).
\]
The support-face classification established in Theorem I supplies the unique active point in the strict regions and the two endpoints on the tie set. The support-face classification established in Theorem I supplies the unique active point in the strict regions and the two endpoints on the tie set. On the tie set
[
\Sigma=\{q\in S^2:\Delta(q)=0\},
]
both projections are nonzero, the active face is the segment, and
[
d_r(q)=b_{2,r}(q)-b_{1,r}(q),\qquad
q\cdot d_r(q)=0,\qquad \|d_r(q)\|=\sqrt3r.
]
At projection-degenerate directions, the inactive branch is not evaluated; the unique active support point from Theorem I is used.

## 3. Kinematic conventions

For a (C^1) orientation path (R), define its spatial angular velocity by
[
\widehat{\omega}(t)=\dot R(t)R(t)^T,
\qquad \dot R(t)=\widehat{\omega}(t)R(t).
]
The pose path is (g(t)=(R(t),p(t))). The exact-contact condition is required at every time:
[
n\cdot p(t)+h_r^-(R(t)^Tn)=0.
]

### 3.1 Strict point mode

If (Delta(q(t))<0), the active point is (b_{1,r}(q(t))); if (Delta(q(t))>0), it is (b_{2,r}(q(t))). On every open strict point interval require
[
\dot p(t)=-\omega(t)\times R(t)b_{i,r}(q(t))
]
for the active index (i).

This is point no-slip only. No additional condition (\omega\cdot n=0) is imposed. In particular, support-normal spin is allowed.

### 3.2 Positive-duration segment mode

On every open segment interval, require
[
\omega(t)\times R(t)d_r(q(t))=0,
\qquad
\dot p(t)=-\omega(t)\times R(t)b_{1,r}(q(t)).
]
Equivalently, there is a scalar control (\kappa(t)) such that
[
\omega(t)=\kappa(t)R(t)d_r(q(t)).
]
The two endpoint no-slip equations agree because the cross product with (R d_r) vanishes. The support direction consequently follows the prescribed segment-stratum vector field with scalar reparameterization; a segment interval is not an arbitrary curve in (\Sigma).

### 3.3 Every tie time, including isolated ties

At every (t) for which (Delta(q(t))=0), whether the tie is isolated or belongs to a positive-duration segment interval, require the instantaneous segment compatibility
[
\omega(t)\times R(t)d_r(q(t))=0,
\qquad
\dot p(t)=-\omega(t)\times R(t)b_{1,r}(q(t)).
]
Because the first equation makes the two endpoint velocities equal, either segment endpoint gives the same translation velocity.

This rule excludes transversal tie crossings with nonzero tie-normal velocity. It is part of the declared model, not a consequence asserted for every physical rolling convention.

## 4. Definition of the admissible path space

Fix two complete poses (g_0=(R_0,p_0)) and (g_1=(R_1,p_1)) in the contact set (\mathcal C_{n,r}). Define
[
\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)
]
to be the set of all maps (g=(R,p):[0,1]\to SE(3)) satisfying Conditions (P1)–(P6).

**(P1) Global regularity.** Both (R) and (p) are (C^1) on the closed interval ([0,1]). Thus the spatial angular velocity (\omega=\operatorname{vee}(\dot R R^T)) and translation velocity (\dot p) are continuous on ([0,1]). No (C^1)-continuity with respect to a homotopy parameter is required by this definition.

**(P2) Exact contact.** (g(t)\in\mathcal C_{n,r}) for every (t\in[0,1]).

**(P3) Finite schedule.** There exists a finite partition
[
0=t_0<t_1<\cdots<t_N=1
]
such that, on each open interval ((t_{j-1},t_j)), exactly one of the following holds:
- strict mode 1: (\Delta(q(t))<0) throughout;
- strict mode 2: (\Delta(q(t))>0) throughout;
- segment mode: (\Delta(q(t))=0) throughout.

Every tie time is included among the partition points unless it belongs to the interior of a segment-mode interval. In particular, the tie set of an admissible path consists of finitely many isolated tie times together with finitely many closed segment-mode intervals. A finite schedule is required for each path, but there is no common upper bound on (N) over the whole path space.

**(P4) Mode equations.** The point-mode equations in §3.1 hold on every strict interval, and the segment-mode equations in §3.2 hold on every segment interval.

**(P5) Junction compatibility.** At every partition point (t_j) at which (Delta(q(t_j))=0), including (t=0) or (t=1) when applicable, the instantaneous equations in §3.3 hold. Global (C^1) regularity already forces the one-sided pose velocities to agree; the explicit tie rule additionally restricts their common twist to the segment-compatible direction.

**(P6) Complete endpoints.**
[
g(0)=g_0,\qquad g(1)=g_1
]
as exact equalities in (SE(3)). The endpoint condition fixes both orientation and translation, not merely the support direction, contact point, or spinor lift.

A path with no positive-duration segment interval is called **point-stratum except for isolated ties**. It may still meet (\Sigma) at finitely many isolated, segment-compatible instants.

## 5. Topology and homotopy relation

Equip the path space with the subspace topology inherited from the uniform metric
[
d_0(g,\widetilde g)=
\sup_{t\in[0,1]}
\left(\|R(t)-\widetilde R(t)\|_F+
\|p(t)-\widetilde p(t)\|_{\mathbb R^3}\right).
]
Thus convergence controls pose uniformly, but does not by itself control derivatives, angular velocities, switching times, or the number of schedule intervals.

Two paths (g^{(0)},g^{(1)}\in\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)) are equivalent if there exists a continuous map
[
H:[0,1]\times[0,1]\to SE(3)
]
such that:
1. (H(0,t)=g^{(0)}(t)) and (H(1,t)=g^{(1)}(t));
2. (H(s,0)=g_0) and (H(s,1)=g_1) for every (s);
3. for each fixed (s), the slice (t\mapsto H(s,t)) belongs to (\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)).

Equivalently, (s\mapsto H(s,\cdot)) is continuous as a map into the uniform-(C^0) path-space topology. The definition does **not** require ((s,t)\mapsto\partial_t H(s,t)) to be jointly continuous. Whenever a later proof uses joint continuity of velocities, it must state and prove that stronger property for the particular homotopy being constructed.

## 6. Well-posedness and consistency audit

The following checks are part of the specification, not classification theorems.

| Check | Result | Reason / limitation |
|---|---|---|
| Contact endpoints are meaningful | **Resolved** | Require (g_0,g_1\in\mathcal C_{n,r}); otherwise the path space is empty by definition |
| Support branch is single-valued on strict modes | **Resolved** | Theorem I selects one unique active point; the inactive projection-degenerate branch is never evaluated |
| Segment translation law is endpoint-independent | **Resolved** | (\omega\times R d_r=0) makes both endpoint velocities equal |
| Isolated ties are unambiguous | **Resolved** | The common twist must satisfy the instantaneous segment constraint |
| Global (C^1) and finite schedule are compatible | **Resolved as a definition** | The common twist exists at junctions; admissibility may exclude paths that cannot satisfy it |
| Uniform topology is explicit | **Resolved** | It controls poses only, not derivatives or schedules |
| Homotopy slices remain admissible | **Required by definition** | Continuity of (H) alone does not establish the slice constraints; every slice must independently satisfy P1–P6 |
| Velocity continuity across a parameterized family | **Not part of the topology** | Must be proved separately when needed for a translation-lift argument |
| Closure under arbitrary concatenation or restriction | **Not asserted** | Such closure is not automatic for globally (C^1) paths; endpoint twist matching must be checked |
| Infinite switching or non-finite tie sets | **Excluded** | These belong to a different, not-yet-defined trajectory class |

## 7. What this definition does and does not establish

It establishes one precise candidate domain for Theorem IV:
[
\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right).
]
It does not establish that this set has exactly two components. The relative orientation parity in (\pi_1(SO(3))\cong\mathbb Z_2) remains a necessary invariant already proved in the existing path-space record. Equal-parity injectivity remains open.

The following are expressly outside the present theorem:
- paths with infinitely many mode switches or accumulating switches;
- paths with velocity corners or merely piecewise-(C^1) regularity;
- no-slip-and-no-spin point rolling;
- force, friction, impact, or dynamically selected controls;
- classification in (C^1), (W^{1,p}), or hybrid Skorohod topology;
- a claim that every continuous (C^0) path homotopy admits jointly continuous velocities.

## 8. Gate disposition

**Gate 0 — path-space definition and consistency audit:** **COMPLETE** on 2026-12-09.

**Reassigned proof architecture:** Gate 0 is the definition; Gates 1–5 are the core classification proof gates; Gate 6 is an optional topology-extension audit. See the gate-reassignment audit for the exact dependencies and statuses.

**Historical disposition:** at the time this Gate 0 specification audit was frozen, Theorem IV was OPEN and Gate 5 was the next task. Gates 5.1–5.6 were subsequently proved for this exact path-space definition. Theorem IV is now proved at the declared scope; see [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).


## Supersession notice — 9 December 2026

This file remains the canonical Gate 0 definition audit. Its earlier open-classification conclusion is historical and was superseded by the completed Gate 5 proof. It must not be used as evidence that Theorem IV is currently open. The exact definition frozen here remains the theorem's scope. See [RESEARCH_INDEX.md](../../RESEARCH_INDEX.md).
