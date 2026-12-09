# Theorem V — proof-module and appendix plan

> **Scope note:** This is a theorem-specific proof and appendix checklist only. It is not the master paper plan. The active manuscript covers Theorems I–V in [SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md](SABNAM_ALL_THEOREMS_MANUSCRIPT_PLAN.md). The repository-wide theorem audit is [WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md](../research/WHOLE_SERIES_DEEP_AUDIT_AND_PUBLICATION_CONTROL_2026-12-09.md).

**Author:** Md Safarujjaman  
**Research project:** SABNAM  
**Status:** Internal proof dossier V0–V6 assembled; independent specialist verification, novelty review, and manuscript preparation remain open; not submission-ready  
**Canonical theorem record:** [Theorem V proof programme](../research/theorem/THEOREM_V_HOMOTOPY_TYPE_OF_NO_SLIP_OLOID_PATH_SPACE_PROGRAMME_2026-12-09.md)

## 1. Recommended title

**Weak Homotopy Type of the Hybrid Support-Contact Path Space of the Oloid**

The shorter research title “Homotopy Type of the No-Slip Oloid Path Space” may be retained as an informal running title. The formal title and every theorem statement should retain the weak-homotopy qualification and identify the hybrid support-contact model explicitly. This prevents confusion with the classical simultaneous two-contact, one-degree-of-freedom rolling model.

## 2. Abstract — required content

The abstract should state, in this order:

1. The body is the convex hull of two equal-radius circles in perpendicular planes, with the stated centre-incidence geometry.
2. The model is the full support-contact hybrid model: one active point off the tie surface and a segment support face on the tie surface.
3. Admissible paths are finite-schedule, globally \(C^1\), obey the point/segment no-slip laws and instantaneous tie compatibility, and use the uniform \(C^0\) topology.
4. The main theorem: orientation projection from every fixed-complete-endpoint admissible path space to the ordinary orientation path space is a weak homotopy equivalence.
5. The consequences: nonempty fibres, two components, simply connected components, and \(\pi_2\cong\mathbb Z\).
6. The proof method: tie-stopping, exact small-translation loops, local tie-inclusive steering, endpoint Serre fibration, and long-exact-sequence comparison.
7. One sentence distinguishing the model from classical simultaneous two-contact oloid rolling.

Do not claim that the fibration method is new or that this is the first topology result for any oloid rolling model.

## 3. Proposed manuscript structure

### 1. Introduction
- State the exact mathematical question.
- Explain why the support-contact hybrid path space is a different model from the classical two-contact trajectory space.
- Summarize the theorem and consequences.
- State the novelty boundary conservatively.

### 2. Geometry and contact-pose manifold
- Define the two generating circles and their convex hull.
- Derive the support functions and active support points.
- Define the discriminator \(F=B-A-y\), tie set \(S=F^{-1}(0)\), and support face on each stratum.
- Define the contact-pose manifold \(M\cong SO(3)\times\mathbb R^2\).
- State the point-mode and segment-mode no-slip laws, including instantaneous tie compatibility.

### 3. Admissible path space and topology
- Define finite mode schedules.
- Require globally \(C^1\) pose paths.
- Define positive-duration segment intervals and isolated tie instants.
- Specify exact complete \(SE(3)\) endpoints.
- Specify the uniform \(C^0\) topology.
- Explicitly exclude Zeno schedules, merely-\(W^{1,p}\) enlargements, velocity corners and mode-labelled hybrid \(J_1\) topology.

### 4. Continuous tie-stopping
- State and prove the degree-at-most-two inverse-integral lemma.
- Include the uniform sublevel estimate and the proof at simple, double and endpoint roots.
- Explain its role in ensuring zero pose velocity at every tie.

### 5. Exact rectangle displacement and local translation steering
- Define the world contact point.
- Derive the exact rectangle displacement identity.
- Derive the cubic leading term and smooth divided extension.
- Prove the compact-side quantitative implicit-function theorem.
- Give the corrected strict parameter bounds.
- Prove strictness, cutoff continuity, connector/retrace cancellation, exact translation and continuity at zero.

### 6. Tie-inclusive local endpoint section
- Construct the product tubular metric around the tie surface.
- Prove the short-geodesic dichotomy and exact quadratic discriminator where ties can occur.
- Apply tie-stopping and establish joint velocity continuity.
- Lift by no-slip and correct the residual horizontal translation.
- Prove the section is continuous, paused and constant on the diagonal.

### 7. Endpoint Serre fibration
- Define the variable-endpoint admissible path space.
- Prove contractibility by truncation.
- Prove compact-disk homotopy lifting using finite subdivision and the local paused connector.
- State explicitly that a Serre fibration is proved; do not claim Hurewicz.

