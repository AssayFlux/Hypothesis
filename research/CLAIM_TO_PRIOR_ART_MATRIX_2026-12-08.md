> **Status note:** this is a targeted prior-art snapshot prepared before the final Gate 5 proof. Its table entries describing Theorem IV as unproved are historical and have been superseded by the 9 December proof record. The prior-art analysis remains active; novelty and priority remain unresolved.

# Claim-to-prior-art matrix — Stage 3

**Date:** 2026-12-08  
**Repository:** `AssayFlux/Hypothesis`, canonical branch `Alpha`  
**Author:** Md Safarujjaman  
**Scope:** targeted primary-source comparison for the current SABNAM manuscript and Theorems I–IV.  
**Search limitation:** this is not an exhaustive MathSciNet/zbMATH subscription search, complete citation-network review, non-English systematic review, patent search, or independent referee report.

## Executive verdict

**Stage 3 deliverable completed as a targeted novelty assessment. Global novelty and priority remain UNRESOLVED.** The reviewed sources establish substantial prior art for the oloid geometry, rolling kinematics, geometric phase, rolling controllability, horizontal path-space topology, admissible path families, and stratified/hybrid control. No reviewed source was located that states the exact SABNAM Theorem III pairwise construction with its particular support-face model, isolated tie-stopping, contact-preserving translation lift, exact translation correction, globally C1 slices, fixed complete SE(3) endpoints, and uniform C0 family topology. That is a bounded search observation, not proof of novelty.

## Claim-to-prior-art matrix

