# F0 — Spatial and Body Frames, Quaternions, and SU(2) Conventions

**Research area:** Frame conventions and rotation representations  
**Audit date:** 2026-12-08  
**Status:** Mathematical conventions reconciled; broader path-space and implementation verification remain separate tasks.

## 1. Canonical pose and twist convention

Let \(T=(R,p)\in SE(3)\), where \(R\) maps body coordinates to world coordinates. The spatial twist is
\[
\dot T T^{-1}=
\begin{pmatrix}
\widehat{\omega_s}&v_s\\
0&0
\end{pmatrix},
\qquad
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s.
\]
For a body-fixed point \(b\), its world position is \(x=Rb+p\), and
\[
\dot x=\omega_s\times x+v_s.
\]
Point no-slip at \(x_c\) therefore gives
\[
v_s=-\omega_s\times x_c.
\]

The corresponding body angular velocity is
\[
\omega_b=R^T\omega_s,\qquad
\dot R=R\widehat{\omega_b}.
\]
These are equivalent descriptions of the same rotation derivative. The linear component \(v_s\) of the spatial twist is not the centre-of-mass world velocity \(\dot p\); they satisfy
\[
\dot p=\omega_s\times p+v_s.
\]

## 2. Correct spatial/body twist conversion

From
\[
T^{-1}\dot T=
\begin{pmatrix}
R^T\dot R&R^T\dot p\\
0&0
\end{pmatrix},
\]
the body twist is
\[
\omega_b=R^T\omega_s,\qquad
v_b=R^T\dot p
=R^T(v_s+\omega_s\times p).
\]
Equivalently,
\[
\boxed{v_s=Rv_b+p\times\omega_s.}
\]
The shortcut \(v_b=R^Tv_s\) omits the translational adjoint term and is valid only in special cases.

## 3. Quaternion convention

For scalar-first Hamilton quaternions, write \(q=(q_w,\mathbf q)\). The product is
\[
(a_w,\mathbf a)\otimes(b_w,\mathbf b)
=
(a_wb_w-\mathbf a\cdot\mathbf b,\;
a_w\mathbf b+b_w\mathbf a+\mathbf a\times\mathbf b).
\]
For body-frame angular velocity,
\[
\dot q=\frac12q\otimes(0,\omega_b).
\]
This is the body-trivialized form corresponding to \(\dot R=R\widehat{\omega_b}\). The conjugate quaternion implements the inverse rotation. The unit quaternions \(q\) and \(-q\) represent the same \(SO(3)\) orientation.

A quaternion coordinate tuple and a \(2\times2\) complex \(SU(2)\) matrix are different representations. Their relationship must be made through an explicit representation map; their component order and multiplication syntax must not be equated implicitly.

## 4. Pauli and SU(2) convention

Use
\[
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
They satisfy
\[
\sigma_i\sigma_j=\delta_{ij}I+i\sum_k\epsilon_{ijk}\sigma_k,\qquad
[\sigma_i,\sigma_j]=2i\sum_k\epsilon_{ijk}\sigma_k.
\]
For a real spatial rotation vector \(\theta\hat a\), the selected lift is
\[
U=\exp\!\left(-\frac i2\theta\,\hat a\cdot\sigma\right)
=\cos(\theta/2)I-i\sin(\theta/2)\hat a\cdot\sigma.
\]
With
\[
\Omega=-\frac i2\omega_s\cdot\sigma,\qquad
\dot U=\Omega U,\qquad
\dot X=[\Omega,X],
\]
and \(X=aI+\mathbf w\cdot\sigma\), the Pauli commutator gives
\[
\boxed{\dot a=0,\qquad \dot{\mathbf w}=\omega_s\times\mathbf w.}
\]
The sign convention is consistent with the active spatial rotation convention and left evolution.

The transport map \(X\mapsto UXU^\dagger\) is insensitive to \(U\mapsto-U\). Thus the fundamental spinor sign is not observable in the adjoint matrix action.

## 5. Notation and model-separation rules

1. \(v_s\) denotes the linear component of the spatial twist only.
2. A centre-of-mass velocity is denoted \(\dot p\), not \(v_s\).
3. A positive slip-regularization speed, if a separate compliant model is ever defined, must use a distinct symbol such as \(v_{\mathrm{reg}}\).
4. Spatial and body angular velocities must not be interchanged without the rotation \(R\).
5. Spatial and body linear twist components must be converted with the full \(SE(3)\) adjoint relation.
6. Quaternion and Pauli-matrix representations must be connected by an explicit map.
7. Every formula must state whether angular velocity is spatial/world or body-fixed.

## 6. Audit disposition

| Convention | Mathematical disposition |
|---|---|
| Body-to-world rotation and spatial twist | Fixed by the displayed \(SE(3)\) convention |
| Spatial versus body angular velocity | Related by \(\omega_b=R^T\omega_s\) |
| Spatial twist linear component versus centre velocity | Related by \(\dot p=\omega_s\times p+v_s\) |
| Body linear twist | \(v_b=R^T(v_s+\omega_s\times p)\) |
| Scalar-first Hamilton quaternion | Fixed by the displayed product and derivative |
| Pauli basis and \(-i/2\) exponential | Fixed by the displayed commutator and active spatial rotation |
| Adjoint action and central sign | \(U\) and \(-U\) induce the same matrix conjugation |

These conventions are definitions and standard representation identities. They do not constitute a new theorem.
