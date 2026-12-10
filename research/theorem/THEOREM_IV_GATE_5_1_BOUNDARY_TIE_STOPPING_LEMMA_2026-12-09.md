# Theorem IV — Gate 5.1 boundary tie-stopping lemma

**Date:** 2026-12-09  
**Author:** Md Safarujjaman  
**Canonical branch:** `Alpha`  
**Disposition:** **PROVED — FINITE-SCHEDULE BOUNDARY REPARAMETERIZATION**

## 1. Scope

This note proves a boundary-path reparameterization result for the exact path space fixed in [THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md](THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md).

It does not prove Gate 5, equal-parity injectivity, or Theorem IV. It does not smooth an arbitrary orientation homotopy, and it does not assert that the scalar tie function has simple or fold zeros. Its point is precisely that no restriction on the order of an existing isolated tie zero is needed to stop the pose velocity there.

## 2. Statement

Let
\[
g(t)=(R(t),p(t)),\qquad 0\leq t\leq1,
\]
be any member of the declared finite-schedule, globally \(C^1\) hybrid path space. Let
\[
0=t_0<t_1<\cdots<t_N=1
\]
be a finite schedule partition. Let
\[
J=\{t_j: \Delta(R(t_j)^Tn)=0\}
\]
be the finite set of schedule junctions at which the support direction is tied. This includes isolated ties and the endpoints of positive-duration segment intervals, and may include 0 or 1.

There exists a strictly increasing \(C^1\) homeomorphism
\[
\phi:[0,1]\to[0,1]
\]
such that:
1. \(\phi(0)=0\), \(\phi(1)=1\);
2. \(\phi'(t_j)=0\) for every \(t_j\in J\);
3. \(g\circ\phi\) is an admissible path with the same complete \(SE(3)\) endpoints and the same oriented geometric trace;
4. the path \(g\circ\phi\) has zero pose velocity at every isolated tie time and at every schedule junction bordering a segment interval.

Moreover, \(g\) and \(g\circ\phi\) are connected by an explicit fixed-complete-endpoint homotopy through admissible paths, continuous in the uniform \(C^0\) topology.

## 3. Construction

If \(J=\varnothing\), take \(\phi(t)=t\). Otherwise list the distinct interior points of \(J\) in increasing order as
\[
0<a_1<\cdots<a_m<1,
\]
and set \(a_0=0\), \(a_{m+1}=1\). Define the smoothstep polynomial
\[
F(u)=3u^2-2u^3,\qquad 0\leq u\leq1,
\]
and, on each interval \([a_i,a_{i+1}]\), define
\[
\phi(t)=a_i+(a_{i+1}-a_i)
F\!\left(\frac{t-a_i}{a_{i+1}-a_i}\right).
\]
Since \(F(0)=0\), \(F(1)=1\), and \(F'(u)=6u(1-u)>0\) for \(0<u<1\), each interval is mapped increasingly onto itself. Also \(F'(0)=F'(1)=0\). The pieces therefore agree at every \(a_i\), with matching zero one-sided derivatives. Thus \(\phi\in C^1([0,1])\), is strictly increasing, fixes every point of \(J\) and both endpoints, and satisfies \(\phi'(a)=0\) for every \(a\in J\), including a tied endpoint.

For \(s\in[0,1]\), put
\[
\phi_s(t)=(1-s)t+s\phi(t),\qquad
g_s(t)=g(\phi_s(t)).
\]
Every \(\phi_s\) fixes each \(a_i\) and both endpoints. For \(s<1\),
\[
\phi_s'(t)=(1-s)+s\phi'(t)>0.
\]
For \(s=1\), \(\phi\) is strictly increasing by its intervalwise construction. Thus every \(\phi_s\) is an increasing endpoint-fixing homeomorphism that preserves each interval between consecutive tie times. The map \((s,t)\mapsto g_s(t)\) is continuous, and \(g_0=g\), \(g_1=g\circ\phi\).

**Correction to the withdrawn formula.** The normalized cumulative integral of \(\prod_{a\in J}(t-a)^2\) generally does not fix the points \(a\). Its zero derivative is therefore at the wrong times after composition. That formula is not used here.

## 4. Admissibility verification

Fix \(s\). Since \(\phi_s\) is an increasing homeomorphism, the inverse images under \(\phi_s\) of the finitely many schedule intervals of \(g\) form a finite schedule for \(g_s\). Strict-mode signs are preserved, and a segment interval is mapped to a segment interval. No new switches or tie components are created.

The chain rule gives
\[
\dot R_s(t)=\dot R(\phi_s(t))\,\phi_s'(t),\qquad
\dot p_s(t)=\dot p(\phi_s(t))\,\phi_s'(t).
\]
Consequently the spatial angular velocity is
\[
\omega_s(t)=\omega(\phi_s(t))\,\phi_s'(t).
\]
On a strict point interval, multiplying the original point no-slip equation by the nonnegative scalar \(\phi_s'(t)\) gives exactly the point no-slip equation for \(g_s\). On a segment interval, both the segment angular constraint and its endpoint translation equation are preserved by the same scalar multiplication.

At any tie time of \(g_s\), the corresponding time \(u=\phi_s(t)\) is a tie time of \(g\). The original instantaneous compatibility equations are
\[
\omega(u)\times R(u)d_r(q(u))=0,\qquad
\dot p(u)=-\omega(u)\times R(u)b_{1,r}(q(u)).
\]
Multiplication by \(\phi_s'(t)\) preserves both equations. This also covers schedule junctions and path endpoints. Thus every \(g_s\) satisfies the instantaneous tie rule. Composition of a \(C^1\) path with a \(C^1\) map is \(C^1\), so global regularity is preserved. Finally, \(\phi_s(0)=0\) and \(\phi_s(1)=1\), hence the complete endpoint poses are unchanged.

At \(s=1\), if \(t\) is the unique preimage of a junction \(a\in J\), then \(\phi(t)=a\) and \(\phi'(t)=0\). Therefore
\[
\dot R_1(t)=0,\qquad \dot p_1(t)=0.
\]
In particular, the pose velocity vanishes at every isolated tie and at each endpoint of a positive-duration segment interval. No assumption on the order of vanishing of \(t\mapsto\Delta(R(t)^Tn)\) is used.

## 5. Topological and boundary consequences

The map \(s\mapsto g_s\) is continuous in the uniform pose metric: the map \((s,t)\mapsto g(\phi_s(t))\) is continuous on the compact square, hence uniformly continuous. It is a fixed-complete-endpoint homotopy in the declared path-space topology.

The construction changes only the time parameter. It does not alter the image of the pose path, the order in which the trace is traversed, the contact constraint, or either complete endpoint. Thus it can be used as an admissible preliminary collar on either boundary path in a later equal-parity construction. The original boundary paths are recovered at the outer ends of those collars; they are not silently replaced.

## 6. Gate disposition and limitation

**Gate 5.1 is closed for the specific task of boundary tie-stopping by admissible time reparameterization.** Arbitrary finite-order isolated ties require no simple-zero/fold-zero hypothesis for this operation.

The following remain open and are not implied:
- construction of a relative orientation homotopy between arbitrary equal-parity boundary paths;
- relative genericity/finite-slice control for the interior of that homotopy;
- joint continuity of the angular velocity in the homotopy parameter;
- a parameterized translation lift and exact endpoint correction for the resulting family.

The preceding OPEN disposition is historical and was superseded on 9 December 2026 by the completed Gates 5.2–5.6 proof. Gate 5 and Theorem IV are now recorded as proved at the exact scope in [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).