| SABNAM claim or ingredient | Closest verified prior art | Exact overlap | Difference / current disposition |
|---|---|---|---|
| Oloid as convex hull of two perpendicular unit circles; circle coordinates | Dirnböck & Stachel (1997), §1, equations (1)–(6), pp. 106–108 | Same two-circle geometry and coordinate placement | **Known prior art.** Do not claim the body construction as new. |
| Constant support/ruling segment length \(\sqrt3 r\) | Dirnböck & Stachel (1997), Theorem 1, equation (5), p. 107 | Explicit proof that every generator has length \(\sqrt3\) at unit radius | **Known prior art.** SABNAM's support-face proof may be a useful convex-analysis formulation, not a new length result. |
| Oloid rolling development and contact-point kinematics | Dirnböck & Stachel (1997), especially §§2–4; Kuleshov et al. (2011), kinematic derivations and contact trajectories | Explicit rolling of the oloid and contact-point/ruling-direction formulas | **Known prior art / reparameterization.** The manuscript already records an equation-level parameter cross-check. No new rolling law claimed. |
| Segment no-slip at both endpoints forces angular velocity parallel to segment | Standard rigid-body velocity field; classical oloid generator rolling descriptions | The same instantaneous rigid-body constraint is inherent in two-point no-slip along a rigid segment | **Elementary model consequence, not a novelty claim.** Keep as a proposition under the declared support-face model. |
| Tie-orbit parameterization, elliptic period and ruling-direction rate | Dirnböck–Stachel (1997); Kuleshov et al. (2011) | Same classical rolling branch and developed generator evolution | **Parameterization/continuation, priority unresolved.** The manuscript itself derives the relation to the classical parameter. |
| Exact full-cycle translation and SO(3)/SU(2) endpoint extraction for the declared tie orbit | Dirnböck–Stachel (1997); Kuleshov et al. (2011); Levi (1993) | Prior explicit rigid motion, rolling holonomy, and geometric phase | The integrated expression may be a new extraction for this chosen parameterization, but no priority claim is cleared. **Novelty unresolved.** |
| General rolling controllability | Marigo & Bicchi (2000); Grong (2012); Moghadasi (2004) | Reachability/controllability for rolling bodies under their stated smooth-body constraints | **Known field.** SABNAM must not claim to introduce rolling controllability. Moghadasi's no-slip-and-no-spin model is not identical to SABNAM's no-slip-only point mode. |
| Geometric phase / rolling holonomy | Levi (1993) | Rolling convex surfaces, parallel transport, Gauss–Bonnet and rigid-body geometric phase | **Known prior art.** Only a model-specific exact calculation can be claimed, subject to priority verification. |
| Horizontal path-space homotopy | Boarotto & Lerario (2017), abstract and §§1–2, Theorems 4–5 | Under bracket-generating smooth sub-Riemannian hypotheses and W^{1,p} topology, horizontal path spaces have strong homotopy properties; in the sub-Riemannian case inclusion into ordinary path space is a homotopy equivalence | **Critical but not directly dispositive.** SABNAM's path constraint is stratified and changes at a support tie, includes an SE(3) translation lift and segment-axis compatibility, and uses globally C1 paths with uniform C0 homotopy topology. A precise reduction or non-applicability proof remains needed before submission. |
| Abstract homotopies of admissible path families | Lawson & Kizil (2017), Definitions 2.2–2.3; Theorem 3.5; Proposition 3.7; Theorem 3.8; Theorem 6.15 | Definition 2.2 requires the admissible family to be closed under concatenation, proper affine reparameterization and restriction. Theorem 3.5 shows all admissible paths with fixed initial point and common endpoint are admissibly homotopic when a continuous global selection exists. Proposition 3.7 gives a partial-selection version on a subspace. Theorem 6.15 treats trajectories of a completely nonholonomic smooth differential system, with its piecewise-smooth admissible trajectory family, and identifies its admissible homotopy path space with the ordinary simply connected cover. | **Very close, material prior art.** It is not automatically a theorem for SABNAM: the declared globally C1 finite-schedule path family is not shown to satisfy Definition 2.2's concatenation closure (concatenating arbitrary C1 paths need not preserve C1 at the join); the support-tie model changes its admissible velocity rule across a stratified set and is not yet represented by one completely nonholonomic smooth distribution; and the exact family topology/switching rules differ. However, a valid reduction, a suitable endpoint-flat/concatenation-closed reformulation, or a direct application may exist and must be investigated before novelty can be cleared. |
| Stratified configuration spaces with mode-dependent equations | Goodwine & Burdick (2001), abstract and main controllability test | Different equations on different strata and controllability consequences | **Known conceptual precedent.** It does not, from the inspected record, provide the SABNAM fixed-SE(3)-endpoint component classification. |
| Hybrid path-space topology | Collins (2005), abstract and trajectory-space framework; Davoren & Epstein (2008), §§1 onward | Topologies, convergence, compactness and hybrid time domains for hybrid trajectories | **Known topology literature.** Their trajectory models/topologies differ from SABNAM's finite-schedule globally C1 curves with fixed complete pose endpoints; detailed comparison still needed. |
| Geometric hybrid controllability | Barbero Liñán et al. (2020), abstract | Uses geometry/topology of jump sets to establish global controllability tests | **Known conceptual precedent.** Not a direct fixed-endpoint path-component theorem for this oloid model. |
| Theorem III: specified winding-1 / winding-3 loops are homotopic in the declared hybrid path space | Boarotto–Lerario (2017); Lawson–Kizil (2017); Goodwine–Burdick (2001); Collins (2005); Davoren–Epstein (2008) | Broad overlap in constrained path spaces, admissible homotopies and hybrid/stratified systems | No exact theorem statement was located in the inspected sources. The particular proof mechanism is model-specific. **Potential contribution only; novelty/priority unresolved pending full-text and citation-network comparison and human specialist review.** |
| Theorem IV: parity completely classifies all components | Same path-space literature | General topology may constrain the result or imply a reduction | **Not proved by SABNAM and not established by this search.** Equal-parity injectivity remains open; do not claim two components. |

## Primary sources checked

