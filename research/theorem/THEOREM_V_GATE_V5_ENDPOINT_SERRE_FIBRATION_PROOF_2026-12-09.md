# Theorem V — Endpoint map is a Serre fibration (Gate V5)

**Author:** Md Safarujjaman  
**Date:** 2026-12-09  
**Canonical branch:** Alpha  
**Disposition:** **V5 INTERNALLY PROVED AS A SERRE FIBRATION; INDEPENDENT SPECIALIST REVIEW OPEN.** The stronger Hurewicz-fibration assertion in the source draft is not needed for Theorem V and is not claimed here. The Serre property suffices for the long exact homotopy sequences used in V6.

## 1. Setup

Fix \(g_0\in M\), where \(M\cong SO(3)\times\mathbb R^2\) is the exact contact-pose manifold. Let
\[
E(g_0)=\{g:[0,1]\to M:\ g\text{ is an admissible finite-schedule globally }C^1
\text{ path and }g(0)=g_0\}
\]
with the uniform \(C^0\) topology. Define
\[
\operatorname{ev}_1:E(g_0)\to M,\qquad \operatorname{ev}_1(g)=g(1).
\]
By V4, there is an open neighbourhood \(D\subset M\times M\) of the diagonal and a continuous local connector \(\Sigma(g,g')\), joining \(g\) to \(g'\), paused at both endpoints, with \(\Sigma(g,g)\) constant.

We prove that \(\operatorname{ev}_1\) is a **Serre fibration**. This is enough for the long exact homotopy sequence and hence for the weak-equivalence theorem. No unsupported upgrade to a Hurewicz fibration is made.

## 2. Contractibility of the total path space

Define
\[
H:E(g_0)\times[0,1]\to E(g_0),\qquad
H(g,s)(t)=g(st).
\]
For each \(s\), this is an admissible path: it is a truncation and monotone reparameterization of \(g\), preserves exact contact and the point/segment laws, and has a finite schedule. At \(s=0\) it is the constant path at \(g_0\), which is admissible even if \(g_0\) is a tie pose. The map \(H\) is continuous in the uniform \(C^0\) topology because each \(g\) is uniformly continuous on \([0,1]\), and the evaluation \((g,s,t)\mapsto g(st)\) is continuous in the compact-open topology. Thus \(E(g_0)\) is contractible.

## 3. Serre homotopy lifting property

It is enough to solve the homotopy lifting problem for a compact disk \(Z=D^k\). Let
\[
k:Z\times[0,1]\to M
\]
be a homotopy and let \(h_0:Z\to E(g_0)\) be an initial lift:
\[
h_0(z)(1)=k(z,0).
\]
The image \(K=k(Z\times[0,1])\) is compact. Since \(D\) is an open neighbourhood of the diagonal, compactness of \(\{(x,x):x\in K\}\subset D\) gives a uniform neighbourhood of this compact diagonal. Uniform continuity of \(k\) then gives a finite subdivision
\[
0=s_0<s_1<\cdots<s_N=1
\]
such that
\[
(k(z,s_i),k(z,s))\in D
\quad\text{for all }z\in Z,\ s\in[s_i,s_{i+1}].
\]

We recursively construct a continuous family \(h_i:Z\to E(g_0)\) with endpoint \(h_i(z)(1)=k(z,s_i)\), each \(h_i(z)\) paused at its final endpoint for \(i\ge1\). The given \(h_0\) need not be paused.

For \(s\in[s_i,s_{i+1}]\), put
\[
r=\frac{s-s_i}{s_{i+1}-s_i}\in[0,1],\qquad
\phi_r(u)=1-(1-u)^{1+r}.
\]
For \(r>0\), \(\phi_r\) is an increasing \(C^1\) bijection with \(\phi_r(0)=0\), \(\phi_r(1)=1\), and \(\phi'_r(1)=0\). Also \(\phi_0(u)=u\), and \(\phi_r\to\mathrm{id}\) uniformly as \(r\to0\).

Define the lifted path \(H(z,s)\) by
\[
H(z,s)(t)=
\begin{cases}
h_i(z)\!\left(\phi_r\!\left(\dfrac{t}{1-r/2}\right)\right),
&0\le t\le1-r/2,\\[1.2ex]
\Sigma(k(z,s_i),k(z,s))
\!\left(\dfrac{t-(1-r/2)}{r/2}\right),
&1-r/2\le t\le1,
\end{cases}
\]
when \(r>0\), and set \(H(z,s_i)=h_i(z)\) when \(r=0\).

The first piece ends at \(k(z,s_i)\) and is paused there because \(\phi'_r(1)=0\). The second piece begins at the same pose and is paused there by V4. Thus the join is globally \(C^1\). The second piece ends at \(k(z,s)\), so
\[
\operatorname{ev}_1(H(z,s))=k(z,s).
\]
At \(r=0\), the second piece has zero duration; since \(\Sigma(g,g)\) is constant and \(\Sigma\) is continuous, the displayed family converges uniformly to \(h_i(z)\) as \(s\downarrow s_i\). Compactness of \(Z\) makes this convergence uniform in \(z\). At \(r=1\), define \(h_{i+1}(z)=H(z,s_{i+1})\); it is paused at its endpoint and is continuous in \(z\).

Each path is a concatenation of two admissible finite-schedule paths, so it remains in \(E(g_0)\). The pause at the join ensures global \(C^1\) regularity. Induction over the finite subdivision constructs a continuous lift on all of \(Z\times[0,1]\), with \(H(z,0)=h_0(z)\) and \(\operatorname{ev}_1H=k\).

This proves the covering homotopy property for every disk \(D^k\), so \(\operatorname{ev}_1\) is a Serre fibration.

## 4. Why Serre, not Hurewicz

The source draft invokes a local-to-global Hurewicz-fibration uniformization theorem. Its hypotheses and parameter-space uniformization require a separate verification; local connectors alone do not automatically supply a global continuous lifting function for arbitrary, possibly non-paracompact parameter spaces.

Theorem V needs only the long exact homotopy sequence, for which a Serre fibration is sufficient. The compact-disk subdivision above proves exactly that property without the stronger unverified assertion.

## 5. Nonempty fibres

The manifold \(M\cong SO(3)\times\mathbb R^2\) is path connected. Given any \(g_0,g_1\in M\), choose a continuous path \(\alpha:[0,1]\to M\) joining them. Compactness of its parameter interval gives a finite subdivision so that consecutive poses lie in \(D\). Concatenating the finitely many paused connectors \(\Sigma(\alpha(s_i),\alpha(s_{i+1}))\) gives an admissible finite-schedule globally \(C^1\) path from \(g_0\) to \(g_1\). Hence every endpoint fibre of \(\operatorname{ev}_1\) is nonempty.

The same argument, or ordinary path connectedness of \(SO(3)\), gives nonempty orientation path fibres.

## 6. Gate V5 disposition

**V5 is PROVED:** the endpoint map \(E(g_0)\to M\) is a Serre fibration, its total space is contractible, and all endpoint fibres are nonempty. The proof is valid for the canonical finite-schedule globally \(C^1\) admissible class and uniform \(C^0\) topology.

The stronger Hurewicz assertion remains unclaimed. This does not weaken the intended weak-homotopy-equivalence conclusion, because the Serre-fibration long exact sequence is sufficient.

Gate V6 is completed in [THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md](THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md), using naturality of the long exact homotopy sequences. \(M\to SO(3)\) is a homotopy equivalence, so naturality of the long exact sequences gives the fibre weak homotopy equivalence at every basepoint.
