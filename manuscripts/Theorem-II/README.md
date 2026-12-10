# Theorem II — manuscript workspace

**Result:** Segment-stratum flow and one-cycle holonomy  
**Author:** Md Safarujjaman  
**Status:** First theorem-specific text draft created from two internal derivations and a reconciled prior-art comparison. External specialist review and exhaustive novelty review remain open.

## Manuscript deliverables
- [`Manuscript_Theorem_II.text`](Manuscript_Theorem_II.text) — canonical text manuscript, draft 1.
- `Manuscript_Theorem_II.pdf` — The last completed 12-PDF artifact (run 48474139017 at source revision `be70b7767d842fee8f4dbccf34ff595cca92781d`) predates subsequent edits to this manuscript source; its PDF is therefore historical, not a current-source build. A new 12-PDF build is queued as run [48557295408](https://github.com/AssayFlux/Hypothesis/actions/runs/48557295408) at source revision `80bde8c6f0deac544ba3831672ea9473ca6382d7`. Full-resolution inspection remains open.

## Supporting material
- [Proof audit summary](Supporting/Proof_Audit_Summary.md)
- [Bibliography and prior-art register](Supporting/Bibliography_and_Prior_Art.md)
- Detailed canonical records remain in `research/theorem/` and `mathematics/`; the support summary identifies them.

## Numerical regression checks
The segment-orbit quartic first integral and elliptic-period normalization now have deterministic Python regression checks in the [Mathematical-Verification workspace](../Mathematical-Verification/README.md). The SU(2) path lift is separately checked by `test_theorem_ii_su2_lift.py`; the four-lobe translation assembly is not numerically covered. Independent analytic review remains open.

## Scope
The manuscript derives the tie-set vector field, global angular parameter, quartic first integral, elliptic period, ruling-angle rate, orientation holonomy, continuous SU(2) lift, and exact full-cycle translation. It reconciles the independent segment derivation, angular-parameter proof, and four-lobe translation assembly.

## Status safeguards
The oloid geometry, constant generator length, basic segment no-slip axis, and classical rolling mechanics are prior art. The exact closed-cycle expressions have unresolved priority. The prescribed scalar control is kinematic, not force-driven. The code-level SU(2) integration regression and external specialist review remain open.