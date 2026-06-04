
def GENERATE():
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    import pandas as pd
    import numpy as np

    # Data
    dates = pd.date_range("2022-01-01", "2024-12-01", freq="MS")
    anomalies = np.array([
        # 2022
        0.32, 0.24, 0.35, 0.31, 0.28, 0.14, 0.19, 0.25, 0.29, 0.33, 0.18, 0.11,
        # 2023
        0.13, 0.20, 0.19, 0.23, 0.30, 0.44, 0.48, 0.52, 0.56, 0.54, 0.43, 0.39,
        # 2024
        0.41, 0.47, 0.53, 0.57, 0.55, 0.50, 0.46, 0.44, 0.42, 0.40, 0.36, 0.34
    ])

    # Style constants
    teal = "#00796B"
    grid = "#E6E6E6"
    charcoal = "#444444"
    amber = "#FFB300"

    mean_val = 0.35
    sd_low, sd_high = 0.20, 0.50

    fig, ax = plt.subplots(figsize=(11, 5.6), dpi=120)

    # SD band (behind)
    band = ax.axhspan(sd_low, sd_high, color=amber, alpha=0.18, label="±1 SD band (0.20–0.50°C)", zorder=0)

    # Mean line
    mean_line = ax.axhline(mean_val, color=charcoal, linestyle="--", linewidth=1.5, label="Mean (0.35°C)", zorder=1)

    # Main series
    series_line, = ax.plot(
        dates, anomalies,
        color=teal, linewidth=2.5,
        marker="o", markersize=4.8,
        markerfacecolor="white", markeredgecolor=teal, markeredgewidth=1.2,
        label="Monthly anomaly",
        zorder=2
    )

    # Axes labels and title
    ax.set_title("Global Lower-Troposphere Temperature Anomaly (NOAA), 2022–2024", pad=12)
    ax.set_xlabel("Month")
    ax.set_ylabel("Anomaly (°C)")

    # Y scale and gridlines
    ax.set_ylim(0.0, 0.65)
    ax.set_yticks(np.arange(0.0, 0.651, 0.1))
    ax.yaxis.grid(True, color=grid, linewidth=1.0)
    ax.xaxis.grid(False)

    # Quarterly ticks on x-axis
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    for lbl in ax.get_xticklabels():
        lbl.set_rotation(0)
        lbl.set_ha("center")

    # Annotation (top-right)
    ax.text(
        0.985, 0.965,
        "Mean=0.35°C, SD=0.15°C",
        transform=ax.transAxes,
        ha="right", va="top",
        color=charcoal,
        fontsize=10
    )

    # Legend (compact, lower-left) in requested order
    handles = [series_line, mean_line, band]
    labels = [h.get_label() for h in handles]
    ax.legend(
        handles, labels,
        loc="lower left",
        frameon=True,
        framealpha=0.95,
        facecolor="white",
        edgecolor="#DDDDDD",
        fontsize=9,
        borderpad=0.6,
        labelspacing=0.4,
        handlelength=2.2,
        handletextpad=0.6
    )

    # Subtle spines
    for spine in ax.spines.values():
        spine.set_color("#BBBBBB")

    fig.tight_layout()
    return fig
