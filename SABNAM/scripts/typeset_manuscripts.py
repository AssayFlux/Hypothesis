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
    ("Theorem-I/Manuscript_Theorem_I.text", "Theorem-I/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-II/Manuscript_Theorem_II.text", "Theorem-II/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-III/Manuscript_Theorem_III.text", "Theorem-III/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-IV/Manuscript_Theorem_IV.text", "Theorem-IV/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-V/Manuscript_Theorem_V.text", "Theorem-V/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-VI/Manuscript_Theorem_VI.text", "Theorem-VI/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-VII/Manuscript_Theorem_VII.text", "Theorem-VII/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-VIII/Manuscript_Theorem_VIII.text", "Theorem-VIII/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-IX/Manuscript_Theorem_IX.text", "Theorem-IX/Vancouver_Style_Thesis_Paper.pdf"),
    ("Theorem-X/Manuscript_Theorem_X.text", "Theorem-X/Vancouver_Style_Thesis_Paper.pdf"),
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
    ("Vancouver Style Thesis Paper/Master_Manuscript_All_Ten_Theorems.text",
     "Vancouver Style Thesis Paper/Master_Manuscript_All_Ten_Theorems.pdf"),
    ("Vancouver Style Thesis Paper/Thesis/Thesis_Paper.text",
     "Vancouver Style Thesis Paper/Thesis/Thesis_Paper.pdf"),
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
        r"\s*(?:=|>=|<=|!=|\bneq\b|\bin\b|\bsubset\b|\bcong\b|\\in|\subset|\\cong)", s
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
            words = re.findall(r"[A-Za-z]+", expression)
            allowed_math_words = {
                "SO", "SE", "sqrt", "conv", "min", "rho", "theta", "omega",
                "alpha", "beta", "gamma", "lambda", "epsilon", "pi", "Delta",
                "Sigma", "sum",
            }
            # A slash in ordinary prose such as "brand/trademark" is not a
            # mathematical fraction. Reject natural-language parentheticals
            # before applying the legacy tuple/fraction conversion.
            if any(len(word) > 1 and word not in allowed_math_words for word in words):
                continue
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


DEDICATION_TEXT = """This thesis bears the name SABNAM in grateful dedication to **Sabnam Sultana**. It honours her kind heart, the care she gives so generously, the quiet intelligence and simplicity with which she meets the world, and the artist's sensibility she brings to what she creates. Her vocation as a nurse gives particular meaning to that care: a daily commitment to the well-being and dignity of others. Because SABNAM is also the research programme's name, it will accompany the formulae and proofs in the lasting record of this work—not as a mathematical variable, but as its enduring dedication. May the name remain beside the work as an expression of affection, respect, and gratitude.

This is a personal dedication, not a love letter or a claim of shared authorship. Sabnam Sultana is not represented as an author, mathematical contributor, reviewer, sponsor, institutional affiliate, or endorser. The sole named author, and the person responsible for every mathematical statement, derivation, and claim in this thesis, is Md Safarujjaman."""

THEOREM_KEYWORDS = {
    "I": "Oloid; convex hull; support function; exposed face; support minimizer; tie set; convex geometry.",
    "II": "Oloid; segment contact; no-slip kinematics; tie stratum; elliptic integral; geometric phase; holonomy; SU(2).",
    "III": "Hybrid rolling; no-slip contact; endpoint-preserving homotopy; path space; tie-stopping; relative transversality; oloid.",
    "IV": "Hybrid path space; oloid; no-slip contact; path components; relative orientation parity; tie-stopping; uniform topology.",
    "V": "Oloid; hybrid support-contact; weak homotopy equivalence; endpoint fibration; path space; SO(3); loop space.",
    "VI": "Hybrid systems; Skorokhod J1 topology; mode itinerary; path-space convergence; dwell time; compactness; oloid.",
    "VII": "Rigid-body impact; complementarity; Delassus matrix; Newton restitution; line contact; impulse reduction; energy inequality.",
    "VIII": "Rolling resistance; entropy production; dissipative dynamics; thermal model; coast-down; long-time asymptotics.",
    "IX": "Density distribution; inertia tensor; rigid-body dynamics; Euler top; intermediate-axis instability; Lyapunov stability.",
    "X": "Oloid; hybrid support-contact; scale covariance; frame equivariance; path space; SO(3); SE(3).",
}


