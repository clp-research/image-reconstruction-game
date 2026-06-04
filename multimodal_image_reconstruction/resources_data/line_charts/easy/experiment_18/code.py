
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = np.array([2019, 2020, 2021, 2022, 2023, 2024])
    prices = np.array([0.17, 0.18, 0.20, 0.28, 0.27, 0.25])

    fig, ax = plt.subplots(figsize=(8, 4.5), facecolor="white")
    ax.set_facecolor("white")

    ax.plot(
        years,
        prices,
        color="#5B2C83",
        linewidth=2.5,
        marker="o",
        markersize=5,
        markerfacecolor="#1AA6B7",
        markeredgecolor="#1AA6B7",
    )

    ax.set_title("UK Household Electricity Price, 2019–2024")
    ax.set_ylabel("£ per kWh")

    ax.set_xticks(years)
    ax.set_ylim(0.15, 0.30)
    ax.set_yticks(np.arange(0.15, 0.301, 0.05))

    ax.grid(False)

    return fig
