
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    months = [
        "2022-01", "2022-04", "2022-07", "2022-10",
        "2023-01", "2023-04", "2023-07", "2023-10",
        "2024-01", "2024-04", "2024-07", "2024-10"
    ]
    arrivals = np.array([0.02, 0.03, 0.05, 0.50, 1.50, 1.95, 2.32, 2.52, 2.69, 3.04, 3.10, 3.05])

    mean_val = 1.73
    sd = 1.34
    lower, upper = mean_val - sd, mean_val + sd  # 0.39 to 3.07

    x = np.arange(len(months))

    # Figure
    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # Gridlines (horizontal only)
    ax.yaxis.grid(True, color="#E0E0E0", linewidth=1.0)
    ax.xaxis.grid(False)

    # SD band
    ax.fill_between(
        x, lower, upper,
        color="#B2DFDB", alpha=0.35, zorder=1
    )

    # Mean line
    ax.axhline(
        mean_val, color="#F57C00", linestyle="--", linewidth=2.0, zorder=2
    )

    # Main line with markers
    ax.plot(
        x, arrivals,
        color="#00796B", linewidth=2.5,
        marker="o", markersize=6.5,
        markerfacecolor="#00796B", markeredgecolor="#00796B",
        zorder=3
    )

    # Labels and title
    ax.set_title("Japan: Inbound Tourism Arrivals (Selected Months)", fontsize=14, pad=12)
    ax.set_ylabel("Arrivals (million people)", fontsize=11)

    ax.set_xticks(x)
    ax.set_xticklabels(months, rotation=45, ha="right")

    # Limits with a little padding
    ymin = min(0, lower) - 0.05
    ymax = max(arrivals.max(), upper) + 0.15
    ax.set_ylim(ymin, ymax)

    # Clean spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#BDBDBD")
    ax.spines["bottom"].set_color("#BDBDBD")

    fig.tight_layout()
    return fig
