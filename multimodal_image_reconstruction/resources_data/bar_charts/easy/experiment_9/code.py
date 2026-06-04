
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def GENERATE():
    years = ["2019", "2020", "2021", "2022", "2023"]
    values = [1.8, 0.9, 2.6, 9.1, 7.4]

    fig, ax = plt.subplots(figsize=(7, 4), facecolor="#F3F7E9")
    ax.set_facecolor("#FFFFFF")

    x = np.arange(len(years))
    bars = ax.bar(
        x, values,
        width=0.6,
        color="#3B82F6",
        edgecolor="#1E3A8A",
        linewidth=1.0
    )

    ax.set_title("UK CPI Inflation (Annual Average), 2019–2023", color="#2F2F2F")
    ax.set_ylabel("Inflation rate (%)")

    ax.set_xticks(x)
    ax.set_xticklabels(years)

    ax.set_ylim(0, 10)
    ax.set_yticks(np.arange(0, 10.1, 2))

    ax.grid(axis="y", color="#D6D6D6", linewidth=0.7, alpha=0.7)
    ax.grid(axis="x", visible=False)
    ax.set_axisbelow(True)

    for rect, v in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.15,
            f"{v:.1f}",
            ha="center",
            va="bottom",
            fontsize=9,
            color="#7C3AED"
        )

    return fig
