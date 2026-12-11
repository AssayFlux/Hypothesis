# Conditional Connection Transport: Curvature, Holonomy, and Invariants

**Status:** General mathematical framework proved under stated regularity; no physical connection is selected by the current contact model.  
**Scope:** a prescribed path on a regular configuration manifold and an \(\mathfrak{su}(2)\)-valued connection.

## 1. Endpoint-only transport limitation

The baseline matrix law
\[
\dot X=[\Omega(t),X],\qquad
\Omega(t)=-\frac{i}{2}\omega_s(t)\cdot\sigma
\]
has solution
\[
X(t)=U(t)X(0)U(t)^\dagger,\qquad
\dot U=\Omega U.
\]
The final state depends only on the endpoint propagator. If the orientation path is closed in \(SO(3)\), its \(SU(2)\) lift returns to either \(I\) or \(-I\), and conjugation gives
\[
X(T)=X(0).
\]
The translation and contact set do not occur in this equation. Restricting admissible paths does not, by itself, make an endpoint-factorized state remember the path.

## 2. A conditional connection model

Let \(Q\) be a smooth finite-dimensional manifold representing a chosen regular configuration space, and let
\[
A\in\Omega^1(Q;\mathfrak{su}(2))
\]
be a smooth \(\mathfrak{su}(2)\)-valued one-form. For a prescribed piecewise-\(C^1\) path \(q:[0,T]\to Q\), define
\[
\boxed{\dot U(t)=-A_{q(t)}(\dot q(t))U(t),\qquad U(0)=I.}
\tag{CCT.1}
\]
Set
\[
\boxed{X(t)=U(t)X(0)U(t)^\dagger,}
\tag{CCT.2}
\]
so
\[
\boxed{\dot X(t)=[-A_{q(t)}(\dot q(t)),X(t)].}
\tag{CCT.3}
\]
Since \(A\) takes values in \(\mathfrak{su}(2)\), the generator is skew-Hermitian and traceless.

This is a mathematically well-defined connection-transport framework. It is not a physically derived law for the oloid. A physically meaningful \(A\) would need to be a globally and frame-consistently defined one-form on the actual admissible configuration space, with appropriate behavior at contact-mode transitions.

## 3. Curvature and local holonomy

With the sign convention in (CCT.1), define
\[
\boxed{F_A=dA+A\wedge A.}
\tag{CCT.4}
\]
In local coordinates \(q^i\), with \(A=A_i\,dq^i\),
\[
(F_A)_{ij}=\partial_iA_j-\partial_jA_i+[A_i,A_j].
\]
For a sufficiently small loop based at \(q_0\) and spanning an oriented area bivector \(\Sigma\), the local holonomy expansion is
\[
\boxed{U_\gamma=I-F_A(q_0)(\Sigma)+O(\varepsilon^3),}
\tag{CCT.5}
\]
where the sign is fixed by the stated transport and loop-orientation conventions.

Consequences:

- If \(F_A=0\) on a simply connected regular region, contractible loops have trivial holonomy in a suitable gauge.
- Nonzero curvature permits path-dependent loop transport.
- A flat connection on a non-simply-connected space may still have global holonomy around noncontractible loops.
- Nontrivial holonomy changes \(X\) only if its adjoint action is nontrivial; central holonomy \(U=\pm I\) acts trivially by conjugation.

## 4. Explicit existence example

On a coordinate patch with coordinates \((x,y)\), let
\[
T_3=-\frac{i}{2}\sigma_3,\qquad A=\kappa xT_3\,dy,
\]
where \(\kappa\in\mathbb R\). Then \(A\) is \(\mathfrak{su}(2)\)-valued and
\[
F_A=dA+A\wedge A=\kappa T_3\,dx\wedge dy,
\]
because \(A\wedge A=0\) in this one-generator example.

For a positively oriented rectangle of signed area \(S\), the loop transport under (CCT.1) is
\[
U_\gamma=\exp(-\kappa S T_3).
\]
Unless this element is central, its adjoint action changes matrices that do not commute with \(T_3\), although the base point returns to its starting value.

This is an existence example showing that a connection can encode path dependence. It does not assign physical meaning to \(A\), \(\kappa\), or the coordinate plane for an oloid.

## 5. Endpoint-factorization proposition

**Proposition 5.1 — Endpoint-factorization limitation.** Suppose an internal state is defined solely by the endpoint of a group path through a representation, \(X(t)=\rho(g(t))X_0\), or by the corresponding conjugation action. If \(g(T)=g(0)\), then \(X(T)=X(0)\). Such a model cannot distinguish two paths with the same endpoint group element.

**Proof.** Directly,
\[
X(T)=\rho(g(T))X_0=\rho(g(0))X_0=X(0).
\]
For a closed \(SO(3)\) path, the \(SU(2)\) lift may return with sign \(-1\), but conjugation by \(-I\) equals conjugation by \(I\). \(\square\)

This is a limitation of endpoint-only transport, not a no-go theorem for all possible path-dependent extensions.

## 6. Curvature criterion

**Proposition 6.1 — Local path dependence from curvature.** If \(F_A(q_0)\) is nonzero on some two-plane in \(T_{q_0}Q\), sufficiently small generic loops tangent to that plane have nontrivial leading-order holonomy. If the resulting holonomy is noncentral, its conjugation action changes at least some \(X\in M_2(\mathbb C)\).

