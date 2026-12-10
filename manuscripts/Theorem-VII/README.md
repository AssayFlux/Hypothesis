# VII — Simultaneous multi-contact impact and energy inequality

**Status: CONDITIONAL ANALYTIC THEOREM PROVED FOR THE DECLARED MODEL; PHYSICAL CONTACT-LAW VALIDATION OPEN.**

The manuscript now states and proves a finite-contact theorem for a rigid body with positive-definite generalized mass matrix, full-row-rank normal contact matrix, closing active contacts, and the explicitly chosen simultaneous Newton complementarity law with common restitution \(e\in[0,1]\).

For \(W=AM^{-1}A^T>0\), the complementarity problem has a unique impulse. Under (g^-\le0),
\[
T(u^+)-T(u^-)=\frac{1-e}{2}p^Tg^-\le0.
\]
This is a conditional result about the declared law, not a universal impact law. Redundant contacts, friction, compliant patches, and real segment-contact validation remain open.

- Full statement and proof: [Manuscript_Theorem_VII.text](Manuscript_Theorem_VII.text)
- General finite-contact regression: [test_theorem_vii_collision.py](../Mathematical-Verification/test_theorem_vii_collision.py).
- Oloid tie-segment geometry and line-measure regression: [test_theorem_vii_segment_physical.py](../Mathematical-Verification/test_theorem_vii_segment_physical.py). Both are model regressions, not specimen experiments.
- Workflow: theorem-by-theorem verification on Alpha

Do not claim an oloid-specific physical impact law until contact rows, rank, and the simultaneous impact law have been independently justified.
