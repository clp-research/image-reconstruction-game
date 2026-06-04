
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = [2019, 2020, 2021, 2022, 2023]
    inflation = [1.2, 0.3, 2.6, 8.4, 5.4]

    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=120)
    fig.patch.set_facecolor("#101417")
    ax.set_facecolor("#151b22")

    x = np.arange(len(years))
    bars = ax.bar(
        x, inflation,
        width=0.62,
        color="#ff7f50",
        edgecolor="#ffd6c2",
        linewidth=0.8
    )

    # Axes, ticks, limits
    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years], color="#c9d1d9")
    ax.set_ylim(0, 9.5)
    yticks = np.arange(0, 10, 1.0)
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{t:.1f}" for t in yticks], color="#c9d1d9")

    # Labels and title
    ax.set_title("Euro Area Inflation (HICP), Annual Average", color="#e6edf3", pad=12, fontsize=12)
    ax.set_xlabel("Year", color="#e6edf3", labelpad=10)
    ax.set_ylabel("Inflation (%)", color="#e6edf3", labelpad=10)

    # Grid: vertical only
    ax.set_axisbelow(True)
    ax.grid(False)
    ax.xaxis.grid(True, color="#2b3440", linestyle="-", alpha=0.6)
    ax.yaxis.grid(False)

    # Spines
    for spine in ax.spines.values():
        spine.set_color("#2b3440")
        spine.set_alpha(0.8)

    ax.tick_params(axis="both", colors="#c9d1d9")

    # Value labels
    for rect, val in zip(bars, inflation):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.15,
            f"{val:.1f}",
            ha="center",
            va="bottom",
            color="#f3f4f6",
            fontsize=9
        )

    fig.tight_layout()
    return fig
