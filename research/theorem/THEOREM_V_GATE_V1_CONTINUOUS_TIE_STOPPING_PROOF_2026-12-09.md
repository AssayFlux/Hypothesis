# Theorem V — Continuous polynomial tie-stopping (Gate V1)

**Author:** Md Safarujjaman  
**Date:** 2026-12-09  
**Canonical branch:** Alpha  
**Disposition:** **V1 INTERNALLY PROVED; INDEPENDENT SPECIALIST REVIEW OPEN** for every nonzero real polynomial of degree at most two, including degree drops, simple/double roots, and roots at either endpoint.

## 1. Statement

Let \(\mathscr P\) be the set of nonzero real polynomials of degree at most two on \([0,1]\). For \(P\in\mathscr P\), define
\[
I(P)=\int_0^1|P(u)|^{-1/4}\,du,\qquad
A_P(x)=\frac{1}{I(P)}\int_0^x|P(u)|^{-1/4}\,du,
\qquad
\theta_P=A_P^{-1}.
\]
Then \(\theta_P:[0,1]\to[0,1]\) is an increasing \(C^1\) bijection, and
\[
\theta'_P(t)=I(P)|P(\theta_P(t))|^{1/4}.
\]
Its derivative vanishes exactly at the preimages of the zeros of \(P\). The map
\[
(P,t)\longmapsto(\theta_P(t),\theta'_P(t))
\]
is continuous in the normalized coefficient parameter and \(t\). Multiplying \(P\) by any nonzero scalar does not change \(\theta_P\).

## 2. Normalization and uniform sublevel estimate

Write \(P(u)=a_0+a_1u+a_2u^2\), allowing leading coefficients to vanish. Since scaling by a nonzero constant does not change \(A_P\), normalize
\[
a_0^2+a_1^2+a_2^2=1.
\]
The normalized coefficient sphere is compact. Finite-dimensional norm equivalence gives a constant \(c_0>0\) such that
\[
\|P\|_{L^\infty[0,1]}\ge c_0
\]
for every normalized polynomial.

For a measurable set \(E\subset[0,1]\) of measure \(m>0\), a degree-two Remez estimate gives
\[
\|P\|_{L^\infty[0,1]}
\le C\,m^{-2}\sup_E|P|.
\]
Here is the elementary degree-two argument. Choose \(x_1\in E\). Since an interval of radius \(m/5\) has length at most \(2m/5\), there is \(x_2\in E\) outside that interval. The union of the two radius-\(m/5\) intervals around \(x_1,x_2\) has measure at most \(4m/5\), so there is \(x_3\in E\) outside their union. Thus all three pairwise separations are at least \(m/5\). Lagrange interpolation at these points bounds every denominator below by \(m^2/25\), while all numerator factors on \([0,1]\) are at most one. Therefore
\[
\|P\|_\infty\le 75m^{-2}\sup_E|P|,
\]
which gives the required estimate with an absolute constant.

Apply it to \(E_\varepsilon=\{u:|P(u)|\le\varepsilon\}\). Since \(\|P\|_\infty\ge c_0\),
\[
|E_\varepsilon|\le C_1\varepsilon^{1/2}
\]
uniformly over normalized \(P\), for \(0<\varepsilon\le1\). The exponent \(1/2\) is sharp for a quadratic double root and is sufficient here.

## 3. Uniform integrability and continuity of the density

The sublevel estimate implies
\[
\sup_{P}\int_0^1|P(u)|^{-3/8}\,du<\infty.
\]
Indeed, the layer-cake formula reduces the possible divergence near zero to the integral of \(\varepsilon^{-1-3/8}\,|E_\varepsilon|\), which is bounded by a constant times \(\int_0^1\varepsilon^{-7/8}\,d\varepsilon<\infty\).

Since
\[
\bigl(|P|^{-1/4}\bigr)^{3/2}=|P|^{-3/8},
\]
the densities \(f_P=|P|^{-1/4}\) are uniformly bounded in \(L^{3/2}[0,1]\), hence uniformly integrable in \(L^1\).

If normalized \(P_j\to P\) in coefficients, then \(P_j\to P\) uniformly. The nonzero polynomial \(P\) has at most two roots, so \(f_{P_j}\to f_P\) almost everywhere outside a finite set. Uniform integrability and Vitali's theorem give
\[
\|f_{P_j}-f_P\|_{L^1}\to0.
\]
Consequently \(I(P_j)\to I(P)>0\), and
\[
\sup_{x\in[0,1]}|A_{P_j}(x)-A_P(x)|
\le \frac{\|f_{P_j}-f_P\|_1}{I(P_j)}
+\left|\frac{1}{I(P_j)}-\frac{1}{I(P)}\right|I(P)
\longrightarrow0.
\]
Thus \(A_{P_j}\to A_P\) uniformly.

## 4. Inverse continuity and differentiability at roots

Each \(A_P\) is continuous and strictly increasing from zero to one, so it is a homeomorphism. Uniform convergence \(A_{P_j}\to A_P\), with \(A_P\) strictly increasing, implies uniform convergence of inverses:
\[
\theta_{P_j}\longrightarrow\theta_P
\quad\text{uniformly on }[0,1].
\]

Away from roots of \(P\), the inverse function theorem gives
\[
\theta'_P(t)=I(P)|P(\theta_P(t))|^{1/4}.
\]
At a root \(u_0\) of multiplicity \(m\in\{1,2\}\), polynomial factorization gives
\[
|P(u)|\asymp |u-u_0|^m
\]
locally. Therefore
\[
|A_P(u)-A_P(u_0)|\asymp |u-u_0|^{1-m/4},
\]
and inversion gives
\[
|\theta_P(t)-u_0|
\asymp |t-A_P(u_0)|^{1/(1-m/4)}.
\]
The exponent is \(4/3\) for a simple root and \(2\) for a double root. Both exceed one, so \(\theta_P\) is differentiable at the corresponding inverse time with derivative zero; at endpoint roots this is the appropriate one-sided derivative. Thus \(\theta_P\in C^1([0,1])\), and the derivative formula extends continuously across every root. It vanishes exactly at the preimages of the zeros of \(P\).

## 5. Joint continuity of the derivative

For normalized \(P_j\to P\), uniform convergence of \(\theta_{P_j}\) and \(P_j\) gives
\[
P_j\circ\theta_{P_j}\longrightarrow P\circ\theta_P
\quad\text{uniformly}.
\]
The fourth-root function is uniformly continuous on bounded intervals, and \(I(P_j)\to I(P)\). Hence
\[
\theta'_{P_j}
=I(P_j)|P_j\circ\theta_{P_j}|^{1/4}
\longrightarrow
I(P)|P\circ\theta_P|^{1/4}
=\theta'_P
\]
uniformly. This proves joint continuity in the normalized coefficient parameter and time, including when the polynomial degree drops, roots merge into a double root, or roots occur at endpoints.

## 6. Use in hybrid path construction

If \(P\) is the discriminator along an orientation connector, then the reparameterized scalar path \(P(\theta_P(\chi(t)))\), with \(\chi(t)=3t^2-2t^3\), has zero time derivative at every tie time and is also paused at both endpoints. For a nonzero affine or quadratic \(P\), there are finitely many tie times. If the connector is constant with \(P\equiv0\), it must be treated as the constant path and not passed to this lemma.

This lemma is purely an analytic reparameterization result. It does not by itself prove any oloid steering or path-space classification theorem.
