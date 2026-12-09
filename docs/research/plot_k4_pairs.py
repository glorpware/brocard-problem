"""Illustrate certified adjacent counts against ordinary floating-point profiles.

Requires optional matplotlib. The counts come from the K4.17 JSON
certificate; neither the curves nor the rendered coordinates are interval data.
"""

import json
from cmath import exp
from math import fsum, log, log1p, pi, sin
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

MODES = 1024
TOLERANCE = 0.1


def limiting_profile(base: int, phases: list[float]) -> list[float]:
    """Evaluate the equal-window K4.7 Fourier formula for the illustration."""
    log_base = log(base)
    length = (log1p(TOLERANCE) - log1p(-TOLERANCE)) / log_base
    coefficients = [
        (sin(pi * k * length) / (pi * k)) ** 2 / complex(1, 2 * pi * k / log_base)
        for k in range(1, MODES + 1)
    ]
    return [
        length**2
        + 2
        * fsum(
            (coefficient * exp(2j * pi * k * tau)).real
            for k, coefficient in enumerate(coefficients, 1)
        )
        for tau in phases
    ]


def main() -> None:
    """Render one complete horizon cycle in each of the two certified bases."""
    here = Path(__file__).resolve().parent
    certificate = here.parents[1] / "docs/data/k4-pairs-1000000.json"
    report = json.loads(certificate.read_text())
    tolerance_index = report["tolerances"].index("1/10")
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#637284",
            "axes.labelcolor": "#223348",
            "text.color": "#172b42",
            "xtick.color": "#465569",
            "ytick.color": "#465569",
        }
    )
    figure, axes = plt.subplots(1, 2, figsize=(11.5, 6), layout="constrained")
    figure.set_facecolor("#fbfcfe")
    phases = [i / 500 for i in range(501)]
    for ax, base, exponent in zip(axes, (2, 3), (18, 11), strict=True):
        ax.set_facecolor("#fbfcfe")
        selected = [
            s
            for s in report["snapshots"]
            if base**exponent <= s["last_starting_index"] <= base ** (exponent + 1)
        ]
        observed_phase = [
            min(1.0, max(0.0, log(s["last_starting_index"]) / log(base) - exponent))
            for s in selected
        ]
        proportions = [
            s["counts"][f"base_{base}"][tolerance_index] / s["last_starting_index"]
            for s in selected
        ]
        ax.plot(
            phases,
            limiting_profile(base, phases),
            color="#126a83",
            linewidth=2.5,
            label="Limiting profile",
        )
        ax.scatter(
            observed_phase,
            proportions,
            s=20,
            facecolors="none",
            edgecolors="#b26427",
            linewidths=1,
            label="Certified finite counts / N",
            zorder=3,
        )
        ax.set_title(
            f"Base {base}\n"
            f"{base**exponent:,} " + r"$\leq N \leq$" + f" {base ** (exponent + 1):,}",
            loc="left",
            fontsize=12,
            pad=12,
        )
        ax.set_xlabel(rf"Horizon phase $\log_{base}N-{exponent}$", labelpad=9)
        ax.set_xlim(0, 1)
        ax.yaxis.set_major_formatter(PercentFormatter(1))
        ax.grid(axis="y", color="#dbe2e9", linewidth=0.8)
        reference = limiting_profile(base, observed_phase)
        difference = max(
            abs(a - b) for a, b in zip(proportions, reference, strict=True)
        )
        print(
            f"Base {base}: {len(selected)} horizons; max plotted residual {difference}"
        )
    axes[0].set_ylabel("Proportion of adjacent pairs", labelpad=8)
    handles, labels = axes[0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="upper right", bbox_to_anchor=(0.99, 0.87))
    figure.suptitle(
        "Adjacent factorial proximity: certified counts and limiting profiles\n"
        "10% tolerance for each factorial · Uniform starting-index sampling",
        fontsize=16,
        x=0.04,
        ha="left",
    )
    figure.get_layout_engine().set(rect=(0.02, 0.09, 0.97, 0.74))
    figure.text(
        0.04,
        0.025,
        "K4.17 certificate: two interval methods agree at every index · "
        "Curves: 1,024 modes, ordinary floating-point rendering",
        fontsize=9,
        color="#5b6776",
    )
    target = here / "figures/K4-certified-adjacent-pairs.png"
    figure.savefig(target, dpi=170)
    plt.close(figure)
    print(target)


if __name__ == "__main__":
    main()
