# Theorem IX — density redistribution, principal inertia and rotational stability

**Author:** Md Safarujjaman  
**Branch:** Alpha  
**Status:** Analytic theorem proved for a fixed-shape rigid body in a torque-free flight interval. It is not a theorem about the constrained no-slip rolling trajectory.

## 1. Density perturbation and exact inertia expansion

Let \(B\subset\mathbb R^3\) be the fixed body region (for the oloid application, take \(B=B_r\) from Theorem I) and choose the unperturbed centre of mass as the origin. Let \(\rho_0\ge0\), \(M_0=\int_B\rho_0\,dV>0\), and
\[
\rho_\epsilon=\rho_0+\epsilon\eta\ge0,\qquad
\delta M=\int_B\eta\,dV,\qquad
m_\eta=\int_B\eta(x)x\,dV.
\]
Define
\[
\Delta I=\int_B\eta(x)(|x|^2I_3-xx^T)\,dV.
\]
The perturbed mass is \(M_\epsilon=M_0+\epsilon\delta M\), and its centre is \(c_\epsilon=\epsilon m_\eta/M_\epsilon\). The parallel-axis identity gives the exact central inertia expansion
\[
I_C(\epsilon)=I_0+\epsilon\Delta I
-\frac{\epsilon^2}{M_\epsilon}
\left(|m_\eta|^2\mathrm{Id}_3-m_\eta m_\eta^T\right).
\]
In particular, \(\dot I_C(0)=\Delta I\). The remainder norm is bounded by
\[
\|R_\epsilon\|_2\le
\epsilon^2|m_\eta|^2/M_\epsilon.
\]
This formula separates total mass change from spatial redistribution; \(\delta M\) alone does not determine \(\Delta I\).

## 2. Density-induced speed change

For a torque-free rigid body in a detached flight interval, angular momentum \(L\) about the instantaneous centre of mass is constant. Along a principal axis \(e_i(\epsilon)\),
\[
\omega_i(\epsilon)=\frac{L_i}{I_i(\epsilon)}.
\]
For a simple principal moment with normalized eigenvector \(e_i\),
\[
\dot I_i(0)=e_i^T\Delta I\,e_i,\qquad
\frac{\dot\omega_i(0)}{\omega_i(0)}
=-\frac{e_i^T\Delta I\,e_i}{I_i(0)}
\]
when the angular-momentum component \(L_i\) is fixed. A positive inertia change slows the spin at fixed angular momentum; a negative change speeds it up.

## 3. Theorem IX-A — exact stability classification and density margin

Let the reference principal moments be distinct and ordered
\[
0<I_1<I_2<I_3,
\quad g_-:=I_2-I_1>0,\quad
g_+:=I_3-I_2>0.
\]
Torque-free Euler dynamics linearized about steady spin \(\Omega e_2\) around the intermediate principal axis gives
\[
\ddot\xi=\lambda^2\xi,\qquad
\lambda=|\Omega|
\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}>0.
\]
Hence this spin is linearly unstable, with growing perturbation proportional to \(e^{\lambda t}\). Spins about the smallest or largest principal axis are linearly stable (oscillatory transverse perturbations).

Let \(K_I=\|\Delta I\|_2\), \(m_\eta^\ast=|m_\eta|\), and suppose \(M_\epsilon\ge M_{\min}>0\) over the perturbation interval. Weyl's eigenvalue inequality and the exact remainder above imply that both principal-moment gaps remain positive whenever
\[
2\left(|\epsilon|K_I+
\frac{\epsilon^2(m_\eta^\ast)^2}{M_{\min}}\right)
<g_{\min}:=\min(g_-,g_+).
\]
Therefore the intermediate-axis instability classification cannot change inside this explicit density-perturbation margin. At the first eigenvalue crossing, the principal-axis ordering changes; at a repeated eigenvalue the distinct-axis linearization is degenerate and must be reanalysed. For fixed \(L\) along the continued intermediate axis, the growth rate is
\[
\lambda(\epsilon)=\frac{|L|}{I_2(\epsilon)}
\sqrt{\frac{(I_3(\epsilon)-I_2(\epsilon))
(I_2(\epsilon)-I_1(\epsilon))}
{I_1(\epsilon)I_3(\epsilon)}}.
\]
This gives the density-dependent speed and instability growth rate, not merely a qualitative statement.

