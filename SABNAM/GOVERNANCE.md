# Binding Governance and Research Rules

**Research version:** `v0.1.0`

**Applies to:** every file, equation, theorem, proof, diagram, manuscript and research decision in `AssayFlux/Hypothesis`.  
**Canonical branch:** `Alpha` only.  
**Authority:** these rules control repository practice. Any exception requires the author's explicit written approval recorded in the repository.

## Rule 1 — One repository, one branch, one source of truth

1. `AssayFlux/Hypothesis` is the only canonical repository for this programme's mathematics.
2. `Alpha` is the only permitted working and publication branch.
3. Do not create branches, pull requests, release branches, tags used as alternate working lines, or parallel canonical repositories.
4. All canonical mathematics must be developed, corrected and maintained directly in this repository.
5. Never force-push, reset, rewrite, or delete history.
6. If a change cannot be made safely without branching, stop and request the author's explicit approval; do not improvise.

## Rule 2 — Mathematics before narrative

1. Every theorem must begin with precise definitions, assumptions, domains, quantifiers, and conventions.
2. Every symbol must be defined before or at first use. Units, normalization, coordinate frames, orientation, sign, and parameter conventions must be explicit.
3. Distinguish definitions, lemmas, propositions, theorems, corollaries, examples, conjectures, questions, and standard facts.
4. State whether a result is necessary, sufficient, necessary-and-sufficient, local, global, generic, conditional, or model-specific.
5. Handle degenerate, boundary, singular, limiting, and exceptional cases explicitly.
6. Do not infer a global result from a local calculation or a special example.

## Rule 3 — Proof acceptance gate

A result may be marked **PROVED** only if all are present:
- a complete statement with all hypotheses;
- a self-contained proof or precise dependencies on already audited lemmas;
- every algebraic, analytic, topological and geometric implication justified;
- all domain, regularity, boundary and degeneracy cases addressed;
- an independent check of the critical derivation;
- a proof audit that records possible failure points and the result of checking them;
- consistency with the definitions and conventions in the foundations;
- an entry in the equation ledger, theorem series, result catalogue and status board where applicable.

A numerical experiment, plot, simulation, AI-generated argument, citation, plausibility argument, or unverified symbolic computation is never a proof.

## Rule 4 — Mandatory claim classification

Every substantive claim must be classified as exactly one of:
- **DEFINITION** — chosen mathematical setup;
- **STANDARD** — established mathematical result used with citation;
- **DERIVED** — derivation completed, proof acceptance still pending;
- **PROVED** — proof acceptance gate satisfied within the stated model;
- **CONDITIONAL** — proved only under listed extra assumptions;
- **CONJECTURE** — plausible but unproved;
- **OPEN** — unresolved question;
- **REFUTED** — contradicted by a verified counterexample or proof;
- **WITHDRAWN** — intentionally removed from active claims, with reason and history retained.

Never silently promote, downgrade, broaden, or narrow a claim. Record the date and reason for every status change.

## Rule 5 — Novelty and prior-art discipline

1. Independent rediscovery is not proof of novelty.
2. Before using "new", "novel", "first", "original theorem", or priority language, compare the exact definitions, equations, hypotheses, conclusions, and special cases with relevant prior literature.
3. Cite primary sources and exact theorem/equation/page locations whenever available.
4. Separate a new expression, a new parameterization, a new proof, a new consequence, a new model-specific theorem, and a genuinely new general theorem.
5. If the search is incomplete, label novelty **UNRESOLVED**. Never convert absence from a small search into proof of priority.
6. Record known prior art even when it substantially narrows the contribution.

## Rule 6 — Model separation

The current core programme concerns the specified ideal geometric support/contact model and its hybrid admissible path space. Do not silently mix it with:
- force-driven Newton–Euler dynamics;
- friction, rolling resistance or constitutive contact laws;
- impacts or complementarity systems;
- compliant-contact regularizations;
- finite-site approximations;
- cryptographic constructions or security claims;
- software implementation assumptions.

