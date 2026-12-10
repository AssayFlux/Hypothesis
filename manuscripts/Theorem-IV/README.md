# Theorem IV — manuscript workspace

**Result:** Full fixed-endpoint hybrid path-component classification  
**Author:** Md Safarujjaman  
**Status:** First theorem-specific text draft created with the complete Gate 0–5.6 proof architecture. Internal proof dossier is complete at stated scope; independent specialist review remains open.

## Manuscript deliverables
- [`Manuscript_Theorem_IV.text`](Manuscript_Theorem_IV.text) — canonical text manuscript, draft 1.
- `Manuscript_Theorem_IV.pdf` is included in the successful 12-PDF artifact from run 48474139017 (source revision `be70b7767d842fee8f4dbccf34ff595cca92781d`). The manuscript source is unchanged since that build. Full-resolution inspection of every page remains open.

## Supporting material
- [Proof audit summary](Supporting/Proof_Audit_Summary.md)
- [Bibliography and prior-art register](Supporting/Bibliography_and_Prior_Art.md)
- Detailed canonical proof gates remain in `research/theorem/`; the support summary identifies them.

## Scope
Finite-schedule, globally C1 pose paths; prescribed point/segment no-slip laws; instantaneous segment compatibility at every tie; exact complete SE(3) endpoints; uniform C0 topology. Theorem IV proves exactly two path components when the path space is nonempty, distinguished by relative orientation parity. Theorem V separately proves nonemptiness for every endpoint pair in this same model.

## Status safeguards
Gate 3a is conditional on jointly continuous tie-compatible velocity families; uniform C0 continuity alone does not control derivatives. Gate 3b's connector-retrace collar is essential. Theorem V separately supplies nonemptiness for every endpoint pair in the same model. Gate 6 extensions are outside this theorem.