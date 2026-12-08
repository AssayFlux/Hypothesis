# Local Point-Contact Rolling Connection and Curvature

**Status:** DERIVED for the stated local chart; global continuation and novelty remain unresolved.  
**Model:** unit-radius oloid, fixed support plane with normal \(n=e_3\), prescribed smooth point-contact orientation path.  
**Purpose:** record the local translational connection, its gauge decomposition, curvature and exact rectangular holonomy.

## 1. Conventions

Let
\[
R(a,b,c)=R_z(c)R_y(b)R_x(a),\qquad
\dot R=\widehat{\omega_s}R,\qquad
\omega_s=(\dot R R^T)^\vee.
\]
The body-frame support direction is
\[
q=R^Te_3=
\begin{pmatrix}
-\sin b\\
\sin a\cos b\\
\cos a\cos b
\end{pmatrix}.
\]
For the two generating circles, define
\[
A=\sqrt{q_x^2+q_y^2},\qquad B=\sqrt{q_y^2+q_z^2},
\]
\[
m_1=-\frac12q_y-A,\qquad m_2=\frac12q_y-B.
\]
The active support point is on circle 2 throughout the strict chart
\[
|a|<0.1,\qquad |b|<0.1,\qquad c\in\mathbb R.
\]
Indeed \(B=\cos b\), while
\[
m_2\le-\cos(0.1)\left(1-\frac12\sin(0.1)\right)<-0.9453,
\]
and
\[
m_1\ge-\frac12\sin(0.1)-\sqrt2\sin(0.1)>-0.1912.
\]
Thus \(m_2<m_1\) on the entire chart. The active body support point is
\[
b_*(a,b)=\left(0,\frac12-\sin a,-\cos a\right).
\]

These strict bounds are essential: the formulas below do not cover the tie set or another support branch.

## 2. Translational connection

For point no-slip,
\[
\dot p=-\omega_s\times Rb_*.
\]
The horizontal displacement is obtained by projecting with
\[
\Pi_{e_3}=\operatorname{diag}(1,1,0).
\]
For coordinates \(u_i\in\{a,b,c\}\), let
\[
\omega_i=(\partial_iR\,R^T)^\vee,\qquad
A_i=\Pi_{e_3}(-\omega_i\times Rb_*).
\]
The local \(\mathbb R^2\)-valued one-form is
\[
\mathcal A=A_a\,da+A_b\,db+A_c\,dc.
\]
Direct differentiation of \(R\) gives
\[
\omega_a=(\cos c\cos b,\ \sin c\cos b,\ -\sin b),
\]
\[
\omega_b=(-\sin c,\ \cos c,\ 0),\qquad
\omega_c=(0,0,1).
\]
Substitution yields
\[
A_a=
\begin{pmatrix}
(1-\frac12\sin a)\sin c-\frac12\sin b\cos a\cos c\\
-(1-\frac12\sin a)\cos c-\frac12\sin b\cos a\sin c
\end{pmatrix},
\]
\[
A_b=\frac12(2-\sin a)\cos b
\begin{pmatrix}\cos c\\\sin c\end{pmatrix},
\]
\[
A_c=
\begin{pmatrix}
\frac12\sin a\sin b\sin c-\sin b\sin c+\frac12\cos a\cos c\\
-\frac12\sin a\sin b\cos c+\sin b\cos c+\frac12\cos a\sin c
\end{pmatrix}.
\]

For generating-circle radius \(r>0\), the support point and these translational coefficients scale linearly by \(r\).

## 3. Gauge decomposition

Define
\[
\Phi(a,b,c)=\frac12
\begin{pmatrix}
(2-\sin a)\sin b\cos c+\cos a\sin c\\
(2-\sin a)\sin b\sin c-\cos a\cos c
\end{pmatrix}.
\]
Differentiation gives
\[
\partial_b\Phi=A_b,\qquad
\partial_c\Phi=A_c,
\]
and
\[
A_a-\partial_a\Phi=
\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}.
\]
Therefore
\[
\boxed{
\mathcal A=d\Phi+
\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}da.
}
\]
This is an exact local identity in the declared chart.

## 4. Curvature

Use the coordinate-order convention
\[
F_{ij}=\partial_iA_j-\partial_jA_i.
\]
Direct differentiation gives
\[
\boxed{F_{ab}=0,\qquad F_{bc}=0,\qquad
F_{ac}=
\begin{pmatrix}-\cos c\\-\sin c\end{pmatrix}.}
\]
The sign of \(F_{ac}\) depends on the stated order \(a,c\) and the spatial-twist convention. Reversing the coordinate order reverses the sign.

The curvature is local to the strict point-support chart. It does not establish a global connection across support-mode transitions.

## 5. Exact rectangular holonomy

Take \(b=0\) and the positively ordered boundary
\[
(0,0)\to(\varepsilon,0)\to(\varepsilon,\delta)
\to(0,\delta)\to(0,0),
\qquad 0<\varepsilon,\delta<0.1,
\]
in the \((a,c)\)-plane. Since \(d\Phi\) integrates to zero around a closed loop, only the gauge remainder contributes:
\[
\Delta p=
\varepsilon
\begin{pmatrix}0\\-1\end{pmatrix}
-\varepsilon
\begin{pmatrix}\sin\delta\\-\cos\delta\end{pmatrix}.
\]
Hence
\[
\boxed{
\Delta p=
\begin{pmatrix}
-\varepsilon\sin\delta\\
-\varepsilon(1-\cos\delta)
\end{pmatrix}.
}
\]
With \(t=\tan(\delta/2)\), this is equivalently
\[
\boxed{
\Delta p=
\begin{pmatrix}
-\dfrac{2\varepsilon t}{1+t^2}\\[2mm]
-\dfrac{2\varepsilon t^2}{1+t^2}
\end{pmatrix}.
}
\]

## 6. Mathematical limits and status

1. The result is a prescribed-path point-contact kinematic calculation, not a force-driven rolling law.
2. The chart is strict and local; the tie set and segment-contact stratum are excluded.
3. The one-form coefficients, gauge potential, curvature and rectangle integral are exact identities under the stated conventions.
4. A local nonzero curvature does not establish a globally defined connection across mode changes.
5. Path dependence does not imply one-wayness, computational hardness or cryptographic security.
6. The calculation does not replace the separate exact segment-stratum orbit and one-cycle holonomy analysis.

The identities are mathematically derived for this model. Their novelty and relation to the broader literature remain unresolved.
