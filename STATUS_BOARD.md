# Mathematical Research Status Board

**Canonical repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`  
**Last reviewed:** 2026-12-08  
**Controlling policy:** [GOVERNANCE.md](GOVERNANCE.md)

This board is the authoritative high-level status. A result's status is limited to the exact model, hypotheses, path space and examples stated in its proof record.

## Overall programme

| Workstream | Status | Meaning |
|---|---|---|
| Core geometric support model | <badge>PROVED</badge> | Convex-hull support analysis under declared conventions |
| Segment-stratum kinematics | <badge>DERIVED</badge> | Independent derivations exist; literature equivalence narrows novelty |
| One-cycle holonomy | <badge>DERIVED</badge> | Model-specific calculation audited; priority unresolved |
| Restricted hybrid homotopy | <badge>PROVED</badge> | One specified winding-1 / winding-3 pair only |
| Full hybrid path classification | <badge color="warning">OPEN</badge> | Completeness not proved |
| Publication novelty | <badge color="warning">UNRESOLVED</badge> | Broader prior-art comparison still required |
| Cryptographic application/security | <badge color="danger">NOT ESTABLISHED</badge> | No hardness or security theorem |

## Theorem board

| ID | Result | Current status | Scope / blocker |
|---|---|---|---|
| I | Point-or-segment support-face classification | **PROVED** | Declared oloid convex-hull model; ruling length itself is known prior art |
| II | Segment-stratum flow and exact one-cycle holonomy | **DERIVED; NOVELTY UNRESOLVED** | Local rolling kinematics and angle law match classical literature; exact full-cycle extraction remains to be compared more broadly |
| III | Restricted endpoint-preserving hybrid homotopy | **PROVED FOR ONE PAIR** | Winding-1 and winding-3 loops under the stated globally (C^1), finite-schedule path-space conventions; independent specialist review remains desirable |
| IV | Full fixed-endpoint hybrid path classification | **OPEN** | Parity invariance is necessary, but equal-parity completeness remains unproved |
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

1. Re-verify all source derivations and conventions after migration into this repository.
2. Complete a broader literature comparison for the exact Theorem II closed-orbit (SE(3)) displacement and orientation lift.
3. Independently review the complete Theorem III proof, especially relative transversality, tie-stopping regularity, and exact translation correction.
4. Attack Theorem IV Gate D with explicit constructions and counterexample searches.
5. Prove or refute equal-parity injectivity (Gate F); do not assume parity completeness.
6. Resolve the topology comparison (Gate G).
7. Only after those gates, consolidate a self-contained publication manuscript.

## Change log

| Date | Change | Evidence |
|---|---|---|
| 2026-12-08 | Initial status board established during migration into Hypothesis | Initial imported theorem and audit records; verify all source links during migration |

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
