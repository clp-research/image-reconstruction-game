
def GENERATE():
    import matplotlib.pyplot as plt

    years = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
    co2 = [404.2, 406.5, 408.5, 411.4, 414.2, 416.5, 418.6, 421.1, 423.6]

    fig, ax = plt.subplots(figsize=(9, 4.8), facecolor="white")
    ax.set_facecolor("white")

    ax.plot(
        years,
        co2,
        color="#0F766E",
        linewidth=2.5,
        marker="o",
        markersize=5,
        markerfacecolor="#FBBF24",
        markeredgecolor="#FBBF24",
    )

    ax.set_title("Mauna Loa CO₂ Annual Mean (2016–2024)")
    ax.set_xlabel("Year")
    ax.set_ylabel("CO₂ (ppm)")

    ax.set_xlim(2016, 2024)
    ax.set_xticks(years)

    ax.set_ylim(395, 425)
    ax.set_yticks(list(range(395, 426, 5)))

    ax.grid(True, which="major", axis="both", color="#D1D5DB", linewidth=0.8)

    fig.tight_layout()
    return fig
