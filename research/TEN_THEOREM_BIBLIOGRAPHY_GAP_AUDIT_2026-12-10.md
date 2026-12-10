# Ten-theorem bibliography gap audit — 10 December 2026

## Scope and method

The ten canonical source manuscripts on branch `Alpha` were fetched directly and searched for bibliography headings and explicit DOI/arXiv citation records. This is a structural audit of the chapter-level reference apparatus, not a claim that every source in the repository or every underlying citation has been verified.

## Findings

| Theorem | Chapter-local references | Crosswalk |
|---|---|---|
| I | Numbered REFERENCES list | Mapped |
| II | Numbered REFERENCES list | Mapped |
| III | Numbered REFERENCES list | Mapped |
| IV | Numbered REFERENCES list | Mapped |
| V | Bibliography/prior-art apparatus is referenced in the manuscript; chapter-level list/crosswalk requires normalization | Not represented in the current six-entry crosswalk? |
| VI | Numbered REFERENCES list | Mapped |
| VII | No REFERENCES/Bibliography heading or DOI/arXiv entry found | Unmapped |
| VIII | No REFERENCES/Bibliography heading or DOI/arXiv entry found | Unmapped |
| IX | No REFERENCES/Bibliography heading or DOI/arXiv entry found | Unmapped |
| X | No REFERENCES/Bibliography heading or DOI/arXiv entry found | Unmapped |

The existing JSON crosswalk has keys I–VI only. Theorem V has an in-manuscript bibliography/prior-art reference but its current crosswalk mapping exists; its section heading differs from the literal REFERENCES headings in several other chapters and needs normalization in a subsequent structured pass.

## Required closure work

1. Add chapter-local primary-source references to VII–X, including the mechanics/impact, dissipative rolling/thermodynamics, rigid-body inertia/stability and geometric covariance literature actually relied upon.
2. Verify each bibliographic record against publisher, journal, DOI registry, arXiv or institutional repository primary records; record corrections and access dates.
3. Build explicit numbered-reference-to-BibTeX mappings for VII–X. Do not guess citations or treat general background mentions as evidence.
4. For all ten theorems, build claim-to-source support notes distinguishing established general methods, adjacent models, and the exact narrower contribution claimed.
5. Run the bibliography regression suite and verify that the crosswalk agrees with every manuscript's numbered list and the central BibTeX keys.

## Limits

This audit does not establish novelty, priority, or correctness of any theorem. It does not verify every field of the existing 40-entry BibTeX file. Theorem VII–IX still require experimental calibration for real specimens; theorem X explicitly makes no priority claim for standard scale/equivariance mechanisms.

## Disposition

**OPEN.** The current bibliography infrastructure is structurally incomplete for the ten-theorem series. Do not describe the bibliography as complete or publication-cleared until the above work is done.
