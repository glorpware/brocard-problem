#!/usr/bin/env python3
"""Independent exact replay of the balanced factorial block certificates.

Written from the certificate and theorem specification without reading the
producer. Factorial valuations are accumulated by factoring every integer with
a smallest-prime-factor table; the producer's Legendre calculation is not used.
Only Python's standard library is required. All comparisons are integer ones.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
from pathlib import Path
from typing import Any

# --- Configuration --- #
DEFAULT_INPUT = Path("docs/data/sharp-exponent-capacity/balanced-splits.json")


# --- Arithmetic checks --- #
################################################################
def require(condition: bool, label: str) -> None:
    """Reject an invalid certificate field."""
    if not condition:
        raise ValueError(label)


################################################################
def sha_integer(value: int) -> str:
    """Digest the integer in the certificate encoding."""
    require(value >= 0, "negative integer in hash")
    data = value.to_bytes(max(1, (value.bit_length() + 7) // 8), "big")
    return hashlib.sha256(data).hexdigest()


################################################################
def spf_table(limit: int) -> list[int]:
    """Sieve smallest prime factors."""
    table = list(range(limit + 1))
    for candidate in range(2, math.isqrt(limit) + 1):
        if table[candidate] != candidate:
            continue
        for multiple in range(candidate * candidate, limit + 1, candidate):
            if table[multiple] == multiple:
                table[multiple] = candidate
    return table


################################################################
def valuation_snapshots(
    limit: int, requested: set[int]
) -> tuple[dict[int, dict[int, int]], list[int]]:
    """Record factorial valuations at requested indices."""
    spf = spf_table(limit)
    exponents: dict[int, int] = {}
    snapshots: dict[int, dict[int, int]] = {}
    for number in range(2, limit + 1):
        residual = number
        while residual > 1:
            prime = spf[residual]
            require(residual % prime == 0, "SPF division failed")
            exponents[prime] = exponents.get(prime, 0) + 1
            residual //= prime
        if number in requested:
            snapshots[number] = exponents.copy()
    return snapshots, spf


# --- Types --- #
################################################################
class CertificateReplay:
    """Verify split constructions and their capacity profiles."""

    ################################################################
    def __init__(self, constructions: list[dict[str, Any]], profile_limit: int) -> None:
        """Prepare valuation tables for the requested range."""
        requested = {row["n"] for row in constructions}
        requested.update(range(4, profile_limit + 1))
        limit = max(requested)
        self.snapshots, self.spf = valuation_snapshots(limit, requested)
        self.cache: dict[int, dict[str, Any]] = {}

    ################################################################
    def arithmetic(self, n: int) -> dict[str, Any]:
        """Reconstruct arithmetic data for one factorial."""
        if n in self.cache:
            return self.cache[n]
        exponents = self.snapshots[n].copy()
        require(exponents[2] >= 2, "factorial not divisible by four")
        exponents[2] -= 2
        primes = sorted(exponents)
        require(
            primes == [p for p in range(2, n + 1) if self.spf[p] == p],
            "factorization and independently indexed prime support disagree",
        )
        blocks = {p: pow(p, exponents[p]) for p in primes}
        normalized = math.factorial(n) // 4
        require(math.prod(blocks.values()) == normalized, "factorial reconstruction")
        terminal = [p for p in primes if 2 * p > n]
        require(all(exponents[p] == 1 for p in terminal), "terminal exponent")
        result = {
            "N": normalized,
            "exponents": exponents,
            "primes": primes,
            "blocks": blocks,
            "terminal": terminal,
        }
        self.cache[n] = result
        return result

    ################################################################
    def verify_row(self, row: dict[str, Any]) -> dict[str, Any]:
        """Check one allocation against its exact factorization."""
        n, parity, k = row["n"], row["parity"], row["k"]
        require(n >= 4 and parity in (0, 1) and k >= 1, "row parameter domain")
        require(row["outcome"] == "certified", "row outcome")
        arithmetic = self.arithmetic(n)
        N = arithmetic["N"]
        exponents = arithmetic["exponents"]
        blocks = arithmetic["blocks"]
        terminal = arithmetic["terminal"]
        terminal_set = set(terminal)

        allowed = {p for p, exponent in exponents.items() if p != 2 and exponent <= k}
        previous = {p for p, exponent in exponents.items() if p != 2 and exponent < k}
        forced = blocks[2] if parity else 1
        B = forced * math.prod(blocks[p] for p in sorted(allowed))
        B_previous = forced * math.prod(blocks[p] for p in sorted(previous))
        require(sha_integer(B) == row["capacity_sha256_big_endian"], "capacity hash")

        ceil_log2 = (n - 1).bit_length()
        require(ceil_log2 == row["ceil_log2_n"], "ceil log two")
        require(
            2 ** (ceil_log2 - 1) < n <= 2**ceil_log2,
            "ceil log two inequalities",
        )
        target = N * pow(n, 20 * ceil_log2)
        require(B_previous * B_previous < target <= B * B, "minimal depth crossing")
        require(len(terminal) == row["terminal_count"], "terminal count")

        r = row["removed_count"]
        require(1 <= r <= len(terminal), "removed cardinality")
        high_r = math.prod(terminal[-r:])
        high_previous = math.prod(terminal[-(r - 1) :]) if r > 1 else 1
        low_r = math.prod(terminal[:r])
        require(
            high_previous * high_previous * N < B * B <= high_r * high_r * N,
            "minimal removed-prime cardinality",
        )
        require(low_r * low_r * N <= B * B, "smallest product below crossing")

        prime_high, prime_low = row["adjacent_prime_ratio"]
        require(
            prime_low in terminal_set and prime_high in terminal_set, "ratio primes"
        )
        ratio_index = terminal.index(prime_low)
        require(
            ratio_index + 1 < len(terminal) and terminal[ratio_index + 1] == prime_high,
            "ratio primes are consecutive terminal primes",
        )
        require(prime_high > prime_low, "ratio ordering")

        phases = row["exchange_phases"]
        require(1 <= phases <= r, "exchange phase range")
        crossing_index = r - phases
        suffix = terminal[-(phases - 1) :] if phases > 1 else []
        shapes = {
            "above": [*terminal[:crossing_index], prime_low, *suffix],
            "below": [*terminal[:crossing_index], prime_high, *suffix],
        }

        require(len(row["samples"]) == 2, "sample count")
        require(
            {s["orientation"] for s in row["samples"]} == {"above", "below"},
            "sample orientations",
        )
        removed_products: dict[str, int] = {}
        sample_reports = []
        for sample in row["samples"]:
            orientation = sample["orientation"]
            removed = sample["removed_terminal_primes"]
            require(len(removed) == r, "sample removed count")
            require(
                removed == sorted(set(removed)), "removed primes sorted and distinct"
            )
            require(set(removed) <= terminal_set, "all removed primes terminal")
            require(removed == shapes[orientation], "exchange path certificate shape")
            Q = math.prod(removed)
            removed_products[orientation] = Q
            require(B % Q == 0, "removed product divides capacity")
            u = B // Q

            selected = allowed - set(removed)
            if parity:
                selected.add(2)
            # Reconstruct both sides from disjoint whole blocks, independently
            # of the division B/Q used to interpret the certificate.
            u_blocks = math.prod(blocks[p] for p in sorted(selected))
            v = math.prod(blocks[p] for p in sorted(set(blocks) - selected))
            require(u == u_blocks, "selected whole-block reconstruction")
            require(u * v == N, "factor product")
            require(math.gcd(u, v) == 1, "coprimality")
            require((u % 2 == 0) == bool(parity), "selected parity")
            u_v2 = (u & -u).bit_length() - 1
            require(u_v2 == parity * exponents[2], "complete two-block allocation")
            maximum_odd = max(exponents[p] for p in selected if p != 2)
            require(maximum_odd == k, "actual maximum odd exponent")

            if orientation == "above":
                require(u * u >= N, "above root orientation")
                require(
                    u * u * prime_low**2 <= N * prime_high**2,
                    "above root enclosure",
                )
                require(u * prime_low**2 <= v * prime_high**2, "above factor ratio")
            else:
                require(u * u <= N, "below root orientation")
                require(
                    u * u * prime_high**2 >= N * prime_low**2,
                    "below root enclosure",
                )
                require(v * prime_low**2 <= u * prime_high**2, "below factor ratio")

            gap = abs(u - v)
            require(u.bit_length() == sample["u_bits"], "u bit count")
            require(v.bit_length() == sample["v_bits"], "v bit count")
            require(gap.bit_length() == sample["gap_bits"], "gap bit count")
            require((gap == 1) == sample["consecutive"], "consecutiveness")
            require(sha_integer(u) == sample["u_sha256_big_endian"], "u hash")
            require(sha_integer(v) == sample["v_sha256_big_endian"], "v hash")
            sample_reports.append(
                {
                    "orientation": orientation,
                    "selected_prime_count": len(selected),
                    "actual_maximum_odd_exponent": maximum_odd,
                    "u_bits": u.bit_length(),
                    "v_bits": v.bit_length(),
                    "gap_bits": gap.bit_length(),
                    "consecutive": gap == 1,
                    "all_checks_passed": True,
                }
            )

        require(
            removed_products["below"] * prime_low
            == removed_products["above"] * prime_high,
            "two samples differ by exactly the reported prime exchange",
        )
        return {
            "n": n,
            "parity": parity,
            "k": k,
            "ceil_log2_n": ceil_log2,
            "capacity_sha256_big_endian": sha_integer(B),
            "minimal_depth_crossing": True,
            "removed_count": r,
            "minimal_removed_count": True,
            "terminal_count": len(terminal),
            "adjacent_prime_ratio": [prime_high, prime_low],
            "exchange_phases_match_subset_shape": phases,
            "square_root_cutoff_domain_holds": (k + 1) ** 2 <= n,
            "samples": sample_reports,
        }

    ################################################################
    def verify_profiles(self, metadata: dict[str, Any]) -> dict[str, Any]:
        """Recompute the reported capacity extrema."""
        maximum = metadata["n_max"]
        digest = hashlib.sha256()
        count = 0
        for n in range(4, maximum + 1):
            exponents = self.snapshots[n]
            for k in range(1, math.isqrt(n)):
                direct = math.prod(
                    pow(p, exponent)
                    for p, exponent in exponents.items()
                    if p != 2 and exponent <= k
                )
                # This second expression uses the exact cutoff identity only
                # in its valid profile domain (k+1)^2 <= n.
                tail = math.prod(pow(p, n // p) for p in exponents if p * (k + 1) > n)
                require(direct == tail, "valid-domain layer profile identity")
                digest.update(f"{n},{k},{direct}\n".encode("ascii"))
                count += 1
        require(count == metadata["profiles"], "profile count")
        require(digest.hexdigest() == metadata["sha256"], "profile digest")
        return {"n_max": maximum, "profiles": count, "sha256": digest.hexdigest()}


################################################################
def run(input_path: Path) -> dict[str, Any]:
    """Read a certificate and check all its records."""
    raw = input_path.read_bytes()
    data = json.loads(raw)
    require(data["schema"] == "sharp-capacity-balanced-v1", "input schema")
    rows = data["constructions"]
    require(
        {(r["n"], r["parity"]) for r in rows}
        == {(n, p) for n in (10000, 20000, 100000) for p in (0, 1)},
        "expected finite case set",
    )
    require(len(rows) == 6, "unique construction cases")
    replay = CertificateReplay(rows, data["layer_profiles"]["n_max"])
    reports = [replay.verify_row(row) for row in rows]
    profile_report = replay.verify_profiles(data["layer_profiles"])

    # Corruption controls test the certificate's semantic rejection paths.
    controls = []
    for name in (
        "duplicate_prime",
        "nonadjacent_ratio",
        "wrong_hash",
        "wrong_bits",
        "wrong_depth",
    ):
        changed = copy.deepcopy(rows[0])
        if name == "duplicate_prime":
            removed = changed["samples"][0]["removed_terminal_primes"]
            removed[1] = removed[0]
        elif name == "nonadjacent_ratio":
            changed["adjacent_prime_ratio"][0] = changed["adjacent_prime_ratio"][1]
        elif name == "wrong_hash":
            changed["samples"][0]["u_sha256_big_endian"] = "0" * 64
        elif name == "wrong_bits":
            changed["samples"][0]["gap_bits"] += 1
        else:
            changed["k"] -= 1
        try:
            replay.verify_row(changed)
        except ValueError as error:
            controls.append({"mutation": name, "rejected": True, "reason": str(error)})
        else:
            raise ValueError(f"corruption control was accepted: {name}")

    boundary_n, boundary_p = 100000, 313
    actual = replay.snapshots[boundary_n][boundary_p]
    require(
        actual == 320 and boundary_n // boundary_p == 319,
        "prime-square boundary control",
    )
    return {
        "schema": "sharp-capacity-balanced-independent-replay-v1",
        "status": "pass",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "method": (
            "SPF factorization of every integer, accumulated exact valuations, "
            "whole-block reconstruction, integer inequalities and hashes"
        ),
        "producer_source_read": False,
        "construction_cases": len(reports),
        "factor_pairs": sum(len(r["samples"]) for r in reports),
        "constructions": reports,
        "layer_profiles": profile_report,
        "corruption_controls": controls,
        "cutoff_boundary_control": {
            "n": boundary_n,
            "prime": boundary_p,
            "actual_factorial_valuation": actual,
            "first_floor_term": boundary_n // boundary_p,
            "interpretation": (
                "k=320 is a valid exact finite capacity; a depth-319 tail formula "
                "would wrongly include the 313-block outside its square-root domain"
            ),
        },
        "scope": (
            "Exact replay of the stated six constructions and twelve factor pairs; "
            "no numerical asymptotic onset, Brocard solution, or Lean verification "
            "is claimed."
        ),
    }


# --- Entry point --- #
################################################################
def main() -> None:
    """Run the independent capacity verifier."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = run(args.input)
    encoded = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
