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
