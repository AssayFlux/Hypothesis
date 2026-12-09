# SABNAM — six-manuscript production plan for Theorems I–V

**Author:** Md Safarujjaman  
**Programme:** SABNAM  
**Repository / branch:** `AssayFlux/Hypothesis` / `Alpha`  
**Rights:** AssayFlux Licencing Terms — All Rights Reserved  
**Status:** Directory architecture defined; theorem manuscripts are not yet drafted or certified submission-ready.

## 1. Mandatory repository architecture

The publication workspace is divided into five theorem-specific folders and one master output folder:

```text
manuscripts/
├── Theorem-I/
│   ├── Manuscript_Theorem_I.text
│   ├── Manuscript_Theorem_I.pdf
│   └── theorem-I supporting material
├── Theorem-II/
│   ├── Manuscript_Theorem_II.text
│   ├── Manuscript_Theorem_II.pdf
│   └── theorem-II supporting material
├── Theorem-III/
│   ├── Manuscript_Theorem_III.text
│   ├── Manuscript_Theorem_III.pdf
│   └── theorem-III supporting material
├── Theorem-IV/
│   ├── Manuscript_Theorem_IV.text
│   ├── Manuscript_Theorem_IV.pdf
│   └── theorem-IV supporting material
├── Theorem-V/
│   ├── Manuscript_Theorem_V.text
│   ├── Manuscript_Theorem_V.pdf
│   └── theorem-V supporting material
└── MASTER-MANUSCRIPT/
    ├── Master_Manuscript_All_Five_Theorems.text
    └── Master_Manuscript_All_Five_Theorems.pdf
```

**Strict separation rule:** Each theorem folder contains its own manuscript and all supporting documents, proof notes, references, figures, calculations, and audit records for that theorem. The master folder is only for the integrated master text and its PDF; it must contain no README or supporting material. Create that folder only when the master text is ready to be committed, avoiding empty or placeholder output files.

Plain text is canonical. PDFs are derived reading copies and must be checked against their matching text sources.

## 2. Common publication controls

- Use the exact author name **Md Safarujjaman**.
- Work on `AssayFlux/Hypothesis`, branch `Alpha` only.
- Rights: **AssayFlux Licencing Terms — All Rights Reserved**.
- Preserve original theorem numbering, exact hypotheses, model definitions, regularity, endpoint conditions, and topology.
- Clearly label pairwise, conditional, open, refuted, and supporting claims.
- Do not claim novelty, priority, peer review, external verification, or cryptographic security without adequate evidence.
- No Zenodo deposit, DOI creation, GitHub release, tag, or external submission without explicit author approval.

## 3. Individual manuscript specifications

### Theorem I — Point-or-segment support-face classification
Directory: `manuscripts/Theorem-I/`

State the exact convex body
`K = conv(C1 union C2)`, where
`C1 = {(x,y,z): x^2 + (y+1/2)^2 = 1, z=0}` and
`C2 = {(x,y,z): x=0, (y-1/2)^2 + z^2 = 1}`.
Derive support minima, active support points, tie set, and exposed segment. Include exceptional projected-radius cases and degeneracies. Reconcile equation ledger E01–E09 and the support-face audit. Do not present known constant ruling length as a novel result.

### Theorem II — Segment-stratum flow and one-cycle holonomy
Directory: `manuscripts/Theorem-II/`

Derive segment no-slip constraint and support-direction vector field; prove the first integral and elliptic period with fixed modulus convention; derive ruling-angle law, orientation holonomy, continuous SU(2) lift, and complete translation vector. Include independent derivations and frame/sign checks. Compare carefully with classical oloid rolling; do not assert priority for residual formulae without evidence. Reconcile E15–E23 and the independent segment/cycle audits.

### Theorem III — Restricted endpoint-preserving hybrid homotopy
Directory: `manuscripts/Theorem-III/`

State exactly the specified winding-1/winding-3 pair. Include based orientation homotopy, relative tie analysis, tie-stopping, point-mode translation lift, exact local correction, and global C1 gluing. State that the point-mode law is no-slip-only and normal spin is allowed. Do not claim classification of all paths. Reconcile the integrated article Appendix A and baseline proof audit.

### Theorem IV — Full fixed-endpoint hybrid path-component classification
Directory: `manuscripts/Theorem-IV/`

Define the finite-schedule, globally C1, prescribed-control path space; instantaneous tie compatibility; complete SE(3) endpoints; and uniform C0 topology. Prove parity invariance, both parity representatives when nonempty, and equal-parity injectivity. Include connector-retrace collars, conditional Gate 3a velocity-family hypothesis, Gate 3b correction distinction, and Gates 5.1–5.6. State exactly two components **conditional on nonemptiness**. Keep Gate 6 extensions outside the theorem statement.

