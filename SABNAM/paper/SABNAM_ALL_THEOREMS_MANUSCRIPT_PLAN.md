# SABNAM — theorem manuscript production plan for Theorems I–VI

**Author:** Md Safarujjaman  
**Programme:** SABNAM  
**Repository / branch:** `AssayFlux/Hypothesis` / `Alpha`  
**Rights:** AssayFlux Licencing Terms — All Rights Reserved  
**Current status (11 December 2026):** Ten theorem-specific source manuscripts (I–X), the all-ten master and the integrated Vancouver-style ten-theorem thesis source are present. The all-ten master now embeds the complete Theorem VI source, and all ten chapter reference lists are mapped in the crosswalk. Verification run 48701008753 passed all 12 jobs; source-matched PDF build and publication sync run 48701008650 passed. The 12-PDF artifact contains 411 pages. Contact-sheet review covers all master and thesis pages; full-resolution every-equation/glyph and raw-SVG review remains open. Do not confuse historical production records below with the current 12-PDF build.

## Programme identity and the meaning of SABNAM

**SABNAM** expands to **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. “Spatial Algebra” identifies the programme’s use of spatial configurations, rigid-body transformations, rotations, convex support geometry and contact constraints. “Bidirectional” describes its two-way analysis: geometric and kinematic structures yield admissible motions and mechanical consequences, while constraints, endpoint data and invariants support the construction and classification of admissible paths and configurations. “Nonlinear Analytical Mechanics” describes exact analysis of constrained motion and of separately bounded mechanical models. This is an umbrella programme title; it does not imply that every individual theorem treats every topic in the expansion.

The name also carries a personal dedication to Sabnam Sultana, as an expression of respect and gratitude only. She is not an author, mathematical contributor, reviewer, funder, institutional affiliate or endorser. Md Safarujjaman is the sole author and bears responsibility for the research and mathematical claims.

## 1. Mandatory repository architecture

```text
manuscripts/
├── Theorem-I/
│   ├── Manuscript_Theorem_I.text
│   ├── Manuscript_Theorem_I.pdf
│   └── Supporting/ — proof notes, audits, references, calculations, figures
├── Theorem-II/
│   ├── Manuscript_Theorem_II.text
│   ├── Manuscript_Theorem_II.pdf
│   └── Supporting/ — theorem-II material
├── Theorem-III/
│   ├── Manuscript_Theorem_III.text
│   ├── Manuscript_Theorem_III.pdf
│   └── Supporting/ — theorem-III material
├── Theorem-IV/
│   ├── Manuscript_Theorem_IV.text
│   ├── Manuscript_Theorem_IV.pdf
│   └── Supporting/ — theorem-IV material
├── Theorem-V/
│   ├── Manuscript_Theorem_V.text
│   ├── Manuscript_Theorem_V.pdf
│   └── Supporting/ — theorem-V material
├── Theorem-VI/
│   ├── Manuscript_Theorem_VI.text
│   └── Supporting/ — theorem-VI proof dossier
└── Vancouver Style Thesis Paper/
    ├── Master_Manuscript_All_Ten_Theorems.text
    └── Master_Manuscript_All_Ten_Theorems.pdf
```

Each theorem folder owns its own manuscript and supporting documents. The master folder is output-only and contains exactly the integrated master text and PDF; no README or supporting material belongs there. Plain text is canonical; PDFs are derived and must be checked against their matching text.

## 2. Common publication controls

- Exact author name: **Md Safarujjaman**.
- `Alpha` is the canonical research branch. Authorized audit corrections are developed on `audit/deep-math-sync-2026-12` and reviewed in draft PR #4; do not merge or publish without the author's approval.
- Rights: **AssayFlux Licencing Terms — All Rights Reserved**.
- Preserve original theorem numbering, exact hypotheses, model definitions, regularity, endpoint conditions, and topology.
- Clearly label pairwise, conditional, open, refuted, and supporting claims.
- Do not claim novelty, priority, peer review, external verification, or cryptographic security without adequate evidence.
- No Zenodo deposit, DOI creation, GitHub release, tag, or external submission without explicit author approval.