### 8. Weak homotopy equivalence
- Set up the map of endpoint Serre fibrations.
- Identify \(M\cong SO(3)\times\mathbb R^2\).
- Apply naturality of long exact homotopy sequences.
- Treat \(\pi_0\) separately as a torsor/bijection.
- Deduce equivalence with \(\Omega SO(3)\) and compute component homotopy groups.

### 9. Relation to prior work and model limitations
- Smale (1958): regular-curve/path-space foundations.
- Sarychev (1991): nonholonomic trajectory-space homotopy.
- Boarotto–Lerario (2017): endpoint fibrations and horizontal path spaces in \(W^{1,p}\).
- Lerario–Mondino (2019): horizontal loop spaces.
- Caponio–Masiello–Suhr (2025): differential inclusions in \(W^{1,p}\).
- Costa-Villegas–García-Naranjo (2025): affine generalizations of convex-body rolling without slipping.
- Kuleshov et al. (2011): classical simultaneous two-contact oloid rolling, one degree of freedom.
- Dirnböck–Stachel (1997): classical oloid development and rolling geometry.
- State precisely that the present theorem concerns a different hybrid support-contact path space.

### 10. Limitations and conclusion
- Restate the exact scope.
- Identify open extensions: infinite/Zeno schedules, alternative path topologies, other convex bodies, and physical/dynamical constraints.
- Do not imply that these extensions follow automatically.

## 4. Appendices

- Appendix A: polynomial sublevel estimate and inverse-integral regularity.
- Appendix B: rectangle expansion and uniform quantitative implicit-function theorem.
- Appendix C: tubular metric and tie-root analysis.
- Appendix D: Serre fibration lifting formula and topology of the fibres.
- Appendix E: complete symbol table and sign/frame conventions.

## 5. Required proof and consistency checks before typesetting

- Re-derive the support-point formulas from the convex-hull support function.
- Check every spatial/body-frame convention and sign in \(\dot R=\widehat\omega R\).
- Verify the segment compatibility equation at the tie.
- Check the rectangle displacement identity with \(Z(\delta)\) acting in the world frame.
- Preserve the corrected \(|\rho|,|\sigma|<1/2\) estimate; do not restore the invalid implication from \(\le1\).
- Verify all connector/retrace pieces remain in the tubular neighbourhood.
- Verify every join is paused and globally \(C^1\).
- Keep the V5 claim at Serre-fibration strength.
- Verify the \(\pi_0\) naturality argument separately from positive homotopy groups.
- Check every bibliography entry against the primary publication record.
- Typeset and inspect every page of the final PDF.

## 6. Publication and governance gates

1. Independent specialist review of the full proof, especially V3 uniform steering, V4 local endpoint section, and V5 compact-disk lifting.
2. Complete MathSciNet and zbMATH searches, citation-chain review, thesis and non-English literature checks.
3. Reconcile the Markdown manuscript and BibTeX source pool into a single cited bibliography.
4. Choose a suitable venue only after specialist feedback.
5. Prepare a final typeset PDF and inspect all equations, diagrams, references and page breaks.
6. Obtain explicit author approval before creating a release, tag, DOI deposit or submission.

**Current status:** V0–V6 internal proof dossier assembled; independent specialist review, novelty assessment and all publication gates remain open. This file is a proof-module plan only; the active all-theorems paper plan governs the final manuscript.


## 7. Plain-text manuscript and external-review workflow

The intended deliverable is a self-contained plain-text file with the requested \`.text\` extension, provisionally titled:

\`Theorem_V_Weak_Homotopy_Type_Md_Safarujjaman.text\`

It will be created only after the following are complete:

1. Freeze the theorem statement and path-space definition against the controlling proof records.
2. Obtain an independent mathematical review, especially of V2, V3, V4, V5 and the \(\pi_0\) step in V6.
3. Resolve objections and update the proof records, claim register, theorem series, status board and manuscript.
4. Finish the MathSciNet/zbMATH, citation-chain, thesis, dissertation and non-English literature checks; keep novelty wording conservative.
5. Reconcile every in-text citation with the final reference list and verify DOI, author, title, journal, year, volume and pages against primary records.
6. Write the paper as a self-contained article: abstract, definitions, model boundary, theorem, complete lemmas and proofs, prior work, limitations, acknowledgements/AI disclosure if required, and references.
7. Validate the plain-text file for missing symbols, broken equations, missing references and encoding errors. A separate typeset PDF may be produced later if needed.
8. Prepare a professor-facing cover note that asks for mathematical criticism, not endorsement.
9. Prepare a professor-facing package addressed to a professor at the University of Calcutta (confirm the exact department and recipient before sending), including the theorem statement, proof dependency map, and specific referee questions.
10. Prepare Zenodo metadata (title, author, description, keywords, version, rights/licence statement and related GitHub repository) for the author's approval.

**No Zenodo upload, DOI reservation, release, or professor email is part of this plan.** The author will review and approve the final text and metadata before any external action.
