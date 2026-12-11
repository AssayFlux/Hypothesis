# Theorem IV — Gate 6.5 and 6.6 closure audit

**Date:** 2026-12-09  
**Author:** Md Safarujjaman  
**Canonical repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`

## Executive disposition

- **Gate 6.5 (infinite switches / Zeno): OPEN.** The earlier nowhere-dense-set flattening lemma is invalid as stated: it zeros the derivative on the original switch set, whereas the nonsmooth times of (g\circ\phi) occur at the preimage of that set. A counterexample and a positive-measure obstruction are given below. No infinite-schedule classification is claimed.
- **Finite-corner correction (formerly Gate 6.4): PROVED with a corrected construction.** A piecewise cubic time change fixes every member of the finite corner/tie set and has zero derivative at those exact times. This repairs the finite-corner extension; the former product-integral formula is withdrawn.
- **Gate 6.6: convexity-alone transfer REFUTED.** Strictly convex bodies (for example, a ball) have only singleton exposed faces, so convexity alone does not provide the oloid's point/segment support stratification. Transfer to any particular second body remains open pending a full model-specific audit.

This record corrects the earlier proof defect instead of preserving an invalid lemma.

## 1. The time-change preimage condition

Let (g) be continuous and (C^1) away from a closed exceptional set (K\subset[0,1]), and let (phi) be an increasing (C^1) homeomorphism. The possible nonsmooth times of (g\circ\phi) occur in
\[
K_\phi=\phi^{-1}(K),
\]
not in (K) itself. To force zero derivative at every such time, the relevant condition is
\[
\phi'(t)=0\quad\text{for }t\in\phi^{-1}(K).
\]
It is not enough to prove (\phi'=0) on (K), unless one has separately proved (\phi^{-1}(K)=K).

### Counterexample to the former integral-distance formula

Take (K=\{a\}) with (a=1/3), and define the previously proposed formula
\[
w(t)=(t-a)^2,\quad
c=\int_0^1w(u)\,du=1/9,\quad
\phi(t)=c^{-1}\int_0^t w(u)\,du.
\]
Then
\[
\phi(a)=\frac{1}{9}\ne a.
\]
Consequently the unique (t_0=\phi^{-1}(a)) is not (a), and (\phi'(t_0)>0). Let (g(t)=|t-a|), viewed as a scalar coordinate of a pose path in a local chart. It is Lipschitz and (C^1) off (K), but (g\circ\phi=|\phi(t)-a|) has a corner at (t_0), because (\phi'(t_0)>0). Thus the former formula does not generally regularize even a single corner. It cannot support the previous finite- or infinite-set conclusions.

## 2. Correct finite-corner result

Let (J=\{a_1,\ldots,a_m\}\subset(0,1)) be the finite set of all velocity corners, isolated ties and segment-interval endpoints, listed in increasing order. Put (a_0=0), (a_{m+1}=1). On each interval ([a_i,a_{i+1}]), define
\[
F(u)=3u^2-2u^3,\qquad
\phi(t)=a_i+(a_{i+1}-a_i)
F\!\left(\frac{t-a_i}{a_{i+1}-a_i}\right).
\]
Then (phi(a_i)=a_i) for every partition point, (phi) is strictly increasing, and its one-sided derivatives agree and equal zero at every (a_i). Hence (phi\in C^1([0,1])), fixes both endpoints and every exceptional time, and
\[
\phi'(a_i)=0.
\]

### Theorem 6.6A — finite-corner flattening

Suppose (g:[0,1]\to SE(3)) is continuous, is (C^1) on each of finitely many closed subintervals, and has bounded one-sided pose velocities at every corner in (J). Assume the point/segment kinematic equations hold on their respective mode intervals, and the tie compatibility rule holds at every tie. Then (g\circ\phi) is globally (C^1), preserves the exact complete endpoints and satisfies the same mode laws and tie rules.

**Proof.** Away from (J), ordinary composition applies. At (a_i\in J), the map (phi) fixes (a_i) and has derivative zero there. On either side, the chain rule gives ((g\circ\phi)'=g'(\phi(t))\phi'(t)), whose norm tends to zero because the one-sided derivatives of (g) are bounded and (phi'(t)\to0). The derivative at (a_i) is zero by the local Lipschitz estimate, so it extends continuously. Since (phi) is increasing and fixes each mode junction, it maps every mode interval to itself. The prescribed no-slip equations are homogeneous in the time derivative and are preserved by multiplication by (phi'). At each tie the new pose velocity is zero, hence segment-compatible. Complete endpoints are fixed. (square)

The homotopy
\[
\phi_s=(1-s)\operatorname{id}+s\phi,\qquad
H(s,t)=g(\phi_s(t))
\]
is continuous in uniform (C^0), fixes every partition point and stays in the finite-corner admissible class. For (s<1), (\phi_s'>0); at (s=1), the flattened path is globally (C^1). Thus the finite-corner path can be moved into the original finite-schedule globally (C^1) class. Combining this with Theorem IV proves exactly two components for the explicitly defined finite-corner enlargement, whenever nonempty.

**Corrected disposition:** finite-corner extension **PROVED** by this piecewise-cubic construction. The previous product-integral formula (w(t)=\prod_{a\in J}(t-a)^2) is withdrawn as a proof of this result because it need not map each exceptional time to itself.

## 3. Gate 6.5 — why the arbitrary nowhere-dense claim remains open

The same correction is substantially harder for infinite (K). A time change must satisfy (\phi^{-1}(K)=K_\phi) and have derivative zero on (K_\phi). The formula (w(t)=\operatorname{dist}(t,K)^2) only ensures (\phi'=0) on (K); it does not ensure zero derivative on (\phi^{-1}(K)).

There is also a genuine obstruction to this strategy for some closed nowhere-dense sets.

### Proposition 6.7 — positive-measure obstruction

Let (K\subset[0,1]) be a closed set of positive Lebesgue measure. There is no increasing (C^1) homeomorphism (phi) satisfying
\[
\phi'(t)=0\quad\text{for every }t\in\phi^{-1}(K).
\]

**Proof.** Put (E=\phi^{-1}(K)). Since (phi(E)=K), the one-dimensional area formula for the monotone absolutely continuous map (phi) gives
\[
|K|=|\phi(E)|=\int_E\phi'(t)\,dt=0,
\]
contradicting (|K|>0). (square)

Closed nowhere-dense sets can have positive measure (fat Cantor sets), so no theorem based only on “closed and nowhere dense” can use this zero-derivative time-change strategy for all such sets.

This does not prove that every infinite-schedule classification is false. It proves that the earlier universal flattening argument is invalid and that a different construction or stronger hypotheses are required. Even for measure-zero Cantor switch sets, no suitable endpoint-fixed admissible homotopy and no parameterized tie-control theorem have yet been established.

**Gate 6.5 disposition:** **OPEN.** The earlier Lemma 6.7 is withdrawn. Infinite-switch/Zeno regularization and equal-parity component classification are not proved by the present record.

## 4. Gate 6.6 — convexity alone does not transfer the theorem

### Proposition 6.8 — strict convexity forces singleton exposed faces

Let (B\subset\mathbb R^3) be compact and strictly convex. For every nonzero (q\in\mathbb R^3), its exposed face
\[
F_B(q)=\{x\in B:q\cdot x=\min_{y\in B}q\cdot y\}
\]
is a singleton.

**Proof.** Compactness gives a minimizer. If two distinct minimizers existed, their joining segment would lie in the supporting plane and hence in the boundary. Strict convexity requires the open segment between distinct points of (B) to lie in the interior, a contradiction. (square)

A Euclidean ball is a compact strictly convex body. It has no nontrivial segment exposed face, no two-branch tie discriminator of the oloid type, and no segment-contact stratum of the type used in Theorems I–IV. Therefore convexity alone is insufficient to transfer the oloid support-face theorem or its hybrid path-classification proof architecture.

This is not a classification of rolling a ball, nor a claim that no other body can support an analogous theorem. A positive result for a particular body still requires separate verification of:

1. its support-face stratification;
2. regularity and degeneracy of all tie strata;
3. exact point- and higher-dimensional-face kinematic laws and junction compatibility;
4. an endpoint-fixed tie-stopping construction;
5. relative genericity for parameterized homotopies;
6. a translation-holonomy correction map with a continuous local right inverse and exact boundary collars;
7. the correct homotopy invariant and representatives of all claimed invariant values.

**Gate 6.6 disposition:** universal transfer from convexity alone **REFUTED**; transfer to any particular second body **OPEN**. No second-body theorem is claimed.

## 5. Corrected Gate 6 table

| Sub-gate | Correct disposition |
|---|---|
| 6.1 same-set induced (C^1) topology | Proved, subject to its stated proof audit |
| 6.2 same-set induced (W^{1,p}) topology | Proved, same underlying finite-schedule set only |
| 6.3a pose-only (J_1) | Proved equivalent to uniform topology on continuous pose paths |
| 6.3b mode-labelled hybrid (J_1) | Not transferred; fold-excursion obstruction |
| 6.4 finite corners | **Proved by Theorem 6.6A; earlier product-integral proof withdrawn** |
| 6.5 infinite switches / Zeno | **Open; former Lemma 6.7 withdrawn** |
| 6.6 other convex bodies | **Convexity-alone transfer refuted; per-body transfer open** |

## 6. Publication boundary

Theorem IV remains proved only for its declared finite-schedule, globally (C^1), prescribed-control oloid path space with uniform (C^0) topology. The corrected finite-corner extension is a separate proved enlargement. No infinite-schedule classification and no second-body classification is asserted. These open generalizations do not, by themselves, invalidate Theorems I–IV at their existing scopes, but the manuscript and status board must use the corrected Gate 6 record and must not cite the withdrawn flattening arguments.
