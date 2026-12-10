# Theorem IX — density variations and Lyapunov stability margin

**Status:** The first-variation identities and conditional linear stability-persistence theorem are proved. The oloid-specific dynamics and density-transport law remain open.

Let (B\subset\mathbb R^3) be bounded, ρ_0 integrable, and (M_0>0). For ρ_ε=ρ_0+εη, assume nonnegativity for small ε. With (c_0) the reference centre of mass,
\[
\delta M=\int_B\eta dV,\qquad
\delta c=M_0^{-1}\int_B\eta(x-c_0)dV,
\]
\[
\delta I_C=\int_B\eta\bigl(|x-c_0|^2I_3-(x-c_0)(x-c_0)^T\bigr)dV.
\]
The first-order centre-shift term in δI vanishes by ∫ρ_0(x-c_0)dV=0. If angular momentum (L) is fixed and (I_0>0), differentiating (I\omega=L) gives
\[
\delta\omega=-I_0^{-1}(\delta I_C)I_0^{-1}L.
\]

For the stability part, let (A_0) be Hurwitz and choose (Q>0) with (A_0^TP+PA_0=-Q), (P>0). If (A=A_0+E), then for (V=x^TPx),
\[
\dot V\le-[\lambda_{min}(Q)-2\|P\|_2\|E\|_2]\|x\|^2.
\]
Thus (A) remains Hurwitz whenever (2\|P\|_2\|E\|_2<\lambda_{min}(Q)). If a model-specific sensitivity estimate ∥E∥₂≤K∥δμ∥ is established, then ∥δμ∥<λmin(Q)/(2∥P∥₂K) is a sufficient stability-preserving parameter margin.

This is not a universal mass-change destabilization ratio. Outside the sufficient bound stability is undecided, not disproved. A physical application must derive the actual state matrix, parameter sensitivity, mass flux and momentum transport, and equilibrium/trajectory. For nonlinear dynamics, persistence of the chosen equilibrium and its linearization also require separate hypotheses.
