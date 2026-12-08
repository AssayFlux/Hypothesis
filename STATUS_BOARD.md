# Mathematical Research Status Board

**Research version:** `v0.1.0`

**Canonical repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`  
**Research title:** SABNAM: A Mathematical Framework for Hybrid Rolling Geometry, Geometric Phase, and Constrained Path-Space Topology  
**Last reviewed:** 2026-12-08  
**Controlling policy:** [GOVERNANCE.md](GOVERNANCE.md)

This board is the authoritative high-level status. A result's status is limited to the exact model, hypotheses, path space and examples stated in its proof record. Every status below is controlled by the corresponding mathematical definitions and proof audits in this repository.

## Overall programme

| Workstream | Status | Meaning |
|---|---|---|
| Mathematical foundations and notation | **ESTABLISHED** | Core geometric, kinematic and path-space conventions are documented |
| Core geometric support model | **PROVED** | Convex-hull support analysis under declared conventions |
| Local point-contact connection | **DERIVED — LOCAL CHART** | Exact one-form, gauge potential, curvature and rectangle holonomy; global continuation open |
| Algebraic state transport | **STANDARD REFERENCE MODEL** | Pauli/SU(2) conjugation and reversibility; no novelty claim |
| Conditional connection transport | **PROVED CONDITIONALLY** | Curvature, path holonomy and ODE properties for a specified regular connection; no physical connection selected |
| Reduced oloid Lagrangian | **DERIVED — SUPPLEMENTARY MODEL** | One-coordinate equations under explicit mass and persistent two-contact assumptions; separate from Theorems I–IV |
| Segment-stratum kinematics | **DERIVED** | Exact orbit and constrained flow derivations are recorded |
| One-cycle holonomy | **DERIVED; NOVELTY UNRESOLVED** | Model-specific calculation audited; priority comparison remains incomplete |
| Restricted hybrid homotopy | **PROVED FOR ONE PAIR** | One specified winding-1 / winding-3 pair only |
| Full hybrid path classification | **OPEN** | Completeness not proved |
| Publication novelty | **UNRESOLVED** | Broader prior-art comparison still required |
| Cryptographic application/security | **NOT ESTABLISHED** | No hardness or security theorem |

## Theorem board

| ID | Result | Current status | Scope / blocker |
|---|---|---|---|
| I | Point-or-segment support-face classification | **PROVED** | Declared oloid convex-hull model; ruling length itself is known prior art |
| II | Segment-stratum flow and exact one-cycle holonomy | **DERIVED; NOVELTY UNRESOLVED** | Local rolling kinematics and angle law match classical literature; exact full-cycle extraction remains to be compared more broadly |
| III | Restricted endpoint-preserving hybrid homotopy | **PROVED FOR ONE PAIR** | Winding-1 and winding-3 loops in the no-slip-only point-mode model (normal spin is allowed); not a no-slip-and-no-spin theorem; independent specialist review remains desirable |
| IV | Full fixed-endpoint hybrid path classification | **OPEN** | No-slip-only point modes plus segment-mode constraints; parity invariance is necessary, but equal-parity completeness remains unproved |
| V+ | Generalizations | **NOT STARTED** | No theorem statement approved |

## Theorem IV proof gates

| Gate | Task | Status |
|---|---|---|
| A | Remove positive-duration segment intervals by fixed-endpoint normal push-off | **PROVED** |
| B | Conditional continuity of translation lift for jointly continuous tie-compatible velocity families | **PROVED CONDITIONALLY** |
| C | Arbitrary-base exact translation correction | **PROVED** |
| D | Relative orientation homotopy for arbitrary same-parity boundary paths with required regularity | **OPEN** |
| E | Represent both relative orientation parities when path space is nonempty | **PROVED** |
| F | Prove equal-parity injectivity / completeness | **OPEN** |
| G | Compare path-space topologies and ensure claimed equivalences are topology-independent where asserted | **OPEN** |

The candidate two-component classification remains a conjecture. Do not report Theorem IV as proved until Gates D, F and G are resolved and the full theorem is audited.

## Mandatory next research sequence

1. Re-verify every derivation and convention against the definitions in this repository, including the local point-contact chart and algebraic state model.
2. Continue the broader literature comparison for the exact Theorem II closed-orbit (SE(3)) displacement and orientation lift, including the distinction between no-slip-only and no-slip-and-no-spin models.
3. Independently review the complete Theorem III proof, especially relative transversality, tie-stopping regularity, exact translation correction, and the distinction from no-slip-and-no-spin rolling.
4. Attack Theorem IV Gate D with explicit constructions and counterexample searches.
5. Prove or refute equal-parity injectivity (Gate F); do not assume parity completeness.
6. Resolve the topology comparison (Gate G).
7. Only after those gates, consolidate a self-contained publication manuscript.

## Change log

| Date | Change | Evidence |
|---|---|---|
| 2026-12-08 | Mathematical foundations, theorem series, proof audits and status control consolidated | Internal proof records and remote branch verification |

## Status vocabulary

- **PROVED:** proof acceptance gate satisfied within explicit hypotheses.
- **PROVED FOR ONE PAIR:** one explicitly constructed pair only.
- **DERIVED:** a derivation exists but full proof acceptance or independent audit is incomplete.
- **CONDITIONAL:** valid only with explicit extra hypotheses.
- **OPEN:** unresolved.
- **CONJECTURE:** plausible statement not proved.
- **UNRESOLVED NOVELTY:** prior-art comparison incomplete or priority not established.
- **NOT ESTABLISHED:** no valid theorem supports the claim.

If this board conflicts with a detailed proof audit, stop and reconcile the documents before further theorem work.
