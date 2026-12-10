# Theorem VIII — bounded-temperature long-time entropy criterion

**Status:** The integral theorem is proved. Deriving the dissipation law and thermal bounds for an actual rolling oloid remains open.

Assume (D:[0,\infty)\to[0,\infty)) is measurable and (T) is measurable with (0<T_{\min}\le T(t)\le T_{\max}<\infty). Define internal entropy production
\[
S_{gen}(t)=\int_0^t\frac{D(s)}{T(s)}ds.
\]
Pointwise comparison gives
\[
\frac{D(s)}{T_{\max}}\le\frac{D(s)}{T(s)}\le\frac{D(s)}{T_{\min}}.
\]
Integrating and applying monotone convergence proves
\[
S_{gen}(\infty)<\infty\quad\Longleftrightarrow\quad
\int_0^\infty D(s)ds<\infty.
\]
For (D(t)=D_0(1+t/\tau)^{-p}), with (D_0>0), convergence occurs exactly for (p>1). In that case the total dissipated energy is (D_0\tau/(p-1)), and the entropy lies between this quantity divided by (T_{max}) and by (T_{min}).

The theorem concerns internal entropy generation from a specified mechanical-to-thermal dissipation channel. Reservoir heat transfer contributes separate terms to the system entropy balance; open systems also require matter/entropy flux. Infinite duration alone gives no convergence conclusion. Ideal static-friction rolling can have (D=0).

The physical research gates are: derive (D) from a constitutive law; specify thermal capacity and heat partition; prove temperature bounds and global existence; derive the asymptotic tail of (D) under a specified forcing regime; and compare with thermodynamic rolling literature.
