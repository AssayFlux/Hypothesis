# Migration provenance and integrity record

**Migration date:** 2026-12-08  
**Destination:** `AssayFlux/Hypothesis`  
**Destination branch:** `Alpha`  
**Source:** `AssayFlux/Sabnam`  
**Source branch:** `Theorem`  
**Source commit read:** `17b13c7686f3a3268bd4b26ab7d62e1c1884cfa2`  
**Destination branch HEAD at initial inventory:** `40039623e3f18379b68116775bd6ebaa9f5b3eb0`  
**Destination branch HEAD at final migration verification:** `ff82ee433476f3476b17d60258627b2b4cf5f7fd`

## 1. Migration scope

The dedicated Hypothesis repository now contains the full mathematical/documentary tree present on the source `Theorem` branch at the source commit above, with deliberate repository-identity changes:

- Source `README.md` was replaced by a Hypothesis-specific root README and navigation index.
- Source `LICENSE` was not copied. It was replaced by the custom `AssayFlux Licencing Terms` with all rights reserved.
- `CITATION.cff` was copied and its repository URL and custom licence identifier were changed for Hypothesis.
- Mathematical foundations, theorem statements, result catalogues, equation ledger, research registers, proof audits, literature comparison, manuscripts, bibliography, dedication, citation metadata, and both SVG diagrams were copied.
- The destination's existing `.gitignore` was retained.

The migration is a documentation and repository-structure transfer. It does not itself re-prove the imported mathematics or independently certify every imported proof.

## 2. Source inventory

The source branch tree contained 38 entries: 5 directory entries and 33 files. All source files were accounted for in the destination, with the root README and LICENSE intentionally replaced as described above.

Source mathematical/documentation files retained:
- `CITATION.cff`
- `DEDICATION.md`
- `mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md`
- `mathematics/FOUNDATIONS_AND_CONVENTIONS.md`
- `mathematics/PROVEN_RESULTS_CATALOG.md`
- `mathematics/RESEARCH_SCOPE_AND_QUESTIONS.md`
- `mathematics/RESULTS_AND_OPEN_QUESTIONS.md`
- `mathematics/SOURCE_MAP.md`
- `mathematics/THEOREM_SERIES.md`
- `paper/MANUSCRIPT_PLAN.md`
- `paper/SABNAM_holonomy_homotopy_article_draft.md`
- `paper/SABNAM_mathematical_manuscript_draft.md`
- `paper/references.bib`
- `research/CLAIM_AND_PROOF_REGISTER.md`
- `research/LITERATURE_AND_NOVELTY_AUDIT_2026-12-08.md`
- `research/SOURCE_BRANCH_MATHEMATICS_REGISTER.md`
- All 15 source files under `research/theorem/` (13 Markdown audits and 2 SVG figures).

Destination-only governance files:
- `GOVERNANCE.md`
- `STATUS_BOARD.md`
- `CONTRIBUTING.md`
- `MIGRATION_PROVENANCE.md`

## 3. Canonical control after migration

From this migration onward:
1. `AssayFlux/Hypothesis` is the sole canonical mathematics repository.
2. `Alpha` is the only canonical branch.
3. The former `AssayFlux/Sabnam` repository is a historical source archive only.
4. New mathematical derivations, corrections, theorem updates, audits and manuscripts must be recorded in Hypothesis/Alpha.
5. Do not create new branches or pull requests.
6. The historical source branches are not to be edited as part of ordinary mathematical work.

## 4. Verification limits

The destination tree was checked after migration and contained all source paths except the intentionally replaced root README and LICENSE, plus the four governance/provenance documents. The source `Theorem` branch was read at the recorded commit. This migration does not establish that every external reference remains available, that every theorem is correct, or that every proof is publication-ready. Those are separate research tasks tracked on [STATUS_BOARD.md](STATUS_BOARD.md).

## 5. Rights

The destination is governed by [AssayFlux Licencing Terms](LICENSE). The old source repository's licence was not carried forward. Third-party material remains governed by its own rights and licences.
