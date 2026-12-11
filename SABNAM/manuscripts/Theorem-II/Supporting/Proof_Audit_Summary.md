# Theorem II — supporting proof-audit summary

**Author:** Md Safarujjaman  
**Scope:** Segment-stratum flow, elliptic period, ruling-direction phase, and one-cycle pose holonomy.  
**Review class:** Two internal derivations cross-checked; not external specialist review.

## Controlling records
- `../Manuscript_Theorem_II.text` — current theorem-specific draft.
- `research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md`.
- `research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md`.
- `research/theorem/PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md`.
- `research/theorem/KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md`.
- `research/theorem/CONVENTION_AUDIT_F0_2026-12-08.md`.
- `mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md`, equations E15–E23.

## Reconciliation findings
1. The corrected support-gradient identity is
   `grad Delta=(-x/A, y/B-y/A-1, z/B)=-d`.
   An earlier E15 component-order transposition was corrected in the controlling ledger.
2. The segment-mode constraint is `omega_s=kappa R(r d)`; the normalized time is `tau=r integral kappa dt`. The unit-radius cycle proofs use `tau=integral kappa dt`.
3. The global tie parameter has four sign arcs and closes after `theta=4 pi`; the period is `2 sqrt(2) K(-1/8)`, with -1/8 the elliptic parameter.
4. The ruling angle satisfies `d alpha/d tau=4y`. Two internal derivations agree.
5. The equal-area argument gives identity SO(3) holonomy and a sign-changing continuous SU(2) lift.
6. The translation derivation has two independent internal forms: an angular integral and a four-lobe phase assembly. The reference phase correction is essential: `alpha_*=alpha_0+2 asin(1/3)`; using `alpha_0` alone gives a rotated, incorrect reference vector.
7. The reference translation for unit radius is `(40 pi/27,-8 sqrt(2) pi/27,0)`; general radius scales it linearly.

## Prior-art disposition
The oloid geometry, constant generator length, two-point no-slip axis, tie-orbit parametrization, and ruling-angle law are established or re-expressed classical results. Dirnböck–Stachel (1997) and Kuleshov et al. (2011) are direct comparators. Geometric phase is established in the general rigid-body literature (Levi, 1993). The exact closed-cycle translation and SO(3)/SU(2) endpoint extraction remain candidates for further comparison; priority is unresolved.

## Open obligations
- Broader citation-chain, thesis, non-English, and specialist literature search.
- Independent specialist verification of all analytic steps and endpoint conventions.
- Regression test mapping an integrated angular-velocity path into the generic SU(2) helper.
- No production segment-orbit integrator is established.

No novelty, first-discovery, peer-review, force-law, or cryptographic-security claim is authorized.
