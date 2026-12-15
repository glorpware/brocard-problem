"""Inspect the pinned source files for the proposed proof of E8.1.

Run with the lean directory of openai/math at d8a83e95f278.
Reads text and optionally Git trees. Does not invoke Lean or contact a server.
"""

# --- Imports --- #
import argparse
import hashlib
import re
import subprocess
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from graphlib import TopologicalSorter
from pathlib import Path

# --- Configuration --- #
BEAL = "OAI.NumberTheory.Beal."
ROOTS = (
    BEAL + "Cyclic.Bridge",
    BEAL + "Cyclic.LocalEstimate",
    BEAL + "SpectralBound.Inequality",
)
JET_ROOTS = (BEAL + "Jets.FontaineWitt", BEAL + "Jets.FontaineDual")
INTERFACE = (BEAL + "Cyclic.Global", BEAL + "Cyclic.Local")
MATHLIB = (
    "d13f23b723b8a846827a245b89c10fc7d3f11612",
    "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
)
METADATA = (
    "lean-toolchain",
    "lake-manifest.json",
    "lakefile.lean",
    "ComparatorChallenges/Beal.json",
    "OAI/NumberTheory/Beal/Main.lean",
)
IMPORT = re.compile(
    r"(?:(?:public|private|meta) +)*import +(?:all +)?"
    r"([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)"
)
# Conservative text screen, including strings and comments. Inspect every hit.
REVIEW = re.compile(
    r"\b(?:sorry|admit|sorryAx|axiom|native_decide|ofReduce\w*|implemented_by|unsafe|"
    r"run_tac|run_elab|trustCompiler|mkSorry|addDecl|extern|initialize|skipKernelTC|"
    r"opaque|partial +def)\b"
)
SOURCE_DIGEST = "c759f6a941ddad461189dea51eeb7c0ad20e9c3ea792967cacfa5bcf736a8805"


# --- Source graph --- #


################################################################
@dataclass(frozen=True)
class Sources:
    """Reachable OAI files, upstream dependencies and lines for manual review."""

    edges: dict[str, tuple[str, ...]]
    hashes: dict[str, str]
    references: frozenset[str]
    hits: tuple[tuple[str, int, str], ...]


################################################################
def imports(text: str) -> tuple[str, ...]:
    """Recognize the single-line import forms in this particular source revision."""
    names = []
    for line in text.splitlines():
        if "import" not in line.split():
            continue
        candidate = line.strip()
        match = IMPORT.fullmatch(candidate)
        if match:
            names.append(match[1])
        elif re.match(r"^(?:public|private|meta|import)\b", candidate):
            raise ValueError(f"unexpected import syntax {candidate!r}")
    return tuple(names)


################################################################
def module_path(module: str) -> str:
    """Convert a dotted module name to its relative source path."""
    if not all(part.isidentifier() for part in module.split(".")):
        raise ValueError(f"invalid module name {module!r}")
    return module.replace(".", "/") + ".lean"


################################################################
def source_graph(root: Path, roots: Iterable[str]) -> Sources:
    """Trace imports as far as the Mathlib and Lean boundaries."""
    pending = list(roots)
    edges: dict[str, tuple[str, ...]] = {}
    hashes: dict[str, str] = {}
    references: set[str] = set()
    hits = []
    while pending:
        module = pending.pop()
        if module in edges:
            continue
        if module.startswith(("Mathlib.", "Lean.")):
            references.add(module)
            continue
        if not module.startswith("OAI."):
            raise ValueError(f"unknown package for {module}")
        path = module_path(module)
        data = (root / path).read_bytes()
        text = data.decode()
        hashes[path] = hashlib.sha256(data).hexdigest()
        edges[module] = imports(text)
        pending.extend(edges[module])
        for number, line in enumerate(text.splitlines(), 1):
            if REVIEW.search(line):
                hits.append((module, number, line.strip()))
    # Force cycle detection without running any source file.
    tuple(TopologicalSorter(edges).static_order())
    return Sources(edges, hashes, frozenset(references), tuple(sorted(hits)))


################################################################
def fingerprint(hashes: dict[str, str]) -> str:
    """Bind each sorted relative path to its raw file digest."""
    manifest = "".join(f"{hashes[p]}  {p}\n" for p in sorted(hashes))
    return hashlib.sha256(manifest.encode()).hexdigest()


################################################################
def reachable(graph: Sources, roots: Iterable[str]) -> set[str]:
    """Count shared modules once and leave external modules out."""
    seen: set[str] = set()
    pending = list(roots)
    while pending:
        node = pending.pop()
        if node not in seen:
            seen.add(node)
            pending.extend(n for n in graph.edges[node] if n in graph.edges)
    return seen


# --- Checks --- #


################################################################
def source_fingerprint(root: Path, graph: Sources) -> str:
    """Include the pin, build files, challenge and upstream application."""
    hashes = dict(graph.hashes)
    for path in METADATA:
        hashes[path] = hashlib.sha256((root / path).read_bytes()).hexdigest()
    return fingerprint(hashes)


################################################################
def verify_paths(git_dir: Path, graph: Sources) -> None:
    """Check module names at both Mathlib revisions without changing a checkout."""
    paths = {module_path(m) for m in graph.references if m.startswith("Mathlib.")}
    for rev in MATHLIB:
        files = subprocess.check_output(
            ["git", "-C", str(git_dir), "ls-tree", "-r", "--name-only", rev, "Mathlib"],
            text=True,
            env={"GIT_ALLOW_PROTOCOL": "file", "GIT_NO_LAZY_FETCH": "1"},
        )
        missing = paths.difference(files.splitlines())
        if missing:
            raise ValueError(f"{rev} missing {sorted(missing)}")
        print(rev, len(paths), "import paths present")


################################################################
def main() -> None:
    """Check the pinned input and report the distinct layers and review lines."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--mathlib-git", type=Path)
    parser.add_argument("--list", action="store_true", help="only print OAI paths")
    args = parser.parse_args()
    graph = source_graph(args.root, ROOTS)
    digest = source_fingerprint(args.root, graph)
    if digest != SOURCE_DIGEST:
        raise ValueError(f"source mismatch, observed SHA-256 {digest}")
    if args.list:
        print("\n".join(sorted(graph.hashes)))
        return
    print("SHA-256", digest)
    for roots in (INTERFACE, JET_ROOTS, *((m,) for m in ROOTS), ROOTS):
        print(" + ".join(roots), len(reachable(graph, roots)))
    print("OAI modules", len(graph.edges))
    print(
        "Direct external imports",
        dict(Counter(name.split(".")[0] for name in sorted(graph.references))),
    )
    if args.mathlib_git is not None:
        verify_paths(args.mathlib_git, graph)
    print("Text matches for manual review including comments")
    for module, number, line in graph.hits:
        print(module, number, line)
    print("No Lean elaboration or axiom checks.")


if __name__ == "__main__":
    main()
