# Theorem V — Initial adversarial audit of the model, tie-stopping, and rectangle steering

> **Supersession notice (9 December 2026):** This initial checkpoint recorded V3 as partial. That status is superseded by the complete [Gate V3 uniform small-translation steering proof](THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md). V3 is now PROVED. The calculations and V0–V2 dispositions below remain controlling.

**Author:** Md Safarujjaman  
**Date:** 2026-12-09  
**Canonical branch:** `Alpha`  
**Disposition:** V0 reconciled at normalized scale; V1 and V2 independently derived; V3 analytic rectangle core supported but full global steering lemma remains OPEN.

> This is an audit record, not a declaration that Theorem V is proved. The proof obligations below distinguish verified calculations from the remaining uniform and gluing arguments.

## 1. Scope and exact model reconciliation (V0)

The canonical Theorem IV path space is
`P^{fin,C1}_{hyb}(g_0,g_1)`: globally (C^1) pose paths, a finite partition into strict point intervals and segment intervals, the prescribed no-slip law on each open interval, instantaneous segment compatibility at every tie time (including isolated ties), exact complete (SE(3)) endpoints, and the uniform (C^0) topology. Positive-duration segment-flow intervals are included; infinite/Zeno schedules are excluded.

Claude's draft uses the same geometric body and kinematic laws after the following harmless normalizations:

1. (r=1): dilation of all body and translation coordinates by (1/r) identifies the radius-(r) contact-pose model with the unit-radius model. The angular/orientation paths and mode discriminator are unchanged.
2. (n=e_3): a fixed world rotation sends any unit plane normal to (e_3), conjugating the pose coordinates and preserving the no-slip equations.
3. The spatial convention (dot R=widehatomega R) agrees with the repository convention.
4. Claude's instantaneous tie equations are the repository's tie-junction equations after (d_r=rd) is specialized to (r=1).
5. A constant path at a tie pose is admissible: it is a segment-mode interval with (omega=0), (dot p=0), and (kappa=0).

Therefore V0 is **RECONCILED**, subject to carrying these normalization maps explicitly in any final theorem statement. No enlargement to merely piecewise-(C^1), infinite-schedule, or no-slip-and-no-spin paths is permitted.

## 2. V1 — inverse-integral tie-stopping lemma

Let (mathscr P) be the set of nonzero real polynomials of degree at most two on ([0,1]). For (Pinmathscr P), set
[
I(P)=int_0^1 |P(u)|^{-1/4},du,quad
A_P(x)=I(P)^{-1}int_0^x|P(u)|^{-1/4},du,quad
	heta_P=A_P^{-1}.
]
The construction is invariant under multiplication of (P) by a nonzero scalar. Normalize its coefficient vector to the unit sphere in (mathbb R^3).

### 2.1 Uniform integrability

On the normalized coefficient sphere, finite-dimensional norm equivalence gives a positive lower bound for (|P|_{L^infty[0,1]}). The degree-two Remez/sublevel estimate therefore gives constants (C,arepsilon_0>0), independent of (P), such that
[
|{u:|P(u)|learepsilon}|le Carepsilon^{1/2}
quad(0<arepsilon<arepsilon_0).
]
Since (3/8<1/2), the layer-cake estimate implies
[
sup_Pint_0^1|P(u)|^{-3/8},du<infty.
]
Thus (|P|^{-1/4}) is uniformly bounded in (L^{3/2}), hence uniformly integrable in (L^1).

If (P_j	o P) in coefficients, then (P_j	o P) uniformly and (|P_j|^{-1/4}	o|P|^{-1/4}) almost everywhere away from the at-most-two roots of the nonzero polynomial (P). Uniform integrability and Vitali's theorem yield
[
ig||P_j|^{-1/4}-|P|^{-1/4}ig|_{L^1}	o0.
]
Consequently (I(P_j)	o I(P)>0), and (A_{P_j}	o A_P) uniformly.

### 2.2 Inverse and derivative continuity