1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* 1(2) (1997), 105–118. Primary PDF: https://www.heldermann-verlag.de/jgg/jgg01_05/jgg0113.pdf. Theorem 1 and equation (5), p. 107; circle equations (1), p. 106.
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7(4) (2011), 825–835. DOI: https://doi.org/10.20537/nd1104006. Primary article: https://nd.ics.org.ru/nd1104006/.
3. M. Levi, “Geometric phases in the motion of rigid bodies,” *Archive for Rational Mechanics and Analysis* 122(3) (1993), 213–229. DOI: https://doi.org/10.1007/BF00380255.
4. A. Marigo and A. Bicchi, “Rolling Bodies with Regular Surface: Controllability Theory and Applications,” *IEEE Transactions on Automatic Control* 45 (2000), 1586–1599. DOI: https://doi.org/10.1109/9.880610. Institutional record: https://arpi.unipi.it/handle/11568/164132.
5. B. Goodwine and J. W. Burdick, “Controllability of Kinematic Control Systems on Stratified Configuration Spaces,” *IEEE Transactions on Automatic Control* 46(3) (2001), 358–368. DOI: https://doi.org/10.1109/9.911414. Institutional record: https://authors.library.caltech.edu/records/nrz6b-rk941.
6. S. Reza Moghadasi, “Rolling of a body on a plane or a sphere: a geometric point of view,” *Bulletin of the Australian Mathematical Society* 70 (2004), 245–256. DOI: https://doi.org/10.1017/S0004972700034468. Cambridge primary PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5B03B9421D274161CC0DAFBD3017759B/S0004972700034468a.pdf/div-class-title-rolling-of-a-body-on-a-plane-or-a-sphere-a-geometric-point-of-view-div.pdf.
7. P. J. Collins, “Hybrid Trajectory Spaces,” CWI Report MAS-R0501 (2005). Primary record/PDF: https://ir.cwi.nl/pub/10945/.
8. J. M. Davoren and I. Epstein, “Topologies and convergence in general hybrid path spaces,” MTNS 2008. Primary PDF: https://mathweb.ucsd.edu/~helton/MTNSHISTORY/CONTENTS/2008BLACKSBURG/DIGITALARCHIVE/Papers/126.pdf.
9. E. Grong, “Controllability of Rolling without Twisting or Slipping in Higher Dimensions,” *SIAM Journal on Control and Optimization* 50(4) (2012), 2462–2485. DOI: https://doi.org/10.1137/110829581.
10. M. Godoy Molina and E. Grong, “Geometric conditions for the existence of a rolling without twisting or slipping,” *Communications on Pure and Applied Analysis* 13(1) (2014), 435–452. DOI: https://doi.org/10.3934/cpaa.2014.13.435.
11. F. Boarotto and A. Lerario, “Homotopy properties of horizontal path spaces and a theorem of Serre in subriemannian geometry,” *Communications in Analysis and Geometry* 25(2) (2017), 269–301. DOI: https://doi.org/10.4310/CAG.2017.v25.n2.a1. Full primary PDF: https://intlpress.com/site/pub/files/_fulltext/journals/cag/2017/0025/0002/CAG-2017-0025-0002-a001.pdf.
12. J. Lawson and E. Kizil, “Homotopy Path Spaces for Families of Admissible Paths,” *Journal of Dynamical and Control Systems* 23 (2017), 635–654. DOI: https://doi.org/10.1007/s10883-016-9346-3. Institutional record: https://repository.lsu.edu/mathematics_pubs/577/. Author-provided full proof inspected: https://www.researchgate.net/publication/309622287_Homotopy_Path_Spaces_for_Families_of_Admissible_Paths.
13. A. Lerario and A. Mondino, “Homotopy properties of horizontal loop spaces and applications to closed sub-Riemannian geodesics,” *Transactions of the American Mathematical Society, Series B* 5 (2018), 91–128. Preprint: https://arxiv.org/abs/1509.07000.
14. M. Barbero Liñán, J. Cortés, D. Martín de Diego, S. Martínez and M. C. Muñoz Lecanda, “Global controllability tests for geometric hybrid control systems,” *Nonlinear Analysis: Hybrid Systems* 38 (2020), 100935. DOI: https://doi.org/10.1016/j.nahs.2020.100935.
15. M. Costa-Villegas and L. C. García-Naranjo, “Affine Generalizations of the Nonholonomic Problem of a Convex Body Rolling without Slipping on the Plane,” *Regular and Chaotic Dynamics* 30(3) (2025), 354–381. DOI: https://doi.org/10.1134/S1560354725510021.
16. D. Qian, Y. Jung and L. Mahadevan, “Phase transitions in the rolling of irregular cylinders and spheres,” *PNAS* 122(10) (2025), e2417161122. DOI: https://doi.org/10.1073/pnas.2417161122.

## Defensible contribution statement

The strongest statement currently supportable is:

