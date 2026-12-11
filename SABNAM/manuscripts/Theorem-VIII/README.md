# VIII — Long-time entropy criterion for dissipative rolling

**Status: CONDITIONAL ANALYTIC THEOREM PROVED; CONSTITUTIVE ROLLING MODEL OPEN.**

For measurable dissipated power \(D(t)\ge0\) and effective temperature bounded by \(0<T_{\min}\le T(t)\le T_{\max}<\infty\),
\[
\frac1{T_{\max}}\int_0^tD(s)ds\le S_{\rm gen}(t)
=\int_0^t\frac{D(s)}{T(s)}ds
\le\frac1{T_{\min}}\int_0^tD(s)ds.
\]
Thus cumulative internal entropy production is finite exactly when cumulative dissipated energy is finite. For \(D(t)=D_0(1+t/\tau)^{-p}\), the threshold is \(p>1\).

This does not derive (D(t)) from oloid rolling. Ideal rigid no-slip rolling need not dissipate energy. The heat-conversion law, thermal boundary, temperature bounds, forcing and long-time dynamics remain physical research gates.

- Full statement and proof: [Manuscript_Theorem_VIII.text](Manuscript_Theorem_VIII.text)
- Entropy-integral regression: [test_theorem_viii_entropy.py](../Mathematical-Verification/test_theorem_viii_entropy.py).
- Selected coast-down and driven thermal-model regression: [test_theorem_viii_rolling_thermal_physical.py](../Mathematical-Verification/test_theorem_viii_rolling_thermal_physical.py). Neither calibrates a physical specimen.
