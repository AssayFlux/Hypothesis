# Full hybrid path space: definition, candidate invariant and proof gate

**Series:** SABNAM Hybrid Path Classification Theorem IV  
**Author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana (SABNAM)  
**Date:** 2026-12-08  
**Status:** Path space formally specified for a finite-schedule \(C^1\) model; orientation-parity invariance proved; completeness of the proposed classification remains open.

## 1. Purpose and scope

Theorem III concerns one particular pair of strict point-mode loops. It does not classify paths that contain positive-duration segment-contact intervals. This document fixes a precise admissible path space in which that missing case can be studied.

The definition below is a deliberate mathematical convention, not a claim that every possible physical or nonsmooth rolling trajectory is included. In particular, it excludes velocity-corner paths and schedules with infinitely many mode switches. Those require separate theorems.

## 2. Fixed geometric model

Let \(r>0\) and let the body be the convex hull of the two perpendicular generating circles
\[
C_{1,r}=\{(x,y,0):x^2+(y+r/2)^2=r^2\},\qquad
C_{2,r}=\{(0,y,z):(y-r/2)^2+z^2=r^2\},
\]
\[
\mathcal B_r=\operatorname{conv}(C_{1,r}\cup C_{2,r}).
\]

Fix a world support plane \(n\cdot x=0\), with \(\|n\|=1\). A pose is \(g=(R,p)\in SE(3)\), with \(R\in SO(3)\), and the body support direction is
\[
q=R^Tn=(x,y,z)\in S^2.
\]
For unit radius define
\[
A=(x^2+y^2)^{1/2},\quad B=(y^2+z^2)^{1/2},\quad
\Delta(q)=B-A-y.
\]
The support mode is \(C_1\) when \(\Delta<0\), \(C_2\) when \(\Delta>0\), and the joining segment when \(\Delta=0\).

For \(A,B>0\), the unit-radius support points are
\[
b_1=(-x/A,-1/2-y/A,0),\qquad
b_2=(0,1/2-y/B,-z/B),
\]
and \(d=b_2-b_1\). At radius \(r\), write \(b_{i,r}=rb_i\), \(d_r=rd\). On the tie set, \(d\cdot q=0\) and \(\|d\|=\sqrt3\). Degenerate projection cases are interpreted using the unique active support point, as proved in Theorem I.

The lower support function is \(h^-_{\mathcal B_r}(q)=\min_{b\in\mathcal B_r}q\cdot b\). Exact contact with the plane is
\[
n\cdot p+h^-_{\mathcal B_r}(R^Tn)=0.
\]

## 3. Admissible finite-schedule paths

Fix complete endpoint poses \(g_0=(R_0,p_0)\) and \(g_1=(R_1,p_1)\). An admissible path is a \(C^1\) map
\[
g(t)=(R(t),p(t)):[0,1]\to SE(3)
\]
satisfying all of the following.

### 3.1 Finite mode schedule

There is a finite partition
\[
0=t_0<t_1<\cdots<t_N=1
\]
such that each open interval \((t_{j-1},t_j)\) is either:

- a strict point interval, on which \(\Delta(q(t))<0\) throughout or \(\Delta(q(t))>0\) throughout; or
- a segment interval, on which \(\Delta(q(t))=0\) throughout.

An isolated tie instant may occur at a partition endpoint. The number \(N\) is finite for each path but is not fixed uniformly across the path space. This admits positive-duration segment-flow arcs and finitely many point/segment switches. It excludes infinitely accumulating switches and Cantor-type tie sets.

### 3.2 Spatial twist and point-mode no-slip

Use the spatial angular velocity convention
\[
\dot R=\widehat{\omega_s}R.
\]
On a strict point interval, with active support point \(b_{i,r}(q)\),
\[
\dot p=-\omega_s\times Rb_{i,r}(q).
\]
This is a prescribed-control kinematic constraint: it does not determine \(\omega_s\), and it is not a force law. It imposes no slip at the active point but does **not** impose the additional no-spin condition \(\omega_s\cdot n=0\). Point-mode spin about the support normal is therefore allowed, with translation fixed by the no-slip equation. This is a deliberate model choice; no-slip-and-no-spin rolling is a different, narrower admissible path space.

