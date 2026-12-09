# SABNAM equation-by-equation mathematical derivation and proof ledger

**Author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana (SABNAM)  
**Purpose:** Record the definitions, derivations, assumptions, proof status, and internal cross-references for every principal mathematical equation.

Each item records the formula, its derivation or proof, its assumptions, its status, and links to the authoritative mathematical documents in this repository. An independent derivation does not by itself establish novelty. This ledger does not replace the complete proof audits.

## A. Geometric definitions and support formulas

### E01. Generating circles and convex body

\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
\[
\mathcal B=\operatorname{conv}(C_1\cup C_2).
\]

**Derivation/status.** Chosen unit-radius coordinate definition of the oloid convex-hull model. For radius r, replace unit radii by r and offsets 1/2 by r/2. This is established oloid geometry, not a discovery.

**In-repository reference:** [mathematics/FOUNDATIONS_AND_CONVENTIONS.md](FOUNDATIONS_AND_CONVENTIONS.md); [research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md](../research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md).

### E02. Support direction and projected radii

For a unit plane normal n and pose R in SO(3),
\[
q=R^Tn=(x,y,z),\quad \|q\|=1,\quad
A=\sqrt{x^2+y^2},\quad B=\sqrt{y^2+z^2}.
\]

**Proof/status.** Rotations preserve Euclidean norm, so q is unit. A and B are the lengths of the projections onto the two generating-circle planes. Definitions.

### E03. The two support minima

\[
m_1(q)=-\frac y2-A,\quad m_2(q)=\frac y2-B,\quad
h^-_{\mathcal B}(q)=\min(m_1,m_2).
\]

**Derivation.** A linear functional on a unit circle has minimum equal to its centre contribution minus the norm of its projected coefficient vector. On C1 the centre contribution is -y/2 and the projected norm is A. On C2 these are y/2 and B. A linear functional has the same minimum on a convex hull as on its generating set, so take the smaller value.

**Status.** Exact model-specific derivation; the oloid itself is established prior art.  
**In-repository references:** [research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md](../research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md), §2.

### E04. Active support points

When A,B are positive,
\[
b_1=(-x/A,-1/2-y/A,0),\quad
b_2=(0,1/2-y/B,-z/B).
\]

**Proof.** The unique minimizer of a nonzero linear functional u·s on a unit circle is -u/||u||. Apply this to projected coefficient vectors (x,y) and (y,z), then add circle centres. If A=0, the first circle has minimum 0 while the second has strictly negative minimum; if B=0, the second is inactive. Thus zero-projection degeneracies do not create an active whole circle for nonzero q.

**Status.** Proved for the declared model.  
**In-repository references:** [research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md](../research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md), §§2–3.

### E05. Support discriminator and contact strata

\[
\Delta(q)=m_1-m_2=B-A-y.
\]

Strict Δ<0 selects b1; strict Δ>0 selects b2; Δ=0 selects [b1,b2].

**Proof.** This is direct comparison of the two minima. At equality, the minimizing face of the convex hull is the convex hull of the two active minimizers, hence their joining segment.

**Status.** Proved for the specified support model.

### E06. Point-or-segment exposed-face theorem

**Claim.** Every nonzero support direction exposes either one point or one segment; it never exposes an entire generating circle.

**Proof.** If A,B>0, each generating circle has one unique minimizer. Strict comparison selects one point; equality selects the segment between them. If A=0, then x=y=0 and z≠0, so m1=0 and m2=-|z|<0; C1 is inactive. If B=0, then y=z=0 and x≠0, so m2=0 and m1=-|x|<0; C2 is inactive. These exhaust the degeneracies.

**Status.** Proved model-specific proposition, not a new general convex-geometry theorem.  
**In-repository references:** [research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md](../research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md), Theorem 1.

### E07. Tie-set algebraic identities

On Δ=0,
\[
B-A=y,\qquad AB=\frac12.
\]

**Proof.** The first identity is the tie equation. Since q is unit,
\[
A^2+B^2=x^2+z^2+2y^2=1+y^2.
\]
Substitute B=A+y:
\[
A^2+(A+y)^2=1+y^2
\Rightarrow 2A(A+y)=1
\Rightarrow AB=\frac12.
\]

**Status.** Exact algebraic consequences of the unit-sphere constraint and tie equation.

### E08. Segment direction, orthogonality and length

\[
d=b_2-b_1=
\left(\frac{x}{A},1+\frac yA-\frac yB,-\frac zB\right),
\]
\[
d\cdot q=0,\qquad \|d\|=\sqrt3.
\]

**Orthogonality proof.**
\[
d\cdot q=\frac{x^2}{A}+y+\frac{y^2}{A}
-\frac{y^2}{B}-\frac{z^2}{B}
=A-B+y=0.
\]
Use x²+y²=A², y²+z²=B² and B-A=y.

**Length proof.** Expand ||b2-b1||², substitute x²=A²-y², z²=B²-y², B-A=y and AB=1/2; simplification gives 3. At radius r, length is r√3.

