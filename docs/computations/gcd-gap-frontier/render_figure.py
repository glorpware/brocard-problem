"""Render the research figure; Matplotlib is optional and only used for display."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main() -> None:
    """Plot limiting formulas and explicitly distinguished finite examples."""
    directory = Path(__file__).resolve().parent
    with (directory / "profiles.csv").open(newline="", encoding="utf-8") as stream:
        rows = [
            row
            for row in csv.DictReader(stream)
            if row["n"] == "2000" and row["k"] == "2"
        ]
    x = [i / 400 for i in range(401)]
    boundary = [0.5 + 0.5 * t for t in x]
    colors = ["#176B68", "#6B57A5", "#BB6B21"]
    plt.rcParams.update(
        {"font.size": 11, "axes.spines.top": False, "axes.spines.right": False}
    )
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.3))
    left, right = axes
    left.fill_between(
        x, boundary, 1, color="#D9ECE7", label="Unconditionally attainable limits"
    )
    left.plot(
        x, boundary, color=colors[0], linewidth=2.2, label="Lower boundary under abc"
    )
    left.scatter(
        [float(row["upper_gcd_exponent"]) for row in rows],
        [float(row["upper_gap_exponent"]) for row in rows],
        color="#7C3657",
        facecolors="none",
        s=54,
        linewidths=1.5,
        label="Finite upper examples, n = 2000",
        zorder=3,
    )
    left.text(
        0.47, 0.59, "Excluded limiting pairs\nunder abc", color="#6A6E75", ha="center"
    )
    left.set(
        xlim=(-0.025, 1.025),
        ylim=(0.43, 1.025),
        xlabel=r"Common-divisor exponent $\gamma$",
        ylabel=r"Gap exponent $\delta$",
        title="Squares: the complete limiting region",
    )
    left.legend(loc="upper left", fontsize=8.5, frameon=False)
    for degree, color in zip((2, 3, 5), colors, strict=True):
        y = [(degree - 1) / (degree - 1 + t) for t in x]
        right.plot(x[1:], y[1:], color=color, linewidth=2.2, label=f"k = {degree}")
    right.scatter([0], [1], s=65, facecolors="white", edgecolors="#333333", zorder=5)
    right.annotate(
        "0 is excluded",
        xy=(0, 1),
        xytext=(0.16, 0.97),
        fontsize=9,
        arrowprops={"arrowstyle": "-", "color": "#777777"},
    )
    right.set(
        xlim=(-0.025, 1.025),
        ylim=(0.43, 1.025),
        xlabel=r"Radical budget $\rho$: $\mathrm{rad}(D)\leq D^\rho$",
        ylabel="Minimum gap exponent",
        title=r"Exact radical budget: $(k-1)/(k-1+\rho)$",
    )
    right.legend(loc="lower left", frameon=False)
    for ax in axes:
        ax.grid(alpha=0.18, linewidth=0.7)
        ax.set_axisbelow(True)
    fig.suptitle(
        "Factorial power gaps: common divisors and prime structure", fontsize=16, y=1.01
    )
    fig.text(
        0.5,
        0.015,
        "Curves describe asymptotic results under ordinary abc. "
        "Matching upper scales exist unconditionally.\n"
        "Finite points are illustrative; no numerical abc cutoff is asserted.",
        ha="center",
        va="bottom",
        fontsize=9,
        color="#555555",
    )
    fig.tight_layout(rect=(0, 0.12, 1, 0.98))
    fig.savefig(directory / "gcd_gap_profiles.svg", bbox_inches="tight")
    fig.savefig(directory / "gcd_gap_profiles.png", dpi=170, bbox_inches="tight")
    svg_path = directory / "gcd_gap_profiles.svg"
    svg_path.write_text(
        "\n".join(line.rstrip() for line in svg_path.read_text().splitlines()) + "\n"
    )
    plt.close(fig)


if __name__ == "__main__":
    main()
