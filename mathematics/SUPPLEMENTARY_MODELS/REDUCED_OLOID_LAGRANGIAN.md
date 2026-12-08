# Supplementary Model — One-Coordinate Oloid Lagrangian

**Status:** DERIVED reduced mechanics under explicit idealizations; no novelty or physical-validation claim.  
**Role:** supplementary analytical mechanics model, separate from the core hybrid no-slip path-space theorem.  
**Kinematic basis:** the published two-contact oloid rolling branch of Kuleshov, Hubbard, Peterson and Gede (2011).

## 1. Model assumptions

The principal model in this document is an ideal rigid assembly of two equal-mass, uniform, zero-thickness circular laminae of radius \(R\), lying in perpendicular planes, with their centres separated by \(R\). The midpoint \(G\) is the centre of mass.

Assumptions:

1. rigid body;
2. persistent two-point contact with a fixed horizontal plane;
3. exact no-slip at both contacts;
4. gravity is the only applied external field;
5. no impact, deformation, rolling resistance or slip;
6. motion follows the published one-coordinate branch
   \[
   -\frac{2\pi}{3}<\theta<\frac{2\pi}{3}.
   \]

This is not the inertia model of a homogeneous solid convex hull, a thick shell or an arbitrary manufactured oloid. The mass idealization is part of the theorem statement and cannot be omitted.

## 2. Thin-lamina inertia tensor

Each lamina has mass \(M/2\). A uniform thin circular disk has centroidal moments \(m_dR^2/4\) in its plane and \(m_dR^2/2\) about its normal. Applying the parallel-axis theorem to the two centres at \((0,\mp R/2,0)\) gives
\[
\boxed{
I_b=MR^2
\begin{pmatrix}
5/8&0&0\\
0&1/4&0\\
0&0&5/8
\end{pmatrix}.
}
\]
This tensor is specific to the two-lamina assembly.

## 3. Published two-contact kinematics

The published branch parameterizes the first contact by \(s=R\theta\). The angular velocity is parallel to the line joining the two contact points. In the support-plane Frenet frame,
\[
\omega=\dot\varphi\,\tau_1+\dot\theta\sin\varphi\,\nu_1,
\]
with
\[
\cos\varphi=\frac{\sqrt{1+2\cos\theta}}{2\cos(\theta/2)},
\qquad
\sin\varphi=\frac{1}{2\cos(\theta/2)},
\]
and
\[
\frac{d\varphi}{d\theta}
=\frac{\tan(\theta/2)}{2\sqrt{1+2\cos\theta}}.
\]
Consequently,
\[
\boxed{
\|\omega\|^2
=\frac{3\dot\theta^2}{4(1+2\cos\theta)}.
}
\]
Define
\[
\kappa(\theta)=\frac{\sqrt3}{2\sqrt{1+2\cos\theta}},
\qquad \|\omega\|=\kappa(\theta)|\dot\theta|.
\]

The body-frame contact points relative to \(G\) are
\[
r_A=R
\begin{pmatrix}
\sin\theta\\-(1/2+\cos\theta)\\0
\end{pmatrix},
\]
\[
r_B=R
\begin{pmatrix}
0\\
1/2-\dfrac{\cos\theta}{1+\cos\theta}\\
-\dfrac{\sqrt{1+2\cos\theta}}{1+\cos\theta}
\end{pmatrix}.
\]
They satisfy
\[
\|r_B-r_A\|=\sqrt3R.
\]
Let \(\widehat d=(r_B-r_A)/(\sqrt3R)\). The two-contact no-slip condition fixes the angular-velocity axis to \(\widehat d\), with signed magnitude \(\kappa\dot\theta\) under a consistent orientation convention.

## 4. Generalized kinetic energy

No-slip at \(A\) gives the centre-of-mass velocity in body coordinates:
\[
v_G=-\omega\times r_A.
\]
The rigid-body kinetic energy is
\[
T=\frac12M\|v_G\|^2+\frac12\omega^TI_b\omega
=\frac12\mathcal I(\theta)\dot\theta^2,
\]
where
\[
\mathcal I(\theta)=M\kappa(\theta)^2
\left(
\|\widehat d\times r_A\|^2+
\widehat d^T\frac{I_b}{M}\widehat d
\right).
\]
Writing \(c=\cos\theta\), direct simplification gives
\[
\boxed{
\mathcal I(\theta)=
MR^2\frac{(2+2c-c^2)(5c^2+12c+12)}
{32(1+c)^2(1+2c)}.
}
\]
At \(\theta=0\),
\[
\mathcal I(0)=\frac{29}{128}MR^2.
\]
The analytic derivative is
\[
\boxed{
\mathcal I'(\theta)=
MR^2\frac{\sin\theta\,
(5c^5+20c^4+37c^3+77c^2+74c+24)}
{16(1+c)^3(1+2c)^2}.
}
\]

## 5. Gravitational potential and reduced equation

