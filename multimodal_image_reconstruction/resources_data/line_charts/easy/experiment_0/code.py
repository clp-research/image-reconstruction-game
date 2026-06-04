
def GENERATE():
    import matplotlib.pyplot as plt

    years = [2019, 2020, 2021, 2022, 2023]
    inflation = [1.3, 0.6, 5.4, 10.5, 4.0]

    fig, ax = plt.subplots(figsize=(8, 4.8))

    teal = "#0F766E"
    grid = "#E5E7EB"

    ax.plot(
        years,
        inflation,
        color=teal,
        linewidth=2.5,
        marker="o",
        markersize=7,
        markerfacecolor="white",
        markeredgecolor=teal,
        markeredgewidth=2,
    )

    ax.set_title("UK CPI Inflation (End-of-year, %)", pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("Inflation rate (%)")

    ax.set_xlim(2018.7, 2023.3)
    ax.set_ylim(0, 12)
    ax.set_xticks(years)
    ax.set_yticks(list(range(0, 13, 2)))

    ax.grid(True, which="major", axis="both", color=grid, linewidth=1)
    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_color("#D1D5DB")

    return ax
