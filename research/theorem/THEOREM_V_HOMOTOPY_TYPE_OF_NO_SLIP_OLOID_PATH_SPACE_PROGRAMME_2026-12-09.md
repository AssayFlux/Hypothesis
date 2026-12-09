# Theorem V — Weak Homotopy Type of the Hybrid Support-Contact Path Space of the Oloid

**Author:** Md Safarujjaman  
**Canonical repository:** AssayFlux/Hypothesis  
**Canonical branch:** Alpha  
**Opened:** 2026-12-09  
**Current status:** **INTERNAL PROOF DOSSIER COMPLETE; INDEPENDENT SPECIALIST REVIEW OPEN**  
**Source proposal:** Claude (Anthropic), supplied by the author on 2026-12-09  
**Authority:** This document records the theorem statement, proof-gate history and controlling proof dependencies. The individual gate proof records are authoritative for their detailed arguments.

## 1. Theorem V statement

Use the exact finite-schedule, globally \(C^1\), prescribed-control hybrid no-slip path space fixed in Theorem IV:
- strict point-contact intervals and positive-duration segment-contact intervals;
- instantaneous segment compatibility at every tie time, including isolated ties;
- exact contact-height constraint throughout;
- exact complete \(SE(3)\) endpoints;
- finite mode schedule for each path;
- uniform \(C^0\) topology on pose paths.

Let \(M\) be the contact-pose manifold, \(g_i=(R_i,p_i)\in M\), and
\[
\mathcal P_V(g_0,g_1)
=\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1).
\]
Let
\[
\mathcal Q(R_0,R_1)
=\{R\in C([0,1],SO(3)):R(0)=R_0,\ R(1)=R_1\}.
\]
Then the orientation projection
\[
\rho:\mathcal P_V(g_0,g_1)\longrightarrow\mathcal Q(R_0,R_1),
\qquad (R,p)\longmapsto R
\]
is a weak homotopy equivalence for every pair of contact poses, including endpoints on the tie surface.

Consequently, every endpoint fibre is nonempty and
\[
\mathcal P_V(g_0,g_1)\simeq_w\Omega SO(3).
\]
There are exactly two path components. Each component is simply connected and has second homotopy group \(\mathbb Z\):
\[
\pi_0(\mathcal P_V)\cong\mathbb Z_2,\qquad
\pi_1(\mathcal P_V^{(c)})=0,\qquad
\pi_2(\mathcal P_V^{(c)})\cong\mathbb Z.
\]

**Proof status:** proved internally by Gates V0–V6 below. This is not a claim of peer review, exhaustive novelty, or publication acceptance.

## 2. Model reconciliation (V0)

The source proposal uses unit radius and world normal \(e_3\). These are harmless normalizations of the canonical Theorem IV model:
1. Radius \(r>0\) is reduced to one by dilation of body and translation coordinates by \(1/r\).
2. A fixed world rotation sends the support-plane normal \(n\) to \(e_3\).
3. The spatial angular-velocity convention \(\dot R=\widehat\omega R\) agrees with the repository convention.
4. The point-mode and segment-mode no-slip equations agree after \(d_r=rd\) is specialized to unit radius.
5. A constant path at a tie pose is admissible: it is a zero-velocity segment-mode path.

The path class is not enlarged. Infinite/Zeno schedules, velocity-corner paths, merely-\(W^{1,p}\) paths, mode-labelled hybrid \(J_1\) topology, force-driven dynamics and no-slip-and-no-spin rolling remain outside Theorem V.

**V0 disposition: RECONCILED.**

### Essential model distinction from classical oloid rolling

Theorem V concerns the **hybrid support-contact path space of the oloid convex hull**. The formal conclusion is a weak homotopy equivalence, not an asserted ordinary homotopy equivalence; therefore “weak homotopy type” is the precise publication wording. At a generic orientation the support face is one point on one generating circle; at the tie surface the support face is the segment joining the two active points. The contact-pose manifold therefore contains all orientations and is \(M\cong SO(3)\times\mathbb R^2\).

This is not the classical two-contact rolling model studied by Kuleshov, Hubbard, Peterson and Gede (2011), which assumes two simultaneous no-slip contact points at every instant and obtains a one-degree-of-freedom rolling system. Theorem V does not classify that lower-dimensional classical trajectory space. This distinction must appear in the abstract and introduction of any manuscript. See the [expanded prior-art and model-comparison audit](../THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md).

## 3. Proof gates and current dispositions

| Gate | Required result | Controlling proof record | Status |
|---|---|---|---|
| V0 | Exact model and path-space reconciliation | This section and Theorem IV specification | PROVED / RECONCILED |
| V1 | Continuous inverse-integral tie stopping for nonzero degree-\(\le2\) polynomials | [V1 proof](THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md) | PROVED |
| V2 | Exact rectangle displacement on a strict support chart | [V3 steering proof, §2](THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md) | PROVED |
| V3 | Exact small horizontal translation loops at every orientation | [V3 proof](THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md) | PROVED |
| V4 | Continuous paused local endpoint steering, including tie poses | [V4 proof](THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md) | PROVED |
| V5 | Endpoint map is a Serre fibration | [V5 proof](THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md) | PROVED |
| V6 | Orientation projection of fixed-endpoint fibres is a weak homotopy equivalence | [V6 proof](THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md) | PROVED |
| V7 | Independent hostile-reader/specialist verification | [Internal hostile-reader audit](THEOREM_V_INTERNAL_HOSTILE_READER_AUDIT_2026-12-09.md) completed; external specialist report still required | PARTIAL — INTERNAL DONE, INDEPENDENT REVIEW OPEN |

