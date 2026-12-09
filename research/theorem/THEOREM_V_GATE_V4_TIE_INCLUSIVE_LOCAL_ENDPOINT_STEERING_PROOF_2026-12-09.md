# Theorem V — Tie-inclusive local endpoint steering (Gate V4)

**Author:** Md Safarujjaman  
**Date:** 2026-12-09  
**Canonical branch:** `Alpha`  
**Disposition:** **V4 PROVED**, using V1 and V3 and the canonical Theorem IV translation-lift result. V5 (Hurewicz fibration) and V6 (weak equivalence) remain open.

## 1. Statement

Let (M) be the exact contact-pose manifold for the unit-radius oloid on the fixed plane, and let (mathcal P^{mathrm{fin},C^1}_{mathrm{hyb}}) be the canonical finite-schedule globally (C^1) path class with instantaneous tie compatibility and uniform (C^0) topology.

There is an open neighbourhood (Dsubset M	imes M) of the diagonal and a continuous map
[
Sigma:Dlongrightarrow {	ext{admissible paths}}
]
such that (Sigma(g,g')) joins (g) to (g'), is paused at both endpoints, and (Sigma(g,g)) is the constant path. This holds when either or both orientations lie on the tie surface.

The proof uses V1 (continuous polynomial tie-stopping), V3 (exact small horizontal translation loops at every orientation), and the already-proved Theorem IV Gate 3a continuous translation lift for jointly continuous tie-compatible orientation/velocity families.

## 2. Product tubular geometry around the tie surface

The tie surface (S=F^{-1}(0)subset SO(3)) is a compact smooth embedded hypersurface, and (dF
e0) on (S). Choose a tubular neighbourhood
[
Psi:S	imes(-arepsilon,arepsilon)longrightarrow U,
qquad F(Psi(x,u))=u.
]
Let (N=partial_u) in these coordinates, so (dF(N)=1) on (U). Choose a smooth cutoff extension of (N) to all of (SO(3)), equal to (partial_u) on a smaller tube (U_0={|F|<arepsilon/2}), and supported in (U).

Choose a Riemannian metric on (SO(3)) equal to the product metric (g_S+du^2) on (U_0), and extend it smoothly to all of (SO(3)). Compactness gives a positive uniform injectivity radius. For sufficiently close (R,R'), there is a unique short geodesic (c_{R,R'}(	au)), depending smoothly on the endpoints, with constant speed (d=d(R,R')).

Choose a uniform (delta>0) small enough that:
- if (c_{R,R'}) meets a still smaller tube around (S), then both endpoints and the entire geodesic lie in (U_0), where the metric is product and (N=partial_u);
- otherwise (c_{R,R'}) stays a fixed positive distance from (S), and the (N)-flow perturbation of size at most (C d) cannot reach (S).

This dichotomy follows from compactness, the tubular coordinates, and the uniform short-geodesic radius. Shrink (delta) further whenever required below.

## 3. A tie-controlled orientation connector

Put
[
f=F(R),qquad f'=F(R'),qquad d=d(R,R').
]
For (d>0), define
[
gamma_{R,R'}(	au)
=operatorname{Fl}^{N}_{-d	au(1-	au)}
       igl(c_{R,R'}(	au)igr).
]
The flow is defined for all such pairs after shrinking (delta), because its time has absolute value at most (d/4).

If the short geodesic enters the smaller tie tube, it lies in the product region, so (F(c(	au))=(1-	au)f+	au f'), and the normal flow subtracts (d	au(1-	au)). Hence
[
F(gamma_{R,R'}(	au))
=P_{R,R'}(	au)
=(1-	au)f+	au f'-d	au(1-	au).
]
If the geodesic stays away from the tie tube, the perturbation is uniformly (O(d)), and the choice of (delta) ensures that (gamma) also stays in one strict region. In this case (P_{R,R'}) has no zero either: its linear part stays a fixed distance from zero while the quadratic correction is at most (d/4).

For (d>0), (P_{R,R'}) is a nonzero polynomial of degree exactly two. Let (	heta_P) be the V1 inverse-integral time change and let (chi(t)=3t^2-2t^3). Set
[
Gamma_{R,R'}(t)=
gamma_{R,R'}igl(	heta_{P_{R,R'}}(chi(t))igr).
]
If (d=0), set (Gamma_{R,R'}) to be the constant orientation path at (R).

The path (Gamma) has at most two tie times. At every such time its orientation velocity vanishes, because (	heta'_P=0) at every zero of (P). It is also paused at (t=0,1), because (chi'(0)=chi'(1)=0). Its finite schedule consists only of strict point intervals separated by at most two isolated tie instants; no positive-duration segment interval is required.

## 4. Joint continuity of the orientation and velocity family

For (d>0), the coefficients of (P_{R,R'}) depend continuously on ((R,R')), and (P) is never the zero polynomial. V1 gives continuous dependence of (	heta_P) and (	heta'_P) on the normalized coefficient vector and time.

As (d	o0), the short geodesic has speed (d), and the normal-flow correction has size and speed (O(d)). The normalized degree-two polynomial family lies in a compact coefficient sphere; the V1 estimates give a uniform bound on (	heta'_P). Consequently
[
sup_t d_{SO(3)}(Gamma_{R,R'}(t),R)=O(d),qquad
sup_t|partial_tGamma_{R,R'}(t)|=O(d).
]
Thus (Gamma) extends continuously at (R=R') as the constant path, and its time derivative extends jointly continuously with value zero there. This also covers the case (R=R'in S).

At a tie time the angular velocity is zero. Therefore the orientation/velocity family is tie-compatible in precisely the sense required by Theorem IV Gate 3a.

## 5. Lift to contact poses and correct the endpoint translation

Given (g=(R,p)) and (g'=(R',p')) sufficiently close, lift (Gamma_{R,R'}) from (p) using the strict point no-slip equation on each strict interval. At each isolated tie the angular velocity is zero, so set (dot p=0) there. The resulting pose path (widetildeGamma(g,g')) is globally (C^1), has exact contact, and is paused at both endpoints.

The translation lift depends continuously on ((g,g')): the orientation/velocity family is jointly continuous and tie-compatible, so the canonical Theorem IV Gate 3a result applies. Denote its endpoint by
[
widetildeGamma(g,g')(1)=(R',p_{mathrm{end}}).
]
Since both (p_{mathrm{end}}) and (p') are contact translations at the same orientation (R'), their difference
[
v=p'-p_{mathrm{end}}
]
is horizontal. It depends continuously on ((g,g')).

There is a uniform bound
[
|v|le |p'-p|+C,d(R,R'),
]
because the orientation connector has length (O(d)) and the support points are uniformly bounded. Choose the neighbourhood (D) of the diagonal small enough that ((4|v|)^{1/3}lemu_0), where (mu_0) is the V3 steering constant.

Now define
[
Sigma(g,g')=
widetildeGamma(g,g')*
L(R',v),
]
where (L(R',v)) is the V3 loop, lifted from ((R',p_{mathrm{end}})). It ends at ((R',p')=g'). Both pieces are paused at the join, so the concatenation is globally (C^1) and admissible. The first piece is paused at (g), and the second is paused at (g').

If (g=g'), then (d=0), (Gamma) is constant, (p_{mathrm{end}}=p), (v=0), and V3 gives (L(R,0)) constant. Thus (Sigma(g,g)) is exactly constant, not merely a shrinking retrace.

Continuity follows from the joint continuity of (widetildeGamma), (v), and the V3 family (L). The two pieces are parametrized on fixed subintervals and are paused at the join, so their concatenation is continuous in the uniform (C^0) path topology.

## 6. Gate V4 disposition

**V4 is PROVED.** The construction includes:
- pairs with both endpoints on the tie surface;
- pairs with exactly one tie endpoint;
- pairs whose orientation connector has two interior tie crossings;
- a double tie root (the V1 time change stops there);
- the case (R=R') with distinct nearby horizontal translations;
- exact complete contact-pose endpoints;
- a continuous local section shrinking to the constant path on the diagonal.

The local steering is for the same finite-schedule globally (C^1), instantaneous-tie-compatible path class as Theorem IV. It does not enlarge the admissible class.

## 7. Remaining dependencies

V4 does not by itself prove the Hurewicz fibration. Gate V5 must still verify the local-to-global homotopy lifting theorem in the required generality and check the explicit lifting construction for arbitrary parameter spaces. Gate V6 then compares the endpoint fibrations and their fibres. Until V5 and V6 are complete, the main weak-homotopy-equivalence conjecture remains unproved.
