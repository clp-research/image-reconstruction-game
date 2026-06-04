
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = np.array([2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024])
    rates = np.array([4.9, 4.4, 4.1, 3.8, 4.5, 4.6, 3.7, 4.2, 4.4])

    fig, ax = plt.subplots(figsize=(9, 4.8), facecolor="white")
    ax.set_facecolor("white")

    ax.plot(
        years,
        rates,
        color="#0FA3B1",
        linewidth=2.5,
        marker="o",
        markersize=4.5,
        markerfacecolor="#2F4858",
        markeredgecolor="#2F4858",
    )

    ax.set_title("UK Unemployment Rate (Annual Average), 2016–2024", pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("Unemployment rate (%)")

    ax.set_xticks(years)
    ax.set_ylim(3.0, 5.5)
    ax.set_yticks(np.arange(3.0, 5.5 + 0.001, 0.5))

    ax.grid(True, which="major", axis="both", color="#E6E6E6", linewidth=1.0)
    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_color("#D0D0D0")
        spine.set_linewidth(0.8)

    fig.tight_layout()
    return fig
