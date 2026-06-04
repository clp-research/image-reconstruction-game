
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = [2019, 2020, 2021, 2022, 2023]
    emissions = [36.7, 34.8, 36.3, 37.2, 37.4]

    fig, ax = plt.subplots(figsize=(7.0, 4.0), facecolor="#FFF7E8")
    ax.set_facecolor("#FFFFFF")

    x = np.arange(len(years))
    bars = ax.bar(
        x, emissions, width=0.65,
        color="#2CA9BC", edgecolor="#0B2D39", linewidth=1.1
    )

    ax.set_title("Global CO2 Emissions (Fossil Fuels & Cement)")
    ax.set_ylabel("Emissions (GtCO2)")
    ax.set_xticks(x, [str(y) for y in years])

    ax.set_ylim(33, 38)
    ax.set_yticks(np.arange(33, 39, 1.0))

    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color="#D9D2C5", linestyle="-", linewidth=0.8, alpha=0.8)
    ax.xaxis.grid(False)

    # Spines styling
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for side in ["left", "bottom"]:
        ax.spines[side].set_color("#3A3A3A")
        ax.spines[side].set_linewidth(0.9)

    ax.tick_params(axis="both", colors="#2B2B2B")

    # Value labels
    for rect, val in zip(bars, emissions):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.12,
            f"{val:.1f}",
            ha="center", va="bottom",
            fontsize=9, color="#4B0F1A"
        )

    return fig
