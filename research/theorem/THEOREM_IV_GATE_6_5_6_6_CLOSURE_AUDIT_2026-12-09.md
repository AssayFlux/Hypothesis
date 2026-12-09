# Theorem IV — Gate 6.5 and 6.6 closure audit

**Date:** 2026-12-09  
**Author:** Md Safarujjaman  
**Canonical repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`  
**Purpose:** close the two requested Gate 6 sub-audits without promoting an unproved classification or an unverified second-body theorem.

## Executive disposition

- **Gate 6.5 (infinite switches / Zeno):** the nowhere-dense-set regularization is strengthened to a homotopy *inside a precisely defined infinite-schedule class*. It proves that every path in that class can be deformed to a globally (C^1) pose path while preserving its exact endpoints and mode-law validity. It does **not** make the schedule finite, and therefore does not place the endpoint in Theorem IV's finite-schedule path space. Equal-parity classification for infinite schedules remains **OPEN**.
- **Gate 6.6 (other convex bodies):** a rigorous obstruction is proved: convexity alone cannot transfer the oloid point/segment theorem or its proof architecture. A strictly convex body, such as a Euclidean ball, has a singleton exposed face in every nonzero direction and has no segment-contact stratum at all. The universal-transfer question is therefore **REFUTED as stated from convexity alone**. A positive transfer to a particular non-oloid body remains **OPEN until that body's support strata and all seven transfer obligations are verified**.

These are substantive closure results for the audit: they identify exactly what has been proved and rule out two invalid inferences. They do not enlarge Theorem IV.

## 1. Gate 6.5 — a precise infinite-schedule class

Let (Ksubset[0,1]) be closed and nowhere dense. Consider a continuous pose path (g=(R,p):[0,1]	o SE(3)) with the following properties:

1. (g) is Lipschitz in a fixed smooth metric on (SE(3)), with Lipschitz constant at most (M<infty).
2. (g) is (C^1) on every connected component of ([0,1]\setminus K), and its pose derivative is bounded there by (M).
3. Every mode switch, isolated tie, endpoint of a positive-duration segment interval, and velocity-corner time lies in (K). On each complementary open interval, one declared strict point mode or segment mode is active and its corresponding kinematic equations hold.
4. Exact contact holds at every time; complete endpoint poses are fixed.
5. At every tie time where the declared model requires an instantaneous tie condition, that condition is imposed whenever a classical pose derivative exists. At points of (K) where no derivative exists, no instantaneous-velocity condition is silently inferred; this is an explicit limitation of this enlarged class.

Call this the **bounded-velocity nowhere-dense-switch class**. This definition is deliberately not called the infinite-schedule extension of Theorem IV: it makes explicit the derivative issue at accumulation points.

### Lemma 6.7A — endpoint-fixed flattening

If (K\ne\varnothing), define
[
w(t)=\operatorname{dist}(t,K)^2,\qquad
c=\int_0^1w(u)\,du>0,\qquad
\phi(t)=c^{-1}\int_0^t w(u)\,du.
]
If (K=\varnothing), let (phi(t)=t). Then (phi) is a strictly increasing (C^1) endpoint-fixing homeomorphism, (phi'(t)=0) on (K), and (g\circ\phi) is globally (C^1), with derivative zero on (K).

**Proof.** The distance function to a closed set is continuous and 1-Lipschitz, so (w) is continuous. Since (K) is nowhere dense, every nonempty open interval contains a point outside (K), and hence a smaller interval on which (w>0). Thus the integral of (w) over every nonempty interval is positive; (phi) is strictly increasing. Also (phi(0)=0), (phi(1)=1), and (phi'=w/c), so (phi'=0) on (K).

Off (K), the chain rule gives ((g\circ\phi)'(t)=g'(\phi(t))\phi'(t)), wherever the image time is off (K). If (t_0\in K), then (phi(t_0)\in K), and the Lipschitz bound gives
[
\frac{d_{SE(3)}(g(\phi(t)),g(\phi(t_0)))}{|t-t_0|}
\le M\frac{|\phi(t)-\phi(t_0)|}{|t-t_0|}\longrightarrow M\phi'(t_0)=0.
]
Thus the derivative exists at (t_0) and is zero. On the complement, its norm is bounded by (M\phi'(t)), which tends to zero as (t\to K). Hence the derivative extends continuously by zero on (K). Exact endpoints are preserved because (phi) fixes 0 and 1. On each open mode interval, composition with an increasing time change multiplies both sides of the prescribed kinematic equations by the same scalar (phi'); the point- and segment-mode equations are therefore preserved. At flattened tie times the pose velocity is zero, so the instantaneous segment-compatibility equations hold wherever their geometric terms are defined. (square)

### Lemma 6.7B — the flattening is homotopic within the enlarged class

Set
[
\phi_s(t)=(1-s)t+s\phi(t),\qquad
H(s,t)=g(\phi_s(t)),\qquad 0\le s\le1.
]
Then (H) is a fixed-endpoint continuous homotopy in the bounded-velocity nowhere-dense-switch class, and (H(1,\cdot)=g\circ\phi) is globally (C^1).

**Proof.** For every (s), (phi_s) is a strictly increasing endpoint-fixing (C^1) homeomorphism because
[
\phi_s'(t)=(1-s)+s\phi'(t)>0
]
for (s<1), while (phi_1=phi) is strictly increasing by Lemma 6.7A. The transformed exceptional set (K_s=\phi_s^{-1}(K)) is closed and nowhere dense. The composition remains Lipschitz with a uniform bound because the derivatives (phi_s') are uniformly bounded. The mode intervals and their order are carried monotonically to their inverse images; no-slip equations are preserved by the chain rule on each such interval. The map ((s,t)\mapsto g(\phi_s(t))) is continuous on the compact square, and its endpoints are (g(0),g(1)) for every (s). At (s=1), Lemma 6.7A applies. (square)

### What this does and does not close

The homotopy preserves the infinite schedule's order and cardinality. It does not turn a countably infinite set of switches into a finite one. In particular, (g\circ\phi) is globally (C^1) but may still have infinitely many strict-mode intervals and infinitely many ties. It is therefore not necessarily an element of
[
\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1),
]
the finite-schedule space classified by Theorem IV.

Theorem IV's proof cannot be invoked at this point: its finite-schedule reduction, finite-slice tie control and parameterized tie-stopping arguments have not been established for arbitrary closed nowhere-dense switch sets. A two-parameter homotopy may also have parameter-dependent exceptional sets whose uniform control is not supplied by Lemmas 6.7A–B.

**Gate 6.5 status:** **PARTIALLY PROVED; classification OPEN.** The regularization and its within-class homotopy are proved under the explicit hypotheses above. No (mathbb Z_2) classification is claimed for infinite-schedule/Zeno paths.

## 2. Gate 6.6 — convexity alone does not transfer the theorem

### Proposition 6.8 — strict convexity eliminates nontrivial support segments

Let (B\subset\mathbb R^3) be a compact strictly convex body. For every nonzero (q\in\mathbb R^3), the exposed face
[
F_B(q)=\{x\in B:q\cdot x=\min_{y\in B}q\cdot y\}
]
contains exactly one point.

**Proof.** A linear functional attains its minimum on compact (B), so (F_B(q)) is nonempty. If it contained two distinct points (x\ne y), convexity would put the entire segment ([x,y]) in the supporting plane and in the boundary of (B). Every interior point of that segment would then be a boundary point. This contradicts strict convexity, which requires the open segment between any two distinct points of (B) to lie in the interior. Hence the exposed face is a singleton. (square)

A Euclidean ball is compact and strictly convex. It is therefore a concrete convex-body counterexample to the inference that **convexity by itself** supplies the oloid's point-or-segment support stratification. For a ball, there is no nontrivial segment-contact stratum, no tie discriminator separating two active point branches, and no segment direction (d(q)) of the kind used in Theorems I–IV. The oloid proof architecture cannot be transferred to every convex body on the basis of convexity alone.

This proposition does **not** say that a ball has no useful rolling theory, nor does it classify its own admissible path space. It only refutes the proposed universal transfer from convexity alone.

### Per-body transfer gate

A positive result for a particular other body (B) still requires a separate model and verification of all of the following:

1. **Support stratification:** explicit exposed-face types and a finite or otherwise controlled stratification over the relevant support directions.
2. **Tie geometry:** a well-defined tie set with regularity and degeneracy information; if a tie defining function is used, its differential must be checked on the relevant strata.
3. **Kinematic compatibility:** exact point- and higher-dimensional-face no-slip laws, including junction conditions and a continuous admissible tangent distribution.
4. **Tie stopping:** an endpoint-fixed time-change lemma valid for the body's actual tie strata and path regularity.
5. **Relative genericity:** a parameterized homotopy theorem controlling the tie preimage, including all singular events allowed by the model.
6. **Translation correction:** a holonomy/correction map whose image spans the required endpoint-translation subspace, with a continuous local right inverse and exact boundary collars.
7. **Invariant completeness:** identify the correct orientation or other invariant, prove its homotopy invariance, and construct representatives of every claimed value.

The oloid-specific formulas cannot be copied into this checklist as if they were universal. In particular, a body with polygonal faces, smooth strictly convex support, or several competing support branches can have different stratum dimensions and junction laws.

**Gate 6.6 status:** **UNIVERSAL TRANSFER FROM CONVEXITY ALONE REFUTED; PARTICULAR-BODY TRANSFER OPEN.** No second body has passed the seven-part audit, so no second-body classification is claimed.

## 3. Consequences for Theorem IV and publication

1. Theorem IV remains proved only for its declared finite-schedule, globally (C^1), prescribed-control oloid path space with uniform (C^0) topology.
2. Theorem 6.6's finite-corner extension and the same-set topology comparisons remain as previously recorded.
3. Lemmas 6.7A–B add a stronger regularization result for a bounded-velocity nowhere-dense-switch class, but do not classify its components.
4. Proposition 6.8 rules out a universal transfer based solely on convexity, but does not rule out a carefully selected second body with matching verified structure.
5. Neither Gate 6.5 nor the per-body positive transfer problem is a prerequisite for publishing Theorems I–IV at their existing scopes. Both are separate generalization programmes.

**Final audit result:** the two gates are now sharply resolved as far as the present hypotheses permit. Gate 6.5 has a proved regularization homotopy and an explicitly open classification problem. Gate 6.6 has a proved obstruction to universal convexity-based transfer and an explicitly open per-body transfer problem. Neither is to be labelled fully proved.
