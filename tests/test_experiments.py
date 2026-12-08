"""Small runs of the experiment scripts, checked against facts known by hand."""

# --- Imports --- #
import csv
import math
import sqlite3
import subprocess
import sys
from collections import Counter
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


################################################################
def test_shift_scan_matches_a_direct_search(tmp_path: Path) -> None:
    """The sieve finds each distance's least obstructing prime."""
    output = tmp_path / "h.csv"
    subprocess.run(
        [sys.executable, str(SCRIPTS / "modular/shift_scan.py"), "--through", "500",
         "--output", str(output)],
        check=True,
        capture_output=True,
    )  # fmt: skip
    primes = [p for p in range(3, 1000, 2) if all(p % q for q in range(3, p, 2))]

    def least(c: int) -> int:
        for p in primes:
            squares = {j * j % p for j in range(p)}
            if (c - 1) % p not in squares and (c + 1) % p not in squares:
                return p
        return 0

    with output.open(newline="") as handle:
        table = {
            (r["signed_direction"], int(r["least_obstructing_prime"])): int(r["count"])
            for r in csv.DictReader(handle)
        }
    expected = Counter(
        (name, least(sign * c))
        for name, sign in (("-", -1), ("+", 1))
        for c in range(2, 501)
    )
    assert table == dict(expected)


