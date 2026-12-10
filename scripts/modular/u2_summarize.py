"""Summarize U2 scan CSVs for the published parameter choices."""

# --- Imports --- #
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

# --- Helpers --- #


################################################################
def digest(path: Path | str) -> str:
    """Return the SHA-256 digest of the original CSV bytes."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


################################################################
def triangle(path: Path | str) -> dict[str, object]:
    """Count singular and resonant indices in the triangle scan."""
    c: Counter[str] = Counter()
    ps = set()
    double = []
    odd = []
    resonant = []
    central = []
    with Path(path).open(newline="") as stream:
        for row in csv.DictReader(stream):
            p, r, x, y, M, S2, k = (
                int(row[key]) for key in ("p", "r", "x", "y", "M", "2S", "c")
            )
            ps.add(p)
            h = (p - 1) // 2
            a, b = h - r, h + r
            c["unsigned_pairs"] += 1
            c["unsigned_indices"] += 1 if r == 0 else 2
            if S2 == M:
                c["unsigned_resonant_pairs"] += 1
                if r:
                    resonant.append([p, r, a, b, x, y, k])
            if r and k == 0:
                central.append([p, r, a, b, x, y, M, S2])
            for n, f in [(a, x)] + ([(b, y)] if r else []):
                signed = f % p == p - 1
                if signed:
                    c["singular_indices"] += 1
                    if f == p * p - 1:
                        c["double_lifts"] += 1
                        double.append([p, n, p - 1 - n])
                    if n % 2 and S2 == M:
                        c["odd_resonant_indices"] += 1
                        odd.append([p, n, p - 1 - n, r, x, y, k])
                if n >= 4 and p % 8 in (3, 5):
                    c["signblind_singular_indices"] += 1
                    if (f * f - 1) % (p * p):
                        c["signblind_excluded_incidences"] += 1
                        if r:
                            c["signblind_offmid_exclusions"] += 1
                        if signed:
                            c["signblind_depth2_beyond_prime"] += 1
                            if r:
                                c["signblind_depth2_beyond_prime_offmid"] += 1
    return {
        "max_prime": 200000,
        "prime_count": len(ps),
        "index_pairs": sum(ps),
        "sha256": digest(path),
        "counts": dict(c),
        "double_lifts": double,
        "odd_resonant_pairs": odd,
        "offmid_unsigned_resonant_pairs": resonant,
        "offmid_central_square_pairs": central,
    }


################################################################
def signblind(path: Path | str) -> dict[str, object]:
    """Count distinct lower and upper exclusions at each radius cutoff."""
    with Path(path).open(newline="") as stream:
        reader = csv.reader(stream)
        next(reader, None)
        rows = [(int(n), int(r), side) for n, _p, r, side in reader]
    stats = []
    for R in (1, 2, 4, 8, 16, 32, 64):
        subset = [(n, s) for n, r, s in rows if r <= R]
        lower = {n for n, s in subset if s == "L"}
        upper = {n for n, s in subset if s == "U"}
        stats.append(
            {
                "R": R,
                "certificates": len(subset),
                "lower": len(lower),
                "upper": len(upper),
                "union": len(lower | upper),
                "intersection": len(lower & upper),
            }
        )
    return {
        "max_index": 100000,
        "max_radius": 64,
        "p_mod4": 3,
        "row_count": len(rows),
        "sha256": digest(path),
        "radii": stats,
    }


# --- Entry point --- #
if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: u2_summarize.py TRIANGLE.csv SIGNBLIND.csv")
    print(
        json.dumps(
            {"triangle": triangle(sys.argv[1]), "signblind": signblind(sys.argv[2])},
            indent=2,
        )
    )
