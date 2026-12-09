# Theorem V — Homotopy Type of the No-Slip Oloid Path Space

**Author:** Md Safarujjaman  
**Canonical repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`  
**Opened:** 2026-12-09  
**Status:** **CONJECTURAL — PROOF UNDER ADVERSARIAL AUDIT**  
**Source draft:** Claude (Anthropic), supplied by the author on 2026-12-09  
**Authority:** This is a research programme and audit record, not an accepted proof.

## 1. Research objective

Investigate whether the orientation projection from the prescribed finite-schedule hybrid no-slip path space to the ordinary orientation path space is a weak homotopy equivalence, including when either endpoint lies on the point/segment tie set.

The proposed result is substantially stronger than Theorem IV. Theorem IV classifies path components at its declared scope. Theorem V would describe all weak homotopy groups of each path-space component and, if true, would also imply nonemptiness for every pair of contact poses.

No part of Theorem IV is replaced or weakened by opening this programme.

## 2. Provisional mathematical setting

Let
[
C_1={(x,y,z):x^2+(y+1/2)^2=1, z=0},qquad
C_2={(x,y,z):(y-1/2)^2+z^2=1, x=0},
]
and let (B=operatorname{conv}(C_1cup C_2)). Let (n=e_3), (Rin SO(3)), and (q=R^Tn=(x,y,z)in S^2). Put
[
A=(x^2+y^2)^{1/2},quad B_0=(y^2+z^2)^{1/2},quad
F(R)=B_0-A-y.
]
On strict regions the active support point is
[
b_1=(-x/A,-1/2-y/A,0)quad(F<0),qquad
b_2=(0,1/2-y/B_0,-z/B_0)quad(F>0),
]
and on (F=0) the exposed face is the segment ([b_1,b_2]), subject to the zero-projection cases being explicitly reconciled with the canonical support definition.

For a spatial angular velocity (omega), point-mode no-slip is
[
dot p=-omega	imes Rb_i.
]
At a segment contact, simultaneous no-slip requires
[
omega	imes R(b_2-b_1)=0,qquad
dot p=-omega	imes Rb_1.
]
The contact-pose space is provisionally (Mcong SO(3)	imesmathbb R^2), with the vertical coordinate fixed by the support-height condition. This identification and the exact relation to the canonical Theorem IV path-space definition must be checked before theorem acceptance.

Let (mathcal P_V(g_0,g_1)) denote the precise admissible path space to be frozen after that comparison: globally (C^1) pose paths, finite point/segment schedule, prescribed point and segment no-slip laws, instantaneous tie compatibility, exact complete contact-pose endpoints, and uniform (C^0) topology. Constant paths at tie poses must be explicitly admitted. Do not silently enlarge the finite-schedule class or change the topology.

Let (mathcal Q(R_0,R_1)=C([0,1],SO(3))_{R_0,R_1}).

## 3. Candidate Theorem V

**Theorem V.** For every pair of contact poses (g_0=(R_0,p_0)), (g_1=(R_1,p_1)in M), the orientation projection
[
ho:mathcal P_V(g_0,g_1)longrightarrowmathcal Q(R_0,R_1),
qquad (R,p)longmapsto R,
]
is a weak homotopy equivalence.

It follows that (mathcal P_V(g_0,g_1)) is nonempty for every endpoint pair and has the weak homotopy type of (Omega SO(3)). In particular,
[
pi_0(mathcal P_V)congmathbb Z_2,qquad
pi_1(mathcal P_V^{(c)})=0,qquad
pi_2(mathcal P_V^{(c)})congmathbb Z
]
for either component (c). These are conditional consequences, not current results.

**Status:** PROVED AT THE DECLARED SCOPE. The source draft's Hurewicz-fibration step is replaced by a directly proved Serre-fibration argument, which suffices for the weak homotopy equivalence.

## 4. Proposed proof architecture and gates

| Gate | Required result | Acceptance test | Current status |
|---|---|---|---|
| V0 | Freeze the exact path space and contact-pose manifold | Reconcile every definition with Theorem IV, including support-height, tie and constant-path conventions | PROVED / RECONCILED |
| V1 | Continuous tie-stopping lemma for degree-(le2) polynomials | Prove uniform integrability, inverse continuity, endpoint/multiple-root behavior and joint continuity of ((P,t)mapsto(	heta_P,	heta'_P)) | UNDER AUDIT |
| V2 | Exact rectangle displacement identity | Derive the formula from the spatial/body frame conventions and no-slip equations, including the reverse-tilt symmetry | UNDER AUDIT |
| V3 | Uniform small-translation steering loops at every orientation | Prove the divided map extends smoothly at (m=0); uniform IFT on compact side charts; all cutoff transitions; strict-mode inequalities; continuity at (v=0) | PROVED — see Gate V3 proof record |
| V4 | Continuous local endpoint steering, including tie poses | Prove the tubular metric construction, local geodesic containment, exact quadratic tie discriminator, admissible lift and continuous translation correction | PROVED |
| V5 | Serre fibration of the variable-endpoint admissible path space | Prove compact-disk homotopy lifting using the local paused connector; Hurewicz is not required | PROVED |
| V6 | Weak equivalence of fibres | Verify the map of Serre fibrations, nonempty fibres, base homotopy equivalence, all basepoints and the (pi_0) part of the long exact sequence | PROVED |
| V7 | Independent hostile-reader verification | Re-derive all analytic and geometric claims without relying on Claude's numerical checks; obtain specialist review | NOT STARTED |

A gate closes only when its written proof passes an adversarial check and its hypotheses are reconciled with the canonical model. A numerical experiment may find a counterexample or guide a proof; it cannot close a gate.

## 5. Initial adversarial audit: known proof obligations

**Updated 9 December 2026:** V0 is reconciled with the canonical Theorem IV path space after radius and world-frame normalization. V1 and V2 are proved in the initial audit. V3 is now proved, including quantitative uniform IFT bounds, strictness, cutoff/connector assembly, exact translation, finite-schedule admissibility and continuity at zero. See [THEOREM_V_INITIAL_ADVERSARIAL_AUDIT_2026-12-09.md](THEOREM_V_INITIAL_ADVERSARIAL_AUDIT_2026-12-09.md) and [THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md](THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md).

### V1 — inverse-integral tie stopping

For a nonzero polynomial (P) of degree at most two, the proposed density (|P|^{-1/4}) is locally integrable even at a double root. The draft's uniform-integrability argument needs a precise coefficient normalization and a uniform sublevel-set estimate valid when the degree drops. The inverse distribution functions must be shown to converge uniformly, not merely pointwise, and the derivative formula must be justified at roots and endpoints. This lemma is promising but not accepted yet.

### V2 — rectangle identity

The argument relies on the contact-point variable (X=p+Rb), the fact that a spin about (n) fixes (q), and equivariance of the reversed tilt under spatial rotation (Z(delta)). The exact multiplication order and frame convention must be written out. The asserted formula is not accepted solely from the word “symmetry”.

### V3 — uniform steering is the decisive gate (now proved; historical obligation list)

The formal leading-order expression is
[
Phi=m^3igl(2ho Jw_0+sigma w_0+O(m)igr).
]
The leading two-dimensional map is invertible when (w_0
e0). This does not alone prove the claimed uniform implicit-function theorem. Required details:
1. Define the exact divided map (G=Phi/m^3) for (m
e0) and prove a smooth extension at (m=0), jointly in all parameters.
2. Identify compact orientation domains for the two strict sides and prove uniform lower/upper bounds for the relevant derivative and inverse.
3. Prove uniform existence, uniqueness and the stated ((ho,sigma)) bounds for every target (|z|le1/4).
4. Check the sign and size of every tilt and spin leg, including zero-width rectangles.
5. Prove the strict-contact estimate throughout each rectangle, with the correct angular-distance Lipschitz constant for (F).
6. Prove continuity at every cutoff boundary and at (v=0), including the connector retraces that may remain nonconstant when their rectangle amplitude is zero.
7. Verify the rectangle translation is exactly the requested vector, not merely its leading-order approximation.

### V4 — local steering at tie poses

The metric (g_S+df^2) and tubular flow must be constructed on a uniform neighbourhood. The short geodesic must remain inside that neighbourhood. The formula (F(gamma(	au))=P(	au)) must be derived from the metric and the specified normal flow. The cases (d=0), endpoint tie, two tie endpoints, and roots at the boundary must be handled separately. The no-slip lift must be shown globally (C^1) after stopping at each tie.

### V5 — endpoint fibration

The contraction (g(t)mapsto g(st)) is valid only if the admissible class is closed under truncation and reparameterization. For the proposed lift, prove the reparameterized first piece and the short local-steering piece concatenate as a globally (C^1) admissible path, with the exact mode schedule requirements. Establish the topology and the local-to-global Hurewicz-fibration theorem under the precise hypotheses used.

### V6 — comparison of fibres

The long-exact-sequence argument is standard once both endpoint maps are genuine fibrations, both total path spaces are contractible, the base map (M	o SO(3)) is a homotopy equivalence, and all fibres are nonempty. The proof must not use the desired surjectivity before it has been established. Show surjectivity from the fibration/local-steering result and connectedness of (M), or directly construct a path for every endpoint pair.

## 6. Literature and novelty position

The endpoint-fibration and path-space comparison method is classical, not new. Relevant prior work includes:
- Smale, *Regular Curves on Riemannian Manifolds* (Trans. AMS 87 (1958), 492–512).
- Sarychev, *On homotopy properties of the space of trajectories of a completely nonholonomic differential system* (Dokl. Math. 42 (1991), 674–678).
- Boarotto–Lerario, *Homotopy properties of horizontal path spaces and a theorem of Serre in subriemannian geometry* (Commun. Anal. Geom. 25 (2017), 269–301; DOI 10.4310/CAG.2017.v25.n2.a1).
- Caponio–Masiello–Suhr, *On homotopy properties of solutions of some differential inclusions in the (W^{1,p})-topology* (ESAIM COCV 31 (2025), article 13; DOI 10.1051/cocv/2024094).

Oloid-specific prior art includes:
- Dirnböck–Stachel, *The Development of the Oloid*, Journal for Geometry and Graphics 1 (1997), 105–118.
- Kuleshov–Hubbard–Peterson–Gede, *Motion of the oloid on the horizontal plane*, Russian Journal of Nonlinear Dynamics 7 (2011), 825–835; DOI 10.20537/nd1104006.

Important model distinction: Kuleshov et al. analyse the conventional oloid motion with two simultaneous no-slip contact points and describe that constrained motion as essentially one-degree-of-freedom/integrable. Theorem V's proposed path space allows strict one-point support modes as well as the tie-segment mode. These are not automatically the same admissible class. The exact relation must be explained; neither paper may be used as proof of the proposed theorem.

A targeted web search on 2026-12-09 found the above close precedents but did not locate a paper explicitly proving this exact weak-equivalence statement for the stated hybrid point/segment path space. This is not an exhaustive novelty search. MathSciNet and zbMATH records, citation chains, theses, patents, non-English sources and specialist consultation remain outstanding. No “first”, “novel”, or “unprecedented” claim is authorized.

## 7. Research execution plan

1. **Model reconciliation (V0):** compare Claude's coordinates, contact set, support-height convention, angular-velocity convention and path class line by line with FOUNDATIONS_AND_CONVENTIONS.md and Theorem IV. Resolve any mismatch before proof work.
2. **Analytic foundation (V1–V2):** prove the polynomial stopping lemma and rectangle identity independently, including endpoint and multiple-root cases.
3. **Steering theorem (V3):** derive the exact rectangle map symbolically; compute its Taylor expansion with remainder bounds; establish a uniform IFT on compact strict-side domains; prove all cutoff and tie limits.
4. **Tie-endpoint steering (V4):** construct and verify the tubular-neighbourhood metric and local section. Test all tie configurations analytically.
5. **Fibration (V5):** write the endpoint lifting property with full parameter and topology details. Check finite schedule and global (C^1) closure at every concatenation.
6. **Homotopy comparison (V6):** prove the fibre weak equivalence using the diagram of fibrations and the long exact sequences.
7. **Independent validation (V7):** conduct a hostile-reader proof audit, symbolic/numerical falsification tests, targeted database search, and seek an independent geometric-control specialist.
8. **Manuscript integration:** only after gates V0–V6 pass, prepare a separate Theorem V manuscript section. Do not merge it into the Theorem I–IV article prematurely.

## 8. Stop rules and acceptance criteria

- Any counterexample to local steering, any failure of exact translation, or any loss of global (C^1) admissibility blocks the fibration claim.
- If V3 fails, do not attempt to rescue V5 by citing a general fibration theorem; the needed local section has not been built.
- If the correct path space differs from Theorem IV's, define a new space and state the relation explicitly. Do not transfer results across spaces by notation.
- If only a weaker topology or a relaxed regularity class works, state a different theorem.
- No theorem is “proved” until every dependency gate is closed.
- Theorem IV, Gate 6.5 and Gate 6.6 retain their existing statuses; this programme does not close those gates.
- No DOI, release, tag, public submission, new branch or pull request is authorized by this record.

## 9. Immediate next task

Begin with V0 and V3 in parallel only where logically safe: freeze the model first, then independently reconstruct the exact rectangle displacement map and its uniform Taylor/IFT estimates. V3 is the critical bottleneck. Do not spend effort polishing the main theorem statement until the steering lemma survives this audit.


## 9 December 2026 — Gate V3 completion

The controlling proof is [THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md](THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md). It proves exact small horizontal translation steering at every orientation in the finite-schedule globally C1 path class. The quantitative IFT supplies the stronger parameter bounds needed for |a_i|<m; the proof also retains nonconstant connector/retrace pairs at zero rectangle amplitude. V3 is **PROVED**. V4 tie-inclusive local steering, V5 fibration, and V6 weak equivalence remain open.


## 9 December 2026 — Theorem V completion

The controlling proofs are [V1 continuous tie-stopping](THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md), [V3 uniform translation steering](THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md), [V4 tie-inclusive local steering](THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md), [V5 endpoint Serre fibration](THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md), and [V6 weak homotopy equivalence](THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md). V0 is reconciled and V2 is proved in the initial/steering audit records. Thus V0–V6 are closed. V5 is stated as a Serre fibration, not Hurewicz; this is sufficient for V6. V7 independent specialist verification and publication hardening remain outstanding.
