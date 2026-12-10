# Theorem IV — Gates 5.4–5.6 and equal-parity injectivity

**Date:** 2026-12-09  
**Author:** Md Safarujjaman  
**Canonical branch:** `Alpha`  
**Disposition:** **GATES 5.4–5.6 PROVED; THEOREM IV PROVED, CONDITIONAL ON THE DECLARED NONEMPTY PATH SPACE**

> **Nonemptiness update (9 December 2026):** The conditional nonemptiness hypothesis is now discharged for every pair of contact poses by Theorem V Gate V5. See [THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md](THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md). Theorem IV's original path-space scope is unchanged.

## 1. Exact scope

This proof closes the remaining construction after Gates 0–5.3. The path space is exactly the finite-schedule, globally \(C^1\), prescribed-control hybrid path space with the instantaneous segment-compatibility rule at every tie, fixed complete \(SE(3)\) endpoints, and the uniform \(C^0\) path topology.

The proof uses the following established inputs at their recorded scopes:

- Gate 2: every admissible path is fixed-complete-endpoint homotopic to one with no positive-duration segment interval, using its two-stage connector-retrace collar.
- Gate 3a: the translation lift is continuous for jointly continuous, tie-compatible orientation/velocity families.
- Gate 3b: every vector in \(n^\perp\) is realized by a based point-mode loop, with a fixed-connector retrace collar for parameterized use.
- Gate 5.1: every reduced boundary path can be tie-stopped at its finite isolated ties, without a restriction on the order of the scalar tie zero.
- Gates 5.2–5.3: equal-parity reduced boundary orientations admit an exact-boundary orientation homotopy with jointly continuous \(t\)-velocity, finite tie sets on every slice, and only simple interior zeros or nondegenerate fold events for \(0<s<1\). The original boundary ties may have arbitrary finite-schedule zero order, but their pose velocity is zero.

The proof below does not assume that uniform \(C^0\) continuity alone controls derivatives. It constructs the stronger velocity continuity needed by Gate 3a.

## 2. Gate 5.4 — parameterized tie-stopping through simple and fold events

### 2.1 Setup

Let
\[
R:[0,1]\times[0,1]\longrightarrow SO(3),\qquad (s,u)\longmapsto R_s(u)
\]
be the orientation homotopy supplied by Gates 5.2–5.3, after Gate 2 reduction and Gate 5.1 boundary tie-stopping. Put
\[
f(s,u)=\Delta(R_s(u)^Tn),\qquad
\omega(s,u)=\operatorname{vee}(\partial_uR_s(u)R_s(u)^T).
\]

For every \(0<s<1\), the zero set of \(u\mapsto f(s,u)\) is finite and consists only of simple zeros and, at finitely many fold parameters, nondegenerate double zeros. At \(s=0,1\), the zero set is finite but its zero order is unrestricted; however,
\[
\omega(0,u)=0\quad\text{and}\quad\omega(1,u)=0
\]
at every boundary tie, by Gate 5.1.

Define, for \(0<s<1\),
\[
I(s)=\int_0^1 |f(s,u)|^{-1/4}\,du.
\]
The integrand is assigned any value at its finitely many zeros; this does not affect the integral.

### 2.2 Integrability and parameter dependence of \(I(s)\)

At a simple zero \(u_0\), the one-dimensional inverse-function theorem gives
\[
|f(s,u)|\asymp |u-u_0|,
\]
so the singularity is bounded by a constant multiple of \(|u-u_0|^{-1/4}\), which is integrable.

At a nondegenerate fold, the parameterized Morse lemma gives local coordinates in which, up to a positive smooth factor, the scalar function has the form
\[
x^2-\delta,
\]
where \(\delta\) is a local parameter transverse to the fold. At the fold itself the singularity is \(|x|^{-1/2}\), which is integrable. The local integral
\[
\int_{-\varepsilon}^{\varepsilon}|x^2-\delta|^{-1/4}\,dx
\]
is finite and continuous in \(\delta\): on \(|x|\le 2\sqrt{|\delta|}\) its contribution is \(O(|\delta|^{1/4})\), while on the complement dominated convergence applies with an integrable majorant proportional to \(|x|^{-1/2}\). Simple zeros away from the fold are handled by the inverse-function coordinate. Away from the finite zero set the integrand is continuous and bounded.

