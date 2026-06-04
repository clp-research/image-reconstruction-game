
def GENERATE():
    import matplotlib.pyplot as plt

    years = [2019, 2020, 2021, 2022, 2023, 2024]
    shipments = [1.37, 1.29, 1.35, 1.21, 1.17, 1.20]

    fig, ax = plt.subplots(figsize=(9, 5.2), facecolor="white")
    ax.set_facecolor("white")

    ax.plot(
        years,
        shipments,
        color="#0AA6A6",
        linewidth=2.5,
        marker="o",
        markersize=6.5,
        markerfacecolor="#0AA6A6",
        markeredgecolor="#0AA6A6",
    )

    ax.set_title("Global smartphone shipments (annual, 2019–2024)", fontsize=14, pad=12)
    ax.set_xlabel("Year", fontsize=11)
    ax.set_ylabel("Shipments (billion units)", fontsize=11)

    ax.set_xticks(years)
    ax.set_ylim(0.9, 1.5)

    ax.grid(axis="y", color="#D9D9D9", linewidth=1.0)
    ax.grid(axis="x", visible=False)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#B0B0B0")
    ax.spines["bottom"].set_color("#B0B0B0")

    ax.tick_params(colors="#333333")

    fig.tight_layout()
    return fig
