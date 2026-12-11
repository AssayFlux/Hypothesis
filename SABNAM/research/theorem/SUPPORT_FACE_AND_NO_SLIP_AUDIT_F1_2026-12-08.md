# F1 — Support-Face Classification and No-Slip Compatibility

**Research area:** Convex support geometry and instantaneous contact kinematics  
**Audit date:** 2026-12-08  
**Status:** Exact results for the stated convex-hull model.

## 1. Geometric model

For unit radius, let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\qquad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
and \(B=\operatorname{conv}(C_1\cup C_2)\). Let \((R,p)\in SE(3)\) be the body-to-world pose and let \(n\) be a unit world support-plane normal. Put \(q=R^Tn\), so \(\|q\|=1\). For radius \(r>0\), define
\[
\rho_1=\sqrt{q_x^2+q_y^2},\qquad
\rho_2=\sqrt{q_y^2+q_z^2}.
\]

## 2. Support minima from first principles

The first circle has centre \(c_1=(0,-r/2,0)\) and lies in the \(xy\)-plane. If \(\rho_1>0\), its unique minimizer for \(b\mapsto q\cdot b\) is
\[
b_1=\left(-\frac{rq_x}{\rho_1},-\frac r2-\frac{rq_y}{\rho_1},0\right),
\]
with minimum
\[
m_1=-\frac r2q_y-r\rho_1.
\]
If \(\rho_1=0\), the functional is constant on the first circle and \(m_1=0\).

The second circle has centre \(c_2=(0,r/2,0)\) and lies in the \(yz\)-plane. If \(\rho_2>0\), its unique minimizer and minimum are
\[
b_2=\left(0,\frac r2-\frac{rq_y}{\rho_2},-\frac{rq_z}{\rho_2}\right),\qquad
m_2=\frac r2q_y-r\rho_2.
\]
If \(\rho_2=0\), the functional is constant on that circle and \(m_2=0\).

A linear functional has the same minimum over a set and its convex hull. Hence
\[
\boxed{h_B^-(q)=\min(m_1,m_2).}
\]

## 3. Exact exposed-face classification

Assume \(q\ne0\).

If \(\rho_1=0\), then \(q=(0,0,q_z)\) with \(q_z\ne0\). Thus \(m_1=0\) while \(m_2=-r|q_z|<0\). The first whole circle is not active; the second circle has a unique minimizer.

If \(\rho_2=0\), then \(q=(q_x,0,0)\) with \(q_x\ne0\). Thus \(m_2=0\) while \(m_1=-r|q_x|<0\). The second whole circle is not active; the first circle has a unique minimizer.

If both projected lengths are positive, each generating circle has exactly one minimizer. A strict inequality between \(m_1,m_2\) selects one point. Equality selects the convex hull of the two distinct minimizers, which is their closed line segment. The endpoints cannot coincide: a coincident point would require \(x=z=0\), which is incompatible with a nonzero unit support direction and the tie condition.

Therefore every nonzero support direction exposes exactly a point or a segment. A whole generating circle is never an active exposed face for a nonzero direction. The zero vector is excluded; it makes the entire body minimizing.

## 4. Segment length

On the tie set \(m_1=m_2\), one has
\[
\rho_2-\rho_1=q_y,\qquad
\rho_1^2+\rho_2^2=1+q_y^2.
\]
Subtracting \((\rho_2-\rho_1)^2=q_y^2\) yields
\[
\rho_1\rho_2=\frac12.
\]
For the unit-radius endpoint difference \(d=b_2-b_1\),
\[
d=\left(\frac{q_x}{\rho_1},
1+\frac{q_y}{\rho_1}-\frac{q_y}{\rho_2},
-\frac{q_z}{\rho_2}\right).
\]
Using \(q_x^2=\rho_1^2-q_y^2\), \(q_z^2=\rho_2^2-q_y^2\), \(\rho_2-\rho_1=q_y\), and \(\rho_1\rho_2=1/2\), direct expansion gives
\[
\|d\|^2
=3-q_y^2\left(\frac1{\rho_1}-\frac1{\rho_2}\right)^2
+\frac{q_y^4}{\rho_1^2\rho_2^2}
=3.
\]
For radius \(r\), the segment length is exactly \(r\sqrt3\). This is a known oloid geometric property, not claimed as novel.

## 5. Signed support gap

For the plane \(n\cdot x=0\), a body point has world position \(x=Rb+p\). The minimum signed normal coordinate over the body is
\[
\boxed{g(R,p;n)=n\cdot p+h_B^-(R^Tn).}
\]
With positive \(g\) meaning separation, nonpenetration is \(g\ge0\) and contact is \(g=0\). For a plane \(n\cdot x=c\), with unit \(n\), the gap is \(n\cdot p-c+h_B^-(R^Tn)\).

## 6. Point and segment no-slip compatibility

The spatial twist convention is
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s.
\]
For a material body point \(b\), \(x=Rb+p\) and
\[
\dot x=\omega_s\times x+v_s.
\]
At one point contact \(x_0\), no-slip determines
\[
v_s=-\omega_s\times x_0
\]
for any supplied instantaneous \(\omega_s\).

For a segment with endpoints \(x_0,x_1\), imposing no-slip at both endpoints gives
\[
v_s+\omega_s\times x_0=0,\qquad
v_s+\omega_s\times x_1=0.
\]
Subtracting yields
\[
\omega_s\times(x_1-x_0)=0.
\]
Conversely, if this condition holds and \(v_s=-\omega_s\times x_0\), then for \(x(\lambda)=x_0+\lambda(x_1-x_0)\),
\[
v_s+\omega_s\times x(\lambda)
=(v_s+\omega_s\times x_0)+\lambda\omega_s\times(x_1-x_0)=0.
\]
Thus no-slip over the entire straight segment is equivalent to angular velocity being parallel to the segment, with the translation fixed by either endpoint. The zero angular velocity is included.

These are instantaneous kinematic constraints. They do not determine \(\omega_s(t)\), friction forces, or force-driven reachability.

## 7. Positive homogeneity and scale consistency

For every \(\lambda>0\),
\[
h_B^-(\lambda q)=\lambda h_B^-(q).
\]
The support minimizers depend on the direction of \(q\), not its positive scale. Consequently, an exact support-face classification cannot change under \(q\mapsto\lambda q\) for nonzero \(q\). Any numerical implementation using tolerances must scale its degeneracy and tie thresholds with \(\|q\|\); an absolute threshold independent of \(\|q\|\) can violate this homogeneity near zero.

## 8. Audit disposition

| Result | Status |
|---|---|
| Circle support minima and minimizers | Re-derived exactly |
| Convex-hull support minimum | Re-derived exactly |
| Point/segment exposed-face classification | Proved for every nonzero direction, including zero-projection cases |
| Constant segment length \(r\sqrt3\) | Re-derived exactly |
| Signed support gap | Re-derived under normalized plane convention |
| Point no-slip compatibility | Re-derived exactly |
| Segment no-slip iff angular velocity is parallel to segment | Re-derived exactly |
| Numerical near-tie error bound | Not established |

No force-driven dynamics, friction law, impact law, hybrid path classification, novelty or cryptographic claim follows from this result.
