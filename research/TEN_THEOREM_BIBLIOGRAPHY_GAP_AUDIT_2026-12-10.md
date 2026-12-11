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
| V | Bibliography/prior-art apparatus is present; normalize heading and verify numbered mapping against the source | Mapped, but requires normalization review |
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


## 11 December 2026 — structural gap closure addendum

The 10 December finding above is historical and is superseded for chapter-reference presence and crosswalk coverage. Chapter-local numbered references have now been added to Theorems VII–X, and the canonical all-ten master has been synchronized with those four chapter additions.

- **VII:** four references covering multi-rigid-body complementarity, rigid-body impact/restitution, and impact mechanics.
- **VIII:** four references covering viscoelastic rolling friction, rolling-resistance measurement/modeling, thermodynamic transient rolling resistance, and entropy in tribology.
- **IX:** three references covering the inertia tensor, intermediate-axis stability, and the oloid inertia tensor.
- **X:** three references covering classical oloid geometry/rolling and smooth-manifold background for the covariance construction.

The JSON crosswalk now maps all ten theorem bibliographies and records no structurally unmapped chapters. The BibTeX pool contains 50 unique keys. `tests/test_bibliography_integrity.py` now checks the ten-chapter coverage partition, bibliography section presence, sequential numbering, unique keys/fields, core metadata and stable locators. The update was based on publisher/institutional records for the new DOI-bearing sources and the arXiv record already present in the bibliography pool.

**Disposition:** the missing chapter-reference apparatus is **CLOSED structurally**. The following remain **OPEN**: independent verification of every bibliographic field and version, exact claim-to-source support in each theorem, checking the sources cited in theorem proof dossiers against the chapter lists, exhaustive prior-art/priority review, and venue-specific reference formatting. Do not describe the bibliography as peer-reviewed or publication-cleared.
