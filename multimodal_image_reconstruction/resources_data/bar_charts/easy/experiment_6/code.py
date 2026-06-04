
import matplotlib.pyplot as plt
import numpy as np

def GENERATE():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    values = [16.0, 16.3, 16.1, 15.6, 15.1, 14.7]

    fig, ax = plt.subplots(figsize=(7.2, 4.2), facecolor="white")
    ax.set_facecolor("#F3FBF7")

    x = np.arange(len(months))
    bars = ax.bar(
        x, values,
        width=0.65,
        color="#D65A31",
        edgecolor="#222222",
        linewidth=0.8
    )

    ax.set_title("Average Monthly Retail Electricity Price, U.S. Residential (2023)", fontsize=11)
    ax.set_ylabel("cents per kWh")

    ax.set_xticks(x)
    ax.set_xticklabels(months, rotation=0, fontsize=9)

    ax.set_ylim(12.5, 17.5)
    ax.set_yticks(np.arange(12.5, 17.5 + 0.001, 1.0))

    ax.grid(axis="y", color="#CFE7DA", linewidth=0.8, linestyle="-")
    ax.grid(axis="x", visible=False)
    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#444444")
    ax.spines["bottom"].set_color("#444444")

    for rect, v in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.08,
            f"{v:.1f}",
            ha="center",
            va="bottom",
            fontsize=9,
            color="#1F2D2B"
        )

    return fig