### 3.3 Segment-mode no-slip

On every segment interval, no-slip at both segment endpoints is equivalent to
\[
\omega_s\times Rd_r(q)=0,\qquad
\dot p=-\omega_s\times Rb_{1,r}(q).
\]
Equivalently, \(\omega_s=\kappa(t)Rd_r(q)\) for a scalar control \(\kappa(t)\). The translation equation is independent of which endpoint is selected because the cross product with \(Rd_r\) vanishes.

The support direction therefore obeys
\[
\dot q=-\kappa(t)r\,d(q)\times q
\]
on a segment interval. A positive-duration segment interval is not an arbitrary curve in the tie set: it is a scalar reparameterization of the derived tie-stratum flow.

### 3.4 Junction rule

The pose is globally \(C^1\). At every time \(t\) with \(\Delta(q(t))=0\), including an isolated tie instant, impose the segment instantaneous constraint
\[
\omega_s(t)\times Rd_r(q(t))=0,\qquad
\dot p(t)=-\omega_s(t)\times Rb_{1,r}(q(t)).
\]
Thus transversal point-to-point crossings with nonzero tie-normal velocity are not admitted as \(C^1\) paths. Isolated tie instants can be made admissible by tie-stopping reparameterization, as in the Theorem III audit. This convention is intentionally stricter than a piecewise-\(C^1\) convention allowing velocity corners.

### 3.5 Endpoints

The complete endpoint conditions are
\[
g(0)=g_0,\qquad g(1)=g_1
\]
as equalities in \(SE(3)\). Matching only orientation, contact point, or spinor lift is insufficient.

## 4. Topology on the path space

Denote this space by
\[
\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1).
\]
Each member is \(C^1\), but the path space is equipped with the uniform \(C^0\) (compact-open) topology on pose paths:
\[
d_0(g,\widetilde g)=
\sup_{t\in[0,1]}
\big(\|R(t)-\widetilde R(t)\|_F+\|p(t)-\widetilde p(t)\|\big).
\]
A homotopy is a continuous map \(s\mapsto g_s\) in this topology, every slice of which is an admissible finite-schedule \(C^1\) path with the same complete endpoints.

This choice is explicit. It does not silently identify the \(C^0\), \(C^1\), \(W^{1,p}\), or hybrid Skorohod topologies. A classification in one topology need not automatically hold in another.

## 5. A rigorous necessary invariant: relative orientation parity

Fix any continuous reference path \(\bar R:[0,1]\to SO(3)\) from \(R_0\) to \(R_1\). For an admissible path \(g=(R,p)\), concatenate \(R\) with the reverse of \(\bar R\):
\[
\ell_R=R*\bar R^{-1}.
\]
This is a based loop at \(R_0\), so it determines
\[
\varepsilon(g)=[\ell_R]\in\pi_1(SO(3))\cong\mathbb Z_2.
\]

**Proposition.** \(\varepsilon\) is invariant under every fixed-endpoint homotopy in the defined hybrid path space.

**Proof.** If \(g_s=(R_s,p_s)\) is a homotopy in the path space, then \((s,t)\mapsto R_s(t)\) is a continuous homotopy of paths in \(SO(3)\), with \(R_s(0)=R_0\) and \(R_s(1)=R_1\) for all \(s\). Concatenating each path with the fixed reverse reference path gives a based homotopy of loops. Their elements of \(\pi_1(SO(3))\) are therefore equal. Since \(\pi_1(SO(3))\cong\mathbb Z_2\), the parity is unchanged. \(\square\)

