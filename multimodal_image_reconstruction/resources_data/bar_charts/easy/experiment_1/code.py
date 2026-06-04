
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = ["2019", "2020", "2021", "2022", "2023"]
    values = [2.60, 2.17, 3.01, 3.95, 3.52]

    plt.rcParams.update({
        "font.family": "sans-serif",
        "axes.titlesize": 12,
        "axes.labelsize": 10,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
    })

    fig, ax = plt.subplots(figsize=(8, 4.8), dpi=150)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    x = np.arange(len(years))
    bars = ax.bar(
        x, values,
        width=0.65,
        color="#1F9E9E",
        edgecolor="#2B2B2B",
        linewidth=0.8
    )

    ax.set_title("U.S. Average Retail Gasoline Price (Annual Avg)")
    ax.set_ylabel("USD per gallon")
    ax.set_xticks(x, years)

    ax.set_ylim(0, 4.5)
    ax.set_yticks(np.arange(0, 4.5 + 0.001, 0.5))

    ax.grid(axis="y", which="major", color="#D9D9D9", linewidth=1.0)
    ax.set_axisbelow(True)

    for rect, v in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.06,
            f"{v:.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            color="#2B2B2B"
        )

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#2B2B2B")
    ax.spines["bottom"].set_color("#2B2B2B")

    fig.tight_layout()
    return fig
