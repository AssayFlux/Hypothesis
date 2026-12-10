# Theorem VII — finite multi-contact impact proof

**Status:** The conditional theorem is proved for the declared simultaneous Newton complementarity model. Physical validation for the oloid's actual segment contact remains open.

## Hypotheses

Let (M=M^T>0), let (A\in\mathbb R^{k\times d}) have full row rank, and set (W=AM^{-1}A^T). Let (g^-=Au^-\le0) be the pre-impact normal velocity vector of the active closing contacts. Fix a common Newton restitution coefficient (e\in[0,1]). Define (p\ge0) by
\[
0\le p\perp Wp+(1+e)g^-\ge0.
\]
The reset is (u^+=u^-+M^{-1}A^Tp).

## Existence and uniqueness

Full row rank of (A) and positive definiteness of (M^{-1}) imply (W>0). The function
\[
\Phi(p)=\tfrac12p^TWp+(1+e)(g^-)^Tp
\]
is strictly convex and coercive on the nonnegative orthant. It has a unique minimizer. Its KKT conditions are precisely the stated complementarity system. Therefore the impulse and reset velocity exist uniquely.

## Energy inequality

Expanding the quadratic kinetic energy,
\[
\Delta T=T(u^+)-T(u^-)
=(g^-)^Tp+\tfrac12p^TWp.
\]
Complementarity yields (p^T[Wp+(1+e)g^-]=0), hence (p^TWp=-(1+e)p^Tg^-). Therefore
\[
\boxed{\Delta T=\tfrac12(1-e)p^Tg^-\le0,}
\]
because (p\ge0), (g^-\le0), and (e\le1).

## Scope and failure modes

This is a theorem about the specified simultaneous complementarity law. It is not a theorem that this law uniquely represents all simultaneous physical impacts. If (A) has redundant rows, (W) may be singular and the uniqueness proof fails. Friction, compliant contact, a continuum contact patch, moving obstacles, and repeated/Zeno impacts are excluded. For a segment support face, the contact rows and rank must be derived from the actual body and impact geometry before this result can be applied.

## Verification

The dedicated deterministic suite checks the SPD LCP residual, complementarity, restitution residual and energy inequality for one-, two- and three-contact generated matrices. The computation is regression evidence only.