The support plane in the published body frame is
\[
-\sin\theta\,X+\cos\theta\,Y+
\sqrt{1+2\cos\theta}\,Z+
\frac R2(2+\cos\theta)=0.
\]
Its unnormalized normal has norm \(2\cos(\theta/2)\) on the stated interval. The centre-of-mass height is therefore
\[
h_G(\theta)=\frac{R(2+\cos\theta)}{4\cos(\theta/2)}.
\]
The potential and its derivative are
\[
V(\theta)=\frac{MgR(2+\cos\theta)}{4\cos(\theta/2)},
\]
\[
V'(\theta)=
-\frac{MgR\cos\theta\sin(\theta/2)}
{4(1+\cos\theta)}.
\]

For \(L=T-V\), the one-coordinate Euler–Lagrange equation is
\[
\boxed{
\mathcal I(\theta)\ddot\theta+
\frac12\mathcal I'(\theta)\dot\theta^2
-\frac{MgR\cos\theta\sin(\theta/2)}
{4(1+\cos\theta)}=0.
}
\]
Equivalently,
\[
\boxed{
\ddot\theta=
\frac{
\dfrac{MgR\cos\theta\sin(\theta/2)}{4(1+\cos\theta)}
-\dfrac12\mathcal I'(\theta)\dot\theta^2
}{\mathcal I(\theta)}.
}
\]
The conserved energy is
\[
\boxed{E=\frac12\mathcal I(\theta)\dot\theta^2+V(\theta).}
\]

## 6. Alternative homogeneous-solid mass model

A uniform-density solid convex hull has a different inertia tensor. The exact unit-radius, unit-density moments are given by Huisman (2026):
\[
V_1=\frac23K(3/4)+\frac43E(3/4),
\]
\[
I_{\parallel,1}=\frac{32}{45}E(3/4)-\frac{2}{45}K(3/4),
\]
\[
I_{\perp,1}=\frac{71}{45}E(3/4)-\frac{19}{90}K(3/4),
\]
where \(K(m)\) and \(E(m)\) are complete elliptic integrals with parameter \(m\).

After normalization to total mass \(M\) and radius \(R\),
\[
I_b=MR^2\operatorname{diag}(j_\perp,j_\parallel,j_\perp),
\]
with
\[
j_\parallel=0.2507356921766397\ldots,\qquad
j_\perp=0.4768392304415990\ldots.
\]
These constants are prior published results and are not claimed as original.

For a general diagonal tensor in this frame, put \(j_p=I_{11}/(MR^2)=I_{33}/(MR^2)\) and \(j_\parallel=I_{22}/(MR^2)\). The reduced inertia has the form
\[
\mathcal I(\theta)=MR^2
\frac{-P(c)}{16(1+c)^2(1+2c)},\qquad c=\cos\theta,
\]
where
\[
\begin{aligned}
P(c)={}&(4j_p-4j_\parallel+1)c^4
 +(8j_p-8j_\parallel-2)c^3\\
&-(12j_\parallel+8)c^2
 -(16j_p+8j_\parallel+12)c\\
&-8j_p-4j_\parallel-6.
\end{aligned}
\]
The thin-lamina and homogeneous-solid models share the published kinematic branch and potential but have different generalized inertia and trajectories. They must never be conflated.

## 7. Separate geometric result: zero winding on the signed two-contact cycle

For a differentiable no-slip pose lift over a full signed chart cycle \(\chi\in[0,2\pi]\), let \(\widehat d_w(\chi)\) be the world contact-axis direction. Its planar turning density is
\[
\boxed{
\rho(\chi)=
\frac{2(3\sin^2\chi-2)}{3\sin^2\chi-4}
=2-\frac{4}{4-3\sin^2\chi}.
}
\]
The total angle increment is
\[
\Delta\varphi=\int_0^{2\pi}\rho(\chi)\,d\chi
=4\pi-4\int_0^{2\pi}
\frac{d\chi}{4-3\sin^2\chi}.
\]
Using
\[
\int_0^{2\pi}\frac{d\chi}{a-b\sin^2\chi}
=\frac{2\pi}{\sqrt{a(a-b)}}\qquad(a>b>0),
\]
with \(a=4,b=3\), the integral equals \(\pi\). Thus
\[
\Delta\varphi=0,\qquad
\boxed{W=\frac{\Delta\varphi}{2\pi}=0.}
\]

**Scope:** this is a branch-specific statement for the signed two-contact kinematic cycle. It does not establish unilateral contact feasibility for every initial condition, nor does it classify the core no-slip-only hybrid path space. The latter permits point-mode normal spin and has a different admissible path space.

## 8. Mathematical status and limits

- The reduced Euler–Lagrange equation follows from classical rigid-body kinetic energy, the stated mass tensor, the published kinematic branch and gravity.
- The thin-lamina inertia tensor is specific to its explicit assembly idealization.
- The homogeneous-solid inertia constants are published prior results.
- The zero-winding proposition is restricted to the signed two-contact branch.
- No arbitrary 3D contact dynamics, friction law, impact model or mode-transition theorem is established here.
- This supplementary model is not part of Theorems I–IV and cannot be used to silently change their admissible path space.

## References

1. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835 (2011), DOI: [10.20537/nd1104006](https://doi.org/10.20537/nd1104006).
2. S. G. Huisman, “The moment of inertia tensor of an oloid,” arXiv:2603.15145 (2026), [arXiv record](https://arxiv.org/abs/2603.15145).
