#!/usr/bin/env python3
"""Build the six canonical SABNAM manuscripts with Pandoc + XeLaTeX.

The .text files remain the authoritative source. This script changes only the
presentation layer and does not rewrite mathematical source content.
"""
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
JOBS = [
    ("Theorem-I/Manuscript_Theorem_I.text", "Theorem-I/Manuscript_Theorem_I.pdf"),
    ("Theorem-II/Manuscript_Theorem_II.text", "Theorem-II/Manuscript_Theorem_II.pdf"),
    ("Theorem-III/Manuscript_Theorem_III.text", "Theorem-III/Manuscript_Theorem_III.pdf"),
    ("Theorem-IV/Manuscript_Theorem_IV.text", "Theorem-IV/Manuscript_Theorem_IV.pdf"),
    ("Theorem-V/Manuscript_Theorem_V.text", "Theorem-V/Manuscript_Theorem_V.pdf"),
    ("MASTER-MANUSCRIPT/Master_Manuscript_All_Five_Theorems.text",
     "MASTER-MANUSCRIPT/Master_Manuscript_All_Five_Theorems.pdf"),
]


def legacy_formula_to_tex(line: str) -> str:
    """Convert a conservative subset of naked ASCII formula lines to TeX.

    Only short, equation-shaped standalone lines are touched. Prose, source
    files, code fences, and already-delimited math are preserved verbatim.
    This is a presentation adapter, not a mathematical normalization pass.
    """
    s = line.strip()
    if not s or len(s) > 220 or s.startswith(("$", r"\\(", r"\\[", "```")):
        return line
    if s.endswith(":") or s.startswith(("#", "- ", "* ", "> ")):
        return line
    equation_start = re.match(
        r"^(?:[A-Za-z\\][A-Za-z0-9_{}\\]*(?:\\([^)]*\\))?|\\|\\|[^|]+\\|\\|)
        r"\\s*(?:=|>=|<=|!=|\\\\in|\\\\subset|\\\\cong)", s
    )
    coordinate_equation = re.match(r"^[A-Za-z0-9_{}()\\.,+*/ -]+(?:=|>=|<=)[A-Za-z0-9_{}()\\.,+*/ -]+[,.;]?$", s)
    if not (equation_start or coordinate_equation):
        return line

    tex = s
    tex = re.sub(r"sqrt\\(([^()]*)\\)", r"\\\\sqrt{\\1}", tex)
    replacements = [
        (r"\\bR\\^3\\b", r"\\mathbb{R}^3"),
        (r"\\bS\\^2\\b", r"\\mathbb{S}^2"),
        (r"\\brho_([0-9]+)\\b", r"\\rho_{\\1}"),
        (r"\\bDelta\\b", r"\\Delta"), (r"\\bSigma\\b", r"\\Sigma"),
        (r"\\btheta\\b", r"\\theta"), (r"\\balpha\\b", r"\\alpha"),
        (r"\\bbeta\\b", r"\\beta"), (r"\\bgamma\\b", r"\\gamma"),
        (r"\\bomega\\b", r"\\omega"), (r"\\blambda\\b", r"\\lambda"),
        (r"\\bepsilon\\b", r"\\epsilon"), (r"\\bpi\\b", r"\\pi"),
        (r"\\bintegral\\b", r"\\int"), (r"\\bsum\\b", r"\\sum"),
        (r"\\bunion\\b", r"\\cup"), (r"\\bintersect\\b", r"\\cap"),
        (r"\\bconv\\b", r"\\operatorname{conv}"),
        (r"\\bdot\\b", r"\\cdot"), (r"\\bcross\\b", r"\\times"),
        (r"\\bin\\b", r"\\in"), (r"\\bneq\\b", r"\\ne"),
        (r">=", r"\\ge"), (r"<=", r"\\le"), (r"!=", r"\\ne"),
        (r"\\|\\|([^|]+)\\|\\|", r"\\\\lVert \\1 \\\\rVert"),
    ]
    for pattern, replacement in replacements:
        tex = re.sub(pattern, replacement, tex)
    return r"\\[" + tex + r"\\]"


def typeset_legacy_ascii_math(body: str) -> str:
    """Apply the conservative line-level adapter to legacy manuscript text."""
    return "\\n".join(legacy_formula_to_tex(line) for line in body.splitlines())

def make_markdown(source: str) -> str:
    lines = source.splitlines()
    if len(lines) < 2:
        raise ValueError("Manuscript must contain a title and subtitle line")
    title = lines[0].replace('"', '\\"')
    subtitle = lines[1].replace('"', '\\"')
    body = typeset_legacy_ascii_math("\n".join(lines[2:]))
    # YAML metadata is generated only in a temporary build file; source stays untouched.
    metadata = (
        "---\n"
        f'title: "{title}"\n'
        f'subtitle: "{subtitle}"\n'
        'author: "Md Safarujjaman"\n'
        'date: "9 December 2026"\n'
        'lang: en\n'
        'documentclass: book\n'
        'classoption: [oneside, openany]\n'
        'geometry: margin=25mm\n'
        'fontsize: 10.5pt\n'
        'mainfont: "Latin Modern Roman"\n'
        'mathfont: "Latin Modern Math"\n'
        'colorlinks: true\n'
        'linkcolor: black\n'
        'urlcolor: blue\n'
        '---\n\n'
    )
    return metadata + body + "\n"


def main() -> None:
    for source_rel, output_rel in JOBS:
        source = ROOT / "manuscripts" / source_rel
        output = ROOT / "manuscripts" / output_rel
        if not source.is_file():
            raise FileNotFoundError(source)
        content = source.read_text(encoding="utf-8")
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".md", encoding="utf-8", delete=False
        ) as tmp:
            tmp.write(make_markdown(content))
            temp_path = Path(tmp.name)
        try:
            command = [
                "pandoc", str(temp_path),
                "--from=markdown+raw_tex+tex_math_dollars",
                "--pdf-engine=xelatex",
                "--toc",
                "--number-sections",
                "--standalone",
                "--output", str(output),
            ]
            subprocess.run(command, check=True, cwd=ROOT)
        finally:
            temp_path.unlink(missing_ok=True)
        if not output.is_file() or output.stat().st_size < 5000:
            raise RuntimeError(f"PDF build failed or output is unexpectedly small: {output}")
        print(f"Typeset {source_rel} -> {output_rel} ({output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
