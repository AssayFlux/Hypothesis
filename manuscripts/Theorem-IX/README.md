# IX — Density perturbation, inertia response and robust stability margin

**Status: CONDITIONAL ANALYTIC THEOREM PROVED; COUPLED OLOID DYNAMICS OPEN.**

For \(\rho_\epsilon=\rho_0+\epsilon\eta\) on a fixed body region, the manuscript derives first variations of total mass, centre of mass and inertia. At fixed angular momentum,
\[
\delta\omega=-I_0^{-1}(\delta I)I_0^{-1}L.
\]
For a specified linearized system (A_0) with Lyapunov matrix (P>0), a perturbation (E=A-A_0) preserves asymptotic stability whenever
\[
2\|P\|_2\|E\|_2<\lambda_{\min}(Q),
\quad A_0^TP+PA_0=-Q<0.
\]
If (\|E\|_2\le K\|\delta\mu\|\), this gives a computable sufficient parameter margin. It is not a universal mass-change threshold; the actual oloid matrix and sensitivity constants must be derived.

- Full statement and proof: [Manuscript_Theorem_IX.text](Manuscript_Theorem_IX.text)
- Density/inertia and Lyapunov-margin regression: [test_theorem_ix_mass_stability.py](../Mathematical-Verification/test_theorem_ix_mass_stability.py).
- Selected frozen-density and torque-free flight regression: [test_theorem_ix_density_spin_physical.py](../Mathematical-Verification/test_theorem_ix_density_spin_physical.py). Neither validates a physical specimen.
