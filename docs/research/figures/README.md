# Figures

Both figures are illustrations. Neither is evidence for a claim: the scripts use ordinary
floating point, and their stated Fourier truncation bounds do not cover rounding or
rendering.

| Figure | Script | Input | Shows |
|---|---|---|---|
| [K4-adjacent-proximity.png](K4-adjacent-proximity.png) | [plot_k4_profile.py](../plot_k4_profile.py) | none (the K4.7 formula) | The K4.7 limiting profile for base 2 with both tolerances 1/10 (solid), against the horizon phase, and the K4.9 logarithmic-density limit ℓ², ℓ = log(11/9)/log 2 (dashed). No measured counts. |
| [K4-certified-adjacent-pairs.png](K4-certified-adjacent-pairs.png) | [plot_k4_pairs.py](../plot_k4_pairs.py) | [k4-pairs-1000000.json](../../data/k4-pairs-1000000.json) | The K4.17 pair counts at tolerance 1/10, divided by the horizon, at the recorded horizons in [2^18, 2^19] and [3^11, 3^12] (points), with the K4.7 limiting profiles (curves). |

Each script uses 1,024 Fourier modes and writes its PNG into this folder at 170 dpi.

To redraw, run from the repository root, in a Python environment that has Matplotlib:

    python3 docs/research/plot_k4_profile.py
    python3 docs/research/plot_k4_pairs.py

Matplotlib is not a project dependency and is not in `pyproject.toml`. The research
computations and the tests need only the standard library.

Both figures were drawn on 2026-12-09 and came in with the commits 8c91771 (profile) and
0eafeeb (pair counts). Those commits record no authoring model or tool. The Matplotlib
version used was not recorded. The figures were not redrawn after the certificate moved to
`docs/data/`; the count data in it is unchanged.