At fixed angular momentum magnitude \(L\), differentiating the displayed \(\lambda(\epsilon)\) gives the explicit first-order growth-rate sensitivity
\[
\frac{\lambda'(0)}{\lambda(0)}
=-\frac{I_2'}{I_2}
+\frac12\left(
\frac{I_3'-I_2'}{I_3-I_2}
+\frac{I_2'-I_1'}{I_2-I_1}
-\frac{I_1'}{I_1}
-\frac{I_3'}{I_3}
\right),
\qquad I_i'=e_i^T\Delta I e_i.
\]
Thus a specified density mode determines both the spin-rate change and the leading fractional change in the instability exponent.

If the density mode is symmetric about the reference centre and \(\Delta I\) is diagonal in the reference principal frame, then \(m_\eta=0\) and the perturbed principal moments are exactly \(I_i(\epsilon)=I_i+\epsilon I_i'\). The exact axis-order crossing candidates are
\[
\epsilon_-=-\frac{I_2-I_1}{I_2'-I_1'},\qquad
\epsilon_+=-\frac{I_3-I_2}{I_3'-I_2'},
\]
whenever the respective denominators are nonzero and the candidate lies in the interval where \(\rho_\epsilon\ge0\). The first admissible crossing is the exact threshold for that symmetric density mode.

## 4. Mass-change interpretation

A scalar percentage change in total mass is not a universal destabilization measure. If \(\eta=\kappa\rho_0\) (uniform density scaling on fixed geometry), then \(I_C(\epsilon)=(1+\epsilon\kappa)I_0\): all principal moments scale together, their ordering and the intermediate-axis classification are unchanged, while fixed-\(L\) angular speed scales inversely with mass factor. By contrast, redistribution with \(\delta M=0\) can change the inertia gaps because \(\Delta I\) weights mass by squared distance from each axis. The formula above gives the correct measurable quantity: the perturbation of the principal-moment gaps relative to their initial margins.

For a specified density mode \(\eta\), the exact critical perturbation is the first \(\epsilon\) at which either adjacent eigenvalue gap vanishes. The displayed inequality is a rigorous sufficient no-crossing bound; it is not asserted to be the exact critical value.

## 5. Physical boundary

The result compares frozen density profiles (a parameterized family of rigid bodies) and applies to each such body's torque-free detached flight interval. It is not a time-dependent internal-flow solution for a body whose density changes during flight. It is relevant to a rolling body's collision/flight phase but does not derive the contact-constrained oloid rolling linearization. During mass exchange, \(L\) need not remain constant: angular-momentum flux and relative-mass velocity terms must be included. During continuous rolling, the support reaction and any friction torque must also enter Euler's equations. Those cases are not silently folded into this theorem.

## 6. Prior-art boundary

The intermediate-axis stability theorem and Euler equations are classical, not claimed as new. A readable derivation is given in TU Delft's *General rotational motion* notes, Theorem 7.1: https://interactivetextbooks.tudelft.nl/nb1140/content/generalrotationalmotion.html. A modern rigid-body application is “Stability of rigid body motion through an extended intermediate axis theorem: application to rockfall simulation,” *Multibody System Dynamics* (2021), DOI [10.1007/s11044-021-09792-y](https://doi.org/10.1007/s11044-021-09792-y). The model-specific contribution here is the explicit density-mode inertia expansion, the resulting computable gap-preservation bound, and the fixed-angular-momentum growth-rate sensitivity. No novelty claim is made for the intermediate-axis theorem itself.

## 7. Verification target

The separate physical regression script checks the exact central-inertia expansion against point-mass quadrature, Weyl gap bounds, angular-speed sensitivity, and the predicted intermediate-axis growth exponent against the linearized Euler matrix eigenvalues. It is a regression check, not a replacement for Sections 1–3.
