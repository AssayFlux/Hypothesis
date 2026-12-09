# F3 point/segment switching and regularity audit

**Audit date:** 2026-12-08  
**Status:** exact first-order junction obstruction and second-order local grazing freedom re-derived; global continuation and multi-switch classification remain open

## 1. Discriminator and tie geometry

Let
\[
\Delta(q)=m_1(q)-m_2(q)=B-A-y,\quad
A=\sqrt{x^2+y^2},\quad B=\sqrt{y^2+z^2},
\quad q=(x,y,z)\in S^2.
\]
On the tie set \(\Delta=0\), the segment direction is
\[
d=\left(\frac{x}{A},1+\frac yA-\frac yB,-\frac zB\right).
\]
Away from zero projected radii, the ambient gradient is
\[
\nabla\Delta=
\left(-\frac{x}{A},\frac yB-\frac yA-1,\frac zB\right).
\]
This is exactly \(-d\) on the tie set. Since \(d\cdot q=0\), the gradient is tangent to the sphere there and equals the intrinsic spherical gradient. Also \(\|d\|=\sqrt3\), so \(\|q\times d\|^2=3\).

For body angular velocity \(w=R^T\omega_s\),
\[
\dot q=-w\times q.
\]
Therefore, at a tie state,
\[
\dot\Delta
=\nabla\Delta\cdot\dot q
=(-d)\cdot(-w\times q)
=w\cdot(q\times d).
\]

## 2. Necessary first-order condition for a globally \(C^1\) point/segment junction

On a positive-duration segment interval, no-slip requires
\[
w=\kappa d
\]
for some scalar \(\kappa\). Thus
\[
\dot\Delta=\kappa d\cdot(q\times d)=0.
\]
If the pose path is globally \(C^1\), its angular velocity has a common limit from both sides of a junction. The common limit must satisfy the segment-side constraint, so the point-side limit must also have \(\dot\Delta=0\).

Consequently, a point-side approach with nonzero transversal \(\dot\Delta\) cannot be joined to a positive-duration segment interval by a globally \(C^1\) pose path. This is a necessary condition; it does not assert that every tangent point-side control has a global continuation.

A piecewise-\(C^1\) path with an allowed one-sided velocity corner is a different admissibility class. An isolated point-to-point switch may retain continuous pose and no pose reset while its one-sided translational derivatives differ. It must not be described as a globally \(C^1\) point/segment junction.

## 3. Second-order grazing departure

At a tie state, choose a point-side control with the segment-compatible initial value
\[
w(0)=\kappa d.
\]
Then \(\dot\Delta(0)=0\). For a \(C^2\) support-direction curve,
\[
\ddot\Delta
=\dot q^T(D^2\Delta)\dot q+\nabla\Delta\cdot\ddot q,
\qquad
\ddot q=-\dot w\times q-w\times(w\times q).
\]
At the tie, \(\nabla\Delta=-d\). The part of \(\ddot\Delta\) that depends linearly on \(\dot w\) is therefore
\[
(-d)\cdot(-\dot w\times q)
=d\cdot(\dot w\times q)
=\dot w\cdot(q\times d).
\]
All other terms at the fixed tie state and fixed \(w(0)\) are independent of the chosen \(\dot w\). If
\[
\dot w(0)=\lambda(q\times d)+\text{any fixed component},
\]
the variable contribution to \(\ddot\Delta(0)\) is
\[
\lambda\|q\times d\|^2=3\lambda.
\]
Because this coefficient is nonzero, choosing sufficiently large positive or negative \(\lambda\) makes the second derivative positive or negative. Thus either local quadratic departure side can be selected while \(w(t)\) remains continuous at the transition. The angular acceleration may jump or be prescribed differently; global \(C^2\) regularity is not asserted.

At \(t=0\), \(w(0)=\kappa d\) is parallel to the tie segment, so both active endpoint no-slip equations give the same translational derivative. For \(t>0\), once \(\Delta\) has a definite sign, the corresponding point generator is uniquely active and the point-contact translation law applies. This establishes local kinematic feasibility of a grazing switch under the prescribed-control model, not global reachability.

## 4. Pose transition and mode semantics

The pose transition map is the identity:
\[
(R^+,p^+)=(R^-,p^-).
\]
There is no orientation reset, translation reset, impulse law or hidden mode coordinate. The mode is recomputed from the sign of \(\Delta(R^Tn)\). A positive-duration segment interval must remain on \(\Delta=0\) and satisfy the segment tangent constraint at every time. A point interval is in the corresponding strict-sign region except at its boundary.

The local switching calculation does not imply that arbitrary tie states can be extended into segment-flow arcs. Such an arc must follow the one-dimensional integral curve of the segment vector field. Nor does local grazing feasibility prove global continuation through multiple switches.

## 5. Audit disposition

The switch conditions above are necessary regularity constraints for the declared model. They do not establish that arbitrary tie crossings can be continued as positive-duration segment trajectories, nor do they classify the full hybrid path space.


## Current theorem boundary — 9 December 2026

This F3 document remains a local switching and grazing-regularity audit; its statement that the local calculation alone does not classify the full path space remains correct. Theorem IV was subsequently proved by the separate Gates 5.1–5.6 construction for the declared finite-schedule, globally C1 path space. That proof does not classify arbitrary infinite-switch/Zeno schedules or establish global continuation for every possible hybrid model. See [RESEARCH_INDEX.md](../../RESEARCH_INDEX.md).
