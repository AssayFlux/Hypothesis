# Theorem V — Uniform small-translation steering (Gate V3)

**Author:** Md Safarujjaman  
**Date:** 2026-12-09  
**Canonical branch:** Alpha  
**Disposition:** **V3 INTERNALLY PROVED; INDEPENDENT SPECIALIST REVIEW OPEN** for the stated finite-schedule globally \(C^1\) model. This closes only the small-loop steering gate; V4–V6 are treated in their separate proof records.

## 1. Statement

Let \(F:SO(3)\to\mathbb R\) be the unit-radius oloid discriminator
\[
F(R)=\sqrt{y^2+z^2}-\sqrt{x^2+y^2}-y,\qquad R^T e_3=(x,y,z).
\]
Let \(S=F^{-1}(0)\) be the tie surface. There exist \(\mu_0>0\) and a continuous family of admissible paths \(L(R,v)\), for every \(R\in SO(3)\) and horizontal \(v\in e_3^\perp\) with
\[
\mu=(4\|v\|)^{1/3}\le\mu_0,
\]
such that each path starts at \((R,p)\), ends at \((R,p+v)\), is paused at both endpoints, and \(L(R,0)\) is the constant path. The family is continuous in the uniform \(C^0\) topology in \((R,v)\). The construction is independent of the initial horizontal position \(p\), by translation equivariance.

## 2. Strict-side rectangle map

Let \(\mathcal K_1=\{F\le0\}\) and \(\mathcal K_2=\{F\ge0\}\). These sets are compact. On \(\mathcal K_1\), \(A=\sqrt{x^2+y^2}\) has a positive lower bound: \(A=0\) forces \(q=(0,0,\pm1)\), where \(F=1>0\). On \(\mathcal K_2\), \(B=\sqrt{y^2+z^2}\) has a positive lower bound: \(B=0\) forces \(q=(\pm1,0,0)\), where \(F=-1<0\).

