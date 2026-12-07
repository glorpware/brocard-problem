"""Convert a paper's LaTeX source to bare-bones Markdown: only its words and formulas.

The result is for AI sessions, so it keeps what carries meaning and drops the rest:
headings, theorem labels with their numbers, prose, formulas (as $...$ and $$...$$),
list items, table rows, figure captions, and one line per reference. The preamble,
the author's macros (expanded where used), layout commands, figures, comments and
acknowledgements go. Numbers of sections, theorems and equations are reconstructed
from the source, so they can differ from the published version; check the PDF.

Usage: python3 -I scripts/latex_to_md.py SOURCE_DIR OUTPUT.md
       [--source-label TEXT] [--title TEXT] [--authors TEXT]

SOURCE_DIR is an unpacked source (such as an arXiv e-print). The main file is the
.tex file with \\documentclass; \\input and \\include are inlined, and a .bbl file is
used for the references when the main file names a \\bibliography.
"""

# --- Imports --- #
import argparse
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

# --- Configuration --- #

# Control characters used as markers inside the converter's output.
LINE = "\x01"  # a hard line break inside a block (list items, table rows)
REF_OPEN, REF_CLOSE = "\x02", "\x03"  # \ref{x} placeholder, resolved at the end
CITE_OPEN, CITE_CLOSE = "\x04", "\x05"  # one citation key, resolved at the end
TYPED_OPEN = "\x06"  # \cref{x}: the label's kind and number, as "Theorem 1.2"
CONST_OPEN, CONST_CLOSE = "\x07", "\x08"  # \Cr{x} of the constants package

COMMAND = re.compile(r"\\([A-Za-z@]+)\*?|\\(.)", re.DOTALL)
DIMENSION = re.compile(
    r"\s*=?\s*-?[\d.]*\s*(?:\\[A-Za-z]+|pt|mm|cm|em|ex|in|bp|sp|pc|dd|mu|truecm|truept)"
    r"(?:\s*(?:plus|minus)\s*-?[\d.]*\s*(?:\\[A-Za-z]+|pt|mm|cm|em|ex|fil+))*"
)

# Commands dropped together with their arguments: name -> (optional, mandatory).
DROP: dict[str, tuple[int, int]] = {
    "label": (0, 1),
    "vspace": (0, 1),
    "hspace": (0, 1),
    "thanks": (0, 1),
    "address": (1, 1),
    "curraddr": (1, 1),
    "email": (1, 1),
    "urladdr": (1, 1),
    "subjclass": (1, 1),
    "keywords": (0, 1),
    "date": (0, 1),
    "dedicatory": (0, 1),
    "includegraphics": (1, 1),
    "bibliographystyle": (0, 1),
    "addtocounter": (0, 2),
    "setlength": (0, 2),
    "addtolength": (0, 2),
    "pagestyle": (0, 1),
    "thispagestyle": (0, 1),
    "markboth": (0, 2),
    "markright": (0, 1),
    "theoremstyle": (0, 1),
    "numberwithin": (1, 2),
    "hypersetup": (0, 1),
    "usepackage": (1, 1),
    "title": (1, 1),
    "author": (1, 1),
    "affiliation": (1, 1),
    "institute": (0, 1),
    "renewcommand": (0, 2),
    "pdfbookmark": (1, 2),
    "phantomsection": (0, 0),
    "graphicspath": (0, 1),
    "enlargethispage": (0, 1),
    "vphantom": (0, 1),
    "hphantom": (0, 1),
    "phantom": (0, 1),
    "bibliography": (0, 1),
    "nocite": (0, 1),
    "index": (0, 1),
    "footnotetext": (1, 1),
    "allowdisplaybreaks": (1, 0),
    "linespread": (0, 1),
    "restylefloat": (0, 1),
    "captionsetup": (1, 1),
    "setcopyright": (0, 1),
    "copyrightyear": (0, 1),
    "titlerunning": (0, 1),
    "authorrunning": (0, 1),
    "received": (0, 1),
    "cline": (0, 1),
    "cmidrule": (1, 1),
    "nllabel": (0, 1),
    "color": (1, 1),
    "pagecolor": (1, 1),
    "MR": (0, 1),
    "BibitemShut": (0, 1),
    "accepted": (0, 1),
    "communicated": (0, 1),
    "classno": (0, 1),
    "extraline": (0, 1),
    "contrib": (1, 1),
    "orcid": (0, 1),
}
# Symbols that papers declare from their own fonts, by their usual names.
MATH_SYMBOLS = {"Sha": "Ш", "Be": "Б", "De": "Д"}
# Commands whose last argument is kept: the arguments skipped before it.
KEEP_LAST: dict[str, str] = {
    "multicolumn": "mm",
    "multirow": "omm",
    "textcolor": "om",
    "colorbox": "om",
    "parbox": "ooom",
    "raisebox": "moo",
    "makebox": "oo",
    "framebox": "oo",
}
REF_COMMANDS = {"ref", "eqref", "autoref", "cref", "Cref", "pageref", "nameref"}
# Commands that take no argument and produce nothing.
NOTHING = {
    "maketitle",
    "tableofcontents",
    "noindent",
    "indent",
    "medskip",
    "bigskip",
    "smallskip",
    "centering",
    "raggedright",
    "raggedleft",
    "newpage",
    "clearpage",
    "cleardoublepage",
    "linebreak",
    "nolinebreak",
    "pagebreak",
    "nopagebreak",
    "qed",
    "qedhere",
    "allowbreak",
    "footnotemark",
    "hfill",
    "vfill",
    "hfil",
    "break",
    "relax",
    "protect",
    "bf",
    "it",
    "em",
    "rm",
    "sc",
    "tt",
    "sl",
    "sf",
    "normalfont",
    "bfseries",
    "itshape",
    "mdseries",
    "upshape",
    "scshape",
    "ttfamily",
    "rmfamily",
    "sffamily",
    "tiny",
    "scriptsize",
    "footnotesize",
    "small",
    "normalsize",
    "large",
    "Large",
    "LARGE",
    "huge",
    "Huge",
    "selectfont",
    "xspace",
    "frenchspacing",
    "sloppy",
    "fussy",
    "unskip",
    "ignorespaces",
    "null",
    "leavevmode",
    "strut",
    "displaystyle",
    "textstyle",
    "boldmath",
    "unboldmath",
    "appendixpage",
    "printbibliography",
    "mainmatter",
    "frontmatter",
    "backmatter",
    "baselineskip",
    "parindent",
    "parskip",
    "makeatletter",
    "makeatother",
    "endinput",
    "hline",
    "toprule",
    "midrule",
    "bottomrule",
    "smallbreak",
    "medbreak",
    "bigbreak",
    "filbreak",
    "goodbreak",
}
# Commands followed by a dimension, dropped with it.
SKIPS = {"vskip", "hskip", "kern", "vspace", "hspace", "mskip", "hglue", "vglue"}
# Commands replaced by fixed text.
SYMBOLS = {
    "ldots": "…",
    "dots": "…",
    "textellipsis": "…",
    "S": "§",
    "P": "¶",
    "LaTeX": "LaTeX",
    "TeX": "TeX",
    "textendash": "\u2013",
    "textemdash": "—",
    "copyright": "©",
    "ss": "ß",
    "o": "ø",
    "O": "Ø",
    "l": "ł",
    "L": "Ł",
    "ae": "æ",
    "AE": "Æ",
    "oe": "œ",
    "OE": "Œ",
    "aa": "å",
    "AA": "Å",
    "i": "\u0131",
    "j": "ȷ",
    "dag": "†",
    "ddag": "‡",
    "textbullet": "•",
    "textquoteright": "'",
    "textquoteleft": "'",
    "slash": "/",
    "lq": "'",
    "rq": "'",
    "textasciitilde": "~",
    "textbackslash": "\\",
    "par": "\n\n",
    "newline": LINE,
    "cr": LINE,
    "today": "",
    "and": ", ",
    "AND": ", ",
    "quad": " ",
    "qquad": " ",
    "enspace": " ",
    "thinspace": " ",
    "space": " ",
    "nobreakspace": " ",
}
ACCENTS = {
    "'": "\u0301",
    "`": "\u0300",
    "^": "\u0302",
    '"': "\u0308",
    "~": "\u0303",
    "=": "\u0304",
    ".": "\u0307",
    "u": "\u0306",
    "v": "\u030c",
    "H": "\u030b",
    "c": "\u0327",
    "k": "\u0328",
    "r": "\u030a",
    "d": "\u0323",
    "b": "\u0331",
}
SECTIONS = {"part": 0, "section": 1, "subsection": 2, "subsubsection": 3}
MATH_ENVS = {
    "equation": "",
    "displaymath": "",
    "math": "",
    "align": "aligned",
    "alignat": "aligned",
    "flalign": "aligned",
    "eqnarray": "aligned",
    "gather": "gathered",
    "multline": "",
    "dmath": "",
    "darray": "",
}
DROPPED_ENVS = {
    "tikzpicture",
    "picture",
    "pspicture",
    "comment",
    "acknowledgments",
    "acknowledgment",
    "acknowledgements",
    "acknowledgement",
    "acks",
    "funding",
    "filecontents",
    "filecontents*",
    "keywords",
    "subjclass",
    "titlepage",
}
FLOAT_ENVS = {
    "figure",
    "table",
    "wrapfigure",
    "wraptable",
    "sidewaystable",
    "algorithm",
}
TABULAR_ENVS = {"tabular", "tabular*", "tabularx", "longtable", "array"}
LIST_ENVS = {
    "itemize",
    "enumerate",
    "description",
    "list",
    "compactenum",
    "compactitem",
}
# Theorem-like names used when a paper defines them outside its own source.
KNOWN_THEOREMS = {
    "theorem": "Theorem",
    "thm": "Theorem",
    "lemma": "Lemma",
    "lem": "Lemma",
    "proposition": "Proposition",
    "prop": "Proposition",
    "corollary": "Corollary",
    "cor": "Corollary",
    "definition": "Definition",
    "defn": "Definition",
    "remark": "Remark",
    "rem": "Remark",
    "conjecture": "Conjecture",
    "conj": "Conjecture",
    "example": "Example",
    "claim": "Claim",
    "fact": "Fact",
    "hypothesis": "Hypothesis",
    "question": "Question",
    "problem": "Problem",
    "notation": "Notation",
    "assumption": "Assumption",
    "note": "Note",
}
# Names the converter handles itself; a paper's redefinition of them is ignored.
PROTECTED = (
    set(DROP)
    | NOTHING
    | {"par", "and", "newline", "cr", "ldots", "dots"}
    | set(SECTIONS)
    | {
        "cite",
        "ref",
        "eqref",
        "begin",
        "end",
        "item",
        "emph",
        "textbf",
        "textit",
        "footnote",
        "caption",
        "bibitem",
        "appendix",
        "paragraph",
        "subparagraph",
        "input",
        "include",
        "url",
        "href",
        "text",
        "ensuremath",
        "proof",
    }
)