A finite cover of each compact substrip \([\varepsilon,1-\varepsilon]\times[0,1]\) therefore shows that \(I(s)<\infty\) for every \(0<s<1\), and that \(I\) is continuous on \((0,1)\). It need not remain bounded as \(s\) approaches a boundary path with an arbitrary-order tie zero. The construction explicitly allows this.

### 2.3 A boundary-damped singular density

Let
\[
d(s)=\min\{s,1-s\},\qquad
\alpha(s)=
\begin{cases}
\dfrac{d(s)}{1+I(s)},&0<s<1,\\[6pt]
0,&s=0\text{ or }s=1.
\end{cases}
\]
Then \(\alpha\) is continuous, is positive in the open interval, and satisfies
\[
0\le \alpha(s)I(s)\le d(s)\longrightarrow0
\]
at either boundary.

For \(0<s<1\), define the extended-valued density
\[
w_s(u)=1+\alpha(s)|f(s,u)|^{-1/4},
\]
with \(w_s(u)=+\infty\) at a zero of \(f(s,\cdot)\). It is integrable. Let
\[
C(s)=\int_0^1w_s(u)\,du=1+\alpha(s)I(s),
\qquad
A_s(u)=\frac1{C(s)}\int_0^u w_s(v)\,dv.
\]
At \(s=0,1\), set \(A_s(u)=u\). Since \(w_s\ge1\), each \(A_s\) is a strictly increasing absolutely continuous homeomorphism of \([0,1]\). Let
\[
\theta_s=A_s^{-1}.
\]

The family \(A_s\) is jointly continuous. On compact subintervals of \(0<s<1\), this follows from the simple-zero and fold estimates above, which give \(L^1\)-continuous dependence of \(|f|^{-1/4}\). At the two parameter boundaries,
\[
\sup_{u\in[0,1]}|A_s(u)-u|
\le 2\alpha(s)I(s)\le 2d(s)\longrightarrow0.
\]
Thus \(A_s\to\mathrm{id}\) uniformly at \(s=0,1\). Their inverses \(\theta_s\) consequently depend jointly continuously on \((s,t)\), and \(\theta_0=\theta_1=\mathrm{id}\).

### 2.4 Slice regularity and tie stopping

For a fixed \(0<s<1\), the inverse derivative is
\[
\theta_s'(t)=
\frac{C(s)}
{1+\alpha(s)|f(s,\theta_s(t))|^{-1/4}}
\]
away from the finite zero set, and is defined to be zero when \(f(s,\theta_s(t))=0\).

At a simple zero, the local cumulative coordinate has order \(|u-u_0|^{3/4}\), so its inverse has order \(|t-t_0|^{4/3}\). At a fold, the cumulative coordinate has order \(|u-u_0|^{1/2}\), so its inverse has order \(|t-t_0|^2\). In both cases the displayed derivative extends continuously by zero. Hence every \(\theta_s\) is \(C^1\), strictly increasing, fixes 0 and 1, and satisfies
\[
\theta_s'(t)=0
\quad\text{whenever}\quad
f(s,\theta_s(t))=0.
\]
For \(s=0,1\), \(\theta_s=\mathrm{id}\); the original boundary angular velocity is already zero at every tie by Gate 5.1.

