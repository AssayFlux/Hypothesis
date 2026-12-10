# Theorem II — manuscript workspace

**Result:** Segment-stratum flow and one-cycle holonomy  
**Author:** Md Safarujjaman  
**Status:** First theorem-specific text draft created from two internal derivations and a reconciled prior-art comparison. External specialist review and exhaustive novelty review remain open.

## Manuscript deliverables
- [`Manuscript_Theorem_II.text`](Manuscript_Theorem_II.text) — canonical text manuscript, draft 1.
- `Manuscript_Theorem_II.pdf` is included in the successful 12-PDF artifact from run 48474139017 (source revision `be70b7767d842fee8f4dbccf34ff595cca92781d`). The manuscript source is unchanged since that build. Full-resolution inspection of every page remains open.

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