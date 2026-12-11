# Hypothesis — Mathematical Research Programme

**Author:** Md Safarujjaman  
**Canonical branch:** Alpha  
**Rights:** AssayFlux Licencing Terms — All Rights Reserved

## Programme identity and the meaning of SABNAM

**SABNAM** is the name of the research programme and expands to **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. The expansion is a programme-level description, not a claim that every theorem individually covers every subject named in it.

- **Spatial Algebra** points to the mathematical language of spatial configurations and rigid-body transformations, including rotations, pose composition, convex support geometry, and contact constraints expressed through structures such as SO(3) and SE(3).
- **Bidirectional** describes the programme’s two-way analytical method: derive admissible motion and mechanical consequences from geometric and kinematic structure, and use constraints, endpoint data, and invariants in the reverse direction to construct and classify admissible paths and configurations.
- **Nonlinear Analytical Mechanics** identifies the use of exact mathematical analysis for constrained motion and for separately stated mechanical models, including impact, dissipation/thermal behaviour, and density-dependent inertia and rotational stability.

The programme’s scope is deliberately layered. The first results establish support geometry and prescribed hybrid kinematics/topology; later results introduce distinct, explicitly bounded physical models. The expansion is an organizing name for that connected programme, not a statement that all results share one physical law or one set of assumptions.

The name **SABNAM** also carries a personal dedication to **Sabnam Sultana**. This is an expression of respect and gratitude only. She is not an author, mathematical contributor, reviewer, funder, institutional affiliate, or endorser. All research responsibility belongs to the sole author, Md Safarujjaman.


## Central question

Determine the topology of the finite-schedule, globally C1 hybrid point/segment no-slip path space of the specified convex support body, with complete SE(3) endpoints and the uniform C0 topology.

## Central result — Theorem V

The internal V0–V6 proof dossier establishes that the orientation projection from this hybrid path space to the ordinary orientation path space is a weak homotopy equivalence. Thus the fixed-endpoint path space has the weak homotopy type of ΩSO(3), with two path components; each component is simply connected and has π2 ≅ Z.

**Status:** internal proof dossier complete at the exact stated scope; independent specialist verification and exhaustive novelty review remain open. This is not a claim about infinite-switch paths, force-driven dynamics, impacts, or other rolling models.

## The ten-theorem programme

- **I–II:** support-face geometry; segment-stratum flow and holonomy.
- **III–V:** explicit pairwise homotopy; component classification; central weak-homotopy theorem.
- **VI:** mode-itinerary rigidity in synchronized hybrid J1.
- **VII:** oloid tie-segment rigid-body line-impact theorem, with independent endpoint rank and exact line-pressure reduction.
- **VIII:** rolling-resistance and lumped thermal theorem; finite entropy for coast-down and divergent entropy for indefinitely driven nonzero speed.
- **IX:** density-dependent inertia and torque-free intermediate-axis stability theorem, with a quantitative principal-gap preservation bound.
- **X:** scale and frame covariance of the core path-space classification.

VII–IX now each have a physical model closure, analytic proof dossier, separate physical regression suite, and a current XeLaTeX-typeset individual PDF committed on Alpha. The XeLaTeX build produces ten individual manuscript PDFs and includes the complete all-ten-theorem master manuscript. An integrated Vancouver-style thesis source now combines all ten research results; its generated PDF is handled by the Alpha typesetting workflow. Their scopes are precise: VII is frictionless rigid-body line impact with common Newton restitution; VIII is a one-coordinate rolling-resistance law coupled to a lumped thermal reservoir; IX is a frozen density profile during a torque-free detached flight interval. Material calibration, friction/compliance, spatial viscoelasticity, time-dependent mass flux and continuous-contact rolling stability are not claimed. Regression scripts are not substitutes for proof or experimental validation. The quantum/relativistic scale discussion is exploratory and is not a theorem in the ten-result chain.

## Manuscript figure standard

Figures I–X have now been redrawn individually from the theorem manuscripts on Alpha. Each plate uses a diagram appropriate to its mathematical object rather than a generic 3D body illustration:

- I: perpendicular generating circles, support minima, explicit tie direction and exposed segment.
- II: tie-curve flow on the unit sphere, quartic scalar first integral, elliptic period and SO(3)/SU(2)/translation return data.
- III: the specified winding-1 to winding-3 endpoint-preserving homotopy, including tie-stopping and exact translation correction.
- IV: the two fixed-endpoint path components distinguished by relative orientation parity.
- V: orientation projection, its fibre over an orientation path, and the weak homotopy groups.
- VI: shrinking mode pulse and synchronized hybrid J1 itinerary rigidity.
- VII: tie-segment endpoint contact rows, affine line-pressure reduction, complementarity and energy inequality.
- VIII: coast-down versus indefinitely driven dissipation and the lumped thermal/entropy balance.
- IX: frozen density perturbation, central inertia variation, principal-moment gaps and intermediate-axis growth.
- X: positive-radius dilation and proper world-frame covariance.

The plates are theorem-specific explanatory vector diagrams, not numerical simulations or experimental evidence. Curves explicitly described as schematic are not claimed to be exact trajectories. XML validity and test-suite success do not establish mathematical correctness; visual PDF inspection remains a separate gate.
## Latest audit and publication boundary

The 10 December 2026 [final remaining-gates audit](research/FINAL_REMAINING_GATES_AUDIT_2026-12-10.md) records the targeted prior-art review, theorem-specific model limits, and external proof/physical-validation gates. The complete SABNAM ten-theorem thesis source and PDF have now been generated and committed on Alpha. Internal proof status and passing CI are not peer review, priority evidence, or experimental validation.

## Research navigation

1. [Ten-theorem research architecture](mathematics/TEN_THEOREM_RESEARCH_ARCHITECTURE.md)
2. [Research index and document authority](RESEARCH_INDEX.md)
3. [Current theorem statements](mathematics/THEOREM_SERIES.md)
4. [Foundations and conventions](mathematics/FOUNDATIONS_AND_CONVENTIONS.md)
5. [Research scope and open questions](mathematics/RESEARCH_SCOPE_AND_QUESTIONS.md)
6. [Status board](STATUS_BOARD.md)
7. [Equation-by-equation proof ledger](mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md)
8. [Claim and proof register](research/CLAIM_AND_PROOF_REGISTER.md)
9. [Mathematical verification notes](manuscripts/Mathematical-Verification/README.md)

Alpha remains the canonical research branch. The deep-audit corrections tracked in [PR #4](https://github.com/AssayFlux/Hypothesis/pull/4) have been merged into Alpha; the merged corrections are part of the canonical source. No release, DOI deposit or external submission is authorized by this README.


## Integrated Vancouver-style thesis

The complete thesis is titled **SABNAM — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. Its source is maintained in [Thesis_Paper.text](manuscripts/Vancouver%20Style%20Thesis%20Paper/Thesis/Thesis_Paper.text), and its generated [Thesis_Paper.pdf](manuscripts/Vancouver%20Style%20Thesis%20Paper/Thesis/Thesis_Paper.pdf) contains all ten complete theorem manuscript bodies, detailed proofs, ten theorem-specific figures and eight supplementary proof dossiers. Vancouver numeric references are retained chapter-locally to preserve traceability. The thesis states its model boundaries and external review/calibration gates; it is not a claim of independent peer review or publication acceptance.
