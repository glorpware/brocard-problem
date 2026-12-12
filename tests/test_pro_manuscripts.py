"""Regress three failures in the submitted PRO-02, PRO-03 and PRO-06 programs."""

# --- Imports --- #
import hashlib
import re
import subprocess
import sys
from pathlib import Path

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[1]
RESEARCH = Path("docs/research")
UNITS = RESEARCH / "2026-12-12-pro-02-fundamental-unit.md"
CHAIN = RESEARCH / "2026-12-12-pro-03-binomial-pell.md"


# Only the reviewed snippets may run as part of the test suite.
COUPLED_HASH = "cdcd513c54a2e3bbf8cda9ac9386fa7728dbc6c8261f71e9399f8f31b9ba11ee"
RETURN_HASH = "3b76f31af8f822cc3beb3f1dd866a29a15fcf60fb7d5650010c4dfd008d1d77d"
EXTRACT_HASH = "3dc8b44c60ef3af7486e9bfd1e113b7f23135bedca109648803621925973f2dd"


# --- Helpers --- #


################################################################
def run_python(source: str, folder: Path) -> subprocess.CompletedProcess[str]:
    """Exercise reviewed snippets without relying on the local environment."""
    return subprocess.run(
        [sys.executable, "-I", "-B", "-"],
        input=source,
        cwd=folder,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )


# --- Tests --- #


################################################################
def test_short_prediction_raises(tmp_path: Path) -> None:
    """The first two coefficients of powers of 3 + 2√2 are 2 and 12."""
    text = (ROOT / UNITS).read_text()
    program = text.split("```python\n", 1)[1].split("\n```", 1)[0]
    assert hashlib.sha256(program.encode()).hexdigest() == RETURN_HASH
    reference = run_python(program, tmp_path)
    assert reference.returncode == 0, reference.stderr
    assert "3672 comparisons" in reference.stdout
    # Deliberately predict a return modulo 4 one power before the actual return.
    formula = "predicted = 1 << max(0, j - valuation(b, 2))"
    assert program.count(formula) == 1
    perturbed = program.replace(
        formula,
        formula + "\n            if (D, j) == (2, 2):\n                predicted = 1",
    )
    failure = run_python(perturbed, tmp_path)
    assert failure.returncode != 0
    assert "AssertionError" in failure.stderr
    assert "3672 comparisons" not in failure.stdout


################################################################
def test_all_pell_programs_extracted(tmp_path: Path) -> None:
    """Check the heredoc against all eight programs including the follow-up."""
    report = (ROOT / CHAIN).read_text()
    (tmp_path / RESEARCH).mkdir(parents=True)
    (tmp_path / CHAIN).write_text(report)
    extract = report.split("<<'EXTRACT'\n", 1)[1].split("\nEXTRACT\n", 1)[0]
    assert hashlib.sha256(extract.encode()).hexdigest() == EXTRACT_HASH
    result = run_python(extract, tmp_path)
    assert result.returncode == 0, result.stderr
    paths = list(tmp_path.glob("*.py"))
    assert len(paths) == 8
    programs = re.findall(r"^```python\n(.*?)^```$", report, re.M | re.S)
    assert sorted(p.read_text() for p in paths) == sorted(programs)
    assert (tmp_path / "extension_support.py").is_file()


################################################################
def test_coupled_inertia_beyond_scan(tmp_path: Path) -> None:
    """The first common return of 3, 5, 7 and 11 is 1155, outside the short scan."""
    text = (ROOT / RESEARCH / "2026-12-12-pro-06-automorphic.md").read_text()
    section = text.split("for mask in range(1 << len(residuals))", 1)[0]
    suffix = text[len(section) :].split("control = 224", 1)[0]
    fragment = section.rsplit("local_checks = 0\n", 1)[1] + suffix
    assert hashlib.sha256(fragment.encode()).hexdigest() == COUPLED_HASH
    setup = "from math import gcd, prod\nSETS = [(3, 5, 7, 11)]\nlocal_checks = 0\n"
    reference = run_python(setup + fragment, tmp_path)
    assert reference.returncode == 0, reference.stderr
    # Off by one only for the full set. No test at indices 1..150 sees it.
    perturbed = fragment.replace(
        "r = prod(surviving)", "r = prod(surviving) + int(mask == 15)"
    )
    result = run_python(setup + perturbed, tmp_path)
    assert result.returncode != 0
    assert "AssertionError" in result.stderr