## 3. Individual manuscript specifications

### Theorem I — Point-or-segment support-face classification
Directory: `manuscripts/Theorem-I/`

**Draft 1 created:** `Manuscript_Theorem_I.text`. It defines the exact convex hull, derives the support minima, proves the point/segment exposed-face classification, treats zero-projection cases, proves tie-segment orthogonality and length, and states the prior-art boundary. Supporting proof-audit and bibliography files are in `Supporting/`.

The internal recheck found no algebraic or logical defect in the declared model. A quantitative 3r-Lipschitz near-tie branch-stability bound is now proved in §6.3 and tested; it certifies the active circle, not active-point coordinates near zero projection. This is not external specialist review. The constant sqrt(3)r generator length is known oloid geometry, not claimed as novel. Remaining publication work: complete the full symbol/notation check, expand the literature search, reconcile references, and obtain independent review; the near-tie branch-margin bound is now analytically proved and regression-tested. The 12-PDF artifact was successfully rebuilt at source revision `be70b7767d842fee8f4dbccf34ff595cca92781d` (run 48474139017). Text extraction and contact-sheet review cover all 377 pages, but full-resolution inspection of every page remains open.

### Theorem II — Segment-stratum flow and one-cycle holonomy
Directory: `manuscripts/Theorem-II/`

**Draft 1 created:** `Manuscript_Theorem_II.text`, with a supporting proof-audit summary and prior-art register. Two internal derivations were reconciled: the angular-parameter translation integral and the independent four-lobe phase assembly. The phase correction is explicit; the reference phase is `alpha_* = alpha_0 + 2 asin(1/3)`. The oloid's classical kinematics are prior art; novelty of the residual full-cycle expressions remains unresolved. A standalone RK4 SU(2) reference-lift regression has now been added and locally preflighted; external review and full-cycle translation priority remain open. It is not a production orbit integrator.

Derive segment no-slip constraint and support-direction vector field; prove the first integral and elliptic period with fixed modulus convention; derive ruling-angle law, orientation holonomy, continuous SU(2) lift, and complete translation vector. Include independent derivations and frame/sign checks. Compare carefully with classical oloid rolling; do not assert priority for residual formulae without evidence. Reconcile E15–E23 and the independent segment/cycle audits.

### Theorem III — Restricted endpoint-preserving hybrid homotopy
Directory: `manuscripts/Theorem-III/`

**Draft 1 created:** `Manuscript_Theorem_III.text`, including the full Appendix A construction and a supporting proof-audit summary and prior-art register. The theorem remains strictly pairwise: the specified winding-1 and winding-3 loops only. It uses the corrected inverse-singular-density tie stop; the earlier direct-cumulative formula is withdrawn. External specialist review and novelty/priority assessment remain open.

State exactly the specified winding-1/winding-3 pair. Include based orientation homotopy, relative tie analysis, tie-stopping, point-mode translation lift, exact local correction, and global C1 gluing. State that the point-mode law is no-slip-only and normal spin is allowed. Do not claim classification of all paths. Reconcile the integrated article Appendix A and baseline proof audit.

### Theorem IV — Full fixed-endpoint hybrid path-component classification
Directory: `manuscripts/Theorem-IV/`

**Draft 1 created:** `Manuscript_Theorem_IV.text`, including the frozen P1–P6 path-space definition and complete Gate 0–5.6 proof record. Supporting gate-audit and prior-art files are included. The conclusion remains conditional on nonemptiness; Theorem V separately supplies nonemptiness for every endpoint pair in the same model. Independent specialist review remains open.

Define the finite-schedule, globally C1, prescribed-control path space; instantaneous tie compatibility; complete SE(3) endpoints; and uniform C0 topology. Prove parity invariance, both parity representatives when nonempty, and equal-parity injectivity. Include connector-retrace collars, conditional Gate 3a velocity-family hypothesis, Gate 3b correction distinction, and Gates 5.1–5.6. State exactly two components **conditional on nonemptiness**. Keep Gate 6 extensions outside the theorem statement.

