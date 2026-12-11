"""Reproduce the binary certificate comparisons, independent checks and controls.

Standard library only. Exhaustive CRT enumeration occurs only in this small
independent cross-check, never in either certificate verifier. --baseline also
rechecks the original 109-dimensional certificate by both old and both new tests.
"""

import argparse
import json
import platform
import sys
from copy import deepcopy
from math import factorial, isqrt, prod
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prefix_binary_certificate as primary
import prefix_binary_independent as independent
import prefix_lattice_certificate as old_gram
import prefix_lattice_dual as old_dual
from generate_binary_prefix import Certificate, discover, generate, gram_schmidt

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "docs/data"


def require(condition: bool, message: str) -> None:
    """Stop if an independent check or expected outcome disagrees."""
    if not condition:
        raise ValueError(message)


def direct_blocks(first: int, cutoff: int) -> list[int]:
    """Extract prefix powers by division from the factorial itself."""
    remainder = factorial(first) // 4
    blocks = []
    for p in range(2, cutoff + 1):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        block = 1
        while remainder % p == 0:
            block *= p
            remainder //= p
        blocks.append(block)
    return blocks


def least_root(first: int, cutoff: int) -> dict[str, int]:
    """Independently enumerate unitary splits, for small controls only."""
    blocks = direct_blocks(first, cutoff)
    require(len(blocks) <= 16, "enumeration is restricted to small controls")
    modulus = prod(blocks)
    best = modulus
    for mask in range(1 << len(blocks)):
        u = prod(block for i, block in enumerate(blocks) if (mask >> i) & 1)
        v = modulus // u
        root = 0 if v == 1 else u * (-pow(u, -1, v) % v)
        require(root * (root + 1) % modulus == 0, "bad unitary-split root")
        if root:
            best = min(best, root)
    return {"least_positive_root": best, "splits_checked": 1 << len(blocks)}


