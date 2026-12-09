"""Render the K4.7 profile; optional matplotlib, ordinary floating-point display.

Run with a Python environment containing matplotlib. This illustration does
not participate in the certified K4.4 computation or add a runtime dependency.
The Fourier tail bound excludes floating-point and plotting error.
"""

from cmath import exp
from math import fsum, log, log1p, pi, sin
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

BASE = 2
TOLERANCE = 0.1
MODES = 1024
POINTS = 1001


def main() -> None:
    """Plot the limiting profile for equal ten-percent windows in base two."""
    log_base = log(BASE)
    length = (log1p(TOLERANCE) - log1p(-TOLERANCE)) / log_base
    product = length**2
    coefficients = [
        (sin(pi * k * length) / (pi * k)) ** 2 / complex(1, 2 * pi * k / log_base)
        for k in range(1, MODES + 1)
    ]
    phase = [i / (POINTS - 1) for i in range(POINTS)]
    profile = [
        product
        + 2
        * fsum(
            (coefficient * exp(2j * pi * k * tau)).real
            for k, coefficient in enumerate(coefficients, 1)
        )
        for tau in phase
    ]

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 12,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#637284",
            "axes.labelcolor": "#223348",
            "text.color": "#172b42",
            "xtick.color": "#465569",
            "ytick.color": "#465569",
        }
    )
    figure, axes = plt.subplots(figsize=(10.5, 6.4), layout="constrained")
    figure.set_facecolor("#fbfcfe")
    axes.set_facecolor("#fbfcfe")
    axes.plot(
        phase,
        profile,
        color="#126a83",
        linewidth=3,
        label=r"Uniform sampling: $P(\{\log_2 N\})$",
    )
    axes.axhline(
        product,
        color="#ad6137",
        linewidth=2,
        linestyle=(0, (5, 3)),
        label=r"Logarithmic sampling: $\ell^2$",
    )
    axes.set_title(
        "Adjacent factorial proximity oscillates\n"
        "Base 2 · 10% relative tolerance for each factorial",
        loc="left",
        fontsize=17,
        pad=18,
    )
    axes.set_xlabel(r"Horizon phase $\{\log_2 N\}$", labelpad=10)
    axes.set_ylabel("Proportion of starting indices", labelpad=10)
    axes.set_xlim(0, 1)
    axes.yaxis.set_major_formatter(PercentFormatter(1))
    axes.grid(axis="y", color="#dbe2e9", linewidth=0.8)
    axes.legend(loc="upper right", frameon=False, fontsize=11)
    figure.get_layout_engine().set(rect=(0, 0.07, 1, 0.93))
    figure.text(
        0.055,
        0.025,
        "K4.7 / K4.9 · Asymptotic profile, not finite-count data · "
        "1,024 Fourier modes; ordinary floating-point rendering",
        fontsize=9,
        color="#5b6776",
    )
    target = Path(__file__).parent / "figures" / "K4-adjacent-proximity.png"
    target.parent.mkdir(exist_ok=True)
    figure.savefig(target, dpi=170)
    plt.close(figure)
    print(target)
    print(f"Fourier truncation bound: {log_base / (2 * pi**3 * MODES**2):.4g}")
    print(f"Grid profile range (illustrative): {min(profile):.9f}..{max(profile):.9f}")
    print(f"Product/logarithmic limit: {product:.9f}")


if __name__ == "__main__":
    main()
