"""Small runs of the experiment scripts, checked against facts known by hand."""

# --- Imports --- #
import csv
import math
import sqlite3
import subprocess
import sys
from collections import Counter, defaultdict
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
def test_offset_checker_arithmetic() -> None:
    """The checker's own square root and shift search agree with the library."""
    sys.path.insert(0, str(SCRIPTS / "variants"))
    try:
        import check_offsets
    finally:
        sys.path.pop(0)
    assert all(check_offsets.root(n) == math.isqrt(n) for n in range(5000))
    assert check_offsets.factorial_exponent(10, 2) == factorial_valuation(10, 2)
    # 2 is not a square modulo 3, so n! + 2 = x^2 needs n < 3.
    assert check_offsets.blocking_prime(2) == 3
    assert math.isqrt(math.factorial(2) + 2) ** 2 == 4


################################################################
def test_frontier_search_primes_and_witnesses() -> None:
    """The port's primality and factoring agree with a sieve; witnesses are right."""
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
def test_prime_atlas_checker_finds_small_solutions() -> None:
    """The second search agrees with brute force for shifts up to 30."""
    sys.path.insert(0, str(SCRIPTS / "generalized"))
    try:
        import check_prime_atlas
    finally:
        sys.path.pop(0)
    powers: defaultdict[int, list[tuple[int, int]]] = defaultdict(list)
    for m in range(2, 224):
        for k in range(2, 16):
            powers[m**k].append((m, k))
    # No solution with p <= 30 has n above 8, where n! + p stays below 50,000.
    expected = {
        (n, p, m, k)
        for n in range(9)
        for p in primes_up_to(30)
        if n < 2 * p
        for m, k in powers.get(math.factorial(n) + p, [])
    }
    assert check_prime_atlas.search(30) == expected


################################################################
def test_small_claim_checker() -> None:
    """The equal-power solver finds Barfield's example and 2! = 1 - (-1)."""
    sys.path.insert(0, str(SCRIPTS / "generalized"))
    try:
        import check_small_claims
    finally:
        sys.path.pop(0)
    hits = check_small_claims.equal_power_hits(10)
    assert hits == {(2, 3, 1, -1, 1), (10, 4, 48, 36, 12)}
    assert check_small_claims.mass_exceptions(200) == [1, 2, 5]
    assert check_small_claims.cube_root(63) == 3
    assert check_small_claims.cube_root(64) == 4
    assert check_small_claims.powers_between(-9, 9, 2) == {4, 9, -8, 8}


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
def test_example_and_count_checkers() -> None:
    """The power search finds 3! + 2 = 8; log phases agree with exact integers."""
    sys.path.insert(0, str(SCRIPTS / "gamma"))
    try:
        import check_counts_decimal
        import check_example
    finally:
        sys.path.pop(0)
    assert check_example.search(7, 1) == [(3, 1, 3)]
    expected = [0, 0, 0]
    for n in range(1, 151):
        value = math.factorial(n)
        two = check_counts_decimal.exact_hit(value, 2, 1, 10)
        three = check_counts_decimal.exact_hit(value, 3, 1, 10)
        expected = [
            expected[0] + two,
            expected[1] + three,
            expected[2] + (two and three),
        ]
    assert check_counts_decimal.count((150,))[150, 1, 10] == expected


################################################################
def test_half_phase_counts_match_floating_gamma() -> None:
    """At small cutoffs the exact counts agree with floating-point Gamma."""
    sys.path.insert(0, str(SCRIPTS / "gamma"))
    try:
        import half_phase_counts
    finally:
        sys.path.pop(0)
    for _, _, largest, total, admissible in half_phase_counts.counts((4, 5, 7)):
        below = 0
        for m in range(2, largest + 1):
            y = m * m - 1
            j = 2
            while math.factorial(j + 1) <= y:
                j += 1
            below += y <= math.gamma(j + 1.5)
        assert (below, largest - 1) == (total, admissible)


