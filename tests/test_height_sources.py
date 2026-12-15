"""Test the offline source comparison for H on controlled inputs."""

# --- Imports --- #
import hashlib
import runpy
import subprocess
import sys
from graphlib import CycleError
from pathlib import Path

import pytest

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/geometry/height_sources.py"
AUDIT = runpy.run_path(str(SCRIPT))
DRAFTS = ROOT / "lean/drafts/ConditionalHeight"


# --- Inputs --- #
################################################################
def write(root: Path, path: str, text: str) -> None:
    """Create one small source file under an isolated test folder."""
    target = root / path
    target.parent.mkdir(exist_ok=True, parents=True)
    target.write_text(text, encoding="utf8")


################################################################
def local_imports(entry: str, *, tree: str = "ConditionalHeight") -> set[str]:
    """Follow every local import, stopping at upstream package boundaries."""
    pending = [f"drafts.{tree}.{entry}"]
    seen: set[str] = set()
    while pending:
        module = pending.pop()
        if module in seen:
            continue
        seen.add(module)
        if module.startswith(("OAI.", "Mathlib.", "Lean.")) or module == "Mathlib":
            continue
        path = ROOT / "lean" / AUDIT["module_path"](module)
        pending.extend(AUDIT["imports"](path.read_text(encoding="utf8")))
    return seen


################################################################
def test_proof_boundaries() -> None:
    """Keep the conditional proof independent and distinguish G from its proof."""
    conditional = local_imports("Classification")
    cyclic = local_imports("Cyclic")
    witness = local_imports("SourceClassification")
    jets = local_imports("Normalized")
    assert not any(m.startswith("OAI.") for m in conditional)
    assert {m for m in cyclic if m.startswith("OAI.")} == set(AUDIT["INTERFACE"])
    assert not any(m.startswith("Brocard.") for m in cyclic)
    assert conditional | cyclic <= witness
    assert {m for m in witness if m.startswith("OAI.")} == set(AUDIT["ROOTS"]) | set(
        AUDIT["INTERFACE"]
    )
    assert {m for m in jets if m.startswith("OAI.")} == set(AUDIT["JET_ROOTS"])
    assert "Brocard.Geometry.AbcFiniteness" in local_imports("AbcTrace")
    assert not any(m.startswith("Brocard.Geometry.") for m in witness)
    assert "drafts.ConditionalHeight.Normalized" not in witness
    assert "Brocard.Problem.CertifiedSieve" in conditional


################################################################
def test_trace_classification_imports() -> None:
    """Check file dependencies. The later Lean audit inspects proof terms."""
    quarter = local_imports("Quarter", tree="TraceClassification")
    large = local_imports("Factorial", tree="TraceClassification")
    conditional = local_imports("Classification", tree="TraceClassification")
    witness = local_imports("Source", tree="TraceClassification")
    assert quarter < large < conditional < witness
    assert "drafts.ConditionalHeight.TraceCriterion" in quarter
    assert "drafts.ConditionalHeight.Analytic" in large - quarter
    assert "Brocard.Problem.CertifiedSieve" in conditional - large
    assert not any(m.startswith("OAI.") for m in conditional)
    assert witness == conditional | local_imports("Upstream") | {
        "drafts.TraceClassification.Source"
    }
    assert witness.isdisjoint(
        {
            "Brocard.Arithmetic.ConsecutiveFactors",
            "Brocard.Geometry.AbcFiniteness",
            "drafts.ConditionalHeight.Large",
            "drafts.ConditionalHeight.Classification",
            "drafts.ConditionalHeight.SourceClassification",
            "drafts.ConditionalHeight.Normalized",
        }
    )


################################################################
def test_interface_and_witness_imports() -> None:
    """The audited interfaces are the exact direct external imports of each draft."""
    for name, group in [
        ("Cyclic", "INTERFACE"),
        ("Upstream", "ROOTS"),
        ("Normalized", "JET_ROOTS"),
    ]:
        text = (DRAFTS / f"{name}.lean").read_text()
        imports = AUDIT["imports"](text)
        assert {m for m in imports if m.startswith("OAI.")} == set(AUDIT[group])
    for path in DRAFTS.glob("*.lean"):
        if path.stem not in {"Cyclic", "Upstream", "Normalized"}:
            assert not any(
                m.startswith("OAI.") for m in AUDIT["imports"](path.read_text())
            )
    assert (
        "global_of_spectral @Spectral.inequality localBridge"
        in (DRAFTS / "Upstream.lean").read_text()
    )


################################################################
def test_unknown_imports_and_missing_files(tmp_path: Path) -> None:
    """Incomplete or unfamiliar source trees must fail visibly."""
    with pytest.raises(FileNotFoundError):
        AUDIT["source_graph"](tmp_path, ["OAI.Entry"])
    for bad in ("OAI..Bad", "../OAI", "OAI./tmp"):
        with pytest.raises(ValueError, match="invalid module"):
            AUDIT["module_path"](bad)
    with pytest.raises(ValueError, match="import syntax"):
        AUDIT["imports"]("public import OAI.Foo OAI.Bar")
    write(tmp_path, "OAI/Entry.lean", "import Unseen.Package")
    with pytest.raises(ValueError, match="unknown package"):
        AUDIT["source_graph"](tmp_path, ["OAI.Entry"])
    write(tmp_path, "OAI/Entry.lean", "import OAI.Entry")
    with pytest.raises(CycleError):
        AUDIT["source_graph"](tmp_path, ["OAI.Entry"])


