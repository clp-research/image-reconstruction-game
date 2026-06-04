
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    values = [16.5, 16.7, 16.9, 17.1, 17.3, 17.7]

    # Figure/Axes
    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=120)
    bg = "#FFF8E7"
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)

    x = np.arange(len(months))

    # Bars
    bars = ax.bar(
        x, values,
        color="#C62828",
        edgecolor=(0, 0, 0, 0.15),  # black with 15% opacity
        linewidth=0.6
    )

    # Title and labels
    ax.set_title("US Residential Electricity Price (Avg), 2023 H1", pad=10)
    ax.set_ylabel("cents per kWh")

    # Axes formatting
    ax.set_xticks(x)
    ax.set_xticklabels(months, rotation=0)
    ax.set_ylim(15.5, 18.5)
    ax.set_yticks(np.arange(15.5, 18.5 + 0.001, 0.5))
    ax.grid(False)

    # Remove top/right spines for a clean look
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Value labels inside bar tops
    for rect, v in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            v - 0.12,  # slightly below the top
            f"{v:.1f}",
            ha="center",
            va="top",
            color="white",
            fontsize=9
        )

    fig.tight_layout()
    return fig