################################################################
def test_terminal_rank_matches_a_direct_rank(tmp_path: Path) -> None:
    """The incremental symbol masks give the same ranks as rebuilding each matrix."""
    output = tmp_path / "r.csv"
    subprocess.run(
        [sys.executable, str(SCRIPTS / "modular/terminal_rank.py"), "--through", "200",
         "--also", "311", "--output", str(output)],
        check=True,
        capture_output=True,
    )  # fmt: skip
    with output.open(newline="") as handle:
        rows = [tuple(int(v) for v in r.values()) for r in csv.DictReader(handle)]
    primes = [p for p in range(2, 312) if all(p % q for q in range(2, p))]
    for n, columns, count, rank in rows:
        cols = [q for q in primes if n < 3 * q and 2 * q <= n]
        vectors = [
            sum(1 << i for i, q in enumerate(cols) if pow(q, (p - 1) // 2, p) == p - 1)
            for p in primes
            if n < 2 * p and p <= n and p % 4 == 1
        ]
        basis: dict[int, int] = {}
        for vector in vectors:
            while vector:
                if vector.bit_length() not in basis:
                    basis[vector.bit_length()] = vector
                    break
                vector ^= basis[vector.bit_length()]
        assert (columns, count, rank) == (len(cols), len(vectors), len(basis)), n


################################################################
def test_frontier_search_primes_and_witnesses() -> None:
    """The search's primality and factoring agree with a sieve; witnesses are right."""
    sys.path.insert(0, str(SCRIPTS / "probability"))
    try:
        import frontier_search
    finally:
        sys.path.pop(0)
    primes = set(primes_up_to(5000))
    assert {n for n in range(5001) if frontier_search.is_prime(n)} == primes
    for n in range(2, 2000):
        factors = frontier_search.factorize(n)
        assert math.prod(p**e for p, e in factors.items()) == n
        assert set(factors) <= primes
    for n, (p, residue) in frontier_search.find_witnesses(1000, 20).items():
        assert residue == (math.factorial(n) + 1) % p
        assert residue not in {x * x % p for x in range(p)}


################################################################
def test_wilson_methods_agree_on_a_small_range() -> None:
    """Both Wilson programs match the definition computed directly."""
    sys.path.insert(0, str(SCRIPTS / "generalized"))
    try:
        import check_wilson
        import wilson_residues
    finally:
        sys.path.pop(0)
    direct = [
        (p, w)
        for p in primes_up_to(600)
        if (w := (math.factorial(p - 1) + 1) // p % p) in (0, 1)
    ]
    assert wilson_residues.special_primes(600) == direct
    assert check_wilson.special_primes(600, 17) == direct


################################################################
def test_prime_strip_scans_match_brute_force() -> None:
    """Both directions find exactly the pairs where q^3 divides n! + shift."""
    sys.path.insert(0, str(SCRIPTS / "gamma"))
    try:
        import band_scan
        import reverse_scan
    finally:
        sys.path.pop(0)
    expected = {
        (n, sign * q)
        for q in primes_up_to(400)
        for n in range(max(8, q), min(400, 2 * q - 1) + 1)
        for sign in (-1, 1)
        if (math.factorial(n) + sign * q) % q**3 == 0
    }
    assert expected
    assert set(band_scan.scan(400)) == expected
    assert reverse_scan.scan(400) == expected


################################################################
def test_example_checker() -> None:
    """The power search finds 3! + 2 = 8."""
    sys.path.insert(0, str(SCRIPTS / "gamma"))
    try:
        import check_example
    finally:
        sys.path.pop(0)
    assert check_example.search(7, 1) == [(3, 1, 3)]


################################################################
def test_distance_scripts_agree_with_brute_force() -> None:
    """Cube and square-window helpers match direct small searches."""
    sys.path.insert(0, str(SCRIPTS / "distances"))
    try:
        import cube_checks
        import square_windows
    finally:
        sys.path.pop(0)
    assert cube_checks.slope_equalities(60) == [(7, 17)]
    assert cube_checks.small_solutions(30) == [
        (3, 2, 2),
        (4, 3, 3),
        (5, 5, 5),
        (6, 9, 9),
    ]
    assert cube_checks.table_screen(20_000) == cube_checks.sieve_screen(20_000)
    sieved = square_windows.scan(30, square_windows.primes_from(31, 8))
    assert sieved == square_windows.scan(30, [])


################################################################
def test_prime_screen_matches_direct_filtering() -> None:
    """The wheel finds the same survivors as testing every integer."""
    sys.path.insert(0, str(SCRIPTS / "distances"))
    try:
        import power_screens
    finally:
        sys.path.pop(0)
    limit, degree = 600_000, 5
    # The replay screen's own conditions, applied to every odd integer in range.
    moduli = [
        r
        for r in range(2 * degree + 1, 4000, 2 * degree)
        if power_screens.is_prime_trial(r)
    ][:43]
    images = [(r, {pow(a, degree, r) for a in range(1, r)}) for r in moduli]
    survivors = sum(
        all(x % r in image for r, image in images)
        for x in range(power_screens.FLOOR + 1, limit + 1, 2)
    )
    assert power_screens.replay(degree, limit)[2] == survivors
    for n in range(2, 3000):
        assert power_screens.is_prime_miller_rabin(n) == (
            power_screens.is_prime_trial(n)
        )


################################################################
def test_even_power_roots_and_divisibility_search() -> None:
    """Both root routines are floor roots, and both search directions agree."""
    sys.path.insert(0, str(SCRIPTS / "side"))
    try:
        import even_checks
    finally:
        sys.path.pop(0)
    for value in [*range(1, 300), 10**40, 3**100 - 1]:
        for k in (3, 4, 6):
            root = even_checks.bit_root(value, k)
            assert root**k <= value < (root + 1) ** k
            assert even_checks.newton_root(value, k) == root
    for q in (149, 211, 4451):
        direct = [
            (n, q)
            for n in range(max(400, 2 * q), min(3 * q, 12_000))
            if (math.factorial(n) // q**2 + 1) % q**2 == 0
        ]
        assert [p for p in even_checks.forward(q) if p[0] < 12_000] == direct
        assert sorted(p for p in even_checks.backward(q) if p[0] < 12_000) == direct


def test_omitted_cofactor_two_adic_roots() -> None:
    """Recover a nontrivial cofactor visible only after folding modulo 16."""
    sys.path.insert(0, str(SCRIPTS / "modular"))
    try:
        import omitted_cofactor
    finally:
        sys.path.pop(0)
    # t=49 gives t^2 - 1 = 2^5 * 3 * 5^2. Thus W=245, A=96, and the omitted z=5.
    # The two representatives ±W modulo 32 are 21 and 11, both too large.
    assert omitted_cofactor.unit_roots(245, 32) == {5, 11, 21, 27}
    assert omitted_cofactor.folded_residue_filter(245, 96, 16) == ("candidate", 5)
    assert omitted_cofactor.root_class_filter(245, 96, 32, folded=True) == (
        "candidate",
        5,
    )
    assert omitted_cofactor.prefix_filter(245, 96, [(2, 32), (3, 3)]) == (
        32,
        1,
        2,
        ("candidate", 5),
    )


@pytest.mark.parametrize(("through", "window"), [(3, 1), (275, 16)])
def test_first_witness_by_enumerating_squares(through: int, window: int) -> None:
    """Both searches find the first witness, including across a product block."""
    sys.path.insert(0, str(SCRIPTS / "modular"))
    try:
        import bounded_witnesses
    finally:
        sys.path.pop(0)
    primes = primes_up_to(through + window)
    squares = {p: {m * m % p for m in range(p)} for p in primes}
    expected = []
    for n in range(through + 1):
        value = math.factorial(n) + 1
        expected.append(
            next(
                (
                    p
                    for p in primes
                    if n < p <= n + window and value % p not in squares[p]
                ),
                0,
            )
        )
    assert bounded_witnesses.wilson_witnesses(through, window) == expected
    assert bounded_witnesses.direct_witnesses(through, window) == expected
