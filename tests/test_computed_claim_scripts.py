"""Brute-force checks of the scripts behind claims I5.1, R3.22, R3.23, B3.14, E1.30.

Every expected value below comes from a direct method that shares no code with the
script under test: exact factorials, trial division, and a table of all squares
modulo a prime in place of Euler's criterion and Jacobi symbols.
"""

# --- Imports --- #
import ast
import csv
import hashlib
import json
import os
import runpy
import subprocess
import sys
from math import factorial, isqrt
from pathlib import Path
from typing import Any

import pytest

# --- Configuration --- #

# -- Paths -- #
REPOSITORY = Path(__file__).resolve().parents[1]
SCRIPTS = REPOSITORY / "scripts"
BASIS = REPOSITORY / "docs" / "data" / "r3-prefix-basis-100001-110000.json"

# -- I5.1: witness primes -- #
SMALL_BASE = 1000
SMALL_COUNT = 60
# The interval of the claim, and the number of indices and witness primes it records.
CLAIM_BASE = 10**15
CLAIM_COUNT = 10_000
CLAIM_PRIMES = 14

# -- R3.22: prefix cutoffs -- #
# The three solutions of n! + 1 = m², known since Brocard (1876).
SOLUTIONS = [4, 5, 7]
# Past 16 the brute-force search over every height takes seconds.
BRUTE_LIMIT = 16
SOLUTION_LIMIT = 40

# -- B3.14: quadratic probes and the Wilson window -- #
PROBE_SHIFTS = (1, 2, 3, 5, 16, 81)
PROBE_LOW = 41
PROBE_HIGH = 140
WINDOW_WIDTH = 8

# -- E1.30: sufficient constants at the frontier 110000 -- #
LOCAL_FRONTIER = 110_000
WINDOW_LENGTH = 210
# The doubled slopes 2s of the claim's table.
DOUBLED_SLOPES = (2, 3, 4)

# -- R3.23: the committed certificate -- #
BASIS_SHA256 = "0f872a3d15513380ea55d04cf630a45468086f91e8600027dff04575b27e08fb"

# -- Tables setting -- #
TABLES_SETTING = "BROCARD_SMOOTH_PAIR_TABLES"

# -- Scripts whose verifications must also run under python -O -- #
NO_ASSERT_SCRIPTS = (
    "arithmetic/pell_class_towers.py",
    "arithmetic/pell_local_ranks.py",
    "arithmetic/prefix_root_cutoffs.py",
    "arithmetic/smooth_depth_crt.py",
    "arithmetic/smooth_depth_frontiers.py",
    "arithmetic/smooth_depth_obstructions.py",
    "arithmetic/smooth_pell_depths.py",
    "arithmetic/sparse_pell_kernels.py",
    "arithmetic/split_support_lattices.py",
    "geometry/abc_primorial_threshold.py",
    "geometry/factorial_product_error.py",
    "geometry/height_threshold.py",
    "geometry/literature_cutoffs.py",
    "modular/quadratic_probe_check.py",
    "probability/frontier_search.py",
)

# --- Types --- #

# A script's globals as runpy returns them; their types are not known statically.
type Script = dict[str, Any]


# --- Helpers --- #


################################################################
def load_script(relative: str) -> Script:
    """Run a script as a module and return its globals, leaving sys.path unchanged."""
    saved = list(sys.path)
    try:
        return runpy.run_path(str(SCRIPTS / relative))
    finally:
        sys.path[:] = saved


################################################################
def is_prime(n: int) -> bool:
    """Return whether n is prime, by trial division."""
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))


################################################################
def nonzero_squares(p: int) -> set[int]:
    """Return every nonzero square modulo the prime p."""
    return {x * x % p for x in range(1, p)}


################################################################
def excludes(n: int, p: int) -> bool:
    """Return whether n! + 1 is a nonzero nonsquare modulo the prime p."""
    residue = (factorial(n) + 1) % p
    return residue != 0 and residue not in nonzero_squares(p)


################################################################
def prime_factors(n: int) -> list[int]:
    """Return the prime factors of n with multiplicity, by trial division."""
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