**Status.** Proved; constant segment length is also reported in oloid literature and is not a novelty claim.  
**In-repository references:** [research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md](../research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md), Corollary 1.

### E09. Support gap and contact equation

\[
g(R,p;n)=n\cdot p+h^-_{\mathcal B}(R^Tn).
\]

Contact is g=0; nonpenetration is g≥0 under the declared sign convention.

**Proof.** The lowest world-space height of RB+p in direction n is n·p+min over b in B of (Rᵀn)·b. This is the displayed support expression.

**Status.** Definition derived from the support function.

## B. Rigid-pose and no-slip formulas

### E10. Spatial twist convention

\[
\dot T T^{-1}=
\begin{pmatrix}\widehat{\omega_s}&v_s\\0&0\end{pmatrix},
\quad
\dot R=\widehat{\omega_s}R,\quad
\dot p=\omega_s\times p+v_s.
\]

**Proof.** Differentiate the homogeneous pose matrix and multiply by T⁻¹. This is the spatial, not body, twist convention. A body-twist substitution requires the SE(3) adjoint map.

**Status.** Standard rigid-body kinematics.  
**In-repository references:** [mathematics/ALGEBRAIC_STATE_TRANSPORT.md](ALGEBRAIC_STATE_TRANSPORT.md); [research/theorem/CONVENTION_AUDIT_F0_2026-12-08.md](../research/theorem/CONVENTION_AUDIT_F0_2026-12-08.md).

### E11. Material-point velocity and point no-slip

For body-fixed b, x=Rb+p and
\[
\dot x=\omega_s\times x+v_s.
\]
At point contact x0,
\[
v_s=-\omega_s\times x_0,\qquad
\dot p=-\omega_s\times Rb_0.
\]

**Proof.** Differentiate x=Rb+p, substitute E10, and impose zero contact-point velocity. Substitute x0=Rb0+p to cancel the p terms.

**Status.** Standard kinematic derivation.  
**In-repository references:** [research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md](../research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md); [mathematics/LOCAL_POINT_CONTACT_CONNECTION.md](LOCAL_POINT_CONTACT_CONNECTION.md).

### E12. Segment no-slip compatibility

For world segment endpoints x0,x1 and dw=x1-x0,
\[
\omega_s\times d_w=0,\qquad v_s=-\omega_s\times x_0.
\]

**Proof.** No-slip at both endpoints gives v_s+ω_s×xj=0. Subtract to obtain ω_s×dw=0. Conversely, for x(λ)=x0+λdw, the residual is
\[
v_s+\omega_s\times x(\lambda)
=(v_s+\omega_s\times x_0)+\lambda(\omega_s\times d_w)=0.
\]
Thus endpoint compatibility is necessary and sufficient on the entire segment.

**Status.** Proved elementary kinematic proposition.  
**In-repository references:** [research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md](../research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md), Theorem 2.

### E13. Segment twist reduction

For a support-plane segment, let d-hat=dw/||dw||:
\[
\omega_s=\nu\hat d,\quad v_s=-\nu\hat d\times x_0,\quad
\omega_s\cdot n=0,\quad v_s\in\operatorname{span}(n).
\]

**Proof.** E12 forces angular velocity parallel to the segment, which lies in n-perp. The cross product of two vectors in n-perp is parallel to n.

**Status.** Proved for the ideal segment-contact model.  
**In-repository references:** [mathematics/SUPPLEMENTARY_MODELS/REDUCED_OLOID_LAGRANGIAN.md](SUPPLEMENTARY_MODELS/REDUCED_OLOID_LAGRANGIAN.md), Proposition 1.

### E14. Translation equation in the spatial convention

\[
\dot p=-\omega_s\times Rb_0.
\]

**Proof.** Combine p-dot=ωs×p+vs with vs=-ωs×(Rb0+p); cancellation gives the result.

**Status.** Exact convention-sensitive identity.  
**In-repository references:** [mathematics/LOCAL_POINT_CONTACT_CONNECTION.md](LOCAL_POINT_CONTACT_CONNECTION.md); F0 audit.

## C. Segment-stratum flow

### E15. Tie-set differential

On Δ=0,
\[
\nabla_q\Delta=-d,\quad \dot q=-w\times q,\quad
\dot\Delta=w\cdot(q\times d),
\]
where w=Rᵀωs.

**Proof.** Differentiate Δ=B-A-y:
\[
\nabla\Delta=\left(-\frac{x}{A},\ \frac{y}{B}-\frac{y}{A}-1,\ \frac{z}{B}\right)=-d.
\]
Differentiate q=Rᵀn using R-dot=ω-hat R to get q-dot=-w×q. The chain rule and scalar triple-product identity give Δ-dot=w·(q×d).

**Correction note (2026-12-08).** The earlier ledger revision transposed the y- and z-components. The displayed gradient above is the corrected (x,y,z)-ordered expression; the independent cycle-holonomy audit records the reconciliation.

**Status.** Exact tie-stratum identity.  
**In-repository reference:** [research/theorem/SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md](../research/theorem/SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md).

