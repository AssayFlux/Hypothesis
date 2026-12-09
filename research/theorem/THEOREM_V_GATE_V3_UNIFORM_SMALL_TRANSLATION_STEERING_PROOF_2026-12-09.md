# Theorem V — Uniform small-translation steering (Gate V3)

**Author:** Md Safarujjaman  
**Date:** 2026-12-09  
**Canonical branch:** `Alpha`  
**Disposition:** **V3 PROVED for the stated finite-schedule globally (C^1) model**, subject to the explicit quantitative-I​​FT argument and connector construction below being retained in the final manuscript. This closes only the small-loop steering gate; V4–V6 remain open.

## 1. Statement

Let (F:SO(3)	omathbb R) be the unit-radius oloid discriminator
[
F(R)=sqrt{y^2+z^2}-sqrt{x^2+y^2}-y,qquad R^T e_3=(x,y,z).
]
Let (S=F^{-1}(0)) be the tie surface. There exist (mu_0>0) and a continuous family
[
L(R,v)inmathcal P^{mathrm{fin},C^1}_{mathrm{hyb}}((R,p),(R,p+v))
]
for every (Rin SO(3)) and every horizontal vector (vin e_3^perp) with
[
mu=(4|v|)^{1/3}lemu_0,
]
such that each path is a loop in orientation (initial and final orientation (R)), starts and ends paused, has total translation exactly (v), and (L(R,0)) is the constant path. The family is continuous in the uniform (C^0) topology in ((R,v)).

Here “loop” refers to the orientation; the complete contact pose ends at horizontal translate (p+v). The result is independent of the initial horizontal position (p), by translation equivariance.

## 2. Strict-side rectangle map

Let (mathcal K_1={Fle0}), (mathcal K_2={Fge0}). These are compact. On (mathcal K_1), (A=sqrt{x^2+y^2}) has a positive lower bound: (A=0) forces (q=(0,0,pm1)), where (F=1>0). On (mathcal K_2), (B=sqrt{y^2+z^2}) has a positive lower bound: (B=0) forces (q=(pm1,0,0)), where (F=-1<0).