## 4. Proof architecture

### V1 — tie-stopping

For every nonzero real polynomial \(P\) of degree at most two, the density \(|P|^{-1/4}\) is integrable. After coefficient normalization, a degree-two sublevel estimate gives a uniform \(L^{3/2}\) bound. Vitali's theorem yields \(L^1\) continuity of the densities; their normalized cumulative integrals and inverses converge uniformly. The inverse derivative is
\[
\theta'_P(t)=I(P)|P(\theta_P(t))|^{1/4}.
\]
Simple, double and endpoint roots all give derivative zero. See the complete proof record.

### V2–V3 — rectangle steering

The world contact point \(X=p+Rb(q)\) satisfies \(\dot X=R\dot b\) in a strict point mode. A tilt-spin-reverse-tilt-inverse-spin rectangle therefore translates by \((I-Z(\delta))W(a)\). Two rectangles with opposite spins and carefully offset widths produce the exact cubic leading map
\[
\Phi=m^3(2\rho Jw_0+\sigma w_0)+O(m^4).
\]
The divided map extends smoothly through \(m=0\). Compact strict-side domains have nonvanishing steering directions, giving a uniform quantitative implicit-function theorem. The proof then verifies strictness, connector/retrace cutoff assembly, exact translation, finite-schedule admissibility and continuity at zero.

**Source-draft correction:** the bounds \(|\rho|,|\sigma|\le1\) do not imply \(|a_i|\le m\). The quantitative proof establishes the stronger \(|\rho|,|\sigma|<1/2\), which does imply \(|a_i|<m\) for \(m_0\le1/2\).

### V4 — local steering through tie poses

A product tubular metric around the smooth tie surface makes the normal coordinate of a short geodesic affine. A controlled normal-flow perturbation gives a nonzero quadratic discriminator with at most two roots. V1 stops the orientation velocity at every root. The no-slip lift is continuous by Theorem IV Gate 3a, and V3 corrects the remaining small horizontal translation. The resulting local connector is continuous, paused at both endpoints, and exactly constant on the diagonal.

### V5 — endpoint Serre fibration

Let \(E(g_0)\) be admissible paths starting at \(g_0\), with variable endpoint. Truncation \(g(t)\mapsto g(st)\) contracts \(E(g_0)\). The V4 local connector and a finite subdivision of any compact-disk homotopy give the covering homotopy property for disks. Thus the endpoint map is a Serre fibration, with nonempty fibres.

**Source-draft correction:** the original Hurewicz-fibration uniformization assertion is not used. A Serre fibration is sufficient for the long exact homotopy sequence needed in V6. No Hurewicz upgrade is claimed.

### V6 — fibre comparison

The orientation projection gives a map from the contact-pose endpoint Serre fibration to the ordinary orientation path-space endpoint fibration. Both total path spaces are contractible. The base map \(M\cong SO(3)\times\mathbb R^2\to SO(3)\) is a homotopy equivalence. Naturality of the long exact sequences gives isomorphisms on every positive homotopy group and a bijection on path components. Hence the fixed-endpoint orientation projection is a weak homotopy equivalence.

## 5. Prior art and novelty boundary

The endpoint-fibration and horizontal-path-space method is classical. Relevant precedents include Smale (1958), Sarychev (1991), Boarotto–Lerario (2017), and Caponio–Masiello–Suhr (2025). Oloid-specific kinematic and rolling-development literature includes Dirnböck–Stachel (1997) and Kuleshov–Hubbard–Peterson–Gede (2011).

The targeted literature audit did not locate a paper proving this exact weak-equivalence statement for the stated finite-schedule hybrid point/segment path space. That is not an exhaustive novelty opinion. MathSciNet/zbMATH database searches, citation-network completion, theses, patents, non-English literature and specialist consultation remain outstanding. Do not claim that the fibration method is new, and do not use “first” or “unprecedented” without further evidence.

See [Theorem V targeted prior-art and literature audit](../THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md).

## 6. Completion and remaining work

**Internal proof gates V0–V6: assembled and internally closed.** Theorem V's proof argument is complete at the exact declared scope, but independent specialist verification remains open. V5 discharges Theorem IV's nonemptiness condition for every endpoint pair in this same model. This is not external certification or publication acceptance.

**V7 and publication work remain open:**
- [Internal hostile-reader audit](THEOREM_V_INTERNAL_HOSTILE_READER_AUDIT_2026-12-09.md) is complete; independent specialist review is still required.
- independent specialist verification of the analytic, geometric-control and fibration arguments;
- exhaustive novelty/priority assessment;
- bibliography reconciliation and source verification;
- venue and policy checks;
- production and page-by-page inspection of a final typeset PDF;
- explicit author approval before any release, DOI action or submission.

No release, tag, DOI, public submission or new branch is authorized by this proof record.