# --- Types --- #


################################################################
@dataclass
class Macro:
    """A user macro: argument count, default of an optional first one, body."""

    nargs: int
    default: str | None
    body: str
    keys: dict[str, str] | None = None  # \newkeycommand: key defaults
    paired: tuple[str, str] | None = None  # \DeclarePairedDelimiter: left, right


################################################################
@dataclass
class Theorem:
    """A theorem-like environment: its printed name, counter and numbering."""

    name: str
    counter: str | None  # None for an unnumbered (starred) environment


################################################################
@dataclass
class Definitions:
    """What the preamble and the body define."""

    macros: dict[str, Macro] = field(default_factory=dict)
    theorems: dict[str, Theorem] = field(default_factory=dict)
    parents: dict[str, str] = field(default_factory=dict)  # counter -> reset by
    environments: set[str] = field(default_factory=set)
    styles: dict[str, str] = field(default_factory=dict)  # counter -> Alph, roman...
    list_labels: dict[int, str] = field(default_factory=dict)  # depth -> \labelenumi
    constants: dict[str, str] = field(default_factory=dict)  # family -> symbol
    unsupported: set[str] = field(default_factory=set)  # definitions not understood


# --- Reading LaTeX --- #


################################################################
def skip_spaces(text: str, i: int) -> int:
    """Return the first index at or after i that is not whitespace."""
    while i < len(text) and text[i] in " \t\n":
        i += 1
    return i


################################################################
def read_group(text: str, i: int) -> tuple[str, int] | None:
    """Read a {...} group starting at i (after spaces); return its content and end."""
    i = skip_spaces(text, i)
    if i >= len(text) or text[i] != "{":
        return None
    depth, j = 0, i
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[i + 1 : j], j + 1
        j += 1
    return text[i + 1 :], len(text)


################################################################
def read_optional(text: str, i: int) -> tuple[str, int] | None:
    """Read a [...] argument starting at i (after spaces); braces may nest inside."""
    j = skip_spaces(text, i)
    if j >= len(text) or text[j] != "[":
        return None
    depth, k = 0, j + 1
    while k < len(text):
        c = text[k]
        if c == "\\":
            k += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == "]" and depth == 0:
            return text[j + 1 : k], k + 1
        k += 1
    return None


################################################################
def read_argument(text: str, i: int) -> tuple[str, int]:
    """Read one mandatory argument: a {...} group, a command or one character."""
    group = read_group(text, i)
    if group is not None:
        return group
    i = skip_spaces(text, i)
    if i >= len(text):
        return "", i
    match = COMMAND.match(text, i)
    if match:
        return match.group(0), match.end()
    return text[i], i + 1


################################################################
def skip_arguments(text: str, i: int, optional: int, mandatory: int) -> int:
    """Skip a command's arguments and return the index after them."""
    for _ in range(optional):
        opt = read_optional(text, i)
        if opt is not None:
            i = opt[1]
    for _ in range(mandatory):
        i = read_argument(text, i)[1]
    return i


################################################################
def strip_comments(text: str) -> str:
    """Remove % comments, keeping escaped \\% signs."""
    out = []
    for line in text.split("\n"):
        i = 0
        while True:
            i = line.find("%", i)
            if i < 0:
                out.append(line)
                break
            backslashes = len(line[:i]) - len(line[:i].rstrip("\\"))
            if backslashes % 2 == 0:
                # A comment also swallows the line break, as in TeX.
                out.append(line[:i] + "\x00")
                break
            i += 1
    return "\n".join(out).replace("\x00\n", "").replace("\x00", "")


################################################################
def find_environment_end(text: str, start: int, name: str) -> tuple[int, int]:
    """Find the \\end{name} matching an environment whose content starts at start."""
    pattern = re.compile(r"\\(begin|end)\s*\{" + re.escape(name) + r"\}")
    depth = 1
    for match in pattern.finditer(text, start):
        depth += 1 if match.group(1) == "begin" else -1
        if depth == 0:
            return match.start(), match.end()
    return len(text), len(text)


