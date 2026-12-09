# Theorem VIII — rolling-resistance and thermal closure

**Author:** Md Safarujjaman  
**Branch:** Alpha  
**Status:** Analytic theorem proved for the declared one-coordinate dissipative rolling model and lumped thermal subsystem. The coefficient must be measured or independently calibrated for a real oloid/material pair.

## 1. Mechanical constitutive model

Fix one regular rolling stratum and one admissible one-dimensional rolling coordinate \(\theta\). The pose curve is \(g=g(\theta)\), and its generalized twist is \(G(\theta)\dot\theta\). For a rigid body with generalized mass matrix \(\mathsf M\), define the effective inertia
\[
J(\theta)=G(\theta)^T\mathsf M G(\theta).
\]
Assume \(J\) is \(C^1\) and \(0<J_{\min}\le J(\theta)\le J_{\max}<\infty\) on the considered rolling arc. The kinetic energy is \(K=\tfrac12J(\theta)\dot\theta^2\). Include a conservative potential \(V(\theta)\) (in particular, gravitational potential); assume it is bounded below by \(V_{\min}\) on the considered rolling domain. Set \(E=K+V\).

Choose a linear rolling-resistance couple law
\[
Q_r=-c_r\dot\theta,\qquad c_r>0.
\]
This is a declared phenomenological viscous rolling-resistance model; it is not implied by the ideal no-slip kinematics. With external generalized drive \(\tau(t)\), Lagrange's equation is
\[
\frac{d}{dt}(J\dot\theta)-\frac12J'(\theta)\dot\theta^2+V'(\theta)
=\tau-c_r\dot\theta.
\]
Multiplication by \(\dot\theta\) yields the exact power balance
\[
\dot E=\tau\dot\theta-D,\qquad D(t)=c_r\dot\theta(t)^2\ge0.
\]
The resistance couple therefore dissipates nonnegative mechanical power.

## 2. Thermal subsystem and entropy balance

Let \(C>0\) be the lumped heat capacity, \(T_a>0\) the reservoir temperature, and \(h>0\) the thermal conductance. Assume the generated heat \(D\) enters the lumped body/contact thermal node and the heat flow to the reservoir is \(h(T-T_a)\):
\[
C\dot T=D-h(T-T_a),\qquad T(0)=T_0>0.
\]
The body entropy rate is \(C\dot T/T\); the reservoir entropy rate is \(h(T-T_a)/T_a\). Hence the combined body-plus-reservoir entropy production is exactly
\[
\sigma(t)=\frac{D(t)}{T(t)}
+\frac{h(T(t)-T_a)^2}{T(t)T_a}\ge0.
\]
This includes both irreversible rolling-resistance conversion and finite-temperature heat transfer. It avoids counting the dissipated power as both an external heat input and an internal source.

## 3. Theorem VIII-A — unforced coast-down

Set \(\tau=0\). Then \(\dot E=-D\), so
\[
\int_0^\infty D(t)\,dt=E(0)-E(\infty)\le E(0)-V_{\min}<\infty.
\]
Since \(J\ge J_{\min}\), \(\dot\theta^2\le2(E(0)-V_{\min})/J_{\min}\), and hence \(D\in L^\infty\). Thus \(D\in L^1\cap L^\infty\subset L^2\).

The thermal ODE has the explicit variation-of-constants solution
\[
T(t)-T_a=(T_0-T_a)e^{-ht/C}
+\frac1C\int_0^te^{-h(t-s)/C}D(s)\,ds.
\]
It follows that
\[
\min(T_0,T_a)\le T(t)\le
\max(T_0,T_a)+(E(0)-V_{\min})/C.
\]
The lower bound follows from the positive convolution representation; the upper bound follows from \(\int D\le E(0)-V_{\min}\). The exponential convolution maps \(L^2\) to \(L^2\), so \(T-T_a\in L^2\). The temperature bounds and \(D\in L^1\) imply
\[
\int_0^\infty \frac{D}{T}\,dt<\infty,\qquad
\int_0^\infty\frac{h(T-T_a)^2}{TT_a}\,dt<\infty.
\]
Therefore total entropy production is finite for unforced coast-down, even if the rolling coordinate takes infinite time to approach rest.

## 4. Theorem VIII-B — indefinitely driven rolling

Suppose a controller maintains \(\dot\theta(t)=\omega_*\ne0\). The required generalized drive is \(\tau(t)=\tfrac12J'(\theta(t))\omega_*^2+V'(\theta(t))+c_r\omega_*\), including the inertial/geometric and conservative-potential terms. Then
\[
D_*=c_r\omega_*^2>0,\qquad
T(t)\longrightarrow T_*=T_a+D_*/h.
\]
Consequently
\[
\sigma(t)\longrightarrow
\frac{D_*}{T_*}
+\frac{h(T_*-T_a)^2}{T_*T_a}>0,
\]
and cumulative entropy production diverges linearly:
\[
\int_0^t\sigma(s)\,ds
=\sigma_*t+O(1),\qquad \sigma_*>0.
\]
Thus indefinitely maintained nonzero rolling speed with positive rolling-resistance coefficient produces unbounded total entropy in this model. Infinite duration by itself is not the cause; the positive asymptotic dissipated-power rate is.

More generally, if \(D(t)\to D_*>0\) and the thermal state converges to a finite positive steady temperature, the same positive-rate conclusion follows.

## 5. What this closes and what it does not

This closes the earlier missing constitutive and thermal equations for a named, measurable rolling-resistance model. The constant-speed drive regression uses the constant-effective-inertia, constant-potential subcase; the theorem statement above covers variable J and conservative V through the full required drive. It provides distinct, testable outcomes for free coast-down and externally maintained rolling. It does not assert that a perfectly rigid ideal no-slip oloid has rolling resistance: the coefficient \(c_r\) represents material/contact hysteresis or an experimentally calibrated effective resistance. It also does not model spatial temperature gradients, rate-dependent viscoelastic internal variables, wear, microslip, or a changing contact stratum. Those are refinements, not hidden assumptions in the theorem.

## 6. Prior-art boundary

Viscoelastic rolling resistance and temperature-dependent dissipation are established topics. See J. Hyttinen et al., “A semi-physical thermodynamic transient rolling resistance model with nonlinear viscoelasticity,” *Mechanics of Time-Dependent Materials* 28 (2024), 895–916, DOI [10.1007/s11043-023-09650-8](https://doi.org/10.1007/s11043-023-09650-8). The linear generalized resistance law here is a deliberately minimal closure, not a claim to replace detailed viscoelastic contact models.

## 7. Verification target

The separate physical regression script integrates the coast-down/thermal equations, checks mechanical energy balance, positive temperature bounds, finite entropy convergence, and the driven steady-state positive entropy rate. The analytic proof is Sections 1–4.
