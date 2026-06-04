
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = [2019, 2020, 2021, 2022, 2023]
    values = [36.7, 34.8, 36.4, 37.2, 37.4]

    fig, ax = plt.subplots(figsize=(7, 4), facecolor="#F7F1E8")
    ax.set_facecolor("#F7F1E8")

    x = np.arange(len(years))
    bars = ax.bar(
        x, values, width=0.65,
        color="#7A5CFA", alpha=0.85,
        edgecolor="#222222", linewidth=0.8
    )

    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years])
    ax.set_ylabel("GtCO2")

    ax.set_ylim(0, 40)
    ax.set_yticks(np.arange(0, 41, 5))

    # Vertical gridlines only (x-grid)
    ax.grid(False)
    ax.set_axisbelow(True)
    ax.xaxis.grid(True, color="#D8D2C7", linestyle="-", linewidth=0.6)
    ax.yaxis.grid(False)

    ax.set_title(
        "Global CO2 emissions (fossil fuels & cement), 2019–2023",
        color="#2B2B2B"
    )

    # Value labels above bars
    for rect, v in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.4,
            f"{v:.1f}",
            ha="center", va="bottom",
            fontsize=9, color="#1E1E1E",
            rotation=0
        )

    # Subtle spine/tick styling
    for spine in ax.spines.values():
        spine.set_color("#222222")
        spine.set_linewidth(0.8)
    ax.tick_params(colors="#222222")

    return fig
