# Numerical verification results — 9 December 2026

**Canonical branch:** Alpha  
**Successful workflow:** [latest expanded repeat, run 48293406033](https://github.com/AssayFlux/Hypothesis/actions/runs/48293406033); [first expanded run 48291687256](https://github.com/AssayFlux/Hypothesis/actions/runs/48291687256)  
**Latest recorded workflow commit:** `e7754e30f10c480f1c838ca30c715dae2e5f89f7`  
**Test-code commit:** `e7754e30f10c480f1c838ca30c715dae2e5f89f7`  
**Python:** 3.14.4  
**Deterministic seed:** 20261209  
**Overall result:** PASS

| Check | Sample size | Maximum absolute error | Tolerance |
|---|---:|---:|---:|
| Tie-segment orthogonality and length | 84 sign/parameter samples | 4.440892098500626e-16 | 2e-12 |
| Segment-orbit quartic and elliptic-period normalization | 101 quartic samples; independent integral comparison | 9.769962616701378e-15 (period) | 2e-12 |
| Support minima versus dense circle sampling | 240 circle/direction comparisons | 2.934838719825805e-7 | 2e-5 |
| Strict support-branch dominance | 289 chart grid points | PASS | strict inequality |
| Local curvature (F_{ac}) | 3 points | 6.477481745426061e-11 | 2e-8 |
| Exact rectangle holonomy | 3 rectangles | 3.0005295123536335e-17 | 2e-10 |
| Gauge decomposition | 2 points | 4.712895351755009e-11 | 2e-8 |

## Audit trail

The first diagnostic run (48290454590) exposed a reversed derivative order in the test's curvature implementation. It also exposed a workflow defect: without shell `pipefail`, the use of `tee` masked the Python process's nonzero exit status. The derivative order was corrected to match the documented convention (F_{ac}=\partial_a A_c-\partial_c A_a), and the workflow now enables `set -o pipefail`. The corrected run 48290658577 passed with strict failure propagation.

The original diagnostic run is retained as a failed/superseded test attempt, not a successful verification. Its workflow-level green conclusion was invalid because the pipeline masked the test failure.

## Interpretation

These finite numerical checks can catch implementation/sign/arithmetic mismatches in the selected identities. They do not prove universal statements, theorems, path-space classifications, fibration claims, or novelty. The exact analytical proof records remain authoritative. Full mathematical correctness still requires line-by-line proof review and independent specialist verification.

## Reproduction

```sh
python3 manuscripts/Mathematical-Verification/test_sabnam_formulas.py
```

The complete code listing is included in Appendix C of the master manuscript and stored as `test_sabnam_formulas.py` beside this record.


## Additional Theorem I and II regression results — 9 December 2026

| Check | Cases / method | Result | Tolerance |
|---|---:|---:|---:|
| Theorem I support-margin Lipschitz bound | 20,000 deterministic random unit-direction pairs, radii 0.5, 1, 2.5 | Maximum ratio 1.88781; maximum bound excess 0 | 3r Lipschitz bound, 1e-12 numerical slack |
| Theorem I strict-branch stability | 19,222 perturbations satisfying the certified margin condition | 0 sign changes | Exact sign agreement |
| Theorem II quaternion lift | 4,096-step RK4 integration over theta in [0, 4pi] | Support closure 2.04e-12; negative-lift error 6.98e-13; distance to positive lift 2.0; max tie residual 9.05e-14 | 1e-9 |

These are supplementary deterministic regression checks. GitHub Actions run 48310635128 passed all three scripts on Alpha; artifact 16287528419 contains the three Python sources and their JSON result records. The base suite recorded 84 tie-segment cases, 101 quartic/period samples, 240 support-minimum comparisons, 289 strict-branch grid points, 3 curvature points, 3 rectangle holonomy cases and 2 gauge-decomposition points. The Theorem I Lipschitz estimate and Theorem II lift endpoint remain analytically proved in their respective manuscripts. The RK4 routine is a reference test, not a production segment-orbit integrator.


**CI verification:** [Run 48310635128](https://github.com/AssayFlux/Hypothesis/actions/runs/48310635128) — success. Artifact: sabnam-mathematical-verification (ID 16287528419). The base formula suite, 20,000-pair Theorem I support-margin test, and 4,096-step Theorem II SU(2) lift test all passed.


**Latest CI:** run 48310635128 succeeded on commit 250d2215421232c8a2f0d233145e851b79a96e70. Artifact 16287528419 contains the code and JSON outputs. The near-tie bound test reported 20,000 pairs, 19,222 certified perturbations, zero failures; the SU(2) test reported support-return error 2.04e-12, negative-lift error 6.98e-13, distance to positive lift 2.0, and maximum tie residual 9.05e-14.


## Theorems VII–IX conditional theorem regression — 9 December 2026

**CI run:** [48330451262](https://github.com/AssayFlux/Hypothesis/actions/runs/48330451262) — all 9 jobs succeeded on Alpha, source commit `d780b5a868258105b89ded2b934ad11915f6a021`.

| Suite | Deterministic checks | Result |
|---|---:|---|
| VII — SPD multi-contact complementarity and energy | 2,160 cases across 1–3 contacts and four restitution values | PASS |
| VIII — bounded-temperature entropy criterion and power-law tails | 144 parameter cases plus zero/positive dissipation checks | PASS |
| IX — density first variation and Lyapunov margin | 250 density perturbations plus 320 Lyapunov perturbations | PASS |

The CI run also passed the existing separate III–VI and X formula jobs and the core I–II regression job. These tests verify the implemented algebra and numerical inequalities only. They do not validate the selected physical impact law, derive a real rolling dissipation function, or establish an oloid-specific stability threshold. The corresponding analytic proofs and exact assumptions are in the three theorem dossiers.


## Strengthened Theorem VII–IX regression suites — 9 December 2026

**CI run:** [48331535033](https://github.com/AssayFlux/Hypothesis/actions/runs/48331535033) — all 9 jobs succeeded on Alpha, test-source commit `d1af925dc450735a30ddfd25271e4f4dfabbb166`.

| Suite | Expanded checks | Result |
|---|---:|---|
| VII — SPD multi-contact complementarity | 2,160 cases; 1–3 contacts; four restitution values; active-set solution agreement, complementarity and energy jump | PASS |
| VIII — entropy criterion | 144 power-law/temperature cases; 500 piecewise-constant bounded-temperature integral comparisons; 3 dissipation limits | PASS |
| IX — density/inertia/rotation/stability | 250 finite-difference density, centre, inertia and angular-velocity checks; 320 Lyapunov perturbation checks | PASS |

Theorem IX's finite-difference derivative errors were also independently reproduced locally: maximum centre derivative error (1.59\times10^{-8}), maximum inertia derivative error (1.17\times10^{-7}), and maximum angular-velocity derivative error (9.85\times10^{-9}). The Frobenius norm in the test is used only as an upper bound for the spectral norm. These are numerical checks, not replacements for the analytic proof or physical model derivation.


## Theorem VII–IX physical closure regressions — 9 December 2026

**CI run:** [48333807419](https://github.com/AssayFlux/Hypothesis/actions/runs/48333807419) — all 12 jobs succeeded on Alpha.

| Physical suite | Checks and reported outputs | Result |
|---|---|---|
| VII — oloid tie-segment impact | 720 tie configurations; minimum endpoint-row Gram determinant 3.0000000822; maximum affine normal-velocity error (8.88\times10^{-16}); maximum line-measure reduction error (1.78\times10^{-15}) | PASS |
| VIII — rolling resistance and thermal model | Coast-down initial kinetic energy 13.824 J; integrated dissipation 13.824 J; temperature range 295.8896–301 K; coast-down entropy integral (numerical quadrature) 0.0497181 J/K; driven steady temperature 295.4704 K; driven entropy rate 0.00119593 J/(K·s) | PASS |
| IX — density and flight stability | Five exact density perturbation checks; maximum central-inertia expansion error (3.55\times10^{-15}); reference principal moments 10, 20, 26 (test units); intermediate-axis growth rate 1.1048843 (test units); principal-gap lower margin 5.9986151; uniform density scale factor 1.7 preserves ordering | PASS |

The IX physical suite also checks the analytic logarithmic derivative of the intermediate-axis growth rate against a finite difference and the exact adjacent-gap crossing formulas for a symmetric zero-first-moment density mode. The prior 250-case density finite-difference suite and 320 Lyapunov perturbation checks also passed in the same workflow.

These are deterministic model-regression results. They do not measure (c_r,C,h), validate a real material's restitution coefficient, or establish continuous-contact variable-mass rolling dynamics.


## Expanded manuscript/figure integration verification — 9 December 2026

**CI run:** [48334534977](https://github.com/AssayFlux/Hypothesis/actions/runs/48334534977) — all 12 jobs succeeded. The core job passed all 43 repository unit tests. The typesetting tests now cover all nine theorem manuscripts, nine original SVG figures, the nine individual PDF build entries, and the then-current six-theorem core master artifact (historical; superseded by the all-ten master). The separate physical VII–IX regression outputs are recorded above. The actual XeLaTeX PDF build for the expanded ten-file artifact set is tracked by the build workflow and is not inferred from these unit tests.


## Final VII–IX physical closure and typesetting regression repeat — 9 December 2026

**CI run:** [48335105766](https://github.com/AssayFlux/Hypothesis/actions/runs/48335105766) — all 12 jobs succeeded. The core job again passed all 43 repository unit tests. The VIII physical suite now additionally checks 500 deterministic variable-effective-inertia/conservative-potential energy-balance cases and the exact constant-speed drive needed to compensate both (J'(\theta)) and (V'(\theta)). All three physical VII–IX suites, the nine-manuscript/nine-figure integration tests, and the pre-existing theorem suites passed.


## XeLaTeX manuscript build — 9 December 2026

**Build run:** [48334534897](https://github.com/AssayFlux/Hypothesis/actions/runs/48334534897) — success. Nine individual theorem PDFs (I–IX) and the then-existing six-theorem core master PDF were built, uploaded as the `sabnam-typeset-pdfs` artifact, and committed to Alpha. The three new physical-model manuscripts each have an original SVG diagram and a typeset PDF. The build is a typesetting/production check, not an independent proof review.


## Ten-manuscript and ten-figure integration — 9 December 2026

**CI run:** [48337778152](https://github.com/AssayFlux/Hypothesis/actions/runs/48337778152) — all 12 jobs succeeded. The typesetting integration now checks all ten individual theorem manuscripts I–X, ten original SVG figures, and eleven PDF outputs (ten individual manuscripts plus the then-existing six-result core master (historical; later superseded by the all-ten master). The core job again passed all 43 repository unit tests. The dedicated physical VII–IX suites passed in the same run.
