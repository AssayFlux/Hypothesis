# Algebraic State and Reversible Transport

**Status:** STANDARD MODEL AND DERIVED CONSEQUENCES; no novelty claim.  
**Scope:** a complex scalar baseline and a (2\times2) complex-matrix state transported along a prescribed orientation path.

## 1. Complex scalar rotation

For (z(t)\in\mathbb C), the baseline constant-rate flow is
\[
\dot z=i\omega z,qquad \omega\in\mathbb R.
\]
For initial value (z(0)=z_0), the exact solution is
\[
\boxed{z(t)=z_0e^{i\omega t}.}
\]
The inverse at elapsed time (t) is
\[
\boxed{z_0=z(t)e^{-i\omega t}.}
\]
The modulus is constant:
\[
|z(t)|=|z_0|.
\]
This is ordinary planar rotation written in complex coordinates. It is a baseline reference flow, not a new differential equation.

## 2. Pauli decomposition of a complex matrix

Let (X\in M_2(\mathbb C)), and let
\[
\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},quad
\sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},quad
\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
Every (2\times2) complex matrix has a unique decomposition
\[
\boxed{X=aI_2+w_1\sigma_1+w_2\sigma_2+w_3\sigma_3,}
qquad a\in\mathbb C,quad w\in\mathbb C^3.
\]
The coordinates are
\[
a=\frac12\operatorname{tr}X,quad
w_1=\frac{X_{12}+X_{21}}2,quad
w_2=\frac{X_{21}-X_{12}}{2i},quad
w_3=\frac{X_{11}-X_{22}}2.
\]

## 3. Rotation action

For (U\in SU(2)), conjugation acts by
\[
X\longmapsto UXU^\dagger.
\]
Under the standard double cover (SU(2)\to SO(3)), if (U) covers (R), then
\[
UXU^\dagger=aI_2+(Rw)\cdot\sigma.
\]
The two lifts (U) and (-U) induce the same action. Translation acts trivially in this chosen representation; that is a modelling choice.

## 4. Time-dependent transport

Let (R(t)\in SO(3)) be a prescribed differentiable orientation path, and choose its continuous lift (U(t)\in SU(2)) after fixing an initial lift. With spatial angular velocity
\[
\dot R=\widehat{\omega_s}R,qquad
\dot U=\Omega U,qquad
\Omega=-\frac{i}{2}\omega_s\cdot\sigma,
\]
one has (\Omega^\dagger=-\Omega). Define the co-moving state
\[
Y=U^\dagger XU.
\]
Differentiation gives the exact identity
\[
\boxed{\dot X-[\Omega,X]=U\dot YU^\dagger.}
\]
The baseline choice (\dot Y=0) yields
\[
\boxed{\dot X=[\Omega,X]
=-\frac{i}{2}[\omega_s\cdot\sigma,X].}
\]
In Pauli coordinates this becomes
\[
\boxed{\dot a=0,\qquad \dot w=\omega_s\times w.}
\]

## 5. Exact solution and reversibility

For (t_0,t_1), put
\[
Q=U(t_1)U(t_0)^\dagger\in SU(2).
\]
Then
\[
\boxed{X(t_1)=QX(t_0)Q^\dagger,}
qquad
\boxed{X(t_0)=Q^\dagger X(t_1)Q.}
\]
Thus the state transport is bijective for a known prescribed orientation path.

If (R(t_1)=R(t_0)), the lift endpoint satisfies (U(t_1)=\pm U(t_0)), so (Q=\pm I_2) and
\[
\boxed{X(t_1)=X(t_0).}
\]
The adjoint/conjugation state therefore erases the (SU(2)) sheet sign and does not retain the detailed contact history, translational holonomy or path shape.

## 6. Standard invariants

Unitary conjugation preserves
\[
\operatorname{tr}X,quad \det X,quad
\operatorname{tr}(X^k),quad
\|X\|_F,
\]
as well as the characteristic polynomial, eigenvalues and singular values. These are standard invariants of unitary similarity, not new invariants of this research programme.

## 7. Contact constraints remain separate

The matrix transport accepts an orientation path as input. The oloid contact equations restrict which paths are admissible; they do not follow from the matrix equation. In point mode, the no-slip equation fixes translation for a supplied angular velocity. In segment mode, compatibility at both contact endpoints forces the angular velocity to be parallel to the contact segment. These geometric constraints are stated and proved in the core foundations and segment-stratum audits.

## 8. Scope boundary

- This document records a standard reversible reference representation.
- It does not define a new algebra, a new (SU(2)) representation, or a new transport law.
- It does not establish a path-sensitive internal state: closed orientation loops return (X) to its initial value.
- It does not establish one-wayness, hardness or cryptographic security.
- Any nonzero co-moving evolution (\dot Y=F(t,Y)) requires a separate justified definition and its own existence, uniqueness and invariant analysis.