def _theorem_roman(title: str) -> str:
    match = re.search(r"THEOREM\s+(I|II|III|IV|V|VI|VII|VIII|IX|X)\b", title, re.IGNORECASE)
    if match:
        return match.group(1).upper()
    match = re.search(r"THEOREM[_ -](I|II|III|IV|V|VI|VII|VIII|IX|X)\b", title, re.IGNORECASE)
    return match.group(1).upper() if match else "I"


def normalize_vancouver_reference_lines(body: str) -> str:
    """Normalize numbered bibliography entries to Vancouver author and journal conventions."""
    author_prefixes = (
        ("H. Dirnböck and H. Stachel,", "Dirnböck H, Stachel H."),
        ("A. S. Kuleshov, M. Hubbard, D. L. Peterson, and G. Gede,", "Kuleshov AS, Hubbard M, Peterson DL, Gede G."),
        ("F. Boarotto and A. Lerario,", "Boarotto F, Lerario A."),
        ("U. Bäsel and H. Dirnböck,", "Bäsel U, Dirnböck H."),
        ("U. Bäsel,", "Bäsel U."),
        ("M. Levi,", "Levi M."),
        ("S. Reza Moghadasi,", "Moghadasi SR."),
        ("D. Qian, Y. Jung, and L. Mahadevan,", "Qian D, Jung Y, Mahadevan L."),
        ("J. Lawson and E. Kizil,", "Lawson J, Kizil E."),
        ("B. Goodwine and J. W. Burdick,", "Goodwine B, Burdick JW."),
        ("P. J. Collins,", "Collins PJ."),
        ("P. Collins,", "Collins P."),
        ("J. M. Davoren and I. Epstein,", "Davoren JM, Epstein I."),
        ("M. Barbero Liñán, J. Cortés, D. Martín de Diego, S. Martínez, and M. C. Muñoz Lecanda,", "Barbero Liñán M, Cortés J, Martín de Diego D, Martínez S, Muñoz Lecanda MC."),
        ("M. Costa-Villegas and L. C. García-Naranjo,", "Costa-Villegas M, García-Naranjo LC."),
        ("S. Smale,", "Smale S."),
        ("A. V. Sarychev,", "Sarychev AV."),
        ("E. Caponio, A. Masiello, and S. Suhr,", "Caponio E, Masiello A, Suhr S."),
        ("A. V. Borisov, I. S. Mamaev, and I. A. Bizyaev,", "Borisov AV, Mamaev IS, Bizyaev IA."),
        ("A. Hatcher,", "Hatcher A."),
        ("M. E. Broucke and A. Arapostathis,", "Broucke ME, Arapostathis A."),
        ("J. M. Davoren,", "Davoren JM."),
        ("J. Kern,", "Kern J."),
        ("N. Freeman and J. M. Swart,", "Freeman N, Swart JM."),
        ("M. Anitescu and F. A. Potra,", "Anitescu M, Potra FA."),
        ("D. E. Stewart and J. C. Trinkle,", "Stewart DE, Trinkle JC."),
        ("C. L. Rao, V. Narayanamurthy and K. R. Y. Simha,", "Rao CL, Narayanamurthy V, Simha KRY."),
        ("W. J. Stronge,", "Stronge WJ."),
        ("B. N. J. Persson,", "Persson BNJ."),
        ("L. G. Andersen, J. K. Larsen, E. S. Fraser, B. Schmidt and J. C. Dyre,", "Andersen LG, Larsen JK, Fraser ES, Schmidt B, Dyre JC."),
        ("J. Hyttinen, R. Österlöf, J. Jerrelind and L. Drugge,", "Hyttinen J, Österlöf R, Jerrelind J, Drugge L."),
        ("M. Nosonovsky,", "Nosonovsky M."),
        ("H. Goldstein, C. Poole and J. Safko,", "Goldstein H, Poole C, Safko J."),
        ("A. Izosimov,", "Izosimov A."),
        ("S. G. Huisman,", "Huisman SG."),
        ("J. M. Lee,", "Lee JM."),
    )
    journal_names = (
        ("Journal for Geometry and Graphics", "J Geom Graph"),
        ("Russian Journal of Nonlinear Dynamics", "Russ J Nonlinear Dyn"),
        ("Communications in Analysis and Geometry", "Commun Anal Geom"),
        ("Archive for Rational Mechanics and Analysis", "Arch Ration Mech Anal"),
        ("Bulletin of the Australian Mathematical Society", "Bull Aust Math Soc"),
        ("Proceedings of the National Academy of Sciences", "Proc Natl Acad Sci U S A"),
        ("Journal of Dynamical and Control Systems", "J Dyn Control Syst"),
        ("IEEE Transactions on Automatic Control", "IEEE Trans Automat Control"),
        ("Transactions of the American Mathematical Society", "Trans Amer Math Soc"),
        ("Soviet Mathematics Doklady", "Sov Math Dokl"),
        ("Doklady Mathematics", "Dokl Math"),
        ("ESAIM: Control, Optimisation and Calculus of Variations", "ESAIM Control Optim Calc Var"),
        ("Systems & Control Letters", "Syst Control Lett"),
        ("The European Physical Journal E", "Eur Phys J E"),
        ("International Journal for Numerical Methods in Engineering", "Int J Numer Methods Eng"),
        ("Journal of Transportation Engineering", "J Transp Eng"),
        ("Mechanics of Time-Dependent Materials", "Mech Time-Depend Mater"),
        ("Mathematics Magazine", "Math Mag"),
        ("Nonlinear Dynamics", "Nonlinear Dyn"),
        ("Nonlinear Analysis: Hybrid Systems", "Nonlinear Anal Hybrid Syst"),
        ("Mathematische Semesterberichte", "Math Semesterber"),
        ("Regular and Chaotic Dynamics", "Regul Chaotic Dyn"),
    )

    output = []
    for line in body.splitlines():
        match = re.match(r"^(\s*\[\d+\]\s+)(.*)$", line)
        if not match:
            output.append(line)
            continue
        prefix, entry = match.groups()
        for old, new in author_prefixes:
            if entry.startswith(old):
                entry = new + " " + entry[len(old):].lstrip()
                break
        entry = re.sub(r"“([^”]+)”[,]?", r"\1.", entry)
        for full_name, abbreviation in journal_names:
            entry = entry.replace("*" + full_name + "*", abbreviation)
            entry = entry.replace(full_name, abbreviation)
        entry = entry.replace("DOI: ", "doi: ")
        entry = entry.replace("doi: https://doi.org/", "doi: ")
        entry = re.sub(
            r",\s*vol\.\s*(\d+),\s*no\.\s*(\d+),\s*(\d{4}),\s*pp\.\s*([\d–-]+)\.",
            lambda m: f". {m.group(3)};{m.group(1)}({m.group(2)}):{m.group(4)}.",
            entry,
        )
        entry = re.sub(
            r",\s*vol\.\s*(\d+),\s*(\d{4}),\s*pp\.\s*([\d–-]+)\.",
            lambda m: f". {m.group(2)};{m.group(1)}:{m.group(3)}.",
            entry,
        )
        entry = re.sub(
            r",\s*vol\.\s*(\d+),\s*(\d{4}),\s*article\s*(\d+)\.",
            lambda m: f". {m.group(2)};{m.group(1)}:{m.group(3)}.",
            entry,
        )
        entry = re.sub(
            r"((?:J Geom Graph|Russ J Nonlinear Dyn|Commun Anal Geom|Arch Ration Mech Anal|Bull Aust Math Soc|Proc Natl Acad Sci U S A|J Dyn Control Syst|IEEE Trans Automat Control|Trans Amer Math Soc|Sov Math Dokl|Dokl Math|ESAIM Control Optim Calc Var|Syst Control Lett|Eur Phys J E|Int J Numer Methods Eng|J Transp Eng|Mech Time-Depend Mater|Math Mag|Nonlinear Dyn|Nonlinear Anal Hybrid Syst|Math Semesterber|Regul Chaotic Dyn))\s+(\d+)(?:\((\d+)\))?\s+\((\d{4})\),\s*([\d–-]+)\.",
            lambda m: f"{m.group(1)}. {m.group(4)};{m.group(2)}{f'({m.group(3)})' if m.group(3) else ''}:{m.group(5)}.",
            entry,
        )
        entry = re.sub(r"(\d+)–(\d+)", r"\1-\2", entry)
        entry = re.sub(r"\s+doi:\s*", " doi: ", entry)
        entry = re.sub(
            r"(doi:\s*)(.*)$",
            lambda m: m.group(1) + m.group(2).replace(r"\(", "").replace(r"\)", ""),
            entry,
        )
        entry = re.sub(r",\s*\.", ".", entry)
        output.append(prefix + entry)
    return "\n".join(output)