### E16. First-order switch condition and grazing

For segment-compatible w=κd,
\[
\dot\Delta=\kappa d\cdot(q\times d)=0.
\]

**Proof.** The scalar triple product has two copies of d. A globally C¹ switch must have a common limiting angular velocity, so a transversal point-side approach with Δ-dot≠0 cannot match segment mode as a C¹ path. At a grazing switch w(0)=κd; the component of w-dot along q×d controls the second-order departure. Since ||q×d||²=3, either local quadratic sign can be selected.

**Status.** First-order necessity and local second-order grazing result; not a global reachability theorem. Piecewise-C¹ transversal corners are a different convention.  
**In-repository references:** [research/theorem/SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md](../research/theorem/SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md).

### E17. Segment-mode support-direction flow

For unit radius and normalized segment time τ,
\[
\frac{dq}{d\tau}=-d(q)\times q,\qquad \tau=\int\kappa\,dt.
\]

**Proof.** Segment compatibility gives body angular velocity w=κd. Substitute into q-dot=-w×q and reparameterize. The formula is restricted to the tie stratum.

**Status.** Exact derived vector field.  
**In-repository references:** [research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md](../research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md); independent segment derivation.

### E18. Segment scalar first integral

\[
\left(\frac{dy}{d\tau}\right)^2
=2-7y^2-4y^4=(1-4y^2)(2+y^2).
\]

**Derivation.** Substitute the tie identities B-A=y and AB=1/2, and x²=A²-y², z²=B²-y², into the y-component of E17. Eliminate x,z,A,B and square. The factorization is direct multiplication.

**Status.** Model-specific first integral recorded in the independent segment derivation. The full source derivation remains the controlling proof; this summary is not a substitute for checking every elimination step.

### E19. Segment orbit period

\[
P=4\int_{-1/2}^{1/2}
\frac{dy}{\sqrt{2-7y^2-4y^4}}
=2\sqrt2K(-1/8),
\]
where K(m)=∫₀^{π/2}(1-m sin²θ)^(-1/2)dθ uses parameter m.

**Proof.** Set y=(1/2)sinθ. Then
\[
2-7y^2-4y^4=\tfrac14\cos^2\theta(8+\sin^2\theta),
\quad
\frac{dy}{\sqrt{2-7y^2-4y^4}}
=\frac{d\theta}{\sqrt{8+\sin^2\theta}}.
\]
Four symmetric arcs give
\[
P=8\int_0^{\pi/2}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=2\sqrt2K(-1/8).
\]

**Status.** Exact period derivation. Do not confuse elliptic parameter m with modulus k.  
**In-repository references:** [research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md](../research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md).

### E20. Segment-direction angular rate

For world segment direction e=Rd with planar angle α,
\[
\dot\alpha=4y
\]
in normalized orbit time.

**Derivation.** Since R-dot=R d-hat and d×d=0, e-dot=R d-dot. Thus
\[
\dot\alpha=\frac{n\cdot(e\times\dot e)}{\|e\|^2}
=\frac{q\cdot(d\times\dot d)}{3}.
\]
Differentiate explicit d(q) along E17 and apply tie identities to obtain q·(d×d-dot)=12y.

**Status.** Exact identity; four-arc sign verification is retained in the source audit.  
**In-repository references:** [research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md](../research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md).

## D. Exact segment holonomy

### E21. Horizontal translation integrand

Let h(q)=q·b1=q·b2 on the tie set. Then
\[
\Pi_{n^\perp}\dot p=h(q)R\dot q,\qquad
\Delta p_\parallel=\oint h(q)R(q)\,dq.
\]

**Proof.** Write b1=hq+t with t⊥q. Since d⊥q and t⊥q, d×t is parallel to q, so its projection onto q-perp vanishes. Hence Π(q-perp)(d×b1)=h(d×q). Combine p-dot=-κR(d×b1), q-dot=-κ(d×q), and Rq=n.

On the tie set, h=m1=m2=-(1/2)√(2+y²).

**Status.** Exact reduction to a line integral.  
**In-repository references:** [research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md](../research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md).

### E22. Exact one-cycle segment translation

For reference frame R0=Ry(-π/4) at q0=(1/√2,0,1/√2),
\[
\Delta p_\parallel=
(40\pi/27,-8\pi\sqrt2/27,0),\qquad
\|\Delta p_\parallel\|=8\pi\sqrt3/9.
\]

**Proof outline.** Combine E18–E21. Put
\[
\beta(y)=\arcsin((8y^2+7)/9),\quad \beta_0=\arcsin(7/9).
\]
Integrating α-dot=4y against the first integral gives the two half-arc angle relations. Their complex exponentials sum to 2i exp(-iβ0) sinβ(y). The quarter-cycle integral reduces to
\[
-2\sqrt3 e^{i(\alpha_0-\beta_0)}
\int_0^{1/2}\frac{h(y)\sin\beta(y)}
{\sqrt{2-7y^2-4y^4}}dy
=\frac{2\pi\sqrt3}{9}e^{i(\alpha_0-\beta_0)}.
\]
Four symmetry-related lobes contribute equally. The resulting magnitude is 8π√3/9; the reference frame simplifies the direction to the vector above.

