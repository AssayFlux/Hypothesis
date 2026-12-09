# Bibliography structural and metadata audit — 9 December 2026

## Scope and result

The central bibliography contains **40 unique BibTeX keys** and the theorem crosswalk maps **44 numbered reference positions** across Theorems I–VI. A structural parser check now verifies, for every entry:

- author, title and year fields are present;
- a venue or publishing route is present (journal, booktitle, publisher, institution or howpublished);
- a stable locator is present (DOI, URL, eprint or ISBN).

The audit identified eight records without stable locators. Their records were completed using publisher, journal, author or institutional catalogue pages:

| Record | Added identifier |
|---|---|
| Collins (2005) | Official CWI report PDF: https://ir.cwi.nl/pub/10945/10945D.pdf |
| Hall (2015) | DOI 10.1007/978-3-319-13467-3; print ISBN 978-3-319-13466-6 |
| Lynch–Park (2017) | DOI 10.1017/9781316661239; ISBN 9781107156302 |
| Rockafellar (1970) | ISBN 9780691015866; Princeton University Press URL |
| Lee (2012) | DOI 10.1007/978-1-4419-9982-5; print ISBN 978-1-4419-9981-8 |
| Hatcher (2002) | ISBN 9780521795401; author's book page |
| Smale (1958) | DOI 10.2307/1993113; JSTOR stable URL |
| Sarychev (1991 translation) | Math-Net author publication record URL; cited as the English translation of the 1990 Russian original |

## What this does and does not establish

The structural test passes only if every entry has the required fields and a stable locator. It does **not** establish that every author spelling, title, year, volume, issue, page range, DOI resolution, or claim-to-source relationship has been independently verified. That field-by-field primary-source audit and semantic claim-support review remain open. The two hybrid-path entries represented as a technical report and an extended abstract are intentionally identified as such; they are not silently promoted to journal articles.

## Reproduction

Run: python -m unittest tests.test_bibliography_integrity

The test is also part of the Alpha manuscript/typesetting workflow.



## Additional VII–IX physical-model references

- Stronge, W. J. (2000). *Impact Mechanics*. Cambridge University Press. DOI: 10.1017/CBO9780511626432. Used for the rigid-body impact approximation and Newton restitution context.
- Johansson, L. (2001). A Newton method for rigid body frictional impact with multiple simultaneous impact points. *Computer Methods in Applied Mechanics and Engineering*, 191, 239–254. DOI: 10.1016/S0045-7825(01)00272-9. Relevant prior art for simultaneous multiple-contact impact and the nonuniqueness of contact impulse distributions.
- Hyttinen, J. et al. (2024). A semi-physical thermodynamic transient rolling resistance model with nonlinear viscoelasticity. *Mechanics of Time-Dependent Materials*, 28, 895–916. DOI: 10.1007/s11043-023-09650-8. Relevant prior art for viscoelastic rolling resistance and temperature-coupled dissipation.
- *Stability of rigid body motion through an extended intermediate axis theorem: application to rockfall simulation* (2021). *Multibody System Dynamics*. DOI: 10.1007/s11044-021-09792-y. Relevant prior art for torque-free rigid-body principal-axis stability.

These are established source areas, not novelty claims. The model-specific proofs and exact assumptions are recorded in the VII–IX physical closure dossiers.

- Rakshit, S. & Chatterjee, A. (2015). Scalar generalization of Newtonian restitution for simultaneous impact. *International Journal of Mechanical Sciences*, 103, 141–157. DOI: 10.1016/j.ijmecsci.2015.08.019. This is important prior art demonstrating alternative simultaneous-impact restitution models; the theorem's common-contact Newton law must remain an explicit model choice.
