
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = ["2019", "2020", "2021", "2022", "2023"]
    values = [585, 689, 602, 542, 597]

    fig, ax = plt.subplots(figsize=(7, 4), facecolor="#F5F5F5")
    ax.set_facecolor("#FFFFFF")

    x = np.arange(len(years))
    bars = ax.bar(
        x, values,
        width=0.65,
        color="#2E7D32",
        edgecolor="#1B5E20",
        linewidth=1.0
    )

    ax.set_title("London (Heathrow) annual precipitation", fontsize=12)
    ax.set_ylabel("Precipitation (mm)")
    ax.set_xticks(x)
    ax.set_xticklabels(years)

    ax.set_ylim(0, 800)
    ax.set_yticks(np.arange(0, 801, 100))

    ax.grid(
        axis="y",
        color="#BDBDBD",
        alpha=0.6,
        linestyle=":"
    )
    ax.set_axisbelow(True)

    for rect, val in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 8,
            f"{val}",
            ha="center",
            va="bottom",
            fontsize=9,
            color="black"
        )

    return fig