**Status.** Exact holonomy for this particular segment orbit and frame. It is part of the complete SE(3) endpoint, not an independent hidden path coordinate or a classification theorem.  
**In-repository references:** [research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md](../research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md).

### E23. Radius, phase, yaw and reversal

\[
\Delta p_\parallel(r)=r\Delta p_\parallel(1).
\]

A world-yaw change rotates the vector by that yaw; a phase shift along the same periodic horizontal lift leaves the full-cycle integral unchanged; reversal negates it; N repeated same-direction cycles give NΔp.

**Proof.** Body lengths and d scale by r. Normalized support-direction dynamics are unchanged after τ=r∫κdt, while translation differential scales by r in normalized time. Phase invariance follows from periodicity of the full-period integral. Yaw covariance follows by left multiplication. Reversal changes line-integral orientation. Repeated cycles add because SO(3) orientation closes after each cycle.

**Status.** Exact within the one-cycle segment-orbit model.  
**In-repository references:** [research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md](../research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md).

## E. Point-mode translation one-form and curvature

### E24. Point-mode translational one-form

On a smooth unique-support-point chart,
\[
\mathcal A_R(\dot R)
=-\Pi_n\left((\dot R R^T)^\vee\times Rb(R)\right).
\]
Then dp-parallel=𝒜_R(dR).

**Proof.** This is the point no-slip equation E14, projected onto the support plane. It is a translational kinematic one-form, not an SU(2) connection.

**Status.** Exact on a strict point-contact chart.  
**In-repository references:** [mathematics/LOCAL_POINT_CONTACT_CONNECTION.md](LOCAL_POINT_CONTACT_CONNECTION.md).

### E25. Local curvature and rectangle holonomy

For the declared local Euler chart R(a,b,c)=Rz(c)Ry(b)Rx(a), within the strict unique-support region,
\[
F_{ab}=0,\quad F_{bc}=0,\quad
F_{ac}=(-\cos c,-\sin c)^T.
\]
Thus F_ac(0,0,0)=(-1,0)ᵀ≠0. For a small positively oriented (a,c)-rectangle at b=0,
\[
\Delta p_\parallel=(-\epsilon\sin\delta,-\epsilon(1-\cos\delta)).
\]

**Proof.** The translation group is abelian, so F=d𝒜. Substitute the active support point into E24, compute the chart coefficients, and differentiate. Integrate curvature over the rectangle. The source audit supplies strict-chart dominance bounds; the rectangle must remain inside that chart.

**Status.** Exact local geometric-phase result. It is not a global classification or cryptographic hardness result.  
**In-repository references:** [mathematics/LOCAL_POINT_CONTACT_CONNECTION.md](LOCAL_POINT_CONTACT_CONNECTION.md), §4.1.

## F. Standard internal matrix baseline

### E26. State space and matrix algebra

The early programme used
\[
\mathcal M_m=SE(3)\times\mathbb C^m,
\]
then specialized to
\[
\mathcal M_{\rm alg}=SE(3)\times M_2(\mathbb C),\quad
X=aI_2+w\cdot\sigma.
\]

**Status.** Definitions and model choices using standard manifolds and matrix algebra; not a new algebra.  
**In-repository references:** [mathematics/FOUNDATIONS_AND_CONVENTIONS.md](FOUNDATIONS_AND_CONVENTIONS.md) and [mathematics/FOUNDATIONS_AND_CONVENTIONS.md](FOUNDATIONS_AND_CONVENTIONS.md).

### E27. SU(2) lift and commutator transport

\[
\dot U=-\frac i2(\omega_s\cdot\sigma)U,\quad
\Omega=\dot U U^\dagger,\quad \dot X=[\Omega,X].
\]
Equivalently, a-dot=0 and w-dot=ωs×w.

**Proof.** Differentiate X=UYU† with Y constant. The Pauli identity [σ(u),σ(w)]=2iσ(u×w) gives the vector equation.

**Status.** Standard SU(2)-SO(3) adjoint transport. It factors through endpoint orientation and does not store detailed contact history.  
**In-repository references:** [mathematics/ALGEBRAIC_STATE_TRANSPORT.md](ALGEBRAIC_STATE_TRANSPORT.md).

### E28. Unitary invariants and reversibility

\[
X(t_1)=QX(t_0)Q^\dagger,\quad Q\in SU(2).
\]
Trace, determinant, characteristic polynomial, eigenvalues, singular values and Frobenius norm are preserved; inverse is conjugation by Q†.

**Proof.** Unitary similarity preserves spectrum and singular values; cyclicity of trace gives trace-power invariants; Q†Q=I gives the inverse.

**Status.** Standard theorem; not a new SABNAM invariant or cryptographic property.  
**In-repository references:** [mathematics/ALGEBRAIC_STATE_TRANSPORT.md](ALGEBRAIC_STATE_TRANSPORT.md).