################################################################
def test_distance_scripts_agree_with_brute_force() -> None:
    """Cube, square-window and atlas helpers match direct small searches."""
    sys.path.insert(0, str(SCRIPTS / "distances"))
    try:
        import atlas_check
        import cube_checks
        import square_windows
        import strip_checks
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
    assert atlas_check.solutions_of(64) == [(4, 3), (2, 6), (-2, 6)]
    assert atlas_check.solutions_of(-1000) == [(-10, 3)]
    assert strip_checks.reduced_factorial(8, 5, 125) == (math.factorial(8) // 5 % 125)


################################################################
def test_norm_atlas_matches_brute_force() -> None:
    """Cornacchia and LMM find exactly the solutions a direct search finds."""
    sys.path.insert(0, str(SCRIPTS / "distances"))
    try:
        import norm_checks
    finally:
        sys.path.pop(0)
    for d in norm_checks.CLASSES:
        u, v = norm_checks.pell_unit(d) if d > 0 else (0, 0)
        for n in range(9):
            value = math.factorial(n)
            top = math.isqrt(v * v * value) if d > 0 else math.isqrt(value // -d)
            expected = set()
            for t in range(top + 1):
                square = value + d * t * t
                if square < 0 or math.isqrt(square) ** 2 != square:
                    continue
                x = math.isqrt(square)
                if (d > 0 and u * t < v * x) or (d < 0 and x >= 2 and t > 0):
                    expected.add((x, t))
            assert norm_checks.representations(d, n) == expected, (d, n)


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
def test_norm_field_tests_agree_with_a_witness_search() -> None:
    """Hilbert symbols and Legendre's criterion match a small search for solutions."""
    sys.path.insert(0, str(SCRIPTS / "side"))
    try:
        import field_checks
    finally:
        sys.path.pop(0)
    squarefree = [
        v for v in range(1, 31) if all(e == 1 for _, e in field_checks.factorize(v))
    ]
    for s in squarefree:
        support = {p for p, _ in field_checks.factorize(s)}
        for d in squarefree:
            solvable = field_checks.is_norm(s, d, support)
            assert field_checks.passes_legendre(s, d, support) == solvable, (s, d)
            found = any(
                (s * z * z - d * y * y) >= 0
                and math.isqrt(s * z * z - d * y * y) ** 2 == s * z * z - d * y * y
                for z in range(1, 80)
                for y in range(math.isqrt(s * z * z // d) + 1)
            )
            assert found == solvable, (s, d)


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


################################################################
def test_least_root_enumeration_matches_brute_force() -> None:
    """The two-moduli listing finds every square root of 1 modulo n!."""
    sys.path.insert(0, str(SCRIPTS / "models"))
    try:
        import minima_checks
    finally:
        sys.path.pop(0)
    for n in range(4, 9):
        value = math.factorial(n)
        limit = value // 3
        direct = [m for m in range(2, limit + 1) if (m * m - 1) % value == 0]
        assert minima_checks.roots_up_to(n, limit) == direct, n


################################################################
def test_split_counts_match_brute_force() -> None:
    """Counting and listing agree with testing every divisor of n!/4."""
    sys.path.insert(0, str(SCRIPTS / "models"))
    try:
        import split_checks
    finally:
        sys.path.pop(0)
    for n, m in ((10, 1), (12, 12), (16, 1)):
        half_value = math.factorial(n) // 4
        primes, blocks = split_checks.blocks_of_quarter_factorial(n)
        direct = sorted(
            u
            for u in split_checks.all_products(blocks)
            if max(u, half_value // u) * m <= min(u, half_value // u) * (m + 1)
        )
        assert sorted(split_checks.qualifying(n, m)[1]) == direct, (n, m)
        same = sum((u % 2 == 0) == (u % 3 == 0) for u in direct)
        assert split_checks.band_counts(n, m) == (len(primes), len(direct), same)
