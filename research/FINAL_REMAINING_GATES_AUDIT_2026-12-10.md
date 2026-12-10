# Research completion audit and remaining external gates

**Date:** 10 December 2026  
**Repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha` only  
**Author:** Md Safarujjaman  
**Purpose:** distinguish internally completed mathematics from work that requires independent people, physical specimens, or additional model assumptions.

## Executive disposition

The ten-result programme is **internally developed at the exact scopes stated in the individual manuscripts**. This does not mean every result is independently verified, novel, or physically validated. The central path-space result is an internal V0–V6 proof dossier using a Serre-fibration argument; the stronger Hurewicz claim is deliberately not made.

This audit closes documentation inconsistencies found during the 10 December review and records a targeted literature search. It does not falsely close gates that require external expertise or measurements.

## 1. Current theorem-by-theorem disposition

| Result | Internal disposition | Remaining work that cannot be inferred from the proof or CI |
|---|---|---|
| Support-face classification | Proved for the specified convex hull of the two perpendicular generating circles. | Independent review; known oloid properties must remain credited as prior art. |
| Tie-stratum flow and cycle holonomy | Derived under the declared spatial/body-frame and phase conventions. | Independent derivation and priority search for the full closed-cycle expressions. |
| Explicit winding-1/winding-3 deformation | Proved for the one specified pair. | Independent adversarial review; do not present it as a classification. |
| Fixed-endpoint component classification | Internally proved for finite-schedule, globally C1 paths with exact complete endpoints and uniform C0 topology. | Independent review of the tie-stopping, relative genericity, translation-lift and endpoint-correction chain. |
| Weak homotopy type | Internal V0–V6 dossier proves the orientation projection is a weak homotopy equivalence at the stated scope. V5 proves the endpoint map is Serre, not Hurewicz. | Specialist verification of the connector construction, compact-parameter lifting, and long-exact-sequence comparison; exhaustive priority review. |
| Synchronized hybrid J1 itinerary rigidity | Internally proved for the stated finite-switch, synchronized pose-and-mode topology. | Independent review; no complete component classification is claimed. |
| Tie-segment impact | Analytically closed for frictionless rigid-body line contact with both endpoints closing and a common Newton coefficient e in [0,1]. | Measure restitution on a specified specimen; friction, compliance, unequal local restitution and repeated impacts require new models. |
| Rolling-resistance entropy | Analytically closed for a one-coordinate viscous generalized resistance law and a lumped thermal reservoir. | Measure c_r, C and h for a specified specimen/contact pair; spatial viscoelasticity and open-system fluxes are outside scope. |
| Density/inertia stability | Analytically closed for frozen density profiles and torque-free detached flight. | Specify or measure admissible density modes; validate flight-phase assumptions; mass flux and continuous-contact rolling stability require new equations. |
| Scale/frame covariance | Internally proved for positive radius dilation and proper rigid world-frame transformations of the declared kinematic model. | Independent review; no general novelty claim is made for ordinary covariance. |

## 2. Mathematical consistency checks performed in this audit

1. Reconciled the old conditional nonemptiness wording for the component classification. Theorem V Gate V5 supplies an admissible finite-schedule connector between every pair of contact poses, so the earlier nonemptiness condition is discharged at the declared model scope.
2. Confirmed the proof chain does not claim a Hurewicz fibration. The V5 construction proves the compact-disk homotopy lifting property required for a Serre fibration; V6 uses the corresponding long exact homotopy sequences.
3. Rechecked the impact model's exact scope: full row rank makes the Delassus matrix positive definite; strict convexity gives a unique effective endpoint-moment impulse, not a unique distributed pressure measure. The common-restitution law is a model choice, not a universal material law.
4. Rechecked the thermal model's system boundary: dissipated mechanical power enters the lumped thermal node once, and body-plus-reservoir entropy production is nonnegative. The coefficients remain empirical.
5. Rechecked the density result's distinction between a frozen density parameter and time-dependent mass transport. The inertia-gap inequality is sufficient, not an exact general destabilization threshold.
6. Corrected the Rakshit–Chatterjee DOI in the Theorem VII physical-closure dossier to `10.1016/j.ijmecsci.2015.08.019`.
7. Corrected the Vancouver first-citation order in the density/inertia discussion so reference 22 is introduced before reference 23; added a regression test that checks first appearance order across all 24 references.

## 3. Targeted prior-art review — 10 December 2026

Searches were run for the oloid convex-hull definition and rolling mechanics; support-face and tie-segment geometry; oloid inertia; geometric control on stratified spaces; hybrid path-space topologies; homotopy of horizontal/admissible path spaces; simultaneous rigid-body impact and Newton restitution; rolling-resistance thermodynamics; and intermediate-axis stability.

### Directly relevant prior work located

- **Oloid geometry and rolling:** Dirnböck and Stachel (1997) define the oloid as the convex hull of two unit circles in perpendicular planes, each passing through the centre of the other, and derive classical geometry/rolling properties. Kuleshov, Hubbard, Peterson and Gede (2011) study the classical simultaneous two-contact oloid rolling problem. The present hybrid support-face path-space model must remain clearly distinguished from that classical one-degree-of-freedom motion. The repository's equation-level comparison also records that Dirnböck–Stachel's Theorem 4 (pp. 114–115) already gives an explicit rigid-motion/centre-path formula, while Kuleshov et al. derive the classical contact trajectory and generator direction. Accordingly, the segment-orbit translation in the current Theorem II is an exact closed-orbit assembly of known rolling kinematics, not a newly discovered physical rolling law. Any novelty claim for its normalized elliptic period or closed-cycle (SE(3))/(SU(2)) bookkeeping remains unestablished.
- **Stratified and hybrid path spaces:** Goodwine and Burdick (2001), Collins (2005), and Davoren and Epstein (2008) establish relevant prior frameworks for stratified configuration-space controllability and hybrid trajectory/path-space topology. These works prevent any broad claim that hybrid path-space topology itself is new.
- **Admissible and horizontal path spaces:** Boarotto and Lerario (2017) prove strong fibration and homotopy results for horizontal path spaces under their affine/sub-Riemannian hypotheses; Lawson and Kizil (2017) study homotopy path spaces for admissible families. These are close conceptual neighbours, but the hypotheses and path classes differ from the finite-schedule globally C1 hybrid point/segment support-contact class here. A specialist must decide whether the present proof is genuinely distinct and whether the comparison is mathematically sufficient.
- **Hybrid J1 topology:** Davoren and Epstein (2008), Freeman and Swart (2023), and Kern (2024) are relevant to convergence/topology on hybrid or Skorokhod path spaces. The repository's synchronized pose-and-mode metric and itinerary result need comparison against the precise definitions in these works; no general priority claim is made.
- **Impact:** Stronge (2000), Johansson (2001), and Rakshit and Chatterjee (2015) establish that rigid-body impact and simultaneous-impact restitution laws are model-dependent. The present result's limited contribution is the oloid tie-segment endpoint-rank and exact barycentric-moment reduction under its declared frictionless common-restitution law.
- **Thermal rolling resistance:** Hyttinen et al. (2024) study thermodynamic transient rolling resistance with nonlinear viscoelasticity. The current linear generalized resistance and lumped thermal node are a minimal phenomenological model, not a replacement for that richer contact physics.
- **Density and inertia:** Huisman (2026) derives the inertia tensor of a uniformly dense oloid. Leine et al. (2021) treat extended intermediate-axis stability for rigid-body flight/rockfall. The present extension concerns prescribed density modes, exact central-inertia variation and a gap-preservation bound; the classical Euler intermediate-axis theorem is not claimed as new.
- **General rolling models:** Costa-Villegas and García-Naranjo (2025) give affine generalizations of convex-body rolling without slipping. This further reinforces the need to state the exact contact law and avoid broad claims about all rolling bodies.

### Search conclusion and limits

No directly matching publication was located in these targeted searches for the exact combination of (i) the oloid convex-hull support-face stratification, (ii) the prescribed hybrid point/segment no-slip path class, (iii) finite schedules and globally C1 pose paths, (iv) exact complete SE(3) endpoints, and (v) the stated uniform C0 weak-homotopy comparison. **This is not an exhaustive search and is not evidence of priority.** It does not justify the word “first,” “novel,” or “new theorem” in a publication claim. Exhaustive database searches, citation chaining, preprint review and an independent specialist assessment remain required.

## 4. External gates — explicitly not marked complete

### Independent mathematical review
A specialist in geometric control/topology must check the full V0–V6 and III–IV proof dossiers line by line, especially:
- parameterized tie-stopping at folds and arbitrary-order boundary ties;
- uniform small-translation steering and the strict-chart margin;
- continuity of the tie-inclusive local connector;
- the compact-disk Serre lifting construction;
- the naturality and component-torsor argument in V6.

A successful internal proof audit or numerical workflow cannot substitute for this review.

### Physical calibration and validation
No measured specimen data are present in the repository. The following values cannot be invented:
- VII: restitution coefficient(s), and any friction/compliance data if the model is extended;
- VIII: rolling-resistance coefficient c_r, heat capacity C, thermal conductance h, and the applicable thermal system boundary;
- IX: reference density field, admissible density perturbation eta, and flight-phase angular-momentum conditions.

A physical validation campaign needs a defined specimen, geometry and mass-property measurements, sensor calibration, uncertainty estimates, repeat trials, and comparison against the model's declared assumptions. No experiment is claimed to have been run.

### Scope extensions
The following remain separate research problems: a force/friction-selected continuous rolling law; tangential friction and compliant/repeated impact; distributed thermal/viscoelastic dynamics; time-dependent density transport and mass-flux momentum; continuous-contact rolling stability; infinite-switch/Zeno path spaces; mode-labelled J1 component classification; and transfer to another specifically defined convex body.

### Security claims
No cryptographic hardness, one-wayness, collision resistance, post-quantum security, or quantum advantage is proved. The mathematical results must not be marketed or used as a cryptographic primitive without a separate construction and formal security reduction.

## 5. Publication control

- The thesis remains an internally assembled research manuscript, not a peer-reviewed thesis or accepted publication.
- The ten SVG figures are explanatory vector plates; they are not experimental data or simulations.
- The integrated PDF must be rebuilt after any source edit and then visually checked as a fresh artifact.
- Every bibliography entry must be checked against the primary publisher/preprint record before submission. The targeted web review is not a complete metadata audit.
- No DOI deposit, public release, journal submission, or external professor-review package is authorized by this audit.

## 6. Reproducibility

Run the repository unit suite and the Alpha XeLaTeX manuscript workflow. Passing tests establish only the tested implementation and document constraints. They do not establish mathematical truth, novelty, physical validity, or independent reproducibility.


## 7. Targeted source checks added on 10 December 2026

The following primary or institutional records were opened during the continued audit:

- Dirnböck and Stachel, The Development of the Oloid (1997), publisher-hosted Journal for Geometry and Graphics PDF: https://www.heldermann-verlag.de/jgg/jgg01_05/jgg0113.pdf. The paper treats the oloid's geometry, developable surface and explicit classical rolling motion.
- Kuleshov, Hubbard, Peterson and Gede, Motion of the oloid on the horizontal plane (2011), journal record and full-text links: https://nd.ics.org.ru/nd1104006/ and https://www.mathnet.ru/php/archive.phtml?jrnid=nd&option_lang=eng&paperid=294&wshow=paper. The authors describe the classical two-contact no-slip motion as integrable/essentially holonomic; this must not be conflated with the repository's declared hybrid point/segment path space.
- Boarotto and Lerario, Homotopy properties of horizontal path spaces and a theorem of Serre in subriemannian geometry (2017), journal PDF: https://intlpress.com/site/pub/files/_fulltext/journals/cag/2017/0025/0002/CAG-2017-0025-0002-a001.pdf. Their endpoint maps are Hurewicz fibrations under their stated horizontal/affine-control hypotheses and W1,p topology; the theorem is a close conceptual neighbour, not an automatic transfer to the present model.
- Lawson and Kizil, Homotopy Path Spaces for Families of Admissible Paths (2017), institutional record: https://repository.lsu.edu/mathematics_pubs/577/.
- Davoren and Epstein, Topologies and convergence in general hybrid path spaces (MTNS 2008), original conference paper: https://mathweb.ucsd.edu/~helton/MTNSHISTORY/CONTENTS/2008BLACKSBURG/DIGITALARCHIVE/Papers/126.pdf.
- Rakshit and Chatterjee, Scalar generalization of Newtonian restitution for simultaneous impact (2015), publisher record: https://www.sciencedirect.com/science/article/abs/pii/S0020740315003082. It explicitly notes that fundamental impact restrictions do not uniquely determine an outcome without additional modeling assumptions; this supports the manuscript's strict model-specific restitution boundary.
- Hyttinen et al., A semi-physical thermodynamic transient rolling resistance model with nonlinear viscoelasticity (2024), publisher record: https://link.springer.com/article/10.1007/s11043-023-09650-8. This is richer tyre/contact thermodynamics, not a validation of the repository's one-coordinate lumped model.
- Huisman, The moment of inertia tensor of an oloid (2026), arXiv: https://arxiv.org/abs/2603.15145. It derives the uniform-density inertia tensor; the repository's density-profile perturbation result must be framed as an extension of that baseline, not as the first oloid inertia calculation.
- Flapper et al., Settling dynamics of an oloid (online 30 November 2026), Cambridge Journal of Fluid Mechanics: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/settling-dynamics-of-an-oloid/A6DC0A43481AFF908559FCA8CB7FD269. This recent experimental/numerical dynamics study is relevant physical prior art but addresses fluid-coupled settling, not the finite-schedule hybrid path-space classification.

These checks improve source traceability and sharpen the prior-art boundaries. They do NOT complete field-by-field verification of every bibliography item, citation support, citation chaining, MathSciNet/zbMATH review, dissertation/non-English search, or an exhaustive priority search. No novelty or priority conclusion is made.

## 8. Typesetting inspection finding

The fresh artifact for source revision 9d20562171399905e9b763c7fc7705487babd815 contained all 12 PDFs and 378 pages. Contact sheets were rendered for all 12 files and reviewed. The review exposed clipped unbreakable bibliography URLs and long repository-proof filenames in Theorems III–V and the integrated documents. The shared typesetting adapter was changed to format repository-record bullets with breakable TeX path tokens and to load xurl for long URLs. Regression tests were added for both behaviors. The updated test workflow passed at commit 44ce1180cbd9bf55d8a1d511040215c98cec0fd1; the corresponding fresh PDF rebuild is tracked separately and must pass before the corrected PDFs can be called final. The 9d205621 artifact is superseded for publication use because its clipping defect is known.

A contact-sheet review is a visual screening pass, not a full-resolution page-by-page examination. After the corrected rebuild, the output still needs automated page-boundary checks and high-resolution review of the pages containing references, repository records, equations, and figures. The master and thesis are long documents, so their full-resolution review is not claimed complete.


## 9. Integrated-PDF code and running-header corrections

A high-resolution review of the I–VI master found that long Python lines in the reproducibility appendix extended beyond the right text boundary. The I–X thesis also had a long appendix running title crowding the page number. These are presentation defects, not mathematical defects, but they are unacceptable in a publication copy.

The shared PDF builder now uses Pandoc's listings backend with explicit line breaking for code blocks, and a short neutral SABNAM running header with a separate page number. Regression tests check that the listings configuration and concise headers are present. The theorem-by-theorem workflow passed all 12 jobs at commit 342b257edf6ce556771e875d1731f237ef787339, including the updated typesetting-adapter tests. The fresh PDF build for that exact commit is pending/in progress at the time of this entry; the code/header fixes are not declared visually verified until that artifact is inspected.


## 10. Final URL and inline proof-path cleanup

The next high-resolution PDF pass found that the Theorem V prior-art appendix still had unbreakable URLs in prose and a relative proof-record path that did not begin with a repository-root directory. The typesetting adapter now converts bare URLs outside fenced code to short clickable DOI/PDF/arXiv/source labels and wraps relative theorem proof paths as well as bullet-list paths. A redundant duplicate DOI URL was removed from the Theorem V source, master and thesis while retaining the DOI identifier in the citation. Regression coverage preserves existing Markdown links and fenced code and checks relative theorem-path wrapping.

The latest theorem verification run, 48564853675, passed all 12 jobs at source commit 242e4eb03884cb8a06975fb81cb6f1568d48a462; the core suite ran 73 tests. The matching 12-PDF build is pending at run 48564853646. The preceding 378-page artifact is not the final source-matched PDF copy because these last URL/path edits followed it.
