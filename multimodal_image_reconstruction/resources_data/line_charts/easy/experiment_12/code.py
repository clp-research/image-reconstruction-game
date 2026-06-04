
def GENERATE():
    import matplotlib.pyplot as plt

    years = [2018, 2019, 2020, 2021, 2022, 2023, 2024]
    rates = [2.40, 1.55, 0.09, 0.08, 4.33, 5.33, 5.33]

    fig, ax = plt.subplots(figsize=(9, 4.8))

    ax.plot(
        years, rates,
        color="#0F766E",
        linewidth=2.5,
        marker="o",
        markersize=6,
        markerfacecolor="#0F766E",
        markeredgecolor="#0F766E"
    )

    ax.set_title("U.S. Effective Fed Funds Rate (End of Year)", fontsize=14, pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("Percent")

    ax.set_xlim(2018, 2024)
    ax.set_xticks(years)
    ax.set_ylim(0, 6)
    ax.set_yticks(range(0, 7, 1))

    ax.grid(True, which="major", axis="both", color="#D1D5DB", linewidth=1, alpha=0.8)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    fig.tight_layout()
    return fig
