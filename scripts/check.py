"""Project check for the workspace checker: standard library, run with python3 -I."""

import sys
from pathlib import Path


def main() -> int:
    """Run the project's checks from the repository root."""
    root = Path(__file__).resolve().parents[1]
    # `python3 -I` leaves the repository off sys.path, so add the package folder here.
    sys.path.insert(0, str(root / "src"))
    from brocard_tools.check import run_checks

    return run_checks(root)


if __name__ == "__main__":
    raise SystemExit(main())
