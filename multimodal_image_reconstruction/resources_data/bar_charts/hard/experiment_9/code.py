
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    categories = ["Electricity & heat", "Transport", "Industry", "Buildings", "Other"]
    y2000 = np.array([2.39, 1.88, 1.55, 0.73, 0.41])
    y2022 = np.array([1.71, 1.86, 1.26, 0.64, 0.33])

    # Styling
    c2000 = "#7B4FA3"  # muted plum
    c2022 = "#6FAF9A"  # cool sage
    edge = "#222222"

    mean2000, sd2000 = 1.39, 0.69
    mean2022, sd2022 = 1.16, 0.63

    # Layout: bar width 0.36 with 0.06 intra-group gap
    width = 0.36
    gap = 0.06
    x = np.arange(len(categories))
    offset = (width + gap) / 2.0

    fig, ax = plt.subplots(figsize=(10.5, 5.6), facecolor="white")
    ax.set_facecolor("white")

    # SD bands (behind bars)
    ax.axhspan(mean2000 - sd2000, mean2000 + sd2000, color=c2000, alpha=0.12, zorder=0)
    ax.axhspan(mean2022 - sd2022, mean2022 + sd2022, color=c2022, alpha=0.12, zorder=0)

    # Mean lines
    ax.axhline(mean2000, color=c2000, linestyle="-.", linewidth=1.4, zorder=1)
    ax.axhline(mean2022, color=c2022, linestyle="--", linewidth=1.4, zorder=1)

    # Bars
    b1 = ax.bar(
        x - offset, y2000, width=width, color=c2000,
        edgecolor=edge, linewidth=0.6, label="2000", zorder=3
    )
    b2 = ax.bar(
        x + offset, y2022, width=width, color=c2022,
        edgecolor=edge, linewidth=0.6, label="2022", zorder=3
    )

    # Value labels
    def add_labels(bars):
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.0, h + 0.04,
                f"{h:.2f}", ha="center", va="bottom",
                fontsize=9, color=edge, zorder=4
            )

    add_labels(b1)
    add_labels(b2)

    # Axes, ticks, grid
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel("CO₂ emissions (GtCO₂)")
    ax.set_ylim(0, 2.7)
    ax.set_yticks(np.arange(0, 2.7 + 1e-9, 0.3))
    ax.grid(axis="y", color="#D9D9D9", linewidth=0.8)
    ax.set_axisbelow(True)

    # Title and legend
    ax.set_title("US CO₂ emissions by sector: 2000 vs 2022 (IEA)")
    ax.legend(loc="upper right", frameon=False)

    # Spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    return fig
