
import matplotlib.pyplot as plt
import numpy as np

def GENERATE():
    years = [2019, 2020, 2021, 2022, 2023]
    values = [1.8, 1.2, 4.7, 8.0, 4.1]

    fig, ax = plt.subplots(figsize=(7, 4), facecolor="#F4F1EA")
    ax.set_facecolor("#F4F1EA")

    x = np.arange(len(years))
    bars = ax.bar(
        x, values,
        width=0.65,
        color="#7A4EAB",
        edgecolor="#2B1B3D",
        linewidth=1.0
    )

    ax.set_ylim(0, 9)
    ax.set_yticks(np.arange(0, 10, 1))
    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years], rotation=0)

    ax.grid(
        axis="y",
        color="#C8C2B8",
        linewidth=0.8,
        linestyle=(0, (4, 2))
    )
    ax.grid(axis="x", visible=False)
    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#4A4A4A")
    ax.spines["bottom"].set_color("#4A4A4A")

    ax.set_title("U.S. Inflation Rate (CPI-U), Annual Average")
    ax.set_ylabel("Percent")

    for rect, v in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.15,
            f"{v:.1f}",
            ha="center",
            va="bottom",
            color="#2B1B3D",
            fontsize=9
        )

    return fig
