# Theorem IV — supporting proof-audit summary

**Author:** Md Safarujjaman  
**Result:** Full fixed-endpoint hybrid path-component classification.  
**Status:** Internal proof dossier complete at the exact finite-schedule, globally C1, uniform-C0 scope; independent specialist review remains open.

## Exact theorem scope
The path space consists of globally C1 pose paths with a finite point/segment schedule, exact contact, prescribed point/segment no-slip equations, instantaneous segment compatibility at every tie, exact complete SE(3) endpoints, and the uniform C0 topology on pose paths. The theorem concludes exactly two components when the path space is nonempty, distinguished by relative orientation parity.

## Proof-gate disposition

| Gate | Obligation | Disposition |
|---|---|---|
| 0 | Freeze path-space definition and topology | Complete |
| 1 | Relative orientation parity invariant | Proved |
| 2 | Remove positive-duration segment intervals | Proved with exact connector-retrace boundary collar |
| 3a | Translation-lift continuity | Proved for jointly continuous tie-compatible orientation/velocity families only |
| 3b | Exact arbitrary-base translation correction | Pointwise proved; parametric use requires fixed-connector retrace collar |
| 4 | Represent both parities when nonempty | Proved |
| 5.1 | Stop arbitrary finite-order boundary ties | Proved by a piecewise-cubic smoothstep fixing every tie time and zeroing its derivative |
| 5.2 | Exact-boundary orientation homotopy for equal parity | Proved using S3 lift and relative smoothing |
| 5.3 | Relative tie genericity | Proved for reduced finite-schedule boundary class; simple/fold interior events |
| 5.4 | Parameterized tie-stopping through simple/fold events | Proved using boundary-damped singular density |
| 5.5 | Joint velocity continuity and translation lift | Proved for the constructed family |
| 5.6 | Exact translation correction and boundary gluing | Proved with endpoint-pause and connector-retrace collars |

## Critical qualifications
- Uniform C0 continuity alone does not control derivatives. Gate 3a is conditional; Gate 5.5 proves the stronger joint velocity continuity for the constructed homotopy.
- The zero-vector connector-conjugated correction is a connector retrace, not a constant loop. The two-stage collar is essential.
- Theorem IV is conditional on nonemptiness. Theorem V's V5 argument separately supplies nonemptiness for every endpoint pair in the same model.
- Gate 6 is an extension audit, not part of Theorem IV. Infinite-switch/Zeno classification remains open; mode-labelled J1 is not transferred; convexity-alone transfer is refuted.

## Controlling records
- `../Manuscript_Theorem_IV.text`
- `research/theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md`
- `research/theorem/THEOREM_IV_PATH_SPACE_SPECIFICATION_AUDIT_2026-12-09.md`
- `research/theorem/THEOREM_IV_GATE_REASSIGNMENT_AUDIT_2026-12-09.md`
- `research/theorem/THEOREM_IV_GATE_5_1_BOUNDARY_TIE_STOPPING_LEMMA_2026-12-09.md`
- `research/theorem/THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md`
- `research/theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md`

## Review boundary
Internal proof records exist for every gate 0–5.6. No independent specialist review has been obtained. No extension to infinite schedules, arbitrary hybrid topologies, force-driven rolling, or other bodies is claimed.
