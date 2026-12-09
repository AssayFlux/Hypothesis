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
