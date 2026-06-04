
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    countries = ["Spain", "Italy", "France", "Germany", "Netherlands"]
    rates = [11.9, 7.6, 7.3, 3.0, 3.6]

    fig, ax = plt.subplots(figsize=(8, 4))
    fig.patch.set_facecolor("#FFF8E8")
    ax.set_facecolor("#FFF8E8")

    x = np.arange(len(countries))
    bars = ax.bar(
        x, rates,
        width=0.65,
        color="#4B5563",
        edgecolor="#C9A227",
        linewidth=0.8
    )

    ax.set_title("Unemployment rate in selected European countries (2023, %)")
    ax.set_xlabel("Country")
    ax.set_ylabel("Unemployment rate (%)")

    ax.set_ylim(0, 13)
    ax.set_yticks(np.arange(0, 14, 1))

    ax.set_xticks(x)
    ax.set_xticklabels(countries, rotation=20, ha="right")

    ax.grid(False)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    for rect, val in zip(bars, rates):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.2,
            f"{val:.1f}",
            ha="center",
            va="bottom",
            fontsize=9,
            color="#3B2F2F"
        )

    fig.tight_layout()
    return fig
