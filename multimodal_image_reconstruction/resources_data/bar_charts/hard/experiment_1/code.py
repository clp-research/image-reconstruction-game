
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.ticker import MultipleLocator

    # Data
    categories = ["Wind", "Solar", "Hydro", "Biomass"]
    y2022 = np.array([125, 60, 20, 44])
    y2023 = np.array([139, 62, 19, 42])

    # Summary stats (given)
    mean_2022, sd_2022 = 62.25, 39.25
    mean_2023, sd_2023 = 65.50, 46.48

    # Layout
    x = np.arange(len(categories))
    width = 0.36

    fig, ax = plt.subplots(figsize=(9, 5), facecolor="white")
    ax.set_facecolor("white")

    # Bars
    bars_2022 = ax.bar(
        x - width / 2, y2022, width=width,
        color="#0F766E", edgecolor="#1F2937", linewidth=0.6, label="2022"
    )
    bars_2023 = ax.bar(
        x + width / 2, y2023, width=width,
        color="#F59E0B", edgecolor="#1F2937", linewidth=0.6, label="2023"
    )

    # Title + annotation under title
    ax.set_title("Germany Renewable Electricity Generation by Source (2022 vs 2023)", pad=18)
    ax.text(
        0.5, 1.02,
        f"Mean±SD: 2022 {mean_2022:.2f}±{sd_2022:.2f}; 2023 {mean_2023:.2f}±{sd_2023:.2f}",
        transform=ax.transAxes, ha="center", va="bottom",
        fontsize=9, color="#374151"
    )

    # Axes
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel("Generation (TWh)")
    ax.set_ylim(0, 160)
    ax.yaxis.set_major_locator(MultipleLocator(20))

    # Gridlines
    ax.grid(axis="y", linestyle="--", color="#D1D5DB", alpha=0.8)
    ax.set_axisbelow(True)

    # Legend
    ax.legend(loc="upper right", frameon=False)

    # Data labels
    def add_labels(bars):
        for b in bars:
            h = b.get_height()
            ax.text(
                b.get_x() + b.get_width() / 2, h + 2,
                f"{int(round(h))}",
                ha="center", va="bottom",
                fontsize=9, color="#111827"
            )

    add_labels(bars_2022)
    add_labels(bars_2023)

    fig.tight_layout()
    return fig
