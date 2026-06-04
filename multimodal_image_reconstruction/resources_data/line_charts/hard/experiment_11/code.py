
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    quarters = [
        "2022 Q1", "2022 Q2", "2022 Q3", "2022 Q4",
        "2023 Q1", "2023 Q2", "2023 Q3", "2023 Q4",
        "2024 Q1", "2024 Q2", "2024 Q3", "2024 Q4"
    ]
    shipments = np.array([310, 295, 305, 340, 300, 285, 295, 335, 315, 300, 310, 355], dtype=float)

    # Stats across all points
    mean = shipments.mean()
    sd = shipments.std(ddof=0)

    # Figure
    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=120)
    fig.patch.set_facecolor("#FFF7E6")
    ax.set_facecolor("#FFF7E6")

    x = np.arange(len(quarters))

    # SD band and mean line
    ax.axhspan(mean - sd, mean + sd, color="#D9D9D9", alpha=0.35, zorder=0)
    ax.axhline(mean, color="#4D4D4D", linestyle="--", linewidth=1.0, zorder=1)

    # Main line
    teal = "#006D77"
    ax.plot(
        x, shipments,
        color=teal, linewidth=2,
        marker="o", markersize=6,
        markerfacecolor="white", markeredgecolor=teal, markeredgewidth=1.5,
        zorder=3
    )

    # Axes, labels, title
    ax.set_xticks(x)
    ax.set_xticklabels(quarters, rotation=45, ha="right")
    ax.set_ylabel("Shipments (million units)")
    ax.set_ylim(260, 380)
    ax.set_title("Global smartphone shipments by quarter (2022–2024)")

    # Grid (y only, subtle)
    ax.grid(True, axis="y", color="#BFBFBF", alpha=0.35, linewidth=0.8)
    ax.grid(False, axis="x")

    # Clean spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#666666")
    ax.spines["bottom"].set_color("#666666")
    ax.tick_params(colors="#333333")

    fig.tight_layout()
    return fig
