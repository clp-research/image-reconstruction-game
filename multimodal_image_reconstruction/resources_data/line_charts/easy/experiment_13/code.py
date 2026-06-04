
def GENERATE():
    import matplotlib.pyplot as plt

    years = [2015, 2017, 2019, 2021, 2023, 2024]
    sea_level_mm = [66, 74, 85, 94, 102, 108]

    fig, ax = plt.subplots(figsize=(9, 5.2), facecolor="white")
    ax.set_facecolor("white")

    teal = "#007C7A"
    pale_yellow = "#FFD66B"
    grid_gray = "#D9D9D9"

    ax.plot(
        years,
        sea_level_mm,
        color=teal,
        linewidth=2.5,
        marker="o",
        markersize=5,
        markerfacecolor=pale_yellow,
        markeredgecolor=teal,
        markeredgewidth=1.2,
    )

    ax.set_title("Global mean sea level rise vs 1993 baseline (satellite altimetry)", pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea level change (mm, relative to 1993 baseline)")

    ax.set_xlim(2014.5, 2024.5)
    ax.set_xticks(years)

    ax.set_ylim(60, 115)
    ax.set_yticks(list(range(60, 116, 10)))

    ax.grid(True, which="major", axis="both", linestyle="--", linewidth=0.8, color=grid_gray)

    ax.annotate(
        "≈108 mm",
        xy=(2024, 108),
        xytext=(8, 6),
        textcoords="offset points",
        ha="left",
        va="bottom",
        fontsize=10,
        color="black",
    )

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    return fig