################################################################
def test_diamond_and_screening(tmp_path: Path) -> None:
    """Keep one shared child, both external roots and comments for manual review."""
    write(tmp_path, "OAI/A.lean", "module\npublic import OAI.B\nmeta import OAI.C")
    write(tmp_path, "OAI/B.lean", "import all OAI.D\nimport Mathlib.Data.Nat.Basic")
    write(tmp_path, "OAI/C.lean", "import OAI.D\nimport Lean.Elab.Tactic.ElabTerm")
    write(tmp_path, "OAI/D.lean", "-- axiom check\ntheorem gap : False := by sorry\n")
    write(tmp_path, "OAI/E.lean", "import Unseen.Package")
    graph = AUDIT["source_graph"](tmp_path, ["OAI.A"])
    assert len(graph.edges) == 4
    assert AUDIT["reachable"](graph, ["OAI.A"]) == set(graph.edges)
    assert not AUDIT["imports"]("-- import OAI.Entry")
    assert AUDIT["reachable"](graph, ["OAI.B"]) == {"OAI.B", "OAI.D"}
    assert graph.references == {"Mathlib.Data.Nat.Basic", "Lean.Elab.Tactic.ElabTerm"}
    assert graph.hits == (
        ("OAI.D", 1, "-- axiom check"),
        ("OAI.D", 2, "theorem gap : False := by sorry"),
    )


################################################################
def test_raw_bytes_and_paths(tmp_path: Path) -> None:
    """Bind both the declaration files and build metadata to the manifest digest."""
    paths = [AUDIT["module_path"](name) for name in AUDIT["ROOTS"]]
    paths.extend(AUDIT["METADATA"])
    digest = hashlib.sha256()
    for path in sorted(paths):
        write(tmp_path, path, "module\n")
        hashed = hashlib.sha256(b"module\n").hexdigest()
        digest.update(f"{hashed}  {path}\n".encode())
    graph = AUDIT["source_graph"](tmp_path, AUDIT["ROOTS"])
    original = AUDIT["source_fingerprint"](tmp_path, graph)
    assert original == digest.hexdigest()
    write(tmp_path, "lean-toolchain", "module\r\n")
    assert AUDIT["source_fingerprint"](tmp_path, graph) != original
    result = subprocess.run(
        [sys.executable, "-I", "-O", str(SCRIPT), str(tmp_path), "--list"],
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )
    assert result.returncode != 0
    assert "source mismatch" in result.stderr
    assert not result.stdout


################################################################
def test_mathlib_path_check(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Test both pins, including failure of the second after a successful first."""
    write(tmp_path, "OAI/A.lean", "import Mathlib.Required")
    graph = AUDIT["source_graph"](tmp_path, ["OAI.A"])
    seen: list[str] = []

    ################################################################
    def ls_tree(args: list[str], *, text: bool, env: dict[str, str]) -> str:
        """Represent a repository with a path missing from the second revision."""
        assert text
        assert args[:4] == ["git", "-C", str(tmp_path), "ls-tree"]
        assert env["GIT_NO_LAZY_FETCH"] == "1"
        seen.append(args[-2])
        return "Mathlib/Required.lean" if len(seen) == 1 else ""

    monkeypatch.setattr(subprocess, "check_output", ls_tree)
    with pytest.raises(ValueError, match="missing"):
        AUDIT["verify_paths"](tmp_path, graph)
    assert tuple(seen) == AUDIT["MATHLIB"]


# --- Isolated compatibility changes --- #
################################################################
def test_port_boundaries(tmp_path: Path) -> None:
    """A matching digest alone cannot authorize a new input or changed interface."""
    first, second = AUDIT["INTERFACE"]
    top = AUDIT["ROOTS"][0]
    top_path = AUDIT["module_path"](top)
    child = "OAI.Helper"
    entry = f"import {first}\nimport {second}\nimport {child}\n"
    write(tmp_path, top_path, entry)
    write(tmp_path, AUDIT["module_path"](first), "import OAI.Base\n")
    write(tmp_path, AUDIT["module_path"](second), "module\n")
    write(tmp_path, "OAI/Base.lean", "module\n")
    write(tmp_path, "OAI/Helper.lean", "import Mathlib.Original\n")

    graph = AUDIT["source_graph"]
    original = graph(tmp_path, [top])
    write(tmp_path, "OAI/Helper.lean", "import Mathlib.Added\n")
    port = graph(tmp_path, [top])
    digest = AUDIT["fingerprint"](port.hashes)
    AUDIT["verify_port"](original, port, digest)
    with pytest.raises(ValueError, match="port mismatch"):
        AUDIT["verify_port"](original, original, digest)
    write(tmp_path, top_path, entry.replace(f"import {child}\n", ""))
    with pytest.raises(ValueError, match="module set"):
        AUDIT["verify_port"](original, graph(tmp_path, [top]), digest)
    write(tmp_path, top_path, entry + f"import {child}\n")
    with pytest.raises(ValueError, match="dependencies"):
        AUDIT["verify_port"](original, graph(tmp_path, [top]), digest)
    write(tmp_path, top_path, entry)
    write(tmp_path, "OAI/Base.lean", "module\r\n")
    changed = graph(tmp_path, [top])
    with pytest.raises(ValueError, match=r"changed interface in OAI\.Base"):
        AUDIT["verify_port"](original, changed, AUDIT["fingerprint"](changed.hashes))