A different model requires a separate definition, explicit relation to the core model, and the author's approval before becoming part of the theorem series.

## Rule 7 — Endpoint and topology discipline

1. A complete pose endpoint means an element of (SE(3)), not orientation alone.
2. If a spinor lift is used, fix the initial lift and distinguish its endpoint from the (SO(3)) endpoint.
3. A homotopy must state its path space, topology, endpoint constraints, regularity, switching schedule, and admissibility conditions.
4. Never infer that an invariant is complete merely because it is invariant.
5. Prove invariance and completeness separately.
6. A pairwise homotopy result must remain pairwise; it cannot be advertised as a classification theorem.

## Rule 8 — Formula and document integrity

1. Every principal equation receives a stable ledger identifier.
2. Every equation records definitions, derivation, assumptions, status, and cross-references.
3. A correction must identify the erroneous expression, corrected expression, reason, affected conclusions, and downstream files updated.
4. Preserve withdrawn arguments in a correction/audit record; do not erase history to make a manuscript look clean.
5. Keep one authoritative version of each current theorem statement.
6. Manuscripts must agree with the theorem series, proof ledger and status board.

## Rule 9 — Diagrams and computation

1. Diagrams explain geometry but do not prove claims.
2. Label all coordinate frames, orientations, arrows, scales, parameter directions and contact strata.
3. Computations must be reproducible and must state exact inputs, precision, software, and tolerances.
4. Numerical evidence is supplementary; exact proof remains mandatory.
5. Never hide failed tests or contradictory calculations.

## Rule 10 — Citation, attribution and AI use

1. Cite every nontrivial external theorem, formula, figure, dataset or prior idea.
2. Distinguish the author's contribution from standard facts and prior work.
3. AI tools may assist drafting or checking, but the author remains responsible for every mathematical statement.
4. AI output must never be treated as a source or proof.
5. Record material AI assistance in a manuscript disclosure where required by the target venue.

## Rule 11 — Change control

Before each substantive commit:
1. inspect current remote `Alpha` HEAD;
2. inspect the exact files being changed;
3. make one coherent logical change;
4. update every dependent index and status entry;
5. verify equations, links, references and file paths;
6. commit directly to `Alpha` without force;
7. fetch the changed files and branch head again;
8. report the exact commit and verification results.

Never claim a change succeeded until the remote state confirms it.

## Rule 12 — Publication gate

No manuscript is "submission-ready" until:
- all theorem statements match their accepted proof status;
- every proof is self-contained or has a permitted explicit dependency;
- all citations are checked against primary sources;
- novelty claims are appropriately qualified;
- figures are original or properly licensed;
- references and metadata are complete;
- independent mathematical review has been sought for high-risk arguments;
- the manuscript and status board agree.

## Rule 13 — Proprietary rights and Indian governing law

1. All original repository materials are subject to the custom AssayFlux Licencing Terms, Version 2.0, governed by the laws in force in the Republic of India, subject to mandatory law and statutory jurisdiction.
2. All rights in copyrightable expression owned by the rights holder are reserved. No contributor may add open-source terms, public-domain dedications, permissive reuse grants, or conflicting licence headers without explicit written approval.
3. Do not claim copyright ownership over abstract mathematical ideas, facts, methods, equations as abstract subject matter, or independently developed results where applicable law does not protect them.
4. Preserve statutory exceptions, third-party rights, GitHub platform terms, and all non-waivable legal rights. Repository policy must not be represented as overriding Indian law or the Constitution of India.

## Rule 14 — Stop conditions

Stop and report instead of guessing if:
- a mathematical definition or source cannot be verified;
- two documents state incompatible conventions or theorem statuses;
- a proof step depends on an unproved claim;
- prior art materially changes the claimed contribution;
- an operation risks deleting or rewriting history;
- a requested change conflicts with these rules.

**A clean status board is more important than an impressive theorem count. Correctness outranks speed, completeness, novelty language, and presentation.**
