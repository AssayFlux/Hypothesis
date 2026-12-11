# Theorem I — supporting proof-audit summary

**Author:** Md Safarujjaman  
**Scope:** Point-or-segment support-face classification for the declared oloid convex hull.  
**Review class:** Internal mathematical re-derivation, not external peer review.

## Controlling source records

1. `../Manuscript_Theorem_I.text` — current theorem-specific manuscript.
2. `research/theorem/THEOREM_I_INTERNAL_RECHECK_2026-12-09.md` — fresh internal re-derivation.
3. `research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md` — detailed support-face and instantaneous no-slip audit.
4. `mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md` — equations E01–E09.
5. `mathematics/FOUNDATIONS_AND_CONVENTIONS.md` — canonical body, support and frame conventions.

## Proof obligations and disposition

| Obligation | Disposition |
|---|---|
| Minimize the linear functional on C1 | Re-derived by Cauchy–Schwarz; unique minimizer when rho1>0 |
| Minimize on C2 | Re-derived by Cauchy–Schwarz; unique minimizer when rho2>0 |
| Pass from generating circles to their convex hull | Proved directly using finite convex combinations and linearity |
| Strict-side support face | Unique point on the strictly lower circle |
| Tie-side support face | Convex hull of the two unique minimizers, hence their closed segment |
| rho1=0 | C1 has constant value 0 but is strictly inactive; C2 has a unique negative minimum |
| rho2=0 | C2 has constant value 0 but is strictly inactive; C1 has a unique negative minimum |
| Tie endpoints distinct | Contradiction if equality of endpoints is assumed |
| Segment orthogonal to q | Direct substitution using B-A=y |
| Segment length sqrt(3)r | Direct algebra using AB=1/2 and A²+B²=1+y² |

## Independent algebra check for the tie segment

For unit q=(x,y,z), let A²=x²+y² and B²=y²+z². On the tie set,
B-A=y and AB=1/2. With d=b2-b1,

d=(x/A, 1+y/A-y/B, -z/B).

Then
1/A-1/B=(B-A)/(AB)=2y,
so the middle coordinate is 1+2y². Also
1/A²+1/B²=(A²+B²)/(A²B²)=4(1+y²).
Consequently
||d||²=2-4y²(1+y²)+(1+2y²)²=3.

The radius-r segment is r times the unit-radius segment, so its length is sqrt(3)r.

## Scope limitations

This result establishes support-face geometry only. It does not establish a force law, friction selection, dynamic reachability, hybrid path-space classification, or a result for other convex bodies. The constant generator length is established oloid geometry and is not claimed as novel.

## Review status

The internal proof check found no algebraic or logical defect in the declared model. External specialist review, exhaustive priority search, and numerical near-tie error analysis remain open.
