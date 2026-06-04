
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.patches import Rectangle

    # Data
    categories = ["Coal", "Oil", "Gas", "Cement (process)", "Flaring"]
    gtco2 = np.array([15.0, 12.6, 7.6, 1.6, 0.3])
    share = np.array([40.8, 34.3, 20.7, 4.1, 0.8])

    # Layout parameters
    width = 0.36
    gap = 0.08
    x = np.arange(len(categories))
    offset = (width + gap) / 2.0

    # Figure and axes
    fig, ax = plt.subplots(figsize=(9, 4))
    ax2 = ax.twinx()

    # SD band and mean line (GtCO2)
    mean_val = 7.42
    sd_val = 6.17
    band_low, band_high = mean_val - sd_val, mean_val + sd_val

    # Add SD band behind bars
    band = Rectangle(
        (-0.6, band_low),
        len(categories) - 1 + 1.2,
        band_high - band_low,
        facecolor="#B0B0B0",
        edgecolor="none",
        alpha=0.18,
        zorder=0,
        transform=ax.transData,
    )
    ax.add_patch(band)

    ax.axhline(mean_val, color="#444444", linestyle="--", linewidth=1.5, zorder=1)

    # Bars
    bars_gt = ax.bar(
        x - offset,
        gtco2,
        width=width,
        color="#2F3B5B",
        alpha=0.85,
        label="GtCO₂",
        zorder=3,
    )
    bars_sh = ax2.bar(
        x + offset,
        share,
        width=width,
        color="#A6B35B",
        alpha=0.75,
        label="Share (%)",
        zorder=2,
    )

    # Value labels for GtCO2 only
    for b in bars_gt:
        h = b.get_height()
        ax.text(
            b.get_x() + b.get_width() / 2,
            h + 0.25,
            f"{h:.1f}",
            ha="center",
            va="bottom",
            fontsize=9,
            color="#1F2430",
            zorder=4,
        )

    # Axes formatting
    ax.set_title("Global CO₂ emissions by fuel type (2022)")
    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=0)

    ax.set_ylim(0, 16.5)
    ax.set_yticks(np.arange(0, 16.5 + 0.001, 2))

    ax2.set_ylim(0, 45)
    ax2.set_yticks(np.arange(0, 45 + 0.001, 5))

    # Grid (left axis only)
    ax.grid(axis="y", color="#E2E6EF", linestyle="-", linewidth=0.8)
    ax.set_axisbelow(True)

    # Legend (upper right)
    handles1, labels1 = ax.get_legend_handles_labels()
    handles2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(handles1 + handles2, labels1 + labels2, loc="upper right", frameon=True)

    fig.tight_layout()
    return fig