################################################################
def split_top_level(text: str, separator: str) -> list[str]:
    """Split at separator ("\\\\" or "&") outside braces and nested environments."""
    parts, depth, env_depth, last, i = [], 0, 0, 0, 0
    while i < len(text):
        if text.startswith("\\begin", i):
            env_depth += 1
            i += 6
            continue
        if text.startswith("\\end", i):
            env_depth -= 1
            i += 4
            continue
        if depth == 0 and env_depth == 0 and text.startswith(separator, i):
            parts.append(text[last:i])
            i += len(separator)
            last = i
            continue
        c = text[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        i += 1
    parts.append(text[last:])
    return parts


# --- Sources, definitions and macros --- #


################################################################
def find_main(source: Path) -> Path:
    """Return the main .tex file: the one with \\documentclass and \\begin{document}."""
    candidates = []
    for path in sorted(source.rglob("*.tex")):
        text = path.read_text(encoding="utf-8", errors="replace")
        if "\\documentclass" in text and "\\begin{document}" in text:
            candidates.append(path)
    if len(candidates) != 1:
        names = ", ".join(str(p.relative_to(source)) for p in candidates) or "none"
        raise SystemExit(f"expected one main .tex file in {source}, found: {names}")
    return candidates[0]


################################################################
def inline_inputs(text: str, folder: Path, root: Path, depth: int = 0) -> str:
    """Replace \\input and \\include with the files' contents, staying inside root."""
    if depth > 10:
        return text

    ################################################################
    def replace(match: re.Match[str]) -> str:
        name = match.group(2).strip()
        for candidate in (
            folder / name,
            folder / f"{name}.tex",
            root / name,
            root / f"{name}.tex",
        ):
            path = candidate.resolve()
            if path.is_file() and path.is_relative_to(root.resolve()):
                inner = strip_comments(
                    path.read_text(encoding="utf-8", errors="replace")
                )
                return inline_inputs(inner, path.parent, root, depth + 1)
        return ""

    pattern = re.compile(r"\\(input|include|subfile)\s*\{([^}]*)\}")
    return pattern.sub(replace, text)


################################################################
def parse_definitions(text: str) -> tuple[str, Definitions]:
    """Collect macro, theorem and environment definitions and remove them from text."""
    defs = Definitions()
    out, i = [], 0
    pattern = re.compile(
        r"\\(newcommand|renewcommand|providecommand|DeclareMathOperator|def|gdef|"
        r"edef|let|newtheorem|newenvironment|renewenvironment|numberwithin|"
        r"DeclareRobustCommand|newcounter|@addtoreset|counterwithin|newkeycommand|"
        r"DeclarePairedDelimiter|newconstantfamily|NewDocumentCommand|"
        r"DeclareDocumentCommand|newcommandx|xdef|DeclareMathSymbol)\b(\*?)"
    )
    for match in pattern.finditer(text):
        if match.start() < i:
            continue
        out.append(text[i : match.start()])
        kind, star = match.group(1), match.group(2)
        j = match.end()
        if kind in {
            "newcommand",
            "renewcommand",
            "providecommand",
            "DeclareRobustCommand",
        }:
            name, j = read_argument(text, j)
            nargs, default = 0, None
            opt = read_optional(text, j)
            if opt is not None:
                nargs, j = int(opt[0].strip() or 0), opt[1]
                opt = read_optional(text, j)
                if opt is not None:
                    default, j = opt
            body, j = read_argument(text, j)
            enum_label = re.fullmatch(r"\\label(enum(i{1,3}|iv))", name.strip())
            if enum_label:
                depth = {"i": 1, "ii": 2, "iii": 3, "iv": 4}[enum_label.group(2)]
                defs.list_labels[depth] = body
            if name.strip() == "\\thesection" and "\\Alph" in body:
                out.append("\\appendix ")  # sections are lettered from here on
            elif name.strip().startswith("\\the"):
                style = re.search(r"\\(Alph|alph|Roman|roman)\s*\{", body)
                if style:
                    defs.styles[name.strip()[4:]] = style.group(1)
            add_macro(defs, name, Macro(nargs, default, body), kind)
        elif kind == "newkeycommand":
            name, j = read_argument(text, j)
            keys: dict[str, str] = {}
            opt = read_optional(text, j)
            if opt is not None:
                keys, j = parse_keys(opt[0]), opt[1]
            nargs = 0
            opt = read_optional(text, j)
            if opt is not None:
                nargs, j = int(opt[0].strip() or 0), opt[1]
            body, j = read_argument(text, j)
            add_macro(defs, name, Macro(nargs, None, body, keys=keys), kind)
        elif kind == "DeclarePairedDelimiter":
            name, j = read_argument(text, j)
            left, j = read_argument(text, j)
            right, j = read_argument(text, j)
            macro = Macro(1, None, "", paired=(left.strip(), right.strip()))
            add_macro(defs, name, macro, kind)
        elif kind == "newconstantfamily":
            family, j = read_argument(text, j)
            options, j = read_argument(text, j)
            symbol = parse_keys(options).get("symbol", "C")
            defs.constants[family.strip()] = symbol
        elif kind in {
            "NewDocumentCommand",
            "DeclareDocumentCommand",
            "newcommandx",
            "xdef",
        }:
            name = read_argument(text, j)[0].strip()
            defs.unsupported.add(f"\\{kind} {name}")
            j = match.end()  # the definition stays; its uses are left as they are
        elif kind == "DeclareMathSymbol":
            name, j = read_argument(text, j)
            j = skip_arguments(text, j, 0, 3)
            bare = name.strip().lstrip("\\")
            symbol = MATH_SYMBOLS.get(bare, f"\\mathrm{{{bare}}}")
            add_macro(defs, name, Macro(0, None, symbol), kind)
        elif kind == "DeclareMathOperator":
            name, j = read_argument(text, j)
            body, j = read_argument(text, j)
            operator = "\\operatorname*" if star else "\\operatorname"
            add_macro(defs, name, Macro(0, None, f"{operator}{{{body}}}"), kind)
        elif kind in {"def", "gdef", "edef"}:
            name_match = COMMAND.match(text, skip_spaces(text, j))
            if name_match is None:
                i = j
                continue
            j = name_match.end()
            params = re.match(r"(#\d)*", text[j:])
            nargs = len(params.group(0)) // 2 if params else 0
            j += len(params.group(0)) if params else 0
            group = read_group(text, j)
            if group is None:  # delimited parameters: not supported, drop the line
                j = text.find("\n", j)
                j = len(text) if j < 0 else j
            else:
                body, j = group
                add_macro(defs, name_match.group(0), Macro(nargs, None, body), kind)
        elif kind == "let":
            first = COMMAND.match(text, skip_spaces(text, j))
            if first is not None:
                k = skip_spaces(text, first.end())
                k = skip_spaces(text, k + 1) if text[k : k + 1] == "=" else k
                second = COMMAND.match(text, k)
                if second is not None:
                    add_macro(
                        defs, first.group(0), Macro(0, None, second.group(0)), kind
                    )
                    j = second.end()
        elif kind == "newtheorem":
            env, j = read_argument(text, j)
            shared = read_optional(text, j)
            if shared is not None:
                j = shared[1]
            printed, j = read_argument(text, j)
            within = read_optional(text, j)
            if within is not None:
                j = within[1]
            counter = None if star else (shared[0].strip() if shared else env.strip())
            defs.theorems[env.strip()] = Theorem(printed, counter)
            if counter and within and not shared:
                defs.parents[counter] = within[0].strip()
        elif kind in {"newenvironment", "renewenvironment"}:
            env, j = read_argument(text, j)
            j = skip_arguments(text, j, 2, 2)
            defs.environments.add(env.strip())
        elif kind == "numberwithin":
            j = skip_arguments(text, j, 1, 0)
            counter, j = read_argument(text, j)
            parent, j = read_argument(text, j)
            defs.parents[counter.strip()] = parent.strip()
        elif kind == "newcounter":
            counter, j = read_argument(text, j)
            within = read_optional(text, j)
            if within is not None:
                defs.parents[counter.strip()] = within[0].strip()
                j = within[1]
        elif kind in {"@addtoreset", "counterwithin"}:
            counter, j = read_argument(text, j)
            parent, j = read_argument(text, j)
            defs.parents[counter.strip().lstrip("\\")] = parent.strip().lstrip("\\")
        i = j
    out.append(text[i:])
    return "".join(out), defs


################################################################
def parse_keys(text: str) -> dict[str, str]:
    """Parse key=value pairs separated by commas outside braces."""
    keys = {}
    for part in split_top_level(text, ","):
        key, _, value = part.partition("=")
        value = value.strip()
        if value.startswith("{") and value.endswith("}"):
            value = value[1:-1]
        if key.strip():
            keys[key.strip()] = value
    return keys


################################################################
def add_macro(defs: Definitions, name: str, macro: Macro, kind: str) -> None:
    """Record a macro unless it would replace one of the converter's own commands."""
    name = name.strip().lstrip("\\")
    if not name or name in PROTECTED:
        return
    if kind == "providecommand" and name in defs.macros:
        return
    macro.body = macro.body.replace("\\xspace", "")
    defs.macros[name] = macro


################################################################
def expand_macros(text: str, macros: dict[str, Macro], depth: int = 0) -> str:
    """Expand user macros everywhere, including inside other macros' expansions."""
    if not macros or depth > 20:
        return text
    odd = sorted((n for n in macros if not re.fullmatch(r"[A-Za-z@]+", n)), key=len)
    word = re.compile(
        r"\\(" + "".join(re.escape(n) + "|" for n in reversed(odd)) + r"[A-Za-z@]+)"
    )
    out, i = [], 0
    while True:
        match = word.search(text, i)
        if match is None:
            break
        macro = macros.get(match.group(1))
        if macro is None:
            out.append(text[i : match.end()])
            i = match.end()
            continue
        out.append(text[i : match.start()])
        j, args = match.end(), []
        keys = dict(macro.keys) if macro.keys is not None else None
        starred = False
        if macro.paired is not None:
            if text[j : j + 1] == "*":
                starred, j = True, j + 1
            elif text[j : j + 1] == "[":  # a size such as [\big]
                opt = read_optional(text, j)
                j = opt[1] if opt else j
        if (
            keys is not None
            and text[skip_spaces(text, j) : skip_spaces(text, j) + 1] == "["
        ):
            opt = read_optional(text, j)
            if opt is not None:
                keys.update(parse_keys(opt[0]))
                j = opt[1]
        for n in range(macro.nargs):
            if n == 0 and macro.default is not None:
                opt = read_optional(text, j)
                if opt is None:
                    args.append(macro.default)
                else:
                    args.append(opt[0])
                    j = opt[1]
            else:
                arg, j = read_argument(text, j)
                args.append(arg)
        if macro.paired is not None:
            left, right = macro.paired
            body = f"\\left{left} #1 \\right{right}" if starred else f"{left}#1{right}"
        else:
            body = macro.body
        if keys is not None:
            body = fill_keys(body, keys)
        body = substitute(body.replace("##", "\x00"), args)
        body = expand_macros(body.replace("\x00", "#"), macros, depth + 1)
        # Keep a following letter from joining a control word at the end of the body.
        if re.search(r"\\[A-Za-z@]+$", body) and j < len(text) and text[j].isalpha():
            body += " "
        out.append(body)
        i = j
    out.append(text[i:])
    return "".join(out)


################################################################
def fill_keys(body: str, keys: dict[str, str]) -> str:
    """Put key values in place of \\commandkey{name} in a \\newkeycommand body."""
    return re.sub(
        r"\\commandkey\s*\{([^}]*)\}",
        lambda m: keys.get(m.group(1).strip(), ""),
        body,
    )


################################################################
def substitute(body: str, args: list[str]) -> str:
    """Put arguments in place of #1...#9, keeping control words apart from letters."""

    ################################################################
    def put(match: re.Match[str]) -> str:
        word, n = match.group(1) or "", int(match.group(2))
        arg = args[n - 1] if n <= len(args) else ""
        if word and arg[:1].isalpha():
            return f"{word} {arg}"
        return word + arg

    return re.sub(r"(\\[A-Za-z@]+)?#(\d)", put, body)


# --- Conversion --- #


################################################################
class Converter:
    """Walks a document body and writes bare-bones Markdown."""

    ################################################################
    def __init__(self, defs: Definitions) -> None:
        """Start with zeroed counters."""
        self.defs = defs
        self.theorems = dict(defs.theorems)
        self.counters: dict[str, int] = {}
        self.parents = {
            "subsection": "section",
            "subsubsection": "subsection",
            "section": "part",
        }
        self.parents.update(defs.parents)
        self.labels: dict[str, str] = {}
        self.label_kinds: dict[str, str] = {}
        self.anchor = ""
        self.anchor_kind = ""
        self.constants: dict[str, str] = {}  # \Cl label -> printed constant
        self.appendix = False
        self.bibliography: dict[str, str] = {}
        self.list_depth = 0
        self.list_templates: dict[int, str] = {}
        self.warnings: list[str] = []

    # Counters

    ################################################################
    def step(self, counter: str) -> str:
        """Step a counter, reset the counters numbered within it, return its number."""
        self.counters[counter] = self.counters.get(counter, 0) + 1
        resets = [c for c, parent in self.parents.items() if parent == counter]
        while resets:
            child = resets.pop()
            self.counters[child] = 0
            resets.extend(c for c, parent in self.parents.items() if parent == child)
        return self.number(counter)

    ################################################################
    def number(self, counter: str) -> str:
        """Format a counter with the numbers of the counters it is within."""
        value = self.counters.get(counter, 0)
        style = self.defs.styles.get(counter)
        if counter == "section" and self.appendix:
            style = "Alph"
        own = format_value(value, style)
        if style and counter != "section":
            return own  # a restyled counter prints without its parent's number
        parent = self.parents.get(counter)
        if parent and parent != "part" and parent in self.counters:
            return f"{self.number(parent)}.{own}"
        return own

    # Walking

    ################################################################
    def convert(self, text: str) -> str:
        """Convert text-mode LaTeX."""
        out: list[str] = []
        i = 0
        while i < len(text):
            c = text[i]
            if c == "\\":
                i = self.command(text, i, out)
            elif c == "$":
                i = self.dollar_math(text, i, out)
            elif c == "{":
                group = read_group(text, i)
                assert group is not None  # text[i] is "{"
                out.append(self.convert(group[0]))
                i = group[1]
            elif c == "}":
                i += 1
            elif c == "~":
                out.append(" ")
                i += 1
            elif text.startswith("---", i):
                out.append("—")
                i += 3
            elif text.startswith("--", i):
                out.append("\u2013")
                i += 2
            elif text.startswith("``", i) or text.startswith("''", i):
                out.append('"')
                i += 2
            else:
                out.append(c)
                i += 1
        return "".join(out)

    ################################################################
    def dollar_math(self, text: str, i: int, out: list[str]) -> int:
        """Handle $...$ and $$...$$."""
        if text.startswith("$$", i):
            end = text.find("$$", i + 2)
            end = len(text) if end < 0 else end
            out.append(self.display(text[i + 2 : end], ""))
            return end + 2
        j, depth = i + 1, 0
        while j < len(text) and (text[j] != "$" or depth > 0):
            if text[j] == "\\":
                j += 2  # skip escapes such as \$ and \\
                continue
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        j = min(j, len(text))
        out.append("$" + self.math(text[i + 1 : j]) + "$")
        return j + 1

    ################################################################
    def command(self, text: str, i: int, out: list[str]) -> int:
        """Handle one command at text[i] and return the index after it."""
        match = COMMAND.match(text, i)
        if match is None:
            return i + 1
        name, symbol, j = match.group(1), match.group(2), match.end()
        starred = match.group(0).endswith("*")
        if symbol is not None:
            return self.control_symbol(text, symbol, j, out)
        if name in ACCENTS:
            arg, j = read_argument(text, j)
            out.append(accent(self.convert(arg), name))
            return j
        if name == "begin":
            return self.environment(text, j, out)
        if name in SECTIONS or name in {"paragraph", "subparagraph"}:
            return self.section(text, name, starred, j, out)
        if name == "appendix":
            self.appendix = True
            self.counters["section"] = 0
            return j
        if name in {"setcounter", "addtocounter"}:
            counter, j = read_argument(text, j)
            value, j = read_argument(text, j)
            if value.strip().lstrip("-").isdigit():
                base = (
                    self.counters.get(counter.strip(), 0)
                    if name == "addtocounter"
                    else 0
                )
                self.counters[counter.strip()] = base + int(value)
            return j
        if name in {"stepcounter", "refstepcounter"}:
            counter, j = read_argument(text, j)
            number = self.step(counter.strip())
            if name == "refstepcounter":
                self.anchor, self.anchor_kind = number, ""
            return j
        if name == "label":
            key, j = read_argument(text, j)
            self.record_label(key, self.anchor, self.anchor_kind)
            return j
        if name in REF_COMMANDS:
            key, j = read_argument(text, j)
            out.append(reference(name, key))
            return j
        if name == "ifmmode":  # text mode: keep the \else branch
            then_end = find_else_fi(text, j)
            else_part = text[then_end[0] : then_end[1]]
            out.append(self.convert(else_part))
            return then_end[2]
        if name in KEEP_LAST:
            for kind in KEEP_LAST[name]:
                if kind == "o":
                    opt = read_optional(text, j)
                    j = opt[1] if opt else j
                else:
                    j = read_argument(text, j)[1]
            arg, j = read_argument(text, j)
            out.append(self.convert(arg))
            return j
        if name.startswith("cite") or name in {
            "citep",
            "citet",
            "Cite",
            "parencite",
            "textcite",
            "autocite",
        }:
            return self.cite(text, j, out)
        if name == "footnote":
            j = skip_arguments(text, j, 1, 0)
            note, j = read_argument(text, j)
            out.append(f" ({self.convert(note).strip()})")
            return j
        if name in {"url", "nolinkurl"}:
            arg, j = read_argument(text, j)
            out.append(arg)
            return j
        if name == "href":
            j = read_argument(text, j)[1]
            arg, j = read_argument(text, j)
            out.append(self.convert(arg))
            return j
        if name == "ensuremath":
            arg, j = read_argument(text, j)
            out.append("$" + self.math(arg) + "$")
            return j
        if name == "verb":
            delimiter = text[j : j + 1]
            end = text.find(delimiter, j + 1)
            end = len(text) if end < 0 else end
            out.append("`" + text[j + 1 : end] + "`")
            return end + 1
        if name in {"bibinfo", "bibfield", "bibnamefont", "bibfnamefont"}:
            if name in {"bibinfo", "bibfield"}:
                j = read_argument(text, j)[1]
            arg, j = read_argument(text, j)
            out.append(self.convert(arg))
            return j
        if name == "item":
            return self.item(text, j, out)
        if name == "bibitem":
            return j  # handled by the bibliography environment
        if name in SKIPS:
            group = read_group(text, j)
            if group is not None:
                return group[1]
            dimension = DIMENSION.match(text, j)
            return dimension.end() if dimension else j
        if name in DROP:
            optional, mandatory = DROP[name]
            return skip_arguments(text, j, optional, mandatory)
        if name in NOTHING:
            return j
        if name in SYMBOLS:
            out.append(SYMBOLS[name])
            return j
        # Unknown command: keep the content of one argument, drop the command.
        opt = read_optional(text, j) if text[j : j + 1] == "[" else None
        k = opt[1] if opt else j
        if text[k : k + 1] == "{":
            group = read_group(text, k)
            assert group is not None  # text[k] is "{"
            out.append(self.convert(group[0]))
            return group[1]
        return j

    ################################################################
    def control_symbol(self, text: str, symbol: str, j: int, out: list[str]) -> int:
        """Handle \\X where X is not a letter."""
        if symbol in ACCENTS:
            arg, j = read_argument(text, j)
            out.append(accent(self.convert(arg), symbol))
        elif symbol == "\\":
            out.append(LINE)
            opt = read_optional(text, j) if text[j : j + 1] == "[" else None
            return opt[1] if opt else j
        elif symbol == "(":
            end = text.find("\\)", j)
            end = len(text) if end < 0 else end
            out.append("$" + self.math(text[j:end]) + "$")
            return end + 2
        elif symbol == "[":
            end = text.find("\\]", j)
            end = len(text) if end < 0 else end
            out.append(self.display(text[j:end], ""))
            return end + 2
        elif symbol in "&%$#_{}":
            out.append(symbol)
        elif symbol in " ,;:!>\n\t":
            out.append(" ")
        return j

    ################################################################
    def section(
        self, text: str, name: str, starred: bool, j: int, out: list[str]
    ) -> int:
        """Write a heading, numbered unless starred."""
        j = skip_arguments(text, j, 1, 0)
        title, j = read_argument(text, j)
        if name in {"paragraph", "subparagraph"}:
            heading = " ".join(self.convert(title).split())
            out.append(f"\n\n**{heading.rstrip('.')}.** ")
            return j
        level = SECTIONS[name] + 1
        if not starred:
            self.anchor, self.anchor_kind = self.step(name), "Section"
        heading = " ".join(self.convert(title).split())
        if not starred:
            heading = f"{self.anchor} {heading}"
        out.append(f"\n\n{'#' * level} {heading}\n\n")
        return j

    ################################################################
    def cite(self, text: str, j: int, out: list[str]) -> int:
        """Write [key1, key2, note] with keys resolved at the end."""
        notes = []
        for _ in range(2):
            opt = read_optional(text, j)
            if opt is None:
                break
            notes.append(self.convert(opt[0]).strip())
            j = opt[1]
        keys, j = read_argument(text, j)
        parts = [
            CITE_OPEN + k.strip() + CITE_CLOSE for k in keys.split(",") if k.strip()
        ]
        parts += [n for n in notes if n]
        out.append("[" + ", ".join(parts) + "]")
        return j

    ################################################################
    def item(self, text: str, j: int, out: list[str]) -> int:
        """Start a list item, with its optional label."""
        indent = "  " * max(0, self.list_depth - 1)
        opt = read_optional(text, j) if text[j : j + 1] == "[" else None
        if opt is not None:
            out.append(f"{LINE}{indent}- {self.convert(opt[0]).strip()} ")
            return opt[1]
        key = f"item{self.list_depth}"
        if self.counters.get(key, -1) >= 0:
            self.counters[key] += 1
            template = self.list_templates.get(
                self.list_depth
            ) or self.defs.list_labels.get(self.list_depth)
            if template:
                printed = self.list_label(template, self.counters[key])
                self.anchor, self.anchor_kind = printed, "item"
            else:
                printed = f"{self.counters[key]}."
                self.anchor, self.anchor_kind = str(self.counters[key]), "item"
            out.append(f"{LINE}{indent}{printed} ")
        else:
            out.append(f"{LINE}{indent}- ")
        return j

    ################################################################
    def list_label(self, template: str, value: int) -> str:
        """Print an enumerate label from its template, such as (\\roman*)."""

        def number(match: re.Match[str]) -> str:
            style = match.group(1)
            return format_value(value, None if style == "arabic" else style)

        filled = re.sub(
            r"\\(arabic|alph|Alph|roman|Roman)\s*(?:\*|\{[^}]*\})", number, template
        )
        if filled == template:  # enumerate package shorthand, such as (i) or a)
            short = re.search(r"[1aAiI]", template)
            if short:
                style = {
                    "1": None,
                    "a": "alph",
                    "A": "Alph",
                    "i": "roman",
                    "I": "Roman",
                }
                filled = (
                    template[: short.start()]
                    + format_value(value, style[short.group(0)])
                    + template[short.end() :]
                )
        return " ".join(self.convert(filled).split())

    ################################################################
    def record_label(self, key: str, number: str, kind: str) -> None:
        """Remember what a label points to."""
        self.labels[key.strip()] = number
        self.label_kinds[key.strip()] = kind

    ################################################################
    def environment(self, text: str, j: int, out: list[str]) -> int:
        """Handle \\begin{name} ... \\end{name}."""
        name_arg, j = read_argument(text, j)
        name = name_arg.strip()
        content_end, after = find_environment_end(text, j, name)
        body = text[j:content_end]
        base = name.rstrip("*")
        if name == "document":
            out.append(self.convert(body))
        elif base in MATH_ENVS:
            if base == "alignat":
                body = body[skip_arguments(body, 0, 0, 1) :]
            if base == "multline":  # one formula broken over lines, one number
                body = " ".join(split_top_level(body, "\\\\"))
            numbered = not name.endswith("*") and base not in {"displaymath", "math"}
            out.append(self.display(body, MATH_ENVS[base], numbered=numbered))
        elif base in DROPPED_ENVS or name in DROPPED_ENVS:
            pass
        elif base == "abstract":
            out.append(f"\n\n**Abstract.** {self.convert(body).strip()}\n\n")
        elif base == "proof":
            opt = read_optional(body, 0) if body.lstrip().startswith("[") else None
            title = self.convert(opt[0]).strip() if opt else "Proof"
            inner = body[opt[1] :] if opt else body
            out.append(
                f"\n\n*{title.rstrip('.')}.* {self.convert(inner).strip()} ∎\n\n"
            )
        elif base == "thebibliography":
            out.append(self.references(body))
        elif base == "biblist":
            out.append(self.amsrefs(body))
        elif base in LIST_ENVS:
            out.append(self.list_environment(base, body))
        elif base in FLOAT_ENVS:
            out.append(self.float_environment(base, body))
        elif base in TABULAR_ENVS:
            out.append(self.tabular(body))
        elif base in {"verbatim", "lstlisting", "Verbatim", "minted"}:
            code = body.strip("\n").replace("\n", LINE)
            out.append(f"\n\n```{LINE}{code}{LINE}```\n\n")
        elif name in self.theorems:
            out.append(self.theorem(name, body))
        elif base in self.theorems or base in KNOWN_THEOREMS:
            out.append(self.theorem(base, body))
        else:
            # Unknown or layout environments (center, quote, minipage...): keep content.
            k = skip_arguments(body, 0, 1, 0) if body.startswith("[") else 0
            if base in {"minipage", "tabbing"}:
                k = skip_arguments(body, k, 0, 1)
            out.append(self.convert(body[k:]))
        return after

    ################################################################
    def theorem(self, base: str, body: str) -> str:
        """Write **Name N** (note). followed by the content."""
        theorem = self.theorems.get(base) or Theorem(KNOWN_THEOREMS[base], None)
        heading = " ".join(self.convert(theorem.name).split())
        saved = self.anchor, self.anchor_kind
        if theorem.counter is not None:
            self.anchor, self.anchor_kind = self.step(theorem.counter), heading
            heading = f"{heading} {self.anchor}"
        opt = read_optional(body, 0) if body.lstrip().startswith("[") else None
        note = f" ({' '.join(self.convert(opt[0]).split())})" if opt else ""
        content = self.convert(body[opt[1] :] if opt else body).strip()
        self.anchor, self.anchor_kind = saved
        return f"\n\n**{heading}**{note}. {content}\n\n"

    ################################################################
    def list_environment(self, base: str, body: str) -> str:
        """Write a list, one item per line."""
        self.list_depth += 1
        key = f"item{self.list_depth}"
        saved = self.counters.get(key)
        self.counters[key] = 0 if base in {"enumerate", "compactenum"} else -1
        saved_template = self.list_templates.pop(self.list_depth, None)
        if body.lstrip().startswith("["):  # enumerate's label option
            opt = read_optional(body, 0)
            if opt is not None:
                options = parse_keys(opt[0]) if "=" in opt[0] else {"label": opt[0]}
                if options.get("label"):
                    self.list_templates[self.list_depth] = options["label"]
                body = body[opt[1] :]
        if base == "list":
            body = body[skip_arguments(body, 0, 0, 2) :]
        content = self.convert(body)
        self.list_templates.pop(self.list_depth, None)
        if saved_template is not None:
            self.list_templates[self.list_depth] = saved_template
        self.list_depth -= 1
        if saved is None:
            self.counters.pop(key, None)
        else:
            self.counters[key] = saved
        if self.list_depth == 0:
            return f"\n\n{content.strip()}\n\n"
        return content

    ################################################################
    def float_environment(self, base: str, body: str) -> str:
        """Keep a float's caption, table rows and algorithm text; drop pictures."""
        kind = next((k for k in ("table", "algorithm") if k in base), "figure")
        number = self.step(kind)
        for key in re.findall(r"\\label\s*\{([^}]*)\}", body):
            self.record_label(key, number, kind.capitalize())
        parts = []
        match = re.search(r"\\caption\s*(\[)?", body)
        if match:
            k = match.end() - (1 if match.group(1) else 0)
            k = skip_arguments(body, k, 1, 0)
            caption, after = read_argument(body, k)
            text = " ".join(self.convert(caption).split())
            parts.append(f"*{kind.capitalize()} {number}: {text}*")
            if kind == "algorithm":
                body = body[: match.start()] + body[after:]
        if kind == "algorithm":
            parts.append(self.convert(body).strip())
        else:
            for env in TABULAR_ENVS:
                pattern = r"\\begin\{" + re.escape(env) + r"\}"
                for tab in re.finditer(pattern, body):
                    end, _ = find_environment_end(body, tab.end(), env)
                    parts.append(self.tabular(body[tab.end() : end]).strip())
        kept = [p for p in parts if p]
        return "\n\n" + "\n\n".join(kept) + "\n\n" if kept else ""

    ################################################################
    def tabular(self, body: str) -> str:
        """Write table rows as cells separated by |."""
        k = skip_arguments(body, 0, 1, 0)
        if body.lstrip().startswith("{") or body[k:].lstrip().startswith("{"):
            k = skip_arguments(body, k, 0, 1)
        rows = []
        for raw_row in split_top_level(body[k:], "\\\\"):
            row = re.sub(r"^\s*\[[^\]]*\]", "", raw_row)
            cells = [
                " ".join(self.convert(cell).split())
                for cell in split_top_level(row, "&")
            ]
            if any(cells):
                rows.append(" | ".join(cells))
        return "\n\n" + LINE.join(rows) + "\n\n"

    ################################################################
    def references(self, body: str) -> str:
        """Write one line per reference and record each key's printed label."""
        body = body[skip_arguments(body, 0, 0, 1) :]
        lines = []
        for n, piece in enumerate(re.split(r"\\bibitem\b", body)[1:], start=1):
            label_arg = read_optional(piece, 0)
            k = label_arg[1] if label_arg else 0
            key, k = read_argument(piece, k)
            label = (
                " ".join(self.convert(label_arg[0]).split()) if label_arg else str(n)
            )
            self.bibliography[key.strip()] = label
            entry = " ".join(self.convert(piece[k:]).replace(LINE, " ").split())
            lines.append(f"[{label}] {entry}")
        return "\n\n## References\n\n" + LINE.join(lines) + "\n\n"

    ################################################################
    def amsrefs(self, body: str) -> str:
        """Write one line per amsrefs \\bib entry, numbered in order."""
        lines = []
        for n, match in enumerate(re.finditer(r"\\bib\*?\s*\{", body), start=1):
            key, k = read_argument(body, match.end() - 1)
            k = read_argument(body, k)[1]  # the entry type
            fields_text, _ = read_argument(body, k)
            self.bibliography[key.strip()] = str(n)
            fields = amsrefs_fields(fields_text)
            for outer in ("book", "conference"):  # nested: the volume it appeared in
                for inner_text in fields.pop(outer, []):
                    inner = amsrefs_fields(inner_text)
                    fields.setdefault("booktitle", []).extend(inner.get("title", []))
                    for key in ("series", "volume", "publisher"):
                        fields.setdefault(key, []).extend(inner.get(key, []))
            authors = fields.get("author", []) + fields.get("editor", [])
            names = [" ".join(reversed(a.split(",", 1))).strip() for a in authors]
            pieces = [
                ", ".join(names),
                *fields.get("title", []),
                *(fields.get("journal") or fields.get("booktitle") or []),
                *fields.get("series", []),
                *fields.get("volume", []),
                *[f"({d})" for d in fields.get("date", [])],
                *fields.get("pages", []),
                *fields.get("publisher", []),
            ]
            text = ", ".join(" ".join(self.convert(p).split()) for p in pieces if p)
            lines.append(f"[{n}] {text}.")
        return "\n\n## References\n\n" + LINE.join(lines) + "\n\n"

    # Math

    ################################################################
    def math(self, text: str) -> str:
        """Clean math content: drop labels and spacing commands, keep the rest."""
        text = re.sub(r"\\(nonumber|notag)\b", "", text)
        text = re.sub(r"\\label\s*\{[^}]*\}", "", text)
        text = re.sub(r"\\[hv]space\*?\s*\{[^}]*\}", " ", text)
        text = re.sub(r"\\(displaystyle|textstyle|allowbreak|nonumber)\b", "", text)
        text = text.replace("\\ensuremath", "")
        # \ifmmode: keep the math branch.
        text = re.sub(r"\\ifmmode(.*?)\\else.*?\\fi", r"\1", text, flags=re.DOTALL)
        text = re.sub(r"\\mathop\s*\{\s*\\operator@font\s*", r"\\operatorname{", text)
        text = text.replace("\\operator@font", "")
        text = re.sub(r"(?<!\\)\$", "", text)  # $...$ nested in \text{} inside math
        text = re.sub(
            r"\\(" + "|".join(sorted(REF_COMMANDS)) + r")\s*\{([^}]*)\}",
            lambda m: reference(m.group(1), m.group(2)),
            text,
        )
        text = re.sub(
            r"\\(cite[a-z]*)\s*(\[[^\]]*\])?\s*\{([^}]*)\}", self.math_cite, text
        )
        text = re.sub(
            r"\\Cl\s*(?:\[([^\]]*)\])?\s*\{([^}]*)\}", self.new_constant, text
        )
        text = re.sub(
            r"\\Cr\s*\{([^}]*)\}", lambda m: CONST_OPEN + m.group(1) + CONST_CLOSE, text
        )
        return " ".join(text.split())

    ################################################################
    def math_cite(self, match: re.Match[str]) -> str:
        """A citation inside math, as \\text{[key, note]}."""
        out: list[str] = []
        self.cite(match.group(0)[len(match.group(1)) + 1 :], 0, out)
        return "\\text{" + out[0] + "}"

    ################################################################
    def new_constant(self, match: re.Match[str]) -> str:
        """\\Cl of the constants package: number a new constant in its family."""
        family = (match.group(1) or "normal").strip()
        symbol = self.defs.constants.get(family, "C")
        value = self.counters.get(f"const:{family}", 0) + 1
        self.counters[f"const:{family}"] = value
        printed = f"{symbol}_{{{value}}}"
        self.constants[match.group(2).strip()] = printed
        return printed

    ################################################################
    def display(self, body: str, wrapper: str, numbered: bool = False) -> str:
        """Write a display formula; number its lines as LaTeX would."""
        lines = split_top_level(body, "\\\\") if wrapper else [body]
        out_lines = []
        for k, line in enumerate(lines):
            labels = re.findall(r"\\label\s*\{([^}]*)\}", line)
            tag = re.search(r"\\tag\*?\s*\{([^}]*)\}", line)
            skip = re.search(r"\\(nonumber|notag)\b", line)
            last = k == len(lines) - 1
            number = None
            if tag:
                number = tag.group(1)
            elif numbered and not skip and (line.strip() or not last):
                number = self.step("equation")
            for key in labels:
                if number is None:
                    self.record_label(key, self.anchor, self.anchor_kind)
                else:
                    self.record_label(key, number, "equation")
            line = re.sub(
                r"^\s*\[[^\]]*\]", "", line
            )  # spacing after \\\\, as in \\\\[2pt]
            clean = self.math(re.sub(r"\\tag\*?\s*\{[^}]*\}", "", line))
            if number is not None:
                clean = f"{clean} \\tag{{{number}}}"
            if clean:
                out_lines.append(clean)
        if wrapper and len(out_lines) > 1:
            joined = " \\\\ ".join(out_lines)
            formula = f"\\begin{{{wrapper}}} {joined} \\end{{{wrapper}}}"
        else:
            formula = " ".join(out_lines)
        return f"\n\n$${formula}$$\n\n"


################################################################
def amsrefs_fields(text: str) -> dict[str, list[str]]:
    """Parse an amsrefs field list; a field may repeat, such as author."""
    fields: dict[str, list[str]] = {}
    for part in split_top_level(text, ","):
        name, _, value = part.partition("=")
        value = value.strip()
        if value.startswith("{") and value.endswith("}"):
            value = value[1:-1]
        if name.strip():
            fields.setdefault(name.strip(), []).append(value)
    return fields


################################################################
def reference(name: str, key: str) -> str:
    """A placeholder for \\ref-like commands, resolved once all labels are known."""
    # Only \cref takes a list; other keys may contain commas.
    keys = key.split(",") if name in {"cref", "Cref"} else [key]
    typed = name in {"cref", "Cref", "autoref"}
    refs = ", ".join(
        (TYPED_OPEN if typed else "") + REF_OPEN + k.strip() + REF_CLOSE for k in keys
    )
    return f"({refs})" if name == "eqref" else refs


################################################################
def find_else_fi(text: str, j: int) -> tuple[int, int, int]:
    """For \\ifmmode at j: return the start and end of the \\else branch and the end."""
    else_match = re.compile(r"\\else\b").search(text, j)
    fi_match = re.compile(r"\\fi\b").search(text, j)
    if fi_match is None:
        return len(text), len(text), len(text)
    if else_match is None or else_match.start() > fi_match.start():
        return fi_match.start(), fi_match.start(), fi_match.end()
    return else_match.end(), fi_match.start(), fi_match.end()


################################################################
def format_value(value: int, style: str | None) -> str:
    """Print a counter value as a number, a letter or a roman numeral."""
    if style in {"Alph", "alph"} and 1 <= value <= 26:
        letter = chr(64 + value)
        return letter if style == "Alph" else letter.lower()
    if style in {"Roman", "roman"} and value > 0:
        numerals = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ]
        out = ""
        for size, numeral in numerals:
            while value >= size:
                out += numeral
                value -= size
        return out if style == "Roman" else out.lower()
    return str(value)