Define the reparameterized orientation
\[
\bar R_s(t)=R_s(\theta_s(t)).
\]
Every slice is \(C^1\), and its angular velocity is
\[
\bar\omega(s,t)=\omega(s,\theta_s(t))\,\theta_s'(t).
\]
At every interior tie, \(\theta_s'=0\), so \(\bar\omega=0\). At either boundary parameter, the original boundary angular velocity is zero at every tie.

**Gate 5.4 disposition: PROVED.** This construction handles fold creation/annihilation and arbitrary-order boundary tie zeros. The boundary damping is essential: using the undamped density \(|f|^{-1/4}\) at \(s=0,1\) would not be justified for arbitrary-order or flat boundary zeros.

## 3. Gate 5.5 — joint velocity continuity and translation lift

### 3.1 Joint angular-velocity continuity

The inverse derivative is bounded:
\[
0\le\theta_s'(t)\le C(s)\le 1+d(s)\le \frac32.
\]
For \(0<s<1\), the formula in §2.4 is continuous away from ties and tends to zero at every simple or fold tie. Thus \(\theta_s'\) is continuous in \((s,t)\) on the open parameter strip.

At a boundary tie \((0,u_0)\) or \((1,u_0)\), \(\theta_s\to\mathrm{id}\) uniformly and
\[
\omega(0,u_0)=0\quad\text{or}\quad\omega(1,u_0)=0.
\]
Since \(\omega\) is jointly continuous and \(\theta_s'\) is uniformly bounded, the product
\[
\bar\omega(s,t)=\omega(s,\theta_s(t))\theta_s'(t)
\]
tends to zero along every sequence approaching that boundary tie. At a boundary point that is not a tie, \(f\) is bounded away from zero in a neighborhood, \(\alpha(s)\to0\), and \(\theta_s'\to1\); hence the product tends to the original boundary angular velocity. Therefore \((s,t)\mapsto(\bar R_s(t),\bar\omega(s,t))\) is jointly continuous on the closed square.

Notice that \(\theta_s'\) itself need not converge to 1 at a boundary tie. The product is continuous because the boundary angular velocity vanishes there. This is why Gate 5.1 is needed before this construction.

### 3.2 Hybrid admissibility after stopping

The Gate 2 reduction means every slice has only finitely many isolated ties and no positive-duration segment interval. Away from ties, the active support point is unique and the point-mode no-slip law is used. At every tie, the reparameterized angular velocity is zero, so
\[
\bar\omega\times \bar R\,d_r=0,\qquad
\dot p=0=-\bar\omega\times\bar R\,b_{1,r}.
\]
Thus the instantaneous segment compatibility rule is satisfied at every tie. Strict-mode signs and the finite schedule are preserved by increasing reparameterization. Every slice is globally \(C^1\).

### 3.3 Translation lift

Define the active-point no-slip velocity
\[
\nu(s,t)=
-\bar\omega(s,t)\times
\bar R_s(t)b_{i,r}(\bar R_s(t)^Tn)
\]
on each strict mode, and use either endpoint support point at a tie. At ties the angular velocity is zero, so the two branch values agree. By Gate 3a and the joint continuity proved above, \(\nu\) is jointly continuous.

Set
\[
\bar p_s(t)=p_0+\int_0^t\nu(s,u)\,du.
\]
Then \((s,t)\mapsto\bar p_s(t)\) is continuous, each \(\bar p_s\) is \(C^1\), and \(\partial_t\bar p_s=\nu(s,t)\) is jointly continuous. The contact gap is constant on each strict interval and continuous at the finite tie set, so exact contact holds for all \(t\). Every tie satisfies the instantaneous compatibility equations.

At \(s=0\) and \(s=1\), \(\theta_s=\mathrm{id}\). The boundary paths are the original reduced, tie-stopped admissible paths, and their translation coordinates solve the same initial-value problem. Uniqueness of integration therefore gives
\[
\bar p_0=p^{(0)},\qquad \bar p_1=p^{(1)}.
\]
In particular, the complete translation endpoints already agree at both boundary parameters.

**Gate 5.5 disposition: PROVED.** The chosen reparameterized family has jointly continuous pose and velocity, and its translation lift is jointly continuous. This is a property of the constructed family, not a claim about arbitrary uniform-\(C^0\) homotopies.

## 4. Gate 5.6 — exact translation correction and boundary gluing

The lifted family has the correct initial translation \(p_0\), but at intermediate parameters its terminal translation may differ from the prescribed terminal translation. Define
\[
D(s)=\bar p_s(1)-p_1.
\]
Joint continuity of \(\bar p\) makes \(D\) continuous. Exact contact and the common terminal orientation imply \(D(s)\in n^\perp\). The boundary identities in §3.3 give
\[
D(0)=D(1)=0.
\]

### 4.1 A fixed-connector correction family

Use the same endpoint-paused, tie-stopped connector \(\gamma\) from Gate 3b for every \(s\), from the initial orientation to the fixed strict chart. Fix a smooth increasing endpoint-paused map \(\sigma\) and write \(\widetilde\gamma=\gamma\circ\sigma\). Use this same reparameterized connector in both the correction loop and the retrace-insertion collar, so their common boundary paths agree literally. The image \(D([0,1])\) is compact. Choose once and for all a finite rectangle subdivision sufficient for every vector in this bounded set. The exact rectangle widths depend continuously on \(D(s)\) and vanish when \(D(s)=0\).

More explicitly, use the uniform small-translation family \(L(R_*,v)\) from Theorem V Gate V3 at the fixed strict orientation \(R_*\) used in Gate 3b. It is defined for \(4\|v\|\le\mu_0^3\), returns to orientation \(R_*\), has exact translation displacement \(v\), is paused at both endpoints, and depends continuously on \(v\), with \(L(R_*,0)\) constant. Put \(D_{\max}=\max_{s\in[0,1]}\|D(s)\|\). Choose one integer \(N\ge\max\{1,4D_{\max}/\mu_0^3\}\). Define \(\operatorname{Rect}(-D(s))\) to be the concatenation of \(N\) copies of \(L(R_*,-D(s)/N)\), each started at the translated endpoint of the preceding copy. Translation equivariance of V3 makes each copy valid at its new starting position. Each contributes exactly \(-D(s)/N\), so the total displacement is exactly \(-D(s)\). The same fixed \(N\) works for every \(s\). Because V3's family is continuous and its zero-target path is constant, \(\operatorname{Rect}(-D(s))\) is continuous in the uniform pose topology and \(\operatorname{Rect}(0)\) is constant. In particular, no fixed-angle spin retrace remains in the zero-target limit.

Let
\[
L_s=\widetilde\gamma*\operatorname{Rect}(-D(s))*\widetilde\gamma^{-1}.
\]
By Gate 3b, this is an admissible based point-mode loop with zero net orientation change and translation displacement \(-D(s)\). Its dependence on \(s\) is continuous. Crucially,
\[
L_0=L_1=\widetilde\gamma*\widetilde\gamma^{-1},
\]
not the constant loop.

Before concatenation, endpoint-pause every \(\bar g_s=(\bar R_s,\bar p_s)\) by the fixed increasing map
\[
\chi(t)=3t^2-2t^3.
\]
This does not change its trace, contact, endpoint poses, or translation displacement, and makes its twist zero at both ends. The correction loop is endpoint-paused as well. Concatenate \(L_s\) with the translated copy of \(\bar g_s\) starting at the endpoint of \(L_s\). Since the loop contributes \(-D(s)\), the final translation is
\[
p_0-D(s)+\bigl(\bar p_s(1)-p_0\bigr)=p_1.
\]
The final orientation is the prescribed terminal orientation. Translation by \(-D(s)\in n^\perp\) preserves the contact equation. Endpoint pauses make the concatenation globally \(C^1\).

### 4.2 Exact original boundary paths: three collars

The central corrected family has the full connector retrace at \(s=0\) and \(s=1\). It must not be claimed to have the original paths as its boundary without removing that retrace. The exact gluing is:

1. **Endpoint-pause collar.** At the initial boundary, homotope the original reduced path through the increasing maps
   \[
   \chi_\lambda(t)=(1-\lambda)t+\lambda\chi(t)
   \]
   from \(\lambda=0\) to \(1\). This preserves admissibility and changes the path to its endpoint-paused version. Use the reverse collar at the final boundary.
2. **Retrace-insertion collar.** For \(0\le\lambda\le1\), insert before the paused boundary path the loop that follows \(\gamma(\lambda\sigma(2t))\) on its first half and its reverse on its second half, using the same fixed \(\sigma\) as above. At \(\lambda=0\) this is the constant loop; at \(\lambda=1\) it is exactly \(\widetilde\gamma*\widetilde\gamma^{-1}\), the zero-vector member of the central correction family. Every member has zero net translation, and all joins are paused. Use the reverse collar at the other end to remove the retrace.
3. **Central correction family.** Between the two full-retrace boundaries use \(L_s\) above. Since \(D(0)=D(1)=0\), the central family agrees exactly with the retrace-insertion collars at both ends.

The endpoint-pause and retrace-insertion collars are admissible fixed-complete-endpoint homotopies. The central correction family is continuous in the uniform pose topology, and every slice is globally \(C^1\), finite-schedule, exactly in contact, and satisfies the instantaneous tie rule. The three pieces therefore concatenate to a continuous homotopy whose boundary paths are the exact original reduced paths, not merely reparameterized representatives.

Finally, concatenate the Gate 2 and Gate 5.1 fixed-endpoint homotopies that reduce the two arbitrary original paths to these reduced, tie-stopped representatives. Reverse the corresponding reduction homotopy at the second boundary. This restores the exact arbitrary original boundary paths and preserves the complete \(SE(3)\) endpoints throughout.

**Gate 5.6 disposition: PROVED.** The translation correction is continuous in the parameter and the fixed-connector retrace is handled by explicit collars, so the exact boundary paths and complete endpoints are retained.

## 5. Theorem IV — equal-parity injectivity

**Theorem.** Let \(g^{(0)},g^{(1)}\) be any two paths in the declared finite-schedule, globally \(C^1\) hybrid path space with the same complete \(SE(3)\) endpoints. If their relative orientation parities agree in \(\pi_1(SO(3))\cong\mathbb Z_2\), then they lie in the same path component of that path space in the uniform \(C^0\) topology.

**Proof.** Apply Gate 2 to remove positive-duration segment intervals from both paths, and Gate 5.1 to stop pose velocity at every remaining boundary tie. The relative orientation parity is unchanged under these fixed-endpoint homotopies. Apply Gates 5.2–5.3 to obtain the relative orientation family. Apply Gate 5.4 to stop every interior simple or fold tie while matching the already-stopped arbitrary-order boundary ties. Gate 5.5 supplies a jointly continuous translation lift. Gate 5.6 corrects its terminal translation and glues the exact boundary paths using the endpoint-pause and connector-retrace collars. Concatenating these homotopies gives the required admissible fixed-complete-endpoint homotopy between the original paths. \(\square\)

## 6. Exact component classification

Gate 1 proves that relative orientation parity is constant on every path component. Gate 4 proves that, whenever the path space is nonempty, both parity values are represented. Theorem IV above proves that two paths with the same parity lie in the same component. Consequently the parity map induces a bijection
\[
\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right)
\cong \mathbb Z_2
\]
whenever the declared path space is nonempty. Thus it has exactly two path components.

If the path space is empty, its component set is empty; no nonemptiness assertion is made.

## 7. Scope and non-claims

This theorem is only for the exact path space defined in the canonical specification:

- finite schedule for each path;
- globally \(C^1\) pose slices;
- prescribed point/segment no-slip laws and instantaneous tie compatibility;
- fixed complete \(SE(3)\) endpoints;
- uniform \(C^0\) topology on pose paths.

It does not classify \(C^1\), \(W^{1,p}\), Skorohod, infinite-switch, Zeno, force-driven, friction-selected, or no-slip-and-no-spin path spaces. It does not establish cryptographic security or a novelty/priority claim.

The exact proof dependencies and scope restrictions are those in Gates 0–5.6 and the Gate 2/3a/3b records. Independent external specialist review remains a separate publication-hardening task.
