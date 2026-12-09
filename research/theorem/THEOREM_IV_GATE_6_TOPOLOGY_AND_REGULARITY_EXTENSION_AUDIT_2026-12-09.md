# Theorem IV — Gate 6: topology and regularity extension audit

**Date:** 2026-12-09  
**Author:** Md Safarujjaman  
**Canonical branch:** \`Alpha\`  
**Disposition:** **GATE 6 AUDIT COMPLETED AT A BOUNDED, EXPLICIT SCOPE**  
**Controlling theorem:** Theorem IV, finite-schedule globally \(C^1\) pose paths with uniform \(C^0\) topology.

## 1. Purpose and non-overclaim rule

Gate 6 asks whether Theorem IV transfers from its declared uniform-\(C^0\) topology to stronger function-space topologies, a hybrid trajectory topology, and broader regularity/schedule classes. These are not one question. This audit separates:

1. topology changes on the **same underlying set** of admissible finite-schedule globally \(C^1\) paths;
2. enlargement of the underlying set to finite-corner or infinite-switch paths;
3. hybrid topologies that retain the discrete mode signal;
4. changes to the rolling body and its support geometry.

A result in one category is not silently transferred to another. Gate 6 is marked complete as an audit because every originally named comparison now has an explicit disposition and proof boundary. It is **not** a universal extension theorem. Open extensions are listed as separate future theorem problems.

## 2. Fixed underlying set and \(C^1\) topology

Let \(\mathcal P\) denote exactly the underlying set in Theorem IV: finite schedule per path, globally \(C^1\) pose \(g=(R,p)\), prescribed point/segment no-slip laws, instantaneous tie compatibility, and fixed complete \(SE(3)\) endpoints.

Embed \(SE(3)\) in \(\mathbb R^{3\times3}\times\mathbb R^3\), and define
\[
d_1(g,\tilde g)=
\sup_{t\in[0,1]}\bigl(\|R-\tilde R\|_F+\|p-\tilde p\|\bigr)
+\sup_{t\in[0,1]}\bigl(\|\dot R-\dot{\tilde R}\|_F+\|\dot p-\dot{\tilde p}\|\bigr).
\]
This is the \(C^1\) topology on the same set \(\mathcal P\), not a change in the admissibility class.

### Lemma 6.1 — the constructed Theorem IV homotopy is \(C^1\)-continuous

For the homotopy constructed in Gates 2 and 5.1–5.6, the map
\[
(s,t)\longmapsto (R_s(t),p_s(t),\partial_tR_s(t),\partial_tp_s(t))
\]
is jointly continuous on each closed homotopy rectangle, including the endpoint-pause and connector-retrace collars.

**Proof.**

- **Gate 2.** The normal push-off is \(R_s(t)=\Phi_{s\rho(t)}(R(t))\), with a smooth local flow \(\Phi\) and \(C^1\) bump \(\rho\). Its \(t\)-derivative is jointly continuous by the chain rule. The angular velocity is therefore jointly continuous. The lifted translation velocity is the continuous active-point no-slip function of \((R_s,\omega_s)\), including tie-compatible limits, so \(\partial_tp_s\) is jointly continuous.
- **Gate 5.1.** The reparameterized path is \(g(\phi_s(t))\), with \(\phi_s(t)=(1-s)t+s\phi(t)\). Both \(\phi_s\) and \(\partial_t\phi_s\) are jointly continuous. Since the boundary path is \(C^1\), the chain rule gives joint continuity of the pose derivative.
- **Gates 5.2–5.3.** Their relative orientation homotopy is explicitly constructed with jointly continuous \((R,\partial_tR)\).
- **Gates 5.4–5.5.** The stopped angular velocity is jointly continuous, including boundary ties; the translation velocity is the continuous tie-compatible no-slip lift. Thus both pose derivatives are jointly continuous.
- **Gate 5.6.** Fix the connector, its endpoint-paused parameterization, the time allocation of every rectangle edge, and the endpoint-pause functions once. The rectangle coefficients are continuous (indeed linear in the discrepancy vector \(D(s)\)); each edge is a smooth chart path with a fixed endpoint-paused parameterization. Hence its pose and \(t\)-derivative depend continuously on \(s\). The connector and reverse connector are fixed paths. In the retrace-insertion collar, the connector parameter is \(\lambda\sigma(2t)\), whose \(t\)-derivative is jointly continuous and tends to zero with \(\lambda\). The endpoint-pause collar has the same property by the explicit convex interpolation of the identity and the fixed pause map.

At every join the adjacent pieces have zero pose velocity, so their derivatives agree. The finitely many homotopy rectangles therefore glue to a jointly continuous pose derivative on the compact parameter square. This is stronger than the uniform-\(C^0\) continuity needed for Theorem IV. \(\square\)

### Theorem 6.2 — Theorem IV also holds in the induced \(C^1\) topology

On the same underlying set \(\mathcal P\), the path components in \(d_1\) are exactly the same as in the uniform-\(C^0\) topology. Thus, when \(\mathcal P\ne\varnothing\),
\[
\pi_0(\mathcal P,d_1)\cong\mathbb Z_2.
\]

**Proof.** A jointly continuous derivative on the compact square is uniformly continuous. Therefore \(s\mapsto g_s\) is continuous in \(d_1\). Theorem IV's equal-parity construction is consequently a \(C^1\)-continuous homotopy. Conversely, \(d_1\)-continuity implies uniform-\(C^0\) continuity, so a \(C^1\)-homotopy cannot join paths of different parity. Parity remains the complete invariant. \(\square\)

**Scope warning.** This theorem concerns the same globally \(C^1\), finite-schedule admissible set with a stronger topology. It does not classify a larger class of merely \(C^1\) paths that are not subject to the SABNAM contact laws, nor any Sobolev-only path class.

## 3. \(W^{1,p}\) topologies on the same underlying set

For \(1\le p\le\infty\), let \(d_{1,p}\) be the metric induced by the usual \(W^{1,p}\) norm on the matrix/vector coordinate functions, restricted to the same set \(\mathcal P\).

### Theorem 6.3 — same-set \(W^{1,p}\) classification

For every \(1\le p\le\infty\), the path components of \(\mathcal P\) in the induced \(W^{1,p}\) topology are exactly the same as in uniform \(C^0\). If nonempty,
\[
\pi_0(\mathcal P,d_{1,p})\cong\mathbb Z_2.
\]

**Proof.** Lemma 6.1 gives a homotopy continuous in \(C^1\), hence continuous in \(W^{1,p}\) for every \(p\in[1,\infty]\), since on a unit interval the \(W^{1,p}\) norm of a \(C^1\) difference is bounded by a constant times its \(C^1\) norm. Conversely, for absolutely continuous representatives on \([0,1]\), the one-dimensional estimate
\[
\|h\|_\infty\le |h(0)|+\|h'\|_{L^1}
\]
shows that \(W^{1,1}\) convergence implies uniform convergence when endpoints are fixed. The same implication holds for every \(p\ge1\) by Hölder's inequality (and for \(p=\infty\)). Thus any \(W^{1,p}\)-continuous homotopy is uniform-\(C^0\) continuous. The two component relations coincide. \(\square\)

**Critical distinction.** This does **not** classify the enlarged space of all \(W^{1,p}\) trajectories satisfying the kinematic constraints only almost everywhere. Such paths need not be globally \(C^1\), their tie values and instantaneous compatibility require a new definition, and the finite-schedule proof cannot simply be reused.

## 4. Skorohod comparison: pose-only versus mode-labelled

### Proposition 6.4 — pose-only \(J_1\) is the uniform topology on continuous pose paths

Equip continuous pose paths \(g:[0,1]\to SE(3)\) with the ordinary Skorohod \(J_1\) metric, treating only the pose as the state. On this continuous-path subspace, the \(J_1\) topology equals the uniform topology.

**Proof.** Uniform convergence implies \(J_1\) convergence by choosing the identity time change. Conversely, suppose \(g_k\to g\) in \(J_1\), with \(g\) continuous. There are increasing homeomorphisms \(\lambda_k\) with
\[
\|\lambda_k-\mathrm{id}\|_\infty\to0,\qquad
\sup_t d(g_k(\lambda_k(t)),g(t))\to0.
\]
Uniform continuity of \(g\) on the compact interval gives
\[
\sup_t d(g_k(t),g(t))
\le
\sup_u d(g_k(\lambda_k(u)),g(u))
+\sup_u d(g(u),g(\lambda_k(u))),
\]
which tends to zero. \(\square\)

Therefore Theorem IV also holds if “Skorohod” means **pose-only \(J_1\)** on the same continuous pose-path set. This is not a genuinely new hybrid topology.

### Proposition 6.5 — a mode-labelled \(J_1\) topology is genuinely different

Now attach a discrete mode signal \(m(t)\) taking values in the finite set \(\{\mathrm{point}_1,\mathrm{point}_2,\mathrm{segment}\}\), with the discrete metric, and use a product \(J_1\) topology on \((g,m)\).

A short excursion into a different mode cannot disappear continuously in this topology. For example, let \(m_\epsilon\) equal \(A\), then \(B\) on a nonempty interval of length \(\epsilon\), then \(A\) again, while \(m_0\equiv A\). For every time-change homeomorphism, the \(B\)-interval remains nonempty, so
\[
d_{J_1}(m_\epsilon,m_0)\ge1.
\]
Thus a pair of mode switches born at a fold, with an intervening mode interval shrinking to zero duration, is not \(J_1\)-continuous as a mode-labelled family.

The Gate 5.3–5.4 construction allows precisely such fold events in the scalar tie set. Consequently the existing proof does not establish equal-parity connectivity in this mode-labelled \(J_1\) topology. The mode itinerary can supply additional locally separated data. A separate classification would need a different topology or a different homotopy construction.

**Disposition:** pose-only \(J_1\) is settled by Proposition 6.4; mode-labelled \(J_1\) is explicitly not covered, and parity completeness is not claimed.

## 5. Finite velocity corners: a proved enlargement

Define \(\mathcal P^{\mathrm{pc}1,\mathrm{fin}}\) to consist of continuous, finite-schedule admissible pose paths that are \(C^1\) on finitely many closed subintervals, have finite one-sided velocity limits at each corner, and satisfy the point/segment laws on each open mode interval. At a tie-corner, require each one-sided velocity to satisfy the tie compatibility condition. Equip this enlarged set with uniform \(C^0\) topology.

### Theorem 6.6 — finite-corner extension

If \(\mathcal P^{\mathrm{pc}1,\mathrm{fin}}\) is nonempty, its path components are exactly two and are distinguished by relative orientation parity.

**Proof.** Fix any \(g\in\mathcal P^{\mathrm{pc}1,\mathrm{fin}}\). Let \(K\) be the finite set consisting of all velocity-corner times, isolated tie times, and endpoints of positive-duration segment intervals. If \(K\ne\varnothing\), set
\[
w(t)=\prod_{a\in K}(t-a)^2,\qquad
c=\int_0^1w(u)\,du,\qquad
\phi(t)=c^{-1}\int_0^t w(u)\,du.
\]
If \(K=\varnothing\), take \(\phi(t)=t\). In either case \(\phi\) is a strictly increasing \(C^1\) endpoint-fixing homeomorphism and \(\phi'=0\) on \(K\).

The path \(g\circ\phi\) is globally \(C^1\). Away from \(K\), this follows from the ordinary chain rule. At \(a\in K\), the one-sided derivatives of \(g\) are bounded and have finite limits, while \(\phi'(a)=0\); hence both one-sided derivatives of \(g\circ\phi\) tend to zero. The derivative at \(a\) is zero by the Lipschitz estimate for \(g\) near the corner. Thus the derivative extends continuously across every corner.

On strict intervals, multiplying the original no-slip equation by \(\phi'\) preserves it. On segment intervals, the same scalar multiplication preserves the segment law. At each isolated tie or segment-interval endpoint, the new pose velocity is zero, which satisfies instantaneous tie compatibility. The schedule remains finite and both complete endpoints are unchanged.

The homotopy \(g\circ\phi_s\), where \(\phi_s=(1-s)\mathrm{id}+s\phi\), stays in the finite-piecewise-\(C^1\) class and is continuous in uniform \(C^0\). It joins \(g\) to a path in the original globally \(C^1\) path space. Every path in the enlarged space can therefore be moved into the original space. Two enlarged-space paths with equal parity can be moved into the original space and connected by Theorem IV; reversing the second regularization collar gives a homotopy between the original paths. Parity is invariant under any fixed-endpoint uniform homotopy. Theorem IV and its two-parity representation now give exactly two components. \(\square\)

This extension covers finitely many velocity corners with bounded one-sided velocities. It does not cover arbitrary discontinuous poses, impacts, or force-selected collision laws.

## 6. Infinite schedules and Zeno accumulation: regularization only

There is a useful one-path regularization fact, but it is not a classification theorem.

### Lemma 6.7 — flattening a closed nowhere-dense switch set

Suppose a continuous pose path is Lipschitz and is \(C^1\) off a closed nowhere-dense set \(K\subset[0,1]\), with a uniform bound \(M\) on its one-sided pose velocities. Suppose all mode switches, all isolated tie instants, all endpoints of positive-duration segment intervals, and all velocity corners lie in \(K\), and the point/segment laws hold on the complementary mode intervals. If \(K=\varnothing\), take \(\phi(t)=t\). Otherwise define
\[
w(t)=\operatorname{dist}(t,K)^2,\qquad
c=\int_0^1w(u)\,du>0,\qquad
\phi(t)=c^{-1}\int_0^t w(u)\,du.
\]
Then \(\phi\) is a strictly increasing \(C^1\) endpoint-fixing homeomorphism, \(\phi'=0\) on \(K\), and \(g\circ\phi\) is globally \(C^1\) with zero pose velocity on \(K\).

**Proof.** Since \(K\) is closed nowhere dense, every nonempty interval contains an open subinterval outside \(K\), so \(w\) has positive integral on every interval and \(\phi\) is strictly increasing. The derivative is \(\phi'=w/c\), continuous and zero on \(K\). Off \(K\), the chain rule applies. At \(a\in K\), Lipschitz continuity gives
\[
\frac{d(g\circ\phi)(t)}{dt}
\]
a limiting bound \(M\phi'(t)\to0\) as \(t\to a\); the derivative at \(a\) is zero, and the derivative extends continuously. The no-slip laws are preserved on each complementary mode interval by scalar multiplication, and the zero velocity at every isolated tie and segment-interval endpoint satisfies the instantaneous tie condition. \(\square\)

This includes bounded-velocity Zeno paths whose switch/corner closure is nowhere dense. It only regularizes an individual path. It does **not** connect arbitrary equal-parity infinite-schedule paths: the relative transversality/Morse step, finite-slice tie control, uniform parameter estimates, and exact schedule behavior in a two-parameter homotopy have not been proved for this class.

**Disposition:** infinite-switch/Zeno regularization is partially settled under the lemma's explicit hypotheses; component classification remains open.

## 7. Other convex bodies: conditional transfer criterion, no universal claim

The oloid-specific proof uses more than convexity. A transfer to another body would at least require a separately verified model with:

1. a finite support-mode stratification and a precisely defined admissible schedule;
2. a regular tie hypersurface, with nonvanishing tie defining differential on the relevant stratum;
3. a compatible instantaneous tangent condition making the active no-slip velocity continuous at ties;
4. a boundary tie-stopping lemma for the chosen regularity class;
5. relative transversality/Morse control of the tie function for a two-parameter orientation homotopy;
6. a translation-holonomy correction map whose image spans the full allowed endpoint-translation subspace, with a continuous local right inverse and a fixed-connector retrace collar;
7. an explicit computation of the orientation invariant and representation of every claimed invariant value.

If these hypotheses are proved for a particular body, the architecture of Gates 0–5 can be tested against that model. The present work has not verified this list for a second body. Convexity alone does not imply it: a tie set may be singular, support strata may have different dimensions, the admissible tangent rank may change, and the translation correction map may fail to be onto.

**Disposition:** no universal rolling-body theorem and no beyond-oloid classification is claimed.

## 8. Final Gate 6 disposition

| Sub-gate | Precise question | Disposition |
|---|---|---|
| 6.1 | Same admissible set, induced \(C^1\) topology | **PROVED — Theorem 6.2** |
| 6.2 | Same admissible set, induced \(W^{1,p}\), \(1\le p\le\infty\) | **PROVED — Theorem 6.3** |
| 6.3a | Pose-only Skorohod \(J_1\) | **PROVED equivalent to uniform \(C^0\)** |
| 6.3b | Mode-labelled hybrid \(J_1\) | **NOT TRANSFERRED — fold excursion obstruction** |
| 6.4 | Finite velocity corners, finite piecewise-\(C^1\) schedules | **PROVED — Theorem 6.6** |
| 6.5 | Infinite switches / Zeno | **PARTIAL — regularization Lemma 6.7; classification open** |
| 6.6 | Other convex rolling bodies | **CONDITIONAL CRITERIA GIVEN; no second body verified** |

### Gate 6 conclusion

Gate 6 is **completed as a bounded topology-and-regularity audit**. The exact two-component classification is now established not only in the original uniform-\(C^0\) topology, but also:

- in the induced \(C^1\) topology on the same finite-schedule globally \(C^1\) admissible set;
- in the induced \(W^{1,p}\) topology on that same set for every \(1\le p\le\infty\);
- in pose-only Skorohod \(J_1\), which is equivalent to uniform convergence on continuous pose paths;
- for the explicitly defined finite-corner piecewise-\(C^1\) enlargement with uniform \(C^0\) topology.

No claim is made for the mode-labelled hybrid \(J_1\) topology, merely-\(W^{1,p}\) trajectories, arbitrary infinite-switch/Zeno classes, or other convex bodies. These are separate research problems, not hidden assumptions in Theorem IV.

**Publication boundary:** Gate 6 completion does not certify novelty, priority, peer review, or submission readiness. Theorems I–IV retain their existing individual statements and scopes. Independent specialist review and final manuscript/PDF checks remain required.