For side 1 set \(t_1=(-y,x,0)/A\), \(w_1=t_1\times q\); for side 2 set \(t_2=(0,-z,y)/B\), \(w_2=t_2\times q\). The tilt \(R(a)=R_*\exp(a\widehat w_i)\) has \(q'(0)=t_i\), and its spatial axis \(R_*w_i\) is horizontal. The first-tilt contact-point derivative is
\[
w_0=R_*Db_i(q)t_i,\qquad
\|w_0\|=\begin{cases}1/A,&i=1,\\1/B,&i=2,\end{cases}
\]
so \(\|w_0\|\ge1\). The active branch \(b_i\), tilt axis and displacement \(W(a;R_*)\) are smooth on the corresponding compact side region, with uniform derivative bounds for sufficiently small \(|a|\).

The branch formula \(b_i\) extends smoothly to an open neighbourhood of the corresponding compact side set, because \(A\) (on side 1) or \(B\) (on side 2) has a positive lower bound there. For the uniform implicit-function argument, define \(W(a;R_*)\) using this smooth branch extension, even at base points on the boundary tie set; at such auxiliary parameters the extension need not describe a physical contact path if the tilt crosses the tie. This is only an analytic extension of the displacement formula. In the actual construction, rectangles are used only at bases with \(F\le-K\mu\) or \(F\ge K\mu\), and the later strictness estimate proves that every tilt and reverse-tilt leg remains in the corresponding strict mode. Thus the branch-defined \(W\) agrees with the true no-slip contact displacement for every rectangle actually used.

For a signed tilt \(a\) and spin \(\delta\), a strict rectangle has exact translation
\[
(I-Z(\delta))W(a;R_*),
\]
where \(Z\) is spatial rotation about \(e_3\). Indeed, for the world contact point \(X=p+Rb(q)\), point no-slip gives \(\dot X=R\dot b\). A spin leaves \(q\) and \(b(q)\) fixed, and the reverse tilt after the spin is the spatially rotated reverse of the first tilt. Its contact-point displacement is \(-Z(\delta)W(a;R_*)\). The final orientation equals the initial orientation, so the net change in \(p\) equals the net change in \(X\).

For two rectangles with spins \(+m,-m\) and widths
\[
a_1=m\sigma-m^2\rho,\qquad a_2=m\sigma+m^2\rho,
\]
the exact total displacement is
\[
\Phi(m,\rho,\sigma,R_*)=(I-Z(m))W(a_1;R_*)+(I-Z(-m))W(a_2;R_*).
\]
With \(J\) the positive quarter-turn in the horizontal plane,
\[
\Phi=m^3(2\rho Jw_0+\sigma w_0)+O(m^4).
\]
The coefficients of orders \(m^0,m^1,m^2\) vanish identically for all parameters. Since \(\Phi\) is smooth, Taylor's integral remainder gives a smooth extension \(G=\Phi/m^3\) through \(m=0\), with
\[
G(0,\rho,\sigma,R_*)=2\rho Jw_0+\sigma w_0.
\]

## 3. Uniform quantitative implicit-function theorem

At \(m=0\), the derivative in \((\rho,\sigma)\) has columns \(2Jw_0,w_0\), and its inverse has operator norm at most \(1\), uniformly over either compact side region. For a target \(z\) with \(\|z\|\le1/4\), the unique linear solution \((\rho_0,\sigma_0)\) satisfies
\[
|\rho_0|\le1/8,\qquad |\sigma_0|\le1/4.
\]

Uniform smoothness on the compact side regions implies that, for sufficiently small common \(m_0>0\), the derivative \(D_{(\rho,\sigma)}G(m,\cdot,R_*)\) is uniformly close to its value at \(m=0\) on a fixed parameter ball. Also \(G(m,0,0,R_*)=0\), because zero tilt widths give a spin followed by its inverse and hence zero net translation. Set \(L_{R_*}=D_xG(0,0,R_*)\), \(x_0=L_{R_*}^{-1}z\), and
\[
T(x)=x-L_{R_*}^{-1}(G(m,x,R_*)-z).
\]
Choose \(m_0\) so that \(\|D T\|\le1/4\) on the ball of radius \(1/2\), uniformly in \(R_*\). Since \(G(m,0)=0\) and \(L_{R_*}x_0=z\),
\[
\|T(x_0)-x_0\|\le\tfrac14\|x_0\|.
\]
The bound \(\|x_0\|\le\sqrt5/8<0.28\) shows that \(T\) maps the closed ball of radius \(1/10\) about \(x_0\) into itself. It is a contraction there. Thus there is a unique solution \(x=(\rho,\sigma)\), continuous in \((m,z,R_*)\), and
\[
|\rho|<1/2,\qquad |\sigma|<1/2.
\]
The constants are uniform over both compact side regions. Decrease \(m_0\le1/2\) if needed. Then
\[
|a_j|\le m|\sigma|+m^2|\rho|<\tfrac34m<m.
\]
This supplies the margin not implied by the weaker bounds \(|\rho|,|\sigma|\le1\) in the source draft. The source draft's inference “\(|\rho|,|\sigma|\le1\), hence \(|a_j|\le m\)” is not valid as written; the stronger uniform bound above repairs it.

For any nonzero target \(u\), set \(m=(4\|u\|)^{1/3}\) and \(z=u/m^3\), so \(\|z\|=1/4\). The solution gives \(\Phi=u\) exactly, not merely to leading order. At \(u=0\), define the rectangle to be constant.

## 4. Strictness of the rectangles

The discriminator is \(3\)-Lipschitz in angular distance:
\[
|F(R)-F(R')|\le3\,d_{SO(3)}(R,R').
\]
Indeed, each projected norm \(A,B\) is \(1\)-Lipschitz on \(S^2\), the coordinate \(y\) is \(1\)-Lipschitz, and \(R\mapsto R^Te_3\) is \(1\)-Lipschitz for the standard angular metric.

Take \(K=5>3+1\). If the side-1 rectangle is based at \(F(R_*)\le-K\mu\), then each tilt or reverse-tilt leg changes \(F\) by at most \(3|a_j|\le3m\le3\mu\); each spin leaves \(F\) unchanged. Hence throughout the rectangle
\[
F\le-(K-3)\mu<0.
\]
The side-2 estimate is symmetric:
\[
F\ge(K-3)\mu>0.
\]
Thus every rectangle remains wholly in its strict point-contact chart.

## 5. Cutoff and connector construction

**Contact-height preservation.** On a strict point interval, write \(h^-(q)=q\cdot b_i(q)\). Since \(b_i(q)\) is the active support point, differentiation gives \(dh^-=b_i\cdot dq\). With \(q=R^Te_3\) and \(\dot R=\widehat\omega R\),
\[
\frac{d}{dt}\bigl(e_3\cdot p+h^-(q)\bigr)
=-e_3\cdot(\omega\times Rb_i)-(\omega\times e_3)\cdot Rb_i=0.
\]
At each connector tie, the reparameterized angular velocity is zero, so the contact-height function remains constant through the tie as well. Thus the no-slip lift from a contact pose stays in the exact contact-pose manifold. Since the orientation closes, its final support height equals its initial support height; the net translation is horizontal.

Choose continuous cutoffs with the following properties:
- \(h(s)=1\) for \(s\le1\), \(h(s)=0\) for \(s\ge2\);
- \(g_1(s)=1\) for \(s\le2\), \(g_1(s)=0\) for \(s\ge3\);
- \(g_2(s)=0\) for \(s\le0\), \(g_2(s)=1\) for \(s\ge1\).

For \(v\ne0\), put
\[
f=F(R),\quad s=f/\mu,\quad\lambda_1=h(s),\quad\lambda_2=1-h(s),
\]
\[
e_1=f+g_1(s)(\min(f,-K\mu)-f),\qquad
e_2=f+g_2(s)(\max(f,K\mu)-f).
\]
If \(\lambda_1>0\), then \(s<2\), hence \(g_1=1\) and \(e_1=\min(f,-K\mu)\le-K\mu\). If \(\lambda_2>0\), then \(s>1\), hence \(g_2=1\) and \(e_2=\max(f,K\mu)\ge K\mu\).

Choose a smooth normal vector field \(N\) on a fixed tubular neighbourhood of \(S\), with \(dF(N)=1\). A connector is nonconstant only if its starting discriminator lies in an \(O(\mu)\) band around zero:
- \(e_1\ne f\) implies \(-K\mu<f<3\mu\);
- \(e_2\ne f\) implies \(0<f<K\mu\).
Thus, after choosing \(\mu_0\) small enough, every nonconstant connector lies entirely in the fixed tubular neighbourhood. The flow connector from \(F=f\) to \(F=e_i\) has
\[
F(\gamma_i(\tau))=(1-\tau)f+\tau e_i.
\]
If \(e_i=f\), take it to be constant. Otherwise this is a nonzero linear polynomial \(P_i(\tau)\); reparameterize it by \(\tau=\theta_{P_i}(\chi(t))\), where \(\chi(t)=3t^2-2t^3\). By V1 it is \(C^1\), paused at both ends, and has zero angular velocity at its (at most one) tie time. Retrace the exact connector after the rectangle. The connector and its retrace cancel their net translation exactly.

For side \(i\), the rectangle target is \(u_i=\lambda_i v\), and its spin scale is
\[
m_i=(4\|u_i\|)^{1/3}=\mu\lambda_i^{1/3}\le\mu.
\]
When \(\lambda_i>0\), its base discriminator has the strict margin just proved. When \(\lambda_i=0\), define its rectangle to be constant, even if its connector/retrace remains nonconstant. This last case is important: \(g_1\) may remain positive after \(\lambda_1\) has become zero, and \(g_2\) may be positive before \(\lambda_2\) becomes positive. The connector/retrace is continuous there and has zero net translation; it must not be incorrectly discarded.

Define \(L(R,v)\) as connector 1, rectangle 1, connector 1 retraced, followed by connector 2, rectangle 2, connector 2 retraced. Every leg is endpoint-paused; apply \(\chi\) to each smooth leg. All joins are therefore \(C^1\), and all tie instants have zero pose velocity, so the instantaneous segment-compatibility rule is satisfied. Each connector has at most one tie; each rectangle is strict. The schedule is finite.

The two connector/retrace pairs have zero net translation. The rectangles translate by \(u_1\) and \(u_2\), so the total translation is exactly
\[
u_1+u_2=(\lambda_1+\lambda_2)v=v.
\]

## 6. Continuity of the full family

For fixed \(v\ne0\), the cutoffs, targets \(e_i\), normal-flow connectors and rectangle solutions depend continuously on \((R,v)\). At a parameter where \(\lambda_i\downarrow0\), the rectangle widths and spin angles tend to zero because \((\rho,\sigma)\) remain uniformly bounded; the connector/retrace is retained and varies continuously through that transition. The only possible loss of continuity of the normalized linear-polynomial parameter in the connector time change occurs when the connector length tends to zero and both polynomial coefficients tend to zero. In that case the geometric normal-flow segment itself has length \(|e_i-f|\to0\), so its entire orientation and translation excursion tends uniformly to zero, independently of the limiting normalized polynomial. In particular, for the side-2 connector at \(f=0\), \(g_2(0)=0\) and \(e_2=f=0\); as \(f\downarrow0\), the connector length tends to zero. Thus the connector family is continuous in the uniform path topology also at this degenerate constant-connector parameter.

As \(v\to0\), \(\mu\to0\). Every nonconstant connector has normal-flow length \(O(\mu)\); every rectangle has total angular length \(O(\mu)\). The support points are uniformly bounded, so the corresponding no-slip translation excursions are also \(O(\mu)\). Thus the entire pose path, including connector/retrace portions, converges uniformly to the constant path, independently of the direction \(v/\|v\|\). Define \(L(R,0)\) to be constant. Compactness of \(SO(3)\) makes the estimates uniform in \(R\).

## 7. Gate V3 disposition and correction to the source draft

**V3 is proved** by Sections 2–6, with the explicit repair to the source draft: the assertion \(|\rho|,|\sigma|\le1\) does not imply \(|a_1|,|a_2|\le m\). The quantitative IFT proof supplies the stronger \(|\rho|,|\sigma|<1/2\), which does imply \(|a_j|<m\) after \(m_0\le1/2\).

The proof also explicitly retains nonconstant connector/retrace pairs when their rectangle amplitude is zero. They are required for continuity of the cutoff construction.

This gate establishes only small horizontal translation steering. It does not by itself prove the local endpoint section, endpoint fibration, or main weak-equivalence conjecture.
