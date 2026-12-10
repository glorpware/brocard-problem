"""Check a factorial input that an archived P2 search routine rejects incorrectly.

Run `python3 scripts/check_p2_reducer.py` for the offline integer check.
To also compile the archived routines with g++, pass `--source /path/to/Brocard.cpp`.
Use Brocard.cpp from https://github.com/jhg023/brocard at commit
1a420d3c2e22904a91e328652d89e83a59c65563 (May 2, 2020).
"""

# --- Imports --- #

import argparse
import subprocess
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

# --- Configuration --- #

INDEX = 562_942_503_673_650
PARTITION = 36_892  # Zero-based, as in the archived search.
SEARCH_LIMIT = 10**15
PARTITION_COUNT = 65_536
FIRST_PRIME = 562_942_504_864_393
INDEPENDENT_PRIME = INDEX + 23
WORD = 1 << 64
SOURCE_SHA256 = "6025b420b9aa6034bc11d94a4735f161268aab977ecb7a94205799b33a378cec"

# --- Helpers --- #


################################################################
def is_prime(n: int) -> bool:
    """Test primality by trial division through the exact square root."""
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % divisor for divisor in range(3, isqrt(n) + 1, 2))


################################################################
def check_equal(label: str, actual: int | str, expected: int | str) -> None:
    """Stop on any mismatch, including when Python optimizations are enabled."""
    if actual != expected:
        raise ValueError(f"{label}: expected {expected}, got {actual}")


################################################################
def word_reduction(a: int, j: int, p: int) -> int:
    """Model the 64-bit remainder in mulmod_preinv, archived lines 45 through 63."""
    shift = 64 - p.bit_length()
    divisor = p << shift
    # FLINT's preinverse for the normalized single-word divisor.
    preinverse = (WORD**2 - 1) // divisor - WORD
    product = (a * j) << shift
    high, low = divmod(product, WORD)
    estimate = ((preinverse * high + product) % WORD**2) // WORD
    # Assignment to uint64_t wraps before the comparison with divisor.
    remainder = (low - estimate * divisor) % WORD
    if remainder >= divisor:
        remainder -= divisor
    return remainder >> shift


################################################################
def compile_probe(source: Path, previous: int, model: int, correct: int) -> None:
    """Compile two functions from the pinned file and compare their actual outputs."""
    contents = source.read_bytes()
    check_equal("Brocard.cpp SHA-256", sha256(contents).hexdigest(), SOURCE_SHA256)
    lines = contents.decode("ascii").splitlines()
    reducer = "\n".join(lines[44:63])
    jacobi = "\n".join(lines[128:165])
    # Supply the two functions' standard types and one FLINT platform constant.
    driver = r"""
int main(int, char** argv) {
    auto number = [&](int i) { return std::strtoull(argv[i], nullptr, 10); };
    uint64_t a = number(1), j = number(2), p = number(3), correct = number(4);
    unsigned s = __builtin_clzll(p);
    uint64_t d = p << s;
    uint64_t v = static_cast<uint64_t>((~__uint128_t(0)) / d);
    uint64_t observed = mulmod_preinv(a, j, d, v, s);
    uint64_t bit = (p >> 1) ^ (p >> 2);
    std::cout << observed << ' ' << jacobi_modified(observed + 1, p, bit)
              << ' ' << jacobi_modified(correct + 1, p, bit) << '\n';
}
"""
    headers = "#include <cstdint>\n#include <cstdlib>\n#include <iostream>"
    program = "\n".join((headers, "#define FLINT_BITS 64", reducer, jacobi, driver))
    flags = [
        "-std=c++17",
        "-march=native",
        "-mtune=native",
        "-fomit-frame-pointer",
        "-fno-stack-protector",
        "-fno-rtti",
        "-flto",
        "-Ofast",
        "-fopenmp",
    ]
    with TemporaryDirectory() as directory:
        binary = str(Path(directory) / "probe")
        subprocess.run(
            ["g++", *flags, "-x", "c++", "-", "-o", binary],
            input=program,
            text=True,
            check=True,
        )
        result = subprocess.run(
            [binary, str(previous), str(INDEX), str(FIRST_PRIME), str(correct)],
            capture_output=True,
            text=True,
            check=True,
        )
    # The archived Jacobi convention is 1 for rejection and 0 for acceptance.
    check_equal(
        "archived reducer and Jacobi output", result.stdout.strip(), f"{model} 1 0"
    )
    print(
        "Archived C++ (remainder, reject observed, reject exact):",
        result.stdout.strip(),
    )


# --- Entry point --- #


################################################################
def main() -> None:
    """Check the partition, the reduction discrepancy and an independent rejection."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="May 2, 2020 Brocard.cpp")
    source = parser.parse_args().source

    width = (SEARCH_LIMIT - 1) // PARTITION_COUNT
    start = 1 + PARTITION * width
    end = start + width - 1  # This partition precedes the final remainder block.
    if not start <= INDEX <= end:
        raise ValueError(f"{INDEX} is outside partition {PARTITION}")
    prime = next((p for p in range(end + 1, FIRST_PRIME + 1) if is_prime(p)), 0)
    check_equal("first prime above the partition", prime, FIRST_PRIME)

    # Wilson gives (n-1)! * (p-n)! = (-1)^n modulo p.
    complement = 1
    for factor in range(2, prime - INDEX + 1):
        complement = complement * factor % prime
    previous = pow(-1, INDEX, prime) * pow(complement, -1, prime) % prime
    check_equal("preceding factorial", previous, 385_396_746_557_896)
    correct = previous * INDEX % prime
    model = word_reduction(previous, INDEX, prime)
    check_equal("exact residue", correct, 8_844_959_300)
    check_equal("archived word model", model, 1_396_402_381)
    check_equal(
        "Euler criterion, exact residue", pow(correct + 1, (prime - 1) // 2, prime), 1
    )
    check_equal(
        "Euler criterion, archived residue",
        pow(model + 1, (prime - 1) // 2, prime),
        prime - 1,
    )

    # At q = n+23 the complementary product has only 22 terms.
    q = INDEPENDENT_PRIME
    if not is_prime(q):
        raise ValueError(f"Independent modulus {q} is composite")
    residue = -pow(factorial(22), -1, q) % q
    check_equal("independent factorial residue", residue, 484_399_450_319_371)
    check_equal(
        "Euler criterion, independent prime", pow(residue + 1, (q - 1) // 2, q), q - 1
    )

    print(f"Partition {PARTITION} spans [{start}, {end}]. First prime p = {prime}.")
    print(f"n = {INDEX}. (n-1)! mod p = {previous}.")
    print(f"Exact n! mod p = {correct} (symbol +1 after adding one).")
    print(f"Archived word model = {model} (symbol -1 after adding one).")
    print(f"Independent q = n+23 = {q} gives symbol -1, excluding this n.")
    if source is not None:
        compile_probe(source, previous, model, correct)


if __name__ == "__main__":
    main()
