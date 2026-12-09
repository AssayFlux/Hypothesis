# Theorem IV — Gates 5.2 and 5.3: relative orientation homotopy and tie genericity

**Date:** 2026-12-09  
**Author:** Md Safarujjaman  
**Canonical branch:** `Alpha`  
**Disposition:** **GATE 5.2 PROVED; GATE 5.3 PROVED FOR THE REDUCED BOUNDARY CLASS**

## 1. Scope and dependency

This note closes two orientation-stage obligations in the exact path-space programme. It does not prove that the resulting orientation slices are admissible hybrid pose paths: a generic orientation slice can cross the support tie with nonzero tie-normal velocity. Gate 5.4 is still required to stop those crossings, and Gates 5.5–5.6 still concern the translation lift and exact endpoint gluing.

Before applying this note to arbitrary hybrid boundary paths, apply Gate 2 to remove their positive-duration segment intervals. This gives fixed-endpoint homotopies from the original paths to paths whose tie sets consist only of finitely many isolated instants. Use those reduced paths as the two boundary paths in the orientation construction. Gate 2's homotopies are retained as the outer boundary collars when the eventual full hybrid homotopy is assembled.

Then apply Gate 5.1 to each reduced boundary path. Its orientation trace and exact endpoints are unchanged, its finite tie set is unchanged, and its pose velocity is zero at every isolated tie. In particular, for
\[
F(R)=\Delta(R^Tn),\qquad f_i(t)=F(R_i(t)),
\]
we have \(f_i'(t)=0\) at every boundary tie. The finite-schedule condition gives finitely many such ties and a constant strict-mode sign on each adjacent open interval.

## 2. Gate 5.2 — relative orientation homotopy

### Statement

Let \(R_0,R_1:[0,1]\to SO(3)\) be the two reduced, tie-stopped boundary orientation paths, with the same fixed endpoints
\[
R_0(0)=R_1(0)=A_0,\qquad
R_0(1)=R_1(1)=A_1.
\]
If their relative classes in the fundamental groupoid of \(SO(3)\) agree (equivalently, their relative parity agrees in \(\pi_1(SO(3))\cong\mathbb Z_2\)), then there exists a continuous map
\[
H:[0,1]^2\to SO(3)
\]
such that
\[
H(0,t)=R_0(t),\quad H(1,t)=R_1(t),\quad
H(s,0)=A_0,\quad H(s,1)=A_1.
\]
The boundary paths are retained exactly, not merely up to reparameterization or homotopy.

The homotopy can moreover be chosen so that every slice \(t\mapsto H(s,t)\) is \(C^1\), and \((s,t)\mapsto\partial_tH(s,t)\) is continuous. The latter is a stronger regularity choice for this construction; it is not inferred from the uniform \(C^0\) path-space topology.

### Proof

Choose a lift \(\widetilde R_0:[0,1]\to S^3\) under the double covering \(S^3\to SO(3)\). Lift \(R_1\) from the same initial lift. Equality of relative parity is exactly the statement that the two lifted paths have the same terminal point in \(S^3\). Since \(S^3\) is simply connected, these two paths are homotopic relative to their common endpoints. Projecting that homotopy to \(SO(3)\) gives the required continuous square map with all four boundary edges fixed exactly.

For the regularity refinement, use relative smoothing/approximation for maps from a compact square into a smooth manifold, keeping the prescribed boundary data fixed. The boundary data are piecewise \(C^1\) and agree at the four corners. First choose endpoint collars in the square so the two fixed endpoint edges remain constant; then smooth the interior relative to the remaining prescribed boundary curves. The approximation can be made in a tubular neighborhood and projected back to \(SO(3)\). It preserves the exact boundary values. The resulting map is continuous on the square, is \(C^1\) in \(t\) on every slice, and has jointly continuous \(t\)-derivative. No differentiability in \(s\) at the four corners is needed for the path-space homotopy definition. \(\square\)

**Gate 5.2 disposition: PROVED.** This is an orientation-only result. It does not yet impose the hybrid tie rule or construct the translation coordinate.

## 3. Tie geometry needed for Gate 5.3

The tie set \(\Sigma=\{q\in S^2:\Delta(q)=0\}\) is a compact regular one-dimensional submanifold of \(S^2\). On \(\Sigma\), the support projections are nonzero and
\[
\nabla_{S^2}\Delta=-d(q),\qquad \|d(q)\|=\sqrt3.
\]
Thus \(d\Delta\ne0\) on \(\Sigma\). Consequently
\[
\mathscr S=F^{-1}(0)\subset SO(3)
\]
is a compact regular hypersurface in a neighborhood of all zeros of \(F\). There is a smooth vector field \(W\) on a neighborhood of \(\mathscr S\) with
\[
dF_R(W_R)=1.
\]
For example, use the normalized gradient of \(F\) in a Riemannian metric on a sufficiently small neighborhood of \(\mathscr S\).

## 4. Gate 5.3 — relative tie genericity

### Statement

For the relative orientation homotopy of Gate 5.2, with the reduced finite-schedule boundary paths tie-stopped as above, the interior may be chosen so that:

1. every boundary tie is confined to the prescribed boundary/corner collar;
2. in the open square, \(F(H(s,t))=0\) is a regular one-dimensional set;
3. on the boundary collars, each sign-changing boundary tie continues into the collar as a simple slice zero, while each same-side isolated boundary tie is pushed off the zero set for every positive collar parameter;
4. away from the boundary collars, the projection
   \[
   \pi(s,t)=s
   \]
   restricted to the zero curve is a Morse function with finitely many critical points;
5. every slice has finitely many tie times. At a regular parameter the slice zeros are simple; at a critical parameter the only interior degeneracy is a nondegenerate fold.

This is a statement about the orientation family and the scalar tie function. It is not yet the admissible hybrid homotopy required by Theorem IV.

### 4.1 Boundary collar construction

Fix one boundary path \(R_i(t)\) and one of its finitely many isolated tie times \(t=\tau\). On each adjacent strict interval, \(f_i(t)=F(R_i(t))\) has a fixed nonzero sign.

There are three cases.

**(a) Sign-changing interior tie.** If the signs on the two sides differ, choose a small smooth local model
\[
h(t)=c(t-\tau)
\]
with the sign of \(c\) chosen to agree with the two adjacent signs. Since Gate 5.1 gives \(f_i'(\tau)=0\), the interpolation
\[
f_{i,\lambda}(t)=(1-\lambda)f_i(t)+\lambda h(t),
\qquad 0\leq\lambda\leq1,
\]
has exactly the same zero \(t=\tau\), no extra zero nearby, and
\[
\partial_t f_{i,\lambda}(\tau)=\lambda c\ne0
\quad (\lambda>0).
\]
Thus the tie is simple on every positive collar slice.

**(b) Same-side isolated tie.** If the signs on the two sides agree and equal \(\sigma\in\{-1,+1\}\), choose \(h(t)=\sigma c\) with \(c>0\). Both \(f_i\) and \(h\) have sign \(\sigma\) off the tie, so their convex interpolation has no zero for \(\lambda>0\). The boundary tangency is pushed into the strict side and disappears immediately in the collar.

**(c) Endpoint tie.** At \(t=0\) or \(t=1\), the endpoint orientation is fixed along the vertical boundary edge. On the one-sided interior interval, choose a small target with the sign of that interval, vanishing only at the fixed endpoint (for example \(h(t)=\sigma c t\) near \(0\), or \(h(t)=\sigma c(1-t)\) near \(1\)). Thus the tie remains only on the fixed endpoint edge and is absent from the open collar.

Because there are finitely many boundary ties, choose disjoint time neighborhoods and perform these constructions independently. The modifications can be made arbitrarily small by choosing \(c\) and the collar width small.

To realize the scalar target by an orientation perturbation, use the local flow \(\Phi_a\) of \(W\). Near \(\mathscr S\), the map
\[
a\longmapsto F(\Phi_a(X))
\]
has derivative 1 at \(a=0\), hence is locally invertible. In a sufficiently small collar, solve for the unique small \(a(s,t)\) that makes
\[
F(\Phi_{a(s,t)}(H(s,t)))=f_{i,\lambda(s)}(t)
\]
in each tie neighborhood. Take \(\lambda(0)=0\), and use cutoffs supported in those neighborhoods. At the boundary \(s=0\) (or \(s=1\)) the correction is zero, so the original boundary path is retained exactly. The same construction applies at both ends of the homotopy parameter. At the four corners, the fixed endpoint edges are retained; the one-sided endpoint model in (c) handles the interior quadrant.

This collar construction is important: a generic perturbation that is merely small in \(C^0\) is not enough. It must be chosen to preserve the signs on each finite-schedule strict interval and to control the zeros next to the exact boundary.

### 4.2 Interior transversality and Morse projection

After fixing the collars, perturb the homotopy only in a compact subset of the open square disjoint from the prescribed boundary. Since \(F\) is a submersion along \(\mathscr S\), the relative transversality theorem applies to the map \((s,t)\mapsto F(H(s,t))\): a generic arbitrarily small smooth perturbation supported in that interior subset makes zero a regular value there. The perturbation is realized by the same local normal flow \(\Phi_a\), so it changes no point outside its support.

The zero set in the open interior is consequently a smooth one-dimensional submanifold. Apply the parametric transversality theorem to the restriction of the projection \(\pi(s,t)=s\) to this one-manifold. A generic further interior perturbation makes its critical points nondegenerate. Since the perturbation is supported away from the collars, it creates no new boundary degeneracy. The critical points are isolated; on the compact region where the perturbation is active, they are finite. In local coordinates at each critical point, the zero set has the fold form
\[
s-s_*=\pm(t-t_*)^2+o((t-t_*)^2).
\]
There are no other interior slice degeneracies.

The collar zeros from case (a) are simple for every positive collar parameter and therefore have no critical point of the projection. The zeros in cases (b) and (c) are absent from the open collar. The original boundary paths at \(s=0,1\) have only their original finite tie sets. Combining the collars and the generic interior gives the asserted finite slice-zero and simple/fold structure.

### 4.3 Why finite slice zeros follow

For a regular value of the projection \(\pi\), the slice intersects the compact zero curve in a discrete compact set, hence finitely many points. At a critical value, the only local nontransverse intersection is the single nondegenerate fold described above; the rest of the slice intersections are regular and finite. The boundary collars contribute only finitely many simple zeros (or none), and the exact boundary slices have finitely many ties by the finite-schedule hypothesis. A constant-\(s\) zero component is excluded because it would make every point of that component critical for \(\pi\), contradicting the Morse condition.

**Gate 5.3 disposition: PROVED for the reduced finite-schedule boundary class.** It gives an orientation homotopy with controlled scalar tie events and jointly continuous \(t\)-velocity. It does not make a transversal tie crossing admissible: the instantaneous segment rule still requires Gate 5.4.

## 5. Exact limits of the result

The following implications are valid:
- Equal relative parity gives an exact-boundary orientation homotopy (Gate 5.2).
- After Gate 2 reduction and Gate 5.1 boundary tie-stopping, that homotopy can be arranged with finite slice tie sets and only simple/fold interior events (Gate 5.3).
- The construction can be chosen with jointly continuous \((R,\partial_tR)\), so it supplies the regularity hypothesis needed to invoke Gate 3a once each slice has been made tie-compatible.

The following are **not** proved here:
- that every orientation slice satisfies the instantaneous segment compatibility rule;
- that time changes through simple/fold events form a continuous family in the required topology;
- that the lifted translation endpoint equals the prescribed endpoint;
- that the Gate 3b correction and its connector-retrace collar glue to the exact original hybrid boundary paths;
- that equal-parity paths are therefore connected in the full hybrid path space.

Accordingly, **Gates 5.2 and 5.3 are closed, but Gate 5 and Theorem IV remain OPEN**. The exactly-two-components statement remains a conjecture.


## 6. Final status supersession — 9 December 2026

The historical OPEN disposition above was superseded by [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md). Gates 5.4–5.6 are now proved at the exact scope described there, equal-parity injectivity is established, and Theorem IV is proved whenever the declared path space is nonempty. This document remains the proof record for the orientation-only Gates 5.2–5.3.