################################################################
def accent(base: str, name: str) -> str:
    """Put an accent on the first letter of base."""
    if not base:
        return ""
    if base[0] == "\u0131":
        base = "i" + base[1:]
    return unicodedata.normalize("NFC", base[0] + ACCENTS[name] + base[1:])


################################################################
def resolve(text: str, converter: Converter) -> str:
    """Replace the \\ref and \\cite placeholders with numbers and labels."""

    ################################################################
    def ref(match: re.Match[str]) -> str:
        typed, key = match.group(1), match.group(2)
        if not converter.labels.get(key):
            converter.warnings.append(f"unresolved reference {key}")
            return "?"
        number, kind = converter.labels[key], converter.label_kinds.get(key, "")
        if typed and kind == "equation":
            return f"({number})"
        if typed and kind and kind != "item":
            return f"{kind} {number}"
        return number

    ################################################################
    def constant(match: re.Match[str]) -> str:
        key = match.group(1).strip()
        if key not in converter.constants:
            converter.warnings.append(f"unresolved constant {key}")
        return converter.constants.get(key, "C_{?}")

    ################################################################
    def cite(match: re.Match[str]) -> str:
        return converter.bibliography.get(match.group(1), match.group(1))

    text = re.sub(f"({TYPED_OPEN})?{REF_OPEN}(.*?){REF_CLOSE}", ref, text)
    text = re.sub(f"{CONST_OPEN}(.*?){CONST_CLOSE}", constant, text)
    return re.sub(CITE_OPEN + "(.*?)" + CITE_CLOSE, cite, text)


