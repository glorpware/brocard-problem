"""Small runs of the experiment scripts, checked against facts known by hand."""

# --- Imports --- #
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

from brocard_tools.datasets import write_dataset
from brocard_tools.numbers import factorial_valuation, primes_up_to

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


################################################################
def run_script(relative: str, limit: int, output: Path) -> list[sqlite3.Row]:
    """Run a script up to `limit` and return the rows it wrote."""
    subprocess.run(
        [sys.executable, str(SCRIPTS / relative), "--limit", str(limit),
         "--output", str(output)],
        check=True,
        capture_output=True,
    )  # fmt: skip
    connection = sqlite3.connect(output)
    connection.row_factory = sqlite3.Row
    rows = connection.execute("SELECT * FROM results ORDER BY n").fetchall()
    connection.close()
    return rows


################################################################
def test_number_helpers() -> None:
    """Primes and factorial valuations match small hand values."""
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert primes_up_to(1) == []
    assert factorial_valuation(10, 2) == 8
    assert factorial_valuation(10, 5) == 2


################################################################
def test_datasets_are_never_overwritten(tmp_path: Path) -> None:
    """Writing to an existing database is refused."""
    path = tmp_path / "x.sqlite3"
    write_dataset(path, [("n", "INTEGER")], [(1,)], {})
    with pytest.raises(FileExistsError):
        write_dataset(path, [("n", "INTEGER")], [(2,)], {})


################################################################
def test_character_sieve_small(tmp_path: Path) -> None:
    """Up to 40 the squares are 4, 5, 7 and full rank excludes 8, 9, 13, 27."""
    rows = run_script("modular/character_sieve.py", 40, tmp_path / "c.sqlite3")
    assert [r["n"] for r in rows if r["exact_square"]] == [4, 5, 7]
    assert [r["n"] for r in rows if r["nullity"] == 0] == [8, 9, 13, 27]


################################################################
def test_pell_experiment_small(tmp_path: Path) -> None:
    """The known solutions appear with Pell index 1, 1 and 2."""
    rows = run_script("arithmetic/pell_fundamental.py", 40, tmp_path / "p.sqlite3")
    found = {r["n"]: r["pell_index"] for r in rows if r["state"] == "solution"}
    assert found == {4: 1, 5: 1, 7: 2}


################################################################
def test_both_pell_scans_agree(tmp_path: Path) -> None:
    """The two stopping tests find the same fundamental solutions."""
    direct = run_script("arithmetic/pell_fundamental.py", 60, tmp_path / "a.sqlite3")
    quotient = run_script("arithmetic/pell_quotient.py", 60, tmp_path / "b.sqlite3")
    assert [(r["fundamental_x"], r["fundamental_y"]) for r in direct] == [
        (r["x1_within_bound"], r["y1_within_bound"]) for r in quotient
    ]


################################################################
def test_dataset_runner_converts_and_compares(tmp_path: Path) -> None:
    """A script's CSV becomes a table, compared with the reference file."""
    scripts, reference = tmp_path / "scripts", tmp_path / "reference"
    scripts.mkdir()
    reference.mkdir()
    (scripts / "make.py").write_text(
        "open('t.csv', 'w').write('n,big\\n1,' + '9' * 30 + '\\n')\n"
    )
    (reference / "t.csv").write_text("n,big\n1," + "9" * 30 + "\n")
    done = subprocess.run(
        [sys.executable, str(SCRIPTS / "run_dataset.py"), "--scripts", str(scripts),
         "--output", str(tmp_path / "out"), "--reference", str(reference), "make.py"],
        check=True,
        capture_output=True,
        text=True,
    )  # fmt: skip
    assert "equals the reference CSV" in done.stdout
    connection = sqlite3.connect(tmp_path / "out" / "out.sqlite3")
    assert connection.execute("SELECT big FROM t").fetchone()[0] == "9" * 30
    connection.close()


################################################################
def test_half_certificate_verifier_rejects_a_wrong_row(tmp_path: Path) -> None:
    """A true nonresidue certificate passes and a false one fails."""
    for name, n, expected in (("good", 2, 0), ("bad", 4, 1)):
        database = tmp_path / f"{name}.sqlite3"
        connection = sqlite3.connect(database)
        with connection:
            connection.execute("CREATE TABLE certificates (n INTEGER, p INTEGER)")
            connection.execute("INSERT INTO certificates VALUES (?, 7)", (n,))
        connection.close()
        done = subprocess.run(
            [sys.executable, str(SCRIPTS / "modular/verify_half.py"), str(database)],
            capture_output=True,
            check=False,
        )
        assert done.returncode == expected
