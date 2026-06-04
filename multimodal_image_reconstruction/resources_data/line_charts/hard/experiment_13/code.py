
def GENERATE():
    import matplotlib.pyplot as plt
    import pandas as pd
    import numpy as np

    # Data
    dates = pd.date_range("2022-01-01", "2024-12-01", freq="MS")
    prices = [
        3.72, 3.75, 3.83, 4.05, 4.18, 4.29, 4.33, 4.21, 4.07, 3.99, 3.89, 3.78,
        3.67, 3.64, 3.58, 3.49, 3.44, 3.40, 3.39, 3.43, 3.47, 3.54, 3.60, 3.68,
        3.70, 3.73, 3.76, 3.82, 3.88, 3.95, 3.97, 3.94, 3.90, 3.86, 3.83, 3.80
    ]
    s = pd.Series(prices, index=dates)

    mean_val = 3.77
    sd_val = 0.29

    # Figure
    fig, ax = plt.subplots(figsize=(11, 5.5), facecolor="white")
    ax.set_facecolor("white")

    # ±1 SD band
    ax.fill_between(
        s.index,
        mean_val - sd_val,
        mean_val + sd_val,
        color="#D9D9D9",
        alpha=0.6,
        zorder=0
    )

    # Mean line
    ax.axhline(mean_val, color="#4D4D4D", linestyle="--", linewidth=1.5, zorder=1)

    # Main line with markers
    ax.plot(
        s.index, s.values,
        color="#1F9EAA",
        linewidth=2.2,
        marker="o",
        markersize=4,
        markerfacecolor="#1F9EAA",
        markeredgecolor="#1F9EAA",
        zorder=2
    )

    # Annotations
    ax.text(
        0.01, 0.98,
        f"Mean = {mean_val:.2f}\nSD = {sd_val:.2f}",
        transform=ax.transAxes,
        ha="left", va="top",
        fontsize=10,
        color="#333333",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#BFBFBF", alpha=0.9)
    )

    # Axes formatting
    ax.set_ylim(3.2, 4.5)
    ax.set_ylabel("$/gallon")
    ax.set_title("US Retail Whole Milk Price (Monthly Average)", pad=12)

    # X ticks every 3 months
    tick_idx = np.arange(0, len(s.index), 3)
    tick_dates = s.index[tick_idx]
    ax.set_xticks(tick_dates)
    ax.set_xticklabels([d.strftime("%Y-%m") for d in tick_dates], rotation=45, ha="right")

    # Clean spines/grid
    ax.grid(False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    return fig