**Proof.** The small-loop expansion (CCT.5) has a leading term proportional to curvature evaluated on the oriented area bivector. For nonzero curvature this term is nonzero for sufficiently small generic loops. A noncentral \(SU(2)\) element does not commute with every \(2\times2\) complex matrix; choose \(X\) that does not commute with it. \(\square\)

Nonzero curvature is a local mechanism for path dependence. It does not prove that a physical oloid trajectory realizes the required loop.

## 7. Existence, uniqueness, and unitarity

**Theorem 7.1 — Global solution along a prescribed finite path.** Let \(q:[0,T]\to Q\) be piecewise \(C^1\), and let \(A\) be continuous and \(\mathfrak{su}(2)\)-valued along its image. Then
\[
\dot U=-A_q(\dot q)U,\qquad U(0)=I
\]
has a unique absolutely continuous solution on \([0,T]\), and \(U(t)\in SU(2)\).

**Proof.** Along the fixed path, \(B(t)=-A_{q(t)}(\dot q(t))\) is piecewise continuous and bounded on each compact smooth segment. The linear matrix ODE \(\dot U=BU\) has a unique absolutely continuous solution on the finite interval. Since \(B^\dagger=-B\),
\[
\frac{d}{dt}(U^\dagger U)=U^\dagger(B^\dagger+B)U=0.
\]
Since \(\operatorname{tr}B=0\),
\[
\frac{d}{dt}\det U=\det U\,\operatorname{tr}(U^{-1}BU)=0.
\]
With \(U(0)=I\), unitarity and determinant one follow. \(\square\)

**Corollary 7.2.** For every \(X_0\), the matrix \(X(t)=U(t)X_0U(t)^\dagger\) is the unique solution of (CCT.3) with initial value \(X_0\), exists on the full prescribed finite path, and preserves the Frobenius norm.

## 8. Continuous dependence on the generator

Let \(B,\widetilde B\) be integrable \(\mathfrak{su}(2)\)-valued generators, and let \(U,\widetilde U\) solve
\[
\dot U=BU,\qquad \dot{\widetilde U}=\widetilde B\widetilde U,
\qquad U(0)=\widetilde U(0)=I.
\]
Then
\[
\boxed{
\|U(T)-\widetilde U(T)\|_F
\leq\int_0^T\|B(t)-\widetilde B(t)\|_F\,dt.
}
\tag{CCT.6}
\]

**Proof.** Variation of constants gives
\[
U(T)-\widetilde U(T)=
\int_0^T U(T,s)[B(s)-\widetilde B(s)]\widetilde U(s)\,ds.
\]
The propagators are unitary, so unitary multiplication preserves Frobenius norm. The integral triangle inequality proves the bound. \(\square\)

For the induced matrix state, same-path perturbations satisfy
\[
\|X(T)-\widetilde X(T)\|_F=\|X_0-\widetilde X_0\|_F.
\]
For different generators, a Duhamel estimate gives
\[
\|X(T)-\widetilde X(T)\|_F
\leq
2\|X_0\|_F\int_0^T\|B(t)-\widetilde B(t)\|_{\mathrm{op}}\,dt.
\]
These estimates do not prove good conditioning near contact-mode transitions.

## 9. Isospectrality and invariant limits

For any solution of the connection model,
\[
X(t)=U(t)X_0U(t)^\dagger.
\]
Therefore the characteristic polynomial, eigenvalues, singular values, trace, determinant, all power traces and Frobenius norm are preserved. These are standard invariants of unitary similarity.

Path holonomy can be nontrivial while the spectrum remains fixed. Path dependence does not imply a new conserved scalar.

If a future co-moving state satisfies \(\dot Y=F(t,Y)\), then
\[
\frac{d}{dt}\operatorname{tr}(Y^k)
=k\operatorname{tr}(Y^{k-1}F(t,Y)),
\]
and
\[
\frac{d}{dt}\|Y\|_F^2
=2\operatorname{Re}\operatorname{tr}(Y^\dagger F(t,Y)).
\]
A sufficient condition for Frobenius-norm preservation is
\[
\operatorname{Re}\operatorname{tr}(Y^\dagger F(t,Y))=0
\]
along every solution. This condition alone does not establish spectral preservation. A Lax form \(\dot Y=[B(Y,t),Y]\) is a standard sufficient structure for isospectrality.

## 10. Physical selection problem

The present geometric contact model does not select a unique \(A\). A physical connection would require at least one justified principle, such as:

1. an identified internal physical degree of freedom with a derived or measured coupling;
2. a symmetry/equivariance requirement restricting admissible connection forms;
3. a variational or constitutive principle deriving transport from contact mechanics;
4. a specified bundle of internal states over the contact configuration space, with a connection derived from that bundle;
5. independent data identifying the coupling and distinguishing it from standard rigid-body transport.

Any candidate must state units, frame-transformation law, regularity at contact transitions, limiting cases and observable predictions.

## 11. Scope and status

- Endpoint no-go, curvature criterion, existence, uniqueness, unitarity, continuous dependence and unitary invariants are proved under the stated regularity and prescribed-path assumptions.
- A connection can mathematically encode path dependence.
- No unique oloid-dependent connection is selected by the current model.
- No arbitrary contact term is introduced into the core theorem model.
- No new invariant, physical law, one-way function or cryptographic hardness result is claimed.
