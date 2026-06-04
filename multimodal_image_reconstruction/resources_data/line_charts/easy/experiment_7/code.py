
def GENERATE():
    import matplotlib.pyplot as plt

    years = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
    mm =    [0,    6,    12,   20,   26,   32,   39,   44,   50,   54]

    fig, ax = plt.subplots(figsize=(9, 4.8))

    teal = "#008080"
    ax.plot(
        years, mm,
        color=teal, linewidth=2.5,
        marker="o", markersize=7,
        markerfacecolor="white",
        markeredgecolor=teal,
        markeredgewidth=2
    )

    ax.set_title("Global Mean Sea Level Rise (GMSL) since 2015 (satellite altimetry)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea level change (mm) relative to 2015 = 0")

    ax.set_xlim(2015, 2024)
    ax.set_ylim(0, 55)
    ax.set_yticks(range(0, 56, 10))
    ax.set_xticks(years)

    ax.grid(True, which="major", axis="both", linestyle="--", linewidth=0.8, color="#d3d3d3")

    fig.tight_layout()
    return fig