Each (A_P) is a strictly increasing continuous bijection of ([0,1]). Uniform convergence of (A_{P_j}) to the strictly increasing (A_P) implies uniform convergence of their inverses:
[
	heta_{P_j}	o	heta_Pquad	ext{uniformly}.
]
The inverse-function formula, first on intervals avoiding roots and then by continuity at roots, is
[
	heta'_P(t)=I(P),|P(	heta_P(t))|^{1/4}.
]
The right-hand side is continuous on ([0,1]), vanishes exactly at the preimages of the zeros of (P), and converges uniformly under (P_j	o P), because (I(P_j)	o I(P)), (	heta_{P_j}	o	heta_P), and (P_j	o P) uniformly. Hence ((P,t)mapsto(	heta_P(t),	heta'_P(t))) is continuous in the normalized coefficient parameter, including degree drops, double roots, and endpoint roots.

**V1 disposition:** the analytic lemma is proved, conditional only on writing the cited degree-two sublevel/Remez estimate in the final paper with a precise reference or a short self-contained proof. The result is scale-invariant in (P). A connector with (Pequiv0) must be treated as constant, never passed to this lemma.

## 3. V2 — exact rectangle displacement identity

Fix a strict base orientation (R_*) and a smooth tilt (R(a)=R_*exp(awidehat w)), with the entire tilt staying in the same strict support region. Let (b(q)) be the active support point and define the world contact point (X=p+Rb(q)).

On a strict point-mode path,
[
dot X=dot p+omega	imes Rb+R,Db(q)dot q=R,Db(q)dot q,
]
because (dot p=-omega	imes Rb). Let (W(a)) be the displacement of (X) during the first tilt from (0) to (a).

A spin (Z(delta)) about the world normal leaves (q=R^Tn), and hence (b(q)), unchanged, so it produces no change in (X). The reverse tilt after the spin is the spatially rotated reverse of the first tilt; its contact-point displacement is (-Z(delta)W(a)). The final inverse spin again leaves (X) fixed. The orientation returns to (R_*), so the initial and final body contact point (Rb(q)) agree. Therefore
[
Delta p=Delta X=(I-Z(delta))W(a).
]

**V2 disposition:** proved for a rectangle wholly contained in one strict support chart, with (Z(delta)) interpreted as the spatial rotation about (n). The strict-chart hypothesis is essential; this identity is not asserted across a tie.

## 4. V3 — exact leading-order rectangle map

Use the two rectangle widths
[
a_1=msigma-m^2ho,qquad a_2=msigma+m^2ho
]
and spins (+m), (-m). Identify the horizontal plane with an oriented Euclidean two-plane and let (J) be its positive quarter-turn, so (Z(m)=exp(mJ)), (J^2=-I). Write
[
W(a;R)=a,w_0(R)+O(a^2),qquad w_0(R)=partial_aW(0;R).
]
The total displacement is exactly
[
Phi=(I-Z(m))W(a_1;R)+(I-Z(-m))W(a_2;R).
]
Using
[
I-Z(m)=-mJ+	frac12m^2I+	frac16m^3J+O(m^4),
]
[
I-Z(-m)=mJ+	frac12m^2I-	frac16m^3J+O(m^4),
]
gives
[
Phi=m^3igl(2ho Jw_0+sigma w_0igr)+O(m^4).
]
The two leading columns (2Jw_0) and (w_0) are independent whenever (w_0
e0).

For side 1, (t_1=(-y,x,0)/A) is a smooth unit tangent on the compact closed region ({Deltale0}), since (A) has no zero there. With (w=t_1	imes q), the tilt (R_*exp(awidehat w)) satisfies (q'(0)=t_1), and
[
|w_0|=|Db_1(q)t_1|=1/Age1.
]
Similarly, on ({Deltage0}), (B>0), (t_2=(0,-z,y)/B) is smooth and (|w_0|=1/Bge1).

The closed side regions are compact, and the active branch used on each is smooth there. Thus all (a)-derivatives of (W(a;R)) needed for the expansion are uniformly bounded on the corresponding compact parameter set. The numerator (Phi) is smooth in ((m,ho,sigma,R)); its Taylor coefficients of orders (0,1,2) in (m) vanish identically. Taylor's integral remainder therefore defines a smooth quotient (G=Phi/m^3) through (m=0), with
[
G(ho,sigma,0,R)=2ho Jw_0(R)+sigma w_0(R).
]
The derivative in ((ho,sigma)) is uniformly invertible on each compact side region. At (m=0), the solution for a target (z) satisfies
[
|ho|le |z|/(2|w_0|),qquad |sigma|le |z|/|w_0|.
]
For (|z|le1/4), these bounds are at most (1/8) and (1/4), respectively. A quantitative compact-parameter implicit-function theorem therefore gives a common (m_0>0) and continuous solutions for all such targets, with parameters remaining strictly inside (for example) the unit square, after decreasing (m_0) if necessary.

**V3 analytic-core disposition:** the exact rectangle formula, cubic leading map, smooth divided extension, and compact-side uniform local IFT are supported by the derivation above. This is a substantial part of V3, but it is not yet the full all-orientation steering lemma.

## 5. Remaining V3 obligations — not closed

The following still require explicit proofs before HOM-31 can be promoted:

1. **Quantitative remainder/IFT statement:** state the compact-parameter quantitative IFT with constants and show its target disk remains (|z|le1/4) uniformly for (0le mle m_0).
2. **Strictness of each rectangle:** with (|a_i|le m), use the verified angular Lipschitz bound for (Delta) and the base margin (K m), (K>Lambda+1), to prove every tilt and reverse-tilt leg remains strict.
3. **Cutoff assembly:** verify the support-side cutoffs (h,g_1,g_2) at every transition, including parameters where the rectangle amplitude is zero but its connector/retrace remains nonconstant.
4. **Connector regularity:** prove the normal-flow connector is within the tubular neighbourhood, has exactly the claimed affine discriminator, and is globally (C^1) after the V1 time change.
5. **Continuity as (v	o0):** prove the complete loop (including connectors) converges uniformly to the constant loop; an (O(m)) pose estimate must include the normal-flow connector.
6. **Finite-schedule verification:** explicitly list the finite strict intervals and isolated stopped ties for the connector/rectangle concatenation, and prove all joins are (C^1) and paused.

Until these six items are written and checked, HOM-31 remains **OPEN — analytic core established, global construction unverified**.

## 6. Current gate disposition

| Gate | Disposition after this audit |
|---|---|
| V0 | RECONCILED (normalized model equals Theorem IV model) |
| V1 | PROVED (degree-two sublevel estimate to be cited or included) |
| V2 | PROVED on strict rectangles |
| V3 | PARTIAL: exact cubic steering core and uniform local IFT established; global cutoff/connector construction open |
| V4 | OPEN |
| V5 | OPEN |
| V6 | CONJECTURAL |
| V7 | NOT STARTED |

## 7. Prohibited inferences

- V1 and V2 do not prove V3.
- The leading cubic map does not by itself prove the all-orientation loop family.
- The analytic-core IFT does not prove the connector cutoff construction.
- No fibration, weak equivalence, nonemptiness for all endpoint pairs, or homotopy-group conclusion is established by this audit.
- Theorem IV remains unchanged at its previously proved scope.


## Superseding Gate V3 result

The former V3 partial disposition in §4–§7 is superseded by [THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md](THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md). The complete cutoff/connector family, strict-contact inequalities, exact translation, finite-schedule admissibility and continuity at zero have now been proved. HOM-31 is PROVED.
