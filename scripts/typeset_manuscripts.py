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


def make_markdown(source: str) -> str:
    lines = source.splitlines()
    if len(lines) < 2:
        raise ValueError("Manuscript must contain a title and subtitle line")
    title = lines[0].replace('"', '\\"')
    subtitle = lines[1].replace('"', '\\"')
    body = "\n".join(lines[2:])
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
