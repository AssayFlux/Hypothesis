#!/usr/bin/env python3
"""Build ten individual theorem manuscripts and the all-ten-theorem master with Pandoc + XeLaTeX."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PANDOC_FROM = "markdown+raw_tex+tex_math_dollars+tex_math_single_backslash"
VANCOUVER_PAPERS = [
    ("Theorem-I/Manuscript_Theorem_I.text", "Theorem_I_Vancouver_Paper.pdf"),
    ("Theorem-II/Manuscript_Theorem_II.text", "Theorem_II_Vancouver_Paper.pdf"),
    ("Theorem-III/Manuscript_Theorem_III.text", "Theorem_III_Vancouver_Paper.pdf"),
    ("Theorem-IV/Manuscript_Theorem_IV.text", "Theorem_IV_Vancouver_Paper.pdf"),
    ("Theorem-V/Manuscript_Theorem_V.text", "Theorem_V_Vancouver_Paper.pdf"),
    ("Theorem-VI/Manuscript_Theorem_VI.text", "Theorem_VI_Vancouver_Paper.pdf"),
    ("Theorem-VII/Manuscript_Theorem_VII.text", "Theorem_VII_Vancouver_Paper.pdf"),
    ("Theorem-VIII/Manuscript_Theorem_VIII.text", "Theorem_VIII_Vancouver_Paper.pdf"),
    ("Theorem-IX/Manuscript_Theorem_IX.text", "Theorem_IX_Vancouver_Paper.pdf"),
    ("Theorem-X/Manuscript_Theorem_X.text", "Theorem_X_Vancouver_Paper.pdf"),
]

JOBS = [
    ("Theorem-I/Manuscript_Theorem_I.text", "Theorem-I/Manuscript_Theorem_I.pdf"),
    ("Theorem-II/Manuscript_Theorem_II.text", "Theorem-II/Manuscript_Theorem_II.pdf"),
    ("Theorem-III/Manuscript_Theorem_III.text", "Theorem-III/Manuscript_Theorem_III.pdf"),
    ("Theorem-IV/Manuscript_Theorem_IV.text", "Theorem-IV/Manuscript_Theorem_IV.pdf"),
    ("Theorem-V/Manuscript_Theorem_V.text", "Theorem-V/Manuscript_Theorem_V.pdf"),
    ("Theorem-VI/Manuscript_Theorem_VI.text", "Theorem-VI/Manuscript_Theorem_VI.pdf"),
    ("Theorem-VII/Manuscript_Theorem_VII.text", "Theorem-VII/Manuscript_Theorem_VII.pdf"),
    ("Theorem-VIII/Manuscript_Theorem_VIII.text", "Theorem-VIII/Manuscript_Theorem_VIII.pdf"),
    ("Theorem-IX/Manuscript_Theorem_IX.text", "Theorem-IX/Manuscript_Theorem_IX.pdf"),
    ("Theorem-X/Manuscript_Theorem_X.text", "Theorem-X/Manuscript_Theorem_X.pdf"),
    ("MASTER-MANUSCRIPT/Master_Manuscript_All_Ten_Theorems.text",
     "MASTER-MANUSCRIPT/Master_Manuscript_All_Ten_Theorems.pdf"),
    ("Vancouver Style Thesis Paper/Thesis_Paper.text",
     "Vancouver Style Thesis Paper/Thesis_Paper.pdf"),
]


def legacy_formula_to_tex(line: str) -> str:
    """Typeset only short, unambiguously equation-shaped standalone lines."""
    s = line.strip()
    if not s or len(s) > 220 or s.startswith(("$", r"\(", r"\[")):
        return line
    if s.endswith(":") or s.startswith(("#", "- ", "* ", "> ")):
        return line
    prose_markers = re.compile(
        r"\b(?:and|or|where|respectively|each|the|are|then|which|that|for|with|if|when|on|of|to|from|by|as|is|it|we|let|both|this|these|there|such)\b",
        re.IGNORECASE,
    )
    if prose_markers.search(s):
        return line
    equation_start = re.match(
        r"^(?:[A-Za-z\\][A-Za-z0-9_{}\\]*(?:\([^)]*\))?|\|\|[^|]+\|\|)"
        r"\s*(?:=|>=|<=|!=|\bneq\b|\bin\b|\bsubset\b|\bcong\b|\\in|\\subset|\\cong)", s
    )
    coordinate_equation = re.match(
        r"^(?:[A-Za-z](?:_[A-Za-z0-9]+|\^[A-Za-z0-9]+)?|[A-Za-z]+_[A-Za-z0-9]+)"
        r"(?:\([^)]*\))?\s*(?:=|>=|<=|!=|[+*/-].*(?:=|>=|<=|!=)).+$",
        s,
    )
    if not (equation_start or coordinate_equation):
        return line
    tex = re.sub(r"sqrt\(([^()]*)\)", lambda m: r"\sqrt{" + m.group(1) + "}", s)
    tex = re.sub(
        r"\b(pi|rho|theta|omega|alpha|beta|gamma|lambda|epsilon|Delta|Sigma|sum|min)_([A-Za-z0-9]+)\b",
        lambda m: chr(92) + m.group(1) + "_{" + m.group(2) + "}",
        tex,
    )
    replacements = [
        (r"\bR\^3\b", r"\mathbb{R}^3"), (r"\bS\^2\b", r"\mathbb{S}^2"),
        (r"\bDelta\b", r"\Delta{}"), (r"\bSigma\b", r"\Sigma{}"),
        (r"\btheta\b", r"\theta{}"), (r"\balpha\b", r"\alpha{}"),
        (r"\bbeta\b", r"\beta{}"), (r"\bgamma\b", r"\gamma{}"),
        (r"\bomega\b", r"\omega{}"), (r"\blambda\b", r"\lambda{}"),
        (r"\bepsilon\b", r"\epsilon{}"), (r"\bpi\b", r"\pi{}"),
        (r"\bintegral\b", r"\int{}"), (r"\bsum\b", r"\sum{}"), (r"\bmin\b", r"\min{}"),
        (r"\bunion\b", r"\cup{}"), (r"\bintersect\b", r"\cap{}"),
        (r"\bconv\b", r"\operatorname{conv}"), (r"\bdot\b", r"\cdot{}"),
        (r"\bcross\b", r"\times{}"), (r"\bin\b", r"\in{}"),
        (r"\bneq\b", r"\ne{}"), (r">=", r"\ge{}"), (r"<=", r"\le{}"), (r"≤", r"\leq{}"), (r"≥", r"\geq{}"),
        (r"!=", r"\ne{}"),
    ]
    for pattern, replacement in replacements:
        tex = re.sub(pattern, lambda _m, value=replacement: value, tex)
    tex = re.sub(r"\brho_([0-9]+)\b", lambda m: r"\rho_{" + m.group(1) + "}", tex)
    tex = re.sub(r"\|\|([^|]+)\|\|", lambda m: r"\lVert " + m.group(1) + r" \rVert", tex)
    return "$$\n" + tex + "\n$$"


def legacy_multiline_set_to_tex(lines: list[str], start: int):
    """Convert a two-or-more-line legacy set definition as one display equation."""
    first = lines[start].strip()
    if not re.match(r"^[A-Za-z][A-Za-z0-9_]*\s*=\s*\{.*:\s*$", first):
        return None
    if start + 1 >= len(lines) or not lines[start + 1].startswith((" ", "\t")):
        return None

    parts = [first]
    index = start + 1
    while index < len(lines) and lines[index].startswith((" ", "\t")):
        part = lines[index].strip()
        parts.append(part)
        index += 1
        if part.rstrip(",").endswith("}"):
            break
    if not parts[-1].rstrip(",").endswith("}"):
        return None

    formula = " ".join(parts)
    formula = formula.replace("{", r"\left\{", 1)
    closing = formula.rfind("}")
    formula = formula[:closing] + r"\right\}" + formula[closing + 1:]
    formula = re.sub(r"\bR\^3\b", lambda _m: r"\mathbb{R}^3", formula)
    formula = re.sub(r"\bin\b", lambda _m: r"\in{}", formula)
    dollars = chr(36) * 2
    return dollars + "\n" + formula + "\n" + dollars, index


def legacy_inline_expression_to_tex(expression: str) -> str:
    """Convert a recognized legacy inline expression to semantic TeX."""
    tex = re.sub(
        r"sqrt\(([^()]*)\)",
        lambda m: r"\sqrt{" + m.group(1) + "}",
        expression,
    )
    replacements = [
        (r"\bR\^3\b", r"\mathbb{R}^3"),
        (r"\bS\^2\b", r"\mathbb{S}^2"),
        (r"\bDelta\b", r"\Delta{}"),
        (r"\bSigma\b", r"\Sigma{}"),
        (r"\btheta\b", r"\theta{}"),
        (r"\balpha\b", r"\alpha{}"),
        (r"\bbeta\b", r"\beta{}"),
        (r"\bgamma\b", r"\gamma{}"),
        (r"\bomega\b", r"\omega{}"),
        (r"\blambda\b", r"\lambda{}"),
        (r"\bepsilon\b", r"\epsilon{}"),
        (r"\bpi\b", r"\pi{}"),
        (r"\bsum\b", r"\sum{}"),
        (r"\bmin\b", r"\min{}"),
        (r"≤", r"\leq{}"),
        (r"≥", r"\geq{}"),
        (r"\bin\b", r"\in{}"),
        (r"\bneq\b", r"\ne{}"),
        (r"\bunion\b", r"\cup{}"),
        (r"\bintersect\b", r"\cap{}"),
        (r"\bconv\b", r"\operatorname{conv}"),
        (r"\bdot\b", r"\cdot{}"),
        (r"\bcross\b", r"\times{}"),
        (r">=", r"\ge{}"),
        (r"<=", r"\le{}"),
        (r"!=", r"\ne{}"),
    ]
    for pattern, replacement in replacements:
        tex = re.sub(pattern, lambda _m, value=replacement: value, tex)
    tex = re.sub(
        r"\b(pi|rho|theta|omega|alpha|beta|gamma|lambda|epsilon|Delta|Sigma|sum|min)_([A-Za-z0-9]+)\b",
        lambda m: chr(92) + m.group(1) + "_{" + m.group(2) + "}",
        tex,
    )
    tex = re.sub(r"\bSO\(", lambda _m: r"\mathrm{SO}(", tex)
    tex = re.sub(r"\bSE\(", lambda _m: r"\mathrm{SE}(", tex)
    tex = re.sub(
        r"\|\|([^|]+)\|\|",
        lambda m: r"\lVert " + m.group(1) + r" \rVert",
        tex,
    )
    return chr(92) + "(" + tex + chr(92) + ")"


def legacy_inline_math(line: str) -> str:
    """Typeset conservative legacy math fragments embedded in prose."""
    if not line.strip() or any(token in line for token in (r"\(", r"\)", r"\[", r"\]", "$")):
        return line

    tick = chr(96)
    protected = (
        r"\[[^\]]+\]\([^)]+\)"
        r"|(?<![A-Za-z0-9_])[A-Za-z0-9_./-]+\.(?:md|pdf|text)(?![A-Za-z0-9_])"
    )
    protected_segment = r"(" + tick + r"[^" + tick + r"]*" + tick + r"|" + protected + r")"
    parts = re.split(protected_segment, line)
    atom = (
        r"(?:[A-Za-z](?:_[A-Za-z0-9]+|\^[A-Za-z0-9]+)?(?:\([^()]*\))?"
        r"|(?:rho|theta|omega|alpha|beta|gamma|lambda|epsilon|pi|Delta|Sigma|sum|min)_[A-Za-z0-9]+"
        r"|(?:SO|SE|sqrt|conv|min)\([^()]*\)"
        r"|(?:theta|omega|alpha|beta|gamma|Delta|Sigma|lambda|epsilon|pi|rho)"
        r"|[0-9]+(?:/[0-9]+)?|\([^()]*\)|\|\|[^|]+\|\|)"
    )
    relation = re.compile(
        rf"(?<![A-Za-z0-9\\]){atom}"
        rf"(?:(?:\s*(?:>=|<=|!=|≤|≥|=|>|<|neq|in|union|cong|subset|[+*/-])\s*|\s+){atom})+"
        rf"(?![A-Za-z0-9])"
    )
    special_atom = re.compile(
        r"(?<![A-Za-z0-9\\])(?:"
        r"[A-Za-z](?:_[A-Za-z0-9]+|\^[A-Za-z0-9]+)(?:\([^()]*\))?|(?:rho|theta|omega|alpha|beta|gamma|lambda|epsilon|pi|Delta|Sigma|sum|min)_[A-Za-z0-9]+"
        r"|(?:SO|SE|sqrt|conv)\([^()]*\)"
        r"|(?:theta|omega|alpha|beta|gamma|Delta|Sigma|lambda|epsilon|pi|rho)"
        r"|\|\|[^|]+\|\|"
        r")(?![A-Za-z0-9])"
    )
    tuple_atom = re.compile(
        r"(?<![A-Za-z0-9\\])\((?:[^()]|\([^()]*\))*\)(?![A-Za-z0-9])"
    )
    sqrt_product = re.compile(
        r"(?<![A-Za-z0-9\\])sqrt\([^()]*\)\s+[A-Za-z](?:_[A-Za-z0-9]+)?"
    )

    rendered_parts = []
    for part in parts:
        if re.fullmatch(protected_segment, part):
            rendered_parts.append(part)
            continue
        candidates = []
        for match in tuple_atom.finditer(part):
            expression = match.group(0)
            if re.search(r"(?:pi|sqrt|_[A-Za-z0-9]+|\^[A-Za-z0-9]+|[=+*/])", expression):
                candidates.append((
                    match.start(), match.end(),
                    legacy_inline_expression_to_tex(expression),
                ))
        for match in relation.finditer(part):
            expression = match.group(0)
            if not re.search(r"[_^0-9()≤≥=<>]", expression):
                continue
            allowed_words = {
                "in", "union", "neq", "cong", "subset", "sqrt", "SO", "SE",
                "conv", "dot", "cross", "integral", "sum", "min",
                "rho", "theta", "omega", "alpha", "beta", "gamma",
                "lambda", "epsilon", "pi", "Delta", "Sigma",
            }
            words = re.findall(r"[A-Za-z]+", expression)
            if any(len(word) > 1 and word not in allowed_words for word in words):
                continue
            if re.search(r"\s+in\s+", expression):
                left = re.split(r"\s+in\s+", expression)[0].strip()
                if len(left) > 2 and not re.search(r"[_^0-9()]", left):
                    continue
            if not any(match.start() < end and match.end() > start
                       for start, end, _ in candidates):
                candidates.append((
                    match.start(), match.end(),
                    legacy_inline_expression_to_tex(expression),
                ))
        for pattern in (sqrt_product, special_atom):
            for match in pattern.finditer(part):
                if not any(match.start() < end and match.end() > start
                           for start, end, _ in candidates):
                    candidates.append((
                        match.start(), match.end(),
                        legacy_inline_expression_to_tex(match.group(0)),
                    ))
        candidates.sort(key=lambda item: item[0])
        cursor = 0
        output = []
        for start, end, replacement in candidates:
            if start < cursor:
                continue
            output.append(part[cursor:start])
            output.append(replacement)
            cursor = end
        output.append(part[cursor:])
        rendered_parts.append("".join(output))
    return "".join(rendered_parts)


def typeset_legacy_ascii_math(body: str) -> str:
    """Convert selected naked equations while preserving code and existing math."""
    output = []
    lines = body.splitlines()
    index = 0
    in_fence = False
    in_math_environment = False
    in_display_math = False
    dollars = chr(36) * 2
    fence = chr(96) * 3

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if stripped.startswith(fence) or stripped.startswith("~~~"):
            in_fence = not in_fence
            output.append(line)
            index += 1
            continue
        if in_fence:
            output.append(line)
            index += 1
            continue

        if in_display_math:
            output.append(line)
            if stripped.endswith(dollars) or stripped.endswith(chr(92) + "]"):
                in_display_math = False
            index += 1
            continue
        if stripped.startswith(dollars) or stripped.startswith(chr(92) + "["):
            if stripped.startswith(dollars):
                in_display_math = not stripped.endswith(dollars) or stripped == dollars
            else:
                opener = chr(92) + "["
                closer = chr(92) + "]"
                in_display_math = not stripped.endswith(closer) or stripped == opener
            output.append(line)
            index += 1
            continue

        begin_environment = re.search(
            r"\\begin\s*\{(?:equation|align|aligned|gather|multline|split|cases|matrix|pmatrix|bmatrix)\*?\}",
            line,
        )
        end_environment = re.search(
            r"\\end\s*\{(?:equation|align|aligned|gather|multline|split|cases|matrix|pmatrix|bmatrix)\*?\}",
            line,
        )
        if begin_environment:
            output.append(line)
            in_math_environment = end_environment is None
            index += 1
            continue
        if in_math_environment:
            output.append(line)
            if end_environment:
                in_math_environment = False
            index += 1
            continue

        set_block = legacy_multiline_set_to_tex(lines, index)
        if set_block:
            rendered, next_index = set_block
            output.append(rendered)
            index = next_index
            continue

        converted = legacy_formula_to_tex(line)
        if converted == line:
            converted = legacy_inline_math(line)
        output.append(converted)
        index += 1

    return "\n".join(output)


def markdownize_headings(body: str, chapter_document: bool = False) -> str:
    """Promote plainly numbered manuscript section titles outside code fences."""
    output = []
    in_fence = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("~~~") or stripped.startswith(chr(96) * 3):
            in_fence = not in_fence
            output.append(line)
            continue
        if in_fence:
            output.append(line)
            continue
        if not stripped or stripped.startswith("#"):
            output.append(line)
            continue
        if re.match(r"^(?:PART [IVX]+ —|THEOREM [IVX]+ —|APPENDIX [A-Z] —)", stripped, re.IGNORECASE):
            output.append(("## " if chapter_document else "# ") + stripped)
            continue
        if stripped in {"ABSTRACT", "KEYWORDS", "REFERENCES"}:
            output.append("## " + stripped)
            continue
        match = re.match(r"^(\d+(?:\.\d+)*\.?)\s+(.+)$", stripped)
        if match:
            number, heading = match.groups()
            depth = len(re.findall(r"\d+", number))
            is_heading = (
                len(heading) <= 110
                and not heading.endswith((".", ":", ";", "!", "?"))
                and not re.search(r"\\", heading)
                and (heading.isupper() or depth > 1)
            )
            if is_heading:
                output.append("#" * min(4, depth + 1) + " " + stripped)
                continue
        output.append(line)
    return "\n".join(output)


def wrap_repository_path_bullets(body: str) -> str:
    """Add TeX line-break opportunities to repository paths in prose and inline code."""
    pattern = re.compile(
        r"(?<![A-Za-z0-9_./-])((?:\.github|theorem|research|mathematics|paper|tests|manuscripts|scripts)/"
        r"[A-Za-z0-9_./-]+\.(?:md|text|py|svg|pdf|yml|bib|json))"
        r"(?![A-Za-z0-9_./-])"
    )
    inline_code = re.compile(chr(96) + r"[^" + chr(96) + r"]*" + chr(96))
    links = re.compile(r"!?\[[^\]]*\]\([^)]+\)")
    protected = re.compile(inline_code.pattern + "|" + links.pattern)
    output = []
    in_fence = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith(("~~~", chr(96) * 3)):
            in_fence = not in_fence
            output.append(line)
            continue
        if in_fence:
            output.append(line)
            continue
        rendered = []
        cursor = 0
        for match in protected.finditer(line):
            rendered.append(pattern.sub(
                lambda item: r"\path{" + item.group(1) + "}",
                line[cursor:match.start()],
            ))
            token = match.group(0)
            if inline_code.fullmatch(token):
                inner = token[1:-1]
                path_match = pattern.fullmatch(inner)
                rendered.append(
                    r"\path{" + path_match.group(1) + "}" if path_match else token
                )
            else:
                rendered.append(token)
            cursor = match.end()
        rendered.append(pattern.sub(
            lambda item: r"\path{" + item.group(1) + "}",
            line[cursor:],
        ))
        output.append("".join(rendered))
    return "\n".join(output)


def shorten_bare_urls(body: str) -> str:
    """Render bare source URLs as compact clickable labels to prevent line overflow."""
    output = []
    in_fence = False
    url_pattern = re.compile(r"(?<!\]\()(https?://[^\s<>()]+)")
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("~~~") or stripped.startswith(chr(96) * 3):
            in_fence = not in_fence
            output.append(line)
            continue
        if in_fence:
            output.append(line)
            continue

        def label_url(match: re.Match[str]) -> str:
            url = match.group(1)
            suffix = ""
            while url and url[-1] in ".,;:":
                suffix = url[-1] + suffix
                url = url[:-1]
            if "doi.org/" in url:
                label = "DOI"
            elif "arxiv.org/" in url:
                label = "arXiv"
            elif url.lower().endswith(".pdf"):
                label = "PDF"
            else:
                label = "source"
            return f"[{label}]({url}){suffix}"

        output.append(url_pattern.sub(label_url, line))
    return "\n".join(output)


def make_markdown(source: str, include_lists: bool = False) -> str:
    lines = source.splitlines()
    if len(lines) < 2:
        raise ValueError("Manuscript must contain a title and subtitle line")
    title = lines[0].replace('"', '\\"')
    subtitle = lines[1].replace('"', '\\"')
    author = "Md Safarujjaman"
    date = "9 December 2026"
    orcid = ""
    body_lines = []
    for line in lines[2:]:
        if line.startswith("Author:"):
            author = line.split(":", 1)[1].strip()
        elif line.startswith("ORCID:"):
            orcid = line.split(":", 1)[1].strip().rstrip("/")
        elif line.startswith("Date:"):
            date = line.split(":", 1)[1].strip()
        else:
            body_lines.append(line)
    if orcid:
        author = f"{author} (ORCID: {orcid.rsplit('/', 1)[-1]})"
    author = author.replace('"', '\\"')
    date = date.replace('"', '\\"')
    body = typeset_legacy_ascii_math("\n".join(body_lines))
    body = markdownize_headings(body, chapter_document=include_lists)
    body = wrap_repository_path_bullets(body)
    body = shorten_bare_urls(body)
    front_matter_lists = "toc: true\ntoc-depth: 2\nlof: true\n" if include_lists else ""
    metadata = (
        "---\n"
        f'title: "{title}"\n'
        f'subtitle: "{subtitle}"\n'
        f'author: "{author}"\n'
        f'date: "{date}"\n'
        'lang: en\n'
        'documentclass: book\n'
        'classoption: [oneside, openany]\n'
        'geometry: margin=25mm\n'
        'fontsize: 11pt\n'
        'papersize: a4\n'
        'header-includes:\n'
        "  - '\\usepackage{needspace}'\n"
        "  - '\\usepackage{xurl}'\n"
        "  - '\\usepackage{listings}'\n"
        "  - '\\lstset{breaklines=true,breakatwhitespace=false,columns=fullflexible,basicstyle=\\ttfamily\\small}'\n"
        "  - '\\usepackage{fancyhdr}'\n"
        "  - '\\pagestyle{fancy}'\n"
        "  - '\\fancyhf{}'\n"
        "  - '\\fancyhead[L]{\\footnotesize SABNAM}'\n"
        "  - '\\fancyhead[R]{\\footnotesize\\thepage}'\n"
        "  - '\\renewcommand{\\headrulewidth}{0pt}'\n"
        "  - '\\fancypagestyle{plain}{\\fancyhf{}\\fancyhead[L]{\\footnotesize SABNAM}\\fancyhead[R]{\\footnotesize\\thepage}}'\n"
        "  - '\\usepackage{etoolbox}'\n"
        "  - '\\pretocmd{\\chapter}{\\Needspace{8\\baselineskip}}{}{}'\n"
        "  - '\\pretocmd{\\section}{\\Needspace{6\\baselineskip}}{}{}'\n"
        "  - '\\pretocmd{\\subsection}{\\Needspace{4\\baselineskip}}{}{}'\n"
        "  - '\\pretocmd{\\subsubsection}{\\Needspace{3\\baselineskip}}{}{}'\n"
        f'{front_matter_lists}'
        'mainfont: "lmroman10-regular"\n'
        'mainfontoptions:\n'
        '  - "Path=/usr/share/texmf/fonts/opentype/public/lm/"\n'
        '  - "Extension=.otf"\n'
        '  - "BoldFont=lmroman10-bold"\n'
        '  - "ItalicFont=lmroman10-italic"\n'
        '  - "BoldItalicFont=lmroman10-bolditalic"\n'
        'mathfont: "latinmodern-math"\n'
        'mathfontoptions:\n'
        '  - "Path=/usr/share/texmf/fonts/opentype/public/lm-math/"\n'
        '  - "Extension=.otf"\n'
        'colorlinks: true\n'
        'linkcolor: black\n'
        'urlcolor: blue\n'
        '---\n\n'
    )
    return metadata + body + "\n"


def make_vancouver_paper_markdown(source: str) -> str:
    """Render one theorem as a standalone A4 Vancouver-numbered research paper."""
    rendered = make_markdown(source, include_lists=False)
    rendered = rendered.replace('documentclass: book', 'documentclass: article', 1)
    rendered = rendered.replace('classoption: [oneside, openany]\n', '', 1)
    return rendered


def prepare_figure_pdfs() -> None:
    """Convert canonical SVG figures to vector PDFs before Pandoc includes them."""
    figure_dir = ROOT / "manuscripts" / "figures"
    for svg in sorted(figure_dir.glob("*.svg")):
        target = svg.with_suffix(".pdf")
        subprocess.run(
            ["rsvg-convert", "-f", "pdf", "-o", str(target), str(svg)],
            check=True,
        )
        if not target.is_file() or target.stat().st_size < 1000:
            raise RuntimeError(f"SVG conversion failed: {svg}")


def main() -> None:
    if shutil.which("rsvg-convert") is None:
        raise RuntimeError("rsvg-convert is required (install librsvg2-bin)")
    prepare_figure_pdfs()
    for source_rel, output_rel in JOBS:
        source = ROOT / "manuscripts" / source_rel
        output = ROOT / "manuscripts" / output_rel
        if not source.is_file():
            raise FileNotFoundError(source)
        content = source.read_text(encoding="utf-8")
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", encoding="utf-8", delete=False, dir=source.parent) as tmp:
            tmp.write(make_markdown(
                re.sub(r"\.svg\)", ".pdf)", content),
                include_lists=source_rel.startswith("Vancouver Style Thesis Paper/"),
            ))
            temp_path = Path(tmp.name)
        try:
            command = [
                "pandoc", str(temp_path),
                f"--from={PANDOC_FROM}",
                "--pdf-engine=xelatex", "--listings", "--toc",
                "--standalone", "--output", str(output),
            ]
            subprocess.run(command, check=True, cwd=source.parent)
        finally:
            temp_path.unlink(missing_ok=True)
        if not output.is_file() or output.stat().st_size < 5000:
            raise RuntimeError(f"PDF build failed or output is unexpectedly small: {output}")
        print(f"Typeset {source_rel} -> {output_rel} ({output.stat().st_size:,} bytes)")

    # Produce a second, separately filed Vancouver-numbered article edition for
    # each theorem. The canonical theorem source remains the single source of truth.
    paper_dir = ROOT / "manuscripts" / "Vancouver Style Thesis Paper" / "Theorem Papers"
    paper_dir.mkdir(parents=True, exist_ok=True)
    for source_rel, filename in VANCOUVER_PAPERS:
        source = ROOT / "manuscripts" / source_rel
        output = paper_dir / filename
        content = source.read_text(encoding="utf-8")
        rendered = make_vancouver_paper_markdown(
            re.sub(r"\.svg\)", ".pdf)", content)
        ).replace("../figures/", "../../figures/")
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", encoding="utf-8",
                                         delete=False, dir=paper_dir) as tmp:
            tmp.write(rendered)
            temp_path = Path(tmp.name)
        try:
            command = [
                "pandoc", str(temp_path),
                f"--from={PANDOC_FROM}",
                "--pdf-engine=xelatex", "--listings",
                "--standalone", "--output", str(output),
            ]
            subprocess.run(command, check=True, cwd=paper_dir)
        finally:
            temp_path.unlink(missing_ok=True)
        if not output.is_file() or output.stat().st_size < 5000:
            raise RuntimeError(f"Vancouver paper build failed: {output}")
        print(f"Typeset standalone Vancouver paper -> {output} ({output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
