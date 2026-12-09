# SABNAM mathematical numerical verification

**Purpose.** This directory contains executable, reproducible numerical regression checks for selected formulae. The source code is part of the manuscript support record and is run independently of the PDF-typesetting tests.

## Canonical test code

- `test_sabnam_formulas.py` — standard-library-only base formula regression.
- `test_theorem_i_near_tie.py` — Lipschitz support-margin and active-branch stability checks.
- `test_theorem_ii_su2_lift.py` — standalone RK4 integration of the body angular-velocity path into a scalar-first SU(2) quaternion lift.
- Workflow: `.github/workflows/verify-sabnam-mathematics.yml`
- Workflow run: [run 48290454590](https://github.com/AssayFlux/Hypothesis/actions/runs/48290454590) is a **superseded diagnostic run**. It exposed a sign-convention mismatch in the test's implementation of (F_{ac}). It must not be cited as a passing mathematical test: the original shell pipeline lacked `pipefail`, so the workflow itself incorrectly reported success despite the Python assertion failing. Both defects have been corrected in the current Alpha source.

## Test coverage

1. Support minima against dense direct sampling of both generating circles for deterministic random unit directions.
2. Strict support-branch dominance on a grid inside the declared local Euler chart.
3. The local curvature identity (F_{ac}=partial_a A_c-partial_c A_a=(-cos c,-sin c)), using centred finite differences.
4. The exact ((a,c))-rectangle holonomy against independent numerical line integration of the connection coefficients.
5. The local gauge decomposition, checked by centred finite differences of the displayed potential.
6. Theorem I near-tie margin: the global 3r-Lipschitz bound and strict-branch stability under perturbations.
7. Theorem II SU(2) lift: numerical integration of q and U along theta in [0,4pi], checking support closure and U(P)=-U(0).

The random seed, case counts, numerical errors, and tolerances are emitted as JSON by the program and retained as a GitHub Actions artifact.

## Interpretation boundary

These are numerical regression and falsification checks for selected explicit formulae. They do **not** prove a theorem, establish a universal statement, verify the infinite-dimensional path-space arguments, validate all endpoint and regularity constructions, or establish novelty. Analytical proofs and independent specialist review remain necessary. A passing result means only that the implemented checks passed at the stated sample points, discretization, and tolerances.

## Reproduction

From the repository root:

```sh
python3 manuscripts/Mathematical-Verification/test_sabnam_formulas.py
python3 manuscripts/Mathematical-Verification/test_theorem_i_near_tie.py
python3 manuscripts/Mathematical-Verification/test_theorem_ii_su2_lift.py
```

No third-party Python packages are required. The code's formulas are transcribed from `mathematics/FOUNDATIONS_AND_CONVENTIONS.md` and `mathematics/LOCAL_POINT_CONTACT_CONNECTION.md`; those documents remain authoritative if a discrepancy is found.