### E29. Contact-axis winding

For a closed, continuous, nondegenerate segment-axis loop d-hat:S¹→S¹ in the fixed support plane,
\[
W=\frac1{2\pi}\int_0^T n\cdot(\hat d\times\dot{\hat d})dt\in\mathbb Z.
\]

**Proof.** Lift the circle-valued angle continuously to φ:[0,T]→R. Closure gives φ(T)-φ(0)=2πk; the integral equals k. Degree is invariant under homotopies through closed nonzero planar loops.

**Status.** Standard degree invariant, only defined while the axis remains a closed nondegenerate loop in the fixed plane. Not defined across arbitrary mode transitions.  
**In-repository references:** [mathematics/SUPPLEMENTARY_MODELS/REDUCED_OLOID_LAGRANGIAN.md](SUPPLEMENTARY_MODELS/REDUCED_OLOID_LAGRANGIAN.md).

## G. Restricted hybrid homotopy theorem

### E30. Winding-1/winding-3 endpoint-preserving pairwise homotopy

Let \(R_0=S\), with \(S(x,y,z)=(z,-y,x)\), and define
\[
R_k(t)=Z_n(2\pi kt)R_0,\quad 0\le t\le1.
\]
For \(k=1,3\) these are strict point-mode loops with identical complete pose endpoints and zero net translation.

**Claim.** Under the globally \(C^1\), finite-schedule, prescribed-control path convention with isolated tie instants made zero-twist by the corrected inverse-singular-density reparameterization, the loops are homotopic through admissible contact paths with the complete \(SE(3)\) endpoint fixed. No positive-duration segment interval or pose reset is inserted.

**Proof structure.**
1. Construct the explicit based orientation homotopy using the unit-quaternion contraction.
2. Perturb it relative to a strict boundary collar to be transverse to the tie hypersurface, then make the projection of the tie preimage Morse. Each fixed-parameter path has finitely many simple or nondegenerate double tie zeros.
3. Use the weight \(\varpi_s(u)=|\Delta(H(s,u)^Tn)|^{-1/4}\), its normalized cumulative map and inverse. The \(L^1\)-continuity through simple and fold zeros gives a jointly continuous family of inverse time changes whose derivative vanishes at the actual tie preimages.
4. Integrate the active-point no-slip velocity. The contact gap remains zero; uniform boundedness and dominated convergence give a continuous translation lift. The zero-speed tie reparameterization makes each lifted pose globally \(C^1\).
5. The endpoint translation error \(D(s)\) is continuous, bounded and belongs to the support plane.
6. In the strict transformed point-mode chart, the exact rectangle displacement is \(H(\alpha,\delta)=\alpha v(\delta)\), where \(v(\delta)=(-\sin\delta,\cos\delta-1)\). The vectors \(v(\delta)\), \(v(2\delta)\) are independent because their determinant is \(2\sin\delta(1-\cos\delta)>0\).
7. Choose \(\delta(s)=0\) when \(D(s)=0\), and \(\delta(s)=\min(0.04,\|D(s)\|^{1/3})\) otherwise. Solve the exact two-vector correction system. The inverse-matrix estimate gives widths \(O(\|D(s)\|^{1/3})\) as \(D(s)\to0\), so the correction loops shrink continuously to the constant path at every zero of \(D\). A single finite subdivision count keeps every width inside the strict chart.
8. Reparameterize rectangle edges by a smoothstep. For \(D\ne0\), reserve a final interval of length \(\varepsilon=\min(1/2,\sqrt{\|D\|})\) for the correction, and traverse the base path on the preceding interval with \(\phi_\lambda(t)=1-(1-t)^{1+\lambda}\), \(\lambda=\|D\|/(1+\|D\|)\). This gives zero terminal twist before the correction. If \(D=0\), use the base path alone. As \(D\to0\), the correction interval and correction loops shrink to zero, while the base time change tends uniformly to the identity. Hence the family is continuous in the uniform path topology, each slice is globally \(C^1\), and the complete \(SE(3)\) endpoint is exact. At \(s=0,1\), \(D=0\), so the original boundary loops are preserved exactly.

**Status.** Proved for this specified winding-1/winding-3 pair under the stated relative-transversality/Morse hypotheses and corrected reparameterization. The complete proof is in Appendix A of the integrated manuscript and the independent proof audit. It does not classify all admissible paths, include positive-duration segment-flow intervals in the constructed homotopy, or establish universal two-component classification. External specialist review remains pending.

**In-repository references:** [research/theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md](../research/theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md); [research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md](../research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md); [research/theorem/TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md](../research/theorem/TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md).

## H. Separate models deliberately excluded from the theorem

The Alpha branch also contains reduced Lagrangian models for two distinct mass idealizations, Newton–Euler equations for supplied wrenches, a regularized finite-site compliant-contact ODE, and a frictionless instantaneous impact complementarity model. These are not part of the pure geometric hybrid path-classification theorem. They must not be silently mixed with the ideal prescribed-control no-slip model.

