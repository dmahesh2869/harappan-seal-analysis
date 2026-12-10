#!/usr/bin/env python3
"""Generate the USS adoption plot, normalized to the 3C values."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
from scipy.interpolate import CubicSpline


def main():
    periods = ["3A", "3B", "3C"]
    positions = np.arange(len(periods))
    smooth_positions = np.linspace(positions[0], positions[-1], 401)
    series = [
        ("USS seal count", [4, 45, 93], "#173a80", "o", 8),
        ("Stand variety", [3, 27, 42], "#c54e14", "D", 6),
    ]

    fig, ax = plt.subplots(figsize=(8, 5))
    for label, values, color, marker, marker_size in series:
        normalized = [value / values[-1] * 100 for value in values]
        spline = CubicSpline(positions, normalized, bc_type="clamped")
        ax.plot(smooth_positions, spline(smooth_positions), label=label,
                color=color, linewidth=2)
        ax.plot(positions, normalized, color=color, marker=marker,
                markersize=marker_size, linestyle="none", clip_on=False)
        for index, (period, percentage, value) in enumerate(
            zip(positions, normalized, values)
        ):
            if index == 0:
                offset = (-12, 0) if marker == "o" else (12, 0)
                alignment = "right" if marker == "o" else "left"
            elif index == len(periods) - 1:
                offset = (10, -14) if marker == "o" else (-10, -24)
                alignment = "left" if marker == "o" else "right"
            else:
                offset = (0, 8) if marker == "o" else (0, -14)
                alignment = "center"
            ax.annotate(str(value), (period, percentage), xytext=offset,
                        textcoords="offset points", ha=alignment, color=color)

    ax.set_title("USS adoption S-Curve: Seal Count and Stand Variety")
    ax.set_xlabel("Archaeological period")
    ax.set_xticks(positions, periods)
    ax.set_ylabel("Normalized growth (% of 3C value)")
    ax.set_ylim(0, 100)
    ax.yaxis.set_major_formatter(PercentFormatter())
    ax.grid(True, color="#dddddd", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left")
    fig.text(0.5, 0.01, "Illustrative interpolation; endpoint slopes assumed zero.",
             ha="center", fontsize=9)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(Path(__file__).resolve().with_name("uss_scurve.png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
