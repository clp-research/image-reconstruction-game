
def GENERATE():
    import matplotlib.pyplot as plt

    years = [2019, 2020, 2021, 2022, 2023, 2024]
    wind_twh = [64, 76, 78, 84, 79, 92]

    fig, ax = plt.subplots(figsize=(9, 5), facecolor="white")
    ax.set_facecolor("white")

    color = "#00796B"
    ax.plot(
        years,
        wind_twh,
        color=color,
        linewidth=2.5,
        marker="o",
        markersize=5,
        markerfacecolor=color,
        markeredgecolor=color,
    )

    ax.set_title("UK Wind Electricity Generation (2019–2024)", fontsize=14, pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("Electricity generated (TWh)")

    ax.set_xlim(2018.7, 2024.3)
    ax.set_ylim(50, 100)
    ax.set_yticks(list(range(50, 101, 10)))
    ax.set_xticks(years)

    ax.grid(True, which="major", axis="both", color="#D9D9D9", linewidth=1)
    ax.set_axisbelow(True)

    # Value labels on markers
    for x, y in zip(years, wind_twh):
        ax.annotate(
            f"{y}",
            (x, y),
            textcoords="offset points",
            xytext=(0, 8),
            ha="center",
            va="bottom",
            fontsize=10,
            color="#333333",
        )

    fig.tight_layout()
    return fig
