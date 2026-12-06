"""Run the pure-Python parts of edition VIII's strip verifier.

    python band_checks.py

verify_band.py also compiles two C++ programs; they are replaced here by
band_scan.py and reverse_scan.py. This calls its other checks unchanged and writes
prime_obstructions.csv for the pairs in prime_band.csv.
"""

# --- Imports --- #
import csv
from pathlib import Path

import verify_band  # type: ignore[import-not-found]


################################################################
def main() -> None:
    """Small indices, quartic mass inequalities and a witness for each candidate."""
    with Path("prime_band.csv").open(newline="") as file:
        pairs = [(int(r["index"]), int(r["shift"])) for r in csv.DictReader(file)]
    verify_band.direct_small()
    verify_band.quadratic_checks()
    verify_band.quartic_mass()
    rows = verify_band.check_candidates(pairs)
    # witness_prime 0 would mean the row was settled by an exact root instead.
    assert all(row[4] for row in rows)
    with Path("prime_obstructions.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["index", "shift", "valuation", "exponent", "witness_prime"])
        writer.writerows(rows)
    print(f"{len(pairs)} candidate pairs, {len(rows)} degree tests, no powers")


if __name__ == "__main__":
    main()