This proves only that different relative orientation parities cannot be hybrid-homotopic. It does **not** prove that equal parity implies hybrid homotopy. There may be additional components inside one parity class.

## 6. Candidate classification — explicitly a conjecture

The natural candidate is
\[
\left|\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right)\right|
\stackrel{?}{=}2,
\]
provided the path space is nonempty and both relative orientation parities are represented.

This is **not Theorem IV** and is not currently proved. It is a research conjecture for the exact path space in §§2–4. It must not be quoted as a result.

## 7. What Theorem III establishes, and what it does not

Theorem III constructs one fixed-endpoint homotopy between two specific strict point-mode loops of fibre winding 1 and 3. It establishes that this particular integer winding is not invariant under the stated hybrid equivalence.

The existing Theorem III audit uses tie-stopping at isolated tie instants. Its inclusion in the globally \(C^1\), finite-schedule path space defined above is recorded as verified in Section 9, under the corrected inverse-singular-density construction and endpoint-flat concatenation. This is an internal proof-audit result, not an external specialist review.

Theorem III does not establish:
- that every pair of paths with equal relative orientation parity are homotopic;
- that a path with a positive-duration segment interval can be homotoped to a point-mode path;
- that arbitrary segment intervals can be removed while preserving the complete translation endpoint;
- that no further invariant is carried by the finite mode schedule or segment-flow phase;
- that the candidate two-component classification holds in \(C^1\), \(W^{1,p}\), or hybrid Skorohod topologies.

## 8. Reassigned proof gates for Theorem IV

The candidate classification can be accepted only after the following lemmas are proved for the exact path space above.

### Gate 1 — relative orientation parity (proved)

For fixed complete endpoints, concatenate an orientation path with the reverse of a fixed reference path. A fixed-endpoint homotopy induces a based homotopy of the resulting loops, so the class in
\[
\pi_1(SO(3))\cong\mathbb Z_2
\]
is invariant. This is a necessary invariant only; it does not establish equal-parity connectivity.

### Gate 0 — path-space definition (complete)

The exact finite-schedule, globally \(C^1\) path space, point/segment kinematics, instantaneous tie rule, complete \(SE(3)\) endpoints and uniform \(C^0\) topology are fixed in this document and consistency-audited in [THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md](THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md). Gate 0 is a definition gate, not a proof of classification.

### Gate 2 — removal of positive-duration segment intervals (proved)

**Lemma.** Every path in the declared finite-schedule path space is fixed-complete-endpoint homotopic to a path with no positive-duration segment interval.

**Proof.** Let \(F(R)=\Delta(R^Tn)\). The tie set \(\Sigma=F^{-1}(0)\) is a compact regular hypersurface: on the tie set, \(\nabla_{S^2}\Delta=-d\) and \(\|d\|=\sqrt3\), so \(dF\ne0\). Choose a smooth vector field \(V\) on a neighborhood of \(\Sigma\) with \(dF(V)>0\) on \(\Sigma\), and let \(\Phi_\epsilon\) be its local flow.

