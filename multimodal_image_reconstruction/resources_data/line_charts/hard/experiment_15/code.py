
def GENERATE():
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    import pandas as pd
    import numpy as np

    # Data
    values = [
        6.3, 6.2, 6.0, 6.0, 5.8, 5.9, 5.4, 5.2, 4.7, 4.6, 4.2, 3.9,  # 2021
        4.0, 3.8, 3.6, 3.6, 3.6, 3.6, 3.5, 3.7, 3.5, 3.7, 3.6, 3.5,  # 2022
        3.4, 3.6, 3.5, 3.4, 3.7, 3.6, 3.5, 3.8, 3.8, 3.9, 3.7, 3.7,  # 2023
        3.7, 3.9, 3.8, 3.9, 4.0, 4.1, 4.2, 4.1, 4.2, 4.1, 4.0, 4.0   # 2024
    ]
    dates = pd.date_range("2021-01-01", "2024-12-01", freq="MS")
    y = np.array(values, dtype=float)

    # Stats
    mean = y.mean()
    sd = y.std(ddof=0)

    # Style
    line_color = "#006D77"   # deep teal
    marker_color = "#E09F3E" # amber
    mean_color = "#6C757D"   # grey
    grid_color = "#D9D9D9"

    fig, ax = plt.subplots(figsize=(11, 5.8), facecolor="white")
    ax.set_facecolor("white")

    # Gridlines (thin, light-gray)
    ax.grid(True, which="major", axis="both", color=grid_color, linewidth=0.7, alpha=0.7)

    # ±1 SD band
    band = ax.fill_between(
        dates, mean - sd, mean + sd,
        color=line_color, alpha=0.12, label="±1 SD"
    )

    # Mean line
    mean_line = ax.axhline(mean, color=mean_color, linestyle="--", linewidth=1.4, label="Mean")

    # Series line with markers
    series_line, = ax.plot(
        dates, y,
        color=line_color, linewidth=2.0,
        marker="o", markersize=4.5,
        markerfacecolor=marker_color, markeredgecolor=line_color, markeredgewidth=0.8,
        label="Unemployment rate"
    )

    # Axes formatting
    ax.set_ylim(3.0, 6.5)
    ax.set_yticks(np.arange(3.0, 6.5 + 0.001, 0.5))
    ax.set_ylabel("Percent (%)")

    ax.set_xlim(dates.min(), dates.max())
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))  # quarterly ticks
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    for lbl in ax.get_xticklabels():
        lbl.set_rotation(0)
        lbl.set_ha("center")

    # Title
    ax.set_title("US Unemployment Rate (Seasonally Adjusted), 2021–2024", pad=12)

    # Legend (order: series, mean, band)
    ax.legend(handles=[series_line, mean_line, band], loc="upper right", frameon=True)

    # Subtle spines
    for spine in ax.spines.values():
        spine.set_color("#B0B0B0")
        spine.set_linewidth(0.8)

    return fig
