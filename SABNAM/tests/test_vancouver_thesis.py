from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.typeset_manuscripts import make_markdown, make_vancouver_paper_markdown, VANCOUVER_PAPERS, DEDICATION_TEXT

THESIS_DIR = ROOT / "manuscripts" / "Vancouver Style Thesis Paper" / "Thesis"
SOURCE = THESIS_DIR / "Thesis_Paper.text"
MASTER_SOURCE = ROOT / "manuscripts" / "Vancouver Style Thesis Paper" / "Master_Manuscript_All_Ten_Theorems.text"
ROMANS = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")


def theorem_source(roman):
    return (
        ROOT / "manuscripts" / f"Theorem-{roman}" /
        f"Manuscript_Theorem_{roman}.text"
    ).read_text(encoding="utf-8")


def theorem_body(source):
    lines = source.splitlines()
    start = next(
        i for i, line in enumerate(lines)
        if re.match(r"^\s*\d+\.\s+[A-Z]", line.strip())
    )
    body = lines[start:]
    end = next(
        (i for i, line in enumerate(body)
         if line.strip().startswith("END OF THEOREM")),
        len(body),
    )
    return "\n".join(body[:end]).strip()


def normalize_relative_markdown_link_targets(text):
    """Ignore directory-dependent relative link paths, but preserve link labels and external URLs."""
    def replace(match):
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return match.group(0)
        return "](<RELATIVE-LINK>)"

    return re.sub(r"\]\(([^)]+)\)", replace, text)


def vancouver_reference_numbers(source):
    match = re.search(r"(?im)^\s*(?:\d+\.\s*)?REFERENCES\s*$", source)
    if not match:
        return []
    tail = source[match.end():]
    tail = re.split(
        r"(?im)^\s*(?:\d+\.\s*)?(?:REPOSITORY RECORDS|CONTROLLING PROOF RECORDS)\s*$|^\s*END OF THEOREM",
        tail,
        maxsplit=1,
    )[0]
    return [int(number) for number in re.findall(r"(?m)^\s*\[(\d+)\]", tail)]


class VancouverThesisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = SOURCE.read_text(encoding="utf-8")


    def test_ten_standalone_vancouver_paper_outputs_are_configured(self):
        self.assertEqual(len(VANCOUVER_PAPERS), 10)
        self.assertEqual(len({filename for _, filename in VANCOUVER_PAPERS}), 10)
        self.assertEqual({source for source, _ in VANCOUVER_PAPERS}, {
            f"Theorem-{roman}/Manuscript_Theorem_{roman}.text"
            for roman in ROMANS
        })

    def test_each_standalone_paper_is_complete_and_independently_identified(self):
        for roman in ROMANS:
            source = theorem_source(roman)
            rendered = make_vancouver_paper_markdown(source)
            self.assertIn("documentclass: article", rendered)
            self.assertNotIn("documentclass: book", rendered)
            self.assertIn("title:", rendered)
            self.assertIn('author: "Md Safarujjaman', rendered)
            self.assertIn("ORCID: 0009-0003-0132-332X", rendered)
            self.assertIn("# Dedication", rendered)
            self.assertIn("To Sabnam Sultana", rendered)
            self.assertIn("kind heart", rendered)
            self.assertIn("not represented as an author", rendered)
            self.assertIn("ABSTRACT", rendered)
            self.assertIn("## KEYWORDS", rendered)
            self.assertNotRegex(rendered, r"(?im)^Keywords:")
            self.assertEqual(len(re.findall(r"(?m)^## KEYWORDS$", rendered)), 1)
            self.assertIn("## Acknowledgements", rendered)
            self.assertIn("## Funding", rendered)
            self.assertIn("## Author contributions", rendered)
            self.assertIn("## Ethics approval and consent to participate", rendered)
            self.assertIn("## Consent for publication", rendered)
            self.assertIn("## Competing interests", rendered)
            self.assertIn("## Data and code availability", rendered)
            self.assertIn("## Corresponding author", rendered)
            self.assertIn("REFERENCES", rendered)
            for heading in (
                "Acknowledgements", "Funding", "Author contributions",
                "Ethics approval and consent to participate",
                "Consent for publication", "Competing interests",
                "Data and code availability", "Corresponding author",
            ):
                self.assertEqual(
                    len(re.findall(rf"(?m)^## {re.escape(heading)}$", rendered)),
                    1,
                    f"Theorem {roman} must contain exactly one {heading} declaration",
                )
            self.assertLess(rendered.index("# Dedication"), rendered.index("ABSTRACT"))
            self.assertLess(rendered.index("Data and code availability"), rendered.index("REFERENCES"))
            self.assertRegex(rendered, r"(?m)^\[1\]")
            self.assertIn("Md Safarujjaman", rendered)
            self.assertIn("PROOF", rendered.upper())
            self.assertNotIn("END OF THEOREM", rendered)
            self.assertNotIn("VERIFICATION STATUS AND OPEN CHECKS", rendered)
            self.assertNotIn("REPOSITORY RECORDS", rendered)
            self.assertNotIn("REPOSITORY PROOF RECORDS", rendered)

    def test_programme_name_expansion_and_rationale_are_present_in_every_manuscript(self):
        expected = (
            "Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics",
            "**S**patial + **A**lgebra + **B**idirectional + **N**onlinear + **A**nalytical + **M**echanics = **SABNAM**",
            "The name’s two meanings are intentionally distinct",
            "not a claim that every individual theorem treats every listed subject",
        )
        sources = [theorem_source(roman) for roman in ROMANS]
        sources.extend((self.source, MASTER_SOURCE.read_text(encoding="utf-8")))
        for source in sources:
            for phrase in expected:
                self.assertIn(phrase, source)
        for roman in ROMANS:
            rendered = make_vancouver_paper_markdown(theorem_source(roman))
            for phrase in expected:
                self.assertIn(phrase, rendered)

    def test_generated_references_use_vancouver_author_order_and_journal_format(self):
        paper_i = make_vancouver_paper_markdown(theorem_source("I"))
        self.assertIn("Dirnböck H, Stachel H.", paper_i)
        self.assertIn("J Geom Graph. 1997;1(2):105-118.", paper_i)
        self.assertIn("Kuleshov AS, Hubbard M, Peterson DL, Gede G.", paper_i)
        self.assertIn("Russ J Nonlinear Dyn. 2011;7(4):825-835.", paper_i)
        paper_iii = make_vancouver_paper_markdown(theorem_source("III"))
        self.assertIn("Commun Anal Geom. 2017;25(2):269-301.", paper_iii)
        self.assertIn("doi: 10.4310/CAG.2017.v25.n2.a1", paper_iii)
        paper_x = make_vancouver_paper_markdown(theorem_source("X"))
        self.assertIn("Motion of the oloid on the horizontal plane", paper_x)
        self.assertNotIn("The Geometry of the Oloid", paper_x)
        self.assertIn("Lee JM.", paper_x)
        paper_vi = make_vancouver_paper_markdown(theorem_source("VI"))
        self.assertIn("Collins P. Hybrid Trajectory Spaces.", paper_vi)
        paper_vii = make_vancouver_paper_markdown(theorem_source("VII"))
        self.assertIn("Int J Numer Methods Eng. 1996;39(15):2673-2691.", paper_vii)

    def test_each_theorem_reference_list_is_sequential_and_duplicate_free(self):
        for roman in ROMANS:
            numbers = vancouver_reference_numbers(theorem_source(roman))
            self.assertTrue(numbers, f"Theorem {roman} has no numbered reference list")
            self.assertEqual(
                numbers,
                list(range(1, len(numbers) + 1)),
                f"Theorem {roman} references must be numbered once, consecutively, in list order",
            )

    def test_all_ten_papers_use_the_actual_theorem_title_and_consistent_theorem_subtitle(self):
        expected = {
            "I": "Point-or-Segment Support-Face Classification for the Oloid Convex Hull",
            "II": "Segment-Stratum Flow, Elliptic Period, and One-Cycle Holonomy of the Oloid Support Model",
            "III": "A Restricted Endpoint-Preserving Homotopy Between Two Hybrid No-Slip Contact Paths",
            "IV": "Full Fixed-Endpoint Path-Component Classification for the Hybrid Support-Contact Oloid Model",
            "V": "Weak Homotopy Type of the Hybrid Support-Contact Path Space of the Oloid",
            "VI": "Mode-Itinerary Rigidity and Compactness in the Synchronized Hybrid Skorokhod J1 Topology",
            "VII": "Simultaneous Multi-Contact Impact and Energy Inequality",
            "VIII": "Long-Time Entropy Criterion for Dissipative Rolling",
            "IX": "Density-Dependent Inertia, Rotational Speed and Intermediate-Axis Stability",
            "X": "Scale and Frame Covariance of the Hybrid Support-Contact Path Space",
        }
        for roman, title in expected.items():
            rendered = make_vancouver_paper_markdown(theorem_source(roman))
            self.assertIn(f'title: "{title}"', rendered)
            self.assertIn(f'subtitle: "Theorem {roman}"', rendered)
            self.assertNotIn(f"SABNAM — THEOREM {roman} MANUSCRIPT", rendered)

    def test_titles_and_subtitles_do_not_accidentally_capture_abstract_text(self):
        for roman in ROMANS:
            rendered = make_vancouver_paper_markdown(theorem_source(roman))
            self.assertIn(f'subtitle: "Theorem {roman}"', rendered)
            self.assertNotIn("Infinite rolling duration alone", rendered.split("---", 1)[0])
            self.assertNotIn("ABSTRACT", rendered.split("---", 1)[0])

    def test_sabnam_full_form_is_in_title_and_author_dedication_is_correct(self):
        lines = self.source.splitlines()
        self.assertEqual(
            lines[0],
            "SABNAM — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics",
        )
        self.assertIn("Md Safarujjaman", self.source)
        self.assertIn("0009-0003-0132-332X", self.source)
        self.assertIn("To Sabnam Sultana", self.source)
        self.assertIn("not represented as an author", self.source)

    def test_author_metadata_is_on_title_page(self):
        rendered = make_markdown(self.source)
        self.assertIn(
            'author: "Md Safarujjaman (ORCID: 0009-0003-0132-332X)"',
            rendered,
        )
        self.assertIn('date: "10 December 2026"', rendered)
        self.assertNotIn("Author: Md Safarujjaman", rendered)

    def test_all_ten_theorem_chapters_are_present_in_order(self):
        positions = []
        for i, roman in enumerate(ROMANS, start=1):
            marker = f"# Chapter {i} — Theorem {roman}:"
            self.assertIn(marker, self.source)
            positions.append(self.source.index(marker))
        self.assertEqual(positions, sorted(positions))

    def test_complete_theorem_manuscript_bodies_are_integrated(self):
        thesis = normalize_relative_markdown_link_targets(self.source)
        for roman in ROMANS:
            body = normalize_relative_markdown_link_targets(
                theorem_body(theorem_source(roman))
            )
            self.assertIn(
                body,
                thesis,
                f"Theorem {roman} body is not fully reproduced in the thesis",
            )

    def test_master_and_integrated_thesis_have_shared_publication_declarations(self):
        required = (
            "# Research and publication declarations",
            "## Acknowledgements",
            "## Funding",
            "## Author contributions",
            "## Ethics approval and consent to participate",
            "## Consent for publication",
            "## Competing interests",
            "## Data and code availability",
            "## Author affiliation and corresponding author",
            "To Sabnam Sultana",
        )
        for path in (MASTER_SOURCE, SOURCE):
            content = path.read_text(encoding="utf-8")
            for item in required:
                self.assertIn(item, content, f"{path.name} is missing {item}")

    def test_ten_canonical_vector_figures_are_embedded(self):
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

    def test_supplementary_proof_dossiers_are_reproduced(self):
        required = {
            "THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md":
                "distance below one forces exact mode matching",
            "THEOREM_VII_MULTI_CONTACT_IMPACT_PROOF_2026-12-09.md":
                "strictly convex and coercive on the nonnegative orthant",
            "THEOREM_VII_OLOID_SEGMENT_IMPACT_CLOSURE_2026-12-09.md":
                "Therefore the two rows are linearly independent",
            "THEOREM_VIII_LONG_TIME_ENTROPY_CRITERION_2026-12-09.md":
                "convergence occurs exactly for",
            "THEOREM_VIII_ROLLING_RESISTANCE_THERMAL_CLOSURE_2026-12-09.md":
                "Theorem VIII-A — unforced coast-down",
            "THEOREM_IX_DENSITY_INERTIA_LYAPUNOV_MARGIN_2026-12-09.md":
                "stability-preserving parameter margin",
            "THEOREM_IX_DENSITY_INERTIA_INTERMEDIATE_AXIS_CLOSURE_2026-12-09.md":
                "exact central inertia expansion",
            "THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md":
                "The endpoint fibration used is proved to be a Serre fibration",
        }
        for name, phrase in required.items():
            path = ROOT / "research" / "theorem" / name
            self.assertTrue(path.is_file())
            self.assertIn(phrase, path.read_text(encoding="utf-8"))
            self.assertIn(phrase, self.source)
    def test_theorem_iii_contact_height_and_radius_scope_are_correct(self):
        theorem_iii = theorem_source("III")
        self.assertIn("h^- = q dot b1 = -1", theorem_iii)
        self.assertIn("n dot p_k=1", theorem_iii)
        self.assertIn("n dot p_k+h^-=1-1=0", theorem_iii)
        self.assertIn("For arbitrary radius r>0, Theorem X", theorem_iii)
        self.assertNotIn("support value is h^-=-3/2", theorem_iii)
        self.assertIn("h^- = q dot b1 = -1", self.source)

    def test_hybrid_j1_terminal_mode_convention_matches_all_proof_records(self):
        theorem_vi = theorem_source("VI")
        dossier = (
            ROOT / "research" / "theorem" /
            "THEOREM_VI_MODE_LABELLED_J1_RIGIDITY_PROOF_2026-12-09.md"
        ).read_text(encoding="utf-8")
        for content in (self.source, theorem_vi, dossier):
            self.assertIn(r"m(1)=m(1-)", content)

    def test_chapter_local_vancouver_reference_lists_are_retained(self):
        for roman in ROMANS:
            source = theorem_source(roman)
            if "REFERENCES" in source or "References" in source:
                self.assertTrue(
                    "REFERENCES" in self.source or "References" in self.source
                )
        self.assertIn(
            "numbering therefore restarts within each chapter",
            self.source.lower(),
        )

    def test_contents_and_list_of_figures_are_enabled(self):
        rendered = make_markdown(self.source, include_lists=True)
        self.assertIn("toc: true", rendered)
        self.assertIn("toc-depth: 2", rendered)
        self.assertIn("lof: true", rendered)
        self.assertIn("## THEOREM I — POINT-OR-SEGMENT SUPPORT-FACE CLASSIFICATION", rendered)
        self.assertNotIn("\\n# THEOREM I — POINT-OR-SEGMENT", rendered)
        ordinary = make_markdown(self.source)
        self.assertNotIn("lof: true", ordinary)

    def test_dedication_is_personal_and_does_not_confuse_authorship(self):
        for phrase in (
            "kind heart",
            "quiet intelligence",
            "artist's sensibility",
            "nurse",
            "not represented as an author",
        ):
            self.assertIn(phrase.lower(), self.source.lower())

    def test_source_has_no_bare_display_math_bracket_delimiters(self):
        self.assertEqual(
            re.findall(r"(?m)^\s*[\[\]]\s*$", self.source),
            [],
            "Use \\[ and \\] for display mathematics in source text",
        )

    def test_theorem_iv_correction_family_has_a_constant_zero_target_limit(self):
        theorem_iv = theorem_source("IV")
        master = (
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Master_Manuscript_All_Ten_Theorems.text"
        ).read_text(encoding="utf-8")
        proof = (
            ROOT / "research" / "theorem" /
            "THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md"
        ).read_text(encoding="utf-8")
        for content in (theorem_iv, master, self.source, proof):
            self.assertIn("uniform small-translation family", content)
            self.assertIn("L(R_*,0)", content)
            self.assertIn("no fixed-angle spin retrace remains", content)
        self.assertNotIn("Fix a sufficiently small", proof)

    def test_root_dedication_preserves_the_personal_tribute(self):
        dedication = (ROOT / "DEDICATION.md").read_text(encoding="utf-8")
        for phrase in (
            "Sabnam Sultana",
            "kind heart",
            "nurse",
            "artist",
            "quiet intelligence",
            "SABNAM",
            "not a love letter",
            "not represented as an author",
        ):
            self.assertIn(phrase.lower(), dedication.lower())

    def test_theorem_i_general_support_minima_keep_the_radius_factor(self):
        paths = (
            ROOT / "manuscripts" / "Theorem-I" / "Manuscript_Theorem_I.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Master_Manuscript_All_Ten_Theorems.text",
            SOURCE,
        )
        for path in paths:
            content = path.read_text(encoding="utf-8")
            self.assertIn(
                r"m_1=-r(y/2+A),\qquad m_2=r(y/2-B).",
                content,
                str(path),
            )
            self.assertNotIn(
                r"m_1=-y/2-A,\qquad m_2=y/2-B.",
                content,
                str(path),
            )
            self.assertIn(
                "Delta(q)=(m_1(q)-m_2(q))/r=B-A-y.",
                content,
                str(path),
            )

    def test_theorem_i_degenerate_support_values_keep_the_radius_factor(self):
        paths = (
            ROOT / "manuscripts" / "Theorem-I" / "Manuscript_Theorem_I.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Master_Manuscript_All_Ten_Theorems.text",
            SOURCE,
        )
        for path in paths:
            content = path.read_text(encoding="utf-8")
            self.assertIn("m_2(q)=-r|c|<0", content, str(path))
            self.assertIn("m_1(q)=-r|a|<0", content, str(path))

    def test_master_manuscript_has_matching_dedication(self):
        master = (
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Master_Manuscript_All_Ten_Theorems.text"
        ).read_text(encoding="utf-8")
        self.assertIn("# DEDICATION", master)
        self.assertIn("To Sabnam Sultana", master)
        self.assertIn("does not attribute authorship", master)

    def test_integrated_source_has_no_literal_newline_escape_artifacts(self):
        self.assertNotIn(r"\\n\\n", self.source)
        self.assertNotIn(r"\\mapsto", self.source)
        self.assertNotIn("h^-=-3/2", self.source)

    def test_thesis_preserves_non_claims_and_external_gates(self):
        for phrase in (
            "not a complete component classification",
            "independent specialist proof review",
            "specimen-specific measurement",
            "does not establish every theorem",
        ):
            self.assertIn(phrase.lower(), self.source.lower())


if __name__ == "__main__":
    unittest.main()