################################################################
def brute_first_exclusion(n: int) -> int | None:
    """Return the least prime cutoff whose part of n!/4 has no root up to the height.

    The part for a cutoff p is the product of the full prime powers of n!/4 at the
    primes up to p. A root is a positive a with a(a+1) divisible by that part. The
    height is the largest a with a(a+1) <= n!/4. None means no cutoff excludes n.
    """
    total = factorial(n) // 4
    height = max(a for a in range(1, isqrt(total) + 2) if a * (a + 1) <= total)
    modulus = 1
    for p in sorted(set(prime_factors(total))):
        while total % (modulus * p) == 0:
            modulus *= p
        if all(a * (a + 1) % modulus for a in range(1, height + 1)):
            return p
    return None


################################################################
def brute_probe(n: int, shift: int) -> tuple[bool, int]:
    """Return (n² + shift has a prime factor above n, the symbol of n! + 1 there).

    The symbol is 1 when no such prime exists, 0 when the prime divides n! + 1, and
    otherwise 1 for a square and -1 for a nonsquare.
    """
    large = [p for p in prime_factors(n * n + shift) if p > n]
    if not large:
        return False, 1
    prime = large[0]
    residue = (factorial(n) + 1) % prime
    if residue == 0:
        return True, 0
    return True, 1 if residue in nonzero_squares(prime) else -1


################################################################
def brute_window(n: int) -> bool:
    """Return whether a prime in (n, n + 8] shows that n! + 1 is not a square."""
    candidates = range(n + 1, n + WINDOW_WIDTH + 1)
    return any(is_prime(p) and excludes(n, p) for p in candidates)


################################################################
def sieve_flags(limit: int) -> bytearray:
    """Return flags whose entry n is 1 exactly when n <= limit is prime."""
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytearray(len(range(p * p, limit + 1, p)))
    return flags