### Theorem V — Weak homotopy type
Directory: `manuscripts/Theorem-V/`

Define the hybrid support-contact model, admissible paths, complete fixed endpoints, and orientation projection. Include V1 tie-stopping, V2 rectangle identity, V3 uniform steering, V4 tie-inclusive local endpoint section, V5 endpoint Serre fibration, and V6 weak-homotopy comparison with a separate pi_0 argument. Claim **Serre fibration only**, not Hurewicz. State consequences only as proved. Explicitly distinguish the hybrid support-contact model from classical simultaneous two-contact rolling.

Every individual manuscript must include its own title, author, abstract, keywords, motivation, definitions, hypotheses, theorem statement, complete proof, examples/consequences where justified, prior-art discussion, limitations/open questions, references, and explicit verification status. Include any dependency lemma needed to make the manuscript independently readable.

## 4. Master manuscript specification

Output directory: `manuscripts/MASTER-MANUSCRIPT/`

Files only:
- `Master_Manuscript_All_Five_Theorems.text`
- `Master_Manuscript_All_Five_Theorems.pdf`

The master manuscript integrates all five theorem manuscripts, retaining original numbering and complete proofs. It includes shared model and notation, theorem dependency map, combined prior-art review, limitations/open problems, and a unified bibliography. It must not silently strengthen, merge, or reclassify any result.

Suggested structure:
1. Title, author, abstract, keywords.
2. Introduction, scope, model boundary, contribution map.
3. Shared geometry, notation, convex body, support faces.
4. Theorem I and proof.
5. Segment-contact kinematics; Theorem II and proof.
6. Supporting local point-mode calculations, clearly scoped.
7. Hybrid path-space definition and admissibility.
8. Theorem III and proof.
9. Theorem IV and proof.
10. Theorem V and proof.
11. Dependency map and logical implications.
12. Prior work and theorem-by-theorem novelty boundary.
13. Gate 6 extensions, limitations, open problems.
14. Conclusion and unified references.
15. Technical appendices.

## 5. Supporting results that must remain properly scoped

The point-mode local one-form, curvature and rectangle holonomy; Pauli-matrix/SU(2) algebra; conditional su(2)-connection transport; supplementary reduced oloid Lagrangian; Gate 6 extensions; and cryptographic motivation are not additional numbered theorems. Keep them in the appropriate theorem workspace or master-paper supporting sections. The reduced Lagrangian belongs to a distinct mass/persistent-two-contact model. No cryptographic security claim is authorized.

## 6. Audit and production gates

| Gate | Work | Exit condition |
|---|---|---|
| A | Freeze global definitions and notation | One consistent model, frames, signs, path classes, tie rules |
| B | Theorem I proof audit | Degeneracies and support-face proof checked |
| C | Theorem II derivation/prior-art audit | Equations, phases, frames, translation and overlap checked |
| D | Theorem III proof audit | Pairwise homotopy and endpoint gluing checked |
| E | Theorem IV proof audit | Classification gates checked; nonemptiness qualification retained |
| F | Theorem V proof audit | V1–V6 checked, including Serre lifting and pi_0 |
| G | Supporting-result audit | Supporting calculations kept within scope |
| H | Literature/bibliography audit | Citation chains, theses, non-English sources and DOI metadata reconciled |
| I | Five individual text manuscripts | Each self-contained, proof and references reconciled |
| J | Five individual PDFs | Each validated against its text source |
| K | Master text and PDF | All five integrated without scope drift; formats reconciled |
| L | Professor review package | Dependency map, specific questions, review draft |
| M | Zenodo metadata and author approval | Author approves metadata, rights, version and files |
| N | Deposit/submission | Only after explicit author instruction |

Some internal proof work and targeted literature searches exist. They do not constitute external specialist verification or exhaustive novelty verification. No manuscript may be marked complete before its theorem-specific audit is closed.

## 7. Production sequence

Audit Theorems I, II, III, IV, V in order. Draft each theorem's text manuscript in its own folder only after reconciling the proof and references. Produce the matching PDF only after its text is stable. Once all five are audited, create the master text and its PDF in the output-only master directory. Finally perform a cross-document consistency check. Update the parent `manuscripts/README.md` whenever file status changes.

No external submission, Zenodo upload, DOI reservation, GitHub release, or tag is authorized by this plan.