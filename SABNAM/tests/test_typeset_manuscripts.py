import importlib.util
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "typeset_manuscripts.py"
SPEC = importlib.util.spec_from_file_location("typeset_manuscripts", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class LegacyMathTypesettingTests(unittest.TestCase):
    def test_pdf_metadata_pins_latin_modern_font_files(self):
        markdown = MODULE.make_markdown("Title\nSubtitle\nBody")
        self.assertIn('mainfont: "lmroman10-regular"', markdown)
        self.assertIn('mathfont: "latinmodern-math"', markdown)
        self.assertIn("/usr/share/texmf/fonts/opentype/public/lm/", markdown)
        self.assertIn("/usr/share/texmf/fonts/opentype/public/lm-math/", markdown)
        self.assertIn("fontsize: 11pt", markdown)
        self.assertIn("papersize: a4", markdown)

    def test_long_repository_paths_are_typeset_with_break_opportunities(self):
        path = "research/theorem/THEOREM_IV_GATE_5_1_BOUNDARY_TIE_STOPPING_LEMMA_2026-12-09.md"
        bullet = MODULE.wrap_repository_path_bullets("- " + path)
        self.assertIn(r"\path{" + path + "}", bullet)
        self.assertNotIn("- research/theorem/", bullet)

    def test_inline_repository_paths_are_breakable_without_touching_code_or_links(self):
        path = "research/theorem/THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md"
        fence = chr(96) * 3
        inline = chr(96) + path + chr(96)
        ordinary_inline = chr(96) + "keep this code" + chr(96)
        source = (
            "See " + path + "; inline " + inline + "; " + ordinary_inline
            + "\n" + fence + "text\n" + path + "\n" + fence
            + "\n[linked path](" + path + ")"
        )
        rendered = MODULE.wrap_repository_path_bullets(source)
        self.assertIn("See " + r"\path{" + path + "}", rendered)
        self.assertIn(r"\path{" + path + "}", rendered)
        self.assertNotIn(inline, rendered)
        self.assertIn(ordinary_inline, rendered)
        self.assertIn(fence + "text\n" + path + "\n" + fence, rendered)
        self.assertIn("[linked path](" + path + ")", rendered)

    def test_bare_urls_use_compact_clickable_labels_outside_code(self):
        fence = chr(96) * 3
        source = (
            "DOI: https://doi.org/10.1000/example. "
            "PDF: https://example.org/a-long-document.pdf."
            + "\n\n" + fence + "text\nhttps://example.org/keep-literal\n" + fence
            + "\n\n[existing](https://example.org/already-linked)"
        )
        result = MODULE.shorten_bare_urls(source)
        self.assertIn("[DOI](https://doi.org/10.1000/example).", result)
        self.assertIn("[PDF](https://example.org/a-long-document.pdf).", result)
        self.assertIn(fence + "text\nhttps://example.org/keep-literal\n" + fence, result)
        self.assertIn("[existing](https://example.org/already-linked)", result)
        self.assertNotIn("[source]([existing]", result)

    def test_pdf_builder_wraps_code_and_uses_short_running_headers(self):
        markdown = MODULE.make_markdown("Title\nSubtitle\nREFERENCES")
        self.assertIn(r"\usepackage{listings}", markdown)
        self.assertIn(r"\lstset{breaklines=true", markdown)
        self.assertIn(r"\fancyhead[L]{\footnotesize SABNAM}", markdown)
        self.assertIn(r"\fancyhead[R]{\footnotesize\thepage}", markdown)
        self.assertIn('"--listings"', SCRIPT.read_text(encoding="utf-8"))

    def test_pdf_metadata_enables_breakable_long_urls(self):
        markdown = MODULE.make_markdown("Title\nSubtitle\nREFERENCES")
        self.assertIn(r"\usepackage{xurl}", markdown)

    def test_pdf_headings_are_kept_with_following_content(self):
        markdown = MODULE.make_markdown("Title\nSubtitle\n1. PURPOSE AND SCOPE")
        self.assertIn(r"\usepackage{needspace}", markdown)
        self.assertIn(r"\pretocmd{\section}{\Needspace{6\baselineskip}}{}{}", markdown)
        self.assertIn(r"\pretocmd{\chapter}{\Needspace{8\baselineskip}}{}{}", markdown)

    def test_inline_legacy_relations_and_subscripts_are_typeset(self):
        slash = chr(92)
        source = "For q=(a,b,c) in R^3, assume r>0 and rho_1>0."
        result = MODULE.legacy_inline_math(source)
        self.assertIn(slash + "(q=(a,b,c) " + slash + "in{} " + slash + "mathbb{R}^3" + slash + ")", result)
        self.assertIn(slash + "(r>0" + slash + ")", result)
        self.assertIn(slash + "(\\rho_{1}>0" + slash + ")", result)

    def test_tex_control_words_terminate_before_adjacent_variables(self):
        slash = chr(92)
        result = MODULE.legacy_inline_math("The radicands are nonnegative exactly for -1/2<=y<=1/2.")
        self.assertIn(slash + "le{}y" + slash + "le{}", result)
        self.assertNotIn(slash + "ley", result)
        membership = MODULE.legacy_inline_math("q in S^2")
        self.assertIn(slash + "in{} " + slash + "mathbb{S}^2", membership)

    def test_inline_implicit_products_and_math_tuples_are_grouped(self):
        slash = chr(92)
        support = MODULE.legacy_inline_math("q=R^T n=(x,y,z) in S^2")
        self.assertIn(slash + "(q=R^T n=(x,y,z) " + slash + "in{} " + slash + "mathbb{S}^2" + slash + ")", support)
        period = MODULE.legacy_inline_math("The period is P=2 sqrt(2) K(-1/8).")
        self.assertIn(slash + "(P=2 " + slash + "sqrt{2} K(-1/8)" + slash + ")", period)
        displacement = MODULE.legacy_inline_math("The displacement is (40 pi/27, -8 sqrt(2) pi/27, 0).")
        self.assertIn(slash + "((40 " + slash + "pi{}", displacement)
        self.assertIn(slash + "sqrt{2}", displacement)
        face = MODULE.legacy_inline_math("The exposed face F_r(q) lies in B_r.")
        self.assertIn(slash + "(F_r(q)" + slash + ")", face)
        self.assertIn(slash + "(B_r" + slash + ")", face)
        group = MODULE.legacy_inline_math("The rotation group is SO(3).")
        self.assertIn(slash + "mathrm{SO}(3)", group)

    def test_inline_math_does_not_convert_slash_containing_affiliation_prose(self):
        source = (
            "Independent Researcher, AssayFlux "
            "(a researcher-owned research brand/trademark, not an academic institution or employer)."
        )
        self.assertEqual(MODULE.legacy_inline_math(source), source)

    def test_theorem_vii_and_viii_dedications_are_not_duplicated(self):
        for roman in ("VII", "VIII"):
            source = (
                ROOT / "manuscripts" / f"Theorem-{roman}" /
                f"Manuscript_Theorem_{roman}.text"
            ).read_text(encoding="utf-8")
            rendered = MODULE.make_vancouver_paper_markdown(source)
            self.assertEqual(
                rendered.count("This thesis bears the name SABNAM in grateful dedication"),
                1,
                f"Theorem {roman} dedication was duplicated during typesetting",
            )

    def test_inline_math_preserves_code_and_existing_tex(self):
        code = "Use `B_r` literally; the active face is C_1."
        result = MODULE.legacy_inline_math(code)
        self.assertIn("`B_r`", result)
        self.assertIn(chr(92) + "(C_1" + chr(92) + ")", result)
        already_math = r"Already \(B_r\) and \(\mathbb{R}^3\)."
        self.assertEqual(MODULE.legacy_inline_math(already_math), already_math)
        link = "See [V5 endpoint proof](THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md)."
        self.assertEqual(MODULE.legacy_inline_math(link), link)
        path = "- research/theorem/THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md"
        self.assertEqual(MODULE.legacy_inline_math(path), path)

    def test_indexed_greek_and_sum_symbols_use_semantic_tex(self):
        slash = chr(92)
        source = "where w=sum_j lambda_j s_j and min_j rho_j <= 1."
        result = MODULE.legacy_inline_math(source)
        self.assertIn(slash + "sum_{j}" , result)
        self.assertIn(slash + "lambda_{j}" , result)
        self.assertIn(slash + "min" , result)
        self.assertNotIn("sum_j", result)
        self.assertNotIn("lambda_j", result)

    def test_unicode_inequalities_are_converted_to_tex(self):
        result = MODULE.legacy_inline_expression_to_tex("x ≤ y and z ≥ 0")
        self.assertIn(r"\leq{}", result)
        self.assertIn(r"\geq{}", result)

    def test_unicode_inequality_in_prose_is_semantic_math(self):
        result = MODULE.legacy_inline_math("For every x, x ≤ y and z ≥ 0.")
        self.assertIn(r"\leq{}", result)
        self.assertIn(r"\geq{}", result)

    def test_ordinary_winding_and_bibliographic_prose_is_not_math(self):
        source = "The winding -1/winding -3 pair appears in the bibliographic discussion."
        self.assertEqual(MODULE.legacy_inline_math(source), source)
        ordinary_sum = "The sum is taken over the finite index set."
        self.assertEqual(MODULE.legacy_inline_math(ordinary_sum), ordinary_sum)

    def test_qed_inline_math_delimiter_is_preserved(self):
        slash = chr(92)
        source = "This proves the result. " + slash + "(" + slash + "square" + slash + ")"
        self.assertEqual(MODULE.typeset_legacy_ascii_math(source), source)

    def test_canonical_manuscripts_have_no_raw_tex_commands_outside_math(self):
        root = Path(__file__).resolve().parents[1]
        problems = []
        for source_rel, _output_rel in MODULE.JOBS:
            source = (root / "manuscripts" / source_rel).read_text(encoding="utf-8")
            in_fence = False
            in_display = False
            for line_number, line in enumerate(source.splitlines(), start=1):
                stripped = line.strip()
                if stripped.startswith(chr(96) * 3) or stripped.startswith("~~~"):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                if in_display:
                    if stripped.endswith(chr(92) + "]"):
                        in_display = False
                    continue
                if stripped.startswith(chr(92) + "["):
                    if not stripped.endswith(chr(92) + "]"):
                        in_display = True
                    continue
                cleaned = re.sub(r"`[^`]*`", "", line)
                cleaned = re.sub(r"\\\(.*?\\\)", "", cleaned)
                raw_commands = re.findall(r"(?<!\\)\\[A-Za-z]+", cleaned)
                if raw_commands:
                    problems.append(f"{source_rel}:{line_number}: {raw_commands}")
        self.assertEqual(problems, [])

    def test_pandoc_input_enables_single_backslash_math_delimiters(self):
        self.assertIn("tex_math_single_backslash", MODULE.PANDOC_FROM)

    def test_ascii_conv_equation_becomes_display_math(self):
        result = MODULE.legacy_formula_to_tex("B_r = conv(C_1 union C_2).")
        self.assertTrue(result.startswith("$$\n"))
        self.assertTrue(result.endswith("\n$$"))
        self.assertIn(r"\operatorname{conv}", result)
        self.assertIn(r"\cup", result)

    def test_standalone_equation_renders_indexed_summation_and_greek(self):
        result = MODULE.legacy_formula_to_tex("w=sum_j lambda_j s_j")
        self.assertIn(r"\sum_{j}", result)
        self.assertIn(r"\lambda_{j}", result)
        self.assertIn(r"\min", MODULE.legacy_formula_to_tex("m=min_j rho_j."))

    def test_ascii_membership_and_inequality_are_detected(self):
        membership = MODULE.legacy_formula_to_tex("q in S")
        inequality = MODULE.legacy_formula_to_tex("q neq 0")
        self.assertIn(r"\in", membership)
        self.assertIn(r"\ne", inequality)

    def test_coordinate_equation_detection_handles_superscripts_but_not_prose(self):
        formula = MODULE.legacy_formula_to_tex("X^2 + (Y+r/2)^2 = r^2, Z=0")
        self.assertTrue(formula.startswith(chr(36) * 2 + "\n"))
        self.assertIn("X^2", formula)
        prose = "The period is P=2 sqrt(2) K(-1/8)."
        self.assertEqual(MODULE.legacy_formula_to_tex(prose), prose)

    def test_plain_prose_is_not_wrapped(self):
        prose = "The minimizing face is the convex hull of the active subsets."
        self.assertEqual(MODULE.legacy_formula_to_tex(prose), prose)

    def test_equation_followed_by_prose_is_not_wrapped_as_display_math(self):
        source = "c_1=(0,-r/2,0) and c_2=(0,r/2,0), respectively. Each centre lies on the other circle."
        result = MODULE.typeset_legacy_ascii_math(source)
        self.assertFalse(result.startswith("$"))
        self.assertIn("respectively. Each centre lies on the other circle.", result)
        self.assertIn(chr(92) + "(", result)

    def test_equation_with_explanatory_clause_keeps_prose_outside_math(self):
        source = "A=sqrt(x^2+y^2), B=sqrt(y^2+z^2). The support minima are then"
        result = MODULE.typeset_legacy_ascii_math(source)
        self.assertFalse(result.startswith("$"))
        self.assertIn("The support minima are then", result)
        self.assertIn(chr(92) + "(", result)

    def test_plain_numbered_sections_become_toc_headings(self):
        markdown = MODULE.make_markdown(
            "Title\nSubtitle\n1. PURPOSE AND SCOPE\n\n1.1 The convex body and support rule"
        )
        self.assertIn("## 1. PURPOSE AND SCOPE", markdown)
        self.assertIn("### 1.1 The convex body and support rule", markdown)

    def test_existing_aligned_display_math_is_preserved(self):
        slash = chr(92)
        source = (slash + "[\n" + r"\begin{aligned}" + "\n"
                  + r"x &= y" + "\n" + r"\end{aligned}" + "\n" + slash + "]")
        self.assertEqual(MODULE.typeset_legacy_ascii_math(source), source)

    def test_multiline_set_definitions_are_one_display_equation(self):
        dollars = chr(36) * 2
        source = ("C_1 = { (X,Y,Z) in R^3 :\n"
                  + "        X^2 + (Y+r/2)^2 = r^2, Z=0 },\n\n"
                  + "C_2 = { (X,Y,Z) in R^3 :\n"
                  + "        X=0, (Y-r/2)^2 + Z^2 = r^2 },")
        result = MODULE.typeset_legacy_ascii_math(source)
        self.assertEqual(result.count(dollars), 4)
        self.assertIn(chr(92) + "left\\{", result)
        self.assertIn(chr(92) + "mathbb{R}^3", result)
        self.assertIn(chr(92) + "in", result)
        self.assertIn(chr(92) + "right\\}", result)

    def test_single_line_dollar_display_math_does_not_capture_following_equations(self):
        dollars = chr(36) * 2
        source = dollars + "x = y" + dollars + "\n\nB_r = conv(C_1 union C_2)."
        result = MODULE.typeset_legacy_ascii_math(source)
        self.assertTrue(result.endswith("\n" + dollars))
        self.assertIn(chr(92) + "operatorname{conv}", result)
        self.assertIn(chr(92) + "cup", result)
        self.assertEqual(result.count(dollars), 4)

    def test_single_line_bracket_display_math_does_not_capture_following_equations(self):
        slash = chr(92)
        source = slash + "[x = y" + slash + "]\n\nB_r = conv(C_1 union C_2)."
        result = MODULE.typeset_legacy_ascii_math(source)
        self.assertTrue(result.startswith(slash + "[x = y" + slash + "]"))
        self.assertIn(chr(36) * 2 + "\n", result)
        self.assertEqual(result.count(slash + "["), 1)

    def test_existing_dollar_display_math_is_not_double_wrapped(self):
        source = chr(36) * 2 + "\n" + "x = y\n" + chr(36) * 2
        self.assertEqual(MODULE.typeset_legacy_ascii_math(source), source)

    def test_multiline_dollar_math_closes_before_next_formula(self):
        dollars = chr(36) * 2
        source = dollars + "\n" + "x = y\n" + dollars + "\n\nB_r = conv(C_1 union C_2)."
        result = MODULE.typeset_legacy_ascii_math(source)
        self.assertEqual(result.count(dollars), 4)
        self.assertIn(dollars + "\nB_r = \\operatorname{conv}", result)

    def test_existing_bracket_display_math_is_not_double_wrapped(self):
        slash = chr(92)
        source = slash + "[\n" + "x = y\n" + slash + "]"
        self.assertEqual(MODULE.typeset_legacy_ascii_math(source), source)

    def test_fenced_code_is_not_modified(self):
        fence = chr(96) * 3
        source = fence + "text\nB_r = conv(C_1 union C_2).\n" + fence
        self.assertEqual(MODULE.typeset_legacy_ascii_math(source), source)

    def test_output_uses_real_newlines(self):
        source = "B_r = conv(C_1 union C_2).\n\nm_1(q)=0."
        result = MODULE.typeset_legacy_ascii_math(source)
        self.assertIn("$$\n", result)
        self.assertIn("\n\n", result)


    def test_numbered_code_lines_inside_fences_are_not_promoted_to_headings(self):
        fence = chr(96) * 3
        source = fence + "python\n0.5 * value\n1.0 + 2.0\n" + fence
        result = MODULE.markdownize_headings(source)
        self.assertIn("0.5 * value", result)
        self.assertIn("1.0 + 2.0", result)
        self.assertNotIn("### 0.5 * value", result)
        self.assertNotIn("### 1.0 + 2.0", result)



class ManuscriptFigureIntegrationTests(unittest.TestCase):
    def test_theorem_i_does_not_duplicate_the_main_theorem_heading(self):
        sources = (
            ROOT / "manuscripts" / "Theorem-I" / "Manuscript_Theorem_I.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Master_Manuscript_All_Ten_Theorems.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Thesis" / "Thesis_Paper.text",
        )
        for source in sources:
            body = source.read_text(encoding="utf-8")
            headings = re.findall(r"(?m)^3\. MAIN THEOREM\s*$", body)
            self.assertLessEqual(len(headings), 1, f"duplicate main-theorem heading in {source}")

    def test_theorem_i_and_ii_key_formulas_are_typeset_as_math(self):
        sources = [
            ROOT / "manuscripts" / "Theorem-I" / "Manuscript_Theorem_I.text",
            ROOT / "manuscripts" / "Theorem-II" / "Manuscript_Theorem_II.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" / "Master_Manuscript_All_Ten_Theorems.text",
        ]
        for source in sources:
            text = source.read_text(encoding="utf-8")
            self.assertNotIn("sqrt(3)r", text, source.name)
            self.assertNotIn("P=2 sqrt(2)", text, source.name)
            self.assertNotIn("U X U dagger", text, source.name)
            self.assertNotIn("U -> -U", text, source.name)
            self.assertNotIn("40 pi/27", text, source.name)
            self.assertNotIn("8 sqrt(3) pi", text, source.name)
            prose = []
            in_fence = False
            for line in text.splitlines():
                if line.strip().startswith(("~~~", "```")):
                    in_fence = not in_fence
                    continue
                if not in_fence:
                    prose.append(line)
            prose_text = "\n".join(prose)
            self.assertNotRegex(prose_text, r"(?<!\\)\bsqrt\(", source.name)
            self.assertNotRegex(prose_text, r"(?<!\\)\bpi/", source.name)
            self.assertNotIn("\\\\(", text, source.name)

    def test_long_hybrid_path_reference_uses_short_clickable_label(self):
        sources = (
            "Theorem-III/Manuscript_Theorem_III.text",
            "Theorem-IV/Manuscript_Theorem_IV.text",
            "Vancouver Style Thesis Paper/Master_Manuscript_All_Ten_Theorems.text",
            "Vancouver Style Thesis Paper/Thesis/Thesis_Paper.text",
        )
        for relative in sources:
            content = (ROOT / "manuscripts" / relative).read_text(encoding="utf-8")
            if "mathweb.ucsd.edu/~helton/MTNSHISTORY" in content:
                self.assertIn("[archived PDF](https://mathweb.ucsd.edu/", content, relative)
                self.assertNotIn("MTNSHISTORY/CONTENTS/2008BLACKSBURG/DIGITALARCHIVE/Papers/126.pdf.", content, relative)

    def test_all_ten_manuscripts_reference_existing_svg_figures(self):
        root = Path(__file__).resolve().parents[1]
        for source_rel, _output_rel in MODULE.JOBS:
            source = root / "manuscripts" / source_rel
            body = source.read_text(encoding="utf-8")
            refs = re.findall(r"!\[[^\]]*\]\(([^)]+\.svg)\)", body)
            self.assertTrue(refs, f"No figure references in {source_rel}")
            for ref in refs:
                self.assertTrue((source.parent / ref).is_file(), f"Missing {ref}")

    def test_all_repository_svg_sources_are_well_formed(self):
        root = Path(__file__).resolve().parents[1]
        figures = sorted(root.rglob("*.svg"))
        self.assertEqual(len(figures), 12)
        for svg in figures:
            with self.subTest(figure=svg.relative_to(root)):
                parsed = ET.parse(svg).getroot()
                self.assertTrue(parsed.tag.endswith("svg"))

    def test_ten_canonical_vector_figure_sources_exist(self):
        root = Path(__file__).resolve().parents[1] / "manuscripts" / "figures"
        self.assertEqual(len(list(root.glob("figure_*.svg"))), 10)
        for svg in root.glob("figure_*.svg"):
            self.assertIn("<svg", svg.read_text(encoding="utf-8"))


class ManuscriptFigureWorkflowTests(unittest.TestCase):
    def test_theorem_manuscripts_reference_their_own_figure(self):
        root = Path(__file__).resolve().parents[1]
        expected = {
            "Theorem-I/Manuscript_Theorem_I.text": "figure_I_support_faces.svg",
            "Theorem-II/Manuscript_Theorem_II.text": "figure_II_tie_orbit.svg",
            "Theorem-III/Manuscript_Theorem_III.text": "figure_III_homotopy.svg",
            "Theorem-IV/Manuscript_Theorem_IV.text": "figure_IV_components.svg",
            "Theorem-V/Manuscript_Theorem_V.text": "figure_V_fibration.svg",
            "Theorem-VI/Manuscript_Theorem_VI.text": "figure_VI_mode_itinerary.svg",
            "Theorem-VII/Manuscript_Theorem_VII.text": "figure_VII_segment_impact.svg",
            "Theorem-VIII/Manuscript_Theorem_VIII.text": "figure_VIII_rolling_thermal.svg",
            "Theorem-IX/Manuscript_Theorem_IX.text": "figure_IX_density_stability.svg",
            "Theorem-X/Manuscript_Theorem_X.text": "figure_X_scale_frame_covariance.svg",
        }
        for source_rel, figure_name in expected.items():
            source = root / "manuscripts" / source_rel
            body = source.read_text(encoding="utf-8")
            self.assertIn(figure_name, body, f"{source_rel} does not reference {figure_name}")
            self.assertTrue((root / "manuscripts" / "figures" / figure_name).is_file())

    def test_svg_changes_trigger_build_and_artifact_contains_ten_individual_pdfs_plus_core_master(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root.parent / ".github" / "workflows" / "build-manuscript-pdfs.yml").read_text(encoding="utf-8")
        self.assertIn('"SABNAM/manuscripts/figures/*.svg"', workflow)
        self.assertIn("SABNAM/manuscripts/Theorem-I/Manuscript_Theorem_I.pdf", workflow)
        self.assertIn("SABNAM/manuscripts/Vancouver Style Thesis Paper/Master_Manuscript_All_Ten_Theorems.pdf", workflow)
        self.assertNotIn("path: SABNAM/manuscripts/**/*.pdf", workflow)
        artifact_paths = workflow.split("          path: |", 1)[1].split("          if-no-files-found:", 1)[0]
        self.assertEqual(len(re.findall(r"SABNAM/manuscripts/.*\.pdf", artifact_paths)), 22)
        self.assertIn("SABNAM/manuscripts/Vancouver Style Thesis Paper/Thesis/Thesis_Paper.pdf", artifact_paths)
        for theorem in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"):
            self.assertIn(f"SABNAM/manuscripts/Theorem-{theorem}/Vancouver_Style_Thesis_Paper.pdf", artifact_paths)
        self.assertIn("'SABNAM/manuscripts/Vancouver Style Thesis Paper/Thesis/Thesis_Paper.pdf'", workflow)


    def test_nested_thesis_local_links_resolve_after_directory_move(self):
        source = ROOT / "manuscripts" / "Vancouver Style Thesis Paper" / "Thesis" / "Thesis_Paper.text"
        body = source.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            local_target = target.split("#", 1)[0]
            if local_target:
                self.assertTrue((source.parent / local_target).is_file(), f"Broken thesis link: {target}")

class GateFiveOneTests(unittest.TestCase):
    def test_boundary_tie_time_change_fixes_actual_preimages(self):
        paths = (
            ROOT / "research" / "theorem" /
            "THEOREM_IV_GATE_5_1_BOUNDARY_TIE_STOPPING_LEMMA_2026-12-09.md",
            ROOT / "manuscripts" / "Theorem-IV" / "Manuscript_Theorem_IV.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Master_Manuscript_All_Ten_Theorems.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Thesis" / "Thesis_Paper.text",
        )
        for path in paths:
            content = path.read_text(encoding="utf-8")
            self.assertIn("F(u)=3u^2-2u^3", content, str(path))
            self.assertIn(r"\phi(t)=a_i+(a_{i+1}-a_i)", content, str(path))
            self.assertNotIn(r"w(t)=\prod_{a\in J}(t-a)^2", content, str(path))

        knots = (0.0, 0.2, 0.65, 1.0)

        def phi(t):
            for left, right in zip(knots, knots[1:]):
                if left <= t <= right:
                    u = (t - left) / (right - left)
                    return left + (right - left) * (3*u*u - 2*u*u*u)
            raise AssertionError("time lies outside the partition")

        def derivative(t):
            for left, right in zip(knots, knots[1:]):
                if left <= t <= right:
                    u = (t - left) / (right - left)
                    return 6*u*(1-u)
            raise AssertionError("time lies outside the partition")

        for knot in knots:
            self.assertAlmostEqual(phi(knot), knot, places=14)
            self.assertAlmostEqual(derivative(knot), 0.0, places=14)
        samples = [phi(i / 1000) for i in range(1001)]
        self.assertTrue(all(a < b for a, b in zip(samples, samples[1:])))


    def test_integrated_front_matter_has_no_orphan_metadata_page(self):
        paths = (
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Master_Manuscript_All_Ten_Theorems.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Thesis" / "Thesis_Paper.text",
        )
        redundant_fields = (
            "Research programme:",
            "Repository:",
            "Canonical repository:",
            "Canonical branch:",
            "Document type:",
            "Reference style:",
            "Version:",
            "Rights:",
        )
        for path in paths:
            lines = path.read_text(encoding="utf-8").splitlines()[:20]
            for field in redundant_fields:
                self.assertNotIn(field, lines, f"{path} would emit a redundant front-matter metadata block")



class DisplayMathIntegrityTests(unittest.TestCase):
    def test_display_math_contains_no_nested_inline_math_delimiters(self):
        root = Path(__file__).resolve().parents[1]
        sources = [root / "manuscripts" / rel for rel, _ in MODULE.JOBS]
        for source in sources:
            body = source.read_text(encoding="utf-8")
            in_fence = False
            in_display = False
            for line_number, line in enumerate(body.splitlines(), 1):
                stripped = line.strip()
                if stripped.startswith(("~~~", chr(96) * 3)):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                if stripped == r"\[":
                    self.assertFalse(in_display, f"{source}:{line_number}: nested display opener")
                    in_display = True
                    continue
                if stripped == r"\]":
                    self.assertTrue(in_display, f"{source}:{line_number}: unmatched display closer")
                    in_display = False
                    continue
                if in_display:
                    self.assertNotRegex(line, r"(?<!\\)\\[()]", f"{source}:{line_number}: inline math delimiter inside display math")
            self.assertFalse(in_display, f"{source}: unclosed display math")


class PublicationFigureQualityTests(unittest.TestCase):
    def test_all_ten_figures_are_well_formed_theorem_specific_vector_plates(self):
        figure_root = ROOT / "manuscripts" / "figures"
        figures = sorted(figure_root.glob("figure_*.svg"))
        self.assertEqual(len(figures), 10)
        ns = {"svg": "http://www.w3.org/2000/svg"}
        required_content = {
            "figure_I_support_faces.svg": ("support", "Δ(q)", "tie face"),
            "figure_II_tie_orbit.svg": ("P = 2√2", "SU(2)", "Δp"),
            "figure_III_homotopy.svg": ("winding 1", "winding 3", "Tie-stopping"),
            "figure_IV_components.svg": ("Component", "ℤ₂", "parity"),
            "figure_V_fibration.svg": ("ΩSO(3)", "π₀", "Serre", "ev :"),
            "figure_VI_mode_itinerary.svg": ("A,B,A", "λₙ", "dwell"),
            "figure_VII_segment_impact.svg": ("W = A", "ΔK", "line contact", "≥ 0"),
            "figure_VIII_rolling_thermal.svg": ("D = cᵣ", "σ", "coast-down"),
            "figure_IX_density_stability.svg": ("δI_C", "λ =", "I₁"),
            "figure_X_scale_frame_covariance.svg": ("Dᵣ", "Φ(Q,a)", "homeomorphisms"),
        }
        self.assertEqual(set(required_content), {figure.name for figure in figures})
        for figure in figures:
            with self.subTest(figure=figure.name):
                root = ET.parse(figure).getroot()
                self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
                view_box = [float(value) for value in root.attrib.get("viewBox", "").split()]
                self.assertEqual(len(view_box), 4)
                self.assertEqual(view_box[:2], [0.0, 0.0])
                self.assertGreater(view_box[2], 0)
                self.assertGreater(view_box[3], 0)
                labels = root.findall(".//svg:text", ns)
                self.assertGreaterEqual(len(labels), 8, "figure needs theorem-specific identifications")
                text_content = " ".join("".join(node.itertext()) for node in labels)
                self.assertIsNone(re.search(r"\bTHEOREM\s+(?:I|II|III|IV|V|VI|VII|VIII|IX|X)\b", text_content, re.IGNORECASE))
                self.assertTrue(text_content.strip(), "figure needs a descriptive title and mathematical labels")
                for token in required_content[figure.name]:
                    self.assertIn(token, text_content, f"missing theorem-specific label: {token}")


    def test_reference_entries_do_not_repeat_the_same_doi(self):
        sources = [
            ROOT / "manuscripts" / f"Theorem-{roman}" / f"Manuscript_Theorem_{roman}.text"
            for roman in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
        ]
        sources.extend((
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Master_Manuscript_All_Ten_Theorems.text",
            ROOT / "manuscripts" / "Vancouver Style Thesis Paper" /
            "Thesis" / "Thesis_Paper.text",
        ))
        for source in sources:
            for line_number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
                dois = re.findall(r"\bDOI:\s*(10\.\S+)", line)
                self.assertEqual(
                    len(dois), len(set(dois)),
                    f"{source}:{line_number} repeats a DOI in one reference entry",
                )

    def test_master_contains_all_ten_chapter_reference_entries(self):
        master_path = ROOT / "manuscripts" / "Vancouver Style Thesis Paper" / "Master_Manuscript_All_Ten_Theorems.text"
        master = master_path.read_text(encoding="utf-8")
        for roman in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"):
            source_path = ROOT / "manuscripts" / f"Theorem-{roman}" / f"Manuscript_Theorem_{roman}.text"
            source = source_path.read_text(encoding="utf-8")
            entries = re.findall(r"(?m)^\[\d+\].+$", source)
            self.assertTrue(entries, f"Theorem {roman} has no numbered chapter references")
            missing = [entry for entry in entries if entry not in master]
            self.assertEqual(missing, [], f"Theorem {roman} references are missing from the all-ten master")
        theorem_vi = (
            ROOT / "manuscripts" / "Theorem-VI" / "Manuscript_Theorem_VI.text"
        ).read_text(encoding="utf-8")
        # The integrated master has one shared dedication and programme front matter.
        # Require the complete canonical theorem body (from ABSTRACT through END),
        # not a byte-for-byte copy of the standalone paper's repeated front matter.
        body_start = theorem_vi.index("ABSTRACT")
        body_end = theorem_vi.index("END OF THEOREM VI MANUSCRIPT")
        theorem_vi_body = theorem_vi[body_start:body_end].strip()
        self.assertIn(
            theorem_vi_body,
            master,
            "Theorem VI's complete canonical theorem body, not only its summary, must be integrated",
        )

    def test_master_manuscript_contains_all_ten_complete_theorem_chapters(self):
        master_path = ROOT / "manuscripts" / "Vancouver Style Thesis Paper" / "Master_Manuscript_All_Ten_Theorems.text"
        master = master_path.read_text(encoding="utf-8")
        self.assertIn("SABNAM — MASTER MANUSCRIPT (THEOREMS I–X)", master)
        self.assertIn("END OF MASTER MANUSCRIPT — ALL TEN THEOREMS (I–X)", master)
        for numeral, title in [
            ("I", "POINT-OR-SEGMENT SUPPORT-FACE CLASSIFICATION"),
            ("II", "SEGMENT-STRATUM FLOW"),
            ("III", "ENDPOINT-PRESERVING HOMOTOPY"),
            ("IV", "FIXED-ENDPOINT PATH-COMPONENT CLASSIFICATION"),
            ("V", "WEAK HOMOTOPY TYPE"),
            ("VI", "MODE-ITINERARY RIGIDITY"),
            ("VII", "SIMULTANEOUS MULTI-CONTACT IMPACT"),
            ("VIII", "LONG-TIME ENTROPY CRITERION"),
            ("IX", "DENSITY-DEPENDENT INERTIA"),
            ("X", "Scale and Frame Covariance"),
        ]:
            self.assertIn(title, master, f"missing theorem {numeral} chapter")
        master_jobs = [job for job in MODULE.JOBS if "Vancouver Style Thesis Paper" in job[0]]
        self.assertEqual(master_jobs, [
            ("Vancouver Style Thesis Paper/Master_Manuscript_All_Ten_Theorems.text",
             "Vancouver Style Thesis Paper/Master_Manuscript_All_Ten_Theorems.pdf"),
            ("Vancouver Style Thesis Paper/Thesis/Thesis_Paper.text",
             "Vancouver Style Thesis Paper/Thesis/Thesis_Paper.pdf"),
        ])

if __name__ == "__main__":
    unittest.main()
