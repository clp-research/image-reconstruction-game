
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = np.array([2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024])
    prices = np.array([2.14, 2.42, 2.72, 2.60, 2.17, 3.01, 3.95, 3.52, 3.44])

    fig, ax = plt.subplots(figsize=(9, 4.8))

    teal = "#006D77"
    ax.plot(
        years, prices,
        color=teal, linewidth=2.2,
        marker="o", markersize=6.5,
        markerfacecolor="white",
        markeredgecolor=teal,
        markeredgewidth=1.6
    )

    ax.set_title("US Average Gasoline Price (Regular), 2016–2024", pad=10)
    ax.set_xlabel("Year")
    ax.set_ylabel("Dollars per gallon")

    ax.set_xlim(2016, 2024)
    ax.set_xticks(years)

    ax.set_ylim(2.0, 4.2)
    ax.set_yticks(np.arange(2.0, 4.21, 0.5))

    ax.grid(axis="y", linestyle="--", linewidth=0.8, color="#D0D0D0")
    ax.grid(axis="x", visible=False)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    fig.tight_layout()
    return ax