> We give an explicit construction showing that one specified pair of strict point-contact loops with fibre winding numbers 1 and 3, which have the same complete pose endpoints, are homotopic through the declared finite-schedule globally C1 no-slip hybrid path space, with the homotopy continuous in the uniform C0 path topology. The construction uses a relative generic orientation homotopy, tie-stopping reparameterization, contact-preserving translation lift, and exact local translation corrections.

This is a **pairwise existence theorem**, not a path-component classification. It is not yet established that the result is new relative to the general admissible-path frameworks. Theorem IV's proposed two-component classification remains open. Theorem II's exact holonomy extraction also remains priority-unresolved.

## Stage 3 completion disposition

- Targeted primary-source search and comparison matrix: **COMPLETED**.
- Known classical ingredients separated from SABNAM-specific constructions: **COMPLETED**.
- Conservative contribution statement drafted: **COMPLETED**.
- Exhaustive systematic/citation-network search and full-text theorem-by-theorem comparison of Lawson–Kizil and all related sources: **NOT COMPLETED**.
- Novelty/priority: **UNRESOLVED**.
- Human specialist opinion on novelty: **NOT OBTAINED**.

No “first,” “novel,” “original theorem,” or priority claim is authorized by this audit.


### Detailed Lawson–Kizil comparison (full author proof inspected)

The author-provided proof text for Lawson and Kizil (2017) was inspected after the initial abstract-only check. The following exact results materially sharpen the prior-art comparison:

- **Definition 2.2:** an admissible family is nonempty and closed under concatenation, proper affine reparameterization, and restriction to subintervals.
- **Definition 2.3:** admissible homotopy is a continuous family whose slices are admissible paths, with a variable path domain and a fixed terminal state.
- **Theorem 3.5:** if a continuous global selection of admissible paths from a basepoint to every reachable point exists, then the admissible homotopy-class space maps homeomorphically to the reachable set. In particular, all admissible paths with the same endpoints are admissibly homotopic.
- **Definition 3.6 / Proposition 3.7:** a partial selection on a subspace Y gives the corresponding endpoint classification for admissible paths staying in Y.
- **Theorem 3.8:** a product decomposition and partial selection can reduce admissible path homotopy to a factor.
- **Theorem 6.15:** for a completely nonholonomic smooth differential system on a connected Riemannian manifold, with the associated piecewise-smooth trajectory family, the admissible homotopy path space is the simply connected covering of the manifold.

These are not merely adjacent keywords: they directly concern the classification of admissible paths with fixed endpoints. The key non-applicability issue is structural, not terminological. SABNAM's current path family consists of globally C1 paths and is not known to be closed under arbitrary concatenation; at the tie hypersurface the permitted instantaneous twist changes from unrestricted point-mode angular velocity to the segment-axis condition. A single smooth bracket-generating distribution covering the entire stratified path model has not been constructed. Theorem III's family is continuous in uniform C0 topology, whereas Lawson–Kizil formulate admissible homotopies in their own compact-open/quotient framework and require every slice to belong to an admissible family. No formal reduction of these hypotheses has yet been proved.

**Research consequence:** before claiming novelty, test whether the SABNAM path family can be replaced by an equivalent concatenation-closed piecewise-smooth admissible family, whether endpoint flattening preserves the exact pairwise theorem, and whether the tie-stratified rule can be encoded as a completely nonholonomic differential system or a partial-selection decomposition. If such a reduction succeeds, Theorem III may be a special case of established theory. If it fails, the precise obstruction may itself help delimit the contribution.

## Journal-scope triage (candidates only; no venue selected)