### Theorem V — Weak homotopy type
Directory: `manuscripts/Theorem-V/`

**Draft 1 created:** `Manuscript_Theorem_V.text`, containing V0–V6 proof appendices, a Serre-only endpoint fibration statement, separate pi_0 comparison, and the explicit hybrid-vs-classical oloid model boundary. Supporting gate-audit and prior-art files are included. External specialist review and exhaustive novelty/priority review remain open.

Define the hybrid support-contact model, admissible paths, complete fixed endpoints, and orientation projection. Include V1 tie-stopping, V2 rectangle identity, V3 uniform steering, V4 tie-inclusive local endpoint section, V5 endpoint Serre fibration, and V6 weak-homotopy comparison with a separate pi_0 argument. Claim **Serre fibration only**, not Hurewicz. State consequences only as proved. Explicitly distinguish the hybrid support-contact model from classical simultaneous two-contact rolling.

Every individual manuscript must include its own title, author, abstract, keywords, motivation, definitions, hypotheses, theorem statement, complete proof, examples/consequences where justified, prior-art discussion, limitations/open questions, references, and explicit verification status. Include dependency lemmas needed to make it independently readable.

## 4. Master manuscript specification

**Current master:** `manuscripts/Vancouver Style Thesis Paper/Master_Manuscript_All_Ten_Theorems.text`. It integrates all ten complete theorem chapters I–X with a dependency map, theorem-specific proofs, figures, references and consolidated scope controls. The matching PDF is a derived reading copy; the folder contains only these two permitted files.

Output directory: `manuscripts/Vancouver Style Thesis Paper/`

Files only:
- `Master_Manuscript_All_Ten_Theorems.text`
- `Master_Manuscript_All_Ten_Theorems.pdf`

The master integrates all ten theorem manuscripts I–X, retaining original numbering and theorem-specific scopes/proofs. It includes shared model and notation, theorem dependency map, combined prior-art review, limitations/open problems, and unified bibliography. It must not silently strengthen, merge, or reclassify any result.

## 5. Supporting results that must remain properly scoped

The point-mode local one-form, curvature and rectangle holonomy; Pauli-matrix/SU(2) algebra; conditional su(2)-connection transport; supplementary reduced oloid Lagrangian; Gate 6 extensions; and cryptographic motivation are not additional numbered theorems. Keep them in the appropriate theorem workspace or master-paper supporting sections. The reduced Lagrangian belongs to a distinct mass/persistent-two-contact model. No cryptographic security claim is authorized.

## 6. Audit and production gates

| Gate | Work | Exit condition | Current status |
|---|---|---|---|
| A | Freeze global definitions and notation | One consistent model, frames, signs, path classes, tie rules | In progress across series |
| B | Theorem I proof audit | Degeneracies and support-face proof checked | Internal recheck complete; draft 1 created; external review open |
| C | Theorem II derivation/prior-art audit | Equations, phases, frames, translation and overlap checked | Two internal derivations reconciled; draft 1 created; novelty/external review open |
| D | Theorem III proof audit | Pairwise homotopy and endpoint gluing checked | Internal dossier reconciled; draft 1 created; external review open |
| E | Theorem IV proof audit | Classification gates checked; nonemptiness qualification retained | Internal Gate 0–5.6 dossier reconciled; draft 1 created; external review open |
| F | Theorem V proof audit | V1–V6 checked, including Serre lifting and pi_0 | Internal V0–V6 dossier reconciled; draft 1 created; external review open |
| G | Supporting-result audit | Supporting calculations kept within scope | Pending |
| H | Literature/bibliography audit | Citation chains, theses, non-English sources and DOI metadata reconciled | Targeted search only; exhaustive review open |
| I | Ten individual text manuscripts (I–X) | Each self-contained, proof and references reconciled | All ten source files exist and now have chapter-local references; structural crosswalk regression added; source-to-claim verification and full line-by-line audit continue |
| J | Ten individual theorem PDFs (I–X) | Each built from its matching text; TOC, equations, typography and page breaks visually checked | Existing Alpha PDFs are prior builds for some sources; fresh PR build and visual inspection pending |
| K | All-ten-theorem master and ten-theorem Vancouver thesis | Preserve distinct scopes; reconcile definitions, references and outputs | Both canonical source texts exist; latest build must be refreshed after 11 December source changes and visually inspected |
| L | Professor review package | Dependency map, specific questions, review draft | Not started |
| M | Zenodo metadata and author approval | Author approves metadata, rights, version and files | Not started |
| N | Deposit/submission | Only after explicit author instruction | Not authorized |

