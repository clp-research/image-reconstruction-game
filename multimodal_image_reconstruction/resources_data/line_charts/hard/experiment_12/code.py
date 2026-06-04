
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    quarters = ["2022Q1","2022Q2","2022Q3","2022Q4",
                "2023Q1","2023Q2","2023Q3","2023Q4",
                "2024Q1","2024Q2","2024Q3","2024Q4"]
    y = np.array([0.6, 0.2, -0.1, -0.3, 0.1, 0.0, 0.0, -0.1, 0.6, 0.2, 0.1, 0.2], dtype=float)
    x = np.arange(len(quarters))

    mean_val = 0.125
    sd_val = 0.256

    fig, ax = plt.subplots(figsize=(10.5, 4.8))

    # ±1 SD band
    ax.axhspan(mean_val - sd_val, mean_val + sd_val, color="lightgray", alpha=0.25, zorder=0)

    # Mean line
    ax.axhline(mean_val, color="slategray", linestyle="--", linewidth=1.5, zorder=1)

    # Main line
    line_color = "#0F766E"
    ax.plot(x, y, color=line_color, linewidth=2.2, zorder=3)

    # Markers: default (white fill) + negative highlighted
    neg_color = "#B91C1C"
    neg_mask = y < 0
    pos_mask = ~neg_mask

    ax.scatter(x[pos_mask], y[pos_mask], s=5**2, facecolors="white",
               edgecolors=line_color, linewidths=1.6, zorder=4)
    ax.scatter(x[neg_mask], y[neg_mask], s=5**2, facecolors="white",
               edgecolors=neg_color, linewidths=1.8, zorder=5)

    # Title and axes
    ax.set_title("UK GDP Growth, QoQ (%)", fontsize=13, pad=10)
    ax.set_xlim(-0.5, len(quarters) - 0.5)
    ax.set_ylim(-0.6, 0.8)
    ax.set_yticks(np.arange(-0.6, 0.81, 0.2))
    ax.set_xticks(x)
    ax.set_xticklabels(quarters, rotation=0)

    # Vertical gridlines only (subtle)
    ax.grid(False)
    ax.xaxis.grid(True, color="#D1D5DB", linewidth=0.8, alpha=0.6)
    ax.yaxis.grid(False)

    # Annotation for mean and SD
    ann_text = f"Mean: {mean_val:.3f}%\nSD: {sd_val:.3f}%"
    ax.text(0.985, 0.95, ann_text, transform=ax.transAxes,
            ha="right", va="top", fontsize=10,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#E5E7EB", alpha=0.95))

    # Clean spines
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#9CA3AF")
    ax.spines["bottom"].set_color("#9CA3AF")

    ax.tick_params(axis="both", colors="#374151")

    return fig