| Candidate | Officially described scope relevant to this manuscript | Fit assessment and caution |
|---|---|---|
| **Journal of Dynamical and Control Systems** (Springer) | Smooth dynamical systems with topological aspects; geometric control theory, Lie-algebraic and differential-geometric methods, sub-Riemannian geometry. Scope summary: https://www.icts.res.in/content/journal-dynamical-and-control-systems | **Best provisional scope match** if the paper is framed around geometric control and constrained path-space topology. The current hybrid tie-stratum and prescribed-control model must be made mathematically central and the novelty risk against Lawson–Kizil/Boarotto–Lerario resolved. |
| **Journal of Geometry and Physics** (Elsevier) | Algebraic/differential topology, real/complex differential geometry, global analysis, geometric control, Lie groups, classical mechanics and dynamical systems. Official journal description: https://shop.elsevier.com/journals/journal-of-geometry-and-physics/0393-0440 | **Possible secondary candidate** if the final paper emphasizes geometric holonomy, SO(3)/SU(2), and differential-geometric path topology. The journal positions itself at the geometry–physics interface; a purely abstract path-space theorem may be a weaker fit. |
| **Nonlinear Analysis: Hybrid Systems** (Elsevier / IFAC) | Mathematical concepts, tools and techniques for modelling, analysis and design of hybrid dynamical systems; the journal description encourages theory papers with relevant applications. Official description: https://shop.elsevier.com/journals/nonlinear-analysis-hybrid-systems/1751-570X | **Conditional candidate only.** The point/segment contact strata and switching rules are hybrid in form, but the present manuscript is an ideal geometric prescribed-control model with no applied case study. The journal's application expectations may make it a less natural first target. |

This is a scope-based shortlist, not a ranking by acceptance probability, impact, fees or prestige. No journal has been selected and no author instructions, page limits, fees, AI policies or submission checklist have yet been audited. Final choice belongs to the author after novelty and Stage 4 blockers are resolved.


## 9 December 2026 — formal theorem-level applicability addendum

The exact Lawson–Kizil definitions and theorem hypotheses, and the Boarotto–Lerario control-system hypotheses, are now compared in [FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md](FORMAL_PATH_SPACE_APPLICABILITY_AUDIT_2026-12-09.md). In particular:

- Lawson–Kizil Definition 2.2 requires closure under concatenation, proper affine reparameterization and restriction. The family of all globally (C^1) curves is not closed under arbitrary concatenation; endpoint-flatness alone does not repair the restriction axiom.
- Lawson–Kizil Theorem 3.5 additionally requires a continuous global selection, which SABNAM has not constructed. Proposition 3.7 and Theorem 3.8 require partial-selection/product data not currently supplied.
- Lawson–Kizil Theorem 6.15 concerns trajectories of a completely nonholonomic smooth differential system. No single smooth bracket-generating module has been constructed for the point/segment tie-stratified SABNAM velocity rule.
- Boarotto–Lerario use smooth affine control systems, bracket generation and (W^{1,p}) trajectory topology. No such representation or topology-equivalence proof has been established for SABNAM's hybrid path family and uniform-(C^0) homotopy.

These facts establish a precise **no-direct-reduction-currently-shown** disposition. They do not prove universal non-applicability and do not establish novelty. Stage 3 remains completed as a targeted assessment only; global priority remains unresolved.


## Theorem IV status update — 9 December 2026

Theorem IV is now internally proved for the exact finite-schedule, globally C1, prescribed-control oloid path space with fixed complete SE(3) endpoints and uniform C0 topology. This update changes the theorem's proof status, not the novelty conclusion. The reviewed literature does not establish a priority claim; a wider MathSciNet/zbMATH, citation-network, patent, multilingual and specialist review remains outstanding. See [RESEARCH_INDEX.md](../RESEARCH_INDEX.md).


| SABNAM Theorem VI | Synchronized hybrid J1 mode-itinerary rigidity | Broucke–Arapostathis (2002) already augment Skorokhod trajectory distance by the discrete metric on the ordered visited-location sequence; Collins (2005) and Davoren (2009) develop broader hybrid Skorokhod topologies. | **GENERAL MECHANISM PRIOR ART** | Theorem VI is a finite-mode SABNAM specialization and fold-event application; no novelty claim for the invariant or compactness mechanism. |


| SABNAM Theorem II — full-cycle pose/translation | Dirnböck–Stachel (1997), Theorem 4, pp. 114–115: explicit rolling pose matrix and centre path; Kuleshov et al. (2011): analytic contact trajectories and integrable no-slip kinematics. | **DIRECT CLASSICAL OVERLAP; EXACT EQUIVALENCE UNRESOLVED** | The elliptic period and displacement may be reparameterizations/endpoint evaluations of these known formulas. No novelty claim until a frame/parameter conversion is completed. |