################################################################
def largest_decade(numerator: int, denominator: int) -> int:
    """Return the largest E >= 0 with 10^(2E) * denominator <= numerator.

    The bit lengths give a first guess; exact integer comparisons then settle it.
    """
    spare_bits = numerator.bit_length() - denominator.bit_length()
    # 30103/100000 is just above log10(2), and the guess starts two below it.
    exponent = max(0, spare_bits * 30103 // 200000 - 2)
    scaled = 10 ** (2 * exponent) * denominator
    assert scaled <= numerator
    while scaled * 100 <= numerator:
        scaled *= 100
        exponent += 1
    return exponent


# --- I5.1: witness primes just beyond a frontier --- #


################################################################
def test_search_finds_true_witnesses_on_a_small_interval() -> None:
    """Each index gets a prime at which the exact n! + 1 is a nonzero nonsquare."""
    search = load_script("probability/frontier_search.py")
    found = search["find_witnesses"](SMALL_BASE, SMALL_COUNT)
    assert sorted(found) == list(range(SMALL_BASE + 1, SMALL_BASE + SMALL_COUNT + 1))
    for n, (p, residue) in found.items():
        assert p > n
        assert is_prime(p)
        assert residue == (factorial(n) + 1) % p
        assert excludes(n, p)


################################################################
def test_cover_bitset_matches_brute_force_on_a_small_interval() -> None:
    """The replay marks exactly the indices that a prime excludes, and no others."""
    cover = load_script("modular/frontier_cover.py")
    first, last = SMALL_BASE + 1, SMALL_BASE + SMALL_COUNT
    primes = [p for p in range(first, last + SMALL_COUNT) if is_prime(p)]
    marked_and_unmarked = set()
    for p in primes:
        bits = cover["coverage"](p, SMALL_BASE, SMALL_COUNT)
        for n in range(first, last + 1):
            marked = bool(bits >> (n - first) & 1)
            assert marked == (n < p and excludes(n, p)), (n, p)
            marked_and_unmarked.add(marked)
    # Both outcomes occur, so the comparison above is not vacuous.
    assert marked_and_unmarked == {True, False}


################################################################
def test_pratt_certificates_prove_primality() -> None:
    """Each generator has full order, and the listed factors are the true ones."""
    search = load_script("probability/frontier_search.py")
    found = search["find_witnesses"](SMALL_BASE, SMALL_COUNT)
    witness_primes = set()
    for p, _ in found.values():
        witness_primes.add(p)
    proofs = search["certificates"](witness_primes)
    assert witness_primes <= proofs.keys()
    for p, (generator, factors) in proofs.items():
        assert is_prime(p)
        if p == 2:
            continue
        expanded = []
        for q, exponent in factors:
            expanded += [q] * exponent
        assert expanded == prime_factors(p - 1)
        order = 1
        power = generator % p
        while power != 1:
            power = power * generator % p
            order += 1
        assert order == p - 1


################################################################
def test_search_and_replay_agree_on_the_interval_of_the_claim(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The two programs of I5.1 exclude the same 10,000 indices with 14 primes.

    The search writes its three files into the folder it is given and nowhere else.
    Each row of its table is then confirmed by the replay, which uses trial division
    and Jacobi symbols instead of Pratt certificates and Euler's criterion.
    """
    search = load_script("probability/frontier_search.py")
    cover = load_script("modular/frontier_cover.py")
    output = tmp_path / "out"
    elsewhere = tmp_path / "cwd"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    monkeypatch.setattr(sys, "argv", ["frontier_search.py", str(output)])
    assert search["main"]() == 0
    assert sorted(path.name for path in output.iterdir()) == [
        "frontier.csv",
        "primes.csv",
        "primes.json",
    ]
    assert list(elsewhere.iterdir()) == []
    with (output / "frontier.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    offsets = [int(row["n_offset"]) for row in rows]
    assert offsets == list(range(1, CLAIM_COUNT + 1))
    prime_offsets = {int(row["p_offset"]) for row in rows}
    assert prime_offsets == set(cover["OFFSETS"])
    assert len(prime_offsets) == CLAIM_PRIMES
    # Wilson's theorem needs prime moduli: trial division, independent of the search.
    divisors = cover["sieve_primes"](isqrt(CLAIM_BASE + max(prime_offsets)))
    for offset in prime_offsets:
        assert all((CLAIM_BASE + offset) % d for d in divisors), offset
    bitsets = {}
    for offset in prime_offsets:
        bitsets[offset] = cover["coverage"](CLAIM_BASE + offset)
    for row in rows:
        bit = int(row["n_offset"]) - 1
        assert bitsets[int(row["p_offset"])] >> bit & 1


# --- R3.22: prime-prefix cutoffs --- #


################################################################
def test_first_excluding_cutoff_matches_exhaustive_root_search() -> None:
    """The reported cutoff is the first whose modulus has no root up to the height."""
    cutoffs = load_script("arithmetic/prefix_root_cutoffs.py")
    rows = cutoffs["survey"](BRUTE_LIMIT, True)
    assert [row[0] for row in rows] == list(range(4, BRUTE_LIMIT + 1))
    for n, first_size, first_chain, actual in rows:
        assert actual == brute_first_exclusion(n), n
        if actual is not None:
            # A modulus must exceed the height before it can exclude anything.
            assert 0 < first_size <= first_chain <= actual


################################################################
def test_only_the_three_solutions_have_no_excluding_cutoff() -> None:
    """Both methods exclude every index up to 40 except the solutions 4, 5 and 7."""
    cutoffs = load_script("arithmetic/prefix_root_cutoffs.py")
    rows = cutoffs["survey"](SOLUTION_LIMIT, True)
    assert [n for n, _, _, actual in rows if actual is None] == SOLUTIONS


################################################################
def test_a_disagreement_between_the_two_methods_is_reported() -> None:
    """The cross-check stops when method B is replaced by a wrong answer."""
    cutoffs = load_script("arithmetic/prefix_root_cutoffs.py")
    survey = cutoffs["survey"]
    # survey looks direct_cutoffs up in its own globals, so this replaces method B.
    survey.__globals__["direct_cutoffs"] = lambda n, primes: (0, 0, None)
    with pytest.raises(ValueError, match="the two methods differ at n=4"):
        survey(BRUTE_LIMIT, True)


# --- E1.30: sufficient constants at the frontier 110000 --- #


################################################################
def test_frontier_constants_match_exact_big_integers() -> None:
    """The interval sieve and plain big integers give the same three exponents.

    The script encloses logarithms in fixed-point intervals. The oracle uses none:
    10^E passes exactly when 10^(2E) * 4 * P^(2s) <= n!, with P the product of the
    primes up to n, and the minimum over the 210-step window is found by comparing
    integer products.
    """
    heights = load_script("geometry/height_threshold.py")
    first = LOCAL_FRONTIER + 1
    flags = sieve_flags(LOCAL_FRONTIER + WINDOW_LENGTH)
    primorial = 1
    for p in range(2, first + 1):
        if flags[p]:
            primorial *= p
    numerator = factorial(first)
    for doubled_slope in DOUBLED_SLOPES:
        # Q(n) > Q(first) exactly when the integers in (first, n] outweigh the
        # prime powers there.
        integers, prime_powers = 1, 1
        for n in range(first + 1, first + WINDOW_LENGTH):
            integers *= n
            if flags[n]:
                prime_powers *= n**doubled_slope
            assert integers > prime_powers, (doubled_slope, n)
        assert heights["window_minimum"](LOCAL_FRONTIER, doubled_slope) == first
        _, theta, log_factorial = heights["primes_and_log_factorial"](first)
        exponent = heights["decimal_threshold"](
            first, doubled_slope, theta, log_factorial
        )
        assert exponent == largest_decade(numerator, 4 * primorial**doubled_slope)


# --- R3.23: the committed lattice certificate --- #


################################################################
def test_both_verifiers_accept_the_certificate_and_refuse_a_changed_entry(
    tmp_path: Path,
) -> None:
    """Each verifier proves its bound from docs/data and refuses a changed basis."""
    assert hashlib.sha256(BASIS.read_bytes()).hexdigest() == BASIS_SHA256
    primal = load_script("arithmetic/prefix_lattice_certificate.py")
    dual = load_script("arithmetic/prefix_lattice_dual.py")
    assert primal["DEFAULT_BASIS"] == BASIS
    assert dual["DEFAULT_BASIS"] == BASIS
    assert primal["verify"](BASIS) == (100_001, 110_000, 599, 109, 3133, 945_511_366)
    assert dual["verify"](BASIS) == (100_001, 110_000, 89_950, 3133)
    changed = json.loads(BASIS.read_text(encoding="utf-8"))
    changed["basis"][0][0] += 1
    mutated = tmp_path / "changed.json"
    mutated.write_text(json.dumps(changed), encoding="utf-8")
    for script in (primal, dual):
        with pytest.raises(ValueError, match="row outside the"):
            script["verify"](mutated)


# --- I3.8: five hundred independent Wilson rows --- #


################################################################
def test_wilson_rows_8_to_507_have_rank_500_by_both_methods() -> None:
    """The gcd method and the prime-character method both give rank 500."""
    rank = load_script("modular/wilson_block_rank.py")
    factors, classes = rank["wilson_factors"](8, 500)
    assert rank["private_rank"](8, factors, classes) == (499, 500)
    assert rank["prime_rank"](classes, 100_000) == (500, 5501)


# --- B3.14: quadratic probes and the Wilson window --- #


################################################################
def test_probe_and_window_counts_match_brute_force() -> None:
    """Every count on 41..140 equals a count by exact factorials and square tables."""
    probes = load_script("modular/quadratic_probe_check.py")
    assert probes["SHIFTS"] == PROBE_SHIFTS
    assert probes["WINDOW"] == WINDOW_WIDTH
    counts = probes["probe_counts"](PROBE_LOW, PROBE_HIGH)
    per_shift = {shift: [0, 0, 0] for shift in PROBE_SHIFTS}
    zeros = []
    quadratic, window, additional = 0, 0, 0
    for n in range(PROBE_LOW, PROBE_HIGH + 1):
        hit = False
        for shift in PROBE_SHIFTS:
            has_large_prime, symbol = brute_probe(n, shift)
            per_shift[shift][0] += has_large_prime
            per_shift[shift][1] += symbol == 0
            per_shift[shift][2] += symbol == -1
            if symbol == 0:
                zeros.append((n, shift))
            hit = hit or symbol == -1
        nearby = brute_window(n)
        quadratic += hit
        window += nearby
        additional += hit and not nearby
    assert counts.per_shift == per_shift
    assert (counts.quadratic, counts.window, counts.additional) == (
        quadratic,
        window,
        additional,
    )
    assert [(n, shift) for n, shift, _ in counts.zero_witnesses] == zeros
    # The window finds some indices and misses others, so the count is informative.
    assert 0 < window < PROBE_HIGH - PROBE_LOW + 1


################################################################
def test_probe_range_below_the_proved_bound_is_refused() -> None:
    """The shift 81 needs n >= 41 for n² + 81 < (n + 1)²; a lower start is refused."""
    probes = load_script("modular/quadratic_probe_check.py")
    with pytest.raises(ValueError, match="41 <= low"):
        probes["probe_counts"](PROBE_LOW - 1, PROBE_HIGH)


# --- Verifications survive python -O --- #


################################################################
# Fix: these scripts verified their results with assert statements, which python -O
# removes, so an optimized run printed success without checking anything.
def test_verifying_scripts_contain_no_assert_statement() -> None:
    """No verification in the listed scripts is an assert statement."""
    for relative in NO_ASSERT_SCRIPTS:
        tree = ast.parse((SCRIPTS / relative).read_text(encoding="utf-8"))
        asserts = [
            node.lineno for node in ast.walk(tree) if isinstance(node, ast.Assert)
        ]
        assert asserts == [], relative


################################################################
def test_a_wrong_expected_value_fails_under_optimized_python() -> None:
    """With -O and -I, a wrong expected decade still stops the primorial check."""
    script = SCRIPTS / "geometry" / "abc_primorial_threshold.py"
    wrong_decade = 163_346
    code = (
        "import runpy, sys; "
        "module = runpy.run_path(sys.argv[1]); "
        f"module['verify_window'](power=3, length=30, expected_decade={wrong_decade})"
    )
    result = subprocess.run(
        [sys.executable, "-O", "-I", "-c", code, str(script)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "check failed: k == expected_decade" in result.stderr


# --- Dependencies outside the standard library --- #


################################################################
@pytest.mark.parametrize(
    ("relative", "loader", "package"),
    [
        ("arithmetic/generate_prefix_lattice.py", "load_fpylll", "fpylll"),
        ("geometry/height_threshold.py", "load_gmpy2", "gmpy2"),
    ],
)
def test_missing_optional_package_stops_with_a_message(
    relative: str, loader: str, package: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A script that needs an absent package names it instead of a bare ImportError."""
    script = load_script(relative)
    # A None entry makes the import fail whether or not the package is installed.
    monkeypatch.setitem(sys.modules, package, None)
    with pytest.raises(SystemExit, match=f"needs the {package} package"):
        script[loader]()


# --- Downloaded tables --- #


################################################################
def test_tables_folder_comes_from_the_setting_or_the_default(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The setting wins; unset or empty, the folder is ../data/smooth-pair-tables."""
    profiles = load_script("arithmetic/smooth_neighbour_profiles.py")
    default = REPOSITORY.parent / "data" / "smooth-pair-tables"
    monkeypatch.delenv(TABLES_SETTING, raising=False)
    assert profiles["tables_folder"]() == default
    monkeypatch.setenv(TABLES_SETTING, "")
    assert profiles["tables_folder"]() == default
    monkeypatch.setenv(TABLES_SETTING, str(tmp_path))
    assert profiles["tables_folder"]() == tmp_path


################################################################
def test_a_missing_or_altered_table_is_refused(tmp_path: Path) -> None:
    """A table is read only when it exists and has the recorded SHA-256."""
    profiles = load_script("arithmetic/smooth_neighbour_profiles.py")
    table = tmp_path / "oddsort.txt"
    with pytest.raises(SystemExit, match=TABLES_SETTING):
        profiles["read_table"](table, profiles["ODD_TABLE_HASH"])
    content = b"3\n5\n7\n"
    table.write_bytes(content)
    with pytest.raises(ValueError, match=r"unexpected SHA-256 for oddsort\.txt"):
        profiles["extended_pairs"](table, {})
    assert profiles["read_table"](table, hashlib.sha256(content).hexdigest()) == content


################################################################
def test_table_options_default_to_the_folder_of_the_setting(tmp_path: Path) -> None:
    """--odd-table without a path looks in the folder the setting names."""
    script = SCRIPTS / "arithmetic" / "smooth_depth_frontiers.py"
    environment = {**os.environ, TABLES_SETTING: str(tmp_path)}
    result = subprocess.run(
        [sys.executable, str(script), "--odd-table"],
        capture_output=True,
        text=True,
        check=False,
        env=environment,
    )
    assert result.returncode != 0
    assert f"table {tmp_path / 'oddsort.txt'} not found" in result.stderr
