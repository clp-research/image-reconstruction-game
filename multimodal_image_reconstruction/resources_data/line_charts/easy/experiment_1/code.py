
def GENERATE():
    import matplotlib.pyplot as plt

    years = [2018, 2019, 2020, 2021, 2022, 2023]
    co2 = [408.52, 411.44, 414.24, 416.45, 418.56, 421.08]

    fig, ax = plt.subplots(figsize=(9, 5.2))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    ax.plot(
        years, co2,
        color="#1B9E9E",
        linewidth=2,
        marker="o",
        markersize=5,
        markerfacecolor="#1B9E9E",
        markeredgecolor="#1B9E9E"
    )

    ax.set_title("Global Average CO₂ Concentration (Mauna Loa), 2018–2023", pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("CO₂ concentration (ppm)")

    ax.set_xticks(years)
    ax.set_ylim(405, 425)
    ax.set_yticks(list(range(405, 426, 5)))

    ax.grid(True, which="major", axis="both", color="#E6E6E6", linewidth=1)
    ax.set_axisbelow(True)

    # Note below chart
    fig.text(0.5, 0.02, "Source: NOAA GML Mauna Loa annual mean.", ha="center", va="bottom", fontsize=9)

    fig.tight_layout(rect=[0, 0.05, 1, 1])
    return fig
