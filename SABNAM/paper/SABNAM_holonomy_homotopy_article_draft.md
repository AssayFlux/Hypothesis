# Hybrid Rolling Geometry, Geometric Phase, and Constrained Path Homotopy in an Oloid Support Model

**Research version:** `v0.1.0`

**Md Safarujjaman**  
*Dedicated to Sabnam Sultana (SABNAM)*  
**SABNAM research manuscript draft — 8 December 2026**

## Programme identity and the meaning of SABNAM

**SABNAM** expands to **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. “Spatial Algebra” identifies the programme’s use of spatial configurations, rigid-body transformations, rotations, convex support geometry and contact constraints. “Bidirectional” describes its two-way analysis: geometric and kinematic structures yield admissible motions and mechanical consequences, while constraints, endpoint data and invariants support the construction and classification of admissible paths and configurations. “Nonlinear Analytical Mechanics” describes exact analysis of constrained motion and of separately bounded mechanical models. This is an umbrella programme title; it does not imply that every individual theorem treats every topic in the expansion.

The name also carries a personal dedication to Sabnam Sultana, as an expression of respect and gratitude only. She is not an author, mathematical contributor, reviewer, funder, institutional affiliate or endorser. Md Safarujjaman is the sole author and bears responsibility for the research and mathematical claims.


## Abstract

We study the convex hull of two perpendicular unit circles in contact with a plane. We classify its support faces and derive the constrained motion on the segment-contact stratum. The tie curve is a single closed orbit with an elliptic period. One prescribed segment-contact cycle returns the orientation to its initial value, has a continuous \\(SU(2)\\) lift that changes sign over one cycle. We also prove that two specified strict point-contact loops with fibre winding numbers \(1\) and \(3\) are homotopic through globally \(C^1\), finite-schedule no-slip contact paths with the complete \(SE(3)\) endpoints fixed. This is a restricted pairwise result. The separate full path-space classification is now established as Theorem IV at the exact finite-schedule, globally C1, uniform C0 scope stated in §6.

