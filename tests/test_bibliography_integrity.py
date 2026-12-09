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
        mapping = json.loads((ROOT / "paper" / "theorem_bibliography_crosswalk.json").read_text(encoding="utf-8"))
        for theorem, expected_keys in mapping["theorems"].items():
            source = ROOT / "manuscripts" / theorem / f"Manuscript_{theorem.replace('-', '_')}.text"
            text = source.read_text(encoding="utf-8")
            self.assertIn("\nREFERENCES\n", "\n" + text + "\n")
            section = text.split("\nREFERENCES\n", 1)[1]
            numbers = [int(value) for value in re.findall(r"(?m)^\[(\d+)\]", section)]
            self.assertEqual(numbers, list(range(1, len(expected_keys) + 1)), theorem)
            self.assertEqual(len(expected_keys), len(set(expected_keys)), theorem)
            missing = sorted(set(expected_keys) - set(keys))
            self.assertEqual(missing, [], f"{theorem} has missing BibTeX keys: {missing}")


if __name__ == "__main__":
    unittest.main()
