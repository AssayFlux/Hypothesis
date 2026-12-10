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

## 5. Finite velocity corners: corrected proof

The former product-integral construction (w(t)=\prod_{a\in K}(t-a)^2), followed by its normalized cumulative integral, is withdrawn as a proof of corner flattening. It zeros the derivative at source times (a\in K), but a corner of (g\circ\phi) occurs at (\phi^{-1}(a)); in general (\phi^{-1}(K)\ne K).

The finite-corner result itself is valid with a different construction. Let (J=\{a_1,\ldots,a_m\}\subset(0,1)) be the finite set of corners, isolated ties and segment-interval endpoints, and set (a_0=0,a_{m+1}=1). On each ([a_i,a_{i+1}]), put
\[
F(u)=3u^2-2u^3,qquad
\phi(t)=a_i+(a_{i+1}-a_i)F\!\left(\frac{t-a_i}{a_{i+1}-a_i}\right).
\]
This defines a strictly increasing (C^1) endpoint-fixing homeomorphism which fixes every (a_i) and has (\phi'(a_i)=0). For a finite-piecewise-(C^1) admissible pose path with bounded one-sided velocities, (g\circ\phi) is globally (C^1): at each (a_i), the one-sided derivatives tend to zero, and the derivative at (a_i) is zero by the local Lipschitz estimate. Because the map fixes every schedule junction and is increasing, each mode interval maps to itself; the homogeneous no-slip equations are preserved by the scalar time change, and zero twist at a tie is segment-compatible.

The homotopy (\phi_s=(1-s)\mathrm{id}+s\phi) fixes all partition points and remains within the finite-corner class. Thus every finite-corner path is homotopic, with complete endpoints fixed, to a path in the original globally (C^1) finite-schedule class. Theorem IV then gives exactly two components in this finite-corner enlargement whenever it is nonempty.

**Corrected status:** **PROVED — finite-corner extension**, using the piecewise-cubic map above. The previous product-integral proof is withdrawn.

## 6. Infinite schedules and Zeno accumulation: former lemma withdrawn

The former Lemma 6.7 proposed (w(t)=\operatorname{dist}(t,K)^2) and concluded that (g\circ\phi) is globally (C^1). This is not valid in general. For (g\circ\phi), the exceptional times are (\phi^{-1}(K)), so the necessary flattening condition is (\phi'=0) on (\phi^{-1}(K)), not merely on (K).

For an explicit one-corner failure, take (K=\{1/3\}), (w(t)=(t-1/3)^2), and normalize its cumulative integral. The resulting map has (\phi(1/3)=1/9\ne1/3). Hence (t_0=\phi^{-1}(1/3)\ne1/3) and (\phi'(t_0)>0). The Lipschitz path (g(t)=|t-1/3|) therefore retains a corner after composition, at (t_0).

There is also a general obstruction for positive-measure exceptional sets. If (K\subset[0,1]) has positive Lebesgue measure and an increasing (C^1) homeomorphism satisfied (\phi'=0) on (E=\phi^{-1}(K)), the one-dimensional area formula would give
\[
|K|=|\phi(E)|=\int_E\phi'(t)\,dt=0,
\]
a contradiction. Closed nowhere-dense sets can have positive measure, so the former hypothesis “closed nowhere dense” is not enough for that strategy.

**Corrected disposition:** **OPEN.** The earlier Lemma 6.7 is withdrawn. Infinite-switch/Zeno regularization and equal-parity component classification are not established. This does not prove that classification is false; it proves that the recorded flattening argument does not establish it. See [the corrected Gate 6.5–6.6 audit](THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).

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
| 6.3b | Mode-labelled hybrid \(J_1\) | **PARTIALLY CLOSED BY THEOREM VI — itinerary invariant proved; full classification not transferred** |
| 6.4 | Finite velocity corners, finite piecewise-\(C^1\) schedules | **PROVED — Theorem 6.6** |
| 6.5 | Infinite switches / Zeno | **OPEN — former Lemma 6.7 withdrawn; preimage defect** |
| 6.6 | Other convex rolling bodies | **Convexity-alone transfer refuted; per-body transfer open** |

### Gate 6 conclusion

Gate 6 is **completed as a bounded topology-and-regularity audit**. The exact two-component classification is now established not only in the original uniform-\(C^0\) topology, but also:

- in the induced \(C^1\) topology on the same finite-schedule globally \(C^1\) admissible set;
- in the induced \(W^{1,p}\) topology on that same set for every \(1\le p\le\infty\);
- in pose-only Skorohod \(J_1\), which is equivalent to uniform convergence on continuous pose paths;
- for the explicitly defined finite-corner piecewise-\(C^1\) enlargement with uniform \(C^0\) topology.

No claim is made for the mode-labelled hybrid \(J_1\) topology, merely-\(W^{1,p}\) trajectories, arbitrary infinite-switch/Zeno classes, or other convex bodies. These are separate research problems, not hidden assumptions in Theorem IV.

**Publication boundary:** Gate 6 completion does not certify novelty, priority, peer review, or submission readiness. Theorems I–IV retain their existing individual statements and scopes. Independent specialist review and final manuscript/PDF checks remain required.


## Correction notice — 9 December 2026

The detailed correction in [THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md](THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md) is controlling wherever an earlier paragraph in this audit conflicts with it. The finite-corner conclusion survives with a piecewise-cubic time change fixing each exceptional time. The former infinite-switch Lemma 6.7 is withdrawn because it does not flatten the preimage of the exceptional set. Gate 6.5 is open; convexity-alone transfer in Gate 6.6 is refuted, while a positive per-body transfer remains open.


## Theorem VI follow-up — 9 December 2026

The former Proposition 6.5 fold-excursion obstruction is now strengthened by Theorem VI. The synchronized hybrid J1 convergence criterion forces eventual exact agreement of the reduced finite mode itinerary; hence itinerary is locally constant and invariant under every continuous hybrid-J1 homotopy. The theorem also gives a dwell-time compactness criterion and a shrinking-pulse noncompactness example. This closes the topological mechanism behind the fold obstruction, but **does not** classify the components inside each fixed itinerary stratum or transfer Theorem IV's parity classification to hybrid J1. The exact proof and hypotheses are in [THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md](THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md).


Theorem VI now supplies the finite-switch synchronized hybrid-J1 result described in [THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md](THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md). The full component classification in this topology remains open.