def strip_internal_sections_for_publication(body: str) -> str:
    """Keep internal workflow/provenance logs out of the standalone journal article."""
    pattern = re.compile(
        r"(?ims)^\s*(?:\d+\.\s*)?"
        r"(?:VERIFICATION STATUS AND OPEN CHECKS|REPOSITORY RECORDS|"
        r"REPOSITORY PROOF RECORDS|CONTROLLING PROOF RECORDS)\s*\n"
        r".*?(?=^\s*(?:\d+\.\s*)?REFERENCES\s*$|^\s*END OF THEOREM\b|\Z)"
    )
    body = pattern.sub("", body)
    body = re.sub(
        r"(?im)^Bibliographic verification note:.*(?:\n(?!\s*\n).*)*",
        "",
        body,
    )
    return re.sub(r"\n{3,}", "\n\n", body).strip()


def make_markdown(
    source: str,
    include_lists: bool = False,
    include_publication_declarations: bool = False,
) -> str:
    lines = source.splitlines()
    nonempty = [(i, line.strip()) for i, line in enumerate(lines) if line.strip()]
    if not nonempty:
        raise ValueError("Manuscript source is empty")
    title_index, source_title_raw = nonempty[0]
    author = "Md Safarujjaman"
    affiliation = "Independent Researcher, AssayFlux (research brand; not an academic institution or employer)"
    email = "assayflux@gmail.com"
    date = "11 December 2026"
    orcid = "https://orcid.org/0009-0003-0132-332X"
    source_subtitle_raw = ""
    metadata_prefixes = (
        "Author:", "ORCID:", "Affiliation:", "Email:", "Date:", "Status:", "Rights:",
        "Research programme:", "Repository:", "Canonical branch:",
        "Manuscript status:",
    )
    for _, candidate in nonempty[1:]:
        if candidate == "ABSTRACT" or candidate.startswith("#"):
            break
        if candidate.startswith(metadata_prefixes):
            continue
        source_subtitle_raw = candidate
        break
        break

    roman = _theorem_roman(source_title_raw)
    title_display = source_title_raw
    subtitle_display = source_subtitle_raw
    if roman and source_title_raw.startswith("SABNAM — THEOREM") and source_subtitle_raw:
        title_display = source_subtitle_raw
        subtitle_display = f"Theorem {roman}"
    elif roman and re.match(r"^THEOREM\s+[IVX]+\s*[—–-]", source_title_raw):
        title_display = re.sub(r"^THEOREM\s+[IVX]+\s*[—–-]\s*", "", source_title_raw).title()
        minor_words = {"a", "an", "and", "as", "at", "by", "for", "from", "in", "of", "on", "or", "the", "to", "with"}
        title_words = title_display.split()
        for index in range(1, len(title_words)):
            if title_words[index].lower() in minor_words:
                title_words[index] = title_words[index].lower()
        title_display = " ".join(title_words)
        subtitle_display = f"Theorem {roman}"
    title = title_display.replace('"', '\\"')

    # Remove the original title and subtitle lines from the body while retaining
    # the complete theorem statement, derivations, proofs, figures and references.
    body_lines = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        if i == title_index or (source_subtitle_raw and stripped == source_subtitle_raw):
            continue
        if stripped.startswith("Author:"):
            author = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("Affiliation:"):
            affiliation = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("Email:"):
            email = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("ORCID:"):
            orcid = stripped.split(":", 1)[1].strip().rstrip("/")
        elif stripped.startswith("Date:"):
            date = stripped.split(":", 1)[1].strip()
        elif stripped.startswith(metadata_prefixes):
            continue
        else:
            body_lines.append(line)

    body = "\n".join(body_lines).strip()
    body = re.sub(r"(?m)^END OF THEOREM[^\n]*\n?", "", body).strip()
    if include_publication_declarations:
        body = strip_internal_sections_for_publication(body)
    # Normalize legacy inline keyword labels to the same standalone heading.
    body = re.sub(
        r"(?im)^\s*(?:\*\*Keywords:\*\*|Keywords:)\s*(.+?)\s*$",
        r"## KEYWORDS\n\n\1",
        body,
    )
    # Standalone front matter: dedication, existing abstract and keywords.
    if not re.search(r"(?im)^#*\s*DEDICATION\s*$", body):
        body = "# Dedication\n\n## To Sabnam Sultana\n\n" + DEDICATION_TEXT + "\n\n" + body
    if not re.search(r"(?im)^#*\s*KEYWORDS\s*$|^\*\*Keywords:\*\*", body):
        abstract_match = re.search(r"(?im)^#*\s*ABSTRACT\s*$", body)
        if abstract_match:
            after = body[abstract_match.end():]
            para = re.search(r"\n\s*\n", after)
            if para:
                pos = abstract_match.end() + para.start()
                keywords = "\n\n**Keywords:** " + THEOREM_KEYWORDS[roman] + "\n"
                body = body[:pos] + keywords + body[pos:]
            else:
                body += "\n\n**Keywords:** " + THEOREM_KEYWORDS[roman]
    # Standalone journal-article declarations are added independently so that
    # an existing Funding heading cannot accidentally suppress the other statements.
    if include_publication_declarations:
        declaration_sections = (
            ("Acknowledgements",
             "The author gratefully acknowledges his family and close persons for their care, encouragement and support, which helped him develop the capacity and circumstances to undertake this study. This acknowledgement recognises personal support and does not attribute authorship or responsibility for the mathematical results."),
            ("Funding",
             "No external funding was received. The research was conducted using the author's personal funds."),
            ("Author contributions",
             "Md Safarujjaman is the sole author and was responsible for conceptualization, methodology, formal analysis, investigation, writing—original draft, writing—review and editing, visualization and project administration. The author reviewed and approved the final manuscript."),
            ("Ethics approval and consent to participate",
             "Not applicable. This theoretical mathematical work reports no research involving human participants or animals."),
            ("Consent for publication",
             "Not applicable; no participant-level identifiable information is reported."),
            ("Competing interests",
             "The author declares no competing interests."),
            ("Data and code availability",
             "No new empirical dataset is reported. The manuscript sources, theorem-specific figures and deterministic verification tests are maintained in the public AssayFlux/Hypothesis repository under SABNAM. For reproducibility, cite an immutable commit or archived release corresponding to the submitted version. Automated tests are not substitutes for proof or physical validation."),
            ("Corresponding author",
             "Md Safarujjaman is an independent researcher. Affiliation: Independent Researcher, AssayFlux (a researcher-owned research brand/trademark, not an academic institution or employer). Correspondence: assayflux@gmail.com."),
        )
        present = {name.lower() for name in re.findall(
            r"(?im)^\s{0,3}#{1,4}\s+([^\n]+?)\s*$", body
        )}
        declarations = []
        for heading, statement in declaration_sections:
            if heading.lower() not in present:
                declarations.append(f"## {heading}\n\n{statement}")
        if declarations:
            block = "\n\n" + "\n\n".join(declarations) + "\n"
            ref_match = re.search(r"(?im)^\s*(?:\d+\.\s*)?#*\s*REFERENCES\s*$", body)
            if ref_match:
                body = body[:ref_match.start()] + block + "\n" + body[ref_match.start():]
            else:
                body += block

    # Source manuscripts keep publication declarations after END OF THEOREM so
    # theorem-body integration checks remain exact. For standalone journal papers,
    # move those declarations ahead of the reference list, as required by the layout.
    if include_publication_declarations:
        acknowledgement = re.search(r"(?im)^##\s+Acknowledgements\s*$", body)
        references = re.search(
            r"(?im)^\s*(?:\d+\.\s*)?#*\s*REFERENCES\s*$", body
        )
        if acknowledgement and references and acknowledgement.start() > references.start():
            declaration_block = body[acknowledgement.start():].strip()
            body = body[:acknowledgement.start()].rstrip()
            references = re.search(
                r"(?im)^\s*(?:\d+\.\s*)?#*\s*REFERENCES\s*$", body
            )
            body = (
                body[:references.start()].rstrip()
                + "\n\n"
                + declaration_block
                + "\n\n"
                + body[references.start():]
            )

    body = typeset_legacy_ascii_math(body)
    body = normalize_vancouver_reference_lines(body)
    body = markdownize_headings(body, chapter_document=include_lists)
    body = wrap_repository_path_bullets(body)
    body = shorten_bare_urls(body)
    if orcid:
        author = f"{author} (ORCID: {orcid.rsplit('/', 1)[-1]})"
    author = author.replace('"', '\\"')
    date = date.replace('"', '\\"')
    subtitle = subtitle_display.replace('"', '\\"')
    front_matter_lists = "toc: true\ntoc-depth: 2\nlof: true\n" if include_lists else ""
    metadata = (
        "---\n"
        f'title: "{title}"\n'
        f'subtitle: "{subtitle}"\n'
        f'author: "{author}"\n'
        f'affiliation: "{affiliation}"\n'
        f'email: "{email}"\n'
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
        "  - '\\lstset{breaklines=true,breakatwhitespace=false,columns=fullflexible,basicstyle=\\ttfamily\small}'\n"
        "  - '\\usepackage{fancyhdr}'\n"
        "  - '\\pagestyle{fancy}'\n"
        "  - '\\fancyhf{}'\n"
        "  - '\\fancyhead[L]{\\footnotesize SABNAM}'\n"
        "  - '\\fancyhead[R]{\\footnotesize\\thepage}'\n"
        "  - '\\renewcommand{\\headrulewidth}{0pt}'\n"
        "  - '\\fancypagestyle{plain}{\\fancyhf{}\\fancyhead[L]{\\footnotesize SABNAM}\\fancyhead[R]{\\footnotesize\\thepage}}'\n"
        "  - '\\usepackage{etoolbox}'\n"
        "  - '\\pretocmd{\\chapter}{\\Needspace{8\\baselineskip}}{}{}'\n"
        "  - '\\pretocmd{\section}{\\Needspace{6\\baselineskip}}{}{}'\n"
        "  - '\\pretocmd{\subsection}{\\Needspace{4\\baselineskip}}{}{}'\n"
        "  - '\\pretocmd{\subsubsection}{\\Needspace{3\\baselineskip}}{}{}'\n"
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
    """Render one complete theorem source as a standalone A4 journal-style article."""
    rendered = make_markdown(
        source, include_lists=False, include_publication_declarations=True
    )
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


def build_docx(markdown: str, output: Path, cwd: Path) -> None:
    """Build an editable Microsoft Word edition from the canonical manuscript source."""
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", encoding="utf-8", delete=False, dir=cwd) as tmp:
        tmp.write(markdown)
        temp_path = Path(tmp.name)
    try:
        subprocess.run(["pandoc", str(temp_path), f"--from={PANDOC_FROM}", "--standalone", "--output", str(output)], check=True, cwd=cwd)
    finally:
        temp_path.unlink(missing_ok=True)
    if not output.is_file() or output.stat().st_size < 5000:
        raise RuntimeError(f"Word document build failed: {output}")
    print(f"Built editable Word document -> {output} ({output.stat().st_size:,} bytes)")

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
        build_docx(make_markdown(content, include_lists=source_rel.startswith("Vancouver Style Thesis Paper/")), output.with_suffix(".docx"), source.parent)

    # Produce a second, separately filed Vancouver-numbered article edition for
    # each theorem. The canonical theorem source remains the single source of truth.
    for source_rel, output_rel in VANCOUVER_PAPERS:
        source = ROOT / "manuscripts" / source_rel
        output = ROOT / "manuscripts" / output_rel
        output.parent.mkdir(parents=True, exist_ok=True)
        content = source.read_text(encoding="utf-8")
        rendered = make_vancouver_paper_markdown(
            re.sub(r"\.svg\)", ".pdf)", content)
        )
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", encoding="utf-8",
                                         delete=False, dir=output.parent) as tmp:
            tmp.write(rendered)
            temp_path = Path(tmp.name)
        try:
            command = [
                "pandoc", str(temp_path),
                f"--from={PANDOC_FROM}",
                "--pdf-engine=xelatex", "--listings",
                "--standalone", "--output", str(output),
            ]
            subprocess.run(command, check=True, cwd=output.parent)
        finally:
            temp_path.unlink(missing_ok=True)
        if not output.is_file() or output.stat().st_size < 5000:
            raise RuntimeError(f"Vancouver paper build failed: {output}")
        print(f"Typeset standalone Vancouver paper -> {output} ({output.stat().st_size:,} bytes)")
        build_docx(make_vancouver_paper_markdown(content), output.with_suffix(".docx"), output.parent)


if __name__ == "__main__":
    main()
