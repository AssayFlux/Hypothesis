import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class BibliographyIntegrityTests(unittest.TestCase):
    def test_all_numbered_theorem_references_map_to_unique_bibtex_keys(self):
        bib = (ROOT / "paper" / "references.bib").read_text(encoding="utf-8")
        keys = re.findall(r"@\w+\s*\{\s*([^,\s]+)", bib)
        self.assertEqual(len(keys), len(set(keys)), "Duplicate BibTeX keys")
        entries = [entry for entry in re.split(r"(?=@\w+\s*\{)", bib) if entry.strip()]
        self.assertEqual(len(entries), 50, "Expected 50 bibliography entries")
        for entry in entries:
            match = re.match(r"@(\w+)\s*\{\s*([^,\s]+)", entry)
            self.assertIsNotNone(match, entry[:80])
            key = match.group(2)
            field_names = [
                field.lower()
                for field in re.findall(
                    r"(?:^|,)\s*([A-Za-z][A-Za-z0-9_-]*)\s*=",
                    entry,
                    flags=re.M,
                )
            ]
            self.assertEqual(
                len(field_names),
                len(set(field_names)),
                f"{key}: duplicate BibTeX fields",
            )
            fields = set(field_names)
            self.assertTrue({"author", "title", "year"} <= fields, f"{key}: missing core metadata")
            self.assertTrue({"doi", "url", "eprint", "isbn"} & fields, f"{key}: no stable locator")
            self.assertTrue({"journal", "booktitle", "publisher", "institution", "howpublished", "archiveprefix", "note"} & fields, f"{key}: no venue/publishing route")
        mapping = json.loads((ROOT / "paper" / "theorem_bibliography_crosswalk.json").read_text(encoding="utf-8"))
        coverage = mapping["coverage"]
        self.assertEqual(
            set(coverage["mapped_theorems"]),
            set(mapping["theorems"]),
            "Crosswalk coverage metadata must match the actual theorem mapping",
        )
        self.assertEqual(
            len(coverage["mapped_theorems"]),
            len(set(coverage["mapped_theorems"])),
            "Duplicate theorem in mapped coverage metadata",
        )
        expected_unmapped = []
        self.assertEqual(coverage["unmapped_theorems"], expected_unmapped)
        self.assertIn("All ten canonical theorem manuscripts", coverage["unmapped_reason"])
        self.assertEqual(coverage["audit_date"], "2026-12-11")

        canonical_theorems = [
            f"Theorem-{roman}"
            for roman in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
        ]
        self.assertEqual(
            set(mapping["theorems"]) | set(coverage["unmapped_theorems"]),
            set(canonical_theorems),
            "Every canonical theorem must be mapped or explicitly recorded as a bibliography gap",
        )
        for theorem in expected_unmapped:
            source = ROOT / "manuscripts" / theorem / f"Manuscript_{theorem.replace('-', '_')}.text"
            self.assertTrue(source.is_file(), f"Missing canonical source: {theorem}")
            source_text = source.read_text(encoding="utf-8")
            self.assertIsNone(
                re.search(r"(?m)^(?:\d+\.\s+)?(?:REFERENCES|BIBLIOGRAPHY)\s*$", source_text, re.I),
                f"{theorem} has gained a bibliography section; update the crosswalk and coverage audit",
            )

        for theorem, expected_keys in mapping["theorems"].items():
            source = ROOT / "manuscripts" / theorem / f"Manuscript_{theorem.replace('-', '_')}.text"
            text = source.read_text(encoding="utf-8")
            heading = re.search(r"(?m)^(?:\d+\.\s+)?REFERENCES\s*$", text)
            self.assertIsNotNone(heading, f"{theorem} has no numbered REFERENCES heading")
            section = text[heading.end():]
            numbers = [int(value) for value in re.findall(r"(?m)^\[(\d+)\]", section)]
            self.assertEqual(numbers, list(range(1, len(expected_keys) + 1)), theorem)
            self.assertEqual(len(expected_keys), len(set(expected_keys)), theorem)
            missing = sorted(set(expected_keys) - set(keys))
            self.assertEqual(missing, [], f"{theorem} has missing BibTeX keys: {missing}")


if __name__ == "__main__":
    unittest.main()