The supplementary algebraic state model is a standard representation framework; it does not establish a new algebra, a hard computational problem, or a cryptographic security result.

## I. Mandatory verification protocol

For every future equation, record:

1. exact in-repository document path, equation identifier, and derivation cross-reference;
2. definitions of every symbol and units/scale;
3. frame and sign conventions;
4. domain and regularity assumptions;
5. line-by-line derivation;
6. necessity and sufficiency where claimed;
7. limiting and degenerate cases;
8. independent symbolic or analytic cross-check;
9. numerical check only as supplementary evidence;
10. prior-art comparison and novelty classification;
11. status: definition, standard fact, proved model-specific result, conditional result, conjecture, refuted, or open;
12. exact downstream documents updated when the result changes.

A source formula is not promoted to a theorem until its proof has been reconstructed and checked. A numerical test is never substituted for a proof.


## H. Full fixed-endpoint hybrid path classification

### E31. Boundary-damped parameterized tie-stopping density

For the Gate 5.3 scalar tie function \(f(s,u)=\Delta(R_s(u)^Tn)\), with simple or nondegenerate-fold zeros for \(0<s<1\), define
\[
I(s)=\int_0^1|f(s,u)|^{-1/4}\,du,\qquad
d(s)=\min\{s,1-s\},
\]
\[
\alpha(s)=\frac{d(s)}{1+I(s)}\quad(0<s<1),\qquad
\alpha(0)=\alpha(1)=0,
\]
and
\[
w_s(u)=1+\alpha(s)|f(s,u)|^{-1/4},\quad
A_s(u)=\frac{\int_0^u w_s(v)\,dv}{1+\alpha(s)I(s)},\quad
\theta_s=A_s^{-1}.
\]
At the boundary parameters set \(A_s=\theta_s=\mathrm{id}\). The fold estimate makes \(I(s)\) finite and continuous on the open parameter interval. The damping bound
\[
0\le\alpha(s)I(s)\le d(s)\to0
\]
forces \(\theta_s\to\mathrm{id}\) uniformly at both boundary paths, even when their tie zeros have arbitrary order. At every interior tie, \(\theta_s'=0\); at a boundary tie, the original boundary angular velocity is already zero by Gate 5.1/HOM-13. The product angular velocity
\[
\bar\omega(s,t)=\omega(s,\theta_s(t))\theta_s'(t)
\]
is jointly continuous, including at boundary ties, because \(\theta_s'\) is uniformly bounded and the original boundary \(\omega\) vanishes there.

**Status.** Proved — Theorem IV Gate 5.4–5.5. The resulting tie-compatible family admits the continuous translation lift by Gate 3a. It does not imply derivative continuity for arbitrary uniform-\(C^0\) families.

**In-repository proof:** [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](../research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).

### E32. Exact endpoint correction and component classification

For the lifted family, the terminal discrepancy \(D(s)\in n^\perp\) is continuous and satisfies \(D(0)=D(1)=0\). In the strict chart, the two rectangle displacement vectors
\[
v(\delta)=(-\sin\delta,\cos\delta-1),\qquad v(-\delta)
\]
are linearly independent because
\[
\det(v(\delta),v(-\delta))=2\sin\delta(1-\cos\delta)>0.
\]
A fixed inverse matrix gives continuous signed rectangle widths for \(-D(s)\). Uniform finite subdivision keeps all rectangles inside the strict chart. The fixed connector and its reverse give a correction loop whose zero-vector member is the connector retrace; endpoint-pause and retrace-insertion/removal collars preserve the exact boundary paths.

**Status.** Proved — Theorem IV Gates 5.6 and equal-parity injectivity. Combined with parity invariance and both-parity representation, this yields
\[
\pi_0(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1))\cong\mathbb Z_2
\]
whenever the declared path space is nonempty.

**In-repository proof:** [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](../research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).


## I. Gate 6 topology and regularity extensions

### E33. Induced \(C^1\) and \(W^{1,p}\) topologies on the same admissible set

On the same finite-schedule globally \(C^1\) path set, use
\[
d_1(g,\tilde g)=\|g-\tilde g\|_\infty+\|\dot g-\dot{\tilde g}\|_\infty.
\]
The Gate 2 and Gate 5 homotopy stages have jointly continuous pose derivatives, so compactness of the parameter square makes the homotopy \(C^1\)-continuous. Hence it is continuous in every induced \(W^{1,p}\) norm, \(1\le p\le\infty\). Conversely, in one dimension,
\[
\|h\|_\infty\le |h(0)|+\|h'\|_{L^1},
\]
so \(W^{1,p}\)-continuity with fixed endpoints implies uniform convergence. The component relation is therefore unchanged on the same underlying set.

### E34. Correct finite-corner time change

For a finite exceptional set \(J=\{a_1,\ldots,a_m\}\subset(0,1)\), put \(a_0=0\), \(a_{m+1}=1\), and define on each interval \([a_i,a_{i+1}]\)
\[
F(u)=3u^2-2u^3,\qquad
\phi(t)=a_i+(a_{i+1}-a_i)
F\!\left(\frac{t-a_i}{a_{i+1}-a_i}\right).
\]
Then \(\phi\) is a strictly increasing \(C^1\) endpoint-fixing homeomorphism, fixes each \(a_i\), and satisfies \(\phi'(a_i)=0\). Because the actual corner times are fixed, \(g\circ\phi\) is globally \(C^1\) for a finite-piecewise-\(C^1\) path with bounded one-sided velocities. The homotopy \(\phi_s=(1-s)\mathrm{id}+s\phi\) preserves each schedule interval and all complete endpoints.

**Status.** Proved — corrected finite-corner extension. The former normalized product-integral formula is withdrawn: it need not satisfy \(\phi^{-1}(J)=J\), so it need not flatten the corners of \(g\circ\phi\).

### E35. Infinite exceptional-set preimage obstruction

For an increasing \(C^1\) homeomorphism \(\phi\) and exceptional set \(K\), the nonsmooth times of \(g\circ\phi\) lie in \(\phi^{-1}(K)\). Thus zero derivative must be established on \(\phi^{-1}(K)\), not merely on \(K\). If \(K\) has positive Lebesgue measure and \(\phi'=0\) on \(E=\phi^{-1}(K)\), the area formula gives
\[
|K|=|\phi(E)|=\int_E\phi'(t)\,dt=0,
\]
a contradiction.

**Status.** Proved obstruction. The earlier distance-to-\(K\) regularization lemma is withdrawn. Infinite-switch/Zeno regularization and classification remain open.

**Full correction:** [THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md](../research/theorem/THEOREM_IV_GATE_6_5_6_6_CLOSURE_AUDIT_2026-12-09.md).

## Whole-series equation-to-theorem control

The equation ledger supports the full Theorem I–V series, not Theorem V alone. Use the [whole-series audit](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md) to map equations E01–E09 to Theorem I, E15–E23 to Theorem II, E30 and Appendix A to Theorem III, the Theorem IV Gate 0–6 records to Theorem IV, and V1–V6 records to Theorem V. The local point-contact connection and algebraic transport sections are supporting results, not additional numbered theorems.


## J. Theorem VI — synchronized hybrid J1

For \(G=SE(3)\), finite discrete \(M=\{P_1,P_2,S\}\), and \(E=G\times M\) with
\[
d_E((g,a),(\tilde g,b))=\max\{\min(1,d_0(g,\tilde g)),\mathbf1_{a\ne b}\},
\]
the synchronized J1 metric is
\[
d_{\mathrm{hJ1}}(z,\tilde z)=\inf_{\lambda\in\Lambda}
\left(\|\lambda-\mathrm{id}\|_\infty\vee
\sup_t d_E(z(\lambda(t)),\tilde z(t))\right).
\]
If \(d_{\mathrm{hJ1}}(z_n,z)\to0\), then eventually the reduced mode words agree exactly and corresponding jump times converge. The converse holds when the same words agree and the pose components converge uniformly after the piecewise-linear switch-matching time changes. The proof is in [Theorem VI](../research/theorem/THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md). This is a topological theorem; finite regression tests are consistency checks only.


## E10. Theorem I near-tie support-margin stability

With \(\Delta_r(q)=r(B(q)-A(q)-y)\), the reverse triangle inequality for the two coordinate projections and the scalar coordinate \(y\) gives
\[
|\Delta_r(q)-\Delta_r(q')|\le 3r\|q-q'\|_2.
\]
Thus \(|\Delta_r(q)|>3r\delta\) certifies that every unit direction within chordal distance \(\delta\) has the same strict active circle. This remains valid at zero projected-radius cases, but it bounds branch identity rather than active-point coordinates. The proof is in Theorem I §6.3; deterministic regression source is test_theorem_i_near_tie.py.


## E28. Theorem II SU(2) lift convention regression

For the body-angular-velocity convention \(R'=R\widehat d\), the scalar-first quaternion lift obeys \(U'=\tfrac12 U(0,d)\). A standalone RK4 regression integrates the tie-direction ODE and this lift over \(\theta\in[0,4\pi]\), checking support return and \(U(P)=-U(0)\). The script is supplementary numerical verification, not a production integrator or a substitute for the analytic holonomy proof.



## Theorem VII — impact equations

**VII-E01.** (W=AM^{-1}A^T), with (M=M^T>0) and full-row-rank (A), is positive definite. This is the Delassus matrix for the finite normal-contact model.

**VII-E02.** The simultaneous Newton complementarity law is (0\le p\perp Wp+(1+e)g^-\ge0), with (g^-=Au^-\le0) and (e\in[0,1]). It is the KKT system of a strictly convex coercive quadratic on the nonnegative orthant, hence has a unique impulse.

**VII-E03.** The energy jump is
[
T(u^+)-T(u^-)=p^Tg^-+\tfrac12p^TWp
=\tfrac12(1-e)p^Tg^-\le0.
]
The sign uses (p\ge0), (g^-\le0). All three claims are conditional on the declared simultaneous impact law. See [Theorem VII proof dossier](../research/theorem/THEOREM_VII_MULTI_CONTACT_IMPACT_PROOF_2026-12-09.md).

## Theorem VIII — entropy equations

**VIII-E01.** Under (D\ge0) and (0<T_{min}\le T\le T_{max}<\infty),
[
T_{max}^{-1}\int_0^tD\le\int_0^tD/T\le T_{min}^{-1}\int_0^tD.
]
The inequality is pointwise comparison followed by integration. It proves finite total internal entropy production iff total dissipated energy is finite. See [Theorem VIII proof dossier](../research/theorem/THEOREM_VIII_LONG_TIME_ENTROPY_CRITERION_2026-12-09.md).

## Theorem IX — density, inertia and stability equations

**IX-E01.** For ρε=ρ0+εη, δM=∫η, δc=M₀⁻¹∫η(x-c₀), and δI=∫η(|x-c₀|²I₃-(x-c₀)(x-c₀)ᵀ). The centre-shift term vanishes at first order by the reference centre-of-mass identity.

**IX-E02.** At fixed angular momentum, differentiating (I\omega=L) gives δω=−I₀⁻¹(δI)I₀⁻¹L.

**IX-E03.** If (A_0^TP+PA_0=-Q), (P,Q>0), and (A=A_0+E), then ẋV≤-[λmin(Q)-2∥P∥₂∥E∥₂]∥x∥² for (V=x^TPx). Thus (2\|P\|_2\|E\|_2<\lambda_{min}(Q)) is sufficient for stability. See [Theorem IX proof dossier](../research/theorem/THEOREM_IX_DENSITY_INERTIA_LYAPUNOV_MARGIN_2026-12-09.md).



## Theorem VII — physical tie-segment impact closure

**VII-P01.** For the oloid tie segment, (d_w
e0) and (d_wperp n). The endpoint normal rows (a_i^T=[n^T,(r_i	imes n)^T]) satisfy (a_1-a_0=[0,(d_w	imes n)^T]
e0); because their translational blocks coincide and are nonzero, the two rows are independent.

**VII-P02.** Along (r(s)=(1-s)r_0+sr_1), the normal row and normal velocity are affine in (s). Thus endpoint closing/nonseparating inequalities extend to the whole segment.

**VII-P03.** For any nonnegative line impulse measure (mu), the moments (p_0=int(1-s)dmu), (p_1=int s,dmu) reproduce the exact generalized impulse and integrated affine Newton residual. The continuous frictionless line-contact complementarity system therefore reduces to the two-endpoint LCP at rigid-body impulse level.

See [VII physical closure proof](../research/theorem/THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md).

## Theorem VIII — rolling-resistance and thermal closure

**VIII-P01.** For (K=J(	heta)dot	heta^2/2) and generalized rolling resistance (Q_r=-c_rdot	heta), Lagrange's equation multiplied by (dot	heta) gives (dot K=	audot	heta-D), (D=c_rdot	heta^2ge0).

**VIII-P02.** For (Cdot T=D-h(T-T_a)), the body-plus-reservoir entropy production is (sigma=D/T+h(T-T_a)^2/(TT_a)ge0).

**VIII-P03.** Under (	au=0), (int Dle K(0)), (Din L^1cap L^infty), temperature is bounded above and away from zero, and the exponential thermal filter gives (T-T_ain L^2); hence total entropy is finite.

**VIII-P04.** Under maintained (dot	heta=omega_*
e0), (D_*=c_romega_*^2>0), (T_*=T_a+D_*/h), and (sigma	osigma_*>0); cumulative entropy diverges linearly.

See [VIII physical closure proof](../research/theorem/THEOREM_VIII_ROLLING_RESISTANCE_THERMAL_CLOSURE_2026-12-09.md).

## Theorem IX — density/inertia and torque-free flight stability

**IX-P01.** With baseline centre at the origin, (I_C(epsilon)=I_0+epsilonDelta I-epsilon^2(|m_eta|^2I-mm^T)/M_epsilon), where (m_eta=inteta x) and (Delta I=inteta(|x|^2I-xx^T)).

**IX-P02.** A simple principal moment has derivative (dot I_i=e_i^TDelta I e_i); at fixed angular momentum its principal-axis spin derivative obeys (dotomega_i/omega_i=-dot I_i/I_i).

**IX-P03.** For (0<I_1<I_2<I_3), torque-free spin about (I_2) has exponent (lambda=|Omega|sqrt{(I_3-I_2)(I_2-I_1)/(I_1I_3)}).

**IX-P04.** Weyl's inequality and the exact central-inertia remainder prove the gap-preservation condition (2(|epsilon||Delta I|_2+epsilon^2|m_eta|^2/M_{min})<min(I_2-I_1,I_3-I_2)).

See [IX physical closure proof](../research/theorem/THEOREM_IX_DENSITY_INERTIA_INTERMEDIATE_AXIS_CLOSURE_2026-12-09.md).
