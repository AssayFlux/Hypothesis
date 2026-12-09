# Theorem VII — physical segment-impact closure for the oloid support face

**Author:** Md Safarujjaman  
**Branch:** Alpha  
**Status:** Analytic closure proved for the declared frictionless rigid-body line-contact model. Material compliance, tangential friction and impact experiments are not claimed.

## 1. Purpose and model

The earlier finite-contact theorem left open whether the oloid tie-face actually supplies an independent contact system. This note closes that specific geometric gate.

Let the body be the convex hull in Theorem I. At a tie direction \(q=R^Tn\), the exposed support face is the non-degenerate body segment with body-frame endpoints \(b_0,b_1\). Let \(r_i=R(b_i-c)\) be the endpoint vectors from the centre of mass, where \(c\) is the body-frame centre of mass, and let \(n\) be the fixed unit plane normal. The tie-face identity gives
\[
d_w=r_1-r_0=R(b_1-b_0),\qquad d_w\cdot n=0,\qquad |d_w|=\sqrt3\,r>0.
\]

Use the generalized centre-of-mass velocity \(u=(v_C,\omega)\in\mathbb R^6\) and
\[
M_6=\begin{pmatrix}m\mathrm{Id}_3&0\\0&I_C\end{pmatrix}>0.
\]
The normal velocity at a point with centre-relative vector \(r\) is
\[
v_n(r)=n\cdot(v_C+\omega\times r)
=\begin{bmatrix}n^T&(r\times n)^T\end{bmatrix}u.
\]
Thus the endpoint contact rows are \(a_i^T=[n^T,(r_i\times n)^T]\), and \(A\) is the two-row matrix with rows \(a_0^T,a_1^T\).

## 2. Geometric rank lemma

Since
\[
a_1^T-a_0^T=[0,(d_w\times n)^T],
\]
and \(d_w\ne0\), \(d_w\perp n\), we have \(d_w\times n\ne0\). Each row has the same nonzero translational block \(n^T\), while their difference has zero translational block and nonzero rotational block. Therefore the two rows are linearly independent:
\[
\operatorname{rank}A=2.
\]
Because \(M_6>0\), the Delassus matrix
\[
W=AM_6^{-1}A^T
\]
is positive definite. This proves the rank hypothesis required by Theorem VII for the two distinct endpoints of every non-degenerate tie segment. It is not an assumption about generic random contact rows.

## 3. Exact reduction of a frictionless line-pressure impulse

Parameterize the exposed segment by
\[
r(s)=(1-s)r_0+sr_1,\qquad 0\le s\le1.
\]
Its normal-velocity row is affine:
\[
a(s)^T=(1-s)a_0^T+sa_1^T,\qquad
g^\pm(s)=(1-s)g^\pm_0+sg^\pm_1.
\]
Consequently, endpoint inequalities \(g^-_0,g^-_1\le0\) imply closing velocity at every point of the line; and endpoint inequalities \(h_0,h_1\ge0\) imply \(h(s)\ge0\) throughout the line for every affine \(h\).

Let \(\mu\) be any finite nonnegative normal-impulse measure on the segment. Define its endpoint barycentric moments
\[
p_0=\int_0^1(1-s)\,d\mu(s),\qquad
p_1=\int_0^1s\,d\mu(s).
\]
Then \(p_0,p_1\ge0\), and its generalized impulse is exactly
\[
\int_0^1a(s)\,d\mu(s)=a_0p_0+a_1p_1.
\]
Likewise, for the affine Newton residual \(h(s)=g^+(s)+e g^-(s)\),
\[
\int_0^1h(s)\,d\mu(s)=p_0h_0+p_1h_1.
\]
Thus the continuum line-pressure cone has exactly the same generalized-impulse image as the nonnegative endpoint-impulse cone. The two endpoint moments (and hence the rigid-body velocity jump) are unique under the LCP, but the underlying distributed pressure measure need not be unique. Under the stated rigid-body, fixed-plane, frictionless assumptions, the continuum normal complementarity law reduces without loss at the level of rigid-body impulse and post-impact normal velocity to
\[
0\le p_i\perp h_i\ge0,\quad i=0,1.
\]
Conversely, any \(p_0,p_1\ge0\) is represented by the nonnegative measure \(p_0\delta_0+p_1\delta_1\). No unproved discretization approximation is being used.

## 4. Closed physical specialization of Theorem VII

Assume both endpoints are closing at impact, \(g^-_i=a_i^Tu^-\le0\), and use one declared common Newton restitution coefficient \(e\in[0,1]\). The endpoint complementarity system is
\[
0\le p\perp Wp+(1+e)g^-\ge0,\qquad
u^+=u^-+M_6^{-1}A^Tp.
\]
The geometric rank lemma gives \(W>0\); strict convexity of
\[
\Phi(p)=\tfrac12p^TWp+(1+e)(g^-)^Tp
\]
gives one and only one impulse. The energy jump is
\[
\Delta K=\tfrac12(1-e)p^Tg^-\le0.
\]
The affine endpoint condition also guarantees the post-impact Newton residual is nonnegative over the entire segment, not merely at the endpoints. The line-contact impulse reduction above makes this a physical rigid-body line-contact specialization of the finite-contact theorem.

## 5. Precise physical boundary

The result assumes: (i) the rigid-body impulse approximation; (ii) a stationary plane; (iii) frictionless normal impulse; (iv) both ends of the tie segment are closing; (v) a common scalar restitution coefficient; and (vi) no impulsive external couple. It does not derive the restitution coefficient from material properties. It does not cover a deformable contact patch with wave propagation, tangential friction, unequal local restitution, contact loss during the impulse, or a body whose shape changes. Those require a compliant/contact-mechanics model and measurements.

The segment endpoint rows are proved independent for the stated oloid geometry. Redundant discretizations with more than two sample points, or different continuous pressure measures with the same two barycentric moments, can have nonunique pressure distributions even when the resultant rigid-body velocity jump is unique.

## 6. Prior-art boundary

The Newton restitution law, Delassus operator, and complementarity formulations are established impact mechanics, not claimed as new. Relevant sources:
- W. J. Stronge, *Impact Mechanics*, Cambridge University Press (2000), DOI [10.1017/CBO9780511626432](https://doi.org/10.1017/CBO9780511626432).
- L. Johansson, “A Newton method for rigid body frictional impact with multiple simultaneous impact points,” *Computer Methods in Applied Mechanics and Engineering* 191 (2001), 239–254, DOI [10.1016/S0045-7825(01)00272-9](https://doi.org/10.1016/S0045-7825(01)00272-9).
- “Scalar generalization of Newtonian restitution for simultaneous impact,” *International Journal of Mechanical Sciences* (2016), DOI [10.1016/j.ijmecsci.2015.08.019](https://doi.org/10.1016/j.ijmecsci.2015.11.020).

The model-specific result established here is the exact two-endpoint rank and measure-reduction argument for the oloid's tie segment. No priority claim is made for the underlying impact law.

## 7. Verification target

The separate physical regression script checks endpoint-row rank over the tie orbit, affine normal-velocity interpolation, equivalence of line-measure moments and endpoint impulses, SPD of the Delassus matrix, complementarity, and the energy inequality. It is a numerical falsification aid; the proof is Sections 2–4.
