
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = np.array([2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024])
    co2 = np.array([400.8, 404.2, 406.6, 408.5, 411.0, 414.2, 416.4, 418.6, 420.9, 423.0])

    mean_val = 412.4
    sd = 7.0
    band_low, band_high = mean_val - sd, mean_val + sd

    green = "#1B7F3A"
    purple = "#7A3DB8"
    gridc = "#D9D9D9"
    textc = "#333333"

    fig, ax = plt.subplots(figsize=(9.5, 5.6), dpi=120)

    # ±1 SD band
    band = ax.axhspan(band_low, band_high, color=purple, alpha=0.15, label="±1 SD band", zorder=0)

    # Mean line
    mean_line = ax.axhline(mean_val, color=purple, linewidth=1.8, label="Mean", zorder=1)

    # Main CO2 line
    co2_line, = ax.plot(
        years, co2,
        color=green, linewidth=2.5,
        marker="o", markersize=4,
        markerfacecolor="white", markeredgecolor=green, markeredgewidth=1.2,
        label="CO₂", zorder=2
    )

    # Title and labels
    ax.set_title("Global average atmospheric CO₂ (Mauna Loa, annual mean)", pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("CO₂ concentration (ppm)")

    # Axes limits and ticks
    ax.set_xlim(2014.5, 2024.5)
    ax.set_ylim(395, 425)
    ax.set_yticks(np.arange(395, 426, 5))
    ax.set_xticks(years)

    # Grid
    ax.grid(True, which="major", axis="both", linestyle="--", color=gridc, linewidth=0.8)

    # Annotation for last point
    ax.annotate(
        "2024: 423.0",
        xy=(years[-1], co2[-1]),
        xytext=(10, 8),
        textcoords="offset points",
        color=textc,
        fontsize=10,
        ha="left", va="bottom"
    )

    # Legend (order: CO2, Mean, Band)
    ax.legend(handles=[co2_line, mean_line, band], loc="upper left", frameon=True)

    fig.tight_layout()
    return fig