################################################################
def tidy(text: str) -> str:
    """Join lines into paragraphs, drop acknowledgements, squeeze whitespace."""
    blocks = []
    skipping = 0
    for raw in re.split(r"\n\s*\n", text):
        block = " ".join(raw.split("\n"))
        block = re.sub(r"[ \t]+", " ", block).strip()
        block = "\n".join(part.strip() for part in block.split(LINE) if part.strip())
        if not block:
            continue
        heading = re.match(r"(#+) ", block)
        if heading:
            level = len(heading.group(1))
            if skipping and level <= skipping:
                skipping = 0
            if re.search(r"acknowledg|funding", block, re.IGNORECASE):
                skipping = level
                continue
        elif re.match(r"\*\*Acknowledg", block, re.IGNORECASE):
            continue
        if not skipping:
            blocks.append(block)
    return "\n\n".join(blocks) + "\n"


################################################################
def convert_source(
    source: Path,
    label: str | None = None,
    fallback_title: str | None = None,
    authors_override: str | None = None,
) -> tuple[str, list[str]]:
    """Convert the source folder; return the Markdown and any warnings."""
    main = find_main(source)
    raw = strip_comments(main.read_text(encoding="utf-8", errors="replace"))
    text = inline_inputs(raw, main.parent, source)
    if re.search(r"\\bibliography\s*\{", text) and "thebibliography" not in text:
        bbl = sorted(source.rglob("*.bbl"))
        if bbl:
            bib_text = strip_comments(
                bbl[0].read_text(encoding="utf-8", errors="replace")
            )
            text = re.sub(
                r"\\bibliography\s*\{[^}]*\}", lambda _: bib_text, text, count=1
            )
    text, defs = parse_definitions(text)
    text = expand_macros(text, defs.macros)
    start = text.find("\\begin{document}")
    end = text.rfind("\\end{document}")
    preamble = text[:start] if start >= 0 else ""
    body = text[start + len("\\begin{document}") : end if end > start else len(text)]
    converter = Converter(defs)
    title = authors = ""
    title_match = re.search(r"\\title\b", text)
    if title_match:
        k = skip_arguments(text, title_match.end(), 1, 0)
        raw_title = read_argument(text, k)[0]
        title = " ".join(converter.convert(raw_title).replace(LINE, " ").split())
    names = []
    for author in re.finditer(r"\\author\b", text):
        k = skip_arguments(text, author.end(), 1, 0)
        for part in re.split(r"\\and\b", read_argument(text, k)[0]):
            # A block of name, affiliation and address lines: keep the name.
            first = converter.convert(part).split(LINE)[0]
            names.append(" ".join(first.split()).strip(" ,"))
    authors = authors_override or ", ".join(n for n in names if n)
    title = title or (fallback_title or "")
    abstract = ""
    pre_abstract = re.search(r"\\begin\{abstract\}", preamble)
    if pre_abstract:
        end_abs, _ = find_environment_end(preamble, pre_abstract.end(), "abstract")
        abstract = (
            f"**Abstract.** {converter.convert(preamble[pre_abstract.end() : end_abs])}"
        )
    content = converter.convert(body)
    for definition in sorted(defs.unsupported):
        converter.warnings.append(f"definition not understood: {definition}")
    leftover = re.findall(
        r"\\(newkeycommand|newconstantfamily|ifmmode|commandkey)\b", content
    )
    for word in sorted(set(leftover)):
        converter.warnings.append(f"left in the output: \\{word}")
    head = [f"# {title}" if title else "", authors, label or "", abstract]
    markdown = tidy(resolve("\n\n".join(head) + "\n\n" + content, converter))
    return markdown, sorted(set(converter.warnings))


# --- Entry point --- #


################################################################
def main() -> int:
    """Run the converter from the command line."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "source", type=Path, help="folder with the unpacked LaTeX source"
    )
    parser.add_argument("output", type=Path, help="Markdown file to write")
    parser.add_argument(
        "--source-label",
        dest="label",
        help="one line naming the source, written under the authors",
    )
    parser.add_argument(
        "--title", help="title to use when the source sets none with \\title"
    )
    parser.add_argument(
        "--authors", help="author line to use instead of the one from the source"
    )
    args = parser.parse_args()
    markdown, warnings = convert_source(
        args.source, args.label, args.title, args.authors
    )
    args.output.write_text(markdown, encoding="utf-8")
    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