## 7. PDF production workflow

The workflow `.github/workflows/build-manuscript-pdfs.yml` targets ten individual theorem PDFs (I–X), the all-ten-theorem master PDF (I–X), and the I–X Vancouver thesis PDF. On pull requests it checks out the PR head, runs the typesetting tests, builds the PDFs and uploads them as artifacts; it does not push generated binaries to Alpha. Any publication of reviewed PDFs to Alpha must be a separate, explicitly reviewed commit. Historical six/seven-PDF run IDs below refer to earlier source revisions and do not validate the current audit-branch edits. The `.text` files remain canonical.

## 8. Production sequence

**Cross-document consistency pass:** an internal structural pass over the theorem text drafts and master text is recorded in [MANUSCRIPT_CROSS_DOCUMENT_CONSISTENCY_AUDIT_2026-12-09.md](../research/MANUSCRIPT_CROSS_DOCUMENT_CONSISTENCY_AUDIT_2026-12-09.md). This is not independent mathematical review; equation-level adversarial review and bibliography verification remain open.

The ten theorem sources, all-ten master and I–X thesis are present. The latest source-matched 12-PDF build and publication-sync run 48701008650 succeeded at source revision `570ba95eb1c9bb42cbfdcca8b6125eaedea7ffd2`. Its 411-page artifact contains 12 PDFs: ten theorem PDFs, the 134-page all-ten master and the 145-page thesis. All 12 committed PDF blobs match the artifact byte-for-byte. Contact sheets cover all master and thesis pages; automated page scans found no near-empty pages, replacement characters or out-of-bounds text. The complete semantic line-by-line audit, full-resolution every-equation/glyph/raw-SVG inspection, primary-source claim-support verification, independent specialist review, exhaustive novelty/priority assessment, physical calibration/experiments and target-venue preparation remain outstanding. The manuscript set is not submission-ready.

No external submission, Zenodo upload, DOI reservation, GitHub release, or tag is authorized by this plan.

## 9 December 2026 — Theorem VI and seven-PDF production update

Theorem VI is included as a separate theorem-specific source in the manuscripts/Theorem-VI directory. The current master manuscript consolidates all ten theorem sources (I–X), including VII–IX's separate physical-model closures and X's scale/frame covariance result. The master file is now Master_Manuscript_All_Ten_Theorems.text; the former six-theorem master has been retired.

The typesetting pipeline produces 12 PDFs: ten theorem-specific manuscripts, the all-ten master, and the I–X Vancouver thesis. The successful 12-PDF artifact is recorded in the 10 December post-merge publication verification. This 9 December seven-PDF note is historical; the current full-resolution visual gate remains open.


## Prior-art correction for Theorem VI — 9 December 2026

The mode-itinerary invariant in Theorem VI is not claimed as a new general topological result. Broucke and Arapostathis (2002) already combine the Skorokhod metric on continuous trajectory pieces with the discrete metric on the ordered sequence of visited automaton locations, and discuss zero-duration intermediate steps. Collins (2005) and Davoren (2009) provide broader hybrid Skorokhod trajectory-space frameworks. Theorem VI is retained as an explicit SABNAM finite-mode specialization and application to the fold construction; its general mechanism is prior art. This correction supersedes any wording elsewhere that could imply novelty of the mode-itinerary invariant itself.
