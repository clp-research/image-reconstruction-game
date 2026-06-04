
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.patches import Rectangle

    # Data
    categories = ["USA", "Euro area", "UK", "Japan", "Canada", "Australia"]
    headline = np.array([4.1, 5.4, 7.4, 3.2, 3.9, 6.0])
    core = np.array([4.8, 5.0, 6.8, 3.1, 3.8, 5.6])

    # Styling
    headline_color = "#6B7280"
    core_color = "#84CC16"
    grid_color = "#E5E7EB"

    # Figure (900x480 px)
    dpi = 100
    fig, ax = plt.subplots(figsize=(900 / dpi, 480 / dpi), dpi=dpi)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # Bar geometry: width 0.36, intra-cluster gap 0.06
    x = np.arange(len(categories))
    width = 0.36
    gap = 0.06
    offset = (width + gap) / 2.0

    # SD bands (full plot width)
    headline_mean = 5.0
    headline_sd = 1.48
    core_mean = 4.85
    core_sd = 1.24

    # Ensure bands span full axes width in data coords
    x_left = -0.5
    x_right = len(categories) - 0.5
    ax.add_patch(
        Rectangle(
            (x_left, headline_mean - headline_sd),
            x_right - x_left,
            2 * headline_sd,
            facecolor=headline_color,
            alpha=0.10,
            edgecolor="none",
            zorder=0,
        )
    )
    ax.add_patch(
        Rectangle(
            (x_left, core_mean - core_sd),
            x_right - x_left,
            2 * core_sd,
            facecolor=core_color,
            alpha=0.10,
            edgecolor="none",
            zorder=0,
        )
    )

    # Bars
    bars_headline = ax.bar(
        x - offset,
        headline,
        width=width,
        color=headline_color,
        alpha=0.80,
        label="Headline CPI",
        zorder=3,
    )
    bars_core = ax.bar(
        x + offset,
        core,
        width=width,
        color=core_color,
        edgecolor="black",
        linewidth=0.6,
        label="Core CPI (exclude food & energy)",
        zorder=4,
    )

    # Value labels
    for bars in (bars_headline, bars_core):
        for b in bars:
            h = b.get_height()
            ax.text(
                b.get_x() + b.get_width() / 2,
                h + 0.08,
                f"{h:.1f}",
                ha="center",
                va="bottom",
                fontsize=8,
                color="black",
                zorder=5,
            )

    # Mean reference lines
    ax.axhline(
        headline_mean,
        color="#111827",
        linewidth=1.0,
        linestyle="--",
        zorder=2,
    )
    ax.axhline(
        core_mean,
        color="#14532D",
        linewidth=1.0,
        linestyle="-.",
        zorder=2,
    )

    # Axes, ticks, grid
    ax.set_title("CPI Inflation Rate, 2023 average (%): Selected Economies", pad=10)
    ax.set_ylabel("Percent")
    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=0)
    ax.set_ylim(0, 8.5)
    ax.set_yticks(np.arange(0, 8.5 + 1e-9, 1.0))
    ax.grid(axis="y", color=grid_color, linestyle="-", linewidth=1.0)
    ax.set_axisbelow(True)

    # Legend
    ax.legend(loc="upper right", frameon=False)

    # Clean spines slightly
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#111827")
    ax.spines["bottom"].set_color("#111827")

    return fig
