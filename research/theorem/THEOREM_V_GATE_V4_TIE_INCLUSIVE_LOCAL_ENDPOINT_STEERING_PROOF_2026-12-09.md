# Theorem V — Tie-inclusive local endpoint steering (Gate V4)

**Author:** Md Safarujjaman  
**Date:** 2026-12-09  
**Canonical branch:** Alpha  
**Disposition:** **V4 INTERNALLY PROVED; INDEPENDENT SPECIALIST REVIEW OPEN**, using V1, V3 and the canonical Theorem IV translation-lift result. V5 and V6 have separate proof records; no external specialist verification has yet been obtained.

## 1. Statement

Let \(M\) be the exact contact-pose manifold for the unit-radius oloid on the fixed plane, and let \(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}\) be the canonical finite-schedule globally \(C^1\) path class with instantaneous tie compatibility and uniform \(C^0\) topology.

There is an open neighbourhood \(D\subset M\times M\) of the diagonal and a continuous map
\[
\Sigma:D\longrightarrow\{\text{admissible paths}\}
\]
such that \(\Sigma(g,g')\) joins \(g\) to \(g'\), is paused at both endpoints, and \(\Sigma(g,g)\) is the constant path. This holds when either or both orientations lie on the tie surface.

The proof uses V1 (continuous polynomial tie-stopping), V3 (exact small horizontal translation loops at every orientation), and the already-proved Theorem IV Gate 3a continuous translation lift for jointly continuous tie-compatible orientation/velocity families.

## 2. Product tubular geometry around the tie surface

The tie surface \(S=F^{-1}(0)\subset SO(3)\) is a compact smooth embedded hypersurface, and \(dF\ne0\) on \(S\). Choose tubular coordinates
\[
\Psi:S\times(-\varepsilon,\varepsilon)\longrightarrow U,
\qquad F(\Psi(x,u))=u.
\]
Let \(N=\partial_u\) in these coordinates, so \(dF(N)=1\) on \(U\). Choose a smooth cutoff extension of \(N\) to all of \(SO(3)\), equal to \(\partial_u\) on a smaller tube \(U_0=\{|F|<\varepsilon/2\}\), and supported in \(U\).

Choose a Riemannian metric on \(SO(3)\) equal to the product metric \(g_S+du^2\) on \(U_0\), and extend it smoothly to all of \(SO(3)\). Compactness gives a positive uniform injectivity radius. For sufficiently close \(R,R'\), there is a unique short geodesic \(c_{R,R'}(\tau)\), depending smoothly on the endpoints, with constant speed \(d=d(R,R')\).

Choose \(0<a<\varepsilon/8\), put \(b=2a<\varepsilon/2\), and let \(U_a=\{|F|<a\}\), \(U_b=\{|F|<b\}\). Choose \(\delta>0\) below the injectivity radius and so small that \(\delta<a\), \(\delta/4<a/2\), \(C\delta<a/2\), and \(b+\delta/4<\varepsilon/2\), where \(C\) bounds the change of \(F\) under the extended normal flow per unit flow time. If the short geodesic \(c_{R,R'}\) meets \(U_a\), then it cannot exit \(U_b\): while it is in \(U_0\), the product metric has \(F=u\), so changing \(F\) from a value of absolute value below \(a\) to the boundary value \(b=2a\) requires length at least \(b-a=a\), greater than \(d<\delta\). Thus \(c([0,1])\subset U_b\subset U_0\). The normal-flow time is at most \(d/4\), and \(b+\delta/4<\varepsilon/2\) keeps the perturbed path in \(U_0\). Hence the product-geodesic \(u\)-coordinate is affine, \(N=\partial_u\), and the formula \(F(\gamma)=P\) below is exact. If \(c\) does not meet \(U_a\), then \(F(c(\tau))\) has one constant sign and absolute value at least \(a\). The linear interpolation \((1-\tau)f+\tau f'\) has that same sign and magnitude at least \(a\); its quadratic correction has size at most \(d/4<a/2\), so \(P\) has no zero. The extended normal-flow perturbation changes \(F\) by at most \(Cd<a/2\), so the perturbed path has no tie either. This gives the required uniform dichotomy without using the angular-metric Lipschitz constant for the product metric.

## 3. A tie-controlled orientation connector

Put
\[
f=F(R),\qquad f'=F(R'),\qquad d=d(R,R').
\]
For \(d>0\), define
\[
\gamma_{R,R'}(\tau)
=\operatorname{Fl}^{N}_{-d\tau(1-\tau)}
       \bigl(c_{R,R'}(\tau)\bigr).
\]
The flow is defined for all such pairs after shrinking \(\delta\), because its time has absolute value at most \(d/4\).

If the short geodesic enters \(U_a\), it lies in the product region, so \(F(c(\tau))=(1-\tau)f+\tau f'\), and the normal flow subtracts \(d\tau(1-\tau)\). Hence
\[
F(\gamma_{R,R'}(\tau))
=P_{R,R'}(\tau)
=(1-\tau)f+\tau f'-d\tau(1-\tau).
\]
If the geodesic stays away from \(U_a\), the perturbation is uniformly \(O(d)\), and the choice of \(\delta\) ensures that \(\gamma\) stays in one strict region. In this case \(P_{R,R'}\) has no zero either: its linear part stays a fixed distance from zero while the quadratic correction is at most \(d/4\).

For \(d>0\), \(P_{R,R'}\) is a nonzero polynomial of degree exactly two. Let \(\theta_P\) be the V1 inverse-integral time change and let \(\chi(t)=3t^2-2t^3\). Set
\[
\Gamma_{R,R'}(t)=
\gamma_{R,R'}\bigl(\theta_{P_{R,R'}}(\chi(t))\bigr).
\]
If \(d=0\), set \(\Gamma_{R,R'}\) to be the constant orientation path at \(R\).

For \(d>0\), the path \(\Gamma\) has at most two isolated tie times. At every such time its orientation velocity vanishes, because \(\theta'_P=0\) at every zero of \(P\). It is also paused at \(t=0,1\), because \(\chi'(0)=\chi'(1)=0\). Its finite schedule then consists of strict point intervals separated by at most two isolated tie instants. If \(d=0\), \(\Gamma\) is constant: it is a strict point-mode path when \(R\) is off the tie surface and a positive-duration segment-mode path when \(R\) lies on the tie surface. Both cases are admissible, and the constant path is paused at both endpoints.

## 4. Joint continuity of the orientation and velocity family

For \(d>0\), the coefficients of \(P_{R,R'}\) depend continuously on \((R,R')\), and \(P\) is never the zero polynomial. V1 gives continuous dependence of \(\theta_P\) and \(\theta'_P\) on the normalized coefficient vector and time.

As \(d\to0\), the short geodesic has speed \(d\), and the normal-flow correction has size and speed \(O(d)\). The normalized degree-two polynomial family lies in a compact coefficient sphere; the V1 estimates give a uniform bound on \(\theta'_P\). Consequently
\[
\sup_t d_{SO(3)}(\Gamma_{R,R'}(t),R)=O(d),\qquad
\sup_t\|\partial_t\Gamma_{R,R'}(t)\|=O(d).
\]
Thus \(\Gamma\) extends continuously at \(R=R'\) as the constant path, and its time derivative extends jointly continuously with value zero there. This also covers the case \(R=R'\in S\).

At a tie time the angular velocity is zero. Therefore the orientation/velocity family is tie-compatible in precisely the sense required by Theorem IV Gate 3a.

## 5. Lift to contact poses and correct the endpoint translation

Given \(g=(R,p)\) and \(g'=(R',p')\) sufficiently close, lift \(\Gamma_{R,R'}\) from \(p\). For \(d>0\), use the strict point no-slip equation on each strict interval and set \(\dot p=0\) at each isolated tie, where the angular velocity is already zero. If \(d=0\) and \(R\) lies on the tie surface, the constant orientation is lifted as the constant pose path, which is a positive-duration segment-mode path with zero twist; if \(d=0\) and \(R\) is strict, it is the constant point-mode pose path. In every case the resulting pose path \(\widetilde\Gamma(g,g')\) is globally \(C^1\), has exact contact, and is paused at both endpoints.

The translation lift depends continuously on \((g,g')\): the orientation/velocity family is jointly continuous and tie-compatible, so the canonical Theorem IV Gate 3a result applies. Denote its endpoint by
\[
\widetilde\Gamma(g,g')(1)=(R',p_{\mathrm{end}}).
\]
Since both \(p_{\mathrm{end}}\) and \(p'\) are contact translations at the same orientation \(R'\), their difference
\[
v=p'-p_{\mathrm{end}}
\]
is horizontal. It depends continuously on \((g,g')\).

There is a uniform bound
\[
\|v\|\le \|p'-p\|+C\,d(R,R'),
\]
because the orientation connector has length \(O(d)\) and the support points are uniformly bounded. Choose the neighbourhood \(D\) of the diagonal small enough that \((4\|v\|)^{1/3}\le\mu_0\), where \(\mu_0\) is the V3 steering constant.

Now define
\[
\Sigma(g,g')=
\widetilde\Gamma(g,g')*
L(R',v),
\]
where \(L(R',v)\) is the V3 loop, lifted from \((R',p_{\mathrm{end}})\). It ends at \((R',p')=g'\). Both pieces are paused at the join, so the concatenation is globally \(C^1\) and admissible. The first piece is paused at \(g\), and the second is paused at \(g'\).

If \(g=g'\), then \(d=0\), \(\Gamma\) is constant, \(p_{\mathrm{end}}=p\), \(v=0\), and V3 gives \(L(R,0)\) constant. Thus \(\Sigma(g,g)\) is exactly constant, not merely a shrinking retrace.

Continuity follows from the joint continuity of \(\widetilde\Gamma\), \(v\), and the V3 family \(L\). The two pieces are parametrized on fixed subintervals and are paused at the join, so their concatenation is continuous in the uniform \(C^0\) path topology.

## 6. Gate V4 disposition

**V4 is PROVED.** The construction includes:
- pairs with both endpoints on the tie surface;
- pairs with exactly one tie endpoint;
- pairs whose orientation connector has two interior tie crossings;
- a double tie root (the V1 time change stops there);
- the case \(R=R'\) with distinct nearby horizontal translations;
- exact complete contact-pose endpoints;
- a continuous local section shrinking to the constant path on the diagonal.

The local steering is for the same finite-schedule globally \(C^1\), instantaneous-tie-compatible path class as Theorem IV. It does not enlarge the admissible class.

## 7. Remaining dependencies

V5 and V6 are now proved in their controlling records: [V5 endpoint Serre fibration](THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md) and [V6 weak homotopy equivalence](THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md). The stronger Hurewicz-fibration assertion in the source draft is not claimed.