def assignment(data: Certificate, a: int) -> dict[str, Any]:
    """Exhibit the exact anchor, binary bits, modular multiple and residual."""
    blocks = direct_blocks(data["first"], data["prime"])
    modulus = prod(blocks)
    scale = 1 << data["bits"]
    height = (isqrt(factorial(data["last"]) + 1) - 1) // 2
    require(1 <= a <= height and a * (a + 1) % modulus == 0, "no admissible root")
    x = -a if a % blocks[0] == 0 else a + 1
    require(x % blocks[0] == 0, "anchor is not zero")
    bits = [x % q for q in blocks[1:]]
    require(all(b in (0, 1) for b in bits) and any(bits), "nonbinary assignment")
    residues = [(modulus // q) * pow(modulus // q, -1, q) for q in blocks[1:]]
    weights = [(2 * scale * e + modulus) // (2 * modulus) for e in residues]
    numerator = sum(b * e for b, e in zip(bits, residues, strict=True)) - x
    k, remainder = divmod(numerator, modulus)
    require(remainder == 0, "modular multiple is not integral")
    z = sum(b * w for b, w in zip(bits, weights, strict=True)) - k * scale
    return {"a": a, "x": x, "binary_bits": bits, "modular_multiple_k": k, "z": z}


def rejection(check: Any, path: Path, mode: str | None = None) -> str:
    """Require rejection and return its actual diagnostic."""
    try:
        if mode is None:
            check(path)
        else:
            check(path, mode=mode)
    except ValueError as error:
        return str(error)
    raise ValueError(f"incorrectly accepted negative control {path.name}")


def checked(path: Path, mode: str = "either") -> dict[str, Any]:
    """Compare two independent implementations and exact small CRT enumeration."""
    start = perf_counter()
    a = primary.verify(path, mode=mode)
    primary_seconds = perf_counter() - start
    start = perf_counter()
    b = independent.verify(path, mode=mode)
    independent_seconds = perf_counter() - start
    for name in ("box", "signed"):
        if name + "_passes" in a:
            require(a[name + "_passes"] == b[name + "_passes"], "support disagreement")
            require(
                a[name + "_ratio_ceiling_billionths"]
                == b[name + "_ratio_upper_billionths"],
                "independent exact support ratios disagree",
            )
    a["primary_seconds"] = primary_seconds
    a["independent_seconds"] = independent_seconds
    if int(a["dimension"]) <= 16:
        enumeration = least_root(int(a["first"]), int(a["prime"]))
        h = (isqrt(factorial(int(a["last"])) + 1) - 1) // 2
        require(enumeration["least_positive_root"] > h, "enumeration finds a root")
        a.update(enumeration)
        a["height"] = h
    return a


def run(include_baseline: bool, regenerate: bool) -> dict[str, Any]:
    """Run finite evidence and controls, raising on any disagreement."""
    main_path = DATA / "r3-binary-basis-50-64.json"
    exact_path = DATA / "r3-binary-basis-50-66.json"
    survivor_path = DATA / "r3-binary-basis-50-67.json"
    report: dict[str, Any] = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "base_commit": "fbbc55d9492c906d889f8704c818c675826cd9e4",
        "main_certificate": checked(main_path),
        "signed_certificate": checked(exact_path),
    }
    main = json.loads(main_path.read_text())
    rows = main["basis"]
    shortest_row = min(rows, key=lambda row: sum(x * x for x in row))
    squared_norm = sum(x * x for x in shortest_row)
    require(squared_norm <= 22, "missing actual short-vector witness")
    require(
        any(x not in (0, 1) for x in shortest_row[:-1])
        and any(-x not in (0, 1) for x in shortest_row[:-1]),
        "witness is binary under one sign",
    )
    report["old_bound_comparison"] = {
        "gram_rejected": rejection(old_gram.verify, main_path),
        "dual_rejected": rejection(old_dual.verify, main_path),
        "minimum_gram_schmidt_squared": str(min(gram_schmidt(rows)[1])),
        "actual_nonbinary_vector": shortest_row,
        "actual_squared_norm": squared_norm,
        "old_candidate_budget": 22,
    }
    report["signed_only_control"] = {
        "primary_box_rejected": rejection(primary.verify, exact_path, "box"),
        "independent_box_rejected": rejection(independent.verify, exact_path, "box"),
    }
    survivor = json.loads(survivor_path.read_text())
    survivor_roots = least_root(survivor["first"], survivor["prime"])
    surviving_a = survivor_roots["least_positive_root"]
    report["admissible_prefix_root"] = assignment(survivor, surviving_a)
    report["admissible_prefix_root"]["rejections"] = {
        name + "_" + mode: rejection(verifier, survivor_path, mode)
        for name, verifier in (
            ("primary", primary.verify),
            ("independent", independent.verify),
        )
        for mode in ("box", "signed", "either")
    }
    family_paths = sorted(
        (DATA / "r3-binary-family").glob("*.json"),
        key=lambda path: int(path.stem.split("-")[0]),
    )
    require(len(family_paths) == 12, "expected twelve committed family members")
    next_first = 50
    family = []
    for path in family_paths:
        payload = json.loads(path.read_text())
        next_start = (11 * next_first + 9) // 10
        primes = [
            p
            for p in range(2, next_first + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))
        ]
        cutoff = next(p for p in primes if p**5 >= next_first**3)
        require(
            (payload["first"], payload["last"], payload["prime"])
            == (next_first, next_start - 1, cutoff),
            "family definition mismatch",
        )
        row = checked(path)
        if regenerate:
            start = perf_counter()
            regenerated = discover(payload["first"], payload["last"], cutoff)
            require(regenerated == payload, "family regeneration differs")
            row["generation_seconds"] = perf_counter() - start
        family.append(row)
        next_first = next_start
    require(next_first == 168, "incorrect family coverage endpoint")
    report["family"] = family
    with TemporaryDirectory() as temporary:
        path = Path(temporary) / "control.json"
        brown = []
        for n, a in ((4, 2), (5, 5), (7, 35)):
            payload = discover(n, n, n)
            path.write_text(json.dumps(payload))
            witness = assignment(payload, a)
            witness["n"] = n
            witness["rejections"] = {}
            for name, verifier in (
                ("primary", primary.verify),
                ("independent", independent.verify),
            ):
                for mode in ("box", "signed", "either"):
                    reason = rejection(verifier, path, mode)
                    require(
                        "inconclusive" in reason, "control failed before support test"
                    )
                    witness["rejections"][name + "_" + mode] = reason
            brown.append(witness)
        report["brown_solution_controls"] = brown
        mutations = {}
        bad = deepcopy(main)
        bad["basis"][0][-1] += 1
        mutations["altered_residual"] = bad
        bad = deepcopy(main)
        bad["basis"][0] = [2 * x for x in bad["basis"][0]]
        mutations["wrong_covolume"] = bad
        bad = deepcopy(main)
        bad["basis"][0] = bad["basis"][1][:]
        mutations["singular_basis"] = bad
        bad = deepcopy(main)
        bad["first"] = True
        mutations["boolean_header"] = bad
        bad = deepcopy(main)
        bad["basis"][0][0] = False
        mutations["boolean_coordinate"] = bad
        bad = deepcopy(main)
        bad["basis"][0].pop()
        mutations["truncated_row"] = bad
        bad = deepcopy(main)
        bad["last"] = 67
        mutations["height_exceeded"] = bad
        bad = deepcopy(main)
        bad["bits"] = 0
        mutations["invalid_scale"] = bad
        report["damaged_certificates"] = {}
        for label, payload in mutations.items():
            path.write_text(json.dumps(payload))
            report["damaged_certificates"][label] = {
                "primary": rejection(primary.verify, path),
                "independent": rejection(independent.verify, path),
            }
        path.write_text("sentinel\n")
        try:
            generate(7, 7, 5, None, path)
        except ValueError as error:
            require("inconclusive" in str(error), "unexpected generator failure")
        else:
            raise ValueError("generator published an invalid exclusion")
        require(
            path.read_text() == "sentinel\n", "failed discovery overwrote destination"
        )
        report["failed_generation_preserves_destination"] = True
    if regenerate:
        for path in (main_path, exact_path, survivor_path):
            payload = json.loads(path.read_text())
            require(
                discover(payload["first"], payload["last"], payload["prime"])
                == payload,
                "maximal-scale regeneration differs",
            )
        report["demonstration_bases_regenerated"] = True
    if include_baseline:
        path = DATA / "r3-prefix-basis-100001-110000.json"
        report["baseline"] = checked(path, "box")
        report["baseline"]["old_gram_result"] = old_gram.verify(path)
        report["baseline"]["old_dual_result"] = old_dual.verify(path)
    return report


def main() -> None:
    """Run controls and write the complete finite evidence as JSON."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--baseline", action="store_true", help="include dimension109 control"
    )
    parser.add_argument(
        "--regenerate", action="store_true", help="repeat exact LLL discovery"
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run(args.baseline, args.regenerate)
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
        print(f"all binary certificate controls passed; wrote {args.output}")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