**Prior-work boundary.** A line-by-line comparison with Dirnböck–Stachel (1997) and Kuleshov et al. (2011) is recorded in \`research/theorem/PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md\`. The support-circle geometry, constant \(\sqrt3\) ruling length, two-point no-slip constraint, and rolling-direction angle are established classical results. The tie-orbit coordinates and angle formulas below are reparameterizations of the earlier explicit rolling description. General geometric-phase theory for rolling convex bodies is established (Levi, 1993). Moghadasi (2004) proves global endpoint reachability for smooth bodies rolling on a plane under a no-slip-and-no-spin model; this is not the same as SABNAM's no-slip-only point-mode path space and does not classify fixed-endpoint path components. The closed-orbit \(SO(3)\)/\(SU(2)\) lift and integrated full-cycle translation are presented as exact calculations for the declared model, not as a new general rolling law or a priority claim.

## 1. Setting and conventions

Let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\qquad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
and let \(\mathcal B=\operatorname{conv}(C_1\cup C_2)\). A pose is \((R,p)\in SE(3)\), acting by \(b\mapsto Rb+p\). The support plane has fixed unit normal \(n\), and
\[
q=R^Tn=(x,y,z)\in S^2,\qquad
A=\sqrt{x^2+y^2},\quad B=\sqrt{y^2+z^2}.
\]
Use the spatial angular-velocity convention
\[
\dot R=\widehat{\omega_s}R,\qquad \widehat{\omega_s}a=\omega_s\times a,
\]
and write \(w=R^T\omega_s\). Then
\[
\dot q=-w\times q.
\]
The lower support value is \(h^-_{\mathcal B}(q)=\min_{b\in\mathcal B}q\cdot b\); exact contact is
\[
g=n\cdot p+h^-_{\mathcal B}(q)=0.
\]
At a point contact \(b_i(q)\), no-slip is
\[
\dot p=-\omega_s\times Rb_i(q).
\]
At a segment contact with endpoints \(Rb_1+p,Rb_2+p\), no-slip at every point of the segment is equivalent to
\[
\dot p=-\omega_s\times Rb_1,\qquad
\omega_s\times R(b_2-b_1)=0.
\]
These are prescribed-control kinematic constraints; no forces or friction-selection law are modelled.

## 2. Support faces and tie geometry

### Theorem 1 — Point-or-segment support-face classification

For \(A,B>0\), minimizing \(q\cdot b\) over the two generating circles gives
\[
m_1=-\frac y2-A,\qquad m_2=\frac y2-B,
\]
with unique minimizers
\[
b_1=\left(-\frac xA,-\frac12-\frac yA,0\right),\qquad
b_2=\left(0,\frac12-\frac yB,-\frac zB\right).
\]
Put
\[
\Delta=m_1-m_2=B-A-y.
\]
The exposed face is \(b_1\) if \(\Delta<0\), \(b_2\) if \(\Delta>0\), and the segment \([b_1,b_2]\) if \(\Delta=0\). If \(A=0\), then \(m_1=0\) and \(m_2=-1\), so only the unique \(C_2\) minimizer is active; the \(B=0\) case is symmetric. Thus the exposed face is always a point or the segment joining the two unique generating-circle minimizers. \(\square\)

### Lemma 2 — Tie identities

On \(\Sigma=\{q\in S^2:\Delta(q)=0\}\), let \(d=b_2-b_1\). Then
\[
B-A=y,\qquad AB=\frac12,\qquad A+B=\sqrt{2+y^2},\qquad |y|\le\frac12,
\]
and
\[
d\cdot q=0,\qquad \|d\|=\sqrt3.
\]

**Proof.** The tie equation gives \(B-A=y\). Since \(A^2+B^2=1+y^2\),
\[
2AB=A^2+B^2-(B-A)^2=1,
\]
and hence \((A+B)^2=2+y^2\). For \(y\ge0\), one has \(B=A+y\) and \(A\ge y\), so \(1/2=AB=A(A+y)\ge2y^2\). For \(y\le0\), one has \(A=B+|y|\) and \(B\ge|y|\), giving the same bound. Thus \(|y|\le1/2\). Direct substitution of
\[
d=\left(\frac xA,1+2y^2,-\frac zB\right)
\]
gives \(d\cdot q=A+y-B=0\). Finally,
\[
\|d\|^2=
\left(1-\frac{y^2}{A^2}\right)+(1+2y^2)^2+
\left(1-\frac{y^2}{B^2}\right)=3,
\]
using \(A^2B^2=1/4\) and \(A^2+B^2=1+y^2\). \(\square\)

The correct coordinate gradient is
\[
\boxed{\nabla\Delta=
\left(-\frac xA,\frac yB-\frac yA-1,\frac zB\right)=-d.}
\]
This is written in \((x,y,z)\) order. The earlier proof ledger had the last two components transposed; that ledger error is corrected in this branch.

## 3. Segment-contact flow and its period

### Proposition 3 — Segment no-slip condition

For a rigid-body velocity field \(v+\omega_s\times x\), no-slip at every point of a segment \([x_0,x_1]\) is equivalent to
\[
v+\omega_s\times x_0=0,\qquad
\omega_s\times(x_1-x_0)=0.
\]
This follows by evaluating at both endpoints and using affine dependence along the segment. In body coordinates, the angular velocity is therefore parallel to \(d\).

Choose normalized orbit time \(d\tau=\kappa\,dt\) for unit radius. Then
\[
\frac{dq}{d\tau}=-d(q)\times q=q\times d(q).
\]
The segment direction is tangent to \(S^2\), has constant norm \(\sqrt3\), and the induced vector field is nonzero on the tie curve.

### Lemma 4 — Global tie-curve parametrization

Define
\[
y=\frac12\sin\theta,\qquad xz=\frac12\cos\theta.
\]
Then
\[
\frac{d\theta}{d\tau}=\sqrt{8+\sin^2\theta}>0,
\]
and \(\Sigma\) is a simple closed curve traversed once as \(\theta\) runs from \(0\) to \(4\pi\).

**Proof.** From the tie identities,
\[
x^2z^2=(A^2-y^2)(B^2-y^2)=\frac14-y^2.
\]
The \(y\)-component of \(q'=q\times d\) is
\[
y'=xz\left(\frac1A+\frac1B\right)=2xz(A+B).
\]
Substituting the parametrization and \(A+B=\sqrt{2+y^2}\) yields
\[
y'=\cos\theta\sqrt{2+y^2},
\quad
\theta'=2\sqrt{2+y^2}=\sqrt{8+\sin^2\theta}.
\]
The coordinate \(x\) changes sign at \(y=1/2\), and \(z\) changes sign at \(y=-1/2\). Thus the four sign arcs of \((x,z)\) join in the order \((+,+),(-,+),(-,-),(+,-)\) and close first at \(4\pi\). \(\square\)

### Corollary 5 — Segment-orbit period

With the elliptic parameter convention
\[
K(m)=\int_0^{\pi/2}(1-m\sin^2\phi)^{-1/2}\,d\phi,
\]
the normalized period is
\[
P=\int_0^{4\pi}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=2\sqrt2\,K(-1/8).
\]

## 4. One-cycle orientation and translation holonomy

Let \(e=Rd\), which lies in the support plane and has length \(\sqrt3\). Write \(e=\sqrt3e^{i\alpha}\) in oriented complex coordinates on \(n^\perp\).

### Lemma 6 — Ruling-direction angular rate

Along normalized segment time,
\[
\boxed{\frac{d\alpha}{d\tau}=4y.}
\]
Indeed, \(e'=Rd'\), and
\[
\alpha'=\frac{q\cdot(d\times d')}{3}.
\]
With \(v=q\times d\), differentiation of \(d=\nabla A-\nabla B+(0,1,0)\) gives
\[
d'\cdot v=\operatorname{Hess}A(v,v)-\operatorname{Hess}B(v,v).
\]
The identities
\[
v=\left(-\frac{zB}{A},2xz(A+B),\frac{xA}{B}\right),\quad
xv_y-yv_x=2Az,\quad yv_z-zv_y=-2Bx
\]
reduce this to \(d'\cdot v=12y\), proving the claim. In the parameter \(\theta\),
\[
\alpha(\theta)=\alpha_*-2\arcsin\!\left(\frac{\cos\theta}{3}\right).
\]

### Theorem 7 — Exact one-cycle holonomy

After one normalized segment orbit:
1. \(q\) and \(R\) return to their initial values;
2. the continuous \(SU(2)\) lift changes sign, \(U(P)=-U(0)\);
3. the translation is horizontal and
\[
\boxed{\Delta p_\parallel=-i\frac{8\sqrt3\pi}{9}e^{i\alpha_*}},
\qquad
\boxed{\|\Delta p_\parallel\|=\frac{8\sqrt3\pi}{9}}.
\]

**Proof.** In normalized time the body angular velocity is \(w=d\), and \(d\cdot q=0\). Since \(\dot q=-w\times q\), the pose path \(R\) is the horizontal lift of the support-direction curve under \(SO(3)\to S^2\). The symmetry \(S(x,y,z)=(z,-y,x)\) exchanges the two sides of the tie curve, so each side has spherical area \(2\pi\). The spherical holonomy theorem therefore gives \(R(P)=R(0)\) in \(SO(3)\), while the continuous \(SU(2)\) lift accumulates a signed \(2\pi\) rotation and ends at \(-U(0)\). Independently, \(\alpha\) is periodic and \(q,d\) return, so the adapted frame
\[
F=(q,d/\sqrt3,q\times d/\sqrt3)
\]
also returns, consistently with the pose closure.

For translation, write \(b_1=hq+t\), \(t\perp q\), where
\[
h=-\frac12\sqrt{2+y^2}.
\]
Since \(d\times t\) is parallel to \(q\), the horizontal part of the no-slip law is
\[
\dot p_\parallel=h(n\times e)=i\sqrt3h e^{i\alpha}.
\]
Also \(h=-\theta'/4\), so \(h\,d\tau=-d\theta/4\). Thus
\[
\Delta p_\parallel=-\frac{i\sqrt3}{4}
\int_0^{4\pi}e^{i\alpha(\theta)}\,d\theta.
\]
Using the formula for \(\alpha\), the odd imaginary term integrates to zero and
\[
\int_0^{4\pi}\left(1-\frac{2\cos^2\theta}{9}\right)d\theta
=\frac{32\pi}{9}.
\]
This gives the displayed translation. The contact height is periodic, so there is no vertical displacement. \(\square\)



### Classical rolling-parameter cross-check

Let \(u\) be the unit-circle arc parameter used by Dirnböck–Stachel and Kuleshov et al., and put
\[
a=\frac{1}{\sqrt{2(1+\cos u)}}.
\]
On the regular branch, their contact-point coordinates are equivalent to
\[
q=(-a\sin u,\ a\cos u,\ a\sqrt{1+2\cos u}).
\]
Consequently the present global tie parameter \(\theta\) is related by
\[
\sin\theta=\frac{\sqrt2\cos u}{\sqrt{1+\cos u}},\qquad
\cos\theta=-\frac{\sin u\sqrt{1+2\cos u}}{1+\cos u},
\qquad
\frac{d\tau}{du}=\frac{1}{2\sqrt{1+2\cos u}}.
\]
The interval in \(u\) maps to a \(2\pi\)-long half of the \(4\pi\) tie orbit. With phase chosen so that the ruling angle is \(\pi/2\) at \(u=0\), the present angle formula gives
\[
\sin\alpha=\frac{7+7c+4c^2}{9(1+c)},\qquad
\cos\alpha=-\frac{4(2+c)\sin(u/2)\sqrt{1+2c}}{9(1+c)},
\quad c=\cos u.
\]
These are the signed angle-sum formulas for the developed generator direction \(e_{AB}=\alpha_{\rm dev}+\gamma\) in Kuleshov et al.; on the positive-\(u\) branch the cosine expression is also Dirnböck–Stachel's equation (17). Thus the tie-orbit parametrization and ruling-direction evolution are not new rolling kinematics. The normalized period is the full closed continuation of the same classical branch, expressed in the \(\theta\)-parameter.

The independent comparison audit also differentiates the centre-path formula in Dirnböck–Stachel's Theorem 4 and checks its horizontal velocity against the present no-slip translation integrand on the regular positive-\(u\) branch. Their paper already gives an explicit rigid-motion formula; the closed-orbit translation below is an integrated holonomy extraction from that known motion, not a new local rolling law.

For radius \(r\), the translation is multiplied by \(r\). Here \(\alpha_*\) is the integration constant, not the ruling angle at \(\theta=0\): \(\alpha(0)=\alpha_*-2\arcsin(1/3)\). For
\[
q_0=(1,0,1)/\sqrt2,\qquad R_0=R_y(-\pi/4),
\]
the initial ruling direction is \(e_0=(\sqrt2,1,0)\), so
\[
\alpha_*=\arg(\sqrt2+i)+2\arcsin(1/3).
\]
Substitution gives
\[
\Delta p=\left(\frac{40\pi}{27},-\frac{8\sqrt2\pi}{27},0\right).
\]
This phase relation is essential: using \(\arg(e_0)\) directly as \(\alpha_*\) would give the wrong direction. The exact four-lobe phase assembly in the independent segment-stratum audit gives the same vector in the equivalent angle convention.

## 5. A restricted hybrid path homotopy

Let \(S(x,y,z)=(z,-y,x)\), \(n=e_3\), \(p_0=n\), and
\[
R_k(t)=Z(2\pi kt)S,\qquad
p_k(t)=n+\frac12\bigl(\sin(2\pi kt),1-\cos(2\pi kt),0\bigr),
\quad 0\le t\le1.
\]
The translation is the integral of the point no-slip law, whose velocity is \(\dot p_k=(\pi k\cos(2\pi kt),\pi k\sin(2\pi kt),0)\). Thus \(g_k(t)=(R_k(t),p_k(t))\) are strict point-contact loops with complete pose endpoints \((S,n)\). Their fibre winding numbers are \(k\).

### Theorem 8 — Winding-1 and winding-3 endpoint-preserving homotopy

The specified loops \(k=1\) and \(k=3\) are homotopic through admissible no-slip contact paths with the complete \(SE(3)\) endpoints fixed, in the globally \(C^1\), finite-schedule path space defined in the Theorem IV path-space document.

**Proof.** The construction is summarized below; the complete estimates, regularity arguments and exact endpoint correction are proved in Appendix A.

1. **Based orientation homotopy.** Put
   \[
   Q(t)=(\cos2\pi t,0,0,\sin2\pi t)\in S^3,\quad
   e_0=(1,0,0,0),\quad m=(0,1,0,0),
   \]
   \[
   x_s=(1-s)Q+se_0,\qquad
   Q_s=\frac{2x_s+(\|x_s\|^2-1)m}{\|x_s\|^2+1}.
   \]
   Then \(Q_s\in S^3\). For the quaternion covering \(\rho:S^3\to SO(3)\),
   \[
   H(s,t)=Z(2\pi t)\rho(Q_s(t))S
   \]
   joins \(R_3\) to \(R_1\), with both endpoint edges fixed at \(S\).

2. **Generic isolated ties.** Perturb the interior of \(H\), fixing a strict boundary collar, to be transverse to the tie hypersurface; make the projection of its tie preimage to \(s\) Morse. Every slice has finitely many simple or fold tie zeros and no positive-duration tie interval.

3. **Zero-twist tie stopping.** For
   \[
   f(s,u)=\Delta(H(s,u)^Tn),
   \]
   use the integrable density \(w_s(u)=|f(s,u)|^{-1/4}\), its normalized cumulative \(T_s\), and its inverse \(\eta_s=T_s^{-1}\). Under the simple/fold-zero and relative-Morse hypotheses, \(\eta_s\) is \(C^1\), varies continuously through folds, and satisfies
   \[
   \eta_s'(t)=C(s)|f(s,\eta_s(t))|^{1/4}=0
   \]
   at the actual tie preimages. A cutoff in the tie-free boundary collar leaves the original endpoint loops unchanged. The composed pose has zero twist at every isolated tie and is globally \(C^1\).

4. **Point-mode translation lift.** Integrate the active-point no-slip law on strict intervals. The contact gap remains zero; bounded velocities and dominated convergence give a continuous translation family. The intermediate endpoint error \(D(s)\) lies in \(n^\perp\).

5. **Exact translation correction.** In a strict point-mode chart, a rectangle in \((a,c)\) has exact displacement
   \[
   H(\alpha,\delta)=\alpha(-\sin\delta,\cos\delta-1).
   \]
   The two per-unit-width vectors for \(\delta=\epsilon\) and \(2\epsilon\), with \(\epsilon=0.04\), have determinant
   \[
   2\sin\epsilon(1-\cos\epsilon)>0.
   \]
   They span \(n^\perp\). Solve for the signed widths that produce \(-D(s)\), subdivide every width to remain inside the strict chart, and append the resulting rectangles. Reparameterize every edge and the base/correction concatenation to have zero endpoint twist. The complete translation endpoint is then exact for every \(s\).

6. **Boundary loops.** At \(s=0,1\), zero-width rectangles are retraced chart paths; contract them by shrinking their heights. The endpoint-flat connector retrace is contracted within the strict chart. Thus the original boundary loops, not merely their endpoints, are fixed.

Theorem 8 is pairwise; it does not classify all hybrid paths. The full construction and its endpoint/regularity checks are supplied in Appendix A. \(\square\)



## Appendix A — Complete proof of Theorem 8

This appendix supplies the constructions and continuity details needed to verify Theorem 8 without relying on an internal audit note. All paths below are parameterized on \([0,1]\). The homotopy parameter is \(s\in[0,1]\). The pose endpoints are fixed in the full group \(SE(3)\), not merely in orientation.

### A.1. The based orientation homotopy

For
\[
Q(t)=(\cos 2\pi t,0,0,\sin 2\pi t),\quad
e_0=(1,0,0,0),\quad m=(0,1,0,0),
\]
put \(x_s=(1-s)Q+se_0\) and
\[
Q_s(t)=\frac{2x_s(t)+(\|x_s(t)\|^2-1)m}{\|x_s(t)\|^2+1}.
\]
Since \(x_s\perp m\),
\[
\|2x_s+(\|x_s\|^2-1)m\|^2
=4\|x_s\|^2+(\|x_s\|^2-1)^2
=(\|x_s\|^2+1)^2,
\]
so \(Q_s(t)\in S^3\). Moreover \(Q_0=Q\), \(Q_1=e_0\), and \(Q_s(0)=Q_s(1)=e_0\). With the standard unit-quaternion covering \(\rho:S^3\to SO(3)\),
\[
H(s,t)=Z_n(2\pi t)\rho(Q_s(t))S
\]
satisfies
\[
H(0,t)=Z_n(6\pi t)S=R_3(t),\qquad
H(1,t)=Z_n(2\pi t)S=R_1(t),
\]
and \(H(s,0)=H(s,1)=S\). The four boundary edges are strict point-mode paths: \(H(0,t)\) and \(H(1,t)\) have \(q=e_1\), while the two endpoint edges have the constant pose orientation \(S\), also with \(q=e_1\). Their support discriminator is \(\Delta=-1\). Thus there is a closed collar of the square boundary on which the orientation homotopy is strict point mode.

### A.2. Relative genericity and the tie set

On the tie set \(\Sigma\subset S^2\), the identities in Lemma 2 give
\[
\nabla_{S^2}\Delta=-d,\qquad \|d\|=\sqrt3.
\]
Hence \(\Sigma\) is a regular embedded curve. The map \(R\mapsto R^Tn\) is a submersion, so
\[
\mathscr S=\{R\in SO(3):\Delta(R^Tn)=0\}
\]
is a smooth embedded hypersurface of \(SO(3)\).

Apply relative transversality to perturb \(H\) in the interior of the square, leaving a smaller closed boundary collar fixed. The perturbed map, still denoted \(H\), is transverse to \(\mathscr S\). Therefore
\[
\Gamma=\{(s,u):f(s,u)=0\},\qquad
f(s,u)=\Delta(H(s,u)^Tn),
\]
is a compact smooth one-dimensional submanifold in the interior. A further arbitrarily small relative perturbation makes the projection \((s,u)\mapsto s\) Morse on \(\Gamma\). For each fixed \(s\), the zeros of \(u\mapsto f(s,u)\) are finite: the level is a compact zero-dimensional submanifold. At regular projection values they are simple; at a Morse critical value the local zero is a nondegenerate double zero. In particular, no slice contains a positive-duration interval in the tie set. Since the boundary collar is strict, the projection of \(\Gamma\) is contained in a compact subinterval of \((0,1)\).

### A.3. Tie-stopping with a jointly continuous family

For each \(s\), define the integrable density
\[
\varpi_s(u)=|f(s,u)|^{-1/4},\qquad
C(s)=\int_0^1\varpi_s(u)\,du,
\]
and its normalized cumulative map
\[
T_s(u)=C(s)^{-1}\int_0^u\varpi_s(v)\,dv,\qquad
\eta_s=T_s^{-1}.
\]
At a simple zero, the density has local order \(|u-u_0|^{-1/4}\); at a fold its worst local order is \(|u-u_0|^{-1/2}\). Both are integrable.

The family \(\varpi_s\) is continuous in \(L^1([0,1])\). Away from the zero set this follows from uniform continuity and a positive lower bound for \(|f|\). Near a simple zero, the implicit-function theorem reduces the singularity to a continuous translation of \(|u|^{-1/4}\), which is \(L^1_{\rm loc}\)-continuous. Near a fold, the parameterized Morse lemma gives local coordinates in which
\[
f(s,u)=a(s,u)(u^2-\lambda(s)),
\]
where \(a\) is bounded away from zero. For a sufficiently small fixed neighborhood \(|u|\le\delta\), scaling \(u=\delta v\) and using the local integrability of \(|v^2-\mu|^{-1/4}\), uniformly for \(\mu\) in a compact interval, gives
\[
\int_{|u|\le\delta}|u^2-\lambda|^{-1/4}\,du
\le C_0\sqrt{\delta}.
\]
This uniform small-neighborhood bound, together with ordinary dominated convergence on its complement, proves \(L^1\)-continuity through the fold. Consequently \(C(s)\) is continuous and positive, \(T_s\) varies uniformly continuously in \(s\), and the strictly increasing inverses \(\eta_s\) vary continuously on the compact square.

At every point where \(f(s,\eta_s(t))\ne0\), inverse differentiation gives
\[
\eta_s'(t)=C(s)|f(s,\eta_s(t))|^{1/4}.
\]
At a simple zero, the cumulative increment has order \(|u-u_0|^{3/4}\), so its inverse differs from \(u_0\) by order \(|t-t_0|^{4/3}\); at a fold, the cumulative increment has order \(|u-u_0|^{1/2}\), so its inverse differs from \(u_0\) by order \(|t-t_0|^2\). Hence the inverse is differentiable at each zero with derivative zero, and the displayed derivative formula extends continuously there. Thus each \(\eta_s\) is \(C^1\), strictly increasing, endpoint-fixing, and has derivative zero exactly at the tie preimages.

Choose a continuous cutoff \(\chi:[0,1]\to[0,1]\) that is zero on collars of \(s=0,1\) and equals one on a neighborhood of the projection of \(\Gamma\). This is possible because that projection is compactly contained in \((0,1)\). Set
\[
\eta_s^*(t)=(1-\chi(s))t+\chi(s)\eta_s(t).
\]
It is strictly increasing and endpoint-fixing. At every tie preimage \(\chi=1\), so \((\eta_s^*)'=0\); near \(s=0,1\), it is the identity. Define
\[
\widehat R_s(t)=H(s,\eta_s^*(t)).
\]
Its angular velocity vanishes at every tie instant. This is precisely the instantaneous segment compatibility condition at a tie, and it does not create a positive-duration segment interval because \(\eta_s^*\) is strictly increasing.

### A.4. Point-mode no-slip translation lift

Away from the finite tie set of a fixed slice, let \(b_i(q_s(t))\) be the unique active support point and define
\[
\nu_s(t)=-\omega_s(t)\times R_s(t)b_i(q_s(t)),\qquad
p_s(t)=p_0+\int_0^t\nu_s(\tau)\,d\tau.
\]
On a strict point-mode interval the support function is differentiable with gradient \(b_i\). For the contact gap
\[
g_s(t)=n\cdot p_s(t)+h^-_{\mathcal B}(q_s(t)),
\]
the spatial/body twist convention gives
\[
\dot g_s=n\cdot\dot p_s+b_i\cdot\dot q_s
=w_s\cdot(q_s\times b_i)-w_s\cdot(q_s\times b_i)=0.
\]
Since \(g_s(0)=0\), continuity across the finite tie set gives \(g_s(t)=0\) for all \(t\).

The support points lie in a compact set and the smooth orientation homotopy has bounded angular velocity, so \(\nu_s\) is uniformly bounded. If \(s_j\to s\), then for every \(t\) outside the finite tie set of the limiting slice, the active mode and support point converge. Dominated convergence yields
\[
\|\nu_{s_j}-\nu_s\|_{L^1}\longrightarrow0.
\]
Therefore \(p_s(t)\) depends continuously on \((s,t)\), uniformly in \(t\). It is Lipschitz in \(t\), with a uniform bound. Composing both \(R_s\) and \(p_s\) with \(\eta_s^*\) gives a continuous family of contact paths. At a tie preimage, the time-change derivative is zero; the Lipschitz bound then implies that the composed translation has derivative zero there. Thus the pose is globally \(C^1\), and both point no-slip and instantaneous segment no-slip hold at every time.

Let
\[
D(s)=p_s(1)-p_0.
\]
The orientation endpoint is \(S\) for every \(s\), and the contact gap is zero, so \(n\cdot D(s)=0\). The boundary paths are the original loops, hence \(D(0)=D(1)=0\). The map \(D:[0,1]\to n^\perp\) is continuous and bounded.

### A.5. Exact local translation holonomy

Use the body symmetry \(S(x,y,z)=(z,-y,x)\) and write \(\widetilde R=RS\). Near \(\widetilde R=I\), choose
\[
\widetilde R=R_z(c)R_x(a),\qquad
\widetilde q=\widetilde R^Tn=(0,\sin a,\cos a).
\]
For \(|a|<0.1\),
\[
\widetilde\Delta=1-|\sin a|-\sin a>0,
\]
so this is a strict transformed \(C_2\) chart, equivalently a strict original \(C_1\) chart. The transformed active point is
\[
\widetilde b_2=(0,\tfrac12-\sin a,-\cos a).
\]
Direct substitution in the no-slip law gives the horizontal translation one-form
\[
\mathcal A=A_a\,da+A_c\,dc,
\]
where
\[
A_a=(1-\tfrac12\sin a)(\sin c,-\cos c),\qquad
A_c=\tfrac12\cos a(\cos c,\sin c).
\]
With
\[
\Phi(a,c)=\tfrac12\cos a(\sin c,-\cos c),
\]
one has
\[
\mathcal A=d\Phi+(\sin c,-\cos c)\,da.
\]
For the closed rectangle
\[
(0,0)\to(\alpha,0)\to(\alpha,\delta)
\to(0,\delta)\to(0,0),
\]
the exact term integrates to zero, giving the exact displacement
\[
H(\alpha,\delta)=\alpha v(\delta),\qquad
v(\delta)=(-\sin\delta,\cos\delta-1).
\]

For every \(0<\delta\le\delta_0:=0.04\), the two vectors \(v(\delta)\) and \(v(2\delta)\) are linearly independent, since
\[
\det[v(\delta)\ v(2\delta)]
=2\sin\delta(1-\cos\delta)>0.
\]
Define the correction height continuously by
\[
\delta(s)=
\begin{cases}
0,&D(s)=0,\\
\min\{\delta_0,\|D(s)\|^{1/3}\},&D(s)\ne0.
\end{cases}
\]
For \(D(s)\ne0\), solve uniquely
\[
\begin{pmatrix}\alpha(s)\\ \beta(s)\end{pmatrix}
=-[v(\delta(s))\ v(2\delta(s))]^{-1}D(s),
\]
and put \(\alpha(s)=\beta(s)=0\) when \(D(s)=0\). As \(\delta\downarrow0\), the determinant is of order \(\delta^3\), while the entries in the adjugate are \(O(\delta)\) and \(O(\delta^2)\). Hence
\[
|\alpha(s)|+|\beta(s)|
\le C\,\frac{\|D(s)\|}{\delta(s)^2}
=O(\|D(s)\|^{1/3})
\quad\text{as }D(s)\to0.
\]
Thus \(\alpha,\beta\) are continuous even at zeros of \(D\). Since \(D\) is bounded, \(\alpha,\beta\) are bounded. Choose one finite integer \(N\) such that
\[
|\alpha(s)|/N<0.1,\qquad |\beta(s)|/N<0.1
\]
for every \(s\). Append \(N\) rectangles of signed width \(\alpha(s)/N\) and height \(\delta(s)\), followed by \(N\) rectangles of signed width \(\beta(s)/N\) and height \(2\delta(s)\). Every rectangle stays in the strict chart because \(2\delta(s)\le0.08<0.1\), and its width is less than \(0.1\). Each rectangle returns to the same orientation. Translation increments add independently of the current translation, and the total correction is
\[
N\frac{\alpha(s)}N v(\delta(s))
+N\frac{\beta(s)}N v(2\delta(s))=-D(s).
\]
If \(D(s)=0\), both heights and widths are zero, so the correction is the constant path. In particular, at \(s=0,1\) the correction is constant: the original boundary loops are preserved exactly, with no extra retraced boundary path.

### A.6. Global \(C^1\) concatenation and fixed endpoints

Parameterize each of the four edges of every rectangle by
\[
\sigma(u)=3u^2-2u^3,\qquad 0\le u\le1.
\]
Since \(\sigma'(0)=\sigma'(1)=0\), the angular and translational velocities vanish at every rectangle vertex. Let
\[
\varepsilon(s)=\min\{1/2,\sqrt{\|D(s)\|}\},\qquad
\lambda(s)=\frac{\|D(s)\|}{1+\|D(s)\|},\qquad
\phi_\lambda(u)=1-(1-u)^{1+\lambda}.
\]
When \(D(s)\ne0\), allocate the interval \([0,1-\varepsilon(s)]\) to the lifted base path, traversed as
\[
\widehat g_s(t)=\widetilde g_s\!\left(\phi_{\lambda(s)}
\left(\frac{t}{1-\varepsilon(s)}\right)\right).
\]
Allocate \([1-\varepsilon(s),1]\) to the correction loop, traversed through all \(N\) rectangles with the smoothstep edge parameter. Since \(\lambda(s)>0\), \(\phi_{\lambda(s)}'(1)=0\), so the base path reaches its terminal pose with zero twist. Every correction rectangle also starts and ends with zero twist; the concatenation is therefore globally \(C^1\). If \(D(s)=0\), define the corrected path to be just \(\widetilde g_s\), with no correction interval. This includes \(s=0,1\), where the exact original boundary loops are retained.

As \(D(s)\to0\), one has \(\varepsilon(s)\to0\), \(\lambda(s)\to0\), and \(\phi_{\lambda(s)}\to\mathrm{id}\) uniformly. The correction heights and widths also tend to zero by the estimate in A.5, so the correction loop converges uniformly to the constant path at the base endpoint. Thus the piecewise-defined family is continuous in the uniform \(C^0\) path topology even at zeros of \(D\). The time changes preserve every zero-twist tie. Every homotopy slice has the same complete initial and final \(SE(3)\) poses, and the boundary paths are exactly \(g_3\) and \(g_1\). This proves Theorem 8. \\(\square\\)


### Proposition 9 — Relative orientation parity

For fixed endpoints \(R_0,R_1\), choose a reference path \(\bar R\). The class of \(R*\bar R^{-1}\) in
\[
\pi_1(SO(3))\cong\mathbb Z_2
\]
is invariant under every fixed-endpoint homotopy in the declared path space. Indeed, a homotopy \(R_s(t)\) with fixed endpoints gives a based homotopy of the loops \(R_s*\bar R^{-1}\). This is a necessary invariant, not yet a complete classification invariant.

## 6. Theorem IV — full fixed-endpoint hybrid path classification

Let \(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\) be the finite-schedule, globally \(C^1\) path space with point intervals, positive-duration segment intervals, instantaneous segment compatibility at every tie, complete \(SE(3)\) endpoints fixed, and uniform \(C^0\) topology.

Theorem IV proves that relative orientation parity is a complete invariant of
\[
\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right).
\]
Parity invariance (Gate 1), removal of positive-duration segment intervals (Gate 2), both-parity representation (Gate 4), and equal-parity injectivity (Gate 5) are proved. The Gate 5 closure proceeds through an exact-boundary orientation homotopy and simple/fold tie genericity (Gates 5.2–5.3), a boundary-damped singular-density time change that handles arbitrary-order boundary ties (Gate 5.4), joint angular-velocity continuity and the translation lift (Gate 5.5), and exact endpoint correction with endpoint-pause and connector-retrace collars (Gate 5.6). The full proof is recorded in `research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md`. Therefore, whenever the declared path space is nonempty, its path-component set is in bijection with `Z/2Z`, distinguished by relative orientation parity. This conclusion is limited to the exact finite-schedule, globally C1, uniform C0 path space; other topologies and trajectory classes remain open.

## 7. Prior work and mathematical boundary

1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* 1(2) (1997), 105–118.
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7 (2011), 825–835.
3. F. Boarotto and A. Lerario, “Homotopy properties of horizontal path spaces and a theorem of Serre in subriemannian geometry,” *Communications in Analysis and Geometry* 25 (2017), 269–301.
4. U. Bäsel and H. Dirnböck, “The extended oloid and its inscribed quadrics,” arXiv:1503.07399.
5. M. Levi, “Geometric phases in the motion of rigid bodies,” *Archive for Rational Mechanics and Analysis* 122 (1993), 213–229, doi:10.1007/BF00380255.
6. S. Reza Moghadasi, “Rolling of a body on a plane or a sphere: a geometric point of view,” *Bulletin of the Australian Mathematical Society* 70 (2004), 245–256, doi:10.1017/S0004972700034468.
7. D. Qian, Y. Jung and L. Mahadevan, “Phase transitions in the rolling of irregular cylinders and spheres,” *Proceedings of the National Academy of Sciences* 122(10) (2025), e2417161122, doi:10.1073/pnas.2417161122.

8. J. Lawson and E. Kizil, “Homotopy Path Spaces for Families of Admissible Paths,” *Journal of Dynamical and Control Systems* 23 (2017), 635–654. DOI: 10.1007/s10883-016-9346-3.
9. B. Goodwine and J. W. Burdick, “Controllability of Kinematic Control Systems on Stratified Configuration Spaces,” *IEEE Transactions on Automatic Control* 46(3) (2001), 358–368. DOI: 10.1109/9.911414.
10. P. J. Collins, “Hybrid Trajectory Spaces,” CWI Report MAS-R0501 (2005), https://ir.cwi.nl/pub/10945/.
11. J. M. Davoren and I. Epstein, “Topologies and convergence in general hybrid path spaces,” MTNS 2008, https://mathweb.ucsd.edu/~helton/MTNSHISTORY/CONTENTS/2008BLACKSBURG/DIGITALARCHIVE/Papers/126.pdf.
12. M. Barbero Liñán, J. Cortés, D. Martín de Diego, S. Martínez and M. C. Muñoz Lecanda, “Global controllability tests for geometric hybrid control systems,” *Nonlinear Analysis: Hybrid Systems* 38 (2020), 100935. DOI: 10.1016/j.nahs.2020.100935.
13. M. Costa-Villegas and L. C. García-Naranjo, “Affine Generalizations of the Nonholonomic Problem of a Convex Body Rolling without Slipping on the Plane,” *Regular and Chaotic Dynamics* 30(3) (2025), 354–381. DOI: 10.1134/S1560354725510021.

The oloid geometry, its known ruling length, ordinary \\(SO(3)/SU(2)\\) covering theory, and standard spherical holonomy are not claimed as new. General geometric-phase theory for convex surfaces rolling on a fixed plane, including its relation to parallel transport and Gauss–Bonnet, predates this work (Levi, 1993). The candidate contribution in Theorem II is therefore limited to the exact closed-orbit calculation for this specified support curve; its priority remains unestablished. The candidate contribution in Theorem III is the specific endpoint-preserving homotopy result for the stated hybrid no-slip path space. Its exact construction is compared with horizontal path-space theory (Boarotto–Lerario), admissible-path homotopy theory (Lawson–Kizil), and stratified/hybrid control (Goodwine–Burdick; Collins; Davoren–Epstein; Barbero Liñán et al.) in [the Stage 3 claim-to-prior-art matrix](../research/CLAIM_TO_PRIOR_ART_MATRIX_2026-12-08.md) and the [formal path-space applicability audit](../research/FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md). Lawson–Kizil's Definition 2.2 requires closure under concatenation, proper affine reparameterization and restriction. The family of all globally C1 curves is not closed under arbitrary concatenation; endpoint-flatness alone does not repair closure under restriction. Their Theorem 3.5 additionally requires a continuous global selection, Proposition 3.7 requires partial-selection data, Theorem 3.8 requires a compatible product/selection structure, and Theorem 6.15 concerns a completely nonholonomic smooth differential system with piecewise-smooth trajectories. The SABNAM point/segment velocity rule changes across a support tie, and no single smooth bracket-generating module has been constructed for it. Boarotto–Lerario's results require a smooth affine control system, bracket generation and W1p topology; no such reduction or topology-equivalence proof is available for the present hybrid model and uniform-C0 homotopy. These are precise reasons why no direct reduction is currently shown, not a proof of universal non-applicability. Accordingly, Theorem III remains a model-specific pairwise result whose novelty and priority are unresolved. The family is continuous in the uniform C0 path topology; the individual paths are globally C1. No continuity in the C1 norm is claimed. No force-driven reachability, cryptographic hardness, or security property follows from these geometric results.

**Disclosure note.** An AI assistant contributed to drafting and checking this working text. Before submission, the author should follow the target journal's authorship, assistance and disclosure policies and independently verify every proof.


**Proof-status note (9 December 2026).** Theorem IV is now proved at the exact scope specified above. Theorem III remains the separately stated winding-1/winding-3 pairwise result. Independent human specialist review, exhaustive novelty/priority assessment, and final typeset-PDF inspection remain publication tasks and are not implied by the mathematical status update.


## Appendix B — Full proof of Theorem IV

The complete proof below is integrated from the canonical proof record. Its hypotheses and exclusions are exactly those of the frozen finite-schedule, globally C1, uniform C0 path space. Independent specialist review and publication checks remain outstanding.

### B.1 Exact scope

This proof closes the remaining construction after Gates 0–5.3. The path space is exactly the finite-schedule, globally \(C^1\), prescribed-control hybrid path space with the instantaneous segment-compatibility rule at every tie, fixed complete \(SE(3)\) endpoints, and the uniform \(C^0\) path topology.

The proof uses the following established inputs at their recorded scopes:

- Gate 2: every admissible path is fixed-complete-endpoint homotopic to one with no positive-duration segment interval, using its two-stage connector-retrace collar.
- Gate 3a: the translation lift is continuous for jointly continuous, tie-compatible orientation/velocity families.
- Gate 3b: every vector in \(n^\perp\) is realized by a based point-mode loop, with a fixed-connector retrace collar for parameterized use.
- Gate 5.1: every reduced boundary path can be tie-stopped at its finite isolated ties, without a restriction on the order of the scalar tie zero.
- Gates 5.2–5.3: equal-parity reduced boundary orientations admit an exact-boundary orientation homotopy with jointly continuous \(t\)-velocity, finite tie sets on every slice, and only simple interior zeros or nondegenerate fold events for \(0<s<1\). The original boundary ties may have arbitrary finite-schedule zero order, but their pose velocity is zero.

The proof below does not assume that uniform \(C^0\) continuity alone controls derivatives. It constructs the stronger velocity continuity needed by Gate 3a.

### B.2 Gate 5.4 — parameterized tie-stopping through simple and fold events

#### B.2.1 Setup

Let
\[
R:[0,1]\times[0,1]\longrightarrow SO(3),\qquad (s,u)\longmapsto R_s(u)
\]
be the orientation homotopy supplied by Gates 5.2–5.3, after Gate 2 reduction and Gate 5.1 boundary tie-stopping. Put
\[
f(s,u)=\Delta(R_s(u)^Tn),\qquad
\omega(s,u)=\operatorname{vee}(\partial_uR_s(u)R_s(u)^T).
\]

For every \(0<s<1\), the zero set of \(u\mapsto f(s,u)\) is finite and consists only of simple zeros and, at finitely many fold parameters, nondegenerate double zeros. At \(s=0,1\), the zero set is finite but its zero order is unrestricted; however,
\[
\omega(0,u)=0\quad\text{and}\quad\omega(1,u)=0
\]
at every boundary tie, by Gate 5.1.

Define, for \(0<s<1\),
\[
I(s)=\int_0^1 |f(s,u)|^{-1/4}\,du.
\]
The integrand is assigned any value at its finitely many zeros; this does not affect the integral.

#### B.2.2 Integrability and parameter dependence of \(I(s)\)

At a simple zero \(u_0\), the one-dimensional inverse-function theorem gives
\[
|f(s,u)|\asymp |u-u_0|,
\]
so the singularity is bounded by a constant multiple of \(|u-u_0|^{-1/4}\), which is integrable.

At a nondegenerate fold, the parameterized Morse lemma gives local coordinates in which, up to a positive smooth factor, the scalar function has the form
\[
x^2-\delta,
\]
where \(\delta\) is a local parameter transverse to the fold. At the fold itself the singularity is \(|x|^{-1/2}\), which is integrable. The local integral
\[
\int_{-\varepsilon}^{\varepsilon}|x^2-\delta|^{-1/4}\,dx
\]
is finite and continuous in \(\delta\): on \(|x|\le 2\sqrt{|\delta|}\) its contribution is \(O(|\delta|^{1/4})\), while on the complement dominated convergence applies with an integrable majorant proportional to \(|x|^{-1/2}\). Simple zeros away from the fold are handled by the inverse-function coordinate. Away from the finite zero set the integrand is continuous and bounded.

A finite cover of each compact substrip \([\varepsilon,1-\varepsilon]\times[0,1]\) therefore shows that \(I(s)<\infty\) for every \(0<s<1\), and that \(I\) is continuous on \((0,1)\). It need not remain bounded as \(s\) approaches a boundary path with an arbitrary-order tie zero. The construction explicitly allows this.

#### B.2.3 A boundary-damped singular density

Let
\[
d(s)=\min\{s,1-s\},\qquad
\alpha(s)=
\begin{cases}
\dfrac{d(s)}{1+I(s)},&0<s<1,\\[6pt]
0,&s=0\text{ or }s=1.
\end{cases}
\]
Then \(\alpha\) is continuous, is positive in the open interval, and satisfies
\[
0\le \alpha(s)I(s)\le d(s)\longrightarrow0
\]
at either boundary.

For \(0<s<1\), define the extended-valued density
\[
w_s(u)=1+\alpha(s)|f(s,u)|^{-1/4},
\]
with \(w_s(u)=+\infty\) at a zero of \(f(s,\cdot)\). It is integrable. Let
\[
C(s)=\int_0^1w_s(u)\,du=1+\alpha(s)I(s),
\qquad
A_s(u)=\frac1{C(s)}\int_0^u w_s(v)\,dv.
\]
At \(s=0,1\), set \(A_s(u)=u\). Since \(w_s\ge1\), each \(A_s\) is a strictly increasing absolutely continuous homeomorphism of \([0,1]\). Let
\[
\theta_s=A_s^{-1}.
\]

The family \(A_s\) is jointly continuous. On compact subintervals of \(0<s<1\), this follows from the simple-zero and fold estimates above, which give \(L^1\)-continuous dependence of \(|f|^{-1/4}\). At the two parameter boundaries,
\[
\sup_{u\in[0,1]}|A_s(u)-u|
\le 2\alpha(s)I(s)\le 2d(s)\longrightarrow0.
\]
Thus \(A_s\to\mathrm{id}\) uniformly at \(s=0,1\). Their inverses \(\theta_s\) consequently depend jointly continuously on \((s,t)\), and \(\theta_0=\theta_1=\mathrm{id}\).

#### B.2.4 Slice regularity and tie stopping

For a fixed \(0<s<1\), the inverse derivative is
\[
\theta_s'(t)=
\frac{C(s)}
{1+\alpha(s)|f(s,\theta_s(t))|^{-1/4}}
\]
away from the finite zero set, and is defined to be zero when \(f(s,\theta_s(t))=0\).

At a simple zero, the local cumulative coordinate has order \(|u-u_0|^{3/4}\), so its inverse has order \(|t-t_0|^{4/3}\). At a fold, the cumulative coordinate has order \(|u-u_0|^{1/2}\), so its inverse has order \(|t-t_0|^2\). In both cases the displayed derivative extends continuously by zero. Hence every \(\theta_s\) is \(C^1\), strictly increasing, fixes 0 and 1, and satisfies
\[
\theta_s'(t)=0
\quad\text{whenever}\quad
f(s,\theta_s(t))=0.
\]
For \(s=0,1\), \(\theta_s=\mathrm{id}\); the original boundary angular velocity is already zero at every tie by Gate 5.1.

Define the reparameterized orientation
\[
\bar R_s(t)=R_s(\theta_s(t)).
\]
Every slice is \(C^1\), and its angular velocity is
\[
\bar\omega(s,t)=\omega(s,\theta_s(t))\,\theta_s'(t).
\]
At every interior tie, \(\theta_s'=0\), so \(\bar\omega=0\). At either boundary parameter, the original boundary angular velocity is zero at every tie.

**Gate 5.4 disposition: PROVED.** This construction handles fold creation/annihilation and arbitrary-order boundary tie zeros. The boundary damping is essential: using the undamped density \(|f|^{-1/4}\) at \(s=0,1\) would not be justified for arbitrary-order or flat boundary zeros.

### B.3 Gate 5.5 — joint velocity continuity and translation lift

#### B.3.1 Joint angular-velocity continuity

The inverse derivative is bounded:
\[
0\le\theta_s'(t)\le C(s)\le 1+d(s)\le \frac32.
\]
For \(0<s<1\), the formula in §2.4 is continuous away from ties and tends to zero at every simple or fold tie. Thus \(\theta_s'\) is continuous in \((s,t)\) on the open parameter strip.

At a boundary tie \((0,u_0)\) or \((1,u_0)\), \(\theta_s\to\mathrm{id}\) uniformly and
\[
\omega(0,u_0)=0\quad\text{or}\quad\omega(1,u_0)=0.
\]
Since \(\omega\) is jointly continuous and \(\theta_s'\) is uniformly bounded, the product
\[
\bar\omega(s,t)=\omega(s,\theta_s(t))\theta_s'(t)
\]
tends to zero along every sequence approaching that boundary tie. At a boundary point that is not a tie, \(f\) is bounded away from zero in a neighborhood, \(\alpha(s)\to0\), and \(\theta_s'\to1\); hence the product tends to the original boundary angular velocity. Therefore \((s,t)\mapsto(\bar R_s(t),\bar\omega(s,t))\) is jointly continuous on the closed square.

Notice that \(\theta_s'\) itself need not converge to 1 at a boundary tie. The product is continuous because the boundary angular velocity vanishes there. This is why Gate 5.1 is needed before this construction.

#### B.3.2 Hybrid admissibility after stopping

The Gate 2 reduction means every slice has only finitely many isolated ties and no positive-duration segment interval. Away from ties, the active support point is unique and the point-mode no-slip law is used. At every tie, the reparameterized angular velocity is zero, so
\[
\bar\omega\times \bar R\,d_r=0,\qquad
\dot p=0=-\bar\omega\times\bar R\,b_{1,r}.
\]
Thus the instantaneous segment compatibility rule is satisfied at every tie. Strict-mode signs and the finite schedule are preserved by increasing reparameterization. Every slice is globally \(C^1\).

#### B.3.3 Translation lift

Define the active-point no-slip velocity
\[
\nu(s,t)=
-\bar\omega(s,t)\times
\bar R_s(t)b_{i,r}(\bar R_s(t)^Tn)
\]
on each strict mode, and use either endpoint support point at a tie. At ties the angular velocity is zero, so the two branch values agree. By Gate 3a and the joint continuity proved above, \(\nu\) is jointly continuous.

Set
\[
\bar p_s(t)=p_0+\int_0^t\nu(s,u)\,du.
\]
Then \((s,t)\mapsto\bar p_s(t)\) is continuous, each \(\bar p_s\) is \(C^1\), and \(\partial_t\bar p_s=\nu(s,t)\) is jointly continuous. The contact gap is constant on each strict interval and continuous at the finite tie set, so exact contact holds for all \(t\). Every tie satisfies the instantaneous compatibility equations.

At \(s=0\) and \(s=1\), \(\theta_s=\mathrm{id}\). The boundary paths are the original reduced, tie-stopped admissible paths, and their translation coordinates solve the same initial-value problem. Uniqueness of integration therefore gives
\[
\bar p_0=p^{(0)},\qquad \bar p_1=p^{(1)}.
\]
In particular, the complete translation endpoints already agree at both boundary parameters.

**Gate 5.5 disposition: PROVED.** The chosen reparameterized family has jointly continuous pose and velocity, and its translation lift is jointly continuous. This is a property of the constructed family, not a claim about arbitrary uniform-\(C^0\) homotopies.

### B.4 Gate 5.6 — exact translation correction and boundary gluing

The lifted family has the correct initial translation \(p_0\), but at intermediate parameters its terminal translation may differ from the prescribed terminal translation. Define
\[
D(s)=\bar p_s(1)-p_1.
\]
Joint continuity of \(\bar p\) makes \(D\) continuous. Exact contact and the common terminal orientation imply \(D(s)\in n^\perp\). The boundary identities in §3.3 give
\[
D(0)=D(1)=0.
\]

#### B.4.1 A fixed-connector correction family

Use the same endpoint-paused, tie-stopped connector \(\gamma\) from Gate 3b for every \(s\), from the initial orientation to the fixed strict chart. Fix a smooth increasing endpoint-paused map \(\sigma\) and write \(\widetilde\gamma=\gamma\circ\sigma\). Use this same reparameterized connector in both the correction loop and the retrace-insertion collar, so their common boundary paths agree literally. The image \(D([0,1])\) is compact. Choose once and for all a finite rectangle subdivision sufficient for every vector in this bounded set. The exact rectangle widths depend continuously on \(D(s)\) and vanish when \(D(s)=0\).

More explicitly, in the strict chart the audited rectangle family has translation displacement \(\alpha v(\delta)\), where
\[
v(\delta)=(-\sin\delta,\cos\delta-1).
\]
Fix a sufficiently small \(\delta>0\) and use the two rectangles with angles \(\delta\) and \(-\delta\). Their unit-width displacement vectors have determinant
\[
\det\bigl(v(\delta),v(-\delta)\bigr)=2\sin\delta(1-\cos\delta)>0.
\]
Thus the coefficient vector \((a_+,a_-)\) realizing any prescribed target in \(n^\perp\) is obtained by applying one fixed inverse \(2\times2\) matrix to that target; in particular it depends linearly and continuously on \(D(s)\) and vanishes at zero. Since \(D([0,1])\) is bounded, choose a single integer subdivision count \(N\) so that each width \(a_+/N\) or \(a_-/N\) stays inside the strict chart. Concatenating the \(N\) copies of each rectangle adds their translations exactly, because translation is abelian. This supplies the claimed uniform finite subdivision and continuous zero-vector limit.

Let
\[
L_s=\widetilde\gamma*\operatorname{Rect}(-D(s))*\widetilde\gamma^{-1}.
\]
By Gate 3b, this is an admissible based point-mode loop with zero net orientation change and translation displacement \(-D(s)\). Its dependence on \(s\) is continuous. Crucially,
\[
L_0=L_1=\widetilde\gamma*\widetilde\gamma^{-1},
\]
not the constant loop.

Before concatenation, endpoint-pause every \(\bar g_s=(\bar R_s,\bar p_s)\) by the fixed increasing map
\[
\chi(t)=3t^2-2t^3.
\]
This does not change its trace, contact, endpoint poses, or translation displacement, and makes its twist zero at both ends. The correction loop is endpoint-paused as well. Concatenate \(L_s\) with the translated copy of \(\bar g_s\) starting at the endpoint of \(L_s\). Since the loop contributes \(-D(s)\), the final translation is
\[
p_0-D(s)+\bigl(\bar p_s(1)-p_0\bigr)=p_1.
\]
The final orientation is the prescribed terminal orientation. Translation by \(-D(s)\in n^\perp\) preserves the contact equation. Endpoint pauses make the concatenation globally \(C^1\).

#### B.4.2 Exact original boundary paths: three collars

The central corrected family has the full connector retrace at \(s=0\) and \(s=1\). It must not be claimed to have the original paths as its boundary without removing that retrace. The exact gluing is:

1. **Endpoint-pause collar.** At the initial boundary, homotope the original reduced path through the increasing maps
   \[
   \chi_\lambda(t)=(1-\lambda)t+\lambda\chi(t)
   \]
   from \(\lambda=0\) to \(1\). This preserves admissibility and changes the path to its endpoint-paused version. Use the reverse collar at the final boundary.
2. **Retrace-insertion collar.** For \(0\le\lambda\le1\), insert before the paused boundary path the loop that follows \(\gamma(\lambda\sigma(2t))\) on its first half and its reverse on its second half, using the same fixed \(\sigma\) as above. At \(\lambda=0\) this is the constant loop; at \(\lambda=1\) it is exactly \(\widetilde\gamma*\widetilde\gamma^{-1}\), the zero-vector member of the central correction family. Every member has zero net translation, and all joins are paused. Use the reverse collar at the other end to remove the retrace.
3. **Central correction family.** Between the two full-retrace boundaries use \(L_s\) above. Since \(D(0)=D(1)=0\), the central family agrees exactly with the retrace-insertion collars at both ends.

The endpoint-pause and retrace-insertion collars are admissible fixed-complete-endpoint homotopies. The central correction family is continuous in the uniform pose topology, and every slice is globally \(C^1\), finite-schedule, exactly in contact, and satisfies the instantaneous tie rule. The three pieces therefore concatenate to a continuous homotopy whose boundary paths are the exact original reduced paths, not merely reparameterized representatives.

Finally, concatenate the Gate 2 and Gate 5.1 fixed-endpoint homotopies that reduce the two arbitrary original paths to these reduced, tie-stopped representatives. Reverse the corresponding reduction homotopy at the second boundary. This restores the exact arbitrary original boundary paths and preserves the complete \(SE(3)\) endpoints throughout.

**Gate 5.6 disposition: PROVED.** The translation correction is continuous in the parameter and the fixed-connector retrace is handled by explicit collars, so the exact boundary paths and complete endpoints are retained.

### B.5 Theorem IV — equal-parity injectivity

**Theorem.** Let \(g^{(0)},g^{(1)}\) be any two paths in the declared finite-schedule, globally \(C^1\) hybrid path space with the same complete \(SE(3)\) endpoints. If their relative orientation parities agree in \(\pi_1(SO(3))\cong\mathbb Z_2\), then they lie in the same path component of that path space in the uniform \(C^0\) topology.

**Proof.** Apply Gate 2 to remove positive-duration segment intervals from both paths, and Gate 5.1 to stop pose velocity at every remaining boundary tie. The relative orientation parity is unchanged under these fixed-endpoint homotopies. Apply Gates 5.2–5.3 to obtain the relative orientation family. Apply Gate 5.4 to stop every interior simple or fold tie while matching the already-stopped arbitrary-order boundary ties. Gate 5.5 supplies a jointly continuous translation lift. Gate 5.6 corrects its terminal translation and glues the exact boundary paths using the endpoint-pause and connector-retrace collars. Concatenating these homotopies gives the required admissible fixed-complete-endpoint homotopy between the original paths. \(\square\)

### B.6 Exact component classification

Gate 1 proves that relative orientation parity is constant on every path component. Gate 4 proves that, whenever the path space is nonempty, both parity values are represented. Theorem IV above proves that two paths with the same parity lie in the same component. Consequently the parity map induces a bijection
\[
\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right)
\cong \mathbb Z_2
\]
whenever the declared path space is nonempty. Thus it has exactly two path components.

If the path space is empty, its component set is empty; no nonemptiness assertion is made.

### B.7 Scope and non-claims

This theorem is only for the exact path space defined in the canonical specification:

- finite schedule for each path;
- globally \(C^1\) pose slices;
- prescribed point/segment no-slip laws and instantaneous tie compatibility;
- fixed complete \(SE(3)\) endpoints;
- uniform \(C^0\) topology on pose paths.

It does not classify \(C^1\), \(W^{1,p}\), Skorohod, infinite-switch, Zeno, force-driven, friction-selected, or no-slip-and-no-spin path spaces. It does not establish cryptographic security or a novelty/priority claim.

The exact proof dependencies and scope restrictions are those in Gates 0–5.6 and the Gate 2/3a/3b records. Independent external specialist review remains a separate publication-hardening task.


## Appendix C — Topology and regularity scope audit

Theorem IV's parity classification is established under the induced C1 and W1p topologies on the same finite-schedule globally C1 admissible set, and under pose-only Skorohod J1, which agrees with uniform convergence on continuous pose paths. The finite-corner piecewise-C1 enlargement is also classified by parity, using the corrected piecewise-cubic time change that fixes every corner and tie junction and has zero derivative there.

A fold-created excursion into a distinct discrete mode cannot disappear continuously in mode-labelled hybrid J1. The earlier claim that every bounded-velocity path with a closed nowhere-dense switch/corner closure can be reparameterized to a globally C1 path is withdrawn: the proposed formula controlled K rather than the preimage of K. Infinite-switch/Zeno classification remains open. Convexity alone cannot transfer the oloid result, since strictly convex bodies have singleton exposed faces; a positive transfer to a specified second body remains open. See `research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md` for the correction and exact boundaries.
