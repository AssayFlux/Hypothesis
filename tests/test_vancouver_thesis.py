from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.typeset_manuscripts import make_markdown
THESIS_DIR = ROOT / "manuscripts" / "Vancouver Style Thesis Paper"
SOURCE = THESIS_DIR / "Thesis_Paper.text"

class VancouverThesisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = SOURCE.read_text(encoding="utf-8")

    def test_author_orcid_and_dedication(self):
        self.assertIn("Md Safarujjaman", self.source)
        self.assertIn("0009-0003-0132-332X", self.source)
        self.assertIn("To Sabnam Sultana", self.source)

    def test_author_metadata_is_on_title_page_not_in_body(self):
        rendered = make_markdown(self.source)
        self.assertIn('author: "Md Safarujjaman (ORCID: 0009-0003-0132-332X)"', rendered)
        self.assertNotIn("Author: Md Safarujjaman", rendered)
        self.assertNotIn("ORCID: https://", rendered)
        self.assertNotIn("Date: 9 December", rendered)
        self.assertIn('date: "10 December 2026"', rendered)
        self.assertNotIn("# Author and scope declaration", self.source)
        self.assertIn("**Author and provenance.**", self.source)

    def test_no_roman_theorem_labels_in_thesis(self):
        self.assertIsNone(re.search(
            r"\btheorem\s+(?:I|II|III|IV|V|VI|VII|VIII|IX|X)\b",
            self.source, re.IGNORECASE
        ))

    def test_ten_vector_figures_are_embedded(self):
        names = (
            "figure_I_support_faces.svg", "figure_II_tie_orbit.svg",
            "figure_III_homotopy.svg", "figure_IV_components.svg",
            "figure_V_fibration.svg", "figure_VI_mode_itinerary.svg",
            "figure_VII_segment_impact.svg", "figure_VIII_rolling_thermal.svg",
            "figure_IX_density_stability.svg", "figure_X_scale_frame_covariance.svg",
        )
        for name in names:
            self.assertIn("../figures/" + name, self.source)
            self.assertTrue((ROOT / "manuscripts" / "figures" / name).is_file())

    def test_component_nonemptiness_status_matches_theorem_v_proof(self):
        self.assertIn("discharged for every endpoint pair", self.source)
        self.assertIn("endpoint map is Serre, not Hurewicz", self.source)

    def test_impact_closure_doi_matches_primary_record(self):
        closure = (ROOT / "research" / "theorem" /
                   "THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md")
        text = closure.read_text(encoding="utf-8")
        self.assertIn("10.1016/j.ijmecsci.2015.08.019", text)
        self.assertNotIn("10.1016/j.ijmecsci.2015.11.020", text)

    def test_citations_follow_vancouver_first_appearance_order(self):
        markers = re.findall(
            r"(?<=\s)\[(\d+(?:\s*[,–-]\s*\d+)*)\](?=[.,])",
            self.source,
        )
        first_seen = []
        for marker in markers:
            for part in re.split(r"\s*,\s*", marker.strip()):
                if "–" in part or "-" in part:
                    start, end = map(int, re.split(r"[–-]", part))
                    values = range(start, end + 1)
                else:
                    values = (int(part),)
                for value in values:
                    if value not in first_seen:
                        first_seen.append(value)
        self.assertEqual(first_seen, list(range(1, 26)))

    def test_vancouver_reference_numbers_are_contiguous(self):
        refs = self.source.split("# References", 1)[1].split("# Appendix A", 1)[0]
        numbers = [
            int(match.group(1))
            for line in refs.splitlines()
            if (match := re.match(r"^(\d+)\.\s", line))
        ]
        self.assertEqual(numbers, list(range(1, 26)))


    def test_hybrid_j1_terminal_mode_convention_matches_theorem_vi(self):
        theorem_vi = (ROOT / "manuscripts" / "Theorem-VI" /
                      "Manuscript_Theorem_VI.text").read_text(encoding="utf-8")
        self.assertIn(r"m(1)=m(1-)", self.source)
        self.assertIn(r"m(1)=m(1-)", theorem_vi)
        self.assertIn("no terminal mode jump", self.source)
        self.assertIn("no terminal mode jump", theorem_vi)
        proof_dossier = (ROOT / "research" / "theorem" /
                         "THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md").read_text(encoding="utf-8")
        self.assertIn(r"m(1)=m(1-)", proof_dossier)

    def test_vancouver_prior_art_for_hybrid_mode_itinerary_is_cited(self):
        self.assertIn("zero-duration intermediate step [15]", self.source)
        self.assertRegex(
            self.source,
            r"(?m)^15\. Broucke M, Arapostathis A\. Continuous selections of trajectories of hybrid systems\."
        )
        self.assertIn("doi:10.1016/S0167-6911(02)00185-8", self.source)

    def test_thesis_front_matter_includes_toc_depth_and_list_of_figures(self):
        rendered = make_markdown(self.source, include_lists=True)
        self.assertIn("toc-depth: 2", rendered)
        self.assertIn("lof: true", rendered)
        ordinary = make_markdown(self.source)
        self.assertNotIn("lof: true", ordinary)

if __name__ == "__main__":
    unittest.main()
