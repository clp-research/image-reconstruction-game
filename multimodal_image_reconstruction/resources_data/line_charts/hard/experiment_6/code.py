
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    months = [
        "2023-01","2023-02","2023-03","2023-04","2023-05","2023-06",
        "2023-07","2023-08","2023-09","2023-10","2023-11","2023-12",
        "2024-01","2024-02","2024-03","2024-04","2024-05","2024-06",
        "2024-07","2024-08","2024-09","2024-10","2024-11","2024-12"
    ]
    ridership = np.array([67,70,80,79,85,82,78,81,88,90,84,76,69,73,86,88,92,89,84,87,95,97,91,81], dtype=float)

    x = np.arange(len(months))

    teal = "#0F766E"
    orange = "#FDBA74"
    grid = "#E5E7EB"

    mean = 83.4
    sd = 8.6
    lower, upper = mean - sd, mean + sd  # 74.8 to 92.0

    fig, ax = plt.subplots(figsize=(12, 5.8), dpi=120)

    # ±1 SD band
    band = ax.axhspan(lower, upper, color=teal, alpha=0.15, label="±1 SD", zorder=0)

    # Mean line
    mean_line = ax.axhline(mean, color=teal, linestyle="--", linewidth=1.8, alpha=0.9, label="Mean", zorder=1)

    # Ridership line
    rid_line, = ax.plot(
        x, ridership,
        color=teal, linewidth=2.5,
        marker="o", markersize=4,
        markerfacecolor=orange, markeredgecolor="white", markeredgewidth=1.0,
        label="Ridership", zorder=2
    )

    # Axes formatting
    ax.set_xlim(-0.5, len(months) - 0.5)
    ax.set_ylim(65, 120)
    ax.set_yticks(np.arange(70, 121, 10))
    ax.set_ylabel("Ridership (millions)")

    # X ticks (show every 2 months for readability)
    tick_idx = np.arange(0, len(months), 2)
    ax.set_xticks(tick_idx)
    ax.set_xticklabels([months[i] for i in tick_idx], rotation=45, ha="right")

    # Gridlines (y only)
    ax.grid(axis="y", color=grid, linewidth=1.0)
    ax.grid(axis="x", visible=False)

    # Title + subtitle
    ax.set_title("NYC Subway Ridership (Monthly Total), 2023–2024\nSeasonality: summer and holiday dips; fall highs.", pad=14)

    # Legend in requested order
    ax.legend(handles=[rid_line, mean_line, band], loc="upper left", frameon=False)

    # Clean spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#9CA3AF")
    ax.spines["bottom"].set_color("#9CA3AF")
    ax.tick_params(colors="#374151")

    fig.tight_layout()
    return fig