For side 1 set (t_1=(-y,x,0)/A), (w_1=t_1	imes q); for side 2 set (t_2=(0,-z,y)/B), (w_2=t_2	imes q). The tilt (R(a)=R_*exp(awidehat w_i)) has (q'(0)=t_i), and its spatial axis (R_*w_i) is horizontal. The first-tilt contact-point derivative is
[
w_0=R_*Db_i(q)t_i,qquad
|w_0|=egin{cases}1/A,&i=1,\1/B,&i=2,end{cases}
]
so (|w_0|ge1). The active branch (b_i), the tilt axis and the displacement (W(a;R_*)) are smooth on the corresponding compact side region, with uniform derivative bounds for sufficiently small (|a|).

For a signed tilt (a) and spin (delta), the strict rectangle has exact translation
[
(I-Z(delta))W(a;R_*),
]
where (Z) is spatial rotation about (e_3). This follows from (dot X=Rdot b) for (X=p+Rb), the invariance of (q) during spin, and spatial equivariance of the reversed tilt.

For two rectangles with spins (+m,-m) and widths
[
a_1=msigma-m^2ho,qquad a_2=msigma+m^2ho,
]
the exact total displacement is
[
Phi(m,ho,sigma,R_*)=(I-Z(m))W(a_1;R_*)+(I-Z(-m))W(a_2;R_*).
]
With (J) the positive quarter-turn in the horizontal plane,
[
Phi=m^3(2ho Jw_0+sigma w_0)+O(m^4).
]
The terms of order (m^0,m^1,m^2) vanish identically for all ((ho,sigma,R_*)). Since (Phi) is smooth, Taylor's integral remainder gives a smooth extension
[
G=Phi/m^3
]
through (m=0), with (G(0,ho,sigma,R_*)=2ho Jw_0+sigma w_0).

## 3. Uniform quantitative implicit-function theorem

At (m=0), the derivative in ((ho,sigma)) has columns (2Jw_0,w_0), and its inverse has operator norm at most (1), uniformly over either compact side region. For a target (z) with (|z|le1/4), the unique linear solution ((ho_0,sigma_0)) satisfies
[
|ho_0|le1/8,qquad |sigma_0|le1/4.
]

Uniform smoothness on the compact side regions implies that, for sufficiently small common (m_0>0), the derivative (D_{(ho,sigma)}G(m,cdot,R_*)) is uniformly close to its value at (m=0) on a fixed parameter ball. More explicitly, choose (m_0) so that
[
sup_{R_*,,|(ho,sigma)|le1/2,,0le mle m_0}
|D G(m,ho,sigma,R_*)-D G(0,0,0,R_*)|<1/4
]
and the corresponding zeroth-order Taylor error is small enough that the contraction map
[
T(x)=x-L_{R_*}^{-1}(G(m,x,R_*)-z),qquad
L_{R_*}=D_xG(0,0,R_*),
]
maps the closed ball of radius (1/10) about (x_0=L_{R_*}^{-1}z) into itself. It is a contraction there. This yields a unique solution (x=(ho,sigma)), continuous in ((m,z,R_*)), with
[
|ho|<1/2,qquad |sigma|<1/2.
]
The constants are uniform over both compact side regions. Decrease (m_0le1/2) if needed. Then
[
|a_j|le m|sigma|+m^2|ho|<	frac34m<m.
]
This supplies the margin that is not implied by the weaker bounds (|ho|,|sigma|le1) written in the source draft. The source draft's inference “(|ho|,|sigma|le1), hence (|a_j|le m)” is not valid as written; the stronger uniform bound above repairs it.

For any nonzero target (u), set (m=(4|u|)^{1/3}) and (z=u/m^3), so (|z|=1/4). The solution gives (Phi=u) exactly, not just to leading order. At (u=0), define the rectangle to be constant.

## 4. Strictness of the rectangles

The discriminator is (3)-Lipschitz in angular distance:
[
|F(R)-F(R')|le3,d_{SO(3)}(R,R').
]
Indeed, each projected norm (A,B) is (1)-Lipschitz on (S^2), the coordinate (y) is (1)-Lipschitz, and (Rmapsto R^Te_3) is (1)-Lipschitz for the standard angular metric.

Take (K=5>3+1). If the side-1 rectangle is based at (F(R_*)le-Kmu), then each tilt or reverse-tilt leg changes (F) by at most (3|a_j|le3mle3mu); each spin leaves (F) unchanged. Hence throughout the rectangle
[
Fle-(K-3)mu<0.
]
The side-2 estimate is symmetric:
[
Fge(K-3)mu>0.
]
Thus every rectangle remains wholly in its strict point-contact chart.

## 5. Cutoff and connector construction

**Contact-height preservation.** On a strict point interval, write (h^-(q)=q\cdot b_i(q)). Since (b_i(q)) is the active support point, differentiation gives (d h^- = b_i\cdot dq). With (q=R^Te_3) and (dot R=\widehat\omega R),
[
\frac{d}{dt}\bigl(e_3\cdot p+h^-(q)\bigr)
=-e_3\cdot(\omega\times Rb_i)- (\omega\times e_3)\cdot Rb_i=0.
]
At each connector tie, the reparameterized angular velocity is zero, so the contact-height function remains constant through the tie as well. Thus the no-slip lift from a contact pose stays in the exact contact-pose manifold. Since the orientation closes, its final support height equals its initial support height; the net translation is horizontal.


Choose continuous cutoffs with the source draft's properties:
- (h(s)=1) for (sle1), (h(s)=0) for (sge2);
- (g_1(s)=1) for (sle2), (g_1(s)=0) for (sge3);
- (g_2(s)=0) for (sle0), (g_2(s)=1) for (sge1).

For (v
e0), put
[
f=F(R),quad s=f/mu,quadlambda_1=h(s),quadlambda_2=1-h(s),
]
[
e_1=f+g_1(s)(min(f,-Kmu)-f),qquad
e_2=f+g_2(s)(max(f,Kmu)-f).
]
If (lambda_1>0), then (s<2), hence (g_1=1) and (e_1=min(f,-Kmu)le-Kmu). If (lambda_2>0), then (s>1), hence (g_2=1) and (e_2=max(f,Kmu)ge Kmu).

Choose a smooth normal vector field (N) on a fixed tubular neighbourhood of (S), with (dF(N)=1). A connector is nonconstant only if its starting discriminator lies in an (O(mu)) band around zero:
- (e_1
e f) implies (-Kmu<f<3mu);
- (e_2
e f) implies (0<f<Kmu).
Thus, after choosing (mu_0) small enough, every nonconstant connector lies entirely in the fixed tubular neighbourhood. The flow connector from (F=f) to (F=e_i) has
[
F(gamma_i(	au))=(1-	au)f+	au e_i.
]
If (e_i=f), take it to be constant. Otherwise this is a nonzero linear polynomial (P_i(	au)); reparameterize it by (	au=	heta_{P_i}(chi(t))), (chi(t)=3t^2-2t^3). By V1 it is (C^1), paused at both ends, and has zero angular velocity at its (at most one) tie time. Retrace the exact connector after the rectangle. The connector and its retrace cancel their net translation exactly.

For side (i), the rectangle target is (u_i=lambda_i v), and its spin scale is
[
m_i=(4|u_i|)^{1/3}=mulambda_i^{1/3}lemu.
]
When (lambda_i>0), its base discriminator has the strict margin just proved. When (lambda_i=0), define its rectangle to be constant, even if its connector/retrace remains nonconstant. This last case is important: for example, (g_1) may still be positive after (lambda_1) has become zero, and (g_2) may be positive before (lambda_2) becomes positive. The connector/retrace is continuous there and has zero net translation; it must not be incorrectly discarded.

Define (L(R,v)) as connector 1, rectangle 1, connector 1 retraced, followed by connector 2, rectangle 2, connector 2 retraced. Every leg is endpoint-paused; apply (chi) to each smooth leg. All joins are therefore (C^1), and all tie instants have zero pose velocity, so the instantaneous segment-compatibility rule is satisfied. Each connector has at most one tie; each rectangle is strict. The schedule is finite.

The two connector/retrace pairs have zero net translation. The rectangles translate by (u_1) and (u_2), so the total translation is exactly
[
u_1+u_2=(lambda_1+lambda_2)v=v.
]

## 6. Continuity of the full family

For fixed (v
e0), the cutoffs, targets (e_i), normal-flow connectors and rectangle solutions depend continuously on ((R,v)). At a parameter where (lambda_idownarrow0), the rectangle widths and spin angles tend to zero because ((ho,sigma)) remain uniformly bounded; the connector/retrace is retained and varies continuously through that transition.

As (v	o0), (mu	o0). Every nonconstant connector has normal-flow length (O(mu)); every rectangle has total angular length (O(mu)). The support points are uniformly bounded, so the corresponding no-slip translation excursions are also (O(mu)). Thus the entire pose path, including the connector/retrace portions, converges uniformly to the constant path, independently of the direction (v/|v|). Define (L(R,0)) to be constant. Compactness of (SO(3)) makes the estimates uniform in (R).

## 7. Gate disposition and correction to source draft

**V3 is proved** by Sections 2–6, with the following explicit repair to the source draft: the assertion (|a_1|,|a_2|le m) does not follow from (|ho|,|sigma|le1). The quantitative IFT above gives the stronger (|ho|,|sigma|<1/2), which does imply (|a_j|<m) after (m_0le1/2).

The proof also explicitly retains nonconstant connector/retrace pairs when their rectangle amplitude is zero. They are required for continuity of the cutoff construction.

This gate establishes only small horizontal translation steering. It does not yet prove the local endpoint section, Hurewicz fibration, or the main weak-equivalence conjecture.
