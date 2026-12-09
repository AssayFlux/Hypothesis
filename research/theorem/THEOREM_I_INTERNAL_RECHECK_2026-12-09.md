# Theorem I — independent-style internal mathematical recheck

**Author:** Md Safarujjaman  
**Review date:** 9 December 2026  
**Scope:** support-face classification for the convex hull of two equal-radius perpendicular circles.  
**Review class:** internal adversarial re-derivation; not an external mathematician's review.

## 1. Exact model

For radius r>0, let
\[
C_1=\{(X,Y,0):X^2+(Y+r/2)^2=r^2\},\qquad
C_2=\{(0,Y,Z):(Y-r/2)^2+Z^2=r^2\},
\]
and B=conv(C1 union C2). Let q=(a,b,c) be any nonzero support direction. Set
\[
\rho_1=\sqrt{a^2+b^2},\qquad \rho_2=\sqrt{b^2+c^2}.
\]

## 2. Circle support minima

On C1, write a point as (0,-r/2,0)+r(u,v,0), with u^2+v^2=1. The linear functional is -rb/2+r(au+bv). If rho1>0, Cauchy–Schwarz gives the unique minimum at (u,v)=(-a/rho1,-b/rho1), with value -rb/2-rho1 r. If rho1=0, then a=b=0 and the functional is constant zero on C1.

On C2, write a point as (0,r/2,0)+r(0,u,v), with u^2+v^2=1. If rho2>0, the unique minimum is attained at (u,v)=(-b/rho2,-c/rho2), with value rb/2-rho2 r. If rho2=0, the functional is constant zero on C2.

Thus the minima used in the canonical proof record are correct, including the zero-projection cases.

## 3. Passing to the convex hull

For any linear functional L, inf over conv(C1 union C2) equals min(inf over C1, inf over C2). The minimizing face of the convex hull is the convex hull of the minimizing subsets of the generating union. This gives:
- if one circle has strictly smaller minimum, its minimizing subset is a single point unless its projection is zero;
- if a projection is zero, the corresponding circle minimum is zero, while the other circle has a strictly negative minimum for q nonzero, so the constant-on-circle case is never the active support face;
- if the two minima are equal, neither projection can vanish, so both generating-circle minimizers are unique and the exposed face is their connecting segment.

The two minimizers cannot coincide: a common point would lie in both coordinate planes, hence on their common y-axis; the tie equality at such a point would force b=0, while a nonzero unit direction with a=c=0 has b nonzero. The same argument applies to any nonzero scale.

Therefore the point-or-segment classification follows for every nonzero support direction. The zero vector is correctly excluded because every point minimizes the zero functional.

## 4. Tie-set and segment-length algebra

On equality of the two minima, rho2-rho1=b and rho1^2+rho2^2=a^2+2b^2+c^2=||q||^2+b^2. For a unit direction this is 1+b^2. Multiplying the sum and difference identities gives rho1 rho2=1/2. The endpoint difference is
\[
d=\left(\frac a{\rho_1},\ 1+\frac b{\rho_1}-\frac b{\rho_2},\ -\frac c{\rho_2}\right).
\]
Since rho2-rho1=b, one has 1/rho1-1/rho2=b/(rho1 rho2)=2b, so the middle coordinate is 1+2b^2. Also
\[
\frac{a^2}{\rho_1^2}=1-\frac{b^2}{\rho_1^2},\qquad
\frac{c^2}{\rho_2^2}=1-\frac{b^2}{\rho_2^2}.
\]
Using rho1 rho2=1/2 and rho1^2+rho2^2=1+b^2 gives
\[
\|d\|^2=2- b^2\left(\frac1{\rho_1^2}+\frac1{\rho_2^2}\right)+(1+2b^2)^2=3.
\]
Thus the segment length is r sqrt(3). This is an established oloid geometric property and is not claimed as a novel result.

## 5. Scope and disposition

**Internal recheck finding:** no algebraic or logical defect was found in the point-or-segment support-face argument or the constant segment-length calculation, under the declared equal-radius perpendicular-circle model. The zero-projection cases are essential and are handled correctly by comparing the inactive zero minimum with the strictly negative minimum on the other circle.

**Not checked by this note:** exhaustive novelty/priority, numerical near-tie error bounds, force-driven rolling, impact/friction laws, and any extension to other bodies. The support-face result should be presented as a model-specific theorem whose geometry is substantially established prior art, not as a claim to have discovered the oloid.

**External review:** not obtained. This is an internal re-derivation only.

## 6. Canonical source records

- `research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md`
- `mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md`, E01–E09
- `mathematics/FOUNDATIONS_AND_CONVENTIONS.md`
- `mathematics/THEOREM_SERIES.md`, Theorem I

## Quantitative near-tie branch stability — 9 December 2026

For \(\Delta_r(q)=r(B-A-y)\), the functions \(A(q)=\|\pi_1q\|\), \(B(q)=\|\pi_2q\|\), and \(y\) are each 1-Lipschitz on \(S^2\). Therefore \(\Delta_r\) is \(3r\)-Lipschitz. If \(|\Delta_r(q)|>3r\delta\), the active circle is unchanged for every \(q'\in S^2\) with \(\|q-q'\|\le\delta\). The proof remains valid at \(A=0\) or \(B=0\), but it certifies only the active branch, not the location of the active minimizer.

The standalone deterministic regression checks 20,000 direction pairs and 19,222 perturbations satisfying the margin condition, with no bound or sign failures. Source: manuscripts/Mathematical-Verification/test_theorem_i_near_tie.py.