For each positive-duration segment interval \([a_j,b_j]\), choose a \(C^1\) bump \(\rho_j\ge0\) that is positive on \((a_j,b_j)\), and satisfies \(\rho_j=\rho_j'=0\) at both endpoints. Set \(\rho=\sum_j\rho_j\) and
\[
R_s(t)=\Phi_{s\rho(t)}(R(t))
\]
for sufficiently small \(s\ge0\). Outside the segment intervals the path is unchanged. On the interior of each former segment interval, \(F(R(t))=0\) and \(dF(V)>0\), so \(F(R_s(t))>0\) for every sufficiently small \(s>0\). At interval endpoints, \(R_s=R\) and \(\dot R_s=\dot R\), because \(\rho=\rho'=0\). The original segment compatibility therefore remains valid at every remaining tie instant. Each perturbed path is globally \(C^1\) and has only finitely many isolated tie instants; all positive-duration segment intervals have been replaced by strict point intervals.

Let \(\omega_s\) be the spatial angular velocity of \(R_s\). The family \((R_s,\omega_s)\) is jointly continuous, and every tie-time velocity satisfies the segment constraint. By the Gate 3a continuity lemma, the active-point no-slip velocity \(\nu_s\) extends continuously through \(s=0\) and all tie instants. Define
\[
p_s(t)=p_0+\int_0^t\nu_s(u)\,du.
\]
Then \(p_s\) is \(C^1\), depends continuously on \((s,t)\), and preserves exact contact: the contact gap has zero derivative on each point or segment interval and is continuous at the finite junction set. The orientation endpoints are fixed, so the terminal translation discrepancy \(D(s)=p_s(1)-p_1\) is continuous and lies in \(n^\perp\), with \(D(0)=0\).

Before inserting the correction, endpoint-flat reparameterize the lifted path so its initial twist is zero; this scalar reparameterization preserves contact, no-slip, tie compatibility, and the complete endpoint poses. Use the proved Gate 3b construction to insert at the initial pose a based point-mode loop with translation \(-D(s)\) and zero net orientation change. A finite subdivision keeps every local rectangle in its strict chart. The connector and every rectangle edge are endpoint-paused, so the insertion is globally \(C^1\). Before concatenation, reparameterize the lifted path to have zero twist at its initial endpoint; endpoint-flat increasing reparameterization is an admissible fixed-endpoint homotopy. Reparameterize the correction loop to have zero twist at both ends as well.

**Parametric boundary-collar gluing (required part of this proof).** Fix the same endpoint-paused, tie-stopped connector \(\gamma\) for every value of the correction vector. The local rectangle widths depend continuously on \(D(s)\) and vanish as \(D(s)\to0\), so the correction family
\[
L(-D(s))=\gamma*\operatorname{Rect}(-D(s))*\gamma^{-1}
\]
converges to the connector retrace \(\gamma*\gamma^{-1}\), not to the constant loop. To obtain the exact original path as the initial boundary, use two homotopies in sequence. First insert the zero-translation retrace continuously: with a smooth increasing \(\sigma\) satisfying \(\sigma(0)=0\), \(\sigma(1)=1\), and \(\sigma'(0)=\sigma'(1)=0\), the loop that follows \(t\mapsto\gamma(\lambda\sigma(2t))\) on the first half and its reverse on the second half varies from the constant loop at \(\lambda=0\) to \(\gamma*\gamma^{-1}\) at \(\lambda=1\). Every slice is admissible and has zero net translation. Second, begin the normal push-off/correction family at the full retrace; at its initial parameter \(D(0)=0\), its correction is exactly that same retrace. The two families therefore glue at the common boundary. This is the parametric reason the endpoint correction preserves the exact original boundary path; pointwise existence of a correction loop alone would not suffice.

At \(s=0\), the zero-width rectangle and connector-out-and-back form a retraced null loop. The zero-width rectangle edges contract by shrinking their height inside the strict chart. The connector retrace contracts explicitly: if \(\gamma\) is the endpoint-paused connector and \(\sigma:[0,1]\to[0,1]\) is smooth, increasing, with \(\sigma(0)=0\), \(\sigma(1)=1\), and \(\sigma'(0)=\sigma'(1)=0\), use the loop that follows \(t\mapsto\gamma(\lambda\sigma(2t))\) on the first half and its reverse on the second half. At \(\lambda=0\) this is constant; at \(\lambda=1\) it is the connector retrace. Every loop is endpoint-paused, admissible, and has zero net translation. This supplies the exact boundary collar rather than merely matching endpoints. The resulting homotopy has the original path as its exact initial boundary and fixes both complete \(SE(3)\) endpoints for every parameter. Thus all positive-duration segment intervals are removable in the declared path space. \(\square\)

**Theorem III inclusion:** the specified winding-1/winding-3 construction is recorded as included in this path space: every slice has a finite tie set under the stated simple/fold hypotheses, tie-stopping makes its tie-time twist segment-compatible, the pose slices are globally \(C^1\), and the complete endpoints are fixed. This verification is specific to that pair and those hypotheses; it does not establish regularization for arbitrary boundary paths.

This lemma does not yet provide a generic orientation homotopy between arbitrary pairs of paths.

### Gate 3a — conditional continuity of the translation lift

The local continuity lemma is proved for homotopy families whose orientation and spatial angular velocity depend jointly continuously on \((s,t)\), and whose every tie-time velocity satisfies the segment constraint.

On a strict mode define
\[
\nu(R,\omega_s)=-\omega_s\times Rb_{i,r}(R^Tn),
\]
using the active support point. At a tie, define the same quantity using \(b_{1,r}\). The segment condition gives
\[
\omega_s\times R(b_{2,r}-b_{1,r})=0,
\]
so the two limiting branch values agree exactly:
\[
-\omega_s\times Rb_{1,r}
=-\omega_s\times Rb_{2,r}.
\]
The active support point is continuous up to the tie from its own strict side; at the zero-projection degeneracies the inactive circle is not selected. Therefore \(\nu\) extends continuously to the admissible tie-compatible tangent set.

For a jointly continuous admissible family \((R_s(t),\omega_s(t))\), the image of the compact parameter square is compact, so \(\nu(R_s(t),\omega_s(t))\) is uniformly continuous and bounded. Hence
\[
p_s(t)=p_0+\int_0^t\nu(R_s(u),\omega_s(u))\,du
\]
depends continuously on \((s,t)\). This proves the translation-lift continuity needed once such a regular orientation family has been constructed.

**Limitation of Gate 3a:** the path-space topology is only uniform \(C^0\), and that topology alone does not control angular velocities. A genericizing homotopy with the required joint velocity continuity must still be constructed for arbitrary boundary paths containing positive-duration segment intervals. The lemma above does not assert continuity for every abstract \(C^0\)-continuous family.

### Gate 3b — endpoint-translation correction at an arbitrary base pose

**Lemma (arbitrary-base translation correction).** Under the audited strict-chart rectangle-holonomy calculation, every vector \(v\in n^\perp\) is the exact translation displacement of a no-slip contact loop based at any prescribed orientation \(R_b\), while the loop returns to \(R_b\).

**Proof.** Choose a fixed rotation \(Q\in SO(3)\) with \(Qe_3=n\), and put \(R_*=QS\), where \(S(x,y,z)=(z,-y,x)\). Then \(R_*^Tn=e_1\), a strict support direction with the audited local point-mode rectangle chart. The two independent rectangle holonomy vectors in that chart span \(n^\perp\); signed widths and finite subdivision realize any prescribed vector exactly while keeping every rectangle inside the strict chart.

Choose a smooth orientation connector \(\gamma\) from \(R_b\) to \(R_*\) whose interior meets the tie hypersurface transversely at finitely many times. Let \(0<\tau_1<\cdots<\tau_m<1\) be the interior tie parameters. Include the endpoints as \(\tau_0=0\) and \(\tau_{m+1}=1\), whether or not either endpoint is itself tied, and choose fixed knots \(t_j=j/(m+1)\). On each interval \([t_j,t_{j+1}]\), reparameterize by
\[
\lambda(t)=\tau_j+ (\tau_{j+1}-\tau_j)\sigma\!\left(\frac{t-t_j}{t_{j+1}-t_j}\right),
\qquad \sigma(u)=3u^2-2u^3.
\]
This is strictly increasing and \(C^1\), fixes the endpoints, and has \(\lambda'(t_j)=0\) at every tie preimage (and at the endpoints). Thus \(\gamma\circ\lambda\) has zero twist at each tie and at both ends. Its point-mode no-slip lift is an admissible contact path. Follow it by the local rectangle loop realizing \(v\), then follow the exact reverse of the connector. The no-slip translation differential depends on orientation and angular velocity, not on the current value of \(p\); reversing the connector therefore cancels its translation displacement exactly. The rectangle loop returns the orientation to \(R_*\) and contributes exactly \(v\). The concatenated loop is based at \(R_b\), has zero net orientation change, and has net translation \(v\). The endpoint pauses make the concatenation globally \(C^1\), and \(v\in n^\perp\) preserves the contact equation. \(\square\)

For a parameterized family of correction vectors \(v(s)\) in a compact subset of \(n^\perp\), fix the same connector \(\gamma\) from the arbitrary base orientation \(R_b\) to the strict chart orientation \(R_*\). Let \(V_{\max}=\max_s\|v(s)\|\), and choose one integer \(N\ge\max\{1,4V_{\max}/\mu_0^3\}\), where \(\mu_0\) is the uniform V3 steering radius. At \(R_*\), concatenate \(N\) copies of the V3 loop \(L(R_*,v(s)/N)\), each translated to start at the endpoint of the preceding copy. Every copy returns to orientation \(R_*\) and contributes exactly \(v(s)/N\), so the total displacement is exactly \(v(s)\). The fixed \(N\), translation equivariance, and continuity of the V3 family make this a continuous loop family in the uniform path topology. At \(v(s)=0\), each V3 loop is constant, so the chart correction is constant; after conjugation by \(\gamma\) and its exact reverse, the zero-vector member is exactly \(\gamma*\gamma^{-1}\). This gives the required parameterized Gate 3b family and its connector-retrace collar without a residual fixed-angle spin loop.

### Remaining orientation-homotopy gate

The unresolved part is to take two arbitrary finite-schedule boundary paths with the same relative orientation parity, remove their segment intervals by Gate 2, and construct a relative orientation homotopy whose every slice can be made admissible by tie-stopping, with jointly continuous angular velocity. Relative transversality/Morse genericity is available for smooth homotopies, but the boundary-path regularization and the exact \(C^0\)-continuous lift through that construction still need a complete proof. This is the remaining content of Gate 5.

### Gate 5 — equal-parity injectivity

Combine Gates A–C with a based orientation homotopy to prove that any two admissible paths with the same relative orientation parity are connected by an admissible fixed-endpoint homotopy.

### Gate 4 — representation of both orientation parities (proved)

**Proposition.** If the declared path space is nonempty, both relative orientation parities are represented for the same complete endpoint poses.

**Proof.** Fix the strict orientation \(R_*=QS\) from Gate 3b. The strict point-mode loop
\[
R_{\mathrm{odd}}(t)=Z_n(2\pi t)R_*
\]
has nontrivial class in \(\pi_1(SO(3))\cong\mathbb Z_2\) and, by the audited full-turn point-mode calculation, zero net translation. Reparameterize it to have zero twist at both endpoints; this changes neither its orientation class nor its net translation. For an arbitrary base orientation \(R_b\), conjugate this loop by the admissible endpoint-paused connector from \(R_b\) to \(R_*\) and its reverse. The connector translations cancel exactly, while the middle loop contributes zero translation and the nontrivial orientation parity. Reparameterize the given path to pause at the insertion endpoint, which is itself an admissible fixed-endpoint homotopy. The concatenation is globally \(C^1\). Inserting this based loop into any admissible path preserves both complete pose endpoints and flips its relative orientation parity. Therefore, whenever one parity is represented, so is the other. \(\square\)


### Gate 5 — equal-parity injectivity (open)

The remaining proof must connect arbitrary admissible paths with the same relative orientation parity. It is divided into the following obligations:

1. **Boundary regularization:** control arbitrary isolated tie contacts of finite-schedule \(C^1\) paths, including tie zeros of order higher than the simple/fold cases treated in Theorem III.
2. **Relative orientation homotopy:** choose a homotopy with exact original boundary paths and fixed orientation endpoints. Ordinary topological existence follows from equality of relative parity; an admissible regular family is not yet constructed.
3. **Relative tie genericity:** control the zero set of \(f(s,t)=\Delta(R_s(t)^Tn)\), including boundary collars, finite slice-zero sets and simple/fold interior events.
4. **Parameterized tie-stopping:** construct endpoint-fixing time changes continuous in the homotopy parameter and compatible with all tie events that remain in scope.
5. **Joint velocity and translation lift:** prove the required joint continuity of \((R_s,\omega_s)\) for the chosen construction, then apply Gate 3a. Do not infer it from uniform \(C^0\) continuity.
6. **Exact endpoint and boundary gluing:** apply Gate 3b with its connector-retrace collar and preserve the exact original boundary paths and complete \(SE(3)\) endpoints.

Gate 5 is the only remaining core classification gate.

### Gate 6 — optional topology-extension audit

Compare the result in the chosen \(C^0\) topology with \(C^1\), \(W^{1,p}\), and an explicitly defined hybrid trajectory topology. This is a separate extension task, not a prerequisite for Theorem IV as currently stated. Never transfer a theorem between topologies without proof.

## 9. Current disposition

| Item | Status |
|---|---|
| Exact finite-schedule hybrid path space | Defined in this document |
| Complete \(SE(3)\) endpoint condition | Fixed explicitly |
| Positive-duration segment intervals | Included |
| Junction regularity | Global \(C^1\), with instantaneous segment constraint at every tie time |
| Path-space topology | Uniform \(C^0\) topology, explicitly chosen |
| Gate 0 — exact path-space definition and topology | Complete |
| Gate 1 — relative orientation parity invariant | Proved |
| Gate 2 — removal of positive-duration segment intervals | Proved with the explicit two-stage connector-retrace collar above |
| Gate 3a — translation-lift continuity for jointly continuous tie-compatible velocity families | Proved conditionally |
| Gate 3b — arbitrary-base exact translation correction | Proved pointwise; parameterized use is relative to the fixed connector retrace |
| Gate 4 — representation of both relative orientation parities when the space is nonempty | Proved |
| Gate 5.1 — boundary tie-stopping by a tie-fixing piecewise-cubic smoothstep | Proved; arbitrary finite-order isolated ties and segment-interval junctions covered |\n| Gate 5 — equal-parity injectivity for arbitrary admissible paths | Open; relative orientation family, interior tie genericity, parameterized stopping, joint velocity lift and endpoint gluing remain |
| Gate 6 — topology and regularity extension audit | Completed at bounded scope; see the 9 December 2026 Gate 6 proof record |
| Exact number of path components | At least two when nonempty; upper bound open |

**Historical conclusion (8 December 2026):** Gate 0 fixed the exact path space and Gates 1–4 supplied the invariant and auxiliary results. The open-gate wording in this historical paragraph was superseded by the 9 December Gate 5 completion (§12) and Gate 6 bounded extension audit (§13). Theorem IV is proved at its declared uniform-C0 scope.

## 10. Literature boundary

The ordinary oloid and its conventional rolling motion are established. In particular, Dirnböck–Stachel (1997) analyze oloid development and rolling, while Kuleshov–Hubbard–Peterson–Gede (2011) analyze horizontal-plane oloid motion and describe its conventional no-slip constraints as integrable/essentially holonomic. General horizontal path-space homotopy, admissible path families, and hybrid trajectory topologies also have prior literature.

The present theorem target is therefore limited to the exact finite-schedule support-stratified path space defined here. Boarotto–Lerario (2017) prove strong homotopy results for horizontal paths tangent to smooth distributions (and related affine control systems) in \(W^{1,p}\) topologies. The SABNAM admissible velocity set has rank three on strict point strata but rank one on the segment stratum, whose support directions form a lower-dimensional tie set. Their theorem is therefore not automatically applicable as a constant-rank horizontal-distribution result; a precise comparison with their affine-system hypotheses is still required. Lawson–Kizil (2017) provide a broad axiomatic framework for admissible path families and remain a direct conceptual comparison. These observations identify comparison obligations; they do not establish a novelty gap. Also compare Collins (2005), Davoren–Epstein (2008), and geometric hybrid-control literature. See the existing literature and novelty audit for the bibliography and prior-art boundary.


## 11. 9 December 2026 — Gate 5.2–5.3 proof addendum

The earlier open-gate wording above is superseded by the following proved orientation-stage results. **Gate 5.2 is proved:** equal relative parity yields an exact-boundary homotopy of orientation paths, by lifting both paths to S³ with common endpoints, using simple connectivity, and projecting; a relative smoothing choice gives jointly continuous t-velocity. **Gate 5.3 is proved for the Gate-2-reduced finite-schedule boundary class:** the finite boundary tie set is handled by sign-preserving collars (simple continuation for sign-changing ties; push-off for same-side ties; one-sided endpoint collars), and relative transversality plus Morse projection gives finite slice tie sets with only simple/fold interior events. Full proof: [THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md](THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md).

At the time this orientation-stage addendum was written, Gates 5.4–5.6 remained open. Those obligations and the equal-parity classification were subsequently proved in §12.


## 12. 9 December 2026 — Final Gate 5 closure and Theorem IV

The former OPEN status in §§8–9 is superseded by the final proof [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).

Gate 5.4 is proved by the boundary-damped singular-density reparameterization. For interior parameter values the tie zeros are simple or nondegenerate folds, so `|f|^{-1/4}` is integrable. The damping factor `α(s)=min(s,1-s)/(1+I(s))` makes the reparameterization tend uniformly to the identity at either boundary even if the original boundary tie zeros have arbitrary order. Gate 5.5 proves joint continuity of the product angular velocity and applies Gate 3a to lift translation. Gate 5.6 corrects the terminal translation with a fixed-connector loop family and explicit endpoint-pause/retrace collars.

Therefore equal-parity paths are connected in the declared path space. Gates 1 and 4 give parity invariance and representation of both parity values. **Theorem IV is proved:** whenever the path space is nonempty,
\[
\pi_0(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1))\cong\mathbb Z_2.
\]
No extension to other topologies, infinite schedules, force-driven models, or cryptographic security is claimed.


## 13. 9 December 2026 — Gate 6 bounded extension audit (superseding the deferred label)

Gate 6 is completed as a bounded audit in [THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md](THEOREM_IV_GATE_6_TOPOLOGY_AND_REGULARITY_EXTENSION_AUDIT_2026-12-09.md). The same-underlying-set C1 and W1p (1≤p≤∞) topology results, pose-only J1 equivalence, and finite-corner piecewise-C1 extension are proved there. The earlier claim of a bounded-velocity nowhere-dense switch-set regularization lemma is **WITHDRAWN**: the distance-to-K time change did not control the preimage of K. The corrected audit proves a positive-measure obstruction to that strategy; Gate 6.5 infinite-switch/Zeno classification remains open. It does not classify mode-labelled hybrid J1, arbitrary infinite-switch/Zeno path spaces, merely-W1p trajectories, or any second convex body. The old statement that Gate 6 is wholly deferred is superseded; the remaining items are explicit future problems, not hidden parts of Theorem IV.


## Correction notice — Gate 6.5/6.6 (9 December 2026)

The Gate 6 paragraph in §13 is superseded where it says the bounded-velocity nowhere-dense switch-set regularization lemma was proved. That lemma is withdrawn due to the time-change preimage error. The finite-corner extension remains proved by the corrected piecewise-cubic map. Infinite-switch/Zeno classification remains open. Convexity-alone transfer to arbitrary convex bodies is refuted by strictly convex bodies having singleton exposed faces; positive transfer to a specified second body remains open. The controlling correction is [THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md](THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).
