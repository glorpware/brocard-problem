"""Verify the large contraction certificate by three exact arithmetic paths."""

# --- Imports --- #
import argparse
import json
import platform
import sys
from math import factorial
from pathlib import Path
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prefix_contraction import verify
from prefix_deep_certificates import Certificate, multiplier, multiplier_reference

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "docs/data/r3-contraction-large.json"


# --- Entry point --- #


################################################################
def main() -> None:
    """Compare contraction and multiplier checks on the large certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", type=Path, default=DEFAULT)
    args = parser.parse_args()
    cert = json.loads(args.certificate.read_text(encoding="utf-8"))
    if len(cert["multipliers"]) != 1:
        raise ValueError("expected a one-step multiplier certificate")
    data: Certificate = {
        "first": cert["first"],
        "last": cert["last"],
        "prime": cert["prime"],
        "anchor": 0,
        "multiplier": cert["multipliers"][0],
    }
    result: dict[str, object] = {
        "first": data["first"],
        "last": data["last"],
        "prime": data["prime"],
    }
    result.update(
        multiplier_bits=data["multiplier"].bit_length(),
        python=platform.python_version(),
    )
    start = perf_counter()
    result["group_counts"] = verify(cert)
    result["contraction_seconds"] = perf_counter() - start
    start = perf_counter()
    h = multiplier(data)
    result["old_integer_seconds"] = perf_counter() - start
    start = perf_counter()
    g = multiplier_reference(data)
    result["old_rational_seconds"] = perf_counter() - start
    if h != g:
        raise ValueError("height-bound disagreement")
    result["height_bound_bits"] = h.bit_length()
    if (
        not factorial(data["last"])
        < 4 * (h + 1) * (h + 2)
        <= factorial(data["last"] + 1)
    ):
        raise ValueError("not exact maximal endpoint for original multiplier test")
    for name, check in (
        ("new", lambda: verify(cert | {"last": data["last"] + 1})),
        ("old_integer", lambda: multiplier(data | {"last": data["last"] + 1})),
        (
            "old_rational",
            lambda: multiplier_reference(data | {"last": data["last"] + 1}),
        ),
    ):
        try:
            check()
        except ValueError:
            result[name + "_successor_rejected"] = True
        else:
            raise ValueError("successor accepted: " + name)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
